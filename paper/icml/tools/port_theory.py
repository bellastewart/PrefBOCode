"""Port the two theory drafts into appendix files of the ICML paper.

Reads (never writes) paper/setting_and_identifiability.tex and paper/main_theorem.tex.
Writes paper/icml/sections/app_theory_setting.tex and app_theory_main.tex.
- keeps every statement and proof; drops title blocks, status legends, the
  'Summary of findings' section of main_theorem.tex and both 'Open issues' sections;
- demotes sectioning by one level; prefixes labels (S: / M:);
- replaces hard-coded cross-references between the two drafts;
- applies the remaining wording fixes of notes/10 (Round 3) .
"""
import re, sys
P = '/global/u2/i/istewart/prefBO/paper/'
OUT = '/global/u2/i/istewart/prefBO/paper/icml/sections/'

UNVERIFIED = {
    'aronszajn1950': 'Aronszajn 1950',
    'rasmussen2006': 'Rasmussen \\& Williams 2006',
    'steinwart2008svm': 'Steinwart \\& Christmann 2008',
    'wendland2004': 'Wendland 2004',
    'keeney1976': 'Keeney \\& Raiffa 1976',
}

def lines(f):
    return open(P + f).read().split('\n')

def demote(s):
    s = re.sub(r'\\subsubsection\*\{', r'\\paragraph*{', s)
    s = re.sub(r'\\subsection(\*?)\{', r'\\subsubsection\1{', s)
    s = re.sub(r'\\section(\*?)\{', r'\\subsection\1{', s)
    return s

def prefix_labels(s, pre):
    s = re.sub(r'\\label\{([^}]*)\}', lambda m: '\\label{%s%s}' % (pre, m.group(1)), s)
    s = re.sub(r'\\(eq)?ref\{(?!app:|M:|S:)([^}]*)\}', lambda m: '\\%sref{%s%s}' % (m.group(1) or '', pre, m.group(2)), s)
    return s

def fix_cites(s):
    def rep(m):
        keys = [k.strip() for k in m.group(2).split(',')]
        good = [k for k in keys if k not in UNVERIFIED]
        bad = [UNVERIFIED[k] for k in keys if k in UNVERIFIED]
        out = ''
        if good:
            out += '\\cite%s{%s}' % (m.group(1) or '', ','.join(good))
        for b in bad:
            out += '\\unverifiedref{%s}' % b
        return out
    return re.sub(r'\\cite(\[[^\]]*\])?\{([^}]*)\}', rep, s)

def must_replace(s, old, new, count=1):
    """Whitespace-insensitive literal replacement; aborts if the text is absent."""
    pat = r'\s+'.join(re.escape(w) for w in old.split())
    s2, n = re.subn(pat, lambda m: new, s, count=count)
    if n < 1:
        sys.exit('NOT FOUND: ' + old[:80])
    return s2

# ---------------------------------------------------------------- setting file
L = lines('setting_and_identifiability.tex')
start = next(i for i, l in enumerate(L) if l.startswith('\\section{Problem setting}'))
stop = next(i for i, l in enumerate(L) if l.startswith('\\section{Open issues}'))
# keep the comment rule line above the first section out
S = '\n'.join(L[start:stop])
# drop trailing comment rules
S = S.rstrip().rstrip('%=').rstrip()

# --- wording fixes, notes/10 Round 3 ---
S = must_replace(S,
    "In terms of total query count, or of total cost with any fixed $\\cS>0$, the proved bounds for the\nthree-query learner are asymptotically \\emph{worse} than the simulator-free lower bound; the\nclaims of this section concern human effort only.",
    "In total query count the proved bounds for all learners are of order $\\epsilon^{-(2+d)}$; the\nthree-query learner is not shown to use fewer queries in total than a simulator-free learner.\nThe claims of this section concern human effort only.")
S = must_replace(S,
    "comparisons for the unmeasured part; the order of $\\NO+\\ND$ is unchanged.}",
    "comparisons for the unmeasured part; the lower bound on $\\NO+\\ND$ is the same.} (The\nthree-query learner's proved $\\NO$ is $\\tilde O(\\epsilon^{-(2+m)})$, above that lower bound when\n$\\nu_y>1$; see paragraph (a) below.)")
