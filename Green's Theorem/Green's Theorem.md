---
aliases: []
builds-on:
  - "[[Line Integrals]]"
  - "[[∫ P dx + Q dy]]"
  - "[[Partial Derivatives]]"
implies: []
equivalent: []
analogous:
  - "[[Fundamental Theorem For Line Integrals]]"
---
**Definition:** For a positively oriented (counterclockwise), piecewise-smooth, simple closed curve $C$ bounding a region $D$, the line integral around $C$ equals a double integral over $D$ (when $P$ and $Q$ have continuous partial derivatives).
$$\oint_C P\,dx + Q\,dy = \iint_D \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) dA$$

**Intuition:** Cut $D$ into tiny squares. The circulation around each square is about $\left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$. When you add them, every inside edge is traversed twice in opposite directions and cancels, leaving only the outer boundary $C$. Like the Fundamental Theorem for Line Integrals, it trades an integral of a derivative over a region for values on its boundary.

## In this topic
%% Begin Waypoint %%
- [[∮ F·n ds = ∬ div F dA]]
- [[∮ F·T ds = ∬ (curl F)·k dA]]
- [[A = ½ ∮ x dy − y dx]]

%% End Waypoint %%
