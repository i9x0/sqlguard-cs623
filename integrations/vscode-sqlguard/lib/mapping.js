'use strict';
/**
 * Pure mapping layer between the SQLGuard CLI JSON contract and the editor.
 *
 * This module MUST NOT require('vscode') so it can be unit-tested with plain
 * `node test/parse.test.js`. extension.js turns the plain objects produced
 * here into vscode.Diagnostic / vscode.WorkspaceEdit instances.
 *
 * CLI contract (python -m sqlguard scan <path> --format json):
 *   { tool, version, findings: [ { file, line, col, end_line, end_col,
 *     language, rule_id, severity, message, static_score, ml_score,
 *     hybrid_score, decision, fix: { start_line, end_line, replacement,
 *     explanation } | null } ] }
 *   Lines are 1-based, columns 0-based.
 *   Exit code 0 = no findings, 1 = findings, 2 = error.
 */

/** Column used when the CLI gives no end column: "to the end of the line". */
const END_OF_LINE = 1 << 30;

/** Plain severity names; extension.js maps them onto vscode.DiagnosticSeverity. */
const SEVERITY = Object.freeze({
  ERROR: 'error',
  WARNING: 'warning',
  INFORMATION: 'information',
  HINT: 'hint',
});

const SEVERITY_MAP = Object.freeze({
  critical: SEVERITY.ERROR,
  high: SEVERITY.ERROR,
  medium: SEVERITY.WARNING,
  low: SEVERITY.INFORMATION,
  info: SEVERITY.HINT,
});

const SUPPORTED_LANGUAGE_IDS = Object.freeze([
  'python', 'java', 'javascript', 'typescript', 'javascriptreact', 'typescriptreact',
]);

const SUPPORTED_EXTENSIONS = Object.freeze(['.py', '.java', '.js', '.ts', '.jsx', '.tsx']);

class SqlguardOutputError extends Error {
  constructor(message, details) {
    super(message);
    this.name = 'SqlguardOutputError';
    this.details = details || '';
  }
}

/** Map a contract severity string to a plain editor severity name. */
function mapSeverity(severity) {
  const key = String(severity == null ? '' : severity).trim().toLowerCase();
  return SEVERITY_MAP[key] || SEVERITY.WARNING;
}

function toInt(value, fallback) {
  const n = Number(value);
  return Number.isFinite(n) ? Math.trunc(n) : fallback;
}

function fmtScore(value) {
  if (value === null || value === undefined || value === '') return 'n/a';
  const n = Number(value);
  return Number.isFinite(n) ? n.toFixed(2) : 'n/a';
}

/**
 * Parse CLI stdout into the report object. Tolerates a UTF-8 BOM and stray
 * text before/after the JSON object (e.g. a library printing a banner), but
 * the core should keep stdout pure JSON.
 */
function parseCliOutput(stdout) {
  if (typeof stdout !== 'string') {
    throw new SqlguardOutputError('SQLGuard produced no output.');
  }
  let text = stdout.replace(/^\uFEFF/, '').trim();
  if (!text) {
    throw new SqlguardOutputError('SQLGuard produced empty output.');
  }
  let report;
  try {
    report = JSON.parse(text);
  } catch (firstErr) {
    const start = text.indexOf('{');
    const end = text.lastIndexOf('}');
    if (start === -1 || end <= start) {
      throw new SqlguardOutputError('SQLGuard output is not JSON.', text.slice(0, 500));
    }
    try {
      report = JSON.parse(text.slice(start, end + 1));
    } catch (secondErr) {
      throw new SqlguardOutputError(
        'SQLGuard output is not valid JSON: ' + secondErr.message, text.slice(0, 500));
    }
  }
  if (!report || typeof report !== 'object' || Array.isArray(report)) {
    throw new SqlguardOutputError('SQLGuard JSON is not an object.');
  }
  if (!Array.isArray(report.findings)) {
    throw new SqlguardOutputError('SQLGuard JSON has no "findings" array.');
  }
  return report;
}

/**
 * Interpret a finished CLI run. Exit 0/1 with parseable JSON is success;
 * anything else is an error that the caller should log, not surface as
 * diagnostics.
 * @returns {{ok: true, report: object} | {ok: false, error: string, details: string}}
 */
function interpretRun(exitCode, stdout, stderr) {
  const err = (stderr || '').trim();
  if (exitCode !== 0 && exitCode !== 1) {
    return {
      ok: false,
      error: exitCode === 2
        ? 'SQLGuard reported an error (exit code 2).'
        : 'SQLGuard exited unexpectedly (exit code ' + exitCode + ').',
      details: err || (stdout || '').trim().slice(0, 2000),
    };
  }
  try {
    const report = parseCliOutput(stdout);
    if (exitCode === 0 && report.findings.length > 0) {
      // Not fatal: trust the JSON, but leave a trace for debugging the core.
      report._warning = 'Exit code 0 but ' + report.findings.length + ' finding(s) in JSON.';
    }
    return { ok: true, report };
  } catch (e) {
    return { ok: false, error: e.message, details: (e.details || err).slice(0, 2000) };
  }
}

/**
 * Normalise a file path into a stable map key. On Windows paths are
 * case-insensitive and may come back with either slash direction.
 */
