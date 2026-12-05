# Changes after PREREG.sha256 was first recorded (all before any screening row existed)
- 2026-12-03 ~09:05: `hidim_problems.py`: thread lock around the Mazda executable-copy setup (two threads of one process
  raced on the same temp file name; both Mazda screens crashed at start, before any number). No number is affected.
  hidim_problems.py sha256 45b20952… → see PREREG.sha256 (re-recorded). PREREG.md itself unchanged (372c1094…).
- 10:00: pilot_job.sh gained the repro-gate check and cache sync before launch (ANALYSIS.sha256 re-recorded); no result seen.
- 11:46: coordinator priority change (user): pilot HD_CEC_p35, then p38, p39 ahead of HD_MAZDA / HD_TRUSS200 (their regular jobs put on hold until p38/p39 start). Order only; protocol unchanged.
- 14:05: after p35/p38/p39 started, the remaining loose-rule CEC power tasks p34, p37 (interactive), p36 (regular), p42, p43 (next free node) were launched with the same protocol.
- 17:41: Truss200, p34, p36, p37, p42, p43 done; REPORT.md written with HD_MAZDA still running (regular job 62518856).
