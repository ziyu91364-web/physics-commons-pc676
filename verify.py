"""Exact-rational component checks for PC-676. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product
from math import factorial
from collections import defaultdict

def enclose(x,kind):
    # Alternating series on [0,1]. Orders 18,19 in the term index.
    assert 0 <= x <= 1
    s=F(0)
    for k in range(20):
        n={'expneg':k, 'cos':2*k, 'sin':2*k+1}[kind]
        s+=(-1)**k*x**n/factorial(n)
        if k==18: upper=s
    return s,upper

e=F(1,100)
c,C=enclose(F(1,2),'expneg')
s,S=enclose(F(1),'sin')
r,R=enclose(F(1),'cos')
half,_=enclose(F(1,2),'sin')
v,_=enclose((1+e)/2,'expneg')
B=C*S/3
Q=1-v+3*e/2
E=e**2*(3+5*B)/(4*(1-Q))
loss=(1+Q)*E**2
bend=e*c*(half-S/2)-2*E
lo=-F(3,2)+e*c*(1-R)-7*e**2/8-(1+Q)*(E+e*B)**2
hi=-F(3,2)+e*C*(1-r)+7*e**2/8
assert r>S/3 and Q<F("0.412")
assert E<F("0.000164") and loss<F("0.000000038")
assert bend>F("0.000028") and F("-1.497305")<lo<hi<F("-1.497124")
print('Exact comparisons passed. Rounded diagnostics follow.')
for n,x in [('Q upper',Q),('B upper',B),('force error upper',E),
            ('work loss upper',loss),('midpoint bend lower',bend),
            ('minimum work lower',lo),('minimum work upper',hi)]:
    print(n, format(float(x),".12g"))

def signature(word):
    lengths=defaultdict(F)
    second=defaultdict(F)
    for a,h in word:
        for b,d in lengths.items():second[b,a]+=d*h
        second[a,a]+=h*h/2
        lengths[a]+=h
    return lengths,second

def test(labels):
    word=[(v,F(j+1,21)) for j,v in enumerate(labels)]
    d,target=signature(word)
    sites=sorted(d)
    options=[[j for j,v in enumerate(labels) if v==i] for i in sites]
    expected=defaultdict(F)
    for ids in product(*options):
        prob=F(1)
        for j in ids:prob*=word[j][1]/d[labels[j]]
        order=[labels[j] for j in sorted(ids)]
        _,sec=signature([(i,d[i]) for i in order])
        for k,x in sec.items():expected[k]+=prob*x
    assert all(expected[k]==target[k] for k in product(sites,repeat=2))
    # Enumerate all distinct roundings. The common shift boundaries are multiples of 1/21.
    K=7
    avg=defaultdict(F)
    for l in range(21):
        u=F(2*l+1,42)
        z=F(0)
        rounded=[]
        for i in sites:
            dd=F(int(K*(z+d[i])+u)-int(K*z+u),K)
            assert dd>=0 and abs(dd-d[i])<=F(1,K)
            rounded.append(dd)
            avg[i]+=dd/21
            z+=d[i]
        assert sum(rounded)==1
    assert avg==d

for labels in product(range(3),repeat=6):test(labels)
print('All 729 repeated-label word tests passed in exact arithmetic.')
print('Checks of constants and identities only. No official machine checker.')
