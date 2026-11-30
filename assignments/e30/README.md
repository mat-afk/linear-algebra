# E30 — Solvability of Lights Out over GF(2)

## Problem

Determine whether every initial configuration of an $n\times n$ **Lights Out** board can be solved, investigating $n=2,3,4$. Pressing a button toggles its own light and its orthogonal neighbors; board states and button presses are represented over $\mathrm{GF}(2)$.

## Solution

Each button is encoded as a binary vector with ones at the cells it toggles. These vectors become the columns of a matrix $B$, so the reachable configurations are exactly the column space of $B$. Every configuration is solvable precisely when this space contains all $2^{n^2}$ board states.

The implementation uses `GF2_span` to enumerate the span incrementally: starting with the zero vector, each new button vector is added to every vector already found. Comparing the resulting cardinality with $2^{n^2}$ gives:

| Board size | Reachable states | All states | Every configuration solvable? |
| --- | ---: | ---: | --- |
| $2\times2$ | 16 | 16 | Yes |
| $3\times3$ | 512 | 512 | Yes |
| $4\times4$ | 4,096 | 65,536 | No |

Therefore, all initial configurations are solvable for $n=2$ and $n=3$, but not for $n=4$.

## Files

- [main.tex](main.tex) and [main.pdf](main.pdf): full explanation and results.
- [e30.py](../../lib/e30.py): button-vector and column-space computation.
- [e22.py](../../lib/e22.py): exhaustive $\mathrm{GF}(2)$ span construction.
