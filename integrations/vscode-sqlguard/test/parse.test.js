'use strict';
/**
 * Dependency-free tests for lib/mapping.js (the JSON -> diagnostic mapping).
 * Run with:  node test/parse.test.js
 */
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const m = require('../lib/mapping');

const fixtureText = fs.readFileSync(path.join(__dirname, 'fixture.json'), 'utf8');

let passed = 0;
let failed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
    console.log('  ok   ' + name);
  } catch (e) {
    failed++;
    console.log('  FAIL ' + name + '\n       ' + (e && e.stack ? e.stack.split('\n').slice(0, 3).join('\n       ') : e));
  }
}

console.log('SQLGuard mapping tests');

test('mapping module does not depend on vscode', () => {
  // It already loaded above in plain Node, where 'vscode' cannot resolve; also check the code (comments stripped).
  const src = fs.readFileSync(path.join(__dirname, '..', 'lib', 'mapping.js'), 'utf8')
    .replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
  assert.ok(!/require\(\s*['"]vscode['"]\s*\)/.test(src));
  assert.ok(!Object.keys(require.cache).some((k) => /[\\/]vscode[\\/]/.test(k)));
});

test('parseCliOutput parses the fixture', () => {
  const r = m.parseCliOutput(fixtureText);
  assert.strictEqual(r.tool, 'sqlguard');
  assert.strictEqual(r.findings.length, 5);
});

test('parseCliOutput tolerates BOM and banner noise around JSON', () => {
  const r = m.parseCliOutput('\uFEFFLoading model...\n' + fixtureText + '\ndone\n');
  assert.strictEqual(r.findings.length, 5);
});

test('parseCliOutput rejects empty, non-JSON and findings-less output', () => {
  assert.throws(() => m.parseCliOutput(''), m.SqlguardOutputError);
  assert.throws(() => m.parseCliOutput('Traceback (most recent call last):'), m.SqlguardOutputError);
  assert.throws(() => m.parseCliOutput('{"tool":"sqlguard"}'), /findings/);
  assert.throws(() => m.parseCliOutput('[1,2]'), m.SqlguardOutputError);
  assert.throws(() => m.parseCliOutput(undefined), m.SqlguardOutputError);
});

test('interpretRun: exit 0/1 ok, exit 2 and others are errors', () => {
  const empty = '{"tool":"sqlguard","version":"1.0.0","findings":[]}';
  assert.strictEqual(m.interpretRun(0, empty, '').ok, true);
  const one = m.interpretRun(1, fixtureText, 'some warning');
  assert.strictEqual(one.ok, true);
  assert.strictEqual(one.report.findings.length, 5);
  const two = m.interpretRun(2, '', 'FileNotFoundError: nope');
  assert.strictEqual(two.ok, false);
  assert.match(two.error, /exit code 2/);
  assert.match(two.details, /FileNotFoundError/);
  const odd = m.interpretRun(137, '', '');
  assert.strictEqual(odd.ok, false);
  assert.match(odd.error, /137/);
  const garbage = m.interpretRun(1, 'not json', '');
  assert.strictEqual(garbage.ok, false);
});

test('interpretRun flags exit 0 with findings as a warning but keeps results', () => {
  const r = m.interpretRun(0, fixtureText, '');
  assert.strictEqual(r.ok, true);
  assert.match(r.report._warning, /Exit code 0/);
});

test('severity mapping', () => {
  assert.strictEqual(m.mapSeverity('high'), 'error');
  assert.strictEqual(m.mapSeverity('HIGH'), 'error');
  assert.strictEqual(m.mapSeverity('critical'), 'error');
  assert.strictEqual(m.mapSeverity('medium'), 'warning');
  assert.strictEqual(m.mapSeverity('low'), 'information');
  assert.strictEqual(m.mapSeverity('info'), 'hint');
  assert.strictEqual(m.mapSeverity('weird-value'), 'warning');
  assert.strictEqual(m.mapSeverity(undefined), 'warning');
});

test('findingToDiagnostic converts 1-based lines to 0-based, keeps 0-based columns', () => {
  const f = JSON.parse(fixtureText).findings[0];
  const d = m.findingToDiagnostic(f);
  assert.deepStrictEqual(d.range, { startLine: 11, startCol: 4, endLine: 11, endCol: 60 });
  assert.strictEqual(d.severity, 'error');
  assert.strictEqual(d.code, 'SQLI-PY-FSTRING');
  assert.strictEqual(d.source, 'SQLGuard');
  assert.strictEqual(d.decision, 'vulnerable');
});

test('message shows hybrid, static and ml scores plus decision and fix hint', () => {
  const d = m.findingToDiagnostic(JSON.parse(fixtureText).findings[0]);
  assert.match(d.message, /^SQL query built with an f-string from user input\n/);
  assert.match(d.message, /hybrid 0\.89 \| static 0\.90 \| ml 0\.87 \| decision: vulnerable/);
  assert.match(d.message, /Fix available: Use a parameterized query/);
});

test('non-numeric scores render as n/a', () => {
  const d = m.findingToDiagnostic(JSON.parse(fixtureText).findings[4]);
  assert.match(d.message, /ml n\/a/);
});

test('missing end position extends to end of line', () => {
  const d = m.findingToDiagnostic(JSON.parse(fixtureText).findings[2]);
  assert.deepStrictEqual(d.range, { startLine: 4, startCol: 2, endLine: 4, endCol: m.END_OF_LINE });
  assert.strictEqual(d.fix, null);
});

test('zero-width range is widened to end of line', () => {
  const d = m.findingToDiagnostic(JSON.parse(fixtureText).findings[4]);
  assert.strictEqual(d.range.endCol, m.END_OF_LINE);
});

test('multi-line range is preserved', () => {
  const d = m.findingToDiagnostic(JSON.parse(fixtureText).findings[1]);
  assert.deepStrictEqual(d.range, { startLine: 19, startCol: 8, endLine: 21, endCol: 30 });
  assert.strictEqual(d.severity, 'warning');
});

test('fixToEdit: single-line fix, trailing newline dropped', () => {
  const e = m.fixToEdit(JSON.parse(fixtureText).findings[0].fix);
  assert.deepStrictEqual(e, {
    startLine: 11,
    endLine: 11,
    replacement: '    cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))',
    explanation: 'Use a parameterized query',
  });
});

test('fixToEdit: multi-line fix keeps inner newlines', () => {
  const e = m.fixToEdit(JSON.parse(fixtureText).findings[1].fix);
  assert.strictEqual(e.startLine, 19);
  assert.strictEqual(e.endLine, 21);
  assert.strictEqual(e.replacement.split('\n').length, 3);
});

test('fixToEdit rejects invalid fixes', () => {
  assert.strictEqual(m.fixToEdit(null), null);
  assert.strictEqual(m.fixToEdit({ start_line: 0, end_line: 0, replacement: 'x' }), null);
  assert.strictEqual(m.fixToEdit({ start_line: 5, end_line: 4, replacement: 'x' }), null);
  assert.strictEqual(m.fixToEdit({ start_line: 5, end_line: 5 }), null);
  assert.deepStrictEqual(m.fixToEdit({ start_line: 5, replacement: 'x\r\n' }),
    { startLine: 4, endLine: 4, replacement: 'x', explanation: 'Apply SQLGuard fix' });
});

test('mapReport groups by file (case/slash-insensitive on Windows) and applies threshold', () => {
  const report = m.parseCliOutput(fixtureText);
  const r = m.mapReport(report, { threshold: 0.5, platform: 'win32' });
  assert.strictEqual(r.total, 4);
  assert.strictEqual(r.filtered, 1); // api.js hybrid 0.3 < 0.5
  assert.strictEqual(r.byFile.size, 3); // db.py (2 findings, two spellings), Repo.java, server.js
  const db = r.byFile.get(m.normalizePath('C:\\work\\app\\db.py', 'win32'));
  assert.ok(db, 'db.py group exists');
  assert.strictEqual(db.diagnostics.length, 2);
  // sorted by position: line 3 before line 12
  assert.strictEqual(db.diagnostics[0].range.startLine, 2);
  assert.strictEqual(db.diagnostics[1].range.startLine, 11);
  // invalid fix on the line-3 finding was dropped
  assert.strictEqual(db.diagnostics[0].fix, null);
  assert.ok(db.diagnostics[1].fix);
});

test('mapReport with threshold 0 keeps everything', () => {
  const r = m.mapReport(m.parseCliOutput(fixtureText), { threshold: 0, platform: 'win32' });
  assert.strictEqual(r.total, 5);
  assert.strictEqual(r.filtered, 0);
});

test('mapReport keeps findings without numeric hybrid_score (fail safe)', () => {
  const r = m.mapReport({ findings: [{ file: '/a.py', line: 1, col: 0, hybrid_score: null }] }, { threshold: 0.9, platform: 'linux' });
  assert.strictEqual(r.total, 1);
});

test('mapReport skips malformed entries and tolerates missing findings', () => {
  const r = m.mapReport({ findings: [null, 42, { line: 3 }, { file: '/x.py', line: 2, col: 1 }] }, { platform: 'linux' });
  assert.strictEqual(r.total, 1);
  assert.strictEqual(m.mapReport({}, {}).total, 0);
  assert.strictEqual(m.mapReport(null).total, 0);
});

test('normalizePath leaves POSIX paths alone and folds Windows paths', () => {
  assert.strictEqual(m.normalizePath('/Home/A.py', 'linux'), '/Home/A.py');
  assert.strictEqual(m.normalizePath('C:/Work/A.py', 'win32'), 'c:\\work\\a.py');
  assert.strictEqual(m.normalizePath('c:\\work\\a.py', 'linux'), 'c:\\work\\a.py');
});

test('diagnosticKey is stable', () => {
  assert.strictEqual(m.diagnosticKey('SQLI-PY-FSTRING', 11, 4), 'SQLI-PY-FSTRING@11:4');
});

test('isSupportedFile', () => {
  assert.ok(m.isSupportedFile('a/b/C.JAVA'));
  assert.ok(m.isSupportedFile('x.mjs'));
  assert.ok(!m.isSupportedFile('x.ts'));
  assert.ok(!m.isSupportedFile('x.tsx'));
  assert.ok(!m.isSupportedFile('x.json'));
});

console.log('\n' + passed + ' passed, ' + failed + ' failed');
process.exitCode = failed ? 1 : 0;
