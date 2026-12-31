import numpy as np
from itertools import product

p = 0.32
for n in (2, 4, 7):
    masks = np.array(list(product((0,1), repeat=n)))
    weight = np.prod(np.where(masks, p, 1-p), axis=1)
    accept = masks[:,0]*(masks[:,1:].sum(axis=1)>0)
    s = weight@accept
    assert abs(s-p*(1-(1-p)**(n-1))) < 1e-12
    assert abs(weight@((accept-masks[:,0])**2)-(p-s)) < 1e-12
    z = (masks-p)/np.sqrt(p*(1-p))
    spectral = 0.
    for term in masks:
        coeff = (weight*accept)@z[:,term==1].prod(axis=1)
        spectral += (-p/(1-p))**term.sum()*coeff**2
    both = 0.
    for row in product((0,1,2), repeat=n):
        x, y = [np.equal(row, flag) for flag in (1,2)]
        both += x[0]*y[0]*x[1:].any()*y[1:].any()*np.prod(np.choose(row,[1-2*p,p,p]))
    assert abs(spectral-both) < 1e-12
    print(n, round(s, 7), round(p-s, 7))
for d in (2, 3, 4):
    bell = np.eye(d).ravel()/np.sqrt(d)
    a = np.kron(np.outer(bell,bell), np.eye(d))
    b = a.reshape([d]*6).transpose(0,2,1,3,5,4).reshape(a.shape)
    assert abs(np.linalg.eigvalsh(a+b)[-1]-1-1/d)<1e-11
print("Bell norms verified")
