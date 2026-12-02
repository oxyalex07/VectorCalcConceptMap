---
aliases:
  - "curl F = 0 ⇒ F conservative"
builds-on:
  - "[[Curl]]"
implies:
  - "[[Conservative Vector Fields]]"
equivalent: []
analogous:
  - "[[Test For Conservative Fields]]"
---
$$\operatorname{curl}\mathbf{F} = \mathbf{0} \ \Longrightarrow\ \mathbf{F} = \nabla f$$

**What it is:** If $\mathbf{F}$ is defined on all of $\mathbb{R}^3$ (or a simply connected region) with continuous partial derivatives and $\operatorname{curl}\mathbf{F} = \mathbf{0}$, then $\mathbf{F}$ is a conservative vector field.

**Conditions:** The components of $\mathbf{F}$ have continuous partial derivatives on all of $\mathbb{R}^3$ or on a simply connected region (no holes).

**Why:** The other direction always holds: $\operatorname{curl}(\nabla f) = \mathbf{0}$, because the mixed partials cancel by Clairaut's theorem. This theorem says the reverse is also true when there are no holes (it is proved using Stokes' theorem).

**Intuition:** No swirl anywhere means $\mathbf{F}$ is a gradient. It is the 3D version of the $P_y = Q_x$ test: for $\mathbf{F} = \langle P, Q, 0\rangle$, the $\mathbf{k}$-component of $\operatorname{curl}\mathbf{F}$ is $Q_x - P_y$.
