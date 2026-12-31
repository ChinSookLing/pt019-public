# A03 check — A00 R35-E, 2026-12-19 10:45
- zip sha 919263517fa015e68937d2cd55ed59a9a43c49ca39456bab2cfea3b732fab358; SHA256SUMS 42/42 OK.
- replay.sh x2: rc=0, logs identical (~7 s): "R35-E TEST | ... D10 matched".
- A03 exact check: all 31 certificates in D10.jsonl: 0<a<D, residues match, N*min(r,D-r)>=D for all 7 rows; 0 bad (incl. 155-digit family member).
- A03 own error acknowledged: R35-open SHA256SUMS line 3 listed itself (generated before exclusion). Six real files correct. Future: exclude SHA256SUMS from its own list.
- A03: confirmed DeepSeek note: forge35.py line 57 'if G in (1,2): return None' (G=4 not excluded in code; main text excludes G=4). No false certificate (total<d gate); needs small fix or wording.
