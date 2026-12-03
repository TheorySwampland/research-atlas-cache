# Contour for the interval-wall residue

At the physical 6789 wall, the [six-term fiber formula](exterior-interval-residue.md) has three polar terms. The sum admits a positive integral on the real chamber of the fixture, despite two of the selected roots lying outside the physical lifting interval.

Put $u=t_1$, $w=A=D_1$, $A_2=\partial_{t_2}D_1$, and $B=D_2=a w+H s(u,H)$, where $a<0$ and $s$ is affine in $u$. Bars below restrict to $w=H=0$. The effective differential, with the previously fixed common orientation stripped, is
\[
 \omega=\frac{du}{|A_2|\,s(u,0)\,\bar Q\,\bar D_3\,\bar D_4\,\bar D_8\,\bar D_9}.
\]
The $H$ factor comes from the Jacobian at the pair $(1,2)$, from the passive $B$ at $(1,4)$, and from the passive $w=-Hs/a$ at $(2,8)$. At the last pair the Jacobian contributes $|a|$, and $-a/|a|=1$. Thus each $H$-normalized term equals the residue of $\omega$ at the corresponding factor (s,ar D_4,ar D_8), times the sign of that factor's slope. The other three terms have no $H$ pole. This calculation holds in the open fixture chamber, where the slopes are nonzero and the roots are distinct.

At the exact fixture $|A_2|=990$ and the six factors in the above order are
\[
 (1-456u)/165,\quad 1+76u,\quad 2+518u,\quad 3-252u,\quad 51-1479u,\quad 20+6830u.
\]
The three selected roots are exactly those to the right of the physical interval's interior, with negative slopes. The left and right endpoints are $-2/683$ and $1/456$. Closing the contour on the right gives clockwise orientation, and the arc vanishes because $\omega=O(u^{-6})\,du$. For any $u_0$ inside the interval, writing $f_j(u_0+ix)=\alpha_j+i b_jx$ for the six factors, the desired scalar is
\[
 \frac{1}{2\pi |A_2|}\int_{\mathbb R}\frac{dx}{\prod_j (\alpha_j+i b_jx)}.
\]
All $\alpha_j>0$. Each reciprocal is the Fourier transform (negative exponent convention) of the pushforward of (e^{-\alpha_j t}\mathbf 1_{t\ge0}\,dt) under $t\mapsto b_jt$. The integral is their convolution density at zero divided by (|A_2|). There are slopes of both signs, so the positive and negative half-line convolution densities overlap strictly in the integral computing this value. This proves positivity without pretending that roots outside the interval can be discarded.

There is also an exact isolated pinch rule. Suppose a positive-slope factor $p$ and a negative-slope factor $n$ have roots $u_p<u_n$, with $u_n-u_p\to0^+$, and all other roots remain away from the collision point $u_*$. Suppose the slopes and (|A_2|) have nonzero limits and the contour still separates the two groups. Then
\[
 (u_n-u_p)\frac{1}{2\pi i}\int_{u_0-i\infty}^{u_0+i\infty}\omega
 \longrightarrow
 \frac{1}{|A_2|\,|b_p b_n|\;\prod_{j\ne p,n} f_j$u_*$},
\]
where the right-hand side is evaluated at the collision. Indeed, only the selected residue at $u_n$ has a vanishing denominator; there (f_p$u_n$=b_p(u_n-u_p)) and $f'_n=b_n<0$. This gives a local normalization test on the next wall if a target transverse coordinate is related to the root gap. The fixture alone neither verifies that target identification nor normalizes the full boundary form. Multiple collisions are not covered by the isolated-pair rule. In particular, shrinking this particular physical interval can also constrain other factors, and must be checked independently.

The exact replay in [the interval script](../script/check-interval-residue.py) identifies each polar term with its corresponding one-variable residue, and both contour closures reproduce $931852691201/42998533545423456000$.
