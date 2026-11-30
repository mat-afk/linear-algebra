# E59 — Cycle, cocycle, and cut spaces of graphs

## Problem

For a graph $G=(V,E)$, identify edge subsets with their characteristic vectors in $\mathrm{GF}(2)^E$ and define the cocycle space by

$$
\mathcal{C}^{\perp}=\{B\subseteq E:\mathbf{1}_B^{\mathsf T}\mathbf{1}_C=0
\text{ for every cycle }C\}.
$$

The assignment asks to prove that:

1. $\mathcal{C}^{\perp}$ is a vector subspace;
2. every vertex cut $B_U=\{e\in E:e\text{ joins }U\text{ to }V\setminus U\}$ is a cocycle;
3. $B_U\mathbin{\triangle}B_W=B_{U\mathbin{\triangle}W}$;
4. the collection $\mathcal{B}=\{B_U:U\subseteq V\}$ is a subspace of $\mathcal{C}^{\perp}$; and
5. a connected graph contains a linearly independent set of $|V|-1$ cuts.

## Solution

Bilinearity over $\mathrm{GF}(2)$ gives closure of $\mathcal{C}^{\perp}$ under addition and scalar multiplication. A cycle crosses any vertex cut an even number of times, so its parity intersection with $B_U$ is zero; hence every cut is a cocycle.

Since addition of characteristic vectors corresponds to symmetric difference, endpoint calculations prove $B_U\mathbin{\triangle}B_W=B_{U\mathbin{\triangle}W}$. This identity makes $\mathcal{B}$ closed under binary addition, while the empty cut and the two possible scalars handle the remaining subspace conditions.

Finally, removing an edge from a spanning tree defines a fundamental cut. These $|V|-1$ cuts are independent because each contains its corresponding tree edge, which appears in none of the other fundamental cuts.

## Files

- [main.tex](main.tex): detailed proofs of all five parts.
- [main.pdf](main.pdf): compiled solution report.
