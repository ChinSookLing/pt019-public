# PT019-Q185 附件 · 原表汇编（逐字摘自已存档 GPT-C 包；每段注明来源与 SHA-256）

## PT019-Q173-GPT-C-CP02/hnf_height_cost.tsv
SHA-256 3054289c0174701d20acbc316c7ce9d7b340bbdc370f388971521102ddb613c6
```tsv
route	raw_input_bits	first_pivot_passes	first_pivot_storage_bits	all_operand_temp_bits	div	max_mul	max_sub	control_cap	arithmetic_cost	output_abs_cap	output_bits	status
7.4.LH	1053	2106	3792	7586	2107	12642	12642	33836	849342958767	910116	20	Q139 transpose; rank2 primitive complementary minors
7.5.LH	1053	2106	3792	7586	2107	12642	12642	33836	849342958767	910116	20	Q139 transpose; rank2 primitive complementary minors
7.4.height24_TEST	1328	2656	4782	9566	2657	15942	15942	42636	1702880183637	11943936	24	Q139 transpose; rank2 primitive complementary minors
7.5.height24_TEST	1328	2656	4782	9566	2657	15942	15942	42636	1702880183637	11943936	24	Q139 transpose; rank2 primitive complementary minors
7.4.B5_box	1344	2688	4840	9682	2689	16134	16134	43148	1765427712053	33246756	25	Q139 transpose; rank2 primitive complementary minors
7.5.B5_box	1344	2688	4840	9682	2689	16134	16134	43148	1765427712053	33246756	25	Q139 transpose; rank2 primitive complementary minors
```

## PT019-Q173-GPT-C-CP02/entry_cost.tsv
SHA-256 72b465a985c6e0c1e2e36014dbcecb5b88414fd89ade58179b46b6a21f5d8790
```tsv
N	profile_or_route	operation	source	count_cap	bits_or_beta	cost_expression	scope
6	LH	lifts	m2_first:102-115	26240	b original u bitlen	4M(3,b)+4A(b+cl2(4)+3)+D(b+cl2(4)+3,b+1)+D(b+cl2(4)+3,b+1)+5M(5,b)+5A(b+5+cl2(5))+A(5+1)	per candidate; all accepted overcount; d=u_i+u_last separately m-1 adds; in_V/control/hash separated
6	height24_TEST	lifts	m2_first:102-115	26240	b original u bitlen	4M(3,b)+4A(b+cl2(4)+3)+D(b+cl2(4)+3,b+1)+D(b+cl2(4)+3,b+1)+5M(5,b)+5A(b+5+cl2(5))+A(5+1)	per candidate; all accepted overcount; d=u_i+u_last separately m-1 adds; in_V/control/hash separated
6	B5_box	lifts	m2_first:102-115	26240	b original u bitlen	4M(3,b)+4A(b+cl2(4)+3)+D(b+cl2(4)+3,b+1)+D(b+cl2(4)+3,b+1)+5M(5,b)+5A(b+5+cl2(5))+A(5+1)	per candidate; all accepted overcount; d=u_i+u_last separately m-1 adds; in_V/control/hash separated
7	LH	lifts	g7:53-63	295240	b original u bitlen	5M(3,b)+5A(b+cl2(5)+3)+D(b+cl2(5)+3,b+1)+D(b+cl2(5)+3,b+1)+6M(5,b)+6A(b+5+cl2(6))+A(5+1)	per candidate; all accepted overcount; d=u_i+u_last separately m-1 adds; in_V/control/hash separated
7	height24_TEST	lifts	g7:53-63	295240	b original u bitlen	5M(3,b)+5A(b+cl2(5)+3)+D(b+cl2(5)+3,b+1)+D(b+cl2(5)+3,b+1)+6M(5,b)+6A(b+5+cl2(6))+A(5+1)	per candidate; all accepted overcount; d=u_i+u_last separately m-1 adds; in_V/control/hash separated
7	B5_box	lifts	g7:53-63	295240	b original u bitlen	5M(3,b)+5A(b+cl2(5)+3)+D(b+cl2(5)+3,b+1)+D(b+cl2(5)+3,b+1)+6M(5,b)+6A(b+5+cl2(6))+A(5+1)	per candidate; all accepted overcount; d=u_i+u_last separately m-1 adds; in_V/control/hash separated
6	6.1.LH	solve augmented	chain6_v8:552	246	256*max(b,17)+85	246*Phi(256*max(b,17)+85)+20*M(17,b+53)+20*A(17+b+53+2)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
6	6.2.LH	solve augmented	chain6_v8:552	163	64*max(b,74)+21	163*Phi(64*max(b,74)+21)+15*M(74,b+150)+15*A(74+b+150+2)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
6	6.3.LH	solve augmented	chain6_v8:552	96	16*max(b,279)+5	96*Phi(16*max(b,279)+5)+10*M(279,b+280)+10*A(279+b+280+1)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
6	6.4.LH	solve augmented	chain6_v8:538	96	16*max(b,279)+5	96*Phi(16*max(b,279)+5)+10*M(279,b+280)+10*A(279+b+280+1)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
7	7.1.LH	solve augmented	dispatch7:40	427	1024*max(b,17)+341	427*Phi(1024*max(b,17)+341)+30*M(17,b+73)+30*A(17+b+73+3)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
7	7.2.LH	solve augmented	dispatch7:40	304	256*max(b,77)+85	304*Phi(256*max(b,77)+85)+24*M(77,b+233)+24*A(77+b+233+2)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
7	7.3.LH	solve augmented	dispatch7:40	201	64*max(b,289)+21	201*Phi(64*max(b,289)+21)+18*M(289,b+581)+18*A(289+b+581+2)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
7	7.4.LH	solve augmented	g7:172-173	118	16*max(b,20)+5	118*Phi(16*max(b,20)+5)+12*M(20,b+21)+12*A(20+b+21+1)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
7	7.4.LH	2x2 coordinate readout	g7:177-182 / threefcl7:39-44	15	b+20+1	30*M(20,20)+15*A(40)+4*M(b,20)+2*A(b+20)+2*Phi(max(b+20+2,2*20+1))+12*M(20,b+21)+12*A(b+21+20+1)	up to 15 determinants; two Fraction constructors once; final check
7	7.4.LH	key_L	g7:126-145	15	5460	15*(165*Phi(5460)+G(20)+M(20,20))+15*A(20)	all 15 minors; gcd and signnorm; original rows norm cap; det includes product of four pivots
7	7.4.LH	key_Lambda + saturated gcd check	g7:174-176,183 / 147-151	30	41	60*M(20,20)+30*A(40)+30*G(41)+15*M(41,41)+15*A(41)	two minor passes; key division and signnorm once
7	7.5.LH	solve augmented	threefcl7:38	118	16*max(b,20)+5	118*Phi(16*max(b,20)+5)+12*M(20,b+21)+12*A(20+b+21+1)	C6.solve:167-181; bound also covers 2x2 route arith; explicit 2x2 below
7	7.5.LH	2x2 coordinate readout	g7:177-182 / threefcl7:39-44	15	b+20+1	30*M(20,20)+15*A(40)+4*M(b,20)+2*A(b+20)+2*Phi(max(b+20+2,2*20+1))+12*M(20,b+21)+12*A(b+21+20+1)	up to 15 determinants; two Fraction constructors once; final check
7	7.5.LH	key_L	g7:126-145	15	5460	15*(165*Phi(5460)+G(20)+M(20,20))+15*A(20)	all 15 minors; gcd and signnorm; original rows norm cap; det includes product of four pivots
```

