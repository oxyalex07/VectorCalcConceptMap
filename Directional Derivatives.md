---
aliases: []
builds-on: []
implies:
  - "[[Partial Derivatives]]"
equivalent: []
analogous: []
---
$$D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u}$$

**What it is:** The rate of change of $f$ in the direction of a unit vector $\mathbf{u}$.

**Why:** A small step $h$ in direction $\mathbf{u} = \langle u_1, u_2\rangle$ changes $x$ by $hu_1$ and $y$ by $hu_2$, so by the chain rule $f$ changes by about $h(f_x u_1 + f_y u_2) = h\,\nabla f\cdot\mathbf{u}$. $\mathbf{u}$ must be a unit vector.

**Intuition:** Standing on a hillside facing direction $\mathbf{u}$, it is how steep the ground is in front of you. The partial derivatives are the special cases $\mathbf{u} = \mathbf{i}$ ($f_x$) and $\mathbf{u} = \mathbf{j}$ ($f_y$).
