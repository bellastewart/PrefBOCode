# 80 — Results figures in the BOPE Figure 3 style (r10, 2026-12-01)

Brief: present every results graph like BOPE Fig. 3 (row of small panels, one per problem, two-line titles,
x = budget, ±2 SE error bars, black oracle, dashed grey weak baseline, one framed legend below, sans-serif 8 pt).
Later coordinator note: apply the style to EVERY results graph (main + appendix), DejaVu Sans as Fig. 1, wording
"relevant variables" (not "hint"). No section .tex was edited.

## Files (all in `icml/figures/`, built at 6.75 in = \textwidth, include at 100 %)
| file | content | script |
|---|---|---|
| `fig_heldout_curves.pdf/png` | **new main Fig. 2**: regret vs comparisons, 5 held-out problems at d = 50, 10 seeds | `scripts/fig_regret_curves.py` |
| `fig_truss_curves.pdf/png` | **new main figure, Sec. 5.4**: regret vs comparisons, TRUSS25/72/120, confirmatory cells, seeds 10–29 | same |
| `fig_effort_vs_d.pdf/png` (+ `_eps1`, `_eps3`) | **old Fig. 3 restyled** as a full-width row of three (figure*) | `scripts/fig_comparisons_vs_d.py` |
| `fig_heldout_vs_d.pdf/png` | **appendix**: old Fig. 2 content (regret at 100 comp. vs d) restyled | `scripts/fig_regret_curves.py` |

Style lives in `scripts/style.py` (bottom section "r10"): `apply_bope()` (DejaVu Sans 8 pt for all text, ticks too;
left/bottom spines only, no grid), `B` (family -> label, colour, line style), `FAMILY` (log method -> family), `bkw()`.
One colour per method family in every results figure: PM-PBO-SD (ours) saturated blue `#0060B0`, thickest, first in
legend; PM-PBO light blue (effort figure only); preference-only BO muted orange; BOPE-then-refine muted green; proxy +
residual with guessed trade-off muted purple; BOPE dashed grey (weak baseline); oracle black. No markers (as BOPE);
bars without caps; ±1 % x-dodge so bars do not sit on top of each other.
Old column-width `fig_comparisons_vs_d.pdf` and `fig2_heldout_dimension.pdf` are left in place (old one rebuilt
byte-identically from `unused/fig_comparisons_vs_d_pre_bope_r10.py`), so the current build is not broken.
`fig4_family`, `fig5_breadth` are not referenced by any section (checked `\includegraphics`/`\figslot`); not restyled.

## Choices made from the paper
- "Ours" = `sim_design_composite_v3[_knownS]` = \oursSD (PM-PBO-SD), the paper's main variant. \ours (PM-PBO,
  `ours_v3_knownS`, 0.63) is not in the curve figures (baseline cut); it stays in the effort figure because its caption
  and text discuss both.
- Held-out oracle (black) = proxy + residual with the true trade-off (`residual_two_phase_trueg_knownS`), the row
  Table 3 marks ‡ "Oracle reference" (0.36). PBO given the true W (`v7_embed_heldout/pbo_v3_oracleA_knownS`, 1.25) is
  not drawn. Weak baseline (dashed grey) = BOPE (not given the relevant variables; it cannot use them).
- Truss "preference-only BO" = `pbo_v2_beta1` (the "earlier"/stronger PBO), because the main text's 0.94 ± 0.27 and
  Table 1's 5.63 refer to it. Truss oracle = `residual_two_phase_trueg`. Truss replications: per seed and truss, mean
  over the truss's two cells (the registered unit), so N = 20 per point.
- Log y in both curve figures (held-out 0.10–40, truss 2.7–33: > 1 decade). Shared y within each figure
  (sharey; tick labels on the left panel only, one y-label). Held-out y 0.05–60; truss y 2–40.
- Checkpoints are every 10 comparisons from 10 to 100 (no n = 0 checkpoint is logged). Regret in noise scales,
  read with `scripts/logs.py` straight from the run JSONs; RE35-native rescoring applied (does not touch d = 50).

