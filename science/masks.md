# From disjoint receivers to an almost linear response

[Overview](../README.md) · [Science guide](README.md) · [Next](lottery.md)

An arbitrary channel encodes a d-dimensional message, $`d\ge2`$, into n finite carriers before the random survivor set X is drawn. There is no receiver side information beyond X, no feedback and no shared entanglement. Each set has a local instrument with an accepted output of dimension d. Feed half a normalized maximally entangled state into the encoder. Write $`q_X`$ for acceptance and $`e_X`$ for the joint probability of acceptance and failing the Bell test against the untouched reference. Set


```math
s=\mathbb E q_X,\quad \epsilon=\mathbb E e_X,\quad
\delta=(p-s)_++\epsilon.
```


**Profile theorem.** There exist nonnegative weights summing to one such that


```math
\mathbb E\left(q_X-\sum_{i\in X}w_i\right)^2
\le C_p\delta .
```


All constants depend only on fixed $`0\lt p\lt 1/2`$. The lottery has a concrete interpretation. Send the whole message on a randomly selected carrier and identify the occupied location using a flag. Only the probabilities are compared. The benchmark may enlarge the carrier spaces.

## A common space for all flags

Purify the encoded Bell input, retaining the environment only in the analysis. Dilate each decoder locally with fresh pure ancillas to a unitary and a binary output projection. Pull that projection back to a projector $`P_X`$. Use distinct ancillas for the different hypothetical decoders and write h for the common unit input vector. With real scalar product given by the real part of the complex inner product, put $`v(X)=P_X h`$. Then


```math
q_X=\langle h,v(X)\rangle=\|v(X)\|^2 .
```


Disjoint decoders commute, and their vector inner product is the joint acceptance probability. This coupling is only needed on disjoint sets. For two empty sets one may first force rejection on the empty mask. Indeed $`e_\varnothing=(1-d^{-2})q_\varnothing`$, so the change in s and the mean squared profile difference are at most $`4\epsilon/3`$. In what follows take this convention, adjusting final constants.

For disjoint sets X and Y, condition on joint acceptance. The sum of the two Bell projections on the common reference and the two decoded systems has norm $`1+1/d`$. Contracting either Bell vector into the other gives an isometry between the remaining d-dimensional spaces times $`1/d`$. The norm follows by writing the two range isometries side by side and taking their block Gram matrix. Thus


```math
\langle v(X),v(Y)\rangle
\le (e_X+e_Y)/(1-1/d).
```


The errors on joint acceptance are bounded by the marginal errors because the other decoder acts locally on disjoint systems.

## A coupling with a spectral gap

Draw X and Y by assigning each coordinate independently to X with probability p, Y with probability p, and neither otherwise. For $`z_i=(X_i-p)/\sigma`$, $`\sigma=\sqrt{p(1-p)}`$, the products of distinct z variables are an orthonormal basis. The correlation of the two standardized bits is $`-r=-p/(1-p)`$, so a product of degree j has cross moment $`(-r)^j`$ and distinct products have zero cross moment.

Let $`A_j`$ be the sum of squared vector coefficient norms at degree j, $`\mu=\mathbb E v`$. Parseval gives $`\sum A_j=s`$. Since $`r\lt 1`$, averaging the joint bound yields


```math
4\epsilon\ge\sum_j(-r)^j A_j
\ge (1+r)\|\mu\|^2-rs
+(r-r^3)\sum_{j\ge2}A_j .
```


Here $`\|\mu\|^2=s^2+\|\mu-sh\|^2`$. The scalar part equals $`(1+r)s(s-p)`$, immediately recovering $`s\le p`$ at zero error. If $`s\ge p`$ it also gives $`s-p=O_p(\epsilon)`$, where the subscript denotes dependence on p. If $`s\lt p`$ its magnitude is bounded by a constant times the deficit. Hence $`|s-p|=O_p(\delta)`$ and


```math
v=p h+\sum_i b_i z_i+R,\qquad
\mathbb E\|R\|^2=O_p(\delta).
```


The $`b_i`$ are the actual degree-one coefficients. This estimate concerns vectors, and by itself does not show that the scalar linear response is a lottery.

[Sources and comparisons](../references/README.md)
