// CS623 SQLGuard presentation generator (pptxgenjs, structured deck).
// Every number on the slides comes from the project's results/ and docs/ files.
const pptxgen = require("pptxgenjs");
const React = require("react");
const { renderToStaticMarkup } = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require("./apply_theme.js");

const OUT = process.argv[2] || "deck.pptx";

const THEME = {
  name: "SQLGuard Navy",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2233", lt1: "FFFFFF", dk2: "13213C", lt2: "EEF2F7",
    accent1: "E8613C", accent2: "2A3B5C", accent3: "9AA5B8", accent4: "5FC08A",
    accent5: "56627A", accent6: "D5DCE7", hlink: "2A6FDB", folHlink: "6B4FBB",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.title = "Hybrid AI and Static Analysis Framework for SQL Injection Detection and Automated Prevention";
pres.author = "Abdullah Alruwaili";
pres.subject = "CS623 class presentation";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;
const NAVY = C.text2, INK = C.text1, WHITE = C.background1, TINT = C.background2;
const ACC = C.accent1, RAISED = C.accent2, GRAY = C.accent3, GREEN = C.accent4, MUTED = C.accent5, LINE = C.accent6;
const CODE = "Courier New";
const W = 13.333;

// ---------- layouts ----------
const footer = (dark) => ({
  text: {
    text: "Abdullah Alruwaili  ·  CS623  ·  Jouf University",
    options: { x: 0.6, y: 7.0, w: 7, h: 0.3, fontSize: 10, color: dark ? GRAY : MUTED, margin: 0 },
  },
});
pres.defineSlideMaster({
  title: "TITLE",
  background: { color: NAVY },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.75, y: 1.35, w: 7.55, h: 2.9, fontSize: 36, bold: true, color: WHITE, valign: "bottom", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "subtitle", type: "body", x: 0.75, y: 4.45, w: 7.55, h: 0.9, fontSize: 18, color: ACC, valign: "top", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "byline", type: "body", x: 0.75, y: 5.45, w: 7.55, h: 1.2, fontSize: 16, color: C.accent6, valign: "top", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: WHITE },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 12.13, h: 0.85, fontSize: 32, bold: true, color: NAVY, valign: "middle", margin: 0 }, text: "" } },
    footer(false),
  ],
  slideNumber: { x: 12.23, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: MUTED, align: "right" },
});
pres.defineSlideMaster({
  title: "CONTENT_DARK",
  background: { color: NAVY },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 12.13, h: 0.85, fontSize: 32, bold: true, color: WHITE, valign: "middle", margin: 0 }, text: "" } },
    footer(true),
  ],
  slideNumber: { x: 12.23, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: GRAY, align: "right" },
});

// ---------- helpers ----------
async function icon(name, hex, size = 256) {
  const svg = renderToStaticMarkup(React.createElement(fa[name], { color: "#" + hex, size }));
  const buf = await sharp(Buffer.from(svg)).resize(size, size).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}
let objN = 0;
const nm = (p) => `${p}-${++objN}`;
function box(s, x, y, w, h, fill, opts = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, rectRadius: opts.r ?? 0.08, fill: { color: fill, transparency: opts.transparency ?? 0 },
    line: opts.line ? { color: opts.line, width: opts.lineW ?? 1 } : { type: "none" },
    shadow: opts.shadow ? { type: "outer", color: "1B2233", opacity: 0.12, blur: 6, offset: 2, angle: 90 } : undefined,
    objectName: nm(opts.name || "card"),
  });
}
async function iconCircle(s, name, x, y, d, circle = ACC, glyph = "FFFFFF") {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: circle }, line: { type: "none" }, objectName: nm("icon-circle") });
  const pad = d * 0.25;
  s.addImage({ data: await icon(name, glyph), x: x + pad, y: y + pad, w: d - 2 * pad, h: d - 2 * pad, objectName: nm("icon"), altText: name.replace(/^Fa/, "") + " icon" });
}
function numCircle(s, n, x, y, d, fill = ACC, color = WHITE, size = 16) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { type: "none" }, objectName: nm("num") });
  s.addText(String(n), { x, y, w: d, h: d, align: "center", valign: "middle", fontSize: size, bold: true, color, margin: 0, isTextBox: true, objectName: nm("num-text") });
}
function txt(s, text, o) {
  s.addText(text, Object.assign({ isTextBox: true, margin: 0, valign: "top", color: INK, fontSize: 16, objectName: nm("text") }, o));
}
function arrow(s, x1, y1, x2, y2, color = MUTED) {
  const o = { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), line: { color, width: 2, endArrowType: "triangle" }, objectName: nm("arrow") };
  if (y2 < y1) o.flipV = true;
  if (x2 < x1) o.flipH = true;
  s.addShape(pres.shapes.LINE, o);
}
const cite = (t) => ({ text: t, options: { fontSize: 11, color: MUTED } });
const sec = (title) => pres.addSection({ title });
function slide(layout, section, title) {
  const s = pres.addSlide({ masterName: layout, sectionTitle: section });
  if (title) s.addText(title, { placeholder: "title" });
  return s;
}

