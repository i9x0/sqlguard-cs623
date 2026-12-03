'use strict';
/**
 * End-to-end test of lib/cli.js (spawn + exit-code handling + JSON mapping)
 * against the contract stub in test/stub (NOT the real core). Needs Python.
 * Run with:  node test/cli.test.js        (set SQLGUARD_TEST_PYTHON to pick an interpreter)
 * Set SQLGUARD_TEST_REAL_SRC=<root>/src to run the same checks against the real core.
 */
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const childProcess = require('child_process');
const cli = require('../lib/cli');
const m = require('../lib/mapping');

const python = process.env.SQLGUARD_TEST_PYTHON || 'python';
const srcPath = process.env.SQLGUARD_TEST_REAL_SRC || path.join(__dirname, 'stub');
const usingStub = !process.env.SQLGUARD_TEST_REAL_SRC;

const probe = childProcess.spawnSync(python, ['--version'], { encoding: 'utf8' });
if (probe.error || probe.status !== 0) {
  console.log('SKIP cli tests: "' + python + '" not runnable');
  process.exit(0);
}

const work = fs.mkdtempSync(path.join(os.tmpdir(), 'sqlguard-cli-test-'));
const marker = 'SQLGUARD_STUB_' + 'VULN'; // split so this file never matches the stub itself
const vulnFile = path.join(work, 'app.py');
const cleanFile = path.join(work, 'clean.py');
fs.writeFileSync(vulnFile, usingStub
  ? 'x = 1\nq = "' + marker + ' HIGH"\n'
  : 'import sqlite3\nfrom flask import request\ndef f(conn):\n    n = request.args["n"]\n    return conn.execute("SELECT * FROM t WHERE a = \'" + n + "\'").fetchall()\n', 'utf8');
fs.writeFileSync(cleanFile, 'print("hello")\n', 'utf8');

let passed = 0;
let failed = 0;
async function test(name, fn) {
  try { await fn(); passed++; console.log('  ok   ' + name); } catch (e) {
    failed++; console.log('  FAIL ' + name + '\n       ' + String(e && e.stack || e).split('\n').slice(0, 4).join('\n       '));
  }
}
const settings = { pythonPath: python, srcPath, workspaceFolder: work };

(async () => {
  console.log('SQLGuard CLI runner tests (' + (usingStub ? 'contract stub' : 'real core at ' + srcPath) + ')');

  await test('buildInvocation sets -m sqlguard, PYTHONPATH, cwd and UTF-8 env', () => {
    const inv = cli.buildInvocation(['scan', vulnFile, '--format', 'json'], settings);
    assert.strictEqual(inv.command, python);
    assert.deepStrictEqual(inv.args, ['-m', 'sqlguard', 'scan', vulnFile, '--format', 'json']);
    assert.strictEqual(inv.options.cwd, work);
    assert.ok(inv.options.env.PYTHONPATH.split(path.delimiter)[0] === srcPath);
    assert.strictEqual(inv.options.env.PYTHONIOENCODING, 'utf-8');
    assert.strictEqual(inv.options.shell, false);
  });

  await test('expandVariables handles ${workspaceFolder} and relative srcPath', () => {
    const inv = cli.buildInvocation(['scan', '.'], { srcPath: 'src', workspaceFolder: work, pythonPath: '${workspaceFolder}/py' });
    assert.strictEqual(inv.command, work + '/py');
    assert.strictEqual(inv.options.env.PYTHONPATH.split(path.delimiter)[0], path.join(work, 'src'));
  });

  await test('scan of a vulnerable file -> exit 1, findings mapped', async () => {
    const r = await cli.runCli(cli.buildInvocation(['scan', vulnFile, '--format', 'json'], settings), 60000);
    assert.strictEqual(r.ok, true, r.error + ' ' + r.details);
    assert.strictEqual(r.exitCode, 1);
    const mapped = m.mapReport(r.report, { threshold: 0.5 });
    assert.ok(mapped.total >= 1);
    if (usingStub) {
      const d = Array.from(mapped.byFile.values())[0].diagnostics[0];
      assert.strictEqual(d.range.startLine, 1);
      assert.strictEqual(d.severity, 'error');
      assert.ok(d.fix);
    }
  });

  await test('scan of a clean file -> exit 0, no findings', async () => {
    const r = await cli.runCli(cli.buildInvocation(['scan', cleanFile, '--format', 'json'], settings), 60000);
    assert.strictEqual(r.ok, true, r.error);
    assert.strictEqual(r.exitCode, 0);
    assert.strictEqual(r.report.findings.length, 0);
  });

  await test('missing path -> exit 2 reported as error with stderr details', async () => {
    const r = await cli.runCli(cli.buildInvocation(['scan', path.join(work, 'nope.py'), '--format', 'json'], settings), 60000);
    assert.strictEqual(r.ok, false);
    assert.strictEqual(r.exitCode, 2);
    assert.ok(r.details.length > 0);
  });

  await test('missing interpreter -> graceful error, no throw', async () => {
    const r = await cli.runCli(cli.buildInvocation(['scan', vulnFile], { pythonPath: 'definitely-not-python-xyz', workspaceFolder: work }), 10000);
    assert.strictEqual(r.ok, false);
    assert.match(r.error, /pythonPath|Could not start/);
  });

  await test('cancel() kills the run and resolves as cancelled', async () => {
    const p = cli.runCli(cli.buildInvocation(['scan', work, '--format', 'json'], settings), 60000);
    p.cancel();
    const r = await p;
    assert.ok(r.cancelled || r.ok, 'either cancelled or finished before the kill');
  });

  await test('fix --write rewrites the file, rescan is clean', async () => {
    const r = await cli.runPlain(cli.buildInvocation(['fix', vulnFile, '--write'], settings), 60000);
    assert.strictEqual(r.ok, true, r.error + ' ' + r.stderr);
    const again = await cli.runCli(cli.buildInvocation(['scan', vulnFile, '--format', 'json'], settings), 60000);
    assert.strictEqual(again.ok, true);
    if (usingStub) assert.strictEqual(again.report.findings.length, 0);
  });

  fs.rmSync(work, { recursive: true, force: true });
  console.log('\n' + passed + ' passed, ' + failed + ' failed');
  process.exitCode = failed ? 1 : 0;
})();
