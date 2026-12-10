# Laegna Sheep Counters: what the counters mean

Summarised from `SheepCounter1/manual.html` and `OctaveCounter/manual.html` in Laegna-Sheep-Counters (read them for the full text and formulas).

**Counters in the repository:** (1) Sheep Counter (stable), (2) Lane Counter, (3) Inference Counter (beta), (4) Octave Counter (alpha).

**Two systems.** *Frequential* numbers are base-4 with digits I, O, A, E (Negotion, Negation, Position, Posetion); *Octavian* numbers are base-2 with digits O, A.
With digit length R the real range is T = 4^R (frequential) or 2^R (octavian); R is both the digit count and the discrete logarithm of the range, so length and value stay in step, with no irrationals needed to move between them (the manual's "clock synchronization").

**Hologram vs fractal.** Decimal numbers behave like a hologram where one more digit can change scale radically; Laegna numbers couple length R and range T tightly.

**Zero as a quantum element.** −1 is the interval from 0 to −1 and +1 the interval from 0 to +1; zero itself has zero width. Digits after the comma are percentages of the last digit, not an infinite tail.

**Ring layout (generator).** `W..` (−∞), the negative half of the real values, `V..` (−0, unknown), `U..` (+0, unknown), the positive half, `∩..` (+∞). Sizes: frequential R=1..4 has 8, 20, 68, 260 entries; octavian 6, 8, 12, 20.
Signed values count −half..−1, then +1..+half; unsigned values count 1..T. Frequential words of even length also have a *complex digit* (pairs such as IA → I, OO → P).

**Octave Counter.** XYZ octave selector JSON: zoom = 2^k per octave step; signed visualisation range [−2, −1, 0, 1, 2]; digit value projection is linear.

**Ord.** Data from these counters covers ordinary numbers only (R=1..4); the MCP marks every result `access: "Ord"`.