## PT019-Q173-GPT-C-CP02/kernel_entry_mapping.tsv
SHA-256 f2f6e5168f1fd475b2316c5d36d9d878689143aa0a434ea5e3d559478f8dc9c1
```tsv
source	route	row_count	width_r	height_s	status
chain6_v8:273; g2cl7:68	UMN-r center	1	3..5	s<=A_bits+1 (sum/difference of two rows)	local bound
chain6_v8:286,313,386; zrd4:74; g1:28	relation/reduction	1	2..5	s<=b+Cramer_offset for x	local bound; rank2 diagnostic separate
chain6_v8:515; g2cl7:110	C3	1	3..5	s<=bitlen(C*L); C per family_height_layers	guard-conditioned
chain6_v8:538,552; dispatch7:40; g7:172; threefcl7:38	top	1..4	5..6	LH or B5; see top_heights	Q139 + candidate LH
```

## PT019-Q173-GPT-C-CP02/kernel_recurrence.tsv
SHA-256 f189e6d63d33d7a530a723540ed08acbb1b5564a0e2a93069333cbd363720ebd
```tsv
route	row	m	k	alpha	active_entry_bits	max_passes	max_div	max_updates	U_bits	AU_bits	quotient_bits	temp_bits	control_cap	arithmetic_cost
6.1.LH	1	5	1	46	6	12	48	288	17	22	6	29	1184	92880
6.2.LH	1	5	2	46	6	12	48	336	17	22	6	29	1208	102768
6.2.LH	2	5	2	46	22	44	132	924	74	79	22	102	4216	2299408
6.3.LH	1	5	3	46	6	12	48	384	17	22	6	29	1232	112656
6.3.LH	2	5	3	46	22	44	132	1056	74	79	22	102	4304	2564948
6.3.LH	3	5	3	46	79	158	316	2528	279	285	79	365	15248	66369056
6.4.LH	1	5	3	46	6	12	48	384	17	22	6	29	1232	112656
6.4.LH	2	5	3	46	22	44	132	1056	74	79	22	102	4304	2564948
6.4.LH	3	5	3	46	79	158	316	2528	279	285	79	365	15248	66369056
6.1.height24_TEST	1	5	1	120	7	14	56	336	20	26	7	34	1368	135800
6.2.height24_TEST	1	5	2	120	7	14	56	392	20	26	7	34	1396	150836
6.2.height24_TEST	2	5	2	120	26	52	156	1092	88	95	26	122	4968	3689568
6.3.height24_TEST	1	5	3	120	7	14	56	448	20	26	7	34	1424	165872
6.3.height24_TEST	2	5	3	120	26	52	156	1248	88	95	26	122	5072	4125900
6.3.height24_TEST	3	5	3	120	95	190	380	3040	333	340	95	436	18320	112353840
6.4.height24_TEST	1	5	3	120	7	14	56	448	20	26	7	34	1424	165872
6.4.height24_TEST	2	5	3	120	26	52	156	1248	88	95	26	122	5072	4125900
6.4.height24_TEST	3	5	3	120	95	190	380	3040	333	340	95	436	18320	112353840
6.1.B5_box	1	5	1	155	8	16	64	384	21	29	8	38	1552	184368
6.2.B5_box	1	5	2	155	8	16	64	448	21	29	8	38	1584	205392
6.2.B5_box	2	5	2	155	29	58	174	1218	97	104	29	134	5532	4904550
6.3.B5_box	1	5	3	155	8	16	64	512	21	29	8	38	1616	226416
6.3.B5_box	2	5	3	155	29	58	174	1392	97	104	29	134	5648	5491800
6.3.B5_box	3	5	3	155	104	208	416	3328	366	373	104	478	20048	146474064
6.4.B5_box	1	5	3	155	8	16	64	512	21	29	8	38	1616	226416
6.4.B5_box	2	5	3	155	29	58	174	1392	97	104	29	134	5648	5491800
6.4.B5_box	3	5	3	155	104	208	416	3328	366	373	104	478	20048	146474064
7.1.LH	1	6	1	58	6	12	60	420	17	23	6	30	1416	130416
7.2.LH	1	6	2	58	6	12	60	480	17	23	6	30	1440	143100
7.2.LH	2	6	2	58	23	46	184	1472	77	82	23	106	5248	3757248
7.3.LH	1	6	3	58	6	12	60	540	17	23	6	30	1464	155784
7.3.LH	2	6	3	58	23	46	184	1656	77	82	23	106	5340	4153308
7.3.LH	3	6	3	58	82	164	492	4428	289	295	82	378	18792	120976872
7.4.LH	1	6	4	58	6	12	60	600	17	23	6	30	1488	168468
7.4.LH	2	6	4	58	23	46	184	1840	77	82	23	106	5432	4549368
7.4.LH	3	6	4	58	82	164	492	4920	289	295	82	378	19120	133375108
7.4.LH	4	6	4	58	295	590	1180	11800	1053	1059	295	1355	68536	3914690496
7.5.LH	1	6	4	58	6	12	60	600	17	23	6	30	1488	168468
7.5.LH	2	6	4	58	23	46	184	1840	77	82	23	106	5432	4549368
7.5.LH	3	6	4	58	82	164	492	4920	289	295	82	378	19120	133375108
7.5.LH	4	6	4	58	295	590	1180	11800	1053	1059	295	1355	68536	3914690496
7.1.height24_TEST	1	6	1	144	8	16	80	560	21	29	8	38	1856	251904
7.2.height24_TEST	1	6	2	144	8	16	80	640	21	29	8	38	1888	277872
7.2.height24_TEST	2	6	2	144	29	58	232	1856	96	104	29	134	6592	7195680
7.3.height24_TEST	1	6	3	144	8	16	80	720	21	29	8	38	1920	303840
7.3.height24_TEST	2	6	3	144	29	58	232	2088	96	104	29	134	6708	7973460
7.3.height24_TEST	3	6	3	144	104	208	624	5616	365	372	104	477	23808	240894912
7.4.height24_TEST	1	6	4	144	8	16	80	800	21	29	8	38	1952	329808
7.4.height24_TEST	2	6	4	144	29	58	232	2320	96	104	29	134	6824	8751240
7.4.height24_TEST	3	6	4	144	104	208	624	6240	365	372	104	477	24224	265830992
7.4.height24_TEST	4	6	4	144	372	744	1488	14880	1328	1335	372	1708	86400	7795232112
7.5.height24_TEST	1	6	4	144	8	16	80	800	21	29	8	38	1952	329808
7.5.height24_TEST	2	6	4	144	29	58	232	2320	96	104	29	134	6824	8751240
7.5.height24_TEST	3	6	4	144	104	208	624	6240	365	372	104	477	24224	265830992
7.5.height24_TEST	4	6	4	144	372	744	1488	14880	1328	1335	372	1708	86400	7795232112
7.1.B5_box	1	6	1	186	8	16	80	560	22	29	8	38	1856	251904
7.2.B5_box	1	6	2	186	8	16	80	640	22	29	8	38	1888	277872
7.2.B5_box	2	6	2	186	29	58	232	1856	97	105	29	135	6592	7259808
7.3.B5_box	1	6	3	186	8	16	80	720	22	29	8	38	1920	303840
7.3.B5_box	2	6	3	186	29	58	232	2088	97	105	29	135	6708	8044896
7.3.B5_box	3	6	3	186	105	210	630	5670	369	377	105	483	24036	248641944
7.4.B5_box	1	6	4	186	8	16	80	800	22	29	8	38	1952	329808
7.4.B5_box	2	6	4	186	29	58	232	2320	97	105	29	135	6824	8829984
7.4.B5_box	3	6	4	186	105	210	630	6300	369	377	105	483	24456	274392984
7.4.B5_box	4	6	4	186	377	754	1508	15080	1344	1352	377	1730	87560	8105563632
7.5.B5_box	1	6	4	186	8	16	80	800	22	29	8	38	1952	329808
7.5.B5_box	2	6	4	186	29	58	232	2320	97	105	29	135	6824	8829984
7.5.B5_box	3	6	4	186	105	210	630	6300	369	377	105	483	24456	274392984
7.5.B5_box	4	6	4	186	377	754	1508	15080	1344	1352	377	1730	87560	8105563632
```

