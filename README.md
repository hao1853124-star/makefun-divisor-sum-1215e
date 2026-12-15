# makefun-divisor-sum-1215e

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/hao1853124-star/makefun-divisor-sum-1215e/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/hao1853124-star/makefun-divisor-sum-1215e/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for make.fun's "128 Big Numbers Divisor Sum: Fastest Python" bounty.
`main.py` reads up to 128 integers below 2^62 from `/input/<id>.in` and writes
each one's sum of all positive divisors to `/output/<id>.out`.

How: small factors are stripped with a single gcd against the primorial of the
primes up to 1000, primality is the deterministic 7-base Miller-Rabin test for
64-bit integers (so strong pseudoprimes and Carmichael numbers are caught),
and the rest is split with Pollard's rho in Brent's form with batched gcd.
Sigma is assembled multiplicatively from the factorisation, in exact integer
arithmetic. A worst-case-shaped local batch (five ~2^31 semiprimes, eleven
more hard products, sixty 62-bit primes) runs in about 0.24 s including
interpreter start, inside the 0.75 s cap.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=234cmxr3&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
