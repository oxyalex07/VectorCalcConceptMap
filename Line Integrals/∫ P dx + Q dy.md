---
aliases:
  - "Coordinate form for Line Integrals"
builds-on: []
implies: []
equivalent:
  - "[[Line Integrals]]"
analogous: []
---
$$\int_C \mathbf{F}\cdot d\mathbf{r} = \int_C P\,dx + Q\,dy$$

**What it is:** The coordinate form of a line integral, with $\mathbf{F} = \langle P, Q\rangle$ written out in components.

**Why:** With $d\mathbf{r} = \langle dx, dy\rangle$, the dot product is $\mathbf{F}\cdot d\mathbf{r} = P\,dx + Q\,dy$. To compute it, substitute $x = x(t)$, $y = y(t)$, $dx = x'(t)\,dt$, $dy = y'(t)\,dt$.

**Intuition:** $P\,dx$ is the push in the $x$-direction times the step in $x$, and $Q\,dy$ is the same for $y$; the integral totals both along the curve.