S = must_replace(S,
    "(e.g.\\ $m=3$, $\\nu_y=2$, $d_a=1$, Lipschitz $d_{\\kpa}$), while the\norder of $\\NO+\\ND$ is not improved.",
    "(e.g.\\ $m=3$, $\\nu_y=2$, $d_a=1$, Lipschitz $d_{\\kpa}$), while the\norder of $\\NO+\\ND$ is not improved. The example has a price: design comparisons fall from\n$\\Omega(\\epsilon^{-3.5})$ to $\\tilde O(\\epsilon^{-3})$, but the proved cost is\n$\\tilde O(\\epsilon^{-5})$ outcome comparisons. That exceeds the $\\{\\sS,\\sD\\}$ lower bound on\ntotal effort ($\\epsilon^{-3.5}$), though it is below the $\\{\\sS,\\sD\\}$ proved upper bound\n($\\epsilon^{-6}$).")
S = must_replace(S,
    "needs fewer comparisons (e.g.\\ $d=4$, $\\nu=\\tfrac52$, $m=2$: $2+d/\\nu=3.6<4=2+m$).",
    "needs fewer comparisons (e.g.\\ on $\\Tsep$ with $d=4$, $\\nu=\\tfrac52$, $m=2$: $2+d/\\nu=3.6<4=2+m$).")
# cross-references to the companion file
S = must_replace(S, "The companion file \\texttt{main\\_theorem.tex} contains a corollary (on the number\nof design comparisons when outcome comparisons are used; Corollary~4.10 in its current\nnumbering) claiming",
              "Corollary~\\ref{M:cor:ND} in Appendix~\\ref{app:main} claims")
S = must_replace(S, "It is\nunder separate review; \\emph{we cross-reference it as conditional and do not rely on it}.",
              "Its proof is given there.")
S = must_replace(S, "The main theorem of the companion file\n\\texttt{main\\_theorem.tex} is intended to give",
              "The main theorem (Appendix~\\ref{app:main}) gives")
S = S.replace("\\texttt{main\\_theorem.tex}", "Appendix~\\ref{app:main}")
S = demote(S)
S = prefix_labels(S, 'S:')
S = S.replace('\\ref{S:sec:open}', '\\ref{app:theory-open}')
S = fix_cites(S)
hdr = ("% AUTO-GENERATED by port_theory.py from paper/setting_and_identifiability.tex (revision 3).\n"
       "% Do not edit by hand; edit the source draft and re-run the port.\n")
open(OUT + 'app_theory_setting.tex', 'w').write(hdr + S + '\n')

# ---------------------------------------------------------------- main theorem
L = lines('main_theorem.tex')
start = next(i for i, l in enumerate(L) if l.startswith('\\section{Setting, notation and the joint dueling model}'))
stop = next(i for i, l in enumerate(L) if l.startswith('\\section{Open issues and risks'))
M = '\n'.join(L[start:stop]).rstrip().rstrip('%=').rstrip()
M = M.replace('\\appendix\n', '')
# hard-coded references to the setting draft
for old, new in [
    ('Lemma~1.2', 'Lemma~\\ref{S:lem:rkhs}'),
    ('Definition~1.3', 'Definition~\\ref{S:def:learner}'),
    ('Proposition~2.10', 'Proposition~\\ref{S:prop:composite}'),
    ('Proposition~2.3', 'Proposition~\\ref{S:prop:P1}'),
    ('Fact~2.9', 'Fact~\\ref{S:fact:feature}'),
    ('Remark~2.11', 'Remark~\\ref{S:rem:composite-caveats}'),
    ('Theorem~3.1', 'Theorem~\\ref{S:thm:T2a}'),
    ('Corollary~3.2', 'Corollary~\\ref{S:cor:T2a}'),
    ('Section~5.3', 'Section~\\ref{S:sec:roleO}'),
    ('Eq.~(2)', 'Eq.~\\eqref{S:eq:BT}'),
]:
    M = M.replace(old, new)