(async () => {
  // =========================== 1. TITLE ===========================
  sec("Introduction");
  {
    const s = slide("TITLE", "Introduction");
    s.addText("Hybrid AI and Static Analysis Framework for SQL Injection Detection and Automated Prevention", { placeholder: "title" });
    s.addText("SQLGuard: detect, repair and block SQL injection in Python, Java and JavaScript", { placeholder: "subtitle" });
    s.addText([
      { text: "Abdullah Alruwaili", options: { bold: true, color: WHITE, breakLine: true } },
      { text: "CS623 · Instructor: Dr. Hedi Hamdi", options: { breakLine: true } },
      { text: "Jouf University" },
    ], { placeholder: "byline" });
    // code-card motif
    box(s, 8.75, 1.65, 4.0, 3.9, RAISED, { name: "code-card" });
    txt(s, [
      { text: "# before", options: { color: GRAY, breakLine: true } },
      { text: "conn.execute(f\"SELECT id FROM", options: { color: ACC, breakLine: true } },
      { text: "  users WHERE name = '{name}'\")", options: { color: ACC, breakLine: true } },
      { text: " ", options: { breakLine: true } },
      { text: "# after: SQLGuard fix", options: { color: GRAY, breakLine: true } },
      { text: "conn.execute('SELECT id FROM", options: { color: GREEN, breakLine: true } },
      { text: "  users WHERE name = ?',", options: { color: GREEN, breakLine: true } },
      { text: "  (name,))", options: { color: GREEN } },
    ], { x: 9.0, y: 1.9, w: 3.6, h: 3.45, fontFace: CODE, fontSize: 14, valign: "middle", paraSpaceAfter: 2 });
    s.addNotes(
      "Good morning. My project asks a simple question: can we combine classic static analysis with machine learning so that SQL injection is not only detected, but also repaired automatically and blocked at runtime? " +
      "The result is a framework I call SQLGuard. It analyses Python, Java and JavaScript code, scores every SQL call with a static taint score and a learned score, rewrites vulnerable calls into parameterized queries, and can wrap a database connection to block injected queries before they reach PostgreSQL, MySQL or SQLite. " +
      "The card on the right is the whole idea in four lines: an f-string query that an attacker can break out of, and the parameterized version that SQLGuard generates. " +
      "I will cover the motivation, the design, the evaluation on the OWASP Benchmark and real applications, and the lessons for secure development pipelines."
    );
  }

  // =========================== 2. MOTIVATION ===========================
  sec("Motivation");
  {
    const s = slide("CONTENT", "Motivation", "SQL injection is still a top-tier risk");
    const tiles = [
      ["#3 → #5", "Injection in the OWASP Top 10, 2021 → 2025", "tested in 94% → 100% of applications", "owasp2021a03 · owasp2025a05"],
      ["62,445", "CVEs mapped to Injection in OWASP 2025, the most of any category", "more than 14k for SQL injection alone", "owasp2025a05"],
      ["#2", "CWE-89 in the 2025 CWE Top 25", "up one place from #3", "cwetop25_2025"],
      ["36% vs 7%", "of study participants wrote SQLi-vulnerable code with vs. without an AI assistant", "", "perry2023users"],
    ];
    const tw = 2.85, gap = 0.243;
    tiles.forEach(([big, label, sub, key], i) => {
      const x = 0.6 + i * (tw + gap);
      box(s, x, 1.4, tw, 3.05, TINT, { name: "stat-tile" });
      txt(s, big, { x: x + 0.22, y: 1.6, w: tw - 0.44, h: 0.8, fontSize: 36, bold: true, color: i === 3 ? ACC : NAVY, fontFace: undefined, valign: "middle" });
      txt(s, label, { x: x + 0.22, y: 2.5, w: tw - 0.44, h: 1.1, fontSize: 15, color: INK });
      if (sub) txt(s, sub, { x: x + 0.22, y: 3.55, w: tw - 0.44, h: 0.5, fontSize: 14, italic: true, color: MUTED });
      txt(s, key, { x: x + 0.22, y: 4.07, w: tw - 0.44, h: 0.28, fontSize: 10, color: MUTED });
    });
    box(s, 0.6, 4.75, 12.13, 1.95, WHITE, { line: LINE, name: "context-panel" });
    await iconCircle(s, "FaRobot", 0.85, 5.0, 0.6);
    await iconCircle(s, "FaExclamationTriangle", 0.85, 5.85, 0.6, NAVY);
    txt(s, [
      { text: "AI code assistants re-introduce it: ", options: { bold: true } },
      { text: "about 40% of Copilot-generated programs were vulnerable; LLM apps add a new prompt-to-SQL channel. " },
      cite("pearce2022asleep · pedro2025p2sql"),
    ], { x: 1.65, y: 4.98, w: 10.85, h: 0.75, fontSize: 16, valign: "middle" });
    txt(s, [
      { text: "Governments now call it out: ", options: { bold: true } },
      { text: "CISA/FBI Secure by Design alert (March 2024) after the mass exploitation of MOVEit Transfer (CVE-2023-34362). First shown in Phrack 54, December 1998. " },
      cite("cisa2024sqli · rfp1998phrack"),
    ], { x: 1.65, y: 5.82, w: 10.85, h: 0.75, fontSize: 16, valign: "middle" });
    s.addNotes(
      "First, why work on a vulnerability that is almost thirty years old? Because it has not gone away. " +
      "In the OWASP Top 10, Injection moved from third place in 2021 to fifth in 2025, but the share of applications tested for it rose from 94 to 100 percent, and in 2025 it has the largest CVE count of any category: 62,445, with more than 14 thousand for SQL injection alone. " +
      "MITRE's 2025 CWE Top 25 actually moved CWE-89 up, to rank two. " +
      "And there is a new driver: AI code assistants. In Perry and colleagues' user study, 36 percent of participants with an assistant wrote injectable SQL, against 7 percent without one; Pearce found about 40 percent of Copilot programs vulnerable. " +
      "After MOVEit, CISA and the FBI issued a joint alert asking vendors to eliminate this class entirely. So the problem is current, and AI makes it more urgent."
    );
  }

  // =========================== 3. LIMITS OF DEFENCES ===========================
  {
    const s = slide("CONTENT", "Motivation", "Traditional defences each leave a gap");
    const cards = [
      ["FaKey", "Prepared statements", "Parameter markers carry data values only, not table or column names or ASC/DESC. A dynamic ORDER BY needs an allow-list.", "owaspsqlicheatsheet"],
      ["FaFilter", "Escaping", "OWASP 2025 calls escaping \"error-prone and not robust\"; the cheat sheet strongly discourages manual escaping.", "owasp2025a05 · owaspsqlicheatsheet"],
      ["FaLayerGroup", "Validation and ORMs", "ORMs help only inside the query builder: raw(), text() and execute(f\"…\") pass SQL through unchecked.", "djangorawsql · codeql_pysqli"],
      ["FaHistory", "Stored procedures, second order", "Binding protects the call, not dynamic SQL built inside the procedure. Stored payloads strike later: 159 second-order bugs in six apps.", "cwe89 · dahse2014second"],
    ];
    const cw = 5.94, ch = 2.3;
    for (let i = 0; i < 4; i++) {
      const [ic, head, body, key] = cards[i];
      const x = 0.6 + (i % 2) * (cw + 0.25), y = 1.4 + Math.floor(i / 2) * (ch + 0.25);
      box(s, x, y, cw, ch, TINT, { name: "defence-card" });
      await iconCircle(s, ic, x + 0.25, y + 0.25, 0.62);
      txt(s, head, { x: x + 1.05, y: y + 0.25, w: cw - 1.3, h: 0.62, fontSize: 20, bold: true, color: NAVY, valign: "middle" });
      txt(s, body, { x: x + 0.25, y: y + 1.0, w: cw - 0.5, h: 1.0, fontSize: 16 });
      txt(s, key, { x: x + 0.25, y: y + ch - 0.33, w: cw - 0.5, h: 0.25, fontSize: 10, color: MUTED });
    }
    txt(s, [
      { text: "Takeaway: ", options: { bold: true, color: ACC } },
      { text: "the correct fixes are known; the hard part is applying them everywhere, including identifiers and generated SQL." },
    ], { x: 0.6, y: 6.4, w: 12.13, h: 0.45, fontSize: 17, valign: "middle" });
    s.addNotes(
      "The second objective of the brief asks us to evaluate the traditional mitigations. Each one is correct, but each has a gap. " +
      "Prepared statements only bind values. You cannot bind a table name, a column name, or ASC and DESC, so dynamic sorting still ends up concatenated unless you use an allow-list. " +
      "Escaping is described by OWASP itself as error-prone and not robust. " +
      "ORMs are safe only while developers stay in the query builder; the raw and text escape hatches pass SQL straight through. " +
      "Stored procedures protect the call but not dynamic SQL inside them, and second-order injection stores a payload first and fires later; Dahse and Holz found 159 such bugs in six applications. " +
      "So the defences exist. What fails is consistent application. That is exactly where automated detection, automatic repair and a runtime backstop can help."
    );
  }

  // =========================== 4. PROBLEM & OBJECTIVES ===========================
  {
    const s = slide("CONTENT", "Motivation", "Research question and objectives");
    box(s, 0.6, 1.35, 12.13, 1.35, NAVY, { name: "rq-card" });
    txt(s, [
      { text: "Research question  ", options: { bold: true, color: ACC } },
      { text: "Can combining precise static taint analysis with a learned model (i) detect SQLi in Python, Java and JavaScript more accurately than conventional analysers, (ii) repair it automatically and correctly, and (iii) fit a DevSecOps workflow at development time and runtime with acceptable overhead?", options: { color: WHITE } },
    ], { x: 0.9, y: 1.43, w: 11.55, h: 1.2, fontSize: 17, valign: "middle" });
    const objs = [
      ["Evolution and persistence of SQLi", "OWASP 2021/2025, CWE Top 25, AI-generated code"],
      ["Limits of traditional mitigations", "gap analysis + keyword-review, Bandit and Semgrep baselines"],
      ["AI-assisted scanner and sanitizer", "static taint + TF-IDF/CodeBERT hybrid, automatic parameterization"],
      ["Integration into the workflow", "VS Code extension, pre-commit, CI/SARIF, runtime DB-API guard"],
      ["Accuracy, FP/FN, overhead", "OWASP Benchmark, real apps, runtime query corpus, latency"],
      ["Best practices and guidelines", "guidelines for AI-driven development pipelines"],
    ];
    const ow = 3.88, oh = 1.78, g = 0.245;
    objs.forEach(([h, b], i) => {
      const x = 0.6 + (i % 3) * (ow + g), y = 2.95 + Math.floor(i / 3) * (oh + 0.2);
      box(s, x, y, ow, oh, TINT, { name: "objective" });
      numCircle(s, i + 1, x + 0.2, y + 0.22, 0.5);
      txt(s, h, { x: x + 0.85, y: y + 0.17, w: ow - 1.0, h: 0.6, fontSize: 16, bold: true, color: NAVY, valign: "middle" });
      txt(s, [{ text: "→ ", options: { color: ACC, bold: true } }, { text: b }], { x: x + 0.2, y: y + 0.88, w: ow - 0.4, h: 0.8, fontSize: 15 });
    });
    s.addNotes(
      "This leads to the research question at the top: can a framework that combines static taint analysis with a learned model detect SQL injection better than conventional analysers, repair it correctly, and fit into a DevSecOps workflow with acceptable overhead? " +
      "The six tiles are the six objectives in the project brief, and the arrow shows where each one is answered. " +
      "Objectives one and two are the literature and gap analysis you just saw, plus three baselines that represent conventional practice: Semgrep, Bandit, and a keyword review that imitates a manual reviewer. " +
      "Objective three is the hybrid detector and the automatic fixer. Objective four is the IDE, pre-commit, CI and runtime integration. " +
      "Objective five is the evaluation: accuracy, false positives and negatives, and latency. Objective six is the set of guidelines at the end."
    );
  }

  // =========================== 5. RELATED WORK ===========================
  {
    const s = slide("CONTENT", "Motivation", "Related work: where SQLGuard fits");
    const hdr = ["Family", "Representative work", "Stage", "Main weakness", "Auto-fix"];
    const rows = [
      ["Pattern / AST linters", "Bandit B608, FindSecBugs", "IDE / CI", "no data flow, many FPs", "no"],
      ["Static taint (SAST)", "CodeQL, Semgrep, SonarQube", "IDE / CI", "free tools find 12.7% of real Java vulns; paid inter-procedural tiers", "suggestions"],
      ["Runtime structure checks", "AMNESIA, SQLCheck, CANDID, WASP", "runtime", "no code location to fix", "no"],
      ["Payload ML / WAF", "MVC-BiCNN, OWASP CRS", "HTTP edge", "evaded by WAF-A-MoLE", "no"],
      ["Code DL detectors", "Devign, LineVul, CodeBERT", "IDE / CI", "C/C++ data; F1 68.26% → 3.09% on PrimeVul", "no"],
      ["Hybrid static + ML", "WAP, Shar et al., IRIS", "IDE / CI", "PHP only / needs traces / LLM cost", "WAP: sanitizers"],
      ["SQLGuard (this work)", "AST taint + TF-IDF/CodeBERT + rewrite + runtime guard", "IDE, CI and runtime", "intra-file analysis", "yes"],
    ];
    const head = hdr.map((t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: NAVY } } }));
    const body = rows.map((r, i) => r.map((t) => ({
      text: t,
      options: i === rows.length - 1 ? { bold: true, color: NAVY, fill: { color: "FBE3DA" } } : { color: INK, fill: { color: i % 2 ? TINT : WHITE } },
    })));
    s.addTable([head, ...body], {
      x: 0.6, y: 1.35, w: 12.13, colW: [2.35, 3.35, 1.75, 3.5, 1.18], fontSize: 14, valign: "middle",
      border: { type: "solid", pt: 0.75, color: LINE }, rowH: 0.52, margin: [0.04, 0.1, 0.04, 0.1], objectName: "related-work-table",
    });
    txt(s, [
      { text: "Gap: ", options: { bold: true, color: ACC } },
      { text: "no open, reproducible framework for Python, Java and JavaScript combines AST taint tracking, a learned second opinion, deterministic rewriting to parameterized queries and a runtime structure guard." },
    ], { x: 0.6, y: 5.75, w: 12.13, h: 0.7, fontSize: 16 });
    txt(s, "Sources: bandit_b608 · findsecbugs · codeql_pysqli · semgrep_taint · sonarqube_security · li2023sast · halfond2005amnesia · su2006essence · bandhakavi2007candid · halfond2008wasp · kakisim2024mvc · owaspcrs · demetrio2020wafamole · zhou2019devign · fu2022linevul · feng2020codebert · ding2025primevul · medeiros2016wap · shar2013hybrid · li2025iris",
      { x: 0.6, y: 6.48, w: 12.13, h: 0.45, fontSize: 10, color: MUTED });
    s.addNotes(
      "Here is how the work sits in the literature, grouped into six families. " +
      "Pattern linters like Bandit have no data flow, so they flag safe constant strings and miss flows through helpers. " +
      "Taint-based SAST tools are better, but Li and colleagues found free Java tools detect only 12.7 percent of real vulnerabilities, and the inter-procedural features of Semgrep and SonarQube sit in paid tiers. " +
      "Runtime systems like AMNESIA and WASP block attacks very well, but they do not tell the developer which line to fix. Payload classifiers and WAFs are evaded by tools like WAF-A-MoLE. " +
      "Deep-learning detectors are trained on C and C++ data with almost no CWE-89, and they collapse on realistic splits: 68 to 3 percent F1 on PrimeVul. " +
      "The closest prior work is WAP, a hybrid for PHP that inserts sanitizers. SQLGuard is the only row that covers IDE, CI and runtime and rewrites to parameterized queries."
    );
  }

  // =========================== 6. ARCHITECTURE ===========================
  sec("Framework");
  {
    const s = slide("CONTENT", "Framework", "SQLGuard architecture");
    box(s, 0.6, 1.3, 12.13, 3.45, TINT, { name: "dev-lane" });
    txt(s, "DEVELOPMENT TIME", { x: 0.85, y: 1.4, w: 4, h: 0.3, fontSize: 12, bold: true, color: MUTED, charSpacing: 2 });
    const node = (x, y, w, h, text, fill, color, name) => {
      box(s, x, y, w, h, fill, { line: fill === WHITE ? LINE : undefined, name });
      txt(s, text, { x: x + 0.08, y, w: w - 0.16, h, fontSize: 14, color, align: "center", valign: "middle" });
    };
    const B = (t) => ({ text: t, options: { bold: true, breakLine: true } });
    node(0.85, 1.85, 1.85, 2.6, [B("Source code"), { text: "Python · Java · JavaScript" }], WHITE, INK, "node-source");
    node(3.1, 1.85, 2.35, 2.6, [B("Language front-end"), { text: "AST + taint lattice + SQL sinks" }], NAVY, WHITE, "node-frontend");
    node(5.85, 1.85, 2.0, 0.95, [B("Static score s"), { text: "construction × taint" }], WHITE, INK, "node-static");
    node(5.85, 3.5, 2.0, 0.95, [B("Program slice"), { text: "backward, per sink" }], WHITE, INK, "node-slice");
    node(8.25, 3.5, 2.05, 0.95, [B("ML scorer m"), { text: "TF-IDF LR / CodeBERT" }], WHITE, INK, "node-ml");
    node(8.25, 1.85, 2.05, 0.95, [B("Fusion h"), { text: "certainty-gated" }], ACC, WHITE, "node-fusion");
    node(10.65, 1.85, 1.85, 0.95, [B("Fixer"), { text: "parameterize · allow-list" }], NAVY, WHITE, "node-fixer");
    node(10.65, 3.5, 1.85, 0.95, [B("Report + fix"), { text: "VS Code · hook · SARIF" }], WHITE, INK, "node-out");
    arrow(s, 2.7, 3.15, 3.1, 3.15);
    arrow(s, 5.45, 2.325, 5.85, 2.325);
    arrow(s, 5.45, 3.975, 5.85, 3.975);
    arrow(s, 7.85, 2.325, 8.25, 2.325);
    arrow(s, 7.85, 3.975, 8.25, 3.975);
    arrow(s, 9.275, 3.5, 9.275, 2.8);
    arrow(s, 10.3, 2.325, 10.65, 2.325);
    arrow(s, 11.575, 2.8, 11.575, 3.5);

    box(s, 0.6, 4.95, 12.13, 1.85, TINT, { name: "run-lane" });
    txt(s, "RUN TIME  ·  GuardedConnection wraps any DB-API 2.0 connection", { x: 0.85, y: 5.05, w: 9, h: 0.3, fontSize: 12, bold: true, color: MUTED, charSpacing: 2 });
    node(0.85, 5.55, 1.85, 0.95, [B("Application"), { text: "sends SQL" }], WHITE, INK, "node-app");
    box(s, 3.1, 5.45, 6.6, 1.15, NAVY, { name: "guard" });
    const chips = [["Skeleton allow-list", 3.25], ["10 lexical heuristics", 5.45], ["ML on masked SQL", 7.65]];
    chips.forEach(([t, x], i) => {
      box(s, x, 5.6, 1.9, 0.85, RAISED, { name: "guard-stage" });
      txt(s, t, { x: x + 0.05, y: 5.6, w: 1.8, h: 0.85, fontSize: 14, color: WHITE, align: "center", valign: "middle", bold: true });
      if (i < 2) arrow(s, x + 1.9, 6.025, x + 2.2, 6.025, GRAY);
    });
    node(10.1, 5.55, 2.4, 0.95, [B("Database"), { text: "PostgreSQL · MySQL · SQLite" }], WHITE, INK, "node-db");
    arrow(s, 2.7, 6.025, 3.1, 6.025);
    arrow(s, 9.7, 6.025, 10.1, 6.025);
    s.addNotes(
      "This is the whole system on one slide. The top lane is development time. A language front-end parses each file and runs a taint analysis inside each function, finding every SQL sink, meaning any call that hands SQL text to a database API. " +
      "For each sink it produces two things: a static score from how the query was built and how tainted its inputs are, and a backward program slice. " +
      "The slice goes to a learned scorer, either TF-IDF with logistic regression or a fine-tuned CodeBERT. The fusion step combines the two scores, and vulnerable sinks go to the fixer, which produces a validated rewrite. " +
      "Results reach developers through VS Code, a pre-commit hook and SARIF in CI. " +
      "The bottom lane is runtime: a wrapper around the database connection checks each statement in three stages, cheapest first, before it reaches the database."
    );
  }

  // =========================== 7. STATIC FRONT-END ===========================
  {
    const s = slide("CONTENT", "Framework", "Static front-end: taint lattice and score");
    txt(s, "Taint lattice (low → high)", { x: 0.6, y: 1.35, w: 5.6, h: 0.4, fontSize: 18, bold: true, color: NAVY });
    const levels = [
      ["source", "request.args · getParameter · req.query · input()", 0],
      ["param", "function parameter (caller may pass user data)", 30],
      ["unknown", "non-constant of unknown origin", 55],
      ["sanitized", "int(x) · Integer.parseInt · allow-list guard", 75],
      ["none", "constants only", 90],
    ];
    levels.forEach(([lv, ex, tr], i) => {
      const y = 1.9 + i * 0.68;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y, w: 1.45, h: 0.54, rectRadius: 0.08, fill: { color: ACC, transparency: tr }, line: { type: "none" }, objectName: nm("taint-level") });
      txt(s, lv, { x: 0.6, y, w: 1.45, h: 0.54, fontSize: 15, bold: true, align: "center", valign: "middle", color: tr < 50 ? WHITE : INK });
      txt(s, ex, { x: 2.2, y, w: 4.0, h: 0.54, fontSize: 14, valign: "middle" });
    });
    txt(s, "Strong updates in straight-line code, weak (merging) updates in branches and loops: a variable overwritten with a constant on every path becomes clean.",
      { x: 0.6, y: 5.4, w: 5.6, h: 0.95, fontSize: 14, color: MUTED });

    txt(s, "Static score s = f(construction, taint)", { x: 6.75, y: 1.35, w: 6.0, h: 0.4, fontSize: 18, bold: true, color: NAVY });
    const tbl = [
      ["constant / parameterized", 0.02, 0.02, 0.02, 0.02, 0.02],
      ["unresolved", 0.05, 0.10, 0.35, 0.55, 0.75],
      ["dynamic (concat, f-string…)", 0.08, 0.22, 0.50, 0.82, 0.95],
    ];
    const heat = (v) => { // white -> accent1 blend, hex (computed heatmap tint)
      const a = [0xE8, 0x61, 0x3C], t = Math.min(1, v);
      return a.map((c) => Math.round(255 + (c - 255) * t).toString(16).padStart(2, "0")).join("").toUpperCase();
    };
    const head = ["construction \\ taint", "none", "sanit.", "unknown", "param", "source"].map((t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: NAVY }, align: "center", fontSize: 13 } }));
    head[0].options.align = "left";
    const rows = tbl.map((r) => [
      { text: r[0], options: { color: INK, fill: { color: TINT } } },
      ...r.slice(1).map((v) => ({ text: v.toFixed(2), options: { align: "center", color: v >= 0.5 ? WHITE : INK, bold: v >= 0.5, fill: { color: heat(v) } } })),
    ]);
    s.addTable([head, ...rows], { x: 6.75, y: 1.9, w: 5.98, colW: [1.73, 0.85, 0.85, 0.85, 0.85, 0.85], fontSize: 14, rowH: 0.6, valign: "middle", border: { type: "solid", pt: 0.75, color: LINE }, margin: [0.04, 0.04, 0.04, 0.06], objectName: "score-table" });
    txt(s, [
      { text: "Tainted identifier ", options: { bold: true } },
      { text: "(ORDER BY, FROM, ASC/DESC): s ≥ 0.88", options: { breakLine: true } },
      { text: "Precision: ", options: { bold: true } },
      { text: "constant folding of conditions and switch selectors · List / Map / StringBuilder models · same-file method summaries" },
    ], { x: 6.75, y: 4.45, w: 5.98, h: 1.45, fontSize: 14, paraSpaceAfter: 6 });
    const langs = [["Python", "ast"], ["Java", "javalang"], ["JavaScript", "esprima"]];
    langs.forEach(([l, p], i) => {
      const x = 6.75 + i * 2.04;
      box(s, x, 5.98, 1.9, 0.5, TINT, { name: "lang-chip" });
      txt(s, [{ text: l + " ", options: { bold: true, color: NAVY } }, { text: p, options: { fontFace: CODE, fontSize: 13, color: MUTED } }], { x, y: 5.98, w: 1.9, h: 0.5, fontSize: 14, align: "center", valign: "middle" });
    });
    s.addNotes(
      "Let me open up the static front-end. Every value carries a taint level from a five-level lattice. At the bottom are constants; above them sanitized values that passed a cast like int or a validation guard; then values of unknown origin; then function parameters, since a caller may pass user data; and at the top, direct sources like request.args or req.query. " +
      "Taint propagates through assignments, string operations, containers and builders. Updates are strong in straight-line code and weak inside branches, so a variable overwritten with a constant on every path really becomes clean. " +
      "The static score is then a simple lookup: how the SQL text was built, against the taint level. A parameterized or constant query scores 0.02 whatever the taint; a dynamic query fed directly by a source scores 0.95. " +
      "A tainted value in an identifier position, like ORDER BY, is raised to at least 0.88. Constant folding and collection models are what let us pass the OWASP Benchmark's false-positive traps."
    );
  }

  // =========================== 8. ML + FUSION ===========================
  {
    const s = slide("CONTENT", "Framework", "Learned second opinion and certainty-gated fusion");
    box(s, 0.6, 1.35, 6.4, 2.45, NAVY, { name: "equation-card" });
    txt(s, [
      { text: "h = s", options: { bold: true, color: WHITE, fontSize: 26 } },
      { text: "   if the SQL text is constant or parameterized", options: { color: GRAY, fontSize: 15, breakLine: true } },
      { text: "h = w·s + (1 − w)·m", options: { bold: true, color: WHITE, fontSize: 26 } },
      { text: "   otherwise", options: { color: GRAY, fontSize: 15, breakLine: true } },
      { text: "w = 0.5 · report the sink when h ≥ 0.5", options: { color: ACC, fontSize: 17, bold: true } },
    ], { x: 0.9, y: 1.5, w: 5.9, h: 2.15, valign: "middle", fontFace: "Cambria", paraSpaceAfter: 8 });
    txt(s, "What the gate means in practice", { x: 0.6, y: 4.05, w: 6.4, h: 0.4, fontSize: 18, bold: true, color: NAVY });
    const ex = [["s = 0.95", "direct source: reported unless the model is sure it is safe (m < 0.05)"], ["s = 0.82", "parameter flow: reported when m ≥ 0.18"], ["s = 0.50", "unknown origin: the model decides"]];
    ex.forEach(([a, b], i) => {
      const y = 4.55 + i * 0.75;
      box(s, 0.6, y, 1.35, 0.6, i === 0 ? ACC : TINT, { name: "gate-chip" });
      txt(s, a, { x: 0.6, y, w: 1.35, h: 0.6, fontSize: 15, bold: true, align: "center", valign: "middle", color: i === 0 ? WHITE : NAVY });
      txt(s, b, { x: 2.1, y, w: 4.9, h: 0.6, fontSize: 15, valign: "middle" });
    });
    // right column
    const card = async (y, h, ic, head, body) => {
      box(s, 7.35, y, 5.38, h, TINT, { name: "model-card" });
      await iconCircle(s, ic, 7.55, y + 0.2, 0.55);
      txt(s, head, { x: 8.25, y: y + 0.17, w: 4.3, h: 0.6, fontSize: 17, bold: true, color: NAVY, valign: "middle" });
      txt(s, body, { x: 7.55, y: y + 0.85, w: 4.98, h: h - 0.95, fontSize: 15 });
    };
    await card(1.35, 1.5, "FaCodeBranch", "Input: program slice", "signature + statements defining the SQL variables + guarding conditions + sink; identifiers abstracted to ID");
    await card(3.0, 1.5, "FaChartLine", "TF-IDF + logistic regression (default)", "token 1–3-grams + character 3–5-grams over the normalized slice; trains in 1.1 s");
    await card(4.65, 1.5, "FaBrain", "CodeBERT, fine-tuned", "codebert-base · 3 epochs · lr 2e-5 · batch 16 · 256 tokens · 102.9 s on an RTX 3060");
    txt(s, "Training data: 7,800 synthetic slices from 65 template families; 10 families held out as an unseen test set.", { x: 7.35, y: 6.3, w: 5.38, h: 0.5, fontSize: 13, color: MUTED });
    s.addNotes(
      "The learned part gives a second opinion on each sink. Its input is not the whole file but the backward slice: the function signature, the statements that build the SQL variables, the conditions that test them, and the sink, with identifiers abstracted so the model learns patterns rather than names. " +
      "Two scorers are available: a fast TF-IDF model with logistic regression, which is the default, and a fine-tuned CodeBERT, which trains in about 103 seconds on my RTX 3060. " +
      "The fusion is the key design decision. If the SQL text is constant or parameterized, the static result is certain and the model is ignored: no statistical evidence should override the fact that untrusted data cannot reach the text. Otherwise we average the two scores with equal weight and report at 0.5. " +
      "In practice, a direct source is reported unless the model is very sure it is safe, and uncertain cases are decided by the model, for example a validation guard the rules do not recognise."
    );
  }

  // =========================== 9. AUTOMATED PREVENTION ===========================
  {
    const s = slide("CONTENT", "Framework", "Automated prevention: rewrite, then verify");
    box(s, 0.6, 1.3, 12.13, 2.2, NAVY, { name: "diff-card" });
    txt(s, [
      { text: "pygoat · dockerized_labs/sql_injection_lab/app.py  (real fix produced by SQLGuard)", options: { color: GRAY, fontSize: 12, fontFace: "Calibri", breakLine: true } },
      { text: "- f\"SELECT * FROM users WHERE username='{username}' AND password='{password}'\"", options: { color: ACC, breakLine: true } },
      { text: "+ 'SELECT * FROM users WHERE username=? AND password=?'", options: { color: GREEN, breakLine: true } },
      { text: "- result = c.execute(sql_query).fetchone()", options: { color: ACC, breakLine: true } },
      { text: "+ result = c.execute(sql_query, (username, password)).fetchone()", options: { color: GREEN } },
    ], { x: 0.85, y: 1.4, w: 11.7, h: 2.0, fontFace: CODE, fontSize: 15, valign: "middle", paraSpaceAfter: 4 });
    const rules = [
      ["Value position", "→ driver placeholder: ?, %s, $n or :pN"],
      ["Identifier position", "→ allow-list check (isidentifier / regex)"],
      ["Java Statement", "→ PreparedStatement + setObject"],
      ["Every patch", "→ re-parsed and re-scanned before it is accepted"],
    ];
    const rw = 2.86, rg = 0.23;
    rules.forEach(([h, b], i) => {
      const x = 0.6 + i * (rw + rg);
      box(s, x, 3.7, rw, 1.1, TINT, { name: "rule-chip" });
      txt(s, [{ text: h, options: { bold: true, color: NAVY, breakLine: true } }, { text: b }], { x: x + 0.15, y: 3.75, w: rw - 0.3, h: 1.0, fontSize: 14, valign: "middle" });
    });
    txt(s, "MEASURED RESULT", { x: 0.6, y: 4.98, w: 6, h: 0.3, fontSize: 12, bold: true, color: MUTED, charSpacing: 2 });
    const res = [
      ["0", "attacks still succeed after the fix in 12 executed Python cases; benign results unchanged"],
      ["243 / 254", "detected Benchmark sinks fixed: 212 bound parameters + 31 identifier guards"],
      ["6 / 6", "real-app vulnerabilities fixed: vulpy (3), dvpwa, pygoat, DVNA"],
      ["366 / 366", "synthetic JavaScript sinks fixed (Python 420 fixes, Java 246)"],
    ];
    res.forEach(([big, lab], i) => {
      const x = 0.6 + i * (rw + rg);
      box(s, x, 5.35, rw, 1.5, WHITE, { line: LINE, name: "result-tile" });
      txt(s, big, { x: x + 0.15, y: 5.4, w: rw - 0.3, h: 0.55, fontSize: 28, bold: true, color: i === 0 ? ACC : NAVY, valign: "middle" });
      txt(s, lab, { x: x + 0.15, y: 5.95, w: rw - 0.3, h: 0.85, fontSize: 13 });
    });
    s.addNotes(
      "Detection alone still leaves work for the developer, so SQLGuard rewrites the code. This diff is a real fix the tool produced on the pygoat SQL injection lab: the f-string becomes a query with two placeholders, and the values move into the parameter tuple. " +
      "The fixer is deterministic, not generative. Value positions become placeholders in the driver's own style. Identifiers, which cannot be bound, get an allow-list check, as OWASP recommends. Java Statement calls become PreparedStatements. And every patch is re-parsed and re-scanned before it is accepted. " +
      "The bottom row is the evidence. In 12 executable Python cases we ran real attacks against SQLite before and after the fix: after the fix, none succeed, and benign inputs return the same results. " +
      "On the OWASP Benchmark, 243 of the 254 detected sinks were fixed: 212 by moving values into bound parameters and 31 by guarding procedure names with an identifier check. All six vulnerabilities in the real applications were fixed."
    );
  }

  // =========================== 10. RUNTIME GUARD ===========================
  {
    const s = slide("CONTENT", "Framework", "Runtime guard: three stages, cheapest first");
    const st = [
      ["FaCheckCircle", "1  Skeleton allow-list", "Literals, numbers and placeholders → ?. Shapes seen in learn mode pass at once."],
      ["FaSearch", "2  Lexical heuristics", "10 rules: tautology, UNION SELECT, stacked statements, comments, time delays, catalog probing…"],
      ["FaBrain", "3  ML classifier", "character 1–4-gram TF-IDF + logistic regression; an unknown shape lowers the threshold by 0.1"],
    ];
    const sw = 3.75, sg = 0.44;
    for (let i = 0; i < 3; i++) {
      const x = 0.6 + i * (sw + sg);
      box(s, x, 1.35, sw, 2.45, TINT, { name: "guard-stage-card" });
      await iconCircle(s, st[i][0], x + 0.25, 1.55, 0.6, i === 0 ? NAVY : ACC);
      txt(s, st[i][1], { x: x + 1.0, y: 1.55, w: sw - 1.15, h: 0.6, fontSize: 18, bold: true, color: NAVY, valign: "middle" });
      txt(s, st[i][2], { x: x + 0.25, y: 2.3, w: sw - 0.5, h: 1.4, fontSize: 15 });
      if (i < 2) arrow(s, x + sw + 0.07, 2.575, x + sw + sg - 0.07, 2.575, ACC);
    }
    txt(s, "Stages 2 and 3 see only the literal-masked query", { x: 0.6, y: 4.05, w: 7.5, h: 0.4, fontSize: 18, bold: true, color: NAVY });
    box(s, 0.6, 4.55, 7.6, 2.2, NAVY, { name: "mask-card" });
    txt(s, [
      { text: "benign data inside a literal", options: { color: GRAY, fontFace: "Calibri", fontSize: 13, breakLine: true } },
      { text: "… WHERE note = 'tea; coffee -- union select'", options: { color: WHITE, breakLine: true } },
      { text: "→ WHERE note = ?                     allowed", options: { color: GREEN, breakLine: true } },
      { text: "injection breaks out of its literal", options: { color: GRAY, fontFace: "Calibri", fontSize: 13, breakLine: true } },
      { text: "… WHERE n = 'x' OR '1'='1'", options: { color: WHITE, breakLine: true } },
      { text: "→ WHERE n = ? OR ? = ?               blocked", options: { color: ACC } },
    ], { x: 0.85, y: 4.65, w: 7.2, h: 2.0, fontFace: CODE, fontSize: 14, valign: "middle", paraSpaceAfter: 2 });
    box(s, 8.5, 4.05, 4.23, 2.7, TINT, { name: "modes-card" });
    txt(s, "Modes", { x: 8.75, y: 4.2, w: 3.8, h: 0.4, fontSize: 18, bold: true, color: NAVY });
    const modes = [["learn", "record legitimate shapes (tests, staging)"], ["monitor", "log only"], ["enforce", "raise SQLInjectionBlocked"]];
    modes.forEach(([m, d], i) => {
      const y = 4.7 + i * 0.65;
      box(s, 8.75, y, 1.25, 0.5, i === 2 ? ACC : NAVY, { name: "mode-chip" });
      txt(s, m, { x: 8.75, y, w: 1.25, h: 0.5, fontSize: 14, bold: true, color: WHITE, align: "center", valign: "middle" });
      txt(s, d, { x: 10.1, y, w: 2.55, h: 0.5, fontSize: 14, valign: "middle" });
    });
    s.addNotes(
      "Static analysis cannot see SQL that is assembled at runtime, for example by an LLM agent, so the framework also has a runtime guard. It wraps any DB-API connection and checks each statement in three stages, cheapest first. " +
      "First, a skeleton allow-list: literals and numbers are replaced by question marks, and in learn mode we record the shapes of legitimate traffic. A known shape passes immediately, because an injection must change the structure. " +
      "Second, ten lexical heuristics, and third, a character n-gram classifier. " +
      "The important detail is that stages two and three only see the literal-masked query. Benign data that merely looks like an attack, such as 'tea; coffee -- union select' inside a string, is masked away. A real injection has to break out of its literal, so it always remains visible. " +
      "Deployment goes learn, then monitor, then enforce, where a blocked query raises an exception."
    );
  }

  // =========================== 11. DATASETS ===========================
  sec("Evaluation");
  {
    const s = slide("CONTENT", "Evaluation", "Datasets and baselines");
    const ds = [
      ["FaFlask", "Synthetic code corpus", "7,800", "functions from 65 template families (29 Python, 19 Java, 17 JavaScript); 10 families held out → 1,200 unseen; split 4,620 / 990 / 990"],
      ["FaShieldAlt", "OWASP Benchmark v1.2", "504", "Java SQLi test cases: 272 real vulnerabilities and 232 false-positive traps; score = TPR − FPR"],
      ["FaBug", "Real vulnerable apps", "46", "SQL sinks labelled by hand, 6 vulnerable, in vulpy, dvpwa, pygoat and DVNA (read as text only)"],
      ["FaDatabase", "Runtime query corpus", "4,807", "SQL statements, 2,371 attacks; split 2,095 / 348 / 2,364; 8 payload families (2 unseen by ML); 403 benign from 12 new templates"],
    ];
    const dw = 2.85, dg = 0.243;
    for (let i = 0; i < 4; i++) {
      const [ic, head, big, body] = ds[i];
      const x = 0.6 + i * (dw + dg);
      box(s, x, 1.35, dw, 4.35, TINT, { name: "dataset-tile" });
      await iconCircle(s, ic, x + 0.22, 1.55, 0.55, i === 1 ? ACC : NAVY);
      txt(s, head, { x: x + 0.22, y: 2.2, w: dw - 0.44, h: 0.65, fontSize: 17, bold: true, color: NAVY });
      txt(s, big, { x: x + 0.22, y: 2.85, w: dw - 0.44, h: 0.75, fontSize: 36, bold: true, color: i === 1 ? ACC : NAVY, valign: "middle" });
      txt(s, body, { x: x + 0.22, y: 3.7, w: dw - 0.44, h: 1.9, fontSize: 14 });
    }
    box(s, 0.6, 5.9, 12.13, 0.95, WHITE, { line: LINE, name: "baselines" });
    txt(s, [
      { text: "Baselines  ", options: { bold: true, color: ACC } },
      { text: "Semgrep 1.187 (open-source engine, SQLi rule packs) · Bandit 1.9.4 rule B608 (Python only) · keyword review, imitating a manual grep review. CodeQL and SonarQube were not run." },
    ], { x: 0.85, y: 5.9, w: 11.65, h: 0.95, fontSize: 15, valign: "middle" });
    s.addNotes(
      "Four datasets, chosen so that no single one can flatter the results. " +
      "The synthetic corpus of 7,800 functions trains the models. Ten whole template families are held out to test generalisation to patterns the model has never seen. " +
      "The OWASP Benchmark is the main external test: 504 Java SQL injection cases, 272 real and 232 deliberately safe traps, scored as true-positive rate minus false-positive rate, so a tool that flags everything scores zero. " +
      "For real code, I hand-labelled all 46 SQL sinks in four intentionally vulnerable teaching applications; six are vulnerable. They were only read as text, never executed. " +
      "The runtime query corpus has 4,807 statements, 2,371 of them attacks. The guard is tested on the 2,364-query test split, with two attack families held out from training and 403 benign queries from templates never seen while learning. " +
      "The baselines are Semgrep's open-source engine, Bandit, and a keyword review that imitates a manual reviewer."
    );
  }

  // =========================== 12. RESULTS: BENCHMARK ===========================
  {
    const s = slide("CONTENT", "Evaluation", "Results: OWASP Benchmark v1.2 SQLi (504 cases)");
    // detection.json -> B[*].benchmark_score; ordered worst (bottom) to best (top)
    const rows = [
      ["Keyword review", -0.0019, HEX.accent3],
      ["ML CodeBERT, synthetic only", -0.0298, HEX.accent3],
      ["ML TF-IDF LR, synthetic only", 0.0521, HEX.accent3],
      ["Semgrep OSS", 0.2439, HEX.accent3],
      ["Hybrid CodeBERT, synthetic", 0.2913, HEX.accent2],
      ["Hybrid LR, synthetic", 0.8144, HEX.accent2],
      ["SQLGuard static", 0.8217, HEX.dk2],
      ["Hybrid LR, adapted*", 0.8476, HEX.dk2],
      ["Hybrid CodeBERT, adapted*", 0.9136, HEX.accent1],
    ];
    const colors = rows.map((r) => r[2]);
    s.addChart(pres.charts.BAR, [{ name: "Benchmark score", labels: rows.map((r) => r[0]), values: rows.map((r) => r[1]) }], {
      x: 0.5, y: 1.3, w: 7.95, h: 5.35, barDir: "bar", barGapWidthPct: 45,
      chartColors: colors, invertedColors: colors,
      showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.000", dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
      catAxisLabelFontSize: 13, catAxisLabelColor: HEX.dk1, catAxisLabelFontFace: "+mn-lt",
      valAxisLabelFontSize: 11, valAxisLabelColor: HEX.accent5, valAxisLabelFontFace: "+mn-lt", valAxisMinVal: -0.2, valAxisMaxVal: 1.0, valAxisMajorUnit: 0.2, valAxisLabelFormatCode: "0.0",
      valGridLine: { color: "E3E7EE", size: 0.75 }, catGridLine: { style: "none" }, catAxisLineShow: false,
      showLegend: false, showTitle: true, title: "Benchmark score = TPR − FPR (higher is better)", titleFontSize: 14, titleColor: HEX.dk2, titleFontFace: "+mn-lt",
      objectName: "benchmark-score-chart", altText: "Bar chart of OWASP Benchmark score per tool",
    });
    const call = [
      ["0.9136", "Hybrid CodeBERT, domain-adapted*", "TPR 0.9265 · FPR 0.0129 · 3 false positives", ACC],
      ["0.8217", "SQLGuard static analysis alone", "TPR 0.9338 · FPR 0.1121 · 26 false positives", NAVY],
      ["0.2439", "Semgrep OSS", "TPR 0.8603 · FPR 0.6164 · 143 false positives", MUTED],
    ];
    call.forEach(([big, h, d, col], i) => {
      const y = 1.35 + i * 1.5;
      box(s, 8.75, y, 3.98, 1.35, TINT, { name: "bench-callout" });
      txt(s, big, { x: 8.95, y: y + 0.1, w: 1.55, h: 0.6, fontSize: 28, bold: true, color: col, valign: "middle" });
      txt(s, h, { x: 10.5, y: y + 0.1, w: 2.13, h: 0.6, fontSize: 14, bold: true, color: NAVY, valign: "middle" });
      txt(s, d, { x: 8.95, y: y + 0.75, w: 3.6, h: 0.5, fontSize: 13, valign: "middle" });
    });
    txt(s, "*adapted: ML also trained on in-domain Benchmark slices, evaluated by 5-fold cross-validation. ML trained only on synthetic data transfers poorly (LR 0.052, CodeBERT −0.030).",
      { x: 8.75, y: 5.85, w: 3.98, h: 1.0, fontSize: 12, color: MUTED });
    s.addNotes(
      "Now the results, starting with the OWASP Benchmark. The score is true-positive rate minus false-positive rate. " +
      "The grey bars are the baselines. Keyword review flags almost everything, so it scores about zero. Semgrep's open-source engine finds 86 percent of the vulnerabilities but also flags 62 percent of the traps, for 0.244. " +
      "SQLGuard's static analysis alone reaches 0.822: 93 percent recall with an 11 percent false-positive rate. " +
      "An honest negative result: machine learning trained only on synthetic code transfers poorly to the Benchmark; on its own it is near chance. " +
      "But when the model also sees some in-domain Benchmark slices, evaluated with five-fold cross-validation, the hybrid with CodeBERT reaches 0.914. Recall stays at 93 percent while false positives drop from 26 to 3. " +
      "So the learned model's value is as a second opinion that removes static false positives, not as a replacement."
    );
  }

  // =========================== 13. RESULTS: REAL APPS ===========================
  {
    const s = slide("CONTENT", "Evaluation", "Results: four real vulnerable applications");
    // detection.json -> C (46 sinks, 6 vulnerable); Bandit on the 45 Python sinks
    const R = [
      ["Hybrid LR (SQLGuard)", 6, 1, 0, 0.8571, 1.0, 0.9231, true],
      ["Hybrid CodeBERT (SQLGuard)", 5, 0, 1, 1.0, 0.8333, 0.9091, true],
      ["SQLGuard static", 6, 2, 0, 0.75, 1.0, 0.8571, true],
      ["Bandit B608 (45 Python sinks)", 5, 4, 0, 0.5556, 1.0, 0.7143, false],
      ["ML TF-IDF LR only", 5, 3, 1, 0.625, 0.8333, 0.7143, false],
      ["ML CodeBERT only", 5, 5, 1, 0.5, 0.8333, 0.625, false],
      ["Semgrep OSS", 2, 0, 4, 1.0, 0.3333, 0.5, false],
      ["Keyword review", 5, 10, 1, 0.3333, 0.8333, 0.4762, false],
    ];
    const head = ["Tool", "TP", "FP", "FN", "Precision", "Recall", "F1"].map((t, i) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: NAVY }, align: i ? "center" : "left" } }));
    const body = R.map((r, i) => {
      const base = { fill: { color: i === 0 ? "FBE3DA" : i % 2 ? TINT : WHITE }, color: INK, bold: i === 0 };
      return [
        { text: r[0], options: Object.assign({}, base, { color: r[7] ? NAVY : INK }) },
        ...[r[1], r[2], r[3]].map((v) => ({ text: String(v), options: Object.assign({}, base, { align: "center" }) })),
        ...[r[4], r[5]].map((v) => ({ text: v.toFixed(4), options: Object.assign({}, base, { align: "center" }) })),
        { text: r[6].toFixed(4), options: Object.assign({}, base, { align: "center", bold: true, color: i === 0 ? ACC : NAVY }) },
      ];
    });
    s.addTable([head, ...body], { x: 0.6, y: 1.35, w: 8.4, colW: [3.3, 0.7, 0.7, 0.7, 1.0, 1.0, 1.0], fontSize: 15, rowH: 0.56, valign: "middle", border: { type: "solid", pt: 0.75, color: LINE }, margin: [0.04, 0.1, 0.04, 0.1], objectName: "real-apps-table" });
    txt(s, "46 SQL sinks, 6 vulnerable · vulpy, dvpwa, pygoat, DVNA · a finding matches a sink within 10 lines before to 2 after", { x: 0.6, y: 6.5, w: 8.4, h: 0.35, fontSize: 12, color: MUTED });
    box(s, 9.3, 1.35, 3.43, 5.5, TINT, { name: "takeaways" });
    txt(s, "What it shows", { x: 9.55, y: 1.5, w: 3.0, h: 0.45, fontSize: 18, bold: true, color: NAVY });
    txt(s, [
      { text: "Hybrid LR finds all 6 vulnerabilities with 1 false alarm (F1 0.9231).", options: { bullet: true, breakLine: true } },
      { text: "Static analysis alone also finds all 6; the ML opinion removes one of its 2 false alarms.", options: { bullet: true, breakLine: true } },
      { text: "Semgrep OSS misses 4 of 6; keyword review raises 10 false alarms.", options: { bullet: true } },
    ], { x: 9.55, y: 2.05, w: 3.0, h: 4.6, fontSize: 15, paraSpaceAfter: 10 });
    s.addNotes(
      "The second test is real code: four intentionally vulnerable open-source applications in Python and JavaScript, where I labelled every SQL sink by hand, 46 in total, six of them vulnerable. " +
      "The hybrid with logistic regression finds all six with a single false alarm, an F1 of 0.923. Static analysis alone also finds all six, but with two false alarms; the learned opinion removes one of them. The CodeBERT hybrid has no false alarms but misses one. " +
      "The baselines show the two typical failure modes. Semgrep is precise but misses four of the six, mostly flows through variables and helpers. The keyword review catches five, but at the cost of ten false alarms, which is what makes developers ignore a tool. Bandit sits in between. " +
      "The sample is small, so I treat this as supporting evidence next to the Benchmark rather than a headline number."
    );
  }

  // =========================== 14. RESULTS: RUNTIME GUARD ===========================
  {
    const s = slide("CONTENT", "Evaluation", "Results: runtime guard accuracy and overhead");
    // runtime_guard.json -> configs[*] recall / fpr on 2,364 test queries
    const cfg = [
      ["Allow-list only", 1.0, 0.3317],
      ["Heuristics only", 0.9939, 0.0],
      ["ML, raw text (ablation)", 0.9774, 0.2634],
      ["ML, masked view", 0.9965, 0.0329],
      ["Full guard", 1.0, 0.0329],
    ];
    s.addChart(pres.charts.BAR, [
      { name: "Recall (attacks blocked)", labels: cfg.map((c) => c[0]), values: cfg.map((c) => c[1]) },
      { name: "False-positive rate", labels: cfg.map((c) => c[0]), values: cfg.map((c) => c[2]) },
    ], {
      x: 0.5, y: 1.3, w: 7.3, h: 5.5, barDir: "col", barGapWidthPct: 60,
      chartColors: [HEX.dk2, HEX.accent1],
      showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0000", dataLabelFontSize: 11, dataLabelColor: HEX.dk1, dataLabelFontFace: "+mn-lt",
      catAxisLabelFontSize: 12, catAxisLabelColor: HEX.dk1, catAxisLabelFontFace: "+mn-lt",
      valAxisLabelFontSize: 11, valAxisLabelColor: HEX.accent5, valAxisLabelFontFace: "+mn-lt", valAxisMinVal: 0, valAxisMaxVal: 1.1, valAxisMajorUnit: 0.2, valAxisLabelFormatCode: "0.0",
      valGridLine: { color: "E3E7EE", size: 0.75 }, catGridLine: { style: "none" },
      showLegend: true, legendPos: "b", legendFontSize: 12, legendFontFace: "+mn-lt", legendColor: HEX.dk1,
      showTitle: true, title: "2,364 test queries, 1,149 of them attacks", titleFontSize: 14, titleColor: HEX.dk2, titleFontFace: "+mn-lt",
      objectName: "guard-config-chart", altText: "Clustered bar chart of recall and false-positive rate per guard configuration",
    });
    box(s, 8.1, 1.35, 4.63, 2.05, NAVY, { name: "mask-callout" });
    txt(s, "0% vs 100%", { x: 8.35, y: 1.45, w: 4.2, h: 0.7, fontSize: 32, bold: true, color: ACC, valign: "middle" });
    txt(s, "of 311 benign queries that carry escaped attack text are blocked: ML on the masked view vs. raw text", { x: 8.35, y: 2.15, w: 4.2, h: 1.15, fontSize: 15, color: WHITE });
    txt(s, "Latency per query (3,000 queries)", { x: 8.1, y: 3.6, w: 4.63, h: 0.4, fontSize: 16, bold: true, color: NAVY });
    const hd = ["Backend", "Raw", "Guarded", "Overhead"].map((t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: NAVY }, align: "center" } }));
    const lat = [["SQLite", "378.86 µs", "401.76 µs", "+22.9 µs (6.04%)"], ["PostgreSQL 16", "826.68 µs", "872.87 µs", "+46.19 µs (5.59%)"]]
      .map((r, i) => r.map((t, j) => ({ text: t, options: { align: j ? "center" : "left", color: INK, bold: j === 3, fill: { color: i ? WHITE : TINT } } })));
    s.addTable([hd, ...lat], { x: 8.1, y: 4.05, w: 4.63, colW: [1.13, 1.0, 1.0, 1.5], fontSize: 12, rowH: 0.5, valign: "middle", border: { type: "solid", pt: 0.75, color: LINE }, margin: [0.03, 0.06, 0.03, 0.06], objectName: "latency-table" });
    txt(s, [
      { text: "End to end on PostgreSQL: ", options: { bold: true, color: NAVY } },
      { text: "an unprotected tautology leaked 1,000 rows; the guard blocked it (score 0.90)." },
    ], { x: 8.1, y: 5.75, w: 4.63, h: 1.05, fontSize: 14 });
    s.addNotes(
      "The runtime guard was tested on 2,364 held-out queries, 1,149 of them attacks. The chart compares configurations. The allow-list alone catches every attack but blocks every new legitimate query shape. Heuristics alone have no false positives but miss a few tautologies. The full guard blocks all 1,149 attacks, recall 1.0, with a 3.3 percent false-positive rate, which comes from benign queries with shapes never seen in learn mode. " +
      "The ablation in the middle is the key design result. A classifier on the raw text blocks 100 percent of the 311 benign queries that merely contain escaped attack-like text. On the masked view, it blocks none of them. " +
      "Overhead is small: about 23 microseconds per query on SQLite and 46 on PostgreSQL, around six percent, because known shapes are allowed in under five microseconds. " +
      "And in an end-to-end PostgreSQL test, an unprotected tautology leaked 1,000 rows, while the guarded connection blocked it."
    );
  }

  // =========================== 15. DEVSECOPS ===========================
  sec("Discussion");
  {
    const s = slide("CONTENT", "Discussion", "Integration into the DevSecOps pipeline");
    const st = [
      ["FaLaptopCode", "IDE", "VS Code extension", "scan on save; diagnostics with hybrid, static and ML scores; Quick Fix applies the parameterized query", "informs, never blocks"],
      ["FaGitAlt", "Pre-commit", "git hook", "scans the staged version of .py / .java / .js / .ts files and prints fix hints", "blocks the commit"],
      ["FaCogs", "CI / CD", "GitHub Actions · GitLab CI", "SARIF 2.1.0 with fix objects to code scanning; JSON report; severity gate", "fails the build on high"],
      ["FaServer", "Runtime", "GuardedConnection", "DB-API wrapper: learn → monitor → enforce; raises SQLInjectionBlocked", "blocks the query"],
    ];
    const cw = 2.8, cg = 0.31;
    for (let i = 0; i < 4; i++) {
      const [ic, stage, tool, what, gate] = st[i];
      const x = 0.6 + i * (cw + cg);
      box(s, x, 1.35, cw, 3.65, TINT, { name: "pipeline-stage" });
      await iconCircle(s, ic, x + 0.22, 1.55, 0.6, i === 3 ? ACC : NAVY);
      txt(s, stage, { x: x + 0.95, y: 1.55, w: cw - 1.1, h: 0.6, fontSize: 20, bold: true, color: NAVY, valign: "middle" });
      txt(s, tool, { x: x + 0.22, y: 2.3, w: cw - 0.44, h: 0.4, fontSize: 15, bold: true, color: ACC });
      txt(s, what, { x: x + 0.22, y: 2.75, w: cw - 0.44, h: 1.6, fontSize: 14 });
      txt(s, gate, { x: x + 0.22, y: 4.45, w: cw - 0.44, h: 0.4, fontSize: 14, italic: true, color: MUTED });
      if (i < 3) arrow(s, x + cw + 0.04, 3.175, x + cw + cg - 0.04, 3.175, ACC);
    }
    box(s, 0.6, 5.25, 6.8, 1.6, NAVY, { name: "cli-card" });
    txt(s, [
      { text: "one contract for every stage", options: { color: GRAY, fontFace: "Calibri", fontSize: 12, breakLine: true } },
      { text: "python -m sqlguard scan <path> --format sarif", options: { color: WHITE, breakLine: true } },
      { text: "python -m sqlguard fix <file> --write", options: { color: WHITE, breakLine: true } },
      { text: "exit 0 clean · 1 findings · 2 error", options: { color: GREEN } },
    ], { x: 0.85, y: 5.3, w: 6.4, h: 1.5, fontFace: CODE, fontSize: 14, valign: "middle", paraSpaceAfter: 2 });
    box(s, 7.65, 5.25, 5.08, 1.6, TINT, { name: "speed-card" });
    txt(s, [
      { text: "Scan time, OWASP Benchmark", options: { bold: true, color: NAVY, breakLine: true } },
      { text: "504 files · 45,280 LOC: static 3.29 s, TF-IDF LR 0.27 s, CodeBERT 3.11 s", options: { breakLine: true } },
      { text: "Semgrep: 57.58 s (all 2,740 test cases)", options: { color: MUTED } },
    ], { x: 7.9, y: 5.3, w: 4.7, h: 1.5, fontSize: 15, valign: "middle", paraSpaceAfter: 4 });
    s.addNotes(
      "Objective four is integration, and the design principle is: one core, four checkpoints, each stricter than the last. " +
      "In the IDE, the VS Code extension scans on save and shows the three scores; the fix is one Quick Fix away, so the cheapest moment to fix is when the code is written. " +
      "The pre-commit hook scans exactly what is staged and blocks the commit. CI runs on every push, uploads SARIF, including the fix objects, to GitHub code scanning or GitLab, and fails the build on high-severity findings. " +
      "Finally, the runtime guard covers what no static stage can see. " +
      "All stages use the same command-line contract with fixed exit codes, so a broken scanner can never pass silently. " +
      "It is fast enough for this: the whole Benchmark, 45 thousand lines, is scanned statically in about three seconds."
    );
  }

  // =========================== 16. LIMITATIONS + GUIDELINES ===========================
  {
    const s = slide("CONTENT", "Discussion", "Threats to validity and guidelines");
    box(s, 0.6, 1.35, 5.95, 5.5, TINT, { name: "threats" });
    await iconCircle(s, "FaExclamationTriangle", 0.85, 1.55, 0.55, NAVY);
    txt(s, "Threats to validity", { x: 1.55, y: 1.55, w: 4.8, h: 0.55, fontSize: 20, bold: true, color: NAVY, valign: "middle" });
    txt(s, [
      { text: "Intra-file analysis: helper classes in other files cause most remaining Benchmark false positives", options: { bullet: true, breakLine: true } },
      { text: "Synthetic data written by the rule author: in-distribution F1 = 1.0 is optimistic; held-out families give hybrid LR F1 0.9237", options: { bullet: true, breakLine: true } },
      { text: "Adapted ML needs in-domain labels; only 46 real sinks; CodeQL and SonarQube not run", options: { bullet: true, breakLine: true } },
      { text: "Not auto-fixed: Java addBatch, string-built IN lists, conditionally built queries", options: { bullet: true, breakLine: true } },
      { text: "Guard blocks 9.93% of unseen benign shapes: learn before enforce", options: { bullet: true } },
    ], { x: 0.85, y: 2.3, w: 5.5, h: 4.4, fontSize: 16, paraSpaceAfter: 10 });
    txt(s, "Guidelines for AI-driven pipelines", { x: 6.85, y: 1.45, w: 5.9, h: 0.55, fontSize: 20, bold: true, color: NAVY, valign: "middle" });
    const gl = [
      "Bind every value with placeholders; never escape by hand",
      "Map identifiers (ORDER BY, table names) to an allow-list",
      "Treat AI-generated and ORM raw SQL as untrusted sinks",
      "Gate in layers: IDE → pre-commit → CI (SARIF, fail on high)",
      "Let static certainty decide; use ML as a second opinion with in-domain labels",
      "Guard the driver: learn → monitor → enforce",
    ];
    gl.forEach((g, i) => {
      const y = 2.15 + i * 0.78;
      numCircle(s, i + 1, 6.85, y + 0.06, 0.5);
      txt(s, g, { x: 7.5, y, w: 5.23, h: 0.62, fontSize: 15, valign: "middle" });
    });
    s.addNotes(
      "Before concluding, the limits, and what I recommend. " +
      "The analysis is intra-file, so flows through helper classes in other files are approximated conservatively; that is where most remaining Benchmark false positives come from. " +
      "I wrote the synthetic corpus and the rules, so perfect in-distribution scores are optimistic; the held-out families are the fairer estimate. The adapted ML numbers need in-domain labels. The real-app set is small, and CodeQL and SonarQube were not run. Some patterns, like Java batches and IN lists, are detected but not auto-fixed. " +
      "On the right are six guidelines, which answer objective six: bind every value, allow-list identifiers, treat AI-generated and raw ORM SQL as untrusted, gate in layers, let static certainty decide with ML as a second opinion, and put a structure guard at the driver, learning before enforcing."
    );
  }

  // =========================== 17. CONCLUSION ===========================
  {
    const s = slide("CONTENT_DARK", "Discussion", "Conclusion and future work");
    const kp = [
      ["0.9136", "OWASP Benchmark score (hybrid, adapted) vs. 0.2439 for Semgrep OSS"],
      ["0.9231", "F1 on 46 real sinks; all 6 vulnerabilities fixed automatically"],
      ["1.0", "runtime guard recall, with 6.04% (SQLite) and 5.59% (PostgreSQL) overhead"],
    ];
    kp.forEach(([big, lab], i) => {
      const y = 1.45 + i * 1.35;
      box(s, 0.6, y, 6.6, 1.15, RAISED, { name: "takeaway" });
      txt(s, big, { x: 0.85, y, w: 1.9, h: 1.15, fontSize: 32, bold: true, color: ACC, valign: "middle" });
      txt(s, lab, { x: 2.8, y, w: 4.25, h: 1.15, fontSize: 16, color: WHITE, valign: "middle" });
    });
    txt(s, "Static certainty first, learning as a second opinion, deterministic repair and a runtime backstop.", { x: 0.6, y: 5.6, w: 6.6, h: 0.8, fontSize: 16, italic: true, color: C.accent6 });
    txt(s, "Future work", { x: 7.65, y: 1.45, w: 5.0, h: 0.5, fontSize: 20, bold: true, color: WHITE });
    txt(s, [
      { text: "Cross-file, inter-procedural taint analysis", options: { bullet: true, breakLine: true } },
      { text: "Real labelled CWE-89 training data (CVEfixes, CrossVul)", options: { bullet: true, breakLine: true } },
      { text: "Head-to-head with CodeQL and SonarQube; Juliet CWE-89", options: { bullet: true, breakLine: true } },
      { text: "Guard prompt-to-SQL in LLM-integrated apps", options: { bullet: true, breakLine: true } },
      { text: "Auto-fix for batches, IN lists and stored-procedure bodies", options: { bullet: true } },
    ], { x: 7.65, y: 2.05, w: 5.08, h: 3.6, fontSize: 16, color: WHITE, paraSpaceAfter: 10 });
    txt(s, "Thank you. Questions?", { x: 7.65, y: 5.75, w: 5.08, h: 0.65, fontSize: 26, bold: true, color: ACC, fontFace: "Cambria", valign: "middle" });
    s.addNotes(
      "To conclude. The research question asked whether combining static analysis with a learned model detects better, repairs correctly and fits DevSecOps. On the evidence, yes. " +
      "On the OWASP Benchmark the adapted hybrid scores 0.914, against 0.244 for Semgrep's open-source engine. On real applications it reaches an F1 of 0.923, and all six real vulnerabilities were fixed automatically. The runtime guard blocks every attack in the test set with about six percent latency overhead. " +
      "The broader lesson: let static certainty decide when it can, use machine learning as a second opinion, prefer deterministic repair, and keep a runtime backstop. " +
      "Next steps are cross-file analysis, real labelled training data, a direct comparison with CodeQL and SonarQube, and protecting prompt-to-SQL in LLM applications. " +
      "Thank you; I am happy to take questions."
    );
  }

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})().catch((e) => { console.error(e); process.exit(1); });
