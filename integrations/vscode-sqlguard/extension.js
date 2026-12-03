'use strict';
/**
 * SQLGuard for VS Code -- zero-dependency extension.
 *
 * Shells out to the SQLGuard core (python -m sqlguard ...), turns the JSON
 * findings into diagnostics, offers Quick Fixes from each finding's `fix`
 * block, and keeps a finding count in the status bar.
 */
const vscode = require('vscode');
const path = require('path');
const mapping = require('./lib/mapping');
const cli = require('./lib/cli');

const SOURCE = 'SQLGuard';

/** @type {vscode.DiagnosticCollection} */
let collection;
/** @type {vscode.OutputChannel} */
let output;
/** @type {vscode.StatusBarItem} */
let statusItem;

/** fileKey -> { file: string, findings: object[] }  (raw CLI findings, threshold not applied) */
const rawFindings = new Map();
/** fileKey -> Map<diagnosticKey, fixEdit> */
const fixIndex = new Map();
/** fileKeys whose document changed since the last scan (fixes may be misaligned) */
const staleFiles = new Set();
/** scan target -> pending promise with .cancel() */
const inFlight = new Map();
/** fileKey -> debounce timer */
const debounceTimers = new Map();

let activeScans = 0;
let lastError = null;
let errorPopupShown = false;

// ---------------------------------------------------------------- settings

function getSettings(uri) {
  const cfg = vscode.workspace.getConfiguration('sqlguard', uri);
  const folder = (uri && vscode.workspace.getWorkspaceFolder(uri)) ||
    (vscode.workspace.workspaceFolders && vscode.workspace.workspaceFolders[0]);
  let workspaceFolder = folder ? folder.uri.fsPath : '';
  if (!workspaceFolder && uri && uri.scheme === 'file') workspaceFolder = path.dirname(uri.fsPath);
  return {
    pythonPath: cfg.get('pythonPath', ''),
    srcPath: cfg.get('srcPath', '${workspaceFolder}/src'),
    cwd: cfg.get('cwd', ''),
    threshold: cfg.get('threshold', 0.5),
    scanOnSave: cfg.get('scanOnSave', true),
    debounceMs: cfg.get('debounceMs', 600),
    timeoutMs: cfg.get('timeoutMs', 120000),
    workspaceFolder,
  };
}

function keyOf(fsPath) {
  return mapping.normalizePath(fsPath, process.platform);
}

function isSupportedDocument(doc) {
  return doc && doc.uri.scheme === 'file' &&
    (mapping.SUPPORTED_LANGUAGE_IDS.includes(doc.languageId) || mapping.isSupportedFile(doc.uri.fsPath));
}

// ---------------------------------------------------------------- logging / status

function log(line) {
  const ts = new Date().toLocaleTimeString();
  output.appendLine('[' + ts + '] ' + line);
}

function reportError(result, interactive) {
  lastError = result.error;
  log('ERROR: ' + result.error);
  if (result.details) log('  ' + result.details.split(/\r?\n/).join('\n  '));
  // Show a popup for explicit commands, and once per session for background scans.
  if (interactive || !errorPopupShown) {
    errorPopupShown = true;
    vscode.window.showErrorMessage('SQLGuard: ' + result.error, 'Show Output', 'Open Settings')
      .then((choice) => {
        if (choice === 'Show Output') output.show(true);
        if (choice === 'Open Settings') vscode.commands.executeCommand('workbench.action.openSettings', 'sqlguard');
      });
  }
  updateStatus();
}

function totalDiagnostics() {
  let n = 0;
  collection.forEach((uri, diags) => { n += diags.length; });
  return n;
}

function updateStatus() {
  if (activeScans > 0) {
    statusItem.text = '$(sync~spin) SQLGuard';
    statusItem.tooltip = 'SQLGuard: scanning...';
    statusItem.backgroundColor = undefined;
  } else if (lastError) {
    statusItem.text = '$(warning) SQLGuard: error';
    statusItem.tooltip = 'SQLGuard: ' + lastError + '\nClick to open the output channel.';
    statusItem.command = 'sqlguard.showOutput';
    statusItem.backgroundColor = new vscode.ThemeColor('statusBarItem.warningBackground');
    statusItem.show();
    return;
  } else {
    const n = totalDiagnostics();
    statusItem.text = (n > 0 ? '$(shield) SQLGuard: ' : '$(check) SQLGuard: ') + n;
    statusItem.tooltip = n > 0
      ? n + ' possible SQL injection finding(s). Click to open the Problems panel.'
      : 'SQLGuard: no findings.';
    statusItem.backgroundColor = n > 0 ? new vscode.ThemeColor('statusBarItem.errorBackground') : undefined;
  }
  statusItem.command = 'workbench.actions.view.problems';
  statusItem.show();
}

// ---------------------------------------------------------------- diagnostics

