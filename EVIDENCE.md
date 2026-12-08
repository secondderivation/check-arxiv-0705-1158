# Evidence for 0705.1158v1

The high-curvature relations (m⁻¹ = 8314.7 Mpc, R0/m² = 41, the 8.14e-7 mapping), the Compton-scale examples, the solar-system amplitude bound (4.9e-11 from the absolute Cassini deviation) and the static NFW halo amplitude (about 2e-6 at 300 km/s and r ≈ 2.16 r_s) reproduce in two independent codes, and the global field jump of Eq. (50) is exact for a uniform ball and a hollow shell. Eqs. (46) and (64) print signed exterior relations that conflict with the paper's own Eqs. (41), (42), (44), (47) and (50), in both v1 and the journal; both checked magnitude bounds use absolute values and are unaffected. The local estimate of Eq. (51) is geometry-dependent; broader applicability is untested.

The sign used in the authors’ numerical implementation is unknown. The halo check assumes a static density profile.

The signed relations were checked in both arXiv v1 and the published article. [Original paper](https://arxiv.org/abs/0705.1158v1) · [Journal article](https://doi.org/10.1103/PhysRevD.76.064004)

Both magnitude bounds use an absolute field change. The signed exterior formulas in Eqs. (46) and (64) conflict with the definitions in Eqs. (41), (42), (44), (47) and (50). The check of a hollow shell distinguishes the exact global jump from the local estimate in Eq. (51).

## Calculations

Replays c1 c4 numbers, c5 thinshell. Other saved results and documentary checks are supplied as supporting evidence.

- [c1_c4_numbers](reference/c1_c4_numbers.json)
- [c5_thinshell](reference/c5_thinshell.json)

## Recorded resources

[Model, reasoning, tokens and time per recorded run](PROVENANCE.json). Claude performed the first pass. Its exact model and reasoning setting were not recorded for these runs.

## Source identity and reuse

[Versioned inputs and checksums](SOURCES.json) · [Citation](CITATION.cff) · [Reuse terms](RIGHTS.md)

### Compton-scale examples

The example of 8,300 solar radii uses Ωm h² = 0.13, an unstated input.

### Static halo and Eq. (64)

Combined changes in the halo inputs moved the bound by up to a factor of 2.6 in the independent sensitivity grid.

### Eqs. (50)–(51)

With the outer radius as the scale, the uniform-ball comparison factors are 6 and 9 and the shell factors are about 32 and 33. Eq. (51) gives an estimate without a specified tolerance.
