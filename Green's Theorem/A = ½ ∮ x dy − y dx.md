---
aliases:
  - "Area with Green's Theorem"
builds-on:
  - "[[Green's Theorem]]"
implies: []
equivalent: []
analogous: []
---
$$A = \oint_C x\,dy = -\oint_C y\,dx = \frac{1}{2}\oint_C x\,dy - y\,dx$$

**What it is:** The area of $D$ found with Green's theorem, by choosing $P$ and $Q$ so that $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 1$; the double integral then becomes $\iint_D 1\,dA$, which is the area.

**Why:** Choosing $P = -\tfrac{y}{2}$, $Q = \tfrac{x}{2}$ (or $P = 0$, $Q = x$, or $P = -y$, $Q = 0$) gives $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 1$.

**Intuition:** Tracing the boundary is enough to measure the area inside, which is how a planimeter works. Example: for the ellipse $x = a\cos t$, $y = b\sin t$, $\frac{1}{2}\int_0^{2\pi} (ab\cos^2 t + ab\sin^2 t)\,dt = \pi ab$.
