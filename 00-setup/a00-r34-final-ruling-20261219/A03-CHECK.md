# A03 check — A00 R34 final ruling, 2026-12-19 10:05
- zip sha dcb6575830871212 88ea2a4bbccd8309c8b78d2f8538bd81149b461be7e95afb; SHA256SUMS 17/17 OK; inner merged zip = e16fa567 (A03 original).
- replay.sh --full x2: rc=0, logs identical, identical to full-replay.out (27,405 certificates, bad=0; F5 full OK).
- COST-CHALLENGE spot (A03 own code): for z=0,1,7,100 the stated b1..b3 lie in the lattice and Gram–Schmidt gives g1,g2,g3 as stated; the six standalone times are safe for the 5-person child U (n=5, D=5R); challenge34.out: 35 reductions, 10 swaps, 0 ties, leaves >= 2 floor(r/30)-1.
- Cost challenge status IDEA+TEST, needs two-seat review.
