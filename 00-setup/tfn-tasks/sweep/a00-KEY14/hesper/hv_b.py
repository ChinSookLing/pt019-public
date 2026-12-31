"""A03 (Hesper) KEY-14 check (b): arithmetic closure, own code."""
from math import lcm, prod, gcd
H = 21**5
print('H = 21^5 =', H, ' H/7 =', H/7, ' floor(H/7) =', H//7, ' 7*583443 =', 7*583443)
print('KEY-12B H(N)=(N(N-1)/2)^(N-2) at N=7:', (7*6//2)**5)
one = 13*19*5*31*37
print('single: 13*19*5*31*37 =', one, '>', H//7, one > H//7)
print('  lcm chain', [lcm(13,19), lcm(13,19,5), lcm(13,19,5,31), lcm(13,19,5,31,37)])
two = (5,13,17,19,29,31,37,41,43)
L = lcm(*two)
print('two: lcm', two, '=', L, ' product =', prod(two), ' pairwise coprime:', all(gcd(a,b)==1 for i,a in enumerate(two) for b in two[i+1:]))
print('  583443^2 =', 583443**2, ' L > a*b max:', L > 583443**2)
acc=[]; x=1
for q in two: x=lcm(x,q); acc.append(x)
print('  lcm chain', acc)
print('  all q coprime to 7:', all(q%7 for q in two+(13,19,25,31,37)))
print('  q odd (fold 3q classes):', all(q%2 for q in two+(25,)))