## Number check at x = 100 (from the plotted data, `scripts/data_fig_regret_curves.csv`) — all match, no stop
Held-out d = 50, pooled over 5 problems × 10 seeds:
| method | figure | paper |
|---|---|---|
| PM-PBO-SD given rel. var. | 0.651 | 0.65 (text, Table 3 SD) |
| PM-PBO (effort fig. only) | 0.628 | 0.63 |
| PBO given rel. var. | 5.328 | 5.33 |
| BOPE, then refine | 1.450 | 1.45 |
| proxy + residual, guessed g | 3.850 | 3.85 |
| proxy + residual, true g (oracle) | 0.357 | 0.36 |
| BOPE | 18.65 | (not quoted at d = 50) |
Per problem (SD / PBO / BtR / guessed / oracle / BOPE): RE34 0.50/6.37/1.36/0.11/0.21/14.5; RE35 0.39/4.57/0.54/0.22/0.16/9.8;
RE41 0.38/5.43/1.22/14.40/0.11/15.0; RE42 1.35/6.89/3.37/4.12/1.10/36.7; RE61 0.62/3.40/0.76/0.40/0.21/17.2.
PBO given rel. var. vs d (appendix figure): native 0.11–0.51, d = 50 3.40–6.89 (text: same). SD max over d ≤ 1.35.

Trusses, pooled over 3 trusses × 2 cells × 20 seeds:
| method | figure | paper |
|---|---|---|
| PM-PBO-SD | 4.691 | — (implied 3.60 + 1.10 = 4.70) |
| preference-only BO (pbo_v2_beta1) | 5.633 | 5.63 (Table 1); SD lower by 0.94 (text 0.94) |
| BOPE, then refine | 3.595 | 3.60 (Table 1); SD − BtR = 1.10 (text 1.10) |
| proxy + residual, guessed g | 8.844 | SD lower by 4.15 (text 4.15) |
| proxy + residual, true g (oracle) | 3.850 | lower than SD by 0.84 (text 0.84) |
Per truss (SD / PBO / BtR / guessed / oracle): TRUSS25 4.68/5.34/3.37/3.84/3.26; TRUSS72 3.85/4.55/2.76/4.79/2.77;
TRUSS120 5.54/7.01/4.65/17.91/5.52. At 20 comparisons SD − PBO = +0.01 (text: −0.01 as PBO − SD) — consistent.
Effort figure: mean first-hit rises 28.2 → 44.0 (+16) for SD, 33.8 → 99.8 for PBO at target 2 (text: 16 ± 2; 60–67).

## Proposal: which figures to replace (for the style editor to decide/apply)
1. **Replace Fig. 2 (`fig:heldout`, regret vs d) with `fig_heldout_curves`** (regret vs comparisons at d = 50). It is
   the BOPE-Fig.-3 view of the primary test and shows the whole budget path, not just x = 100.
2. **Keep the effort-vs-d evidence as Fig. 3, restyled: `fig_effort_vs_d`** (row of three, figure*). It now carries the
   d-scaling story in the main text. Note: it becomes a `figure*` (was `figure` at \columnwidth); do NOT include the new
   PDF at \columnwidth (fonts would print at 48 %). If space is short, the alternative is to keep only its middle panel
   (mean ± 2 SE) as a single-column figure — ask me and I will build it.
3. **Move the regret-vs-d view to the appendix as `fig_heldout_vs_d`** (e.g. in app_experiments.tex near the held-out
   table) and change the sentence in §5.2 "\cref{fig:heldout} shows that the regret of preference-only BO rises with
   d ... 0.11 to 0.51 ... 3.40 to 6.89" to cite `fig:app-heldout-vs-d` (or `fig:effort`, whose PBO curves show the
   same rise). The numbers are unchanged.
4. **Add `fig_truss_curves` to §5.4** (new float). If page budget forbids, it can go to app_truss_conf.tex instead.
5. Effort figure caption changes: panels have titles instead of (a)/(b)/(c); "PBO not told" is no longer drawn.

## Ready-to-paste LaTeX (BOPE-style captions; a bold finding lead-in, as the paper's other captions use, is optional
## and given in brackets — drop it to match BOPE exactly)

