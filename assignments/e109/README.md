# E109 — A bound for even-intersection set families

## Problem

Let $X$ be finite and let $\mathcal{F}\subseteq\mathcal{P}(X)$ be a family such that $|F\cap F'|$ is even for every $F,F'\in\mathcal{F}$, including $F=F'$. Prove the bound

$$
|\mathcal{F}|\leq 2^{\lfloor |X|/2\rfloor}.
$$

## Solution

Represent each subset by its characteristic vector in $\mathrm{GF}(2)^X$. Under the standard dot product,

$$
\langle\mathbf{1}_A,\mathbf{1}_B\rangle=|A\cap B|\pmod 2,
$$

so the hypothesis says that all characteristic vectors representing $\mathcal{F}$ are pairwise orthogonal.

Let $U$ be their span. Bilinearity extends pairwise orthogonality to every pair of vectors in $U$, including a vector with itself. Consequently, $U\subseteq U^o$, where $U^o$ is the annihilator of $U$. If $d=\dim U$ and $n=|X|$, the Annihilator Dimension Theorem gives $\dim U^o=n-d$. Therefore

$$
d\leq n-d
\quad\Longrightarrow\quad
d\leq\left\lfloor\frac n2\right\rfloor.
$$

A $d$-dimensional vector space over $\mathrm{GF}(2)$ has $2^d$ elements. Since every member of $\mathcal{F}$ corresponds to a distinct vector in $U$,

$$
|\mathcal{F}|\leq |U|=2^d\leq 2^{\lfloor n/2\rfloor},
$$

which is the required bound.

## Files

- [main.tex](main.tex): full inner-product and dimension argument.
- [main.pdf](main.pdf): compiled solution report.