## PT019-Q173-GPT-C-CP02/family_height_layers.tsv
SHA-256 749cf690d42754dc02dec6e90fae6180e02510768c5576b9273720674e43c605
```tsv
N	dim_L	r	A_bits	x_bits_offset_from_b	L_bits	failure_C	b1_bits	C3_kernel_bits	rank2_raw_w_bits_if_next_or_endpoint	status
6	1	4	17	53	19	130	26	73	-	conditional on frozen failure guard and successful C3
6	1	3	91	184	93	30	97	257	700	conditional on frozen failure guard and successful C3
6	1	2	349	350	350	-	-	-	700	endpoint; success conditional
6	2	3	74	150	76	30	80	213	578	conditional on frozen failure guard and successful C3
6	2	2	288	289	289	-	-	-	578	endpoint; success conditional
6	3	2	279	280	280	-	-	-	560	endpoint; success conditional
6	4	2	279	280	280	-	-	-	560	endpoint; success conditional
7	1	5	17	73	19	336	28	78	-	conditional on frozen failure guard and successful C3
7	1	4	97	295	99	182	107	282	-	conditional on frozen failure guard and successful C3
7	1	3	381	764	383	42	388	1009	2783	conditional on frozen failure guard and successful C3
7	1	2	1391	1392	1392	-	-	-	2783	endpoint; success conditional
7	2	4	77	233	79	182	86	229	-	conditional on frozen failure guard and successful C3
7	2	3	307	615	308	42	314	815	2248	conditional on frozen failure guard and successful C3
7	2	2	1123	1124	1124	-	-	-	2248	endpoint; success conditional
7	3	3	289	581	291	42	296	771	2125	conditional on frozen failure guard and successful C3
7	3	2	1062	1063	1063	-	-	-	2125	endpoint; success conditional
7	4	2	20	21	21	-	-	-	42	endpoint; success conditional
7	5	2	20	21	21	-	-	-	42	endpoint; success conditional
```

## PT019-Q173-GPT-C-CP02/lift_heights.tsv
SHA-256 0a69a11de7dc3975ea412f95acef7263cde2df321ef3a91d0188e14421728fab
```tsv
N	profile	m	H	q_cap	entry_abs_cap	B	alpha	norm2_cap	candidate_cap	status
6	LH	5	4	15	19	5	46	634	26240	conditional Q160 LH; sorted positive
6	height24_TEST	5	4	15	24	5	120	2880	26240	TEST only; not a universal bound
6	B5_box	5	4	15	31	5	155	4805	26240	conditional B=5 box
7	LH	6	4	19	23	5	58	954	295240	conditional Q160 LH; sorted positive
7	height24_TEST	6	4	19	24	5	144	3456	295240	TEST only; not a universal bound
7	B5_box	6	4	19	31	5	186	5766	295240	conditional B=5 box
```

