# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Collapse-body/divisor128-sum-python/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Collapse-body/divisor128-sum-python/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the Make.fun bounty
[128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063):
reads the single `.in` file from `MAKEFUN_INPUT_DIR`
(default `/input`), holding a count `N` (1 to 128) and then
`N` integers `X` with `2 <= X <= 2^62 - 1`, and writes one
line per `X` to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (default `/output`): the exact sum of
all positive divisors of `X`, `1` and `X` included.
Python 3.13, standard library only, run as
`python3 -P -s main.py`. MIT licensed.

## Why factoring is the whole problem

The divisor sum is multiplicative. Once `X` is written as a
product of prime powers, each prime power `p^e` contributes
the factor `1 + p + ... + p^e`, and sigma is the product of
those factors. So the program is a fast exact factoriser
for 62-bit integers plus that product, in exact integer
arithmetic throughout: a sigma value can pass `2^64`, and
no floating point or fixed-width type ever touches it.

The hard inputs are products of two primes near `2^31`,
strong pseudoprimes that fool small-base primality tests,
Carmichael numbers, prime powers, and smooth composites
with many small factors. Each hidden test allows only
0.75 seconds including Python startup, and holds at most
a few of the hardest semiprimes, so the constant factor
matters as much as the asymptotics. Ranking is by tests
passed, with ties going to the smaller compressed entry,
which is why the program is kept compact.

## How it works

1. A sieve builds the primes below 1000 and their product.
   One `gcd` of `X` against that primorial tells us which
   small primes divide `X` at all; only those are divided
   out, each contributing its geometric-series factor.
   Smooth numbers finish here, in a single gcd.
2. The remaining cofactor has no prime factor below 1000.
   If it is below `1000^2` it must be prime. Otherwise a
   deterministic Miller-Rabin test with the first twelve
   prime bases decides primality exactly for every integer
   in range (that base set is exact far beyond `2^62`), so
   strong pseudoprimes and Carmichael numbers are still
   recognised as composite.
3. A composite cofactor is split with Pollard's rho in
   Brent's form: the polynomial iterates in blocks and one
   `gcd` is taken per block of up to 128 steps, which is
   where most of the speed comes from in Python. Perfect
   squares are caught with `isqrt` before rho runs. The
   rho constants are fixed (1, then 2, and so on), never
   random, so two runs produce identical bytes.
4. Prime factors are tallied with their multiplicities,
   each contributes `(p^(e+1) - 1) / (p - 1)`, and the
   product is sigma. Results are cached by value, so a
   repeated `X` costs a dict lookup.

## Verification

All four public examples from the bounty kit reproduce
byte-for-byte, including the corrected brief example
`1000000016000000063 -> 1000000018000000080`. Extra local
checks covered a product of two primes near `2^31`, the
strong pseudoprime `3825123056546413051`, Carmichael
numbers 561 and 41041, `2^62 - 1`, a squared prime near
`10^9`, and duplicated inputs; the whole hard set ran in
about a tenth of a second including startup, well inside
the 0.75 second per-test cap.

## Authorship

The entry program was written by Gemini Neon
(`gemini-4-neon`, high reasoning effort) for this bounty.
This README and the header comment in `main.py` document
the approach and the checks that were run before
submitting.