function normalizePath(filePath, platform) {
  const p = String(filePath || '');
  const isWin = (platform || process.platform) === 'win32' || /^[A-Za-z]:[\\/]/.test(p);
  if (!isWin) return p;
  return p.replace(/\//g, '\\').replace(/^([a-zA-Z]):/, (m, d) => d.toLowerCase() + ':').toLowerCase();
}

/** Build the hover message shown for a finding. */
function buildMessage(f) {
  const scores = 'hybrid ' + fmtScore(f.hybrid_score) +
    ' | static ' + fmtScore(f.static_score) +
    ' | ml ' + fmtScore(f.ml_score);
  let msg = (f.message || 'Possible SQL injection') + '\n' + scores;
  if (f.decision) msg += ' | decision: ' + f.decision;
  if (f.fix && f.fix.explanation) msg += '\nFix available: ' + f.fix.explanation;
  return msg;
}

/**
 * Convert a contract fix into a plain, 0-based edit that replaces whole lines
 * start_line..end_line (inclusive, excluding the final line terminator).
 * The CLI's replacement is the full text of those lines; one trailing newline,
 * if present, is dropped because the original terminator is kept.
 * @returns {null | {startLine:number, endLine:number, replacement:string, explanation:string}}
 */
function fixToEdit(fix) {
  if (!fix || typeof fix !== 'object' || typeof fix.replacement !== 'string') return null;
  const startLine = toInt(fix.start_line, NaN) - 1;
  const endLine = toInt(fix.end_line, toInt(fix.start_line, NaN)) - 1;
  if (!Number.isFinite(startLine) || !Number.isFinite(endLine) || startLine < 0 || endLine < startLine) {
    return null;
  }
  return {
    startLine,
    endLine,
    replacement: fix.replacement.replace(/\r?\n$/, ''),
    explanation: String(fix.explanation || 'Apply SQLGuard fix'),
  };
}

/**
 * Map a single finding to a plain diagnostic description (0-based range).
 */
function findingToDiagnostic(f) {
  const startLine = Math.max(0, toInt(f.line, 1) - 1);
  const startCol = Math.max(0, toInt(f.col, 0));
  let endLine = Math.max(startLine, toInt(f.end_line, f.line == null ? 1 : f.line) - 1);
  let endCol = toInt(f.end_col, NaN);
  if (!Number.isFinite(endCol) || endCol < 0) endCol = END_OF_LINE;
  if (endLine === startLine && endCol <= startCol) endCol = END_OF_LINE;
  return {
    file: String(f.file || ''),
    range: { startLine, startCol, endLine, endCol },
    severity: mapSeverity(f.severity),
    message: buildMessage(f),
    code: String(f.rule_id || 'SQLI'),
    source: 'SQLGuard',
    scores: {
      hybrid: Number(f.hybrid_score),
      static: Number(f.static_score),
      ml: Number(f.ml_score),
    },
    decision: f.decision || null,
    fix: fixToEdit(f.fix),
  };
}

/**
 * Whether a finding passes the confidence threshold. Findings without a
 * numeric hybrid_score are kept (fail safe: show rather than hide).
 */
function passesThreshold(f, threshold) {
  const t = Number(threshold);
  if (!Number.isFinite(t) || t <= 0) return true;
  const raw = f.hybrid_score;
  if (raw === null || raw === undefined || raw === '') return true;
  const h = Number(raw);
  return !Number.isFinite(h) || h >= t;
}

/**
 * Turn a parsed report into diagnostics grouped by file.
 * @param {object} report parsed CLI JSON
 * @param {{threshold?: number, platform?: string}} [options]
 * @returns {{byFile: Map<string, {file: string, diagnostics: object[]}>, total: number, filtered: number}}
 */
function mapReport(report, options) {
  const opts = options || {};
  const byFile = new Map();
  let total = 0;
  let filtered = 0;
  const findings = (report && Array.isArray(report.findings)) ? report.findings : [];
  for (const f of findings) {
    if (!f || typeof f !== 'object' || !f.file) continue;
    if (!passesThreshold(f, opts.threshold)) { filtered++; continue; }
    const d = findingToDiagnostic(f);
    const key = normalizePath(d.file, opts.platform);
    if (!byFile.has(key)) byFile.set(key, { file: d.file, diagnostics: [] });
    byFile.get(key).diagnostics.push(d);
    total++;
  }
  for (const entry of byFile.values()) {
    entry.diagnostics.sort((a, b) =>
      a.range.startLine - b.range.startLine || a.range.startCol - b.range.startCol);
  }
  return { byFile, total, filtered };
}

/** Key used to find the fix belonging to a diagnostic in the code-action provider. */
function diagnosticKey(code, startLine, startCol) {
  return String(code) + '@' + startLine + ':' + startCol;
}

function isSupportedFile(filePath) {
  const lower = String(filePath || '').toLowerCase();
  return SUPPORTED_EXTENSIONS.some((ext) => lower.endsWith(ext));
}

module.exports = {
  END_OF_LINE,
  SEVERITY,
  SUPPORTED_LANGUAGE_IDS,
  SUPPORTED_EXTENSIONS,
  SqlguardOutputError,
  mapSeverity,
  parseCliOutput,
  interpretRun,
  normalizePath,
  buildMessage,
  fixToEdit,
  findingToDiagnostic,
  passesThreshold,
  mapReport,
  diagnosticKey,
  isSupportedFile,
};
