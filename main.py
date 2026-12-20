# 128 Big Numbers Divisor Sum: exact sigma for up to 128 integers
# below 2^62, one answer per line, in input order.
# Approach: strip small prime factors with a single primorial gcd,
# test the remainder with deterministic Miller-Rabin bases (the
# first twelve primes, exact well past 2^62), split stubborn
# composites with Pollard-Brent rho using batched gcd, and build
# sigma from the prime-power factors. Repeated values are cached.
# Deterministic throughout: fixed bases, fixed rho constants, no
# randomness, so two runs write identical bytes.
# Entry code written by Gemini Neon (gemini-4-neon, high).
import os
from math import gcd,isqrt
L=1000
s=[1]*L
P=[]
M=1
for i in range(2,L):
 if s[i]:
  P.append(i);M*=i
  for j in range(i*i,L,i):s[j]=0
B=P[:12]
L2=L*L
C={}
def isp(n):
 if n<L2:return 1
 d=n-1
 z=(d&-d).bit_length()-1
 d>>=z
 for a in B:
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(z-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=c;r=q=g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0;b=min(r,128)
   while k<r and g==1:
    ys=y
    for _ in range(b):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=b
   r<<=1
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def S(x):
 if x in C:return C[x]
 n=x;a=1;g=gcd(n,M)
 if g>1:
  for p in P:
   if g%p==0:
    t=1
    while n%p==0:n//=p;t=t*p+1
    a*=t;g//=p
    if g==1:break
 if n>1:
  if n in C:a*=C[n]
  else:
   d={};st=[n]
   while st:
    v=st.pop()
    if isp(v):d[v]=d.get(v,0)+1
    else:
     r=isqrt(v)
     if r*r==v:st+=r,r
     else:u=rho(v);st+=u,v//u
   w=1
   for p,e in d.items():w*=(p**(e+1)-1)//(p-1)
   C[n]=w;a*=w
 C[x]=a
 return a
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
f=next(x for x in os.listdir(I)if x.endswith('.in'))
with open(os.path.join(I,f))as r:A=r.read().split()
with open(os.path.join(O,f[:-3]+'.out'),'w')as w:
 w.write('\n'.join(str(S(int(x)))for x in A[1:int(A[0])+1])+'\n')
