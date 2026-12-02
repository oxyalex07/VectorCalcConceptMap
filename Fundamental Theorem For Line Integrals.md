---
aliases: []
builds-on:
  - "[[Line Integrals]]"
  - "[[Conservative Vector Fields]]"
  - "[[Gradients]]"
implies: []
equivalent: []
analogous: []
---
$$\int_C \nabla f\cdot d\mathbf{r} = f(\mathbf{r}(b)) - f(\mathbf{r}(a))$$

**What it is:** The line integral of a gradient field equals the change in $f$ between the curve's endpoints.

**Conditions:** $C$ is a smooth (or piecewise-smooth) curve from $\mathbf{r}(a)$ to $\mathbf{r}(b)$, and $\nabla f$ is continuous on $C$.

**Why:** By the chain rule, $\frac{d}{dt} f(\mathbf{r}(t)) = \nabla f(\mathbf{r}(t))\cdot\mathbf{r}'(t)$, so the integral is $\int_a^b \frac{d}{dt} f(\mathbf{r}(t))\,dt$, and the ordinary Fundamental Theorem of Calculus finishes it.

**Intuition:** Like the change in elevation on a hike: only where you start and finish matters, not which trail you took. It is the line-integral version of $\int_a^b F'(x)\,dx = F(b) - F(a)$.