## PT019-Q173-GPT-C-CP02/rank_basis_cost.tsv
SHA-256 3633c02994cda13837b0c5b68d537728cd6292b72886b67f22f74e9c1c242731
```tsv
N	profile	site	max_calls	rows	cols	pivots	initial_bits	slots_per_call	beta	cost_constant	scope
6	LH	basis_rows greedy rank	26240	5	5	5	5	295	5461	40368313881753216000	sort/set/key overhead excluded
6	LH	full lift rank (one call)	1	26240	5	5	5	1836745	5461	9578635112745557400	candidate count; duplicates overcount
6	height24_TEST	basis_rows greedy rank	26240	5	5	5	5	295	5461	40368313881753216000	sort/set/key overhead excluded
6	height24_TEST	full lift rank (one call)	1	26240	5	5	5	1836745	5461	9578635112745557400	candidate count; duplicates overcount
6	B5_box	basis_rows greedy rank	26240	5	5	5	5	295	5461	40368313881753216000	sort/set/key overhead excluded
6	B5_box	full lift rank (one call)	1	26240	5	5	5	1836745	5461	9578635112745557400	candidate count; duplicates overcount
7	LH	basis_rows greedy rank	295240	6	6	6	5	498	21845	49054937953382551428480	sort/set/key overhead excluded
7	LH	full lift rank (one call)	1	295240	6	6	5	28342962	21845	9456347557450227863088	candidate count; duplicates overcount
7	LH	g7.dispatch lambda 23 rank calls	23	295240	6	6	5	28342962	21845	217495993821355240851024	only dim4; lam success required
7	height24_TEST	basis_rows greedy rank	295240	6	6	6	5	498	21845	49054937953382551428480	sort/set/key overhead excluded
7	height24_TEST	full lift rank (one call)	1	295240	6	6	5	28342962	21845	9456347557450227863088	candidate count; duplicates overcount
7	height24_TEST	g7.dispatch lambda 23 rank calls	23	295240	6	6	5	28342962	21845	217495993821355240851024	only dim4; lam success required
7	B5_box	basis_rows greedy rank	295240	6	6	6	5	498	21845	49054937953382551428480	sort/set/key overhead excluded
7	B5_box	full lift rank (one call)	1	295240	6	6	5	28342962	21845	9456347557450227863088	candidate count; duplicates overcount
7	B5_box	g7.dispatch lambda 23 rank calls	23	295240	6	6	5	28342962	21845	217495993821355240851024	only dim4; lam success required
```

## PT019-Q173-GPT-C-CP02/top_heights.tsv
SHA-256 7f4855e422a43e43756acb25e4ca8f279ed3f90428041c5352543a4e9f90af2a
```tsv
route	N	dim_L	m	R	family_rank	source	raw_kernel_bits	hnf	family_A_bits	x_bits_offset_from_b	rank2_raw_w_bits	kernel_cost_constant	hnf_cost_constant	status
6.1.LH	6	1	5	1	4	chain6_v8:552	17	0	17	53	-	95952	0	conditional Q160 LH; sorted positive
6.2.LH	6	2	5	2	3	chain6_v8:552	74	0	74	150	-	2420806	0	conditional Q160 LH; sorted positive
6.3.LH	6	3	5	3	2	chain6_v8:552	279	0	279	280	560	69115756	0	conditional Q160 LH; sorted positive
6.4.LH	6	4	5	3	2	chain6_v8:538	279	0	279	280	560	69115756	0	conditional Q160 LH; sorted positive
6.1.height24_TEST	6	1	5	1	4	chain6_v8:552	20	0	20	62	-	139808	0	TEST only; not a universal bound
6.2.height24_TEST	6	2	5	2	3	chain6_v8:552	88	0	88	177	-	3865220	0	TEST only; not a universal bound
6.3.height24_TEST	6	3	5	3	2	chain6_v8:552	333	0	333	334	668	116738048	0	TEST only; not a universal bound
6.4.height24_TEST	6	4	5	3	2	chain6_v8:538	333	0	333	334	668	116738048	0	TEST only; not a universal bound
6.1.B5_box	6	1	5	1	4	chain6_v8:552	21	0	21	68	-	189048	0	conditional B=5 box
6.2.B5_box	6	2	5	2	3	chain6_v8:552	97	0	97	195	-	5140182	0	conditional B=5 box
6.3.B5_box	6	3	5	3	2	chain6_v8:552	366	0	366	367	733	152304834	0	conditional B=5 box
6.4.B5_box	6	4	5	3	2	chain6_v8:538	366	0	366	367	733	152304834	0	conditional B=5 box
7.1.LH	7	1	6	1	5	dispatch7:40	17	0	17	73	-	135036	0	conditional Q160 LH; sorted positive
7.2.LH	7	2	6	2	4	dispatch7:40	77	0	77	233	-	3931204	0	conditional Q160 LH; sorted positive
7.3.LH	7	3	6	3	3	dispatch7:40	289	0	289	581	-	125414232	0	conditional Q160 LH; sorted positive
7.4.LH	7	4	6	4	2	g7:172-173	1053	1	20	21	42	4053196944	849342958767	conditional Q160 LH; sorted positive
7.5.LH	7	5	6	4	2	threefcl7:38	1053	1	20	21	42	4053196944	849342958767	conditional Q160 LH; sorted positive
7.1.height24_TEST	7	1	6	1	5	dispatch7:40	21	0	21	91	-	258894	0	TEST only; not a universal bound
7.2.height24_TEST	7	2	6	2	4	dispatch7:40	96	0	96	293	-	7521336	0	TEST only; not a universal bound
7.3.height24_TEST	7	3	6	3	3	dispatch7:40	365	0	365	732	-	249373587	0	TEST only; not a universal bound
7.4.height24_TEST	7	4	6	4	2	g7:172-173	1328	1	24	25	50	8070793096	1702880183637	TEST only; not a universal bound
7.5.height24_TEST	7	5	6	4	2	threefcl7:38	1328	1	24	25	50	8070793096	1702880183637	TEST only; not a universal bound
7.1.B5_box	7	1	6	1	5	dispatch7:40	22	0	22	92	-	259164	0	conditional B=5 box
7.2.B5_box	7	2	6	2	4	dispatch7:40	97	0	97	296	-	7585952	0	conditional B=5 box
7.3.B5_box	7	3	6	3	3	dispatch7:40	369	0	369	741	-	257194314	0	conditional B=5 box
7.4.B5_box	7	4	6	4	2	g7:172-173	1344	1	25	26	52	8389773216	1765427712053	conditional B=5 box
7.5.B5_box	7	5	6	4	2	threefcl7:38	1344	1	25	26	52	8389773216	1765427712053	conditional B=5 box
```

