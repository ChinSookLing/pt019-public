# Hesper adjudication of seat COUNTEREXAMPLEs (exact)
exec(open('hv4.py').read().split('# Sc303')[0])
def cov(v,N,p,k,a,b):  # base model interval ((k-p/N)/v,(k+p/N)/v) contains [a,b]?
    return F(N*k-p,N*v)<a and b<F(N*k+p,N*v)
I1=(F(17,80),F(15,64)); I2=(F(17,64),F(23,80))
ok('GLM 320: speed 9 lap 2 alone covers I1 (base model p=2,N=8)', cov(9,8,2,2,*I1))
ok('GLM 320: speed 7 lap 2 alone covers I2', cov(7,8,2,2,*I2))
V9=[2,12,15,16,17,18,19,28]
ok('GLM 313: nine table safe at 5/54', safe(V9,9,F(5,54)))
ok('GLM 318: nine table safe at 25/36', safe(V9,9,F(25,36)))
I=(F(5,27),F(26,135))
ok('GLM 313: 17 (k=3) covers left part, 15 (k=3) covers right part, overlap', F(9*3-2,153)<I[0] and F(9*3+2,153)>F(25,135) and F(9*3+2,9*15)>I[1] and F(9*3-2,9*15)<F(9*3+2,153))
ok('GLM 318: 15 (k=6) and 17 (k=7) one handover cover I=[7/18,113/270]', F(9*6-2,135)<F(7,18) and F(9*7+2,153)>F(113,270) and F(9*7-2,153)<F(9*6+2,135))
print(sum(r[1] for r in res),'/',len(res))
