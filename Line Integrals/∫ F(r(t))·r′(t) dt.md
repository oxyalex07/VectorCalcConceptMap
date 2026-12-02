---
aliases:
  - Line Integral (Vector Form)
builds-on: []
implies: []
equivalent:
  - "[[Line Integrals]]"
analogous: []
---
$$\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt$$

**What it is:** The parametric form of a line integral, written as an ordinary integral in $t$; this is the form used to compute it.

**Why:** Along the curve, $d\mathbf{r} = \mathbf{r}'(t)\,dt$, so substituting turns the integral over $C$ into an ordinary integral from $t = a$ to $t = b$.

**Intuition:** At each time $t$, $\mathbf{F}(\mathbf{r}(t))$ is the field where the particle is and $\mathbf{r}'(t)$ is its velocity; their dot product is the rate the field does work. Any parametrization tracing $C$ in the same direction gives the same answer.
