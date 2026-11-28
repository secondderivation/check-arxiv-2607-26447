# Registered controls · 2607.26447v1

Excerpt from the original prospective protocol. Full source SHA-256 `d067bb0cd51d9d6acf77c166698a3f41970eba5f37efd5a2793c406b5e3ee850`. The observed outcomes and subsequent qualifications are in [Evidence](EVIDENCE.md).

## 2. Controls (run first)

- **K1 closure and constraint.** At N = 0 the implied Omega_c0 equals 0.27 within 2e-6 for each case (printed inputs have 6 decimals); along each trajectory Omega_c >= 0 and the conservation identity d(rho_DE)/dN + 3(rho_DE + P_DE) = 0, written in the x variables, holds to 1e-8 relative (finite differences on the dense output).
- **K2 integrator.** Radau versus DOP853 (same tolerances) and Radau at rtol 1e-9: every C5 number changes by less than 1/10 of the comparison band defined in section 3.
- **K3 zero-coupling and LCDM-like limits.** (a) beta = 0 with the case (i) inputs: q_c = 1 and Delta c_s^2 = 0 to machine precision, c2 = c3 = 0 and G_c = G_b. (b) lambda = 1e-6, x2 = x3 = 0 at N = 0 (A = 1, quintessence-like): the system stays at x2 = x3 = 0 and w_DE stays within 1e-6 of -1 on z in [0, 10]. (c) The LCDM growth reference reproduces the known growth index: f(z=0) within 1e-3 of Omega_m(0)^0.55.
- **K4 input-rounding ensemble.** 64 draws, each printed input (beta, lambda, x_{i,0}) shifted uniformly within +- half a unit of its last printed digit (seed 20261119); for every C5 number the ensemble standard deviation sigma_ens is recorded.
