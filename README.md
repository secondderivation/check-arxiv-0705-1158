# Models of f(R) Cosmic Acceleration that Evade Solar-System Tests

[0705.1158v1](https://arxiv.org/abs/0705.1158v1) · Review 0.3.0-rc1

**Technical finding — not externally confirmed.** The exterior potential and scalar jump have inconsistent printed signs in both the preprint and journal article.

**Limit:** The absolute solar limit still rounds to 4.9 × 10⁻¹¹. We draw no conclusion about the numerical solar code.

## Checked scope

- Equations (46) and (64), pages 6 and 9. Test exterior identities at four effective mass fractions and round the leading magnitude bound.

Not checked: Neither a stellar model nor an observational likelihood was refitted.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| local: Equations (46) and (64), pages 6 and 9 — The exterior potential and scalar jump have inconsistent printed signs in both the preprint and journal article. | independent\_derivation | held:discrepancy / pass | [reproduce.py](reproduce.py), [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Second Derivation used Codex for an informed follow-up to the earlier review. Prior results were visible. No new blind replication or author response is claimed.

Tools: OpenAI Codex; Python 3. Human involvement: The project owner selected this issue for a separate note.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later with assertions enabled, standard library only. Test exterior identities at four effective mass fractions and round the leading magnitude bound.
