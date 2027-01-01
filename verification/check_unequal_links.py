"""The test enumerates the disjoint-mask coupling, checks the heterogeneous product spectrum and shows that charging only nonlinear degrees misses a suboptimal one-carrier route."""
from itertools import product
from math import prod,sqrt
p = [.4,.3,.01]
r = [x/(1-x) for x in p]
def basis(mask, s):
    return prod(((mask[i]-p[i])/sqrt(p[i]*(1-p[i]))) for i in range(3) if s>>i&1)
for s,t in product(range(8),repeat=2):
    moment = 0.
    for a in product(range(3),repeat=3):
        w = prod(p[i] if z else 1-2*p[i] for i,z in enumerate(a))
        moment += w*basis([z==1 for z in a],s)*basis([z==2 for z in a],t)
    expected = prod(-r[i] for i in range(3) if s>>i&1) if s==t else 0.
    assert abs(moment-expected)<1e-12
assert (r[0]-r[1])*p[1]*(1-p[1]) > 0
print("OK")