function toVscodeSeverity(sev) {
  switch (sev) {
    case mapping.SEVERITY.ERROR: return vscode.DiagnosticSeverity.Error;
    case mapping.SEVERITY.WARNING: return vscode.DiagnosticSeverity.Warning;
    case mapping.SEVERITY.INFORMATION: return vscode.DiagnosticSeverity.Information;
    default: return vscode.DiagnosticSeverity.Hint;
  }
}

function findOpenDocument(key) {
  return vscode.workspace.textDocuments.find((d) => d.uri.scheme === 'file' && keyOf(d.uri.fsPath) === key);
}

/** Re-render diagnostics for one file from its raw findings and the current threshold. */
function render(key) {
  const entry = rawFindings.get(key);
  if (!entry) return;
  const uri = vscode.Uri.file(entry.file);
  const settings = getSettings(uri);
  const mapped = mapping.mapReport({ findings: entry.findings }, { threshold: settings.threshold });
  const plain = mapped.byFile.size ? Array.from(mapped.byFile.values())[0].diagnostics : [];
  const doc = findOpenDocument(key);
  const fixes = new Map();
  const diags = plain.map((d) => {
    let range = new vscode.Range(d.range.startLine, d.range.startCol, d.range.endLine, d.range.endCol);
    if (doc) range = doc.validateRange(range);
    const diag = new vscode.Diagnostic(range, d.message, toVscodeSeverity(d.severity));
    diag.source = SOURCE;
    diag.code = d.code;
    if (d.fix) fixes.set(mapping.diagnosticKey(d.code, range.start.line, range.start.character), d.fix);
    return diag;
  });
  if (diags.length) collection.set(uri, diags);
  else collection.delete(uri);
  fixIndex.set(key, fixes);
}

function renderAll() {
  for (const key of rawFindings.keys()) render(key);
  updateStatus();
}

/** Store findings returned for a scan target, replacing old results under that target. */
function storeResults(targetPath, isDirectory, report) {
  const targetKey = keyOf(targetPath);
  const sep = process.platform === 'win32' ? '\\' : '/';
  const prefix = targetKey.endsWith(sep) ? targetKey : targetKey + sep;
  const touched = new Set();

  // Drop previous results covered by this scan.
  for (const key of Array.from(rawFindings.keys())) {
    if (key === targetKey || (isDirectory && key.startsWith(prefix))) {
      collection.delete(vscode.Uri.file(rawFindings.get(key).file));
      rawFindings.delete(key);
      fixIndex.delete(key);
      staleFiles.delete(key);
    }
  }
  for (const f of report.findings) {
    if (!f || !f.file) continue;
    const abs = path.isAbsolute(f.file) ? f.file
      : path.resolve(isDirectory ? targetPath : path.dirname(targetPath), f.file);
    const key = keyOf(abs);
    if (!rawFindings.has(key)) rawFindings.set(key, { file: abs, findings: [] });
    rawFindings.get(key).findings.push(Object.assign({}, f, { file: abs }));
    touched.add(key);
  }
  if (!isDirectory) staleFiles.delete(targetKey);
  for (const key of touched) { staleFiles.delete(key); render(key); }
}

// ---------------------------------------------------------------- scanning

async function runScan(targetPath, isDirectory, interactive) {
  const targetKey = keyOf(targetPath);
  const previous = inFlight.get(targetKey);
  if (previous) previous.cancel();

  const settings = getSettings(vscode.Uri.file(targetPath));
  const inv = cli.buildInvocation(['scan', targetPath, '--format', 'json'], settings);
  log('Running: ' + cli.describeInvocation(inv));

  const pending = cli.runCli(inv, settings.timeoutMs);
  inFlight.set(targetKey, pending);
  activeScans++;
  updateStatus();
  let result;
  try {
    result = await pending;
  } finally {
    activeScans--;
    if (inFlight.get(targetKey) === pending) inFlight.delete(targetKey);
  }
  if (result.cancelled) { updateStatus(); return null; }
  if (!result.ok) { reportError(result, interactive); return null; }

  lastError = null;
  const stderr = (result.stderr || '').trim();
  if (stderr) log('stderr: ' + stderr.split(/\r?\n/).slice(-20).join('\n  '));
  if (result.report._warning) log('WARNING: ' + result.report._warning);
  storeResults(targetPath, isDirectory, result.report);
  const shown = result.report.findings.filter((f) => mapping.passesThreshold(f, settings.threshold)).length;
  log('Scan finished: ' + result.report.findings.length + ' finding(s), ' + shown +
    ' at or above threshold ' + settings.threshold + ' (exit ' + result.exitCode + ').');
  updateStatus();
  return { total: result.report.findings.length, shown };
}

