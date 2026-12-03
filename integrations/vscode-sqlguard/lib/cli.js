'use strict';
/**
 * Spawns the SQLGuard core CLI. No dependency on 'vscode' so it can be tested
 * from plain Node.
 */
const childProcess = require('child_process');
const path = require('path');
const { interpretRun } = require('./mapping');

/**
 * Expand ${workspaceFolder}, ${userHome} and ${env:NAME} in a setting value.
 */
function expandVariables(value, vars) {
  if (typeof value !== 'string') return value;
  const v = vars || {};
  return value
    .replace(/\$\{workspaceFolder\}/g, v.workspaceFolder || '')
    .replace(/\$\{userHome\}/g, v.userHome || require('os').homedir())
    .replace(/\$\{env:([A-Za-z_][A-Za-z0-9_]*)\}/g, (m, name) => process.env[name] || '');
}

/**
 * Default interpreter when sqlguard.pythonPath is empty: the workspace's
 * .venv / venv if one exists, otherwise "python" from PATH.
 */
function detectPython(workspaceFolder) {
  if (workspaceFolder) {
    const fs = require('fs');
    const candidates = process.platform === 'win32'
      ? ['.venv\\Scripts\\python.exe', 'venv\\Scripts\\python.exe']
      : ['.venv/bin/python', 'venv/bin/python'];
    for (const rel of candidates) {
      const p = path.join(workspaceFolder, rel);
      try { if (fs.existsSync(p)) return p; } catch (e) { /* ignore */ }
    }
  }
  return 'python';
}

/**
 * Build the command, args and environment for one CLI call.
 * @param {string[]} args e.g. ['scan', file, '--format', 'json']
 * @param {{pythonPath?: string, srcPath?: string, cwd?: string, workspaceFolder?: string}} settings
 */
function buildInvocation(args, settings) {
  const s = settings || {};
  const vars = { workspaceFolder: s.workspaceFolder || '' };
  const python = expandVariables(s.pythonPath || '', vars).trim() || detectPython(s.workspaceFolder);
  let srcPath = expandVariables(s.srcPath || '', vars).trim();
  if (!srcPath && s.workspaceFolder) srcPath = path.join(s.workspaceFolder, 'src');
  if (srcPath && !path.isAbsolute(srcPath) && s.workspaceFolder) {
    srcPath = path.join(s.workspaceFolder, srcPath);
  }
  let cwd = expandVariables(s.cwd || '', vars).trim() || s.workspaceFolder || undefined;
  if (cwd && !path.isAbsolute(cwd) && s.workspaceFolder) cwd = path.join(s.workspaceFolder, cwd);

  const env = Object.assign({}, process.env, {
    PYTHONIOENCODING: 'utf-8',
    PYTHONUTF8: '1',
    PYTHONUNBUFFERED: '1',
  });
  if (srcPath) {
    env.PYTHONPATH = env.PYTHONPATH ? srcPath + path.delimiter + env.PYTHONPATH : srcPath;
  }
  return {
    command: python,
    args: ['-m', 'sqlguard'].concat(args),
    options: { cwd, env, windowsHide: true, shell: false },
  };
}

