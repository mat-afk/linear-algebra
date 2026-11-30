# E66 — Field-dependent independence of cycle vectors

## Problem

Fix $n\geq3$ and consider the edge-incidence vectors of an $n$-cycle:

$$
\mathbf{f}_i=\mathbf{1}_{\{i,i+1\}}\quad(1\leq i<n),
\qquad
\mathbf{f}_n=\mathbf{1}_{\{1,n\}}.
$$

Prove that these vectors are:

1. linearly dependent over $\mathrm{GF}(2)$ for every $n$;
2. linearly dependent over $\mathbb{R}$ when $n$ is even; and
3. linearly independent over $\mathbb{R}$ when $n$ is odd.

## Solution

Over $\mathrm{GF}(2)$, the sum of all $\mathbf{f}_i$ is zero because every vertex occurs in exactly two of the indicated edges. This is a nontrivial zero combination, proving dependence for every $n$.

Over $\mathbb{R}$, a zero combination requires consecutive coefficients to be negatives of one another. For even $n$, alternating coefficients $1,-1,\ldots,1,-1$ are consistent around the cycle and give a nontrivial zero combination.

For odd $n$, the report constructs a sign matrix $B_n$ such that

$$
B_nA_n=2I_n,
$$

where $A_n=[\mathbf{f}_1\mid\cdots\mid\mathbf{f}_n]$. If $A_n\boldsymbol{\alpha}=\mathbf{0}$, multiplication by $B_n$ yields $2\boldsymbol{\alpha}=\mathbf{0}$, so every coefficient is zero. Thus the vectors are independent in the odd real case.

## Files

- [main.tex](main.tex): complete coefficient and matrix arguments.
- [main.pdf](main.pdf): compiled solution report.
