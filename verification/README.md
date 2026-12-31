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
