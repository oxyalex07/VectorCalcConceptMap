---
aliases:
  - "div F"
  - "∇·F"
builds-on:
  - "[[Partial Derivatives]]"
implies: []
equivalent: []
analogous: []
---
$$\operatorname{div}\mathbf{F} = \nabla\cdot\mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$$

**What it is:** A scalar that measures how much $\mathbf{F}$ spreads out from each point (net outflow per unit volume).

**Why:** The formula is the dot product $\nabla\cdot\mathbf{F}$. Each term, like $\frac{\partial P}{\partial x}$, measures how much more flow leaves one side of a tiny box than enters the opposite side.

**Intuition:** Positive divergence is a source (flow spreading out), negative is a sink. Example: $\mathbf{F} = \langle x, y, z\rangle$ points away from the origin and has $\operatorname{div}\mathbf{F} = 3$. If $\operatorname{div}\mathbf{F} = 0$, $\mathbf{F}$ is called incompressible.
