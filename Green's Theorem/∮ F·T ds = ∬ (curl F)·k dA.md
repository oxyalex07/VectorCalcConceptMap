---
aliases:
  - "Green's Theorem (Curl Form)"
builds-on:
  - "[[Curl]]"
implies: []
equivalent:
  - "[[Green's Theorem]]"
analogous: []
---
$$\oint_C \mathbf{F}\cdot\mathbf{T}\,ds = \iint_D (\operatorname{curl}\mathbf{F})\cdot\mathbf{k}\,dA$$

**What it is:** Green's theorem in vector (tangential) form: the circulation of $\mathbf{F}$ around $C$ equals the integral of the $\mathbf{k}$-component of $\operatorname{curl}\mathbf{F}$ over $D$.

**Why:** $\mathbf{F}\cdot\mathbf{T}\,ds = \mathbf{F}\cdot d\mathbf{r} = P\,dx + Q\,dy$, and for $\mathbf{F} = \langle P, Q, 0\rangle$, $(\operatorname{curl}\mathbf{F})\cdot\mathbf{k} = \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}$, so this is Green's theorem rewritten.

**Intuition:** The total circulation around the boundary equals the sum of all the tiny spinning inside $D$. This is the 2D preview of Stokes' theorem.
