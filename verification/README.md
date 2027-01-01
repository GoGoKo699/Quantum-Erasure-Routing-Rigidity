# Reproduce the finite calculation

The script enumerates disjoint mask pairs directly. For the hidden-key protocol it compares the spectral identity, the true coincidence probability and the squared distance to the carrier-one route. A normalized Bell-projector calculation checks the constant in the simultaneous decoding bound. These examples do not prove uniformity in carrier number.

Use Python 3.11 or later with assertions enabled. Run from the root of this repository.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output, allowing for rounding in final digits

```text
2 0.1024 0.2176
4 0.2193818 0.1006182
7 0.2883624 0.0316376
Bell norms verified
```

[Calculation](check.py) · [Assumptions and analytical proofs](../science/README.md)

## Which routes survive unequal erasures?

[Proof](../science/unequal-links.md)

Run `python3 verification/check_unequal_links.py` from the repository root using Python 3.10 or later. The test enumerates the disjoint-mask coupling, checks the heterogeneous product spectrum and shows that charging only nonlinear degrees misses a suboptimal one-carrier route. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
