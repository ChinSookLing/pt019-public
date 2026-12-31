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
function findPositive(D,mask){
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
 if(!L)return null;check(L>0 && A>0 && B<M && [A,B,M].every(Number.isSafeInteger),'missing interval '+D+' mask '+mask);
 D.forEach((v,i)=>{
  const a=v*A+o[i], b=v*B+o[i], k=Math.floor(a/M);
  check(Number.isSafeInteger(b)&&N*(a-k*M)>=M&&N*((k+1)*M-b)>=M,'interval');
 });
 return [A,B,M];
}
// Standard signed-shift intervals. A zero entry means no positive-length interval was found.
function standard(N){
 check(4<=N&&N<=16);
 const D=Array.from({length:N-1},(_,i)=>i+1);
 let holes=[],pair=null,mask=0;
 for(let e=1;e<2**(N-2);e++){
  let w=findPositive(D,e);
  if(!w){holes.push(e);continue}
  let [a,b,M]=w,g=gcd(b-a,M),r=[(b-a)/g,M/g];
  if(!pair||BigInt(r[0])*BigInt(pair[1])<BigInt(pair[0])*BigInt(r[1])){pair=r;mask=e}
 }
 return {N,total:2**(N-2)-1,holes,min:pair,mask}
}

// Given an ORDERED signed primitive W aligned with D, solve on the half-shifted grid.
// The only Number conversions are for the small template certificate.
function jump(W,D){
 const n=BigInt(W.length+1),h=W[0],abs=x=>x<0n?-x:x;
 check(D.length===W.length&&D[0]===1&&W.every(x=>x!==0n)&&W.map(abs).reduce(gcd)===1n);
 const del=W.map((w,i)=>w-h*BigInt(D[i])),G=del.map(abs).reduce(gcd);
 if(!G){check(safe(W,1n,n*abs(h)));return {type:'exact',t:['1',String(n*abs(h))]}}
 let mask=0;for(let i=1;i<W.length;i++)if((del[i]/G)%2n!==0n)mask+=2**(i-1);
 check(mask>0);
 const w=findPositive(D,mask);
 if(!w)return {type:'no positive segment',G:String(G),mask}
 const [A,B,M]=w.map(BigInt);
 let l=(2n*G*A+M-1n)/M;
 l+=mod(h-l,2n);
 if(l*M>2n*G*B)return {type:'selected segment missed',G:String(G),mask}
 let [u,v,a,b]=[1n,0n,mod(h,G),G];
 while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
 check(a===1n);
 let k=mod(u*((l-h)/2n),G),t=2n*k+1n,d=2n*G;
 check(safe(W,t,d));let g=gcd(t,d);
 return {type:'jump',G:String(G),mask,t:[String(t/g),String(d/g)]}
}
function jumpTest(T){
 let calls=0;
 for(let D of T)for(let e=1;e<2**(D.length-1);e++)for(let [g,h] of [[2310n,13n],[99991n,-2n],[1n<<120n,-17n]]){
  const W=D.map((x,i)=>h*BigInt(x)+g*BigInt(i===0?0:2*i+((e>>(i-1))&1)));
  if(W.some(w=>w===0n))throw Error('zero');
  let b=W.map(w=>w<0n?-w:w).reduce(gcd);check(b===1n);
  let r=jump(W,D);check(r.type==='jump'&&safe(W,...r.t.map(BigInt)));calls++
 }
 return calls
}
function isolatedTest(){
 const D=[1,2,3,4,7],M=1008,points=[];
 for(let a=0;a<=M;a++)if(D.every((d,i)=>{
  const r=(d*a+(i>0&&i<4?M/2:0))%M;return r*6>=M&&(M-r)*6>=M
 }))points.push(a);
 check(points.join(',')==='336,672'&&!findPositive(D,7));return points
}

function gridExact(W,D){
 const n=W.length+1,h=W[0],del=W.map((v,i)=>v-h*BigInt(D[i]));
 const G=del.map(x=>x<0n?-x:x).reduce(gcd);
 check(G>0n&&D[0]===1&&W.map(v=>v<0n?-v:v).reduce(gcd)===1n);
 let mask=0;for(let i=1;i<W.length;i++)if(del[i]/G%2n!==0n)mask+=2**(i-1);
 const M=D.reduce((u,v)=>u/gcd(u,v)*v,1)*2*n;
 const o=D.map((_,i)=>i&&(mask>>(i-1)&1)?M/2:0);
 let [u,v,a,b]=[1n,0n,mod(h,G),G];
 while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
 check(a===1n);
 for(let i=0;i<D.length;i++)for(let j=0;j<D[i];j++){
  const A=mod((M/n-o[i]+M*j)/D[i],M);
  check(Number.isSafeInteger(A));let Z=BigInt(M);
  let l=(2n*G*BigInt(A)+Z-1n)/Z;l+=mod(h-l,2n);
  const t=2n*mod(u*((l-h)/2n),G)+1n,d=G*2n;
  if(safe(W,t,d)){let g=gcd(t,d);return [String(t/g),String(d/g)]}
 }
 return null
}
function exactTest(T){
 let trials=0,success=0;
 for(let D of T.concat([[1,2,3,4,7]]))for(let g=1;g<=16;g++)for(let e=1;e<2**(D.length-1);e++){
  let h=g%2===0?1n:2n;
  let W=D.map((x,i)=>BigInt(x)*h+BigInt(i&&(e>>(i-1)&1)?g:0));
  let y=gridExact(W,D),brute=false;
  for(let j=1;j<2*g;j+=2)if(safe(W,BigInt(j),BigInt(2*g)))brute=true;
  check(!!y===brute);if(y){check(safe(W,...y.map(BigInt)));success++}trials++
 }
 const D=[1,2,3,4,7],U=[2n,7n,9n,11n,14n],V=[1n,5n,6n,7n,13n];
 let y=gridExact(U,D);check(!!y&&gridExact(V,D)===null&&safe(V,1n,4n));
 return {trials,success,isolated:y,miss:'1/4 outside'}
}

const T=[[1,2,3,4,5,6,7],[1,2,3,4,5,7,12],[1,4,5,6,7,11,13],[1,2,3,4,5,6,7,8],[1,2,3,4,5,6,7,8,9]];
const results={
 standard:Array.from({length:13},(_,i)=>standard(i+4)),
 jumps:jumpTest(T),example:jump([1n,2n,3n,4n,5n,6n,1007n],T[0]),
 isolated:isolatedTest(), comparison:exactTest(T)
};
console.log(JSON.stringify(results,null,2));
