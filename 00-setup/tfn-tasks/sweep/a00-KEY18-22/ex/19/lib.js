'use strict';
// KEY-18..21. Integers throughout. Node.js, no dependencies.
// The audit checks listed covers and interval certificates. For completeness use the separate enumerator.
function check(x,msg='assertion failed'){if(!x)throw Error(msg)}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const mod=(a,p)=>(a%p+p)%p;
function prime(p){for(let i=2;i*i<=p;i++)if(p%i===0)return false;return p>=2}
function inv(a,p){a=mod(a,p);for(let i=1;i<p;i++)if(a*i%p===1)return i;throw Error('not a unit')}
function fold(a,p){let r=mod(a,p);return Math.min(r,p-r)}
function win(D,mask){
 const N=D.length+1,M=2*N*D.reduce((a,b)=>a/gcd(a,b)*b,1);
 const o=D.map((_,i)=>i&&((mask>>(i-1))&1)?M/2:0);
 let L=0,A=0;
 for(let i=0;i<D.length;i++)for(let j=0;j<D[i];j++){
  const a=mod((M/N-o[i]+j*M)/D[i],M);
  let l=M;
  for(let h=0;h<D.length;h++){
   let r=(a*D[h]+o[h])%M;
   if(r<M/N||r>M-M/N){l=-1;break}
   l=Math.min(l,(M-M/N-r)/D[h])
  }
  if(l>L){L=l;A=a}
 }
 const B=A+L;
 check(L>0 && A>0 && B<M && [A,B,M].every(Number.isSafeInteger),'missing interval '+D+' mask '+mask);
 D.forEach((v,i)=>{
  const a=v*A+o[i], b=v*B+o[i], k=Math.floor(a/M);
  check(Number.isSafeInteger(b)&&N*(a-k*M)>=M&&N*((k+1)*M-b)>=M,'interval');
 });
 return [A,B,M];
}
function certs(T){
 return T.map(D=>{
  let w=[],best=Infinity,mask=0;
  for(let e=1;e<2**(D.length-1);e++){
   let [a,b,M]=win(D,e);w.push([e,a,b,M]);
   if(b-a<best){best=b-a;mask=e}
  }
  const M=w[0][3],g=gcd(best,M);
  return {D,w,mask,min:[best/g,M/g],pmin:Math.ceil(M/best)};
 })
}
function anchors(N,p,T){
 const rows=new Set();
 for(let D of T)for(let d of D){
  let z=inv(d,p),r=D.map(u=>fold(u*z,p)).sort((a,b)=>a-b);
  check(r[0]===1&&new Set(r).size===N-1,'anchor');
  let priv=new Set();
  for(let j=1;2*j<p;j++){
   let b=r.filter(v=>N*fold(v*j,p)<p);
   check(b.length,'not a cover');
   if(b.length===1)priv.add(b[0])
  }
  check(priv.size===N-1,'redundant');
  rows.add(r.slice(1).join(' '));
 }
 check(rows.size===T.length*(N-1),'duplicate');
 return [...rows].sort();
}
function safe(V,a,d){
 let n=BigInt(V.length+1);
 return a>0n&&a<d&&V.every(v=>{let r=mod(v*a,d);return n*r>=d&&n*(d-r)>=d})
}
function read(V,p,T){
 const P=BigInt(p),N=V.length+1,n=BigInt(N);
 check(prime(p)&&p>N&&V.every(v=>v%P!==0n));
 function finish(a,d,how,more={}){
  a=mod(a,d);check(safe(V,a,d),'D3');let g=gcd(a,d);
  return {how,t:[String(a/g),String(d/g)],...more}
 }
 for(let j=1n;2n*j<P;j++)if(safe(V,j,P))return finish(j,P,'grid');
 for(let D of T)for(let v of V){
  let W=[],used=new Set();
  for(let d of D){
   let a=mod(BigInt(d)*v,P);
   let i=V.findIndex((w,k)=>!used.has(k)&&(mod(w,P)===a||mod(-w,P)===a));
   if(i<0)break;
   used.add(i);W.push(mod(V[i],P)===a?V[i]:-V[i])
  }
  if(W.length!==N-1)continue;
  const h=W[0],diff=W.map((w,i)=>w-BigInt(D[i])*h);
  if(diff.every(y=>!y))return finish(1n,n*(h<0n?-h:h),'exact',{D});
  let q=1n;
  while(diff.every(y=>y%(2n*q)===0n))q*=2n;
  let mask=0;
  for(let i=1;i<W.length;i++)if(diff[i]%(2n*q)!==0n)mask+=2**(i-1);
  const [A,B,M]=win(D,mask).map(BigInt),b=2n*q;
  check(P*(B-A)>=M);
  const u=P*(A*b-h*M),d=M*b,j=(u+mod(-u,d))/d;
  const k=mod(j*BigInt(inv(Number(mod(h,P)),p)),P);
  return finish(P+b*k,b*P,'shift',{D,mask,b:String(b),k:String(k)})
 }
 return {how:'unclassified'}
}
const prod=P=>P.reduce((a,b)=>a*BigInt(b),1n);
function audit(N,P,T,raw=null){
 const m=N-1,H=BigInt(N*m/2)**BigInt(m-1),W=certs(T);
 check(W.every(z=>z.D.length===m&&z.D[0]===1&&z.D.every(d=>d%N)));
 let count=0;
 P.forEach((p,i)=>{
  check(prime(p)&&(!i||p>P[i-1])&&p>N&&W.every(z=>p>=z.pmin));
  const rows=anchors(N,p,T);count+=rows.length;
  if(raw)check(JSON.stringify(raw[p].slice().sort())===JSON.stringify(rows),'raw mismatch');
 });
 if(raw)check(Object.keys(raw).length===P.length);
 check(prod(P)>H**BigInt(m));
 let bits=0,exact=0;
 for(let {D,w} of W){
  const p=P[0],v=D.map(BigInt);
  check(read(v,p,T).how==='exact');exact++;
  for(let [e] of w)for(let s of [0,3,80]){
   let V=v.map((x,i)=> (x+((i&&(e>>(i-1)&1))?BigInt(p)<<BigInt(s):0n))*(i%2?-1n:1n));
   let out=read(V,p,T);check(out.how==='shift'&&safe(V,...out.t.map(BigInt)));bits++
  }
 }
 let result={N,H:String(H),primes:P.length,product:String(prod(P)),anchors:count,rawChecked:!!raw,exact,bits,
  bounds:W.map(({D,mask,min,pmin,w})=>({D,masks:w.length,mask,min,pmin,example:w[mask-1]}))};
 return result
}

