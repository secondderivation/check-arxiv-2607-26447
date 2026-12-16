# Phantom-divide crossing and suppressed structure growth in kinetically braided dark energy with momentum exchange

[2607.26447v1](https://arxiv.org/abs/2607.26447v1) · Review 0.3.0-rc2

**Technical finding — not externally confirmed.** At equality, the printed solution (5.15) gives 0.962742, consistent with (5.14) and the original constraint. The regular solution of (5.13) gives 1.074517.

**Limit:** The 11.6% difference concerns an auxiliary general-relativity limit. Its impact on the full model is unknown.

## Checked scope

- Page 16, equations (5.13)–(5.15). Substitute both analytic solutions and their derivatives at equality. The replay does not integrate the coupled system.
- After inspecting the numerical trajectories, we conjectured and then verified that the alternative solution is q = 3 − 2p, where p denotes the normalized solution (5.15).

Not checked: Matter and microwave background spectra were not reconstructed. They cannot resolve this algebraic limit. No change to CLASS predictions has been established.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| local: Page 16, equations (5.13)–(5.15) — At equality, the printed solution (5.15) gives 0.962742, consistent with (5.14) and the original constraint. The regular solution of (5.13) gives 1.074517. | independent\_derivation | held:discrepancy / pass | [reproduce.py](reproduce.py), [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Second Derivation used Codex for an informed follow-up to the earlier review. Prior results were visible. No new blind replication or author response is claimed.

Tools: OpenAI Codex; Python 3. Human involvement: The project owner selected this issue for a separate note.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later with assertions enabled, standard library only. Substitute both analytic solutions and their derivatives at equality. The replay does not integrate the coupled system.
