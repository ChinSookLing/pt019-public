from fractions import Fraction as Fr
def nd(x): x=x%1; return min(x,1-x)
J=list(range(1,45))+[721215,107088]
rows={'甲':(26950,8983,17966,675,Fr(165057,660275)),'乙':(19600,9799,9801,9801,Fr(240101,960400)),'丙':(68600,34299,34399,1578,Fr(840351,3361400))}
for k,(T,v,w,l,x) in rows.items():
  C=[1]+[j*T for j in J]; V=C+[v,w]
  u=Fr(l*1000+21,1000*T)
  print(k,'C min',min(nd(c*u) for c in C),'v',nd(v*u),'w',nd(w*u),'x ok',x==Fr(T//4*49+1,49*T),'xmin',min(nd(s*x) for s in V))
  fold=lambda s:min(s%T,(-s)%T)
  print('  fold v,2v,w,2w',fold(v),fold(2*v),fold(w),fold(2*w))
print('eps<1/32',282*Fr(150,373)**10<Fr(1,32), 'rho<1/2', Fr(80,2500)+6*282*Fr(150,373)**10<Fr(1,2))
T=19600;u=Fr(9801021,19600000);print('乙 |vu|',nd(9799*u),'|wu|',nd(9801*u),'(v+w)u',nd(19600*u),'diff',nd(2*u))
T=68600;u=Fr(1578021,68600000);print('丙 |vu|',nd(34299*u),'|wu|',nd(34399*u), nd(34399*u)>Fr(1,49))
# 7.3 N=12
N=12;C=[N*i for i in range(1,N-3)];B=N*N-1;j=1+N//2*(N-1);l=-1+(N//2-2)*(N-1)
u=Fr(1,N-1);z=Fr(N//2-1,N);print('7.3',C,j,l,B)
V=C+[j,l,B]
def blk(t): return [s for s in V if nd(s*t)<Fr(1,N)]
r=round(B*u);tp=(r+Fr(1,N))/B;tm=(r-Fr(1,N))/B
print('exits',tm,blk(tm),tp,blk(tp))
for m in (1,2,3): print(m,(u+m*z)%1,blk(u+m*z),(u-m*z)%1,blk(u-m*z), min(nd(s*(u+m*z)) for s in V) if m==3 else '')
