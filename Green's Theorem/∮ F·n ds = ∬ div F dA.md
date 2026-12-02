---
aliases:
  - "Green's Theorem (Divergence Form)"
builds-on:
  - "[[Divergence]]"
implies: []
equivalent:
  - "[[Green's Theorem]]"
analogous: []
---
$$\oint_C \mathbf{F}\cdot\mathbf{n}\,ds = \iint_D \operatorname{div}\mathbf{F}\,dA$$

**What it is:** Green's theorem in normal form: the outward flux of $\mathbf{F}$ across $C$ equals the integral of $\operatorname{div}\mathbf{F}$ over $D$ ($\mathbf{n}$ is the outward unit normal to $C$).

**Why:** For counterclockwise $C$, $\mathbf{n}\,ds = \langle dy, -dx\rangle$, so $\oint_C \mathbf{F}\cdot\mathbf{n}\,ds = \oint_C -Q\,dx + P\,dy$. Green's theorem turns this into $\iint_D \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y}\right) dA = \iint_D \operatorname{div}\mathbf{F}\,dA$.

**Intuition:** The net flow out through the fence equals the total of all the sources inside. This is the 2D preview of the Divergence theorem.
