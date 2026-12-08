# Models of f(R) Cosmic Acceleration that Evade Solar-System Tests

[0705.1158v1](https://arxiv.org/abs/0705.1158v1) · Review 0.1.0-rc2

**Reproduced in scope.** Two exterior-field equations have sign inconsistencies. The solar and halo bounds use magnitudes, and both numerical bounds reproduce.

**Limit:** The sign used in the authors’ numerical implementation is unknown. The halo check assumes a static density profile.

## Checked scope

- The high-curvature relations (m⁻¹ = 8314.7 Mpc, R0/m² = 41, the 8.14e-7 mapping), the Compton-scale examples, the solar-system amplitude bound (4.9e-11 from the absolute Cassini deviation) and the static NFW halo amplitude (about 2e-6 at 300 km/s and r ≈ 2.16 r\_s) reproduce in two independent codes, and the global field jump of Eq. (50) is exact for a uniform ball and a hollow shell. Eqs. (46) and (64) print signed exterior relations that conflict with the paper's own Eqs. (41), (42), (44), (47) and (50), in both v1 and the journal; both checked magnitude bounds use absolute values and are unaffected. The local estimate of Eq. (51) is geometry-dependent; broader applicability is untested.

Not checked: The sign used in the authors’ numerical implementation is unknown. The halo check assumes a static density profile.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| C1: High-curvature relations — Scoped high-curvature relations. | independent\_derivation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_numbers.json](reference/c1_c4_numbers.json) |
| C2: Compton-scale examples — Compton-scale examples in scope. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_numbers.json](reference/c1_c4_numbers.json) |
| C3: Solar bound and Eq. (46) — Solar amplitude reproduced. Printed Eqs. (46),(64) have inconsistent signed exterior relations. | independent\_derivation | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_numbers.json](reference/c1_c4_numbers.json) |
| C4: Static halo and Eq. (64) — Static halo amplitude for stated NFW inputs. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c1_c4_numbers.json](reference/c1_c4_numbers.json) |
| C5: Eqs. (50)–(51) — Global bound and geometry-dependent local estimate have distinct scopes. | independent\_derivation | held:updated / pass | [EVIDENCE.md](EVIDENCE.md), [reference/c5_thinshell.json](reference/c5_thinshell.json) |
| C6: Environmental assumptions — Static environmental limitations as documented; broader applicability untested. | argument\_review | held:updated / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude performed the initial check. Codex carried out a separate review with the first-pass results withheld. Recorded model, token and time coverage is supplied in PROVENANCE.json.

Tools: Anthropic Claude (first pass; exact model and reasoning unrecorded); OpenAI Codex (independent calculation: gpt-6.2-astra, high reasoning); Python. Human involvement: The project owner selected the scientific scope and route.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.14. Install the pinned dependencies with python3 -m pip install -r requirements.txt in a virtual environment. Replays c1 c4 numbers, c5 thinshell. Other saved results and documentary checks are supplied as supporting evidence.