## PT019-Q173-GPT-C-CP02/variable_height.tsv
SHA-256 de3a45939d8b5502c198c242639ffe079cdfa63ad3abe25ddb1b5ca5b5653715
```tsv
r	input_bits	z	U	AU	q	passes	updates	temporary	status
2	s	z=s+cl2(r)	Ubits<=3*z+1	A.U bits<=4*z+1	qbits<=z+1	passes<=2*z	products/sub<=2*z*(r-1)*(r+1)	temporary<=5*z+3	Q139, all entries nonzero or zero row skipped; x or m or b1
3	s	z=s+cl2(r)	Ubits<=3*z+1	A.U bits<=4*z+1	qbits<=z+1	passes<=2*z	products/sub<=2*z*(r-1)*(r+1)	temporary<=5*z+3	Q139, all entries nonzero or zero row skipped; x or m or b1
4	s	z=s+cl2(r)	Ubits<=3*z+1	A.U bits<=4*z+1	qbits<=z+1	passes<=2*z	products/sub<=2*z*(r-1)*(r+1)	temporary<=5*z+3	Q139, all entries nonzero or zero row skipped; x or m or b1
5	s	z=s+cl2(r)	Ubits<=3*z+1	A.U bits<=4*z+1	qbits<=z+1	passes<=2*z	products/sub<=2*z*(r-1)*(r+1)	temporary<=5*z+3	Q139, all entries nonzero or zero row skipped; x or m or b1
```

## PT019-Q173-GPT-C-CP04/f5_core_envelope.tsv
SHA-256 d88b5033a3b918741eafa01be22dbc50dbcae6d383d3241241f3ced8c165e2bd
```tsv
branch	source	denominator_before_outer_scale	denominator_after_scale	counts_note
F3 k=1	F3:34,45	2 V0	2 V	one gcd norm; no inv
F3 k=2	S3:21-23;F3:35,45	u1+u2 <=2 V0	2 V	one inverse
F3 k=3,m=0	F3:37-38,45	5	5 V	one norm
F3 k=3,m=1	F3:40-41,45	5 n <= 5 V0	5 V	v5 once, alpha <=5 trials
F3 k=3,m=2	F3:43,45	5*(D5[0]/5+D5[1]/5) <=2 V0	2 V	one inverse, alpha <=5 trials
F5 m0	F5int:89,94	5	5 V	one norm
F5 m1/U3	U3:53-81;F5int:90,94	5 n <=5 V0	5 V	at most two inverse calls; <=3 in_arc calls
F5 m2	F5int:91,94	D5[0]+D5[1] <=2 V0	2 V	S3 once, alpha <=5 trials
F5 m3	F5int:92,94	5*5*max(D5)/5 <=5 V0	5 V	F3 once, S3 at most once; total alpha <=10 trials
raw return	F5int:95,99	Fraction t already reduced	0<a<d<=5 V; bitlen <=v+3	q0 resolved
```

## PT019-Q173-GPT-C-CP04/f5_core_primitives.tsv
SHA-256 43f2b6b0456d5ebf3417d17e622006cba4c5e8a5b748399ac13755efdafebdf0
```tsv
source	operation	max_count	operand_bits	cost_coeff_c0_to_c4	status
F5int:83-94;F3:30-45;S3:21;U3:59-75	gcd, incl Nof/deg	20	16*b^0 + 4*b^1	190740,136000,32320,2560,0	source count cap; signed Euclid conditional
v5:14-17	v5 mod + div, including final test	1*b^0 + 2*b^1	16*b^0 + 4*b^1	289,714,288,32,0	1 v5 invocation per F5; 5^j<=V, j<=v
F3:40;U3:53	pow(5,k) nonnegative	4*b^0 + 2*b^1	16*b^0 + 4*b^1	1156,1122,336,32,0	abstract binary exponentiation; intermediate positive powers <= 5V, no C binding
S3:22;U3:64-74	pow(a,-1,m)	2	2*b^0 + 1*b^1	43200,24112,4352,256,0	at most 2 inverse calls; abstract extended Euclid, not CPython C proof
F5int:83-99;F3:30-45;S3:19-23;U3:53-81	remaining integer mul/div/mod	256	16*b^0 + 4*b^1	73984,34816,4096,0,0	loose per-site envelope; excludes pow and v5 above
same plus abs/sort keys	remaining integer add/compare/sign	512	16*b^0 + 4*b^1	8704,2048,0,0,0	fixed-size comparisons, excludes runtime hash/list
F3/S3/U3/alpha_step:18-81;F5int:89-95	Fraction operations incl dist and in_arc	512	8*b^0 + 2*b^1	12828672,8343552,1810432,131072,0	candidate width via shared denominators; CP01 uniform Phi V2
```

