# Prospective controls for 0705.1158v1

Excerpt from the protocol committed before the first calculation. SHA-256 of the full protocol: `e74b3203bc5ca26f9b1bb1cf20a9ce4f38d780e0cd9a7c05a119c294137e15b3`. Later review conclusions are in [Evidence](EVIDENCE.md).

- **K1** R0/m^2 = 12/Omega_m - 9 simplifies symbolically and equals 41 at Omega_m = 0.24.
- **K2** the uniform-sphere surface jump equals (2/3) Phi_M exactly and the exterior solution equals 2GM/(3r), i.e. the paper's [eqn:deltaf] with M_eff = M (low curvature). If K2 fails, the C5 solver is wrong and C5 is `unresolved`.
- **K3** the NFW enclosed mass at 5.3 r_s is M_g within 1e-3 (the paper's normalisation statement).
