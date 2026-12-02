---
aliases:
  - "curl F"
  - "∇×F"
builds-on:
  - "[[Partial Derivatives]]"
implies: []
equivalent: []
analogous: []
---
$$\operatorname{curl}\mathbf{F} = \nabla\times\mathbf{F} = \left\langle \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z},\ \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x},\ \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right\rangle$$

**What it is:** A vector field that measures how $\mathbf{F}$ rotates around each point: its direction is the axis of rotation and its length is how strongly it rotates.

**Why:** The formula is the cross product $\nabla\times\mathbf{F}$, expanded as a $3\times3$ determinant with $\mathbf{i}, \mathbf{j}, \mathbf{k}$ in the first row, the partial derivatives in the second, and $P, Q, R$ in the third.

**Intuition:** A paddle wheel placed in the flow spins fastest when its axle lines up with $\operatorname{curl}\mathbf{F}$. Example: $\mathbf{F} = \langle -y, x, 0\rangle$ rotates around the $z$-axis and has $\operatorname{curl}\mathbf{F} = \langle 0, 0, 2\rangle$.
