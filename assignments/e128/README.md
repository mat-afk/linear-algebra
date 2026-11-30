# E128 — Orthogonal projection onto a line

## Problem

Let $\mathbf{u}\in\mathbb{R}^n$ be a unit vector and let $r_{\mathbf{u}}=\operatorname{Span}\{\mathbf{u}\}$. For $\mathbf{v}\in\mathbb{R}^n$, prove that there is a unique point $\mathbf{p}^*\in r_{\mathbf{u}}$ minimizing the Euclidean distance to $\mathbf{v}$. Using $\mathbf{q}=M\mathbf{v}$, where $M=\mathbf{u}\mathbf{u}^{\mathsf T}$, the assignment also asks to show that:

- $\mathbf{q}$ belongs to the line and is the required minimizer;
- the projection map $\pi(\mathbf{v})=\mathbf{p}^*$ is linear; and
- projecting a point already on the line leaves it unchanged.

## Solution

Associativity gives

$$
\mathbf{q}=(\mathbf{u}\mathbf{u}^{\mathsf T})\mathbf{v}
=\mathbf{u}(\mathbf{u}^{\mathsf T}\mathbf{v}),
$$

so $\mathbf{q}=\beta\mathbf{u}\in r_{\mathbf{u}}$ with $\beta=\mathbf{u}^{\mathsf T}\mathbf{v}$.

Write any competing point as $\mathbf{p}=\alpha\mathbf{u}$. Expanding the squared distances and using $\mathbf{u}^{\mathsf T}\mathbf{u}=1$ yields

$$
d(\mathbf{p},\mathbf{v})^2-d(\mathbf{q},\mathbf{v})^2=(\alpha-\beta)^2\geq0.
$$

Equality holds exactly when $\alpha=\beta$, so $\mathbf{q}$ is the unique closest point. Hence $\pi(\mathbf{v})=M\mathbf{v}$, which is linear by matrix distributivity and homogeneity. Finally, for $\mathbf{x}=\alpha\mathbf{u}$ on the line,

$$
\pi(\mathbf{x})=\alpha\mathbf{u}(\mathbf{u}^{\mathsf T}\mathbf{u})
=\alpha\mathbf{u}=\mathbf{x}.
$$

## Files

- [main.tex](main.tex): complete distance and linearity proofs.
- [main.pdf](main.pdf): compiled solution report.