## PT019-Q173-GPT-C-CP04/f5_fraction_slot_audit.tsv
SHA-256 679db7b2f6f982a8e1bcca4803e30382bf08564e5d2e7d713befb36250ddf7c2
```tsv
component	call_cap	slots_per_call	product	why
alpha_step and U3 candidate loop	10	2	20	theta+al and /5; U3 mutually exclusive; nested m3 allows 2 loops
ok in candidate loops	35	8	280	5*(3+4) speed tests across two loops; v*t, floor, sub, 1-sub, min compare, threshold compare plus spare
ok F3 final	3	8	24	three speeds at most
S3 and F3/U3 standalone distance tests	3	8	24	S3 two or one v5/G5 test; overcount
U3 in_arc	3	32	96	3 mods, <=9 sort comparisons, 4 gap arithmetic, max and comparisons, constructors, spare
other constructors and scale divisions	1	32	32	S3/F3/F5/U3; conservative
total	1	476	476	<=512 slots; mutually exclusive groups deliberately overcount
```

## PT019-Q173-GPT-C-CP04/f5_replay_summary.tsv
SHA-256 2dc677d1bddc3694fd5f100d5063aeb6ea6a833f8e554eb96c840b2172578878
```tsv
test	branch	calls	max_input_bits	max_D_bits	closed_not_strict
direct signed stress	F3	276	1036	1036	20
direct signed stress	m0	3	256	12	2
direct signed stress	m2	32	1034	1034	2
direct signed stress	m3	25	1036	1036	6
direct v5 stress	F3	10	1189	1189	0
direct v5 stress	U3-2+1	5	1189	1192	5
direct v5 stress	m2	5	1192	1191	0
direct v5 stress	m3	5	1194	1193	0
frozen certs_le30	U3-2+1	9513	5	8	4939
frozen certs_le30	U3-T0	20	5	5	12
frozen certs_le30	U3-T1	696	5	7	404
frozen certs_le30	U3-T2	1925	5	7	977
frozen certs_le30	m0	10631	5	6	10136
frozen certs_le30	m2	4140	5	6	699
frozen certs_le30	m3	480	5	7	480
```

## PT019-Q173-GPT-C-CP04/height_substitutions.tsv
SHA-256 6d59ed16b1941e15066267cc9ebc6809baa5ceb3e2ff8bc4d4ea227776d12d4f
```tsv
N	dim_L	rank	A_bits	x_bits	W_bits	V_bits	D_bits	status
6	1	4	17	54*b^0 + 1*b^1	71	90	93	CP02 successful descent; Q157; conditional
6	1	3	91	185*b^0 + 1*b^1	287	380	383	CP02 successful descent; Q157; conditional
6	1	2	349	351*b^0 + 1*b^1	350	700	703	CP02 successful descent; Q157; conditional
6	2	3	74	151*b^0 + 1*b^1	236	312	315	CP02 successful descent; Q157; conditional
6	2	2	288	290*b^0 + 1*b^1	289	578	581	CP02 successful descent; Q157; conditional
6	3	2	279	281*b^0 + 1*b^1	280	560	563	CP02 successful descent; Q157; conditional
6	4	2	279	281*b^0 + 1*b^1	280	560	563	CP02 successful descent; Q157; conditional
7	1	5	17	74*b^0 + 1*b^1	83	104	273	CP02 successful descent; Q157; conditional
7	1	4	97	296*b^0 + 1*b^1	313	413	891	CP02 successful descent; Q157; conditional
7	1	3	381	765*b^0 + 1*b^1	1159	1543	3151	CP02 successful descent; Q157; conditional
7	1	2	1391	1393*b^0 + 1*b^1	1392	2783	5631	CP02 successful descent; Q157; conditional
7	2	4	77	234*b^0 + 1*b^1	253	333	731	CP02 successful descent; Q157; conditional
7	2	3	307	616*b^0 + 1*b^1	937	1247	2559	CP02 successful descent; Q157; conditional
7	2	2	1123	1125*b^0 + 1*b^1	1124	2248	4561	CP02 successful descent; Q157; conditional
7	3	3	289	582*b^0 + 1*b^1	883	1175	2415	CP02 successful descent; Q157; conditional
7	3	2	1062	1064*b^0 + 1*b^1	1063	2125	4315	CP02 successful descent; Q157; conditional
7	4	2	20	22*b^0 + 1*b^1	21	42	149	CP02 successful descent; Q157; conditional
7	5	2	20	22*b^0 + 1*b^1	21	42	149	CP02 successful descent; Q157; conditional
```