// Exhaustive audit of inclusion-minimal covers. Intended for 4<=N<=10, N<p<=1009.
// Rows and folded times are BOTH indexed from 1 through h.
function enumerate(N,p,T,limit=Infinity){
 const h=(p-1)>>1, m=N-1, z=1+(h>>5), all=new Int32Array(z);
 check(prime(p)&&p>N&&p<=1009&&N>=4&&N<=10);
 const vec=()=>new Int32Array(z),make=()=>Array.from({length:h+1},vec);
 const bad=make(), ok=make(), minratio=Array.from({length:h+1},()=>new Uint16Array(h+1));
 const out=new Set(), I=new Int32Array(h+1);
 let nodes=0, leaves=0;
 function pop(x){x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
 function set(a,i){a[i>>5]|=1<<(i&31)}
 function bit(x){return 31-Math.clz32(x&-x)}
 for(let i=1;i<=h;i++){I[i]=inv(i,p);set(all,i)}
 for(let i=1;i<=h;i++)for(let j=1;j<=h;j++){
  minratio[i][j]=Math.min(fold(i*I[j],p),fold(j*I[i],p));
  if(N*fold(i*j,p)<p)set(bad[i],j)
 }
 const pick=new Int32Array(m),U=Array.from({length:m+1},vec),A=Array.from({length:m+1},vec);
 const top=Array.from({length:m+1},()=>new Int32Array(m+1));
 function emit(d){
  leaves++;
  for(let i=0;i<d;i++){
   let priv=0;
   for(let s=0;s<z;s++){
    let x=bad[pick[i]][s];
    for(let j=0;j<d;j++)if(i!==j)x&=~bad[pick[j]][s];
    priv|=x
   }
   if(!priv)return
  }
  const R=Array.from(pick.slice(0,d));
  for(let r of R)out.add(R.map(v=>fold(v*I[r],p)).sort((x,y)=>x-y).slice(1).join(' '));
 }
 function dfs(d,left){
  if(++nodes>limit)throw Error('node limit');
  if(!left){emit(d);return}
  const k=m-d,u=U[d],a=A[d];
  if(k<=0||left>k*Math.floor(p/N))return;
  if(k===1){
   for(let s=0;s<z;s++){
    let x=a[s];
    for(let t=0;t<z&&x;t++)for(let y=u[t];y&&x;y&=y-1)x&=bad[t*32+bit(y)][s];
    for(;x;x&=x-1){pick[d]=s*32+bit(x);emit(d+1)}
   }
   return
  }
  // Bound by the k largest individual gains. Early exit if the bound cannot prune.
  if(k>=2){
   let best=top[d];best.fill(0);let sum=0;
   for(let s=0;s<z&&sum<left;s++)for(let x=a[s];x&&sum<left;x&=x-1){
    let b=bad[s*32+bit(x)],g=0;
    for(let t=0;t<z;t++)g+=pop(u[t]&b[t]);
    if(g>best[0]){
     sum+=g-best[0];let j=0;
     for(;j+1<k&&g>best[j+1];j++)best[j]=best[j+1];
     best[j]=g
    }
   }
   if(sum<left)return;
  }
  let low=h+1,js=0;
  for(let s=0;s<z;s++)for(let x=u[s];x;x&=x-1){
   let i=s*32+bit(x),b=bad[i],c=0;
   for(let t=0;t<z;t++)c+=pop(a[t]&b[t]);
   if(!c)return;if(c<low){low=c;js=i}
  }
  let pivot=bad[js],ua=U[d+1],aa=A[d+1];
  for(let s=0;s<z;s++)for(let x=a[s]&pivot[s];x;x&=x-1){
   let i=s*32+bit(x),b=bad[i],c=0,o=ok[i];a[s]&=~(x&-x);
   for(let t=0;t<z;t++){aa[t]=a[t]&o[t];ua[t]=u[t]&~b[t];c+=pop(ua[t])}
   pick[d]=i;dfs(d+1,c)
  }
 }
 pick[0]=1;
 for(let r=2;r<=h;r++){
  if(minratio[r][1]<r)continue;
  let cand=[],a=A[2],u=U[2],left=0;
  a.fill(0);pick[1]=r;
  for(let i=r+1;i<=h;i++)if(minratio[i][1]>=r&&minratio[i][r]>=r){cand.push(i);set(a,i)}
  for(let i of cand){ok[i].fill(0);for(let j of cand)if(minratio[i][j]>=r)set(ok[i],j)}
  for(let s=0;s<z;s++){u[s]=all[s]&~(bad[1][s]|bad[r][s]);left+=pop(u[s])}
  dfs(2,left)
 }
 const rows=[...out].sort();
 return {N,p,nodes,leaves,rows:rows.length,completeMatch:T?JSON.stringify(anchors(N,p,T))===JSON.stringify(rows):null,output:rows}
}

// Slow direct subset oracle for small primes, no ratio or pivot pruning.
function smallTest(n){
 const result=[];
 for(let p of [11,13,17,19,23,29,31]){
  let h=(p-1)/2,rows=[],full=2**h-1,B=[0];
  for(let i=1;i<=h;i++){
   let v=0;for(let j=1;j<=h;j++)if(n*fold(i*j,p)<p)v|=1<<(j-1);B.push(v)
  }
  for(let k=1;k<=full;k+=2){
   let w=[],u=0;
   for(let i=1;i<=h;i++)if(k>>(i-1)&1){w.push(i);u|=B[i]}
   if(w.length>=n||u!==full)continue;
   if(w.every(i=>w.reduce((s,r)=>i===r?s:s|B[r],0)!==full))rows.push(w.slice(1).join(' '))
  }
  const a=enumerate(n,p,null);check(JSON.stringify(a.output)===JSON.stringify(rows.sort()),'brute mismatch');
  result.push([p,rows.length])
 }
 return result
}
const N=9;
const P=[383,389,397,409,419,431,439,443,449,457,463,467,479,487,491,499,503,521,541,547,557,563,569,571,587,593,599,601,607,613,617,619,631,641,643,647,653,659,661,673,677,683,691,701,709,719,727,733,739,743,751,757,761,769,773,787,797,809,811,821,823,827,829,839,853,857,859,863,877,881,883];
const T=[[1,2,3,4,5,6,7,8]];
const raw=null;
const examples=[["1","2","3","4","5","6","7","391"],["1","2","3","4","5","6","7","8"],["1","-1534","3","4","5","6","7","8"],["4","5","6","7","8","9","10","11"]];

function run(argv){
 const cmd=argv[0];
 if(cmd==='full'){
  let p=Number(argv[1]);check(P.includes(p),'outside list');
  let r=enumerate(N,p,T);check(r.completeMatch,'unexpected minimal cover');return r
 }
 if(cmd==='csv')return 'template,mask,A,B,M\n'+certs(T).flatMap(({w},i)=>w.map(r=>[i+1,...r].join(','))).join('\n')+'\n';
 if(cmd==='read'){
  let V=argv.slice(1).map(BigInt);
  check(V.length===N-1&&V.every(v=>v!==0n),'length or zero');
  let g=V.map(x=>x>0n?x:-x).reduce(gcd),W=V.map(x=>x/g);
  let p=P.find(p=>W.every(w=>w%BigInt(p)!==0n));if(!p)return {how:'no available prime'};
  let r=read(W,p,T);
  if(!r.t)return {p,...r};
  let [a,d]=r.t.map(BigInt);d*=g;check(safe(V,a,d));
  let f=gcd(a,d);
  return {p,...r,t:[String(a/f),String(d/f)]}
 }
 check(cmd===undefined);
 return {verified:audit(N,P,T,raw),oracle:smallTest(N),examples:examples.map(v=>run(['read',...v]))}
}
const rl=require('fs').readFileSync(0,'utf8').trim().split('\n');
const out=[];
for(const line of rl){ if(!line)continue; const v=line.trim().split(/\s+/);
 try{ const r=run(['read',...v]); out.push(JSON.stringify({in:v,p:r.p,how:r.how,t:r.t||null,err:null})); }
 catch(e){ out.push(JSON.stringify({in:v,err:String(e.message)})); } }
process.stdout.write(out.join('\n')+'\n');
