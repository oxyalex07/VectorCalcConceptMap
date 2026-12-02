---
aliases: []
builds-on:
  - "[[Partial Derivatives]]"
implies: []
equivalent: []
analogous: []
---
$$\nabla f = \langle f_x,\ f_y \rangle$$

**What it is:** The vector of partial derivatives of $f$; it points in the direction of steepest increase.

**Why:** Since $D_{\mathbf{u}} f = \nabla f\cdot\mathbf{u} = |\nabla f|\cos\theta$, the rate of change is largest when $\mathbf{u}$ points along $\nabla f$, and that largest rate is $|\nabla f|$. In 3D, $\nabla f = \langle f_x, f_y, f_z\rangle$.

**Intuition:** On a hiking map, $\nabla f$ is an arrow pointing straight uphill. It is always perpendicular to the contour (level) curves, and longer where the slope is steeper.
