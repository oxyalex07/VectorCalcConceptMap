---
aliases: []
builds-on: []
implies: []
equivalent: []
analogous:
  - "[[Parametric Equations]]"
---
$$\mathbf{r}(u,v) = \langle x(u,v),\ y(u,v),\ z(u,v) \rangle, \qquad (u,v) \in D$$

**What it is:** A way of describing a surface by giving $x$, $y$, and $z$ as functions of two parameters $u$ and $v$.

**Why:** Many surfaces (spheres, cylinders, tori) are not graphs $z = f(x,y)$. Two parameters can describe them, just as one parameter describes any curve.

**Intuition:** $\mathbf{r}$ bends a flat region $D$ of the $uv$-plane into a surface in space. Holding $v$ fixed and varying $u$ traces a grid curve; $\mathbf{r}_u$ and $\mathbf{r}_v$ are tangent to the surface, and $\mathbf{r}_u\times\mathbf{r}_v$ is normal to it. Example: the sphere of radius $a$ is $\mathbf{r}(\phi,\theta) = \langle a\sin\phi\cos\theta,\ a\sin\phi\sin\theta,\ a\cos\phi\rangle$.