## PT019-Q173-GPT-C-CP04/entry_boxes.tsv
SHA-256 9767a9b3764ff767cd5b08e4ec7769afaa9c145fa958f19a1a28f15a8ef5ab70
```tsv
N	source	operation	count	bits	model	cost_coeff_c0_to_c4	status
6	6.0a	d	10	2*b^0 + 1*b^1	A	30,10,0,0,0	Q162 counts; abstract arithmetic
6	6.0a	foldmod	80	2*b^0 + 1*b^1	M	720,480,80,0,0	Q162 counts; abstract arithmetic
6	6.0a	foldsub	40	2*b^0 + 1*b^1	A	120,40,0,0,0	Q162 counts; abstract arithmetic
6	6.0a	foldmin	40	2*b^0 + 1*b^1	A	120,40,0,0,0	Q162 counts; abstract arithmetic
6	6.0a	zeroguard	40	2*b^0 + 1*b^1	A	120,40,0,0,0	Q162 counts; abstract arithmetic
6	6.0a	prefixmul	1800	2*b^0 + 1*b^1	M	16200,10800,1800,0,0	Q162 counts; abstract arithmetic
6	6.0a	prefixadd	1800	5*b^0 + 1*b^1	A	10800,1800,0,0,0	Q162 counts; abstract arithmetic
6	6.0a	prefixmod	1800	5*b^0 + 1*b^1	M	64800,21600,1800,0,0	Q162 counts; abstract arithmetic
6	6.0a	crossneg	810	2*b^0 + 1*b^1	A	2430,810,0,0,0	Q162 counts; abstract arithmetic
6	6.0a	crossmod	810	2*b^0 + 1*b^1	M	7290,4860,810,0,0	Q162 counts; abstract arithmetic
6	6.0a	flag arithmetic	10890	3*b^0	A	43560,0,0,0,0	Q162 counts; abstract arithmetic
6	6.0b	d	10	2*b^0 + 1*b^1	A	30,10,0,0,0	Q162 counts; abstract arithmetic
6	6.0b	dotmul	262440	1*b^0 + 1*b^1	M	1049760,1049760,262440,0,0	Q162 counts; abstract arithmetic
6	6.0b	dotadd	262440	5*b^0 + 1*b^1	A	1574640,262440,0,0,0	Q162 counts; abstract arithmetic
6	6.0b	dotmod	65610	5*b^0 + 1*b^1	M	2361960,787320,65610,0,0	Q162 counts; abstract arithmetic
6	6.0b	dotzero	65610	2*b^0 + 1*b^1	A	196830,65610,0,0,0	Q162 counts; abstract arithmetic
6	6.0b	Fr init and hit coefficient/accum + threshold	393690	500*b^0	F	1586206168256160,0,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	d	15	2*b^0 + 1*b^1	A	45,15,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	foldmod	150	2*b^0 + 1*b^1	M	1350,900,150,0,0	Q162 counts; abstract arithmetic
7	7.0a	foldsub	75	2*b^0 + 1*b^1	A	225,75,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	foldmin	75	2*b^0 + 1*b^1	A	225,75,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	zeroguard	75	2*b^0 + 1*b^1	A	225,75,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	prefixmul	13635	2*b^0 + 1*b^1	M	122715,81810,13635,0,0	Q162 counts; abstract arithmetic
7	7.0a	prefixadd	13635	5*b^0 + 1*b^1	A	81810,13635,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	prefixmod	13635	5*b^0 + 1*b^1	M	490860,163620,13635,0,0	Q162 counts; abstract arithmetic
7	7.0a	crossneg	1215	2*b^0 + 1*b^1	A	3645,1215,0,0,0	Q162 counts; abstract arithmetic
7	7.0a	crossmod	1215	2*b^0 + 1*b^1	M	10935,7290,1215,0,0	Q162 counts; abstract arithmetic
7	7.0a	flag arithmetic	57645	3*b^0	A	230580,0,0,0,0	Q162 counts; abstract arithmetic
7	7.0b	d	15	2*b^0 + 1*b^1	A	45,15,0,0,0	Q162 counts; abstract arithmetic
7	7.0b	dotmul	4428675	1*b^0 + 1*b^1	M	17714700,17714700,4428675,0,0	Q162 counts; abstract arithmetic
7	7.0b	dotadd	4428675	6*b^0 + 1*b^1	A	31000725,4428675,0,0,0	Q162 counts; abstract arithmetic
7	7.0b	dotmod	885735	6*b^0 + 1*b^1	M	43401015,12400290,885735,0,0	Q162 counts; abstract arithmetic
7	7.0b	dotzero	885735	2*b^0 + 1*b^1	A	2657205,885735,0,0,0	Q162 counts; abstract arithmetic
7	7.0b	integer coefficient product/sum	5314410	50*b^0	M	13822780410,0,0,0,0	Q162 counts; abstract arithmetic
7	7.0b	threshold compare	15	500*b^0	F	60436110960,0,0,0,0	Q162 counts; abstract arithmetic
```