/** Human-readable command line for the output channel. */
function describeInvocation(inv) {
  const q = (a) => (/[\s"]/.test(a) ? '"' + a.replace(/"/g, '\\"') + '"' : a);
  return [inv.command].concat(inv.args).map(q).join(' ') +
    (inv.options.cwd ? '   (cwd: ' + inv.options.cwd + ')' : '') +
    (inv.options.env.PYTHONPATH ? '   (PYTHONPATH: ' + inv.options.env.PYTHONPATH + ')' : '');
}

/**
 * Run the CLI. Resolves (never rejects) with:
 *   { ok, exitCode, stdout, stderr, report?, error?, details?, cancelled? }
 * The returned promise has a .cancel() method that kills the child.
 */
function runCli(inv, timeoutMs) {
  let child = null;
  let cancelled = false;
  const promise = new Promise((resolve) => {
    let stdout = '';
    let stderr = '';
    let settled = false;
    let timer = null;
    const finish = (result) => {
      if (settled) return;
      settled = true;
      if (timer) clearTimeout(timer);
      resolve(Object.assign({ stdout, stderr }, result));
    };
    try {
      child = childProcess.spawn(inv.command, inv.args, inv.options);
    } catch (e) {
      finish({ ok: false, exitCode: -1, error: 'Could not start "' + inv.command + '": ' + e.message, details: '' });
      return;
    }
    child.stdout.setEncoding('utf8');
    child.stderr.setEncoding('utf8');
    child.stdout.on('data', (d) => { stdout += d; });
    child.stderr.on('data', (d) => { stderr += d; });
    child.on('error', (e) => {
      const hint = e.code === 'ENOENT'
        ? ' Check the "sqlguard.pythonPath" setting.'
        : '';
      finish({ ok: false, exitCode: -1, error: 'Could not start "' + inv.command + '": ' + e.message + '.' + hint, details: '' });
    });
    child.on('close', (code, signal) => {
      if (cancelled) {
        finish({ ok: false, cancelled: true, exitCode: code, error: 'cancelled', details: '' });
        return;
      }
      if (code === null) {
        finish({ ok: false, exitCode: -1, error: 'SQLGuard was terminated (' + (signal || 'unknown signal') + ').', details: stderr.trim() });
        return;
      }
      const r = interpretRun(code, stdout, stderr);
      finish(Object.assign({ exitCode: code }, r));
    });
    if (timeoutMs && timeoutMs > 0) {
      timer = setTimeout(() => {
        if (child && !settled) {
          child.kill();
          finish({ ok: false, exitCode: -1, error: 'SQLGuard timed out after ' + timeoutMs + ' ms.', details: stderr.trim() });
        }
      }, timeoutMs);
    }
  });
  promise.cancel = () => {
    cancelled = true;
    if (child) {
      try { child.kill(); } catch (e) { /* already gone */ }
    }
  };
  return promise;
}

/**
 * Run a command that does not return JSON (e.g. `fix <file> --write`).
 * Resolves with { ok, exitCode, stdout, stderr, error? }.
 */
function runPlain(inv, timeoutMs) {
  return new Promise((resolve) => {
    let stdout = '';
    let stderr = '';
    let done = false;
    let child;
    let timer = null;
    const finish = (r) => {
      if (done) return;
      done = true;
      if (timer) clearTimeout(timer);
      resolve(Object.assign({ stdout, stderr }, r));
    };
    try {
      child = childProcess.spawn(inv.command, inv.args, inv.options);
    } catch (e) {
      finish({ ok: false, exitCode: -1, error: e.message });
      return;
    }
    child.stdout.setEncoding('utf8');
    child.stderr.setEncoding('utf8');
    child.stdout.on('data', (d) => { stdout += d; });
    child.stderr.on('data', (d) => { stderr += d; });
    child.on('error', (e) => finish({ ok: false, exitCode: -1, error: 'Could not start "' + inv.command + '": ' + e.message }));
    child.on('close', (code) => {
      // fix --write: 0 = nothing to fix / fixed; 1 = findings remained or were fixed (CLI-defined); 2 = error.
      if (code === 0 || code === 1) finish({ ok: true, exitCode: code });
      else finish({ ok: false, exitCode: code, error: 'SQLGuard fix failed (exit code ' + code + ').' });
    });
    if (timeoutMs > 0) {
      timer = setTimeout(() => { if (!done) { child.kill(); finish({ ok: false, exitCode: -1, error: 'SQLGuard fix timed out.' }); } }, timeoutMs);
    }
  });
}

module.exports = { expandVariables, detectPython, buildInvocation, describeInvocation, runCli, runPlain };