async function scanDocument(doc, interactive) {
  if (!doc || doc.uri.scheme !== 'file') {
    if (interactive) vscode.window.showWarningMessage('SQLGuard: save the file to disk before scanning.');
    return;
  }
  if (!isSupportedDocument(doc)) {
    if (interactive) vscode.window.showInformationMessage('SQLGuard supports Python, Java, JavaScript and TypeScript files.');
    return;
  }
  if (doc.isDirty && interactive) {
    vscode.window.showInformationMessage('SQLGuard scans the saved file; unsaved changes are not included.');
  }
  const r = await runScan(doc.uri.fsPath, false, interactive);
  if (r && interactive) {
    vscode.window.setStatusBarMessage('SQLGuard: ' + r.shown + ' finding(s) in ' + path.basename(doc.uri.fsPath), 4000);
  }
}

function scheduleScan(doc) {
  const key = keyOf(doc.uri.fsPath);
  const settings = getSettings(doc.uri);
  if (debounceTimers.has(key)) clearTimeout(debounceTimers.get(key));
  debounceTimers.set(key, setTimeout(() => {
    debounceTimers.delete(key);
    scanDocument(doc, false);
  }, Math.max(0, Number(settings.debounceMs) || 0)));
}

// ---------------------------------------------------------------- commands

async function cmdScanCurrentFile() {
  const editor = vscode.window.activeTextEditor;
  if (!editor) {
    vscode.window.showWarningMessage('SQLGuard: open a file to scan.');
    return;
  }
  await scanDocument(editor.document, true);
}

async function cmdScanWorkspace() {
  const folders = vscode.workspace.workspaceFolders || [];
  if (!folders.length) {
    vscode.window.showWarningMessage('SQLGuard: open a folder or workspace first.');
    return;
  }
  await vscode.window.withProgress({
    location: vscode.ProgressLocation.Notification,
    title: 'SQLGuard: scanning workspace',
    cancellable: true,
  }, async (progress, token) => {
    let total = 0;
    for (const folder of folders) {
      if (token.isCancellationRequested) break;
      progress.report({ message: folder.name });
      const cancelSub = token.onCancellationRequested(() => {
        const p = inFlight.get(keyOf(folder.uri.fsPath));
        if (p) p.cancel();
      });
      try {
        const r = await runScan(folder.uri.fsPath, true, true);
        if (r) total += r.shown;
      } finally {
        cancelSub.dispose();
      }
    }
    if (!lastError) {
      vscode.window.showInformationMessage('SQLGuard: ' + total + ' finding(s) in workspace.',
        ...(total ? ['Show Problems'] : []))
        .then((c) => { if (c) vscode.commands.executeCommand('workbench.actions.view.problems'); });
    }
  });
}

async function cmdFixAllInFile(uriArg) {
  let doc;
  if (uriArg instanceof vscode.Uri) doc = await vscode.workspace.openTextDocument(uriArg);
  else doc = vscode.window.activeTextEditor && vscode.window.activeTextEditor.document;
  if (!doc || !isSupportedDocument(doc)) {
    vscode.window.showWarningMessage('SQLGuard: open a supported, saved source file to fix.');
    return;
  }
  if (doc.isDirty) {
    const saved = await doc.save();
    if (!saved) { vscode.window.showWarningMessage('SQLGuard: could not save the file; fix aborted.'); return; }
  }
  const file = doc.uri.fsPath;
  const settings = getSettings(doc.uri);
  const inv = cli.buildInvocation(['fix', file, '--write'], settings);
  log('Running: ' + cli.describeInvocation(inv));
  activeScans++;
  updateStatus();
  let r;
  try {
    r = await cli.runPlain(inv, settings.timeoutMs);
  } finally {
    activeScans--;
  }
  if (r.stdout && r.stdout.trim()) log('fix stdout: ' + r.stdout.trim());
  if (r.stderr && r.stderr.trim()) log('fix stderr: ' + r.stderr.trim());
  if (!r.ok) { reportError({ error: r.error, details: r.stderr }, true); return; }
  log('Fix applied to ' + file + ' (exit ' + r.exitCode + '). Re-scanning.');
  // VS Code reloads a non-dirty document from disk on its own; rescan to refresh diagnostics.
  await runScan(file, false, true);
  vscode.window.setStatusBarMessage('SQLGuard: fixes applied to ' + path.basename(file), 4000);
}

// ---------------------------------------------------------------- quick fixes

