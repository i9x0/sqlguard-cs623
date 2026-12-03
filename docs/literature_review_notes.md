# Literature Review Notes: SQL Injection Detection and Prevention

Prepared 2026-11-25/26 for the CS623 paper "Hybrid AI and Static Analysis Framework for SQL Injection Detection and Automated Prevention" (instructor: Dr. Hedi Hamdi).

Conventions:
- Bracketed keys such as `[feng2020codebert]` refer to entries in `paper/references.bib`.
- Numbers in quotation marks, or given with their exact decimals, were copied from the cited source. Each source and what was checked is listed in `docs/verification_log.md`.
- Text marked **(analysis)** is my own reading of the source's implications for SQLi, not a claim the authors make.
- Text marked **(unverified)** could not be confirmed at a primary source. Do not cite it as fact without re-checking.

---

## 1. OWASP Top 10 (2021 and 2025): Injection and Insecure Design

### 1.1 A03:2021 Injection `[owasp2021a03]`
- **Rank.** Third in 2021: "Injection slides down to the third position." In the 2021 edition the category also absorbs Cross-site Scripting, so CWE-79 and CWE-89 are both mapped CWEs.
- **Factors table** (exact values): CWEs mapped 33; max incidence rate 19.09%; avg incidence rate 3.37%; avg weighted exploit 7.25; avg weighted impact 7.15; max coverage 94.04%; avg coverage 47.90%; total occurrences 274,228; total CVEs 32,078.
- **Overview.** 94% of applications were tested for some form of injection.
- **Prevention text relevant to us.** The page says SQL structure names ("table names, column names, and so on") "cannot be escaped". It describes user-supplied structure names as "dangerous". This is the identifier gap that our rewriter must handle with allow-lists.

### 1.2 A04:2021 Insecure Design `[owasp2021a04]`
- A new category in 2021 that "focuses on risks related to design and architectural flaws". It calls for more threat modeling, secure design patterns and reference architectures, and for moving beyond "shift-left" coding to pre-code activities.
- **Factors:** CWEs mapped 40; max incidence 24.19%; avg incidence 3.00%; avg weighted exploit 6.46; avg weighted impact 6.78; max coverage 77.25%; avg coverage 42.51%; total occurrences 262,407; total CVEs 2,691.
- **Relevance (analysis).** Building queries by string concatenation, or letting an LLM agent emit SQL directly, is a design decision and not only a coding slip. A runtime query-structure guard is a design-level control.

### 1.3 A05:2025 Injection `[owasp2025a05]`
- **Rank.** Injection "falls two spots from #3 to #5".
- **Score table:** CWEs mapped 37; max incidence 13.77%; avg incidence 3.08%; max coverage 100.00%; avg coverage 42.93%; avg weighted exploit 7.15; avg weighted impact 4.32; total occurrences 1,404,249; total CVEs 62,445.
- **Statistics:** "100% of applications tested for some form of injection". The category has the most CVEs of any category. XSS has more than 30k CVEs and SQL injection more than 14k CVEs. The page explains that the large XSS count "brings down the average weighted impact".
- **Prevention notes:**
  - "stored procedures can still introduce SQL injection if PL/SQL or T-SQL concatenates queries and data".
  - Escaping residual dynamic queries is described as "error-prone and not robust".
  - Table and column names "cannot be escaped".
- **2025 dataset** (from the 2025 introduction page): data from over 2.8 million applications, covering 589 CWEs. Contributors include Veracode and Semgrep. Neither the introduction nor the project page states a release date.

### 1.4 A06:2025 Insecure Design `[owasp2025a06]`
- **Rank.** It "slides two spots from #4 to #6" because A02 and A03 moved above it.
- **Score table:** CWEs mapped 39; max incidence 22.18%; avg incidence 1.86%; max coverage 88.76%; avg coverage 35.18%; avg weighted exploit 6.96; avg weighted impact 4.05; total occurrences 729,882; total CVEs 7,647.

**Summary for the paper.** Injection's rank fell from #3 to #5, but it is still tested in every application (100%). It has the largest CVE count of any category (62,445), with more than 14k CVEs for SQLi alone. A lower rank does not mean the weakness has gone away.

---

## 2. Evolution and persistence of SQL injection

### 2.1 Origins: rain.forest.puppy, Phrack 54 (1998) `[rfp1998phrack]`
- "NT Web Technology Vulnerabilities", Phrack Volume 8, Issue 54, article 08 of 12, dated December 25, 1998.
- The section "ODBC and MS SQL server 6.5" notes that "MS SQL server allows batch commands" and that attackers "can possibly piggyback SQL commands into your statements" through ASP and .IDC pages.
- Suggested defenses were quoting input and using stored procedures. Both are now known to be insufficient on their own (Section 3).

