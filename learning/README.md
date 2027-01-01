# Learning path for what near-optimal quantum recovery reveals

J. Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), author-hosted text, Chapter 2, the Choi representation and Kraus representations around equation (2.68).

Twelve steps build the common experiment for all masks. Eighteen steps then connect approximate exclusion to a statement about every significant Fourier level.

Each step builds on the preceding one unless it names a different starting point. The linked page gives the scientific argument behind each goal.

## Background

**M01 · What does a carrier contain?** Separate the logical dimension from the sizes of the physical registers. [Source](../references/README.md#educational-source)

**M02 · What identifies an erasure?** Describe the survival flag seen by the receiver. [Source](../references/README.md#educational-source)

**M03 · What is a mask?** Encode a surviving subset by a binary vector. [Source](../references/README.md#educational-source)

**M04 · What can a decoder choose?** Distinguish an accepted channel from its failure branch. [Source](../references/README.md#educational-source)

**M05 · What is a Bell input?** Keep the purifying reference outside the apparatus. [Source](../references/README.md#educational-source)

**M06 · How are channel probabilities read?** Normalize the Choi matrix for the Bell test. [Source](../references/README.md#educational-source)

**M07 · Which error counts?** Separate acceptance from the joint event of error and acceptance. [Source](../references/README.md#educational-source)

**M08 · Why dilate an instrument?** Bring an output flag back to a projection on a larger space. [Source](../references/README.md#educational-source)

**M09 · Which decoders coexist?** Identify when instruments act on disjoint tensor factors. [Source](../references/README.md#educational-source)

**M10 · Why test a common reference?** Identify the two competing Bell correlations. [Source](../references/README.md#educational-source)

**M11 · What does a lottery do?** Evaluate the response of a single random route on a fixed mask. [Source](../references/README.md#educational-source)

**M12 · What does near-optimal mean?** Combine average probability deficit with accepted error. [Source](../references/README.md#educational-source)

## The argument

**M13 · Why handle the empty mask?** Account for an output independent of the input. [Derivation](../science/masks.md)

**M14 · What does joint acceptance imply?** Derive the norm of two overlapping Bell projections. [Derivation](../science/masks.md)

**M15 · How do two masks avoid each other?** Build the three-way assignment at each site. [Derivation](../science/masks.md)

**M16 · Why center each coordinate?** Find the two orthonormal single-site functions. [Derivation](../science/masks.md)

**M17 · How do product terms pair?** Compute their signed cross moments by independence. [Derivation](../science/masks.md)

**M18 · Which degree dominates?** Compare the first negative eigenvalue with higher odd powers. [Derivation](../science/masks.md)

**M19 · How does the scalar ceiling return?** Substitute the mean overlap with the input vector. [Derivation](../science/masks.md)

**M20 · Which vector errors remain?** Bound the constant residual and higher levels in mean square. [Derivation](../science/masks.md)

**M21 · Why is a linear response insufficient?** Distinguish arbitrary coefficients from probabilities. [Derivation](../science/lottery.md)

**M22 · What controls the projection of the square?** Test against a normalized linear combination. [Derivation](../science/lottery.md)

**M23 · Why do fourth moments stay bounded?** Eliminate indices occurring only once. [Derivation](../science/lottery.md)

**M24 · What is special about biased bits?** Recover a squared coefficient from the third moment. [Derivation](../science/lottery.md)

**M25 · How are the weights normalized?** Account for the total first-level mass. [Derivation](../science/lottery.md)

**M26 · Why does exact optimum cover all masks?** Use strictly positive probability of each mask. [Derivation](../science/lottery.md)

**M27 · Can the singleton successes coexist?** Convert exclusivity into exactly one successful route. [Derivation](../science/lottery.md)

**M28 · What does branch purity imply?** Factor the message from all residual registers. [Derivation](../science/lottery.md)

**M29 · How can singleton recovery disappear?** Construct the replicated classical key. [Derivation](../science/lottery.md)

**M30 · Which notion of rigidity survives?** Compare profile distance with physical routing on rare sets. [Derivation](../science/lottery.md)

## From the source to the result

The textbook associates a channel with a matrix whose trace for a trace-preserving map equals the input dimension. Here the normalized Bell vector divides that matrix by d. An accepted channel therefore has trace equal to its success probability. A rank-one Bell Choi matrix fixes even the off-diagonal inputs. Once this is clear, the new issue is how the probabilities of many alternative instruments fit together, which is why the coupling uses two disjoint survivor sets.

[Overview](../README.md) · [Scientific account](../science/README.md) · [Finite calculation](../verification/README.md)

<a name="unequal-links"></a>

## Which routes survive unequal erasures?

Suppose a unique best link survives with probability 0.4 and every other link survives with probability at most 0.3. What happens to the lottery as both deficit and error vanish?

**Solution.** Every unit of weight outside the best link costs at least 0.1 in expected survival. Hence its total weight tends to zero and the acceptance profile converges in mean square to the best link's indicator. No guarantee on a single exceptionally unlikely mask follows.

[Full argument](../science/unequal-links.md) · [Check the calculation](../verification/check_unequal_links.py)
