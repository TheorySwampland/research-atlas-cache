# Why uniform cooling and a product bound do not close B

**Status:** A failed estimate recorded for the bulk-response route. The obstruction is exact and specific to a pressure bootstrap that discards the change in the connected two-spin function. It does not rule out a thermal route that retains that change.

Let \(d=3\), \(p_\beta\) the infinite-volume pressure per site, \(h>0\) the dimensionless uniform field, and \(\chi(\beta)\) the zero-field susceptibility below \(\beta_c\). Fix \(\beta_0<\beta_c\). GHS at the initial temperature gives \(\Delta p_{\beta_0}(h)\le h^2\chi(\beta_0)/2\). At an intermediate temperature \(\beta\le\beta_c\), Griffiths and GHS give, for any nearest neighbors,
\[
 0\le \langle\sigma_x\sigma_y\rangle_{\beta,h}
       -\langle\sigma_x\sigma_y\rangle_{\beta,0}
 \le m_\beta(h)^2 .
\]
The upper bound drops the nonnegative difference between zero-field and positive-field connected correlations. Integrating over the \(d\) bonds per site and using monotonically increasing magnetization yields
\[
 \Delta p_\beta(h)\le h^2\chi(\beta_0)/2
                          +d(\beta-\beta_0)m_\beta(h)^2 .
\]
All temperatures here are homogeneous. The pressure increments and the field inequalities can equivalently be obtained in periodic finite volume before taking the thermodynamic limit.

A tempting bootstrap uses \(\Delta p_\beta(h)\ge c h m_\beta(h)\) with \(c=1/2\) by GHS. It would start from \(m_{\beta_0}(h)/h\le\chi(\beta_0)\), then use continuity in \(\beta\) at fixed \(h>0\) to keep \(m_\beta(h)/h\) in the small component allowed by the quadratic inequality. The needed gap between the two roots at the critical temperature requires
\[
 c^2>2d(\beta_c-\beta_0)\chi(\beta_0).
\]

## The required quadratic gap is impossible

In the subcritical zero-field state the Lebowitz four-spin inequality, applied to \(\partial_\beta G_\beta(0,z)\), bounds this derivative by
\[
 \sum_{\{x,y\}\text{ edge}}
       [G_\beta(0,x)G_\beta(z,y)+G_\beta(0,y)G_\beta(z,x)].
\]
Summing in \(z\), then using translation invariance and \(2d\) neighbors at each endpoint, gives \(\chi'(\beta)\le 2d\,\chi(\beta)^2\). The finite-volume inequality can be passed in integrated form on compact subcritical temperature intervals by exponential decay or bounded susceptibility and then differentiated there. Integrating the reciprocal bound up to \(\chi(\beta_c^-)=\infty\) gives
\[
 2d(\beta_c-\beta_0)\chi(\beta_0)\ge1.
\]
Thus no uniform cooling scale makes the discriminant strictly positive, even if the pressure lower factor could be improved all the way to \(c=1\). Making the matching field smaller does not help: it canceled from the discriminant. Nor does a better choice of \(\beta_0(R)\), since the obstruction holds separately at every \(\beta_0<\beta_c\).

This is the same physical loss exposed by the seam identity, but here it can be shown to preclude the entire bootstrap. To proceed with pressure comparison, retain the decrease in the connected pair function or use nonuniform geometry that improves the integrated field shift relative to the bulk magnetization product. A sharper bare estimate for \(\chi(\beta_0)\) alone cannot repair this argument.