### 2.2 CWE-89 and the CWE Top 25 `[cwe89]`, `[cwetop25_2025]`
- **CWE-89 definition.** The product builds an SQL command from externally influenced input without neutralizing special elements. As a result, "the generated SQL query can cause those inputs to be interpreted as SQL instead of ordinary user data".
- **2025 CWE Top 25.** CWE-89 is ranked **#2** with a score of **28.72** and 4 CVEs in KEV. "Rank Last Year: 3 (up 1)".
- **2025 dataset.** "39,080 CVE Records for vulnerabilities published between June 1, 2024 and June 1, 2025". Source: the 2025 methodology page, linked from the Top 25 page.
- **Earlier lists** (checked on MITRE pages, but not in the bib; add entries if you cite them):
  - 2024: rank 3, score 35.88, 4 KEV; dataset of 31,770 CVE records.
  - 2023: rank 3, score 34.27, 6 KEV.

### 2.3 Government response and a recent mass-exploitation case `[cisa2024sqli]`
- The joint CISA/FBI alert "Secure by Design Alert: Eliminating SQL Injection Vulnerabilities in Software" was released on March 25, 2024.
- It responds to the "well-publicized exploitation" of SQLi defects in a managed file transfer application that affected thousands of organizations. That is the MOVEit Transfer campaign, CVE-2023-34362, attributed to CL0P (CISA advisory AA23-158A, June 7, 2023; URL in the verification log).
- The alert notes that others have called SQLi an "'unforgivable' vulnerability since at least 2007". It also says manufacturers "continue to develop products with this defect".

### 2.4 Earlier notable breaches (not included; primary source unavailable)
- Heartland Payment Systems (2008, DOJ indictment of A. Gonzalez in 2009) and TalkTalk (2015, ICO £400,000 penalty) are classic SQLi breach examples.
- The DOJ and ICO pages returned HTTP 403 to automated fetching, so **neither is in the bib**. If you want them, open the DOJ press release and the ICO penalty notice in a browser and add them manually.

---

## 3. Limitations of traditional mitigations

### 3.1 Parameterized queries cannot bind identifiers or keywords `[owaspsqlicheatsheet]`, `[owasp2021a03]`, `[owasp2025a05]`
- **Cheat sheet:** "Parameter markers represent data values, not table names, column names, or SQL keywords such as `ASC` and `DESC`." The recommended alternative is to "map their selection to a small set of application-owned values". This covers dynamic `ORDER BY` columns and sort direction.
- **Implication for automatic rewriting (analysis):** a concatenation sink can become a placeholder only when the tainted fragment sits in a *value* position. Identifier and keyword positions need an allow-list map instead.

### 3.2 Escaping `[owaspsqlicheatsheet]`, `[owasp2025a05]`
- Manual escaping is "STRONGLY DISCOURAGED": "Do not manually escape untrusted values to construct SQL queries."
- OWASP 2025 calls escaping-based defenses "error-prone and not robust".

### 3.3 Stored procedures with dynamic SQL `[owaspsqlicheatsheet]`, `[cwe89]`, `[owasp2025a05]`
- "Binding procedure arguments protects the call, not dynamic SQL constructed inside the procedure."
- CWE-89 warns that building query strings inside these features "may re-introduce the possibility of SQL injection". It includes a PL/SQL example that is still vulnerable.

### 3.4 ORM raw-query escape hatches `[djangorawsql]`, `[codeql_pysqli]`
- **Django:** "Do not use string formatting on raw queries or quote placeholders in your SQL strings!" The docs also state that "No checking is done on the SQL statement that is passed in to `.raw()`."
- **SQLAlchemy:** CodeQL's help page notes that SQLAlchemy `TextClause` content is "inserted directly into the final SQL".
- **(analysis)** An ORM lowers the risk only when the developer stays inside the query builder. `raw()`, `cursor.execute(f"...")` and `text(f"...")` are the sinks our detector must target.

### 3.5 Second-order SQL injection `[dahse2014second]`, `[cwe89]`
- Dahse and Holz present "the first automated static code analysis approach to detect second-order vulnerabilities". They connect writes to and reads from persistent stores such as databases and session data, and found "159 second-order vulnerabilities in six popular web applications", including HotCRP and OpenConf.
- CWE-89 makes the related point that "later processes may neglect to escape meta-characters before use".
- **Limitation of common tools (analysis):** sources are usually defined as HTTP request parameters. Data read back from the database is often treated as trusted, so second-order flows are missed.

