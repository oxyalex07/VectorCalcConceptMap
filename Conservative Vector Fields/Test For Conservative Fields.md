---
aliases: []
builds-on: []
implies:
  - "[[Conservative Vector Fields]]"
equivalent: []
analogous: []
---
$$\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x} \ \Longrightarrow\ \mathbf{F} = \nabla f$$

**What it is:** A test for whether $\mathbf{F} = \langle P, Q\rangle$ is conservative: if $P_y = Q_x$ on an open, simply connected region, then $\mathbf{F}$ is conservative there.

**Conditions:** $P$ and $Q$ have continuous first partial derivatives on an open, simply connected region $D$ (no holes).

**Why:** If $\mathbf{F} = \nabla f$, then $P = f_x$ and $Q = f_y$, so $P_y = f_{xy} = f_{yx} = Q_x$ (Clairaut's theorem). The test is the converse, which needs the region to have no holes.

**Intuition:** $Q_x - P_y$ measures how much $\mathbf{F}$ swirls; no swirl anywhere means $\mathbf{F}$ is a gradient. Counterexample with a hole: $\mathbf{F} = \frac{\langle -y, x\rangle}{x^2 + y^2}$ passes the test but is not conservative around the origin.