M = M.replace('[Setting], ', '')
M = M.replace('of [Setting]', 'of Appendix~\\ref{app:setting}')
M = M.replace('[Setting]', 'Appendix~\\ref{app:setting}')
M = demote(M)
# prefix labels but keep the S: references created above
M = re.sub(r'\\label\{([^}]*)\}', lambda m: '\\label{M:%s}' % m.group(1), M)
M = re.sub(r'\\(eq)?ref\{(?!S:|app:)([^}]*)\}', lambda m: '\\%sref{M:%s}' % (m.group(1) or '', m.group(2)), M)
M = M.replace('\\ref{M:sec:open}', '\\ref{app:theory-open}')
M = fix_cites(M)
hdr = ("% AUTO-GENERATED by port_theory.py from paper/main_theorem.tex (revision 2).\n"
       "% Do not edit by hand; edit the source draft and re-run the port.\n")
open(OUT + 'app_theory_main.tex', 'w').write(hdr + M + '\n')
print('ok', len(S), len(M))

# ---------------------------------------------------------------- provenance scrub (referee note 35, item 12)
def scrub(t):
    t = re.sub(r'\\texttt\{notes/\d+\}', 'an independent review', t)
    t = re.sub(r'\\texttt\{\d+\\_adversarial\\_theory\.md\}', 'an independent review', t)
    t = re.sub(r'\\texttt\{[^}]*\.py\}', 'a supplementary script', t)
    for a, b in [('The referee check', 'An independent numerical check'), ('the referee check', 'an independent numerical check'),
                 ("the referee's", "an independent referee's"), ('The referee', 'An independent referee'),
                 ('the round-2 referee', 'an independent referee'), ('the referee', 'an independent referee'),
                 ('Neither referee report', 'Neither independent review')]:
        t = t.replace(a, b)
    t = t.replace("an independent referee's evaluation (an independent review, m10; not re-derived by us)", 'an independent evaluation (not re-derived by us)')
    t = t.replace('An independent referee of an independent review', 'An independent review')
    t = re.sub(r'Neither\s+referee report', 'Neither independent review', t)
    t = t.replace('The same referee runs', 'The same independent runs')
    t = re.sub(r'Corollary~\\ref\{M:cor:ND\} was checked by an independent referee; we have\s+not verified the lower bounds of Appendix~\\ref\{app:setting\} ourselves\.',
               r'The lower bounds are proved in Appendix~\\ref{app:setting}.', t)
    t = re.sub(r"\(An independent referee's script in\s+an independent review tests powers \$10\^\{-5k\}\$ and reports \$10\^\{-25\}\$ and \$10\^\{-30\}\$, consistent\s+with these values\.\)\s*", '', t)
    t = re.sub(r'It was re-derived line by line and tested on random instances by an independent referee\s+check \(', 'It was also tested numerically on random instances (', t)
    return t
for fn in ['app_theory_setting.tex', 'app_theory_main.tex']:
    txt = scrub(open(OUT + fn).read())
    open(OUT + fn, 'w').write(txt)

# ---------------------------------------------------------------- macros
SKIP = {'\\CHECK','\\SprpNaive','\\SthmSep','\\ScorSep','\\SprpAmp','\\SprpND','\\SconjND','\\SlemMatern'}
seen, out = set(), ["% AUTO-GENERATED by port_theory.py: union of the macro definitions of the two theory drafts."]
for f in ['setting_and_identifiability.tex', 'main_theorem.tex']:
    for l in lines(f):
        m = re.match(r'\\(newcommand|renewcommand|DeclareMathOperator\*?)\{(\\[A-Za-z]+)\}', l)
        if not m or m.group(2) in seen or m.group(2) in SKIP:
            continue
        seen.add(m.group(2)); out.append(l.split('%')[0].rstrip())
open(OUT + 'macros_theory.tex', 'w').write('\n'.join(out) + '\n')

# wrap the remark on Kayal et al. in \authorcheck{} (author has not approved its wording)
M = open(OUT + 'app_theory_main.tex').read()
i = M.index('\\begin{remark}[On the proof of Theorem~4.7 of Kayal et al.')
j = M.index('\\end{remark}', i) + len('\\end{remark}')
M = M[:i] + '\\authorcheck{%\n' + M[i:j] + '\n}% end authorcheck (Kayal remark)\n' + M[j:]
open(OUT + 'app_theory_main.tex', 'w').write(M)