```latex
\begin{figure*}[t]
  \centering
  \includegraphics[width=\textwidth]{figures/fig_heldout_curves.pdf}
  \vskip -0.05in
  \caption{[\textbf{Given the relevant variables, \oursSD\ approaches the oracle reference at $d=50$, while
  preference-only BO stays above 3 noise scales.}] Regret of the recommended design, in noise scales, after a given
  number of human comparisons on the five held-out problems lifted to $d=50$; every method except BOPE is given the
  relevant variables. ``Proxy + residual, true trade-off'' in black is an oracle reference that uses the true $g$,
  which no method could use in practice. CIs are $\pm2$ standard errors of the mean across 10 replications.}
  \label{fig:heldout}
  \vskip -0.1in
\end{figure*}

\begin{figure*}[t]
  \centering
  \includegraphics[width=\textwidth]{figures/fig_effort_vs_d.pdf}
  \vskip -0.05in
  \caption{[\textbf{The comparisons \ours\ and \oursSD\ need to reach regret 2 barely grow with $d$, while
  preference-only BO needs over 100 at $d=50$.}] Human comparisons needed to reach regret $\le2$ on the five held-out
  lifted problems, against design dimension (simulations not counted; exploratory and post hoc, 50 runs per point).
  Left, the Kaplan--Meier median with bootstrap 95\% intervals, where the open marker means not reached by 100; middle,
  the mean with unreached runs counted as 100, with CIs of $\pm2$ standard errors of the mean; right, the fraction of
  runs that reach the target, with 95\% Wilson intervals. Targets 1 and 3 are in \cref{app:exp-effort}.}
  \label{fig:effort}
  \vskip -0.1in
\end{figure*}

\begin{figure*}[t]
  \centering
  \includegraphics[width=\textwidth]{figures/fig_truss_curves.pdf}
  \vskip -0.05in
  \caption{[\textbf{On the trusses, without the relevant variables, \oursSD\ ends below preference-only BO but above
  BOPE, then refine.}] Regret of the recommended design, in noise scales, after a given number of human comparisons on
  the 25-, 72- and 120-bar trusses (confirmatory cells and seeds); no method is given the relevant variables.
  ``Proxy + residual, true trade-off'' in black is an oracle reference that uses the true $g$. CIs are $\pm2$ standard
  errors of the mean across 20 replications, each the mean over the truss's two cells.}
  \label{fig:truss}
  \vskip -0.1in
\end{figure*}

% appendix
\begin{figure*}[!htb]
  \centering
  \includegraphics[width=\textwidth]{figures/fig_heldout_vs_d.pdf}
  \caption{Regret after 100 human comparisons against design dimension on the five held-out problems (left-most
  point is the native dimension); every method except BOPE is given the relevant variables. ``Proxy + residual, true
  trade-off'' in black is an oracle reference. CIs are $\pm2$ standard errors of the mean across 10 replications.}
  \label{fig:app-heldout-vs-d}
\end{figure*}
```

## Visual check
Rendered at print size (300 dpi PNGs, width 6.75 in) and stacked under the BOPE Fig. 3 crop at equal physical width
(`notes/80_side_by_side_bope.png`): same layout grammar (row of panels, two-line titles, single left y-label, error-bar lines,
black oracle, dashed grey BOPE, framed legend below). Our text is larger than BOPE's (BOPE prints at ≈ 6–7 pt; ours
is 8 pt per the brief and the ≥ 7 pt rule). Five panels fit in one row at 8 pt with the x-label shortened to
"Comparisons" and the y tick labels shared; titles fit ("Target-then-minimize" is the widest). Legend is 3 columns ×
2 rows (6 entries do not fit in one row at 8 pt). No LaTeX is on PATH on this login node, so the page was not
compiled; the PDFs have exact \textwidth bounding boxes.
Known visual points: TRUSS72 BOPE-then-refine at 20 comparisons has a very wide bar (one outlier run); held-out lower
bars that cross 0.05 are clipped at the axis.

## Integration (approved, done 2026-12-01)
- sections/05_experiments.tex: Fig. 2 -> `fig_heldout_curves` (figure*, [t], `fig:heldout`); Fig. 3 -> `fig_effort_vs_d`
  (figure*, [t], `fig:effort`, caption rewritten for left/middle/right panels); §5.2 sentence now cites
  `fig:app-heldout-vs-d`; truss paragraph cites `\cref{fig:truss} in \cref{app:exp-truss-simb}` (numbers unchanged).
- sections/app_experiments.tex: `fig_heldout_vs_d` (Fig. 4, `fig:app-heldout-vs-d`) after Table `tab:heldout`, whose
  caption now cites it. sections/app_truss_simb.tex: `fig_truss_curves` (Fig. 5, `fig:truss`) after `tab:app-simb-cells`.
- Backups of the edited files: `paper_work/backup_r10/`. Build: `icml/build_final/main.pdf` (28 pages), TeX Live 2024,
  0 undefined references, 0 overfull boxes. Main text ends on p. 8 (Conclusion, col. 2; Impact Statement follows on p. 8),
  so no prose was cut. Both main figures sit at the top of p. 7. Renders: `paper_work/renders_final/page_*.png`
  (pp. 1–9, 22 = Fig. 4, 27–28 = truss table + Fig. 5).
