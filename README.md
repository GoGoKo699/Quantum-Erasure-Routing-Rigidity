# What near-optimal quantum recovery reveals

**Under heavy independent erasure, a nearly optimal receiver has nearly the same success probabilities as a lottery that sends the entire message on one carrier.** This holds uniformly in the number and dimensions of the carriers. It does not mean a single surviving carrier is sufficient.

Each carrier survives independently with fixed probability p strictly between zero and one half. A receiver knows which arrived and may reject. The success probabilities and the error on accepted trials are scored using half of a maximally entangled pair.

| Observation | Implication |
|---|---|
| Exact optimal recovery | A local change of coordinates exposes the message on one carrier per successful singleton branch. |
| Near-optimal recovery | The full probability profile is close to a lottery in mean square over random survivor sets. |
| Exponentially small deficit | Even this allows zero exact recovery from every singleton. |

The value p for perfect accepted transmissions is an established bound. The question here is what can be inferred about a device approaching that value.

## Where to start

1. [From disjoint receivers to an almost linear response](science/masks.md)
2. [Positive weights, exact routing and its failure under perturbation](science/lottery.md)

[Scientific account](science/README.md) · [30 milestones and source bridge](learning/README.md) · [Related work and bibliography](references/README.md)

Run `python3 verification/check.py` at the repository root. The [verification guide](verification/README.md) describes the finite calculation and its limits.

## Which routes survive unequal erasures?

For independent unequal survival probabilities below one half, every near-optimal recovery has a lottery profile with only a small weighted penalty for using worse links.

[Derivation and scope](science/unequal-links.md) · [Worked example](learning/README.md#unequal-links) · [Finite check](verification/check_unequal_links.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
