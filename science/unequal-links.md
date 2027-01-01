# Which routes survive unequal erasures?

Use the [heralded recovery experiment](masks.md), allowing independent survival probabilities pᵢ with maximum p fixed strictly between zero and one half. Individual probabilities may approach zero. Discard always-lost positions by tracing them out in the encoder. Let s be the mean acceptance, ε the mean joint accepted Bell error and δ = max(p−s,0)+ε. With Xᵢ the actual survival bits there is a probability vector w satisfying

```math
\mathbb E\left(q_X-\sum_i w_i X_i\right)^2+
\sum_i w_i(p-p_i)\le C_p\delta .
```

Thus near-optimal success constrains *which* links can carry lottery mass. At zero error no strategy beats p and equality uses only best links in its probability profile. This is a statement about the success function, allowing all the [singleton caveats](lottery.md).

## The spectral price of a worse link

Retain the projection vectors v(X) and unit vector h in the [disjoint decoder proof](masks.md). As there, enforce rejection of the empty set at cost O(ε). Independently assign coordinate i to X or Y with probability pᵢ each and to neither otherwise. In the standardized product basis with zᵢ = (Xᵢ−pᵢ)/σᵢ, σᵢ² = pᵢ(1−pᵢ), the disjoint-mask eigenvalue at S is

```math
\prod_{i\in S}(-r_i),\qquad r_i=p_i/(1-p_i).
```

Write r = p/(1−p), μ for the constant vector coefficient and bᵢ for the singleton coefficients. Every degree at least two has eigenvalue at least −r³. Repeating the joint Bell bound and Parseval therefore gives

```math
4\epsilon\ge (1+r)s(s-p)+(1+r)\|\mu-sh\|^2
+\sum_i(r-r_i)\|b_i\|^2+(r-r^3)\sum_{|S|\ge2}\|\widehat v(S)\|^2 .
```

Consequently |s−p| is O(δ) and all three nonnegative charges are O(δ). In particular the singleton energy on pᵢ below p/2 is O(δ). Remove those coordinates, calling the others H, and put u = ph + Σ over H of bᵢzᵢ. Then the mean squared remainder is O(δ) and the energy B of retained coefficients equals p(1−p)+O(δ). All constants here depend only on p.

## Convert energy to weights

Assume δ small and set wᵢ = ‖bᵢ‖²/B on H, zero elsewhere. Since r−rᵢ ≥ p−pᵢ the desired weighted penalty follows immediately. The point of first removing poor links is that fourth moments of zᵢ on H are uniformly bounded. Put aᵢ equal to the inner product of h and bᵢ. Project q−‖u‖² onto the retained linear span. Its norm is O(√δ) by testing against any normalized linear form g and bounding

```math
\mathbb E |g|\left|\|v\|^2-\|u\|^2\right|
\le\sqrt{\mathbb E\|v-u\|^2}\sqrt{\mathbb E(g^2\|v+u\|^2)} .
```

The second factor is bounded by the [fourth-moment argument](lottery.md#matching-two-linear-projections), since v is bounded and the remaining centered independent variables have bounded fourth moments. The third moment of zᵢ now depends on i. Coefficient comparison gives

```math
\sum_{i\in H}
\left((1-2p)a_i-\frac{1-2p_i}{\sigma_i}\|b_i\|^2\right)^2=O(\delta).
```

On [p/2,p] the multiplier (1−2x)/√(x(1−x)) is Lipschitz. So is √(x(1−x)). Thus replacing the predicted coefficient by σᵢwᵢ costs squared error at most a constant times the sum of wᵢ² times ((p−pᵢ)²+δ²), which is O(δ) by the penalty bound. The lottery mean differs from p by O(δ) as well. Orthogonality and the vector remainder prove the assertion. For larger δ choose any best link and enlarge the constant. Restore the original empty-mask behavior at O(ε) cost.

## Check the example

Run `python3 verification/check_unequal_links.py` from the repository root using Python 3.10 or later. The test enumerates the disjoint-mask coupling, checks the heterogeneous product spectrum and shows that charging only nonlinear degrees misses a suboptimal one-carrier route. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#unequal-links) · [Code](../verification/check_unequal_links.py)
