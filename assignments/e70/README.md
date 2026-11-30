# E70 — Equivalent characterizations of a basis

## Problem

Let $V$ be a vector space and $S\subseteq V$. Prove that the following statements are equivalent:

1. $S$ is a basis of $V$;
2. $S$ is a **minimal spanning set** of $V$;
3. $S$ is a **maximal linearly independent set** in $V$; and
4. $S$ spans $V$ and every vector has a **unique representation** as a linear combination of elements of $S$.

## Solution

The report proves a cycle of implications $(1)\Rightarrow(2)\Rightarrow(3)\Rightarrow(4)\Rightarrow(1)$:

- **Basis $\Rightarrow$ minimal spanning set:** if a proper subset still spanned $V$, any omitted basis vector would be a combination of other basis vectors, contradicting independence.
- **Minimal spanning $\Rightarrow$ maximal independent:** dependence would make one vector redundant, contradicting minimality. Adding any new vector creates dependence because $S$ already spans $V$.
- **Maximal independent $\Rightarrow$ unique representation:** maximality forces $S$ to span $V$; subtracting two representations and applying independence proves that their coefficients coincide.
- **Unique representation $\Rightarrow$ basis:** spanning is assumed, and a nontrivial zero combination would provide a second representation of the zero vector, forcing independence.

Closing this implication cycle establishes all pairwise equivalences.

## Files

- [main.tex](main.tex): detailed proof of each implication.
- [main.pdf](main.pdf): compiled solution report.
