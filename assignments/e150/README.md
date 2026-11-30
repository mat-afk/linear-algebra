# E150 — The normal-equation solution to least squares

## Problem

Given $A\in\mathbb{R}^{m\times n}$ with linearly independent columns and $\mathbf{b}\in\mathbb{R}^m$, prove that

$$
\widehat{\mathbf{x}}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}
$$

solves the least-squares problem

$$
\|A\widehat{\mathbf{x}}-\mathbf{b}\|
=\min_{\mathbf{x}\in\mathbb{R}^n}\|A\mathbf{x}-\mathbf{b}\|.
$$

## Solution

Let $V=\operatorname{Col}A$. The closest point to $\mathbf{b}$ in $V$ is its orthogonal projection $\mathbf{b}^{\parallel V}$, so it suffices to find $\widehat{\mathbf{x}}$ satisfying $A\widehat{\mathbf{x}}=\mathbf{b}^{\parallel V}$. Equivalently, the residual $\mathbf{b}-A\widehat{\mathbf{x}}$ must be orthogonal to every column of $A$.

Writing all these orthogonality conditions simultaneously gives

$$
A^{\mathsf T}(\mathbf{b}-A\widehat{\mathbf{x}})=\mathbf{0}
\quad\Longleftrightarrow\quad
A^{\mathsf T}A\widehat{\mathbf{x}}=A^{\mathsf T}\mathbf{b}.
$$

These are the **normal equations**. By E148, independence of the columns of $A$ makes $A^{\mathsf T}A$ invertible. Solving the system therefore yields

$$
\widehat{\mathbf{x}}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b},
$$

and the residual is orthogonal to $\operatorname{Col}A$, which certifies the minimum distance.

## Files

- [main.tex](main.tex): complete normal-equation derivation.
- [main.pdf](main.pdf): compiled solution report.