class SqlguardCodeActionProvider {
  provideCodeActions(document, range, context) {
    const key = keyOf(document.uri.fsPath);
    const fixes = fixIndex.get(key);
    const actions = [];
    const ours = context.diagnostics.filter((d) => d.source === SOURCE);
    if (!ours.length) return actions;

    if (staleFiles.has(key)) {
      const rescan = new vscode.CodeAction('SQLGuard: re-scan (file changed since last scan)', vscode.CodeActionKind.QuickFix);
      rescan.command = { command: 'sqlguard.scanFile', title: 'Re-scan' };
      rescan.diagnostics = ours;
      actions.push(rescan);
      return actions;
    }

    let anyFix = false;
    for (const diag of ours) {
      const code = typeof diag.code === 'object' && diag.code ? diag.code.value : diag.code;
      const fix = fixes && fixes.get(mapping.diagnosticKey(code, diag.range.start.line, diag.range.start.character));
      if (!fix) continue;
      if (fix.startLine >= document.lineCount) continue;
      anyFix = true;
      const endLine = Math.min(fix.endLine, document.lineCount - 1);
      const replaceRange = new vscode.Range(fix.startLine, 0, endLine, document.lineAt(endLine).text.length);
      const eol = document.eol === vscode.EndOfLine.CRLF ? '\r\n' : '\n';
      const text = fix.replacement.replace(/\r?\n/g, eol);
      const action = new vscode.CodeAction('SQLGuard: ' + fix.explanation, vscode.CodeActionKind.QuickFix);
      action.edit = new vscode.WorkspaceEdit();
      action.edit.replace(document.uri, replaceRange, text);
      action.diagnostics = [diag];
      action.isPreferred = true;
      actions.push(action);
    }
    if (anyFix) {
      const all = new vscode.CodeAction('SQLGuard: fix all issues in this file', vscode.CodeActionKind.QuickFix);
      all.command = { command: 'sqlguard.fixFile', title: 'Fix all', arguments: [document.uri] };
      all.diagnostics = ours;
      actions.push(all);
    }
    return actions;
  }
}
SqlguardCodeActionProvider.providedCodeActionKinds = [vscode.CodeActionKind.QuickFix];

// ---------------------------------------------------------------- lifecycle

function activate(context) {
  collection = vscode.languages.createDiagnosticCollection('sqlguard');
  output = vscode.window.createOutputChannel('SQLGuard');
  statusItem = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left, 100);
  context.subscriptions.push(collection, output, statusItem);
  updateStatus();
  log('SQLGuard extension activated.');

  context.subscriptions.push(
    vscode.commands.registerCommand('sqlguard.scanFile', cmdScanCurrentFile),
    vscode.commands.registerCommand('sqlguard.scanWorkspace', cmdScanWorkspace),
    vscode.commands.registerCommand('sqlguard.fixFile', cmdFixAllInFile),
    vscode.commands.registerCommand('sqlguard.showOutput', () => output.show(true)),
    vscode.commands.registerCommand('sqlguard.clear', () => {
      collection.clear(); rawFindings.clear(); fixIndex.clear(); staleFiles.clear();
      lastError = null; updateStatus();
    }),

    vscode.languages.registerCodeActionsProvider(
      mapping.SUPPORTED_LANGUAGE_IDS.map((language) => ({ scheme: 'file', language })),
      new SqlguardCodeActionProvider(),
      { providedCodeActionKinds: SqlguardCodeActionProvider.providedCodeActionKinds }),

    vscode.workspace.onDidSaveTextDocument((doc) => {
      if (!isSupportedDocument(doc)) return;
      if (!getSettings(doc.uri).scanOnSave) return;
      scheduleScan(doc);
    }),

    vscode.workspace.onDidChangeTextDocument((e) => {
      if (!e.contentChanges.length || e.document.uri.scheme !== 'file') return;
      const key = keyOf(e.document.uri.fsPath);
      if (rawFindings.has(key)) staleFiles.add(key);
    }),

    vscode.workspace.onDidOpenTextDocument((doc) => {
      // Clamp ranges now that the real line lengths are known.
      const key = doc.uri.scheme === 'file' ? keyOf(doc.uri.fsPath) : null;
      if (key && rawFindings.has(key) && !staleFiles.has(key)) render(key);
      else if (isSupportedDocument(doc) && vscode.workspace.getConfiguration('sqlguard', doc.uri).get('scanOnOpen')) {
        scheduleScan(doc);
      }
    }),

    vscode.workspace.onDidChangeConfiguration((e) => {
      if (e.affectsConfiguration('sqlguard.threshold')) renderAll();
    }),

    { dispose: () => {
      for (const t of debounceTimers.values()) clearTimeout(t);
      for (const p of inFlight.values()) p.cancel();
    } }
  );

  // Files that were already open when the extension started.
  for (const editor of vscode.window.visibleTextEditors) {
    const doc = editor.document;
    if (isSupportedDocument(doc) && vscode.workspace.getConfiguration('sqlguard', doc.uri).get('scanOnOpen')) {
      scheduleScan(doc);
    }
  }
}

function deactivate() {
  for (const t of debounceTimers.values()) clearTimeout(t);
  for (const p of inFlight.values()) p.cancel();
}

module.exports = { activate, deactivate };
