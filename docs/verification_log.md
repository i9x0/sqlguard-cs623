# Verification Log: references.bib

Checked 2026-11-25/26.

Methods:
- **Crossref** means the DOI's registry metadata at `https://api.crossref.org/works/<DOI>`: title, authors, container, volume/issue/pages and date, all deposited by the publisher.
- Abstracts were read from arXiv, OpenAlex (`api.openalex.org/works/doi:<DOI>`) or Semantic Scholar where the publisher page blocked automated fetching (ACM DL, ScienceDirect and IEEE Xplore all returned 403 or an empty page).
- Where a PDF was fetched (arXiv or an author copy), the relevant pages were read directly.

All 55 bib entries are listed below.

| bib key | source URL(s) checked | what was verified | left unverified / caveats |
|---|---|---|---|
| owasp2021a03 | https://top10.owasp.org/2021/A03_2021-Injection/index.html | Title, rank ("slides down to the third position"), full factors table (33 CWEs, 19.09%/3.37% incidence, 94.04%/47.90% coverage, 7.25/7.15, 274,228 occurrences, 32,078 CVEs), "94% of applications were tested", CWE-79 and CWE-89 in mapped list, "cannot be escaped" text | Page gives no exact 2021 release date (year from edition name) |
| owasp2021a04 | https://top10.owasp.org/2021/A04_2021-Insecure_Design/index.html | New 2021 category; factors table (40 CWEs, 24.19%/3.00%, 77.25%/42.51%, 6.46/6.78, 262,407, 2,691) | - |
| owasp2025a05 | https://top10.owasp.org/2025/A05_2025-Injection/ ; https://top10.owasp.org/2025 ; https://top10.owasp.org/2025/0x00_2025-Introduction/ ; https://owasp.org/www-project-top-ten/ | A05 rank, #3→#5, score table (37 CWEs, 13.77%/3.08%, 100.00%/42.93%, 7.15/4.32, 1,404,249, 62,445), "100% of applications tested", >30k XSS CVEs, >14k SQLi CVEs, stored-procedure and escaping statements; 2025 category list; 2.8M applications / 589 CWEs; "most current released version is the OWASP Top 10 2025" | Exact 2025 release date not stated on any page fetched |
| owasp2025a06 | https://top10.owasp.org/2025/A06_2025-Insecure_Design/ | Rank #4→#6, score table (39 CWEs, 22.18%/1.86%, 88.76%/35.18%, 6.96/4.05, 729,882, 7,647) | - |
| cwe89 | https://cwe.mitre.org/data/definitions/89.html | Name, description quote, stored-procedure caveat, "later processes may neglect to escape" text | No version/date field used; page does not use the term "second-order" |
| cwetop25_2025 | https://cwe.mitre.org/top25/archive/2025/2025_cwe_top25.html ; https://cwe.mitre.org/top25/archive/2025/2025_methodology.html | CWE-89 rank 2, score 28.72, KEV 4, "Rank Last Year: 3 (up 1)"; dataset "39,080 CVE Records ... between June 1, 2024 and June 1, 2025" | Release date (page shows "last updated December 15, 2025"); year 2025 from list name |
| (not in bib) CWE Top 25 2024 / 2023 | https://cwe.mitre.org/top25/archive/2024/2024_top25_list.html ; https://cwe.mitre.org/top25/archive/2023/2023_top25_list.html ; https://cwe.mitre.org/top25/archive/2024/2024_cwe_top25.html | 2024: CWE-89 rank 3, score 35.88, KEV 4; 31,770 CVE records. 2023: rank 3, score 34.27, KEV 6 | Add bib entries if cited |
| rfp1998phrack | https://phrack.org/issues/54/nt-web-technology-vulnerabilities.html | Title, author handle rain.forest.puppy, Volume 8 Issue 54, article 08 of 12, Dec 25 1998, "ODBC and MS SQL server 6.5" section, "piggyback SQL commands" | - |
| cisa2024sqli | https://www.cisa.gov/resources-tools/resources/secure-design-alert-eliminating-sql-injection-vulnerabilities-software ; https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a | Title, CISA+FBI, March 25 2024, MFT exploitation context, "'unforgivable' vulnerability since at least 2007"; AA23-158A: CVE-2023-34362, MOVEit Transfer, SQLi, CL0P/TA505, June 7 2023 | The alert page itself does not name MOVEit (the link to AA23-158A does) |
| owaspsqlicheatsheet | https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html | Quotes on parameter markers vs identifiers/ASC/DESC, allow-list mapping, stored procedures, "STRONGLY DISCOURAGED" escaping | No date/version (living document) |
| djangorawsql | https://docs.djangoproject.com/en/5.2/topics/db/sql/ | Raw-SQL warnings quoted verbatim | - |
| bandit_b608 | https://bandit.readthedocs.io/en/latest/plugins/b608_hardcoded_sql_expressions.html | What B608 checks, LOW/MEDIUM confidence logic, str.replace LOW "to offset false positives", CWE-89 | - |
| codeql_pysqli | https://codeql.github.com/codeql-query-help/python/py-sql-injection/ | ID py/sql-injection, name, security severity 8.8, CWE-089, path-problem, SQLAlchemy TextClause note | - |
| semgrep_taint | https://docs.semgrep.dev/writing-rules/data-flow/taint-mode/overview | Sources/sinks/sanitizers; "Interprocedural taint analysis is a Semgrep Pro feature"; propagators intraprocedural; inter-file language-limited | - |
| sonarqube_security | https://docs.sonarsource.com/sonarqube-server/2025.1/user-guide/rules/security-related-rules | Taint analysis from sources to sinks; SQLi = vulnerability; IDE needs full project analysis; custom taint config "Enterprise edition and above" | Which edition first includes taint analysis (search snippets say Developer Edition+, not confirmed on a primary page) |
| findsecbugs | https://find-sec-bugs.github.io/bugs.htm | 11 SQLi pattern names; SQL_INJECTION description | Page truncated after 100k chars; SQL_INJECTION_JDBC description not read |
| owaspbenchmark | https://owasp.org/www-project-benchmark/ ; https://github.com/OWASP-Benchmark/BenchmarkJava | "Java and Python test suite..."; v1.2 current; deliberately included vulns "actually exploitable"; scorecards in BenchmarkUtils | Number of test cases and SQLi count, scoring formula: **not verified** (the CSV was not downloaded for this check; the project page does not state them) |
| owaspcrs | https://coreruleset.org/ | Description, ModSecurity/Coraza, SQLi coverage, "minimum of false alerts" | Paranoia levels not on page |
| boland2012juliet | Crossref 10.1109/MC.2012.345 ; https://samate.nist.gov/SARD/test-suites/111 ; https://samate.nist.gov/SARD/test-suites/24?page=511 | Bibliographic fields; Juliet Java 1.3 = 28,881 test cases / 112 CWEs; Juliet Java 1.0 = 14,184 cases / 106 CWEs incl. CWE-89 (test case 60331) | - |
| livshits2005finding | https://www.usenix.org/legacy/events/sec05/tech/livshits.html | Title, authors, 14th USENIX Security, pp. 271–286, 29 vulns / 9 apps / one benchmark with false alarms | Month (sources disagree), so omitted |
| dahse2014second | https://www.usenix.org/conference/usenixsecurity14/technical-sessions/presentation/dahse | Title, authors, USENIX Security 14, San Diego, Aug 2014, pp. 989–1003, 159 second-order vulns in six apps | - |
| li2023sast | Crossref 10.1145/3611643.3616262 ; Semantic Scholar abstract | Bibliographic fields; 7 tools from 161; 12.7%; 70.9% | Tool names, benchmark names, per-CWE numbers (author PDFs 404, ACM 403) |
| boyd2004sqlrand | Crossref 10.1007/978-3-540-24852-1_21 ; https://www.cs.columbia.edu/~angelos/Papers/sqlrand.pdf (page 1 read) | Bibliographic fields; ISR approach, MySQL proxy, "negligible performance overhead" | LNCS volume number not in Crossref metadata and Springer page redirected to login, so the `volume` field was **omitted** |
| halfond2005amnesia | Crossref 10.1145/1101908.1101935 ; OpenAlex abstract | Bibliographic fields incl. subtitle; seven apps, stopped all attacks, no false positives | Author PDF links 404 |
| buehrer2005parse | Crossref 10.1145/1108473.1108496 ; OpenAlex abstract | Bibliographic fields; "about 3 ms overhead"; J2EE | - |
| su2006essence | Crossref 10.1145/1111037.1111070 ; https://web.cs.ucdavis.edu/~su/publications/popl06.pdf (page 1 read) | Bibliographic fields; SQLCheck "no false positives or false negatives", "low runtime overhead" | - |
| bandhakavi2007candid | Crossref 10.1145/1315245.1315249 ; OpenAlex abstract | Bibliographic fields incl. subtitle; approach; Java | No quantitative result in abstract |
| halfond2008wasp | Crossref 10.1109/TSE.2007.70748 ; OpenAlex abstract (also FSE'06 version 10.1145/1181775.1181797 checked) | Bibliographic fields; stopped all attacks, no FPs, negligible overhead in most cases | - |
| kakisim2024mvc | Crossref 10.1007/s10207-023-00791-y ; OpenAlex abstract | Bibliographic fields (vol 23, no 2, pp 1541–1556, 2024; online Jan 2024); 99.96% detection rate | Dataset used not checked |
| demetrio2020wafamole | Crossref 10.1145/3341105.3373962 ; https://arxiv.org/abs/2001.01952 ; OpenAlex abstract | Bibliographic fields; "bypasses all the considered machine learning based WAFs" | Per-classifier evasion rates |
| pearce2022asleep | Crossref 10.1109/SP46214.2022.9833571 ; https://arxiv.org/abs/2108.09293 ; arXiv PDF pp. 6–7 | Bibliographic fields (pp. 754–768, May 2022); 89 scenarios, 1,689 programs, ~40% vulnerable; CWE-89 Table I rows (12/8, 25/12, 20/13) | The 33/57 aggregate is my arithmetic. Table read from arXiv v3, assumed same as IEEE version |
| perry2023users | Crossref 10.1145/3576915.3623157 ; arXiv 2211.03622 PDF pp. 1, 6–7 | Bibliographic fields; 47 participants; Q4 SQL: 36% vs 7%, p = 0.041; string-concatenation quote | Read from arXiv v3 (camera-ready header says CCS '23) |
| khoury2023chatgpt | Crossref 10.1109/SMC53992.2023.10394237 ; arXiv 2304.09655 PDF pp. 1–3, 5 | Bibliographic fields; 21 programs, 5 initially correct, 7 of 16 corrected; Program 3 SQLi | arXiv v2 (Apr 2026 revision) read; numbers assumed same as SMC version |
| pedro2025p2sql | Crossref 10.1109/ICSE55347.2025.00007 ; OpenAlex abstract ; https://arxiv.org/abs/2308.01990 | ICSE title (differs from arXiv title), 5 authors (Coimbra added vs arXiv), pp. 1768–1780; 7 LLMs, 5 real-world apps, 4 defenses | - |
| feng2020codebert | https://aclanthology.org/2020.findings-emnlp.139/ ; https://arxiv.org/abs/2002.08155 | All fields incl. pp. 1536–1547, DOI | 512-token limit (not re-verified) |
| guo2021graphcodebert | https://arxiv.org/abs/2009.08366 | Title, 18 authors, "Accepted to ICLR 2021", key claims | No OpenReview/ICLR proceedings page fetched; url points to arXiv |
| wang2021codet5 | https://aclanthology.org/2021.emnlp-main.685/ ; https://arxiv.org/abs/2109.00859 | All fields incl. pp. 8696–8708, DOI | Defect-detection score not in abstract or README |
| lu2021codexglue | https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/c16a5320fa475530d9583c34fd356ef5-Abstract-round1.html ; https://arxiv.org/abs/2102.04664 ; https://github.com/microsoft/CodeXGLUE/tree/main/Code-Code/Defect-detection | Title, 22 authors, NeurIPS D&B 2021; 10 tasks / 14 datasets; defect-detection split and baseline accuracies (CodeBERT 62.08 etc.) | No volume/pages in proceedings page |
| zhou2019devign | https://proceedings.neurips.cc/paper/2019/hash/49265d2447bc3bbfe9e76306ce40a31f-Abstract.html ; https://arxiv.org/abs/1909.03496 | Title, authors, NeurIPS 32 (2019); 4 C projects; +10.51% acc, +8.68% F1; Conv +4.66%/+6.37% | Pages not shown; graph composition details |
| li2018vuldeepecker | Crossref 10.14722/ndss.2018.23158 ; https://arxiv.org/abs/1801.01681 ; OpenAlex abstract | Bibliographic fields; code gadgets; 4 vulns in Xen/Seamonkey/Libav | NDSS programme page 404; dataset size; BLSTM detail |
| li2022sysevr | Crossref 10.1109/TDSC.2021.3051525 ; https://arxiv.org/abs/1807.06756 | Vol 19, no 4, pp 2244–2258, Jul 2022; 15 vulns (7 unknown, 8 silently patched) in 4 products | - |
| chakraborty2022reveal | Crossref 10.1109/TSE.2021.3087402 ; https://arxiv.org/abs/2009.07235 | Vol 48, no 9, pp 3280–3296, Sep 2022; "up to 95%", "drops by more than 50%", 33.57% / 128.38% | The name "ReVeal" is not in the abstract |
| fu2022linevul | Crossref 10.1145/3524842.3528452 ; Semantic Scholar abstract | Bibliographic fields incl. subtitle; 188k+ functions; 160%-379% F1; 12%-25%; 29%-53%; 75%-100% | - |
| fan2020bigvul | Crossref 10.1145/3379597.3387501 ; Semantic Scholar abstract | Bibliographic fields; 3,754 vulns, 91 types, 348 projects | - |
| bhandari2021cvefixes | Crossref 10.1145/3475960.3475985 ; Semantic Scholar abstract | Bibliographic fields; 5365 CVEs, 1754 projects, 5495 commits, up to 9 June 2021 | Count of CWE-89 records in CVEfixes not checked |
| nikitopoulos2021crossvul | Crossref 10.1145/3468264.3473122 ; Semantic Scholar abstract | Bibliographic fields; ~1.4 GB, >40 languages, CVE ID per file | - |
| chen2023diversevul | Crossref 10.1145/3607199.3607242 ; Semantic Scholar abstract | Bibliographic fields; 18,945 / 330,492 functions, 150 CWEs, 7,514 commits; "not ready" conclusion | Language coverage not in abstract |
| ding2025primevul | Crossref 10.1109/ICSE55347.2025.00038 ; OpenAlex abstract ; https://arxiv.org/abs/2403.18624 | Bibliographic fields pp. 1729–1741; 68.26% vs 3.09% F1; GPT-3.5/4 "akin to random guessing" | - |
| medeiros2016wap | Crossref 10.1109/TR.2015.2457411 ; OpenAlex abstract (WWW'14 version 10.1145/2566486.2568024 also checked) | Vol 65, no 1, pp 54–69, Mar 2016; 388 vulns in 1.4M LOC; ~5% vs PhpMinerII, 45% vs Pixy | - |
| shar2013hybrid | Crossref 10.1109/ICSE.2013.6606610 ; OpenAlex abstract | Bibliographic fields pp. 642–651; 90%/85% supervised, 76%/39% unsupervised, six apps | - |
| li2025iris | https://proceedings.iclr.cc/paper_files/paper/2025/hash/582d4e27fa24168f3af1f4582655034b-Abstract-Conference.html ; https://arxiv.org/abs/2405.17238 | Title, authors, ICLR 2025; 120 vulns, CodeQL 27 vs IRIS 55; FDR −5 pp | arXiv v1 reported 69 (superseded) |
| thomas2009prepared | Crossref 10.1016/j.infsof.2008.08.002 | Bibliographic fields: vol 51, no 3, pp 589–598, Mar 2009 | **94% figure and "four case studies" seen only in secondary indexed abstracts (bohrium/typeset search snippets); ScienceDirect 403.** Re-check before quoting |
| fu2022vulrepair | Crossref 10.1145/3540250.3549098 ; OpenAlex abstract | Bibliographic fields pp. 935–947; 44% perfect prediction, 8,482 fixes, 1,754 projects, 13%-21%, 745/1,706 | - |
| pearce2023zeroshot | Crossref 10.1109/SP46215.2023.10179324 ; Semantic Scholar abstract | Bibliographic fields pp. 2339–2356, May 2023; "collectively repair 100%" of synthetic and hand-crafted scenarios | (Semantic Scholar lists year 2021 for the preprint; IEEE date is 2023) |
| rajapakse2022devsecops | Crossref 10.1016/j.infsof.2021.106700 ; Semantic Scholar abstract | Vol 141, art. 106700, Jan 2022; 54 studies, 21 challenges, 31 solutions, quotes | - |
| nist2022ssdf | Crossref 10.6028/NIST.SP.800-218 ; OpenAlex abstract | Title, authors (Souppaya, Scarfone, Dodson), Feb 2022, DOI; "core set of high-level secure software development practices" | Individual practice IDs (PW.x) not re-read |

## Sources checked but **not** included in the bib

| Item | URL / DOI | Status |
|---|---|---|
| OWASP Top 10 2017 A1 Injection | https://owasp.github.io/www-project-top-ten/2017/A1_2017-Injection | Verified A1 rank, "Injection flaws are very prevalent, particularly in legacy code". Dropped for the 55-entry cap; add if the history paragraph needs it |
| CISA AA23-158A (MOVEit) | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a | Verified (see cisa2024sqli row). Dropped for cap |
| Pixy (S&P 2006) | 10.1109/SP.2006.29 | Verified; FP "around 50%" |
| Wassermann & Su, PLDI 2007 | 10.1145/1250734.1250739 | Verified; grammar-based sound static SQLi analysis for PHP |
| Johnson et al., ICSE 2013 | 10.1109/ICSE.2013.6606613 | Verified; 20 developer interviews, false positives a barrier |
| Lipp et al., ISSTA 2022 | 10.1145/3533767.3534380 | Verified; C analyzers miss 47%–80% |
| Alqaradaghi & Kozsik, IEEE Access 2024 | 10.1109/ACCESS.2024.3389955 | Verified; 5 Java tools on Juliet, missed 13% of categories |
| Fu et al., TOSEM 2025 (Copilot weaknesses in GitHub) | 10.1145/3716848 | Verified (vol 34 no 8); 733 snippets, 29.5% Python / 24.2% JS; abstract does not mention CWE-89 |
| SecurityEval (MSR4P&S 2022) | 10.1145/3549035.3561184 | Verified; 130 samples, 75 CWE types |
| Tang et al., KBS 2020 (MLP SQLi) | 10.1016/j.knosys.2020.105528 | Verified; accuracy "over 99%" |
| SQLiGoT, Comput. Secur. 2016 | 10.1016/j.cose.2016.04.005 | Metadata verified; abstract numbers not accessible |
| Shar & Tan, IST 2013 | 10.1016/j.infsof.2013.04.002 | Metadata verified; abstract not accessible |
| Sun et al., Appl. Sci. 2023 (TextCNN+BiLSTM+BERT SQLi) | 10.3390/app13169466 | Verified; qualitative claims only |
| Alghawazi et al., JCP 2022 (SLR on ML SQLi detection) | 10.3390/jcp2040039 | Verified |
| Dysart & Sherriff, ISSRE 2008 (automated SQLi fix generator) | 10.1109/ISSRE.2008.44 | Verified; tested on phpBB v2.0 |
| Le Goues et al., CACM 2019 (APR overview) | 10.1145/3318162 | Verified |
| NIST SP 800-53 Rev. 5 | 10.6028/NIST.SP.800-53r5 | Verified title/date; SI-7(17) RASP text only via secondary sources |
| NIST SP 800-204C (DevSecOps) | 10.6028/NIST.SP.800-204C | Verified (Chandramouli, Mar 2022) |
| Flashpoint VulnDB | https://flashpoint.io/ignite/vulnerability-intelligence/ | "VulnDB® was acquired by Flashpoint in 2022"; commercial |
| VulDB (vuldb.com) | https://vuldb.com/ | **403, unverified** |
| PortSwigger SQLi page | https://portswigger.net/web-security/sql-injection | Second-order definition; parameterization can't cover table/column names or ORDER BY. Practitioner source; dropped for cap |
| Heartland/Gonzalez (DOJ 2009) | justice.gov press releases | **403/empty, unverified** |
| TalkTalk (ICO 2016) | ico.org.uk | **403, unverified** |
| Esposito et al. (SAST comparison) | arXiv 2403.09219 | Preprint; venue unverified |
| Purple Llama CyberSecEval | arXiv 2312.04724 | Abstract has no numbers; not used |
| Kaggle SQLi datasets | kaggle.com | Not fetched (client-rendered); cite the exact dataset page the code uses |