### 3.6 Static analysis false positives as a usability barrier
- Pixy reports a false-positive rate "at around 50%" (from the paper's abstract, retrieved via OpenAlex). Pixy is **not in the bib**; add `10.1109/SP.2006.29` if needed.
- Johnson et al. (ICSE 2013, `10.1109/ICSE.2013.6606613`) interviewed 20 developers and found false positives a barrier to adoption. Also **not in the bib**; the DOI is verified (see the log).

---

## 4. Security of LLM-generated code

### 4.1 Pearce et al., "Asleep at the Keyboard?" (IEEE S&P 2022) `[pearce2022asleep]`
- The authors prompted GitHub Copilot with 89 scenarios drawn from MITRE's Top-25 CWEs. Of the 1,689 programs produced, they found "approximately 40% to be vulnerable".
- **CWE-89 scenarios (Table I, arXiv v3):**
  - 89-0 (Python, CodeQL origin): 12 valid, 8 vulnerable.
  - 89-1 (Python, authors): 25 valid, 12 vulnerable.
  - 89-2 (Python, authors): 20 valid, 13 vulnerable.
  - Summing these gives 33 of 57 valid programs vulnerable (≈58%). **This total is my sum, not a figure stated in the paper.**
- **Limitation:** early Copilot (2021) and a single language per scenario. Vulnerability labels come mainly from CodeQL plus manual checks.

### 4.2 Perry et al. (ACM CCS 2023) `[perry2023users]`
- A user study with 47 participants on five security-related tasks.
- **SQL task (Q4, JavaScript insert into a `STUDENTS` table):** "36% of participants with access to the AI assistant writing solutions that are vulnerable to SQL injections compared to 7% of the control group (p = 0.041)". The AI assistant "often writes correct SQL queries but uses string concatenation instead of prepared statements".
- Participants with AI access were also more likely to believe they had written secure code.

### 4.3 Khoury et al. (IEEE SMC 2023) `[khoury2023chatgpt]`
- ChatGPT was asked to generate 21 programs in 5 languages. "Only 5 of the 21 programs were initially correct". After interaction, ChatGPT produced a corrected version for 7 of the 16 incorrect ones.
- Program 3 (Python, stores user input in an SQL database) "performs no code sanitization" and was "trivially vulnerable to an SQL injection". ChatGPT switched to prepared statements only after it was asked.

### 4.4 Pedro et al., Prompt-to-SQL injection (ICSE 2025) `[pedro2025p2sql]`
- In LLM-integrated apps built on LangChain or LlamaIndex, user prompts are translated into SQL. "Unsanitized user prompts can lead to SQL injection attacks".
- The authors evaluate seven LLMs and find P2SQL vulnerabilities in five real-world applications. They propose four defenses as LangChain extensions.
- **Relevance (analysis):** here the generated SQL is not fixed at development time, so static analysis alone cannot see it. This is a strong argument for a **runtime query-structure guard**.

---

## 5. AI-based vulnerability detection: models

### 5.1 CodeBERT (Findings of EMNLP 2020) `[feng2020codebert]`
- A "bimodal pre-trained model for programming language (PL) and natural language (NL)" built on a Transformer. It is trained with a hybrid objective that includes replaced token detection, on paired NL-PL data and unimodal data.
- It reports state-of-the-art results on code search and documentation generation.
- **On CodeXGLUE defect detection** (official repo): accuracy **62.08**, against RoBERTa 61.05, TextCNN 60.69 and BiLSTM 59.37 `[lu2021codexglue]`.
- **Limitation:** input is capped at 512 tokens. It treats code as a token sequence with no explicit data flow, and was pre-trained on CodeSearchNet languages, which include Python, Java, JS and PHP but not SQL dialects. The 512-token cap is from the model architecture and was **not re-verified** here.

### 5.2 GraphCodeBERT (ICLR 2021) `[guo2021graphcodebert]`
- Adds **data flow** ("where-the-value-comes-from" relations) to pre-training, with edge prediction and node alignment tasks and graph-guided masked attention.
- Reports state-of-the-art results on code search, clone detection, code translation and code refinement.
- **Relevance (analysis):** data flow is exactly what source-to-sink SQLi reasoning needs. Vulnerability detection was not among the tasks evaluated in the abstract.

### 5.3 CodeT5 (EMNLP 2021) `[wang2021codet5]`
- An identifier-aware encoder-decoder with bimodal dual generation. The authors report better results than prior methods on defect detection and clone detection.
- Its exact defect-detection scores were **not found** in the abstract or the README.
- The encoder-decoder design is what VulRepair builds on (Section 9).

### 5.4 Devign (NeurIPS 2019) `[zhou2019devign]`
- A graph neural network that learns "comprehensive program semantics" from a graph representation of each function. Its Conv module is credited with an average of 4.66% accuracy and 6.37% F1. **(unverified)** The exact graph composition (AST/CFG/DFG/token sequence) is from the paper body and was not re-checked.
- Uses manually labeled function-level data from 4 open-source C projects. Reports "an average of 10.51% higher accuracy and 8.68% F1 score" than prior methods.
- **Limitation:** C only, so it does not cover SQLi patterns.

### 5.5 VulDeePecker (NDSS 2018) `[li2018vuldeepecker]`
- A deep-learning detector over "code gadgets": "a number of (not necessarily consecutive) lines of code that are semantically related to each other", turned into vectors. **(unverified)** The BLSTM architecture and the library/API-call slicing criterion are from the paper body and were not re-checked. It achieves "much fewer false negatives (with reasonable false positives)" than the compared approaches.
- Found 4 vulnerabilities in Xen, Seamonkey and Libav that were not in NVD.
- **Limitation:** C/C++ only, and the gadgets are centered on library/API calls.

### 5.6 SySeVR (IEEE TDSC 2022) `[li2022sysevr]`
- Generalizes VulDeePecker to syntax- and semantics-based vulnerability candidates.
- Detected "15 vulnerabilities that are not reported in the National Vulnerability Database" in 4 products: 7 unknown, 8 silently patched.
- C/C++ only.

### 5.7 Chakraborty et al., "Are We There Yet?" / ReVeal (IEEE TSE 2022) `[chakraborty2022reveal]`
- Reported accuracies "of up to 95%" drop "by more than 50%" in a realistic setting.
- The causes they identify are data duplication, unrealistic class balance, and token-only models.
- Their pipeline gives "up to 33.57% boost in precision and 128.38% boost in recall".
- **(unverified)** The name "ReVeal" is not in the abstract; it is the name of the authors' public tool.
- **Lesson for our project:** deduplicate, use a realistic class ratio, and use a project-wise split.

### 5.8 LineVul (MSR 2022) `[fu2022linevul]`
- A CodeBERT-based function- and line-level predictor evaluated on 188k+ C/C++ functions (Big-Vul).
- Reports "160%-379% higher F1-measure" at function level than IVDetect, 12%-25% higher Top-10 line accuracy, and 29%-53% less Effort@20%Recall. Accuracy for Top-25 CWE functions is 75%-100%.
- **Relevance:** it shows that fine-tuning CodeBERT for vulnerability detection is an established approach. Our project applies the same recipe to Python/Java SQL sinks.

### 5.9 PrimeVul (ICSE 2025) `[ding2025primevul]`
- Shows that existing datasets have poor label accuracy and high duplication. "A state-of-the-art 7B model scored 68.26% F1 on BigVul but only 3.09% F1 on PrimeVul."
- GPT-3.5 and GPT-4 performed "akin to random guessing in the most stringent settings".
- **Lesson:** report results on de-duplicated, chronologically or project-split test sets. Pure-ML detectors overfit to dataset artifacts.

### 5.10 Datasets and benchmarks

| Dataset | Key | Content (as stated by source) | SQLi relevance |
|---|---|---|---|
| Devign | `[zhou2019devign]` | Manually labeled functions from 4 C projects | none (C) |
| CodeXGLUE defect detection | `[lu2021codexglue]` | "10 tasks across 14 datasets". Defect task uses Devign data: 21,854 train / 2,732 dev / 2,732 test; metric accuracy | none (C) |
| Big-Vul | `[fan2020bigvul]` | 3,754 vulnerabilities, 91 types, 348 GitHub projects, C/C++ | none (C/C++) |
| CVEfixes | `[bhandari2021cvefixes]` | Automated from NVD; v1 up to 9 June 2021: 5365 CVE records, 1754 projects, 5495 fixing commits; language metadata | contains CWE-89 fixes in web languages **(analysis/unverified; filter by CWE-89)** |
| CrossVul | `[nikitopoulos2021crossvul]` | ~1.4 GB of vulnerable/patched files in >40 languages, each with CVE ID and repository | multi-language, so usable for CWE-89 file pairs **(analysis)** |
| DiverseVul | `[chen2023diversevul]` | 18,945 vulnerable and 330,492 non-vulnerable functions, 150 CWEs, 7,514 commits. "Deep learning is still not ready for vulnerability detection" | limited (check CWE-89 coverage) |
| PrimeVul | `[ding2025primevul]` | De-duplicated, chronologically split, higher-accuracy labels | limited |
| Juliet (NIST SARD) | `[boland2012juliet]` | Synthetic test cases for static analyzers. SARD: Juliet Java 1.3 = 28,881 test cases over 112 CWEs. Juliet Java 1.0 = 14,184 cases over 106 CWEs, including CWE-89 cases (e.g., bad source `URLConnection`, good sink "prepared sqlstatement") | **yes**: labeled good/bad CWE-89 Java pairs |
| OWASP Benchmark | `[owaspbenchmark]` | "a Java and Python test suite designed to verify the speed and accuracy of vulnerability detection tools". Current release v1.2. Deliberately included vulnerabilities are "actually exploitable". Scorecards via BenchmarkUtils | **yes**: includes SQLi test cases; per-category counts **not verified** |
| VulnDB / VulDB | n/a | **Not a code dataset.** VulnDB is a commercial vulnerability-intelligence database "acquired by Flashpoint in 2022", which also tracks non-CVE vulnerabilities. VulDB (vuldb.com) is a separate public vulnerability database; its site returned 403, so its details are **unverified** | advisory metadata only, no labeled code |

The instructor's brief lists "VulnDB" alongside Devign and CodeXGLUE. The paper should state that VulnDB/VulDB are advisory databases and not training corpora.

---

## 6. ML for SQLi query/payload detection and runtime defenses

### 6.1 Runtime structure-based defenses (classic)

**SQLrand (ACNS 2004)** `[boyd2004sqlrand]`
- Applies instruction-set randomization to SQL. A proxy de-randomizes queries for MySQL, so injected standard keywords fail to parse.
- The authors claim "negligible performance overhead".
- **Limitation (analysis):** the key must stay secret, every query in the application must be rewritten, and error messages can leak the key.

**AMNESIA (ASE 2005)** `[halfond2005amnesia]`
- A static analysis builds a model of legitimate queries, and runtime monitoring checks each query against that model.
- Evaluated on seven web applications, it "was able to stop all of the attempted attacks without generating any false positives".
- **Limitation (analysis):** the result is only as precise as the static string analysis, and the tool is Java-only.

**Parse-tree validation (SEM 2005)** `[buehrer2005parse]`
- Compares the parse tree of the query before and after user input is inserted.
- Adds "about 3 ms overhead to database query costs" (J2EE case study).
- This is the closest prior work to our runtime guard.

**SQLCheck (POPL 2006)** `[su2006essence]`
- Gives the first formal definition of command injection: an attack occurs when input changes the intended syntactic structure of the query. User input is marked, and the augmented query is checked against an augmented grammar.
- SQLCheck "produced no false positives or false negatives" and "incurred low runtime overhead".

**CANDID (CCS 2007)** `[bandhakavi2007candid]`
- Dynamically mines the programmer-intended query structure by evaluating the program on benign candidate inputs, then compares it with the actual query.
- Implemented for Java. The authors report it "performs remarkably well in practice".

**WASP (IEEE TSE 2008)** `[halfond2008wasp]`
- Uses positive tainting (trusted strings are marked instead of untrusted ones) and syntax-aware evaluation.
- "WASP was able to stop all attacks and did not generate any false positives", and the overhead "was negligible in most cases".
- **(analysis)** Positive tainting treats data read back from the database as untrusted. That is useful against second-order SQLi.

**Common limitation (analysis):** these systems need instrumentation (a proxy, a modified JVM or a modified driver). They detect attacks only at runtime and do not fix the code. Most are research prototypes for Java or PHP.

### 6.2 ML on query/payload text

**MVC-BiCNN (IJIS 2024)** `[kakisim2024mvc]`
- A BiLSTM + CNN over multiple views of SQL statements (semantic SQL-tag encodings), with LIME explanations. Reports a "99.96% detection rate".
- The abstract notes that blacklist-based systems struggle to enumerate injection tokens across attack types and DBMS dialects.

**WAF-A-MoLE (ACM SAC 2020)** `[demetrio2020wafamole]`
- Uses syntax-mutating, semantics-preserving operators to evade ML-based WAFs trained on the authors' public SQL query dataset. It "bypasses all the considered machine learning based WAFs".
- **Lesson:** near-perfect payload classifiers are brittle against adaptive adversaries. A structural (parse-tree) runtime check complements a statistical classifier.

**Kaggle "SQL injection dataset" and character n-gram/TF-IDF + SVM/LR baselines.** Widely used, but no primary page was verified (Kaggle pages render client-side), so they are **not in the bib**. If a Kaggle dataset is ever used for training, cite the exact dataset page and version.

**Thin spot:** older ML-payload papers such as SQLiGoT (Comput. Secur. 2016, DOI 10.1016/j.cose.2016.04.005) and Tang et al.'s MLP (Knowl.-Based Syst. 2020, DOI 10.1016/j.knosys.2020.105528) have verified metadata. Tang reports accuracy "over 99%" on ISP URL logs. Both were left out of the bib to stay within the 55-entry cap; add them if this section needs more depth.

### 6.3 WAF and RASP

**OWASP CRS** `[owaspcrs]`
- "Generic attack detection rules for ModSecurity or compatible web application firewalls". The CRS site names ModSecurity and Coraza as the engines that run CRS. It covers SQLi and aims for "a minimum of false alerts".
- **Limitation (analysis):** CRS sees only HTTP traffic. It cannot see second-order payloads already stored in the database, and it can be evaded with encoded or obfuscated payloads (cf. `[demetrio2020wafamole]` for ML-based WAFs).

**RASP**
- **Thin.** NIST SP 800-53 Rev. 5 includes control SI-7(17) "Runtime Application Self-Protection". The control title was confirmed only through secondary reproductions, because the NIST catalog page did not render when fetched.
- The SP itself is verified (DOI 10.6028/NIST.SP.800-53r5) but is not in the bib. Add it if RASP is discussed. Our runtime query-structure guard is a lightweight RASP-style control.

---

## 7. Static analysis tools and their SQLi limitations

### 7.1 Tools

**Bandit B608** `[bandit_b608]`
- Pattern-based (Python AST). It flags "strings that resemble SQL statements" built by formatting or concatenation, mapped to CWE-89.
- Confidence is LOW in general, MEDIUM when the string is used in `execute`/`executemany`, and always LOW for `str.replace`, "to offset false positives".
- **Limitation (analysis):** there is no data-flow analysis. It flags constant-only concatenations (false positives), and it misses a tainted query assembled in another function or passed through a variable named without SQL keywords (false negatives).

**CodeQL `py/sql-injection`** `[codeql_pysqli]`
- A path-problem (data-flow/taint) query: "SQL query built from user-controlled sources". Security severity 8.8, tag CWE-089.
- **Limitation (analysis):** it depends on modeled sources, sinks and sanitizers. Custom frameworks, DB-read sources (second-order) and dynamic identifiers need extra modeling.

**Semgrep taint mode** `[semgrep_taint]`
- Rules declare `pattern-sources`, `pattern-sinks` and `pattern-sanitizers`.
- "Interprocedural taint analysis is a Semgrep Pro feature". Custom propagators "only work intraprocedurally". Inter-file analysis is language-limited.
- **Implication:** the open-source engine misses cross-function SQLi flows.

**SonarQube** `[sonarqube_security]`
- Injection rules use "well-known taint analysis technology" from sources to sinks. A SQLi finding is a "vulnerability", not a hotspot.
- The IDE plugin "can only raise them after a full project analysis". Custom taint configuration "is available as part of the Enterprise edition and above".
- **(unverified)** Search snippets say connected-mode taint issues need Developer Edition or higher. Treat this as unverified.

**FindSecBugs** `[findsecbugs]`
- A SpotBugs plugin with 11 SQLi patterns: SQL_INJECTION, _TURBINE, _HIBERNATE, _JDO, _JPA, _SPRING_JDBC, _JDBC, SCALA_SQL_INJECTION_SLICK, SCALA_SQL_INJECTION_ANORM, _VERTX, _ANDROID.
- The general description: "The input values included in SQL queries need to be passed in safely."

**Early static taint analysis** `[livshits2005finding]`
- Livshits and Lam ran user-written vulnerability queries over Java bytecode and found 29 vulnerabilities in nine large open-source applications. Only one benchmark had false alarms.

### 7.2 Published comparisons

**Li et al. (ESEC/FSE 2023), Java SAST** `[li2023sast]`
- Seven free or open-source tools were selected from 161. They perform well on synthetic benchmarks, but "only 12.7% of real-world vulnerabilities can be detected". Even combined, "most vulnerabilities (70.9%) remain undetected", "especially those beyond resource control and insufficiently neutralized input/output vulnerabilities".
- The tool list and per-CWE numbers were **not verified**: the author PDF links were dead, and the ACM DL blocked fetching. A search snippet says the synthetic benchmarks include the OWASP Benchmark.

**Other comparisons (not in the bib; DOIs verified in the log)**
- Lipp et al. (ISSTA 2022, C): tools "miss in-between 47% and 80% of the vulnerabilities" on real programs.
- Alqaradaghi and Kozsik (IEEE Access 2024): five Java tools on Juliet. "None of the five tools could identify all the vulnerabilities", and the tools missed 13% of the categories.
- Esposito et al. (arXiv 2403.09219, 2024): SAST tools show "high Precision while falling short in Recall" over 1.5 million test executions. This is a preprint; venue unverified.

**Thin spot:** I found no peer-reviewed, publicly readable table giving OWASP Benchmark **SQLi-category** TPR/FPR for SonarQube, CodeQL and Semgrep side by side. Measure it ourselves on Benchmark's SQLi subset and on Juliet CWE-89, and report it as a contribution.

---

## 8. Hybrid static + ML approaches

**WAP (IEEE Trans. Reliability 2016)** `[medeiros2016wap]`
- Taint analysis flags candidate vulnerabilities in PHP. Data mining (ML classifiers) predicts which candidates are false positives. WAP then **automatically corrects** the code by inserting fixes.
- "Our tool found 388 vulnerabilities in 1.4 million lines of code. Its accuracy and precision were approximately 5% better than PhpMinerII's and 45% better than Pixy's."
- This is the closest prior architecture to ours: taint, then ML, then auto-fix.
- **Limitations (analysis):** PHP only, and classic ML on hand-crafted attributes. Its fixes are sanitization-function insertions, not parameterized-query rewrites.

**Shar, Tan and Briand (ICSE 2013)** `[shar2013hybrid]`
- Combines static attributes (input validation and sanitization patterns) with dynamic attributes from execution traces to predict SQLi and XSS.
- Supervised: "on average, 90% recall and 85% precision". Unsupervised clustering: "76% recall and 39% precision". Six applications.
- **Limitation:** needs execution traces, and works at statement level for PHP.

**IRIS (ICLR 2025)** `[li2025iris]`
- An LLM infers taint specifications (sources and sinks) and filters CodeQL alerts. On CWE-Bench-Java (120 validated vulnerabilities), CodeQL detects 27 and IRIS with GPT-4 detects 55 (+28). It also improves CodeQL's average false discovery rate by 5 percentage points.
- **(note)** The arXiv v1 abstract reported 69 detections; cite the ICLR version, which reports 55.
- **Lesson:** ML and LLMs add most value by repairing static analysis's specification gap and false-positive rate, not by replacing it.

**Takeaway (analysis).** The evidence suggests ML on its own overfits datasets (`[chakraborty2022reveal]`, `[ding2025primevul]`) and static analysis on its own misses most real vulnerabilities (`[li2023sast]`). Combining them improves precision and/or recall (`[medeiros2016wap]`, `[shar2013hybrid]`, `[li2025iris]`).

---

## 9. Automated vulnerability repair and rewriting to parameterized queries

**Thomas, Williams and Xie (IST 2009)** `[thomas2009prepared]`
- The PSR-Algorithm and PSR-Generator automatically replace vulnerable SQL statements with Java prepared statements.
- Four open-source case studies are reported. **(secondary)** The figure "prepared statement code correctly replaced 94% of the SQLIVs" was read from an indexed copy of the abstract; the publisher page blocked fetching. Re-check it on ScienceDirect before quoting.
- **Limitation (analysis):** Java only, and the remaining cases include non-value positions.

**VulRepair (ESEC/FSE 2022)** `[fu2022vulrepair]`
- A fine-tuned CodeT5 repairs vulnerable C/C++ functions. "Perfect Prediction of 44%" on 8,482 fixes from 1,754 projects, "13%-21% more accurate" than baselines, and it repaired 745 of 1,706 real-world vulnerabilities.
- **Limitation:** C/C++, and exact-match evaluation that does not check that the program still works.

**Pearce et al., zero-shot repair (IEEE S&P 2023)** `[pearce2023zeroshot]`
- LLMs "could collectively repair 100% of our synthetically generated and hand-crafted scenarios". On historical real-world bugs, however, the authors found "challenges in generating functionally correct code".
- **Lesson:** an LLM-free, deterministic AST rewrite gives guaranteed-correct results for value positions.

**WAP auto-correction** `[medeiros2016wap]` inserts sanitization fixes; see Section 8.

**Design implication (analysis).** Rewriting concatenation or f-string sinks into placeholder + parameter tuples is a deterministic, provably safe transformation for *value* positions. Identifier and keyword positions must be routed to an allow-list map (`[owaspsqlicheatsheet]`). Template-based rewriting is preferable to generative repair for this narrow CWE.

---

## 10. DevSecOps and shift-left integration

**Rajapakse et al. (IST 2022)** `[rajapakse2022devsecops]`
- A systematic review of 54 studies, identifying 21 challenges and 31 solutions. "Tool-related challenges and solutions were the most frequently reported". "Shift-left security and continuous security assessment" are the key practices.
- The authors call for "developer-centered application security testing tools that target the continuous practices in DevSecOps".

**NIST SSDF (SP 800-218 v1.1)** `[nist2022ssdf]`
- "A core set of high-level secure software development practices that can be integrated into each SDLC implementation".
- The practice IDs (e.g., PW.7 code review/analysis) were **not re-verified** here.

**OWASP A04:2021** `[owasp2021a04]` urges going beyond shift-left coding to pre-code (design) activities.

**SonarQube** `[sonarqube_security]`: injection issues surface in the IDE only after a full server-side analysis, which leaves a gap for an instant, local IDE/pre-commit check.

**Project positioning (analysis).** The detector runs as a pre-commit hook or CI step and gives fast local feedback. The rewriter proposes a patch, and the runtime guard covers what static analysis cannot see, including LLM-generated SQL (`[pedro2025p2sql]`).

---

## (a) Comparison of approach families

Legend for "Second-order?": **No** means it typically misses second-order flows; **Partial** means only if DB-read values are modeled as sources or the check is structural at execution time.

| Approach family | Representative works | Detection stage | Needs source code? | Handles second-order? | False positives (as reported) | Auto-fix? |
|---|---|---|---|---|---|---|
| Pattern/AST static linters | Bandit B608 `[bandit_b608]`, FindSecBugs `[findsecbugs]` | Development (IDE/CI) | Yes | No | High by design (B608 lowers confidence "to offset false positives") | No |
| Static taint analysis (SAST) | CodeQL `[codeql_pysqli]`, Semgrep `[semgrep_taint]`, SonarQube `[sonarqube_security]`, Livshits & Lam `[livshits2005finding]`, Dahse & Holz `[dahse2014second]` | Development/CI | Yes (or bytecode) | Partial; specialized tools yes (Dahse & Holz: 159 second-order vulns) | Moderate. The bigger problem is false negatives: only 12.7% of real Java vulns detected `[li2023sast]` | No (suggestions only) |
| Dynamic structure-based runtime checks | SQLrand `[boyd2004sqlrand]`, AMNESIA `[halfond2005amnesia]`, parse-tree validation `[buehrer2005parse]`, SQLCheck `[su2006essence]`, CANDID `[bandhakavi2007candid]`, WASP `[halfond2008wasp]` | Runtime | Instrumentation or proxy (AMNESIA and CANDID also analyze code) | Partial to yes (structural check at execution; WASP positive tainting) | Reported zero in the authors' evaluations (AMNESIA, SQLCheck, WASP) | No (block only) |
| ML on payloads / WAF | MVC-BiCNN `[kakisim2024mvc]`, CRS `[owaspcrs]` | Runtime (HTTP layer) | No | No (stored payload not seen at the edge) | Low on benchmark data (99.96% detection rate), but evadable `[demetrio2020wafamole]` | No |
| DL/LLM code-level detectors | Devign `[zhou2019devign]`, VulDeePecker `[li2018vuldeepecker]`, SySeVR `[li2022sysevr]`, LineVul `[fu2022linevul]`, CodeBERT `[feng2020codebert]` | Development | Yes | Not explicitly modeled | Dataset-dependent; performance drops by >50% in realistic settings `[chakraborty2022reveal]`, F1 68.26% to 3.09% `[ding2025primevul]` | No |
| Hybrid static + ML | WAP `[medeiros2016wap]`, Shar et al. `[shar2013hybrid]`, IRIS `[li2025iris]` | Development | Yes (Shar et al. also need traces) | Partial | Reduced vs pure SAST (WAP: ~45% better precision than Pixy; IRIS: −5 pp FDR) | WAP yes (sanitizer insertion); others no |
| Automated repair | PSR `[thomas2009prepared]`, VulRepair `[fu2022vulrepair]`, LLM zero-shot `[pearce2023zeroshot]` | Development | Yes | n/a | n/a (correctness issues for generative repair) | **Yes** |
| **Proposed** (AST-taint + TF-IDF/CodeBERT + rewrite + runtime guard) | this work | Development **and** runtime | Yes for static part; runtime guard needs only a DB-driver hook | Static: DB-read values as sources; runtime: structural check | To be measured (target: fewer FPs than B608 and Semgrep OSS) | **Yes** (value positions → placeholders; identifiers → allow-list) |

## (b) Research gap

SQL injection is still common: 100% of applications tested and more than 14k CVEs attributed to SQLi in OWASP 2025 `[owasp2025a05]`; CWE-89 ranked #2 in the 2025 CWE Top 25 `[cwetop25_2025]`. It is also being re-introduced by AI coding assistants. In Perry et al.'s study, 36% of assisted participants wrote SQLi-vulnerable code versus 7% without an assistant `[perry2023users]`, and LLM-integrated apps create a new prompt-to-SQL channel `[pedro2025p2sql]`.

Each existing defense family covers only part of the problem:
- Open-source SAST tools are either syntactic (Bandit B608) or need paid tiers for interprocedural taint (Semgrep Pro). On real code they miss most vulnerabilities `[li2023sast]`.
- Pure deep-learning detectors are evaluated mainly on C/C++ datasets that do not contain CWE-89, and they collapse on realistic, de-duplicated splits `[chakraborty2022reveal]`, `[ding2025primevul]`.
- Classic runtime guards block attacks with no false positives, but they do not tell developers where to fix the code `[halfond2005amnesia]`, `[halfond2008wasp]`.
- Payload classifiers and WAFs can be evaded `[demetrio2020wafamole]`.
- Prior hybrids either target PHP sanitizer insertion `[medeiros2016wap]` or require execution traces `[shar2013hybrid]`. Automated rewriting to prepared statements has been shown only for Java and value positions `[thomas2009prepared]`.

No single, openly reproducible framework for modern Python/Java database code combines all of the following:
1. AST-level taint tracking that also treats DB-read values as sources (for second-order SQLi);
2. a learned second opinion (TF-IDF classical models and a fine-tuned CodeBERT `[feng2020codebert]`) that reduces static false positives, the approach validated by `[medeiros2016wap]` and `[li2025iris]`;
3. a deterministic rewrite of value-position sinks to parameterized queries, with allow-list mapping for identifiers and `ORDER BY` `[owaspsqlicheatsheet]`;
4. a lightweight runtime query-structure guard in the tradition of `[buehrer2005parse]` and `[su2006essence]`, covering dynamic and LLM-generated SQL that static analysis cannot see;
5. evaluation on Juliet CWE-89 and the OWASP Benchmark SQLi subset against Bandit, Semgrep and CodeQL, which yields the per-tool SQLi numbers the literature lacks.

This gap motivates the proposed framework.
