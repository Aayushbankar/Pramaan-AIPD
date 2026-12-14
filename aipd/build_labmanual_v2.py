#!/usr/bin/env python3
"""Rebuild filled lab manual mirroring the ORIGINAL blank manual structure (A-O per practical),
injecting Pramaan content into K (Observations) and L (Conclusion) from aipd/practicals/*.md.
Original: /home/legion/college/sem_5/docs/AIPD/AIPD_lab_manual.pdf (79 pp)
"""
import fitz, re, pathlib, html

ORIG = pathlib.Path("/home/legion/college/sem_5/docs/AIPD/AIPD_lab_manual.pdf")
HERE = pathlib.Path(__file__).parent
PRACS = HERE / "practicals"

def esc(s):
    s = re.sub(r"\s+", " ", s or "").strip()
    for a, b in [("\\", " "), ("&", "\\&"), ("%", "\\%"), ("$", "\\$"), ("#", "\\#"), ("_", "\\_"),
                 ("₹", "Rs. "), ("≥", "at least"), ("→", "->"), ("—", "--"), ("–", "--"),
                 ("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("•", "-"), ("…", "...")]:
        s = s.replace(a, b)
    s = re.sub(r"[*`]+", "", s)
    s = s.replace("{}", "")
    return s

doc = fitz.open(ORIG)
full = "\n".join(f"<<<PAGE {i+1}>>>\n" + p.get_text() for i, p in enumerate(doc))

# ---- split practicals ----
starts = [m.start() for m in re.finditer(r"Practical No\.?\s*\d+\s*:", full)]
print("practicals found:", len(starts))
segments = []
for i, st in enumerate(starts):
    en = starts[i+1] if i+1 < len(starts) else full.find("Lab Manual is prepared by", st)
    segments.append(full[st:en if en > 0 else len(full)])

def section(seg, letter, next_letters):
    # find "X. ..." heading; capture until next heading or page marker end
    pat = re.compile(r"(?:^|\n)\s*" + letter + r"\.\s*([A-Z][^\n]{3,80})\n(.*?)(?=(?:\n\s*[A-P]\.\s+[A-Z])|\Z)", re.S)
    m = pat.search(seg)
    if not m: return None
    body = re.sub(r"<<<PAGE \d+>>>", "", m.group(2))
    body = re.sub(r"AI Product Design \(DI05016021\)", "", body)
    body = re.sub(r"\d+ \| Page", "", body)
    return (m.group(1).strip(), body.strip())

def get(sec):
    return sec if sec else ("", "")

# ---- filled K/L content from practicals/*.md ----
filled = {}
for f in sorted(PRACS.glob("*.md")):
    n = int(f.name[1:3]); txt = f.read_text()
    obs = re.search(r"## Observations\s*\n(.*?)(?=\n## |\Z)", txt, re.S)
    con = re.search(r"## Conclusion\s*\n(.*?)(?=\n## |\Z)", txt, re.S)
    # also gather all other sections as extra observation material (first 3 non-obs sections merged)
    extras = []
    for h, b in re.findall(r"## ([^\n]+)\n(.*?)(?=\n## |\Z)", txt, re.S):
        if h.strip().lower() not in ("observations", "conclusion", "quiz answers", "references"):
            extras.append((h.strip(), b.strip()))
    filled[n] = (obs.group(1).strip() if obs else "", con.group(1).strip() if con else "", extras)

DIAGRAM = {2: "diagrams/architecture.png", 4: "diagrams/journey.png", 5: "diagrams/wireframe.png",
           7: "diagrams/bmc.png", 9: "campaign/campaign_poster.png"}

RUBRIC = r"""
\begin{longtable}{p{3.2cm}p{1.6cm}p{3.4cm}p{3.4cm}p{3.2cm}p{1.2cm}}
\toprule Criteria & Weightage & Good (5-4) & Satisfactory (3-2) & Need Improvement (1-0) & Marks\\\midrule
\endfirsthead
C1: Problem Understanding \& Analysis & 20\% & Clearly understands problem and user requirements & Partial understanding, minor gaps & Limited understanding & \\
C2: Application of Knowledge \& Skills & 20\% & Correctly applies concepts, methods, tools & Partially applies, minor errors & Limited/incorrect application & \\
C3: Quality \& Creativity of Output & 20\% & Complete, accurate, creative, meets all requirements & Partially complete/accurate & Incomplete or does not meet requirements & \\
C4: Interpretation \& Justification & 20\% & Clearly explains results, justifies decisions & Partial explanation & Unclear/incomplete explanation & \\
C5: Documentation \& Presentation & 20\% & Well-organised, properly documented & Adequately documented, minor issues & Poorly organised/incomplete & \\
\bottomrule
\end{longtable}
Total Marks: \_\_\_\_\_\_\_\_ \qquad Signature: \_\_\_\_\_\_\_\_\_\_\_\_
"""

out = []
out.append(r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=2.2cm]{geometry}\usepackage{graphicx}\usepackage{hyperref}\usepackage{longtable}\usepackage{booktabs}\usepackage{enumitem}\usepackage{amssymb}
\graphicspath{{./}}
\setlength{\parskip}{4pt}
\title{AI Product Design (DI05016021) --- Laboratory Manual (Filled) --- Product: Pramaan}
\author{Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ \quad Enrollment No.: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ \quad Branch: IT, 5th Semester \quad Institute: \_\_\_\_\_\_\_\_\_\_\_\_\_\_}
\date{Academic Term: \_\_\_\_\_\_\_\_\_\_}
\begin{document}\maketitle
\tableofcontents\newpage""")

out.append(r"""
\section*{Certificate}\addcontentsline{toc}{section}{Certificate}
This is to certify that Mr./Ms \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Enrollment No. \_\_\_\_\_\_\_\_\_\_\_\_ of 5th Semester of Diploma in Information Technology of \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ (GTU Code) has satisfactorily completed the term work in course ``AI Product Design (DI05016021)'' for the academic year \_\_\_\_\_ term \_\_\_\_\_ prescribed in GTU Curriculum.\\[2cm]
Place: \_\_\_\_\_\_\_\_\_ \quad Date: \_\_\_\_\_\_\_\_\_\_\\[2.5cm]
Signature of Course Faculty \hfill Head of the Department\newpage

\section*{Preface}\addcontentsline{toc}{section}{Preface}
Artificial Intelligence is transforming how products are designed, developed and delivered. This laboratory manual is prepared according to the AI Product Design syllabus for Diploma students and provides practical experiments on problem identification, user persona creation, journey mapping, AI product lifecycle, MVP, feature prioritization, monetization, Business Model Canvas, AI APIs, token costs and AI evaluation. \textbf{Filled-product note:} all 12 practicals use one real product --- \textbf{Pramaan}, an analytical-AI backtesting product for NSE equities (deterministic T+1 engine, full Indian statutory cost stack, DSR/CPCV overfitting verdict) --- because the manual instructs students to reuse Practical No.1's idea throughout. A GenAI explainer is \textit{proposed} in Practical 8 with human-in-the-loop review; it is not claimed as shipped. All numbers trace to committed artifacts in the companion repository (see EVIDENCE\_MAP.md).\newpage

\section*{Programme Outcomes (POs)}\addcontentsline{toc}{section}{Programme Outcomes}
PO-01 Apply knowledge of mathematics, science, engineering fundamentals and specialization to practical procedures. PO-02 Identify and analyse well-defined engineering problems. PO-03 Design solutions with public health/safety and societal consideration. PO-04 Conduct investigations using codes/catalogues and standard tests. PO-05 Apply appropriate techniques, resources and modern IT tools, aware of limitations. PO-06 Evaluate sustainable-development impacts (society, economy, health/safety, legal, environment). PO-07 Commit to professional ethics and compliance with laws. PO-08 Function effectively individually and in teams. PO-09 Communicate effectively and document. PO-10 Demonstrate engineering-management awareness as team member/leader. PO-11 Recognise need for independent updating.\newpage

\section*{Practical Outcome -- Course Outcome Matrix}\addcontentsline{toc}{section}{PO-CO Matrix}
Course Outcomes: CO1 Describe fundamental concepts of AI products/models. CO2 Use design thinking for user-centric AI. CO3 Utilise product lifecycle, prioritization and business models. CO4 Discuss AI in social media/content/recommendation and risks. CO5 Explain privacy, governance, responsible AI. CO6 Apply AI-threat knowledge to mitigations.
\begin{center}\begin{tabular}{p{0.7cm}p{9.5cm}cccccc}
\toprule Sr. & Practical Outcome & CO1 & CO2 & CO3 & CO4 & CO5 & CO6\\\midrule
1&Define AI product idea, problem, users, 3 core features&$\checkmark$&&&&&\\
2&Architecture: Data, Model, Interface, Feedback&$\checkmark$&&&&&\\
3&Data components, classification, risks&$\checkmark$&&&&$\checkmark$&\\
4&Persona, Empathy Map, Journey Map&&$\checkmark$&&&&\\
5&Interaction flow + UI wireframe&&$\checkmark$&&&&\\
6&MVP + prioritization matrix&&&$\checkmark$&&&\\
7&Business Model Canvas + monetization&&&$\checkmark$&&&\\
8&AI integration plan: API, cost, security&&&$\checkmark$&&&\\
9&Social media campaign + content&&&&$\checkmark$&&\\
10&No-code prototype + demo video&&&&$\checkmark$&&\\
11&Data Protection Plan + Ethical Policy&&&&&$\checkmark$&\\
12&AI risk assessment + mitigation&&&&&&$\checkmark$\\
\bottomrule\end{tabular}\end{center}\newpage

\section*{Guidelines to Course Faculty}\addcontentsline{toc}{section}{Guidelines}
1. Demonstrate each experiment with implementation strategies from the curriculum. 2. Explain industrial relevance before each experiment. 3. Involve all students hands-on. 4. Ensure skills develop by questioning. 5. Use 2 lab hours effectively; complete write-up with quiz. 6. Encourage peer learning via fast learners.

\section*{Instructions for Students}\addcontentsline{toc}{section}{Instructions}
1. Work in groups; record all observations. 2. Develop industry maintenance skills. 3. Build hands-on confidence. 4. Evolve more ideas and innovations. 5. Refer to magazines/data books. 6. Submit practicals on date/time. 7. Prepare well before viva/write-up submission.\newpage
""")

for idx, seg in enumerate(segments, 1):
    title_m = re.match(r"Practical No\.?\s*\d+\s*:\s*(.+?)\n", seg, re.S)
    title = (title_m.group(1).replace("\n", " ").strip() if title_m else f"Practical {idx}")
    title = re.sub(r"\s+", " ", title)
    out.append(f"\\section*{{Practical No.{idx}: {esc(title)}}}\\addcontentsline{{toc}}{{section}}{{Practical {idx}}}\nDate: ....................\\\\\n")
    for letter in "ABCDEFGHIJ":
        sec = section(seg, letter, "")
        if not sec: continue
        head, bodytxt = sec
        # Practical-11 original mislabels with K/L/M/N/O/P — normalise labels to A-O by position is complex; keep original heading text
        bodytxt = re.sub(r"<<<PAGE \d+>>>", "", bodytxt)
        out.append(f"\\subsection*{{{letter}. {esc(head)}}}\n{esc(bodytxt)}\n\n")
    # K Observations (filled)
    obs, con, extras = filled.get(idx, ("", "", []))
    out.append("\\subsection*{K. Observations and Calculations/Input-Output (Filled for Pramaan)}\n")
    for h, b in extras:
        out.append(f"\\textbf{{{esc(h)}:}} {esc(b)}\n\n")
    if obs: out.append(f"{esc(obs)}\n\n")
    if idx in DIAGRAM:
        out.append(f"\\begin{{figure}}[h]\\centering\\includegraphics[width=0.95\\textwidth]{{{DIAGRAM[idx]}}}\\caption{{{esc(title)}}}\\end{{figure}}\n")
    out.append("\\vspace{2cm}\n\\hrulefill\\ (observation space)\\newpage\n")
    # L Conclusion, M Quiz (from original), N References (original + evidence)
    out.append(f"\\subsection*{{L. Conclusion}}\n{esc(con) if con else 'See observations above; conclusions are recorded per practical in the companion writeup files.'}\n\n")
    for letter, label in [("M", "Practical related Quiz"), ("N", "References / Suggestions")]:
        sec = section(seg, letter, "")
        if sec:
            out.append(f"\\subsection*{{{letter}. {esc(sec[0])}}}\n{esc(sec[1])}\n\n")
    out.append("\\textbf{Pramaan evidence:} see EVIDENCE\\_MAP.md (experiments/, src/api/, cost\\_profiles/, privacy-policy.md).\n\n")
    out.append(f"\\subsection*{{O. Assessment-Rubrics}}\\n{RUBRIC}\n\\newpage\n")

out.append(r"""
\section*{Continuous Assessment Sheet}\addcontentsline{toc}{section}{Continuous Assessment}
Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ \quad Enrolment No: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ \quad Term: \_\_\_\_\_\_\_\_\_\_
\begin{longtable}{p{0.7cm}p{9.5cm}p{1.3cm}p{2.2cm}p{1.8cm}p{1.4cm}}
\toprule Sr. & Practical Outcome & Page & Date & Marks (25) & Sign\\\midrule\endfirsthead
1&Define AI product idea, problem, users, features&&&\\
2&Architecture: Data/Model/Interface/Feedback&&&\\
3&Data components, classification, risks&&&\\
4&Persona, Empathy Map, Customer Journey&&&\\
5&Interaction flow + UI wireframe&&&\\
6&MVP + prioritization matrix&&&\\
7&Business Model Canvas + monetization&&&\\
8&AI integration plan: API, cost, security&&&\\
9&Social media campaign + content&&&\\
10&No-code prototype + demo video&&&\\
11&Data Protection Plan + Ethical Policy&&&\\
12&AI risk assessment + mitigation&&&\\
\bottomrule\end{longtable}
\end{document}
""")

(HERE / "LAB_MANUAL_AIPD_PRAMAAN.tex").write_text("\n".join(out))
print("tex rebuilt, practicals:", len(segments))