## 冻结 f5int.py（chain6 运行目录内，SHA-256 8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186）
```python
"""f5int.py (Opus, integer F5 chain, ruling 52 card r2; python3 -I -S -B, stdlib only, exact Fractions).
F5(int): for at most 4 nonzero integers c there is a rational t = a/d with ||c t|| >= 1/5 for all c.
Chain (section 2 of the card):  abs + dedupe -> k <= 3: F3 ; k = 4: gcd-normalise, count speeds divisible by 5:
   m = 0: t = 1/5 ; m = 1: U3 (Fable U3 R1, reviewed PROOF) ; m = 2: theta = S3(u1,u2), t = (theta+alpha)/5 ;
   m = 3: theta = F3(u1,u2,u3), t = (theta+alpha)/5 ;   m = 4 impossible after normalisation.
F3 (<= 3 distinct positive integers, gap 1/5): k = 1: t = 1/(2a); k = 2: S3; k = 3: m = 0: 1/5; m = 1: theta = 1/n
   (n = 5^(1+v5(u)), fact G5), alpha-step; m = 2: theta = S3, alpha-step.
S3 (u1 < u2): t* = a/(g s'), u1' a = ceil(s'/3) (mod s'), both distances >= 1/3.
Every helper asserts its own guarantee; the final certificate is checked with integers: 5 min(q, d - q) >= d.
usage: python3 -I -S -B f5int.py exh4 B | exh3 B | rand COUNT SEED MAXBITS | list FILE | cert 'c1,c2,..'"""
import sys, math, random, itertools
from fractions import Fraction as Fr
def dist(x): t = x - math.floor(x); return min(t, 1 - t)
def v5(x):
    k = 0
    while x % 5 == 0: x //= 5; k += 1
    return k
def ok(vs, t, g=Fr(1, 5)): return all(dist(v * t) >= g for v in vs)
def S3(u1, u2):
    assert 0 < u1 < u2
    g = math.gcd(u1, u2); a1, s2 = u1 // g, (u1 + u2) // g
    a = (-(-s2 // 3)) * pow(a1, -1, s2) % s2; t = Fr(a, g * s2)
    assert dist(u1 * t) >= Fr(1, 3) and dist(u2 * t) >= Fr(1, 3); return t
def alpha_step(theta, all_speeds):
    for al in range(5):
        t = (theta + al) / 5
        if ok(all_speeds, t): return t
    raise AssertionError('alpha step failed (contradicts the 2-blocks-per-unit lemma)')
def F3(A):
    A = sorted(set(A)); assert 1 <= len(A) <= 3 and A[0] > 0
    g = 0
    for a in A: g = math.gcd(g, a)
    V = [a // g for a in A]
    if len(V) == 1: t = Fr(1, 2 * V[0])
    elif len(V) == 2: t = S3(V[0], V[1])
    else:
        D5 = [v for v in V if v % 5 == 0]; W = [v for v in V if v % 5]
        if not D5: t = Fr(1, 5)
        elif len(D5) == 1:
            u = D5[0] // 5; n = 5 ** (1 + v5(u)); theta = Fr(1, n)
            assert dist(u * theta) >= Fr(1, 5); t = alpha_step(theta, V)
        elif len(D5) == 2:
            theta = S3(D5[0] // 5, D5[1] // 5); t = alpha_step(theta, V)
        else: raise AssertionError('3 multiples of 5 after normalisation')
    t = t / g; assert ok(A, t); return t
def Nof(X, n): return n // math.gcd(X, n)
def deg(X, n): N = Nof(X, n); return (X // math.gcd(X, n)) % N   # X° (unit mod N when N > 1)
def in_arc(pts):                       # points on the circle (Fractions mod 1) inside a closed arc of length <= 2/5 ?
    p = sorted(x % 1 for x in pts); gaps = [p[i + 1] - p[i] for i in range(len(p) - 1)] + [p[0] + 1 - p[-1]]
    return max(gaps) >= Fr(3, 5)
def U3(v0, W):
    """Fable U3 R1: v0 = 5u, W = three positive integers not divisible by 5 (distinct here); returns t, branch."""
    u = v0 // 5; n = 5 ** (1 + v5(u)); W = sorted(W)
    S = []; C = []
    for w in W:
        if w % 5 in (1, 2): S.append(w); C.append(w % 5)
        else: S.append(-w); C.append((-w) % 5)
    if C[0] == C[1] == C[2]:
        e2, e3 = (S[1] - S[0]) // 5, (S[2] - S[0]) // 5; Na, Nb = Nof(e2, n), Nof(e3, n)
        if Na == 1 and Nb == 1: kap, br = 1, 'T0'
        elif Na != Nb:
            (Y, Np), (X, Nx) = sorted([(e2, Na), (e3, Nb)], key=lambda z: z[1])
            if Np == 1: j = 1
            else: k0 = pow(deg(Y, n), -1, Np); j = k0 * deg(X, n) % Np
            kap, br = j * pow(deg(X, n), -1, Nx) % Nx, 'T1'
        else:
            Nn = Na; k1 = pow(deg(e2, n), -1, Nn); k2 = 2 * k1 % Nn
            kap = next(k for k in (k1, k2) if in_arc([0, Fr(k * e2, n), Fr(k * e3, n)])); br = 'T2'
        assert in_arc([0, Fr(kap * e2, n), Fr(kap * e3, n)])
    else:
        same = [i for i in range(3) if C.count(C[i]) == 2]; i, j = same[0], same[1]
        d = (S[j] - S[i]) // 5
        if Nof(d, n) == 1: kap = 1
        else: kap = pow(deg(d, n), -1, Nof(d, n))
        br = '2+1'
    assert kap % 5 != 0
    theta = Fr(kap, n); assert dist(u * theta) >= Fr(1, 5)            # fact G5
    for al in range(5):
        t = (theta + al) / 5
        if ok([v0] + W, t): return t, 'U3-' + br
    raise AssertionError('U3 failed', v0, W)
def F5int(c):
    A = sorted(set(abs(x) for x in c)); assert all(A) and 1 <= len(A) <= 4
    if len(A) <= 3: t, br = F3(A), 'F3'
    else:
        g = 0
        for a in A: g = math.gcd(g, a)
        V = [a // g for a in A]; D5 = [v for v in V if v % 5 == 0]; W = [v for v in V if v % 5]
        if not D5: t, br = Fr(1, 5), 'm0'
        elif len(D5) == 1: t, br = U3(D5[0], W)
        elif len(D5) == 2: t, br = alpha_step(S3(D5[0] // 5, D5[1] // 5), V), 'm2'
        elif len(D5) == 3: t, br = alpha_step(F3([x // 5 for x in D5]), V), 'm3'
        else: raise AssertionError('4 multiples of 5 after normalisation')
        t = t / g
    a, d = t.numerator, t.denominator
    qs = [abs(x) * a % d for x in c]
    assert all(5 * min(q, d - q) >= d for q in qs), ('certificate', c, t)
    strict = all(5 * min(q, d - q) > d for q in qs)
    return br, d, a, strict, qs
def line(c):
    br, d, a, st, qs = F5int(c)
    return 'C %s %d %d %s; %s  [%s]' % (','.join(map(str, c)), d, a, 'strict' if st else 'closed', ' '.join(map(str, qs)), br)
if __name__ == '__main__':
    mode = sys.argv[1]; cnt = {}
    def tally(c):
        br, d, a, st, qs = F5int(c); k = (br, st); cnt[k] = cnt.get(k, 0) + 1; return br, st
    if mode == 'exh4':
        B = int(sys.argv[2]); clo = []
        for c in itertools.combinations(range(1, B + 1), 4):
            br, st = tally(c)
            if not st and math.gcd(math.gcd(c[0], c[1]), math.gcd(c[2], c[3])) == 1: clo.append(c)
        print('exh4 B=%d sets=%d' % (B, sum(cnt.values())), dict(sorted(cnt.items())))
        print('primitive closed-only:', clo[:20], len(clo))
    elif mode == 'exh3':
        B = int(sys.argv[2])
        for k in (1, 2, 3):
            for c in itertools.combinations(range(1, B + 1), k): tally(c)
        print('exh3 B=%d sets=%d' % (B, sum(cnt.values())), dict(sorted(cnt.items())))
    elif mode == 'rand':
        C, S, MB = map(int, sys.argv[2:5]); r = random.Random(S)
        for _ in range(C):
            k = r.randint(1, 4); c = [r.randint(1, 2 ** r.randint(1, MB)) * (5 ** r.choice([0, 0, 0, 1, 2, 3])) * r.choice([1, -1]) for _ in range(k)]
            if r.random() < 0.2: c.append(c[0])                         # repeated speed
            c = c[:4]; tally(c)
        print('rand %d seed %d maxbits %d' % (C, S, MB), dict(sorted(cnt.items())))
    elif mode == 'list':
        for l in open(sys.argv[2]):
            if l.strip(): print(line([int(x) for x in l.strip().split(',')]))
    else:
        print(line([int(x) for x in sys.argv[2].split(',')]))
```

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
