# Positive weights, exact routing and its failure under perturbation

[Overview](../README.md) · [Science guide](README.md) · [Finite test](../verification/README.md)

Use the notation and [vector estimate](masks.md) from the disjoint-mask argument. Put $`u=p h+\sum_i b_i z_i`$ and $`a_i=\langle h,b_i\rangle`$. Taking the scalar product with h shows that the response is close in mean square to $`p+\sum_i a_i z_i`$. The remaining task is to identify nonnegative normalized weights without losing a factor depending on n.

## Matching two linear projections

Let $`P_1`$ be the orthogonal projection onto the span of the individual z variables, excluding constants. We have


```math
\|P_1(q-\|u\|^2)\|_2=O_p(\sqrt\delta).
```


Indeed test against any scalar $`g=\sum t_i z_i`$ with $`\sum t_i^2=1`$. The absolute expectation is bounded by


```math
(\mathbb E\|R\|^2)^{1/2}
\left(\mathbb E[g^2\|v+u\|^2]\right)^{1/2}.
```


The second factor is bounded by a p-dependent constant. The vector v has norm at most one, and g and u have bounded fourth moments. In expanding the fourth power of a centered sum's norm, only pairs or quadruples of identical indices survive. Bounding each inner product by the product of norms yields at most $`(3+\mathbb E z_1^4)(\sum\|b_i\|^2)^2`$ for the centered vector sum. The same estimate holds for g. Parseval bounds the coefficient sum.

The ith coefficient of q is exactly $`a_i`$. In the squared norm of u it is $`2p a_i+(1-2p)\|b_i\|^2/\sigma`$, since the standardized third moment is $`(1-2p)/\sigma`$. Thus


```math
\sum_i(a_i-\|b_i\|^2/\sigma)^2=O_p(\delta).
```


Moreover $`B=\sum_i\|b_i\|^2=\sigma^2+O_p(\delta)`$ by Parseval and the [bounds on the other levels](masks.md). For sufficiently small δ choose $`w_i=\|b_i\|^2/B`$. Since the Euclidean norm of the list of squared coefficients is at most B, replacing the denominator by its limit costs only $`O_p(\delta)`$ in coefficient norm. Now $`\sum_i w_i X_i=p+\sigma\sum_i w_i z_i`$. Orthogonality and the vector estimate prove the theorem. For larger δ the trivial squared loss at most one suffices. Restoring the original empty-mask behavior only changes the constant.

## At exact equality

Every mask has positive mass, so when $`s=p`$ and $`\epsilon=0`$ the lottery identity holds for every mask. The singleton probabilities sum to one. Apply all singleton instruments concurrently. No two accept together by the disjoint bound. Hence exactly one accepts on the encoded Bell input. These claims extend to every input because a positive effect with zero probability on the maximally mixed state vanishes.

Keep the flags and local dilations coherent. In each singleton branch the unnormalized Choi matrix of the successful output is the Bell projector times its probability. Thus the branch channel is exactly the identity times that probability. Purity factors the purified branch into the transmitted message and a fixed residual state, independent of the logical input. This gives local isometries exposing a coherent sum of routes on the purified encoding. Tracing an inaccessible environment can remove coherence between routes. There is no assertion of a classical random encoder.

## Why a near optimizer can hide all singletons

For a qubit, choose a uniform Pauli key. Place its encrypted state on carrier one, and a classical copy of the key on each other carrier. Accept when carrier one and any other arrive. The success is $`p[1-(1-p)^{n-1}]`$ with zero accepted error. No singleton has any input dependence, hence none can recover with positive exact probability. In particular a near-optimal profile is not a bound on the worst individual mask. The argument uses fixed p below one half. The spectral gap and coefficient identification both degenerate at one half.

[Sources and comparisons](../references/README.md)
