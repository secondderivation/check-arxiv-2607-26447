# Original check and offline replay

2607.26447v1 · 16 December 2026

The original plans below predate their respective checks. The short verification in this package was prepared later. Substitute both analytic solutions and their derivatives at equality. The replay does not integrate the coupled system. Run python3 reproduce.py from the extracted directory with assertions enabled.

## Initial plan

C7. Open follow-up. Independently eliminate the fluid density from v1 Eqs. 4.9 and 5.12 as described before 5.13, then compare monic coefficients at x3 identically zero with Eqs. 5.13 and 5.14. Exact symbolic simplification. Use y=Ωm/Ωr>0, N=ln a, perfect fluids, no stress, auxiliary δφ=0 and super-Hubble limit, αB=−x3/2, effective kinetic coefficient 6x3 and stated closure at leading order. Differentiate the constraint including varying density fractions. Check Eq. 5.15 at unit normalization and equality. Expect agreement with 5.14 only. Show any leftover terms at nonzero x3 as algebra under the stated substitutions only.
For impact on this auxiliary model integrate both regular branches in ln y on y=0.01,0.1,1,10,100,1e6. Start at 1e-8 and 1e-10 with first regular series term. DOP853 1e-11 relative and 1e-14 absolute tolerance. Require agreement <1e-7 across starts and vs analytic 5.15 where applicable. No inference about coupled dynamics, data fits or Boltzmann code. One invocation.

Source SHA-256 0397838296612e6dee7dfb5de951c72809d5d4fc612623e73fd8e88bbbd11000

## Follow-up plan

Post hoc conjecture from the two numerical trajectories, not a held-out test. Under the original GR-only assumptions and normalization check symbolically if 3−2 times the Eq. 5.15 shape (i.e. 3 minus twice the shape) satisfies the GR specialization of Eq. 5.13 for every positive y. Check both endpoints, derivative at 0, indicial roots and original fluid constraint with initial radiation contrast −2. Require exact cancellation. No numerical rerun. One invocation from remaining time, 3500 seconds maximum.

Source SHA-256 c0e4d6850b2cf32514aaf3a35cb8490d3b89746d8eae3fdbe26a669582d88396
