# 变温、磁场均不改变点二点的短距主项

用[分离点型 (2)](point.md)、[近距有限差 (2)–(3)](excess.md)。实参数在任意紧集内，零场降温取正相。记 $r=|z|_\infty\le1$，$G_X(z)$ 为临界磁二点，$\mathcal K$ 中磁项为 $C(z)$。存在 $\xi>0$ 使
$$
    \boxed{\qquad
        \frac{E(z)}{K_X(z)}=1+O(r^{1+\xi}),\qquad
        \frac{C(z)}{G_X(z)}=1+O(r^{1+\xi}).
                 \qquad}
 \tag{1}
$$
这两个余项在同一列内成立，允许不同 $\xi$ 取共同较小者。只用去心二点，临界整体方差可以发散。

在格上暂把 $r$ 改用为格点距离，$u=r/R$，$1\ll r\le cR$。写 $\lambda=2\alpha+\gamma>1$。按[有限差 (3)](excess.md)的逐对上盖，两键协方差之差除以 $p_r^2$ 至多
$$
     C\left[\frac{p_R}{p_r}+\frac{r^3 p_r}{R^3 p_R}
         +\sum_{r\le l\le C R}
                    (l/R)^3 \frac{p_l}{p_R}\frac{p_l}{p_r}\right]
     \le C'\left[u^\lambda+u^{3-d}+
           \sum_{r\le l\le C R}(l/R)^{3-d}(r/l)^\lambda\right].
$$
二幂和至多 $C(1+|\log u|)u^{\min(\lambda,3-d)}$。两端指数都严格大于一。临界两键协方差与 $p_r^2$ 可比，故得首式。

对磁点先看未截断二点。撤去半宽 $cR$ 盒内的磁场。活动点距内两点最近格距为 $v\le C r$ 时两磁点与活动点的三点矩及相应乘积至多 $C g_v^2 g_r$，按分开小盒投影。半径 $l\gg r$ 处的单点对两磁点乘积的协方差，可先将磁对在各点的小盒投影，再按[有场偶振荡](strip.md)估计时要注意，带场投影本身未必是偶函数。以下给出这一细节。

在两点周围取半径 $c r$ 的互离小盒，各条件均值与撤去该小盒内场后的奇函数相差至多 $C g_r\omega_r$，由小盒行和。乘积与偶函数相差至多 $C q_r\omega_r$，原偶函数范数至多 $C q_r$。故在尺度 $l$ 上的振荡至多
$$
                 C q_r (p_l/p_r+\omega_r)\le C' q_r p_l/p_r
$$
因 $3-\beta>d$ 且 $l\le R$。远处磁导数至多 $C q_r(p_l/p_r)g_l$。于是撤场费用除以 $q_r$ 至多 $C(\omega_r+p_R/p_r)$，用 $3-d-\beta>0$。在 $cR$ 盒中将内半盒温度移回临界时，近端导数用 $C g_v p_v g_r$，远端用 $C q_r(p_l/p_r)p_l$。积分除以 $q_r$ 后分别是 $C r^3p_r/(R^3p_R)$ 和首式同一二幂和。移回临界后外壁的影响至多 $C q_r p_R/p_r$，同样用偶振荡。减去两磁化乘积的费用至多 $C q_R/q_r\le C u^{2\alpha}$，$2\alpha>1$。这证明格上两式，再由[点型极限](point.md)即得 (1)。

## 高动量热响应

以下另取同一条满足 D 的磁切线，写 $\Delta=\Delta_\epsilon$，$1<\Delta<2$，$p=3-2\Delta$，未必欧氏不变。在 $\mathcal U$ 上取[半轴函数](matrix.md)，记
$$
             d_*=\int_{\mathbb R^2}K_X(1,x)\,d^2x>0 .
$$
由齐次性及 (1)，
$$
                 L_{11}(v)\sim d_* v^{2-2\Delta}
                                       \quad(v\downarrow0).
 \tag{2}
$$
近于固定半径的部分换元后用 $\Delta>1$ 作尾上盖，远部有界。下面以 $k=\sqrt u>0$ 表轴向动量，$b$ 为[壳系数](anomaly.md)。有
$$
 \boxed{\quad
 \begin{array}{ll}
  p>0:&
  \displaystyle
   \partial_\kappa^2\widehat\Pi-\mathcal D_{11}(k^2)
        \sim 2d_* \Gamma(p)\cos(\pi p/2)\,k^{-p},\\[2mm]
  p<0:&
  \displaystyle
   \mathcal D_{11}(k^2)=
        2d_* k^{-p}\int_0^\infty (1-\cos v)v^{p-1}\,dv
              +\partial_\kappa^2\widehat\Pi+o(1).
 \end{array}
 \quad}
 \tag{3}
$$
两行都用同一真实扣除约定。

$p>0$ 时左边是 $2\int_0^\infty \cos(kv)L_{11}(v)\,dv$。由[正谱 (1)](matrix.md)，$L_{11}$ 单调。$v\ge A/k$ 积分至多 $C L_{11}(A/k)/k$，乘 $k^p$ 后上极限至多 $C A^{p-1}$。其余用 (2)，再令 $A\to\infty$，得到余弦积分，常数可由增加 $e^{-\delta v}$ 后送 $\delta$ 至零算得。$p<0$ 时单位立方外的临界核可积，积分为 $-b/p$。把[高动量差 (5)](matrix.md)中所减临界项扩至全空间，Riemann–Lebesgue 给常数变化 $b/p$，即 $\partial_\kappa^2\widehat\Pi$ 的改动。扩至全空间的积分先沿横向，给出第二行。

$p=0$ 时，$b=2d_*$。用面 $z_1>0$ 上的比值坐标 $z=(v,vx)$，立方截止为 $0<v\le r(x)=1/\max(1,|x|_\infty)$。于是
$$
 \mathcal D_{11}(k^2)-b\log k
      \ \longrightarrow\
       \partial_\kappa^2\Pi_X
       +2\int_{\mathbb R^2} K_X(1,x)
                             (\gamma_{\rm E}+\log r(x))\,d^2x .
 \tag{4}
$$
确实对 $v$ 积分得到 $\int_0^{k r(x)}(1-\cos y)\,dy/y$，其与 $\log k$ 的差由 $C+|\log r(x)|$ 上盖，极限是欧拉常数加 $\log r(x)$。$K_X(1,x)$ 乘该权可积。沿一单位比的对数壳同法给 $b=2d_*$。所有式子只用同一切线的尺度不变性。尚未从高动量极限推出这样的不变性。
