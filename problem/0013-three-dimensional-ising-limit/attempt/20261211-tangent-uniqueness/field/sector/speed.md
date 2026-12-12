# 临界角调单位的速度由两个实量确定

用[双曲线稿 (1)–(3)](../wedge/hyperbola.md)、[单位单调稿](../wedge/monotone.md)的删图展开及[同向稿 (3)](../wedge/endpoint.md)。以下有限图推导亦适用于任意非负线性组合的站磁化及题定原格、实际切线的远端磁荷。令
$$
 \begin{aligned}
       z&=e^{\mathrm i\pi/6} f_++e^{-\mathrm i\pi/6} f_-,
          \qquad f=f_++f_-,\qquad f_\pm\ge0,\qquad g=f/\sqrt2,\\
       H(z)&=Q(z)-DQ(z)[z],\quad T=Q+H/2,\quad H_5=T-DT[g]
                      \quad\text{在实点 }g\text{ 处},\\
       B(g)&=-D^2Q(g)[f_+,f_-].
 \end{aligned}
$$
则存在绝对常数 $c,C>0$ 使
$$
      \boxed{\qquad
       c\big[H_5(g)+B(g)\big]\le\Re H(z)
                       \le C\big[H_5(g)+B(g)\big].
             \qquad}                                                \tag{1}
$$
式 (1) 的两个实量都非负。两份标签相同处也可按质量分配，不要求支撑互斥。特别是单色时不付三次项，角度略向实轴收回时该项由混合标签自动恢复。

## 实图上的第三个标记

先取标签不重叠。用 $i,j,k$ 表三个场坐标，$\epsilon_i=\pm1$ 表标签。按单位单调稿，
$$
           -D^2_{ij}Q(x)=\sum_k x_k W_{ijk}(x),                     \tag{2}
$$
其中 $W$ 是非负权积分的有限乘积，乘积因子形如 $\exp(-cA_{G,D}(\rho x))$，$c>0$、$0\le\rho\le1$。可以对 $i,j$ 平均两种表示令 $W_{ijk}=W_{jik}$。每项在实非负源上非负且逐坐标非增。记 $\widehat W_{ijk}(t)=W_{ijk}(\sqrt t f)$，$S_i(t)=\partial_i Q(\sqrt t f)$，$S=\sum_i f_i S_i$，于是
$$
  -S_i'(t)=\tfrac12\sum_{jk} f_j f_k\widehat W_{ijk}(t),\qquad
  S''(t)=\frac1{4\sqrt t}
          \sum_{ijk\ell} f_i f_j f_k f_\ell(-\partial_\ell W_{ijk})(\sqrt t f).
$$
取 $b=1/2$，记
$$
    U_{ab}=\tfrac12\sum_{ijk} f_i f_j f_k W_{ijk}(g)
                 \mathbf1_{\epsilon_a\ne\epsilon_b},
        \qquad a,b\text{ 在下标中取 }i,j,k .
$$
下标中的 $b$ 仅为槽名。由 (2)，$U_{ij}=B(g)/\sqrt b$。用 $D^3Q$ 对称，对 (2) 微分得
$$
 W_{ijk}(g)-W_{ikj}(g)
           =\sum_\ell g_\ell
                       [\partial_jW_{ik\ell}-\partial_kW_{ij\ell}](g).
$$
对右侧取绝对值、乘 $f_i f_j f_k/2$ 并求和至多 $4b S''(b)$，因而
$$
           U_{ik}\le U_{ij}+4b S''(b),\qquad
           U_{jk}\le U_{ij}+U_{ik}.                                \tag{3}
$$
这里没有把 (2) 的最后一标未经误差地交换到第一标。

## 一条平方根路径

记 $Y=\sqrt3/2$，$0\le y\le Y$，$\zeta_i(y)=\sqrt{b+\mathrm i\epsilon_i y}=R(y)+\mathrm i\epsilon_i V(y)$，平方根在右半平面。令 $z(y)_i=\zeta_i(y) f_i$，$G_i(y)=\partial_i Q(z(y))$。由 (2) 有
$$
   G_i'(y)=\tfrac12\sum_{jk} f_j f_k
        (-\mathrm i\epsilon_j\zeta_k/\zeta_j)\,W_{ijk}(z(y)).
$$
按[双曲线稿](../wedge/hyperbola.md)，
$$
  |G_i(y)|\le S_i(b),\quad |G_i'(y)|\le-S_i'(b),\quad
    |W_{ijk}(z(y))-W_{ijk}(g)|\le y(-\widehat W_{ijk}'(b)).
$$
最后一步对各删图对数求导。实参考场为 $\sqrt b f$，差磁化上盖的乘数 $|\zeta|/\sqrt b$ 正好抵消 $|\zeta'|=1/(2|\zeta|)$ 的分母，乘积中的其余因子由实轴值支配。置 $G_i^0{}'(y)$ 为上式把 $W$ 换为 $W(g)$ 后的读数，误差至多 $y S_i''(b)$。有
$$
       \Re G_i^0{}'\le0,\qquad
       -\epsilon_i\Im G_i^0{}'
           \le -S_i'(b) - \tfrac12 \sum_{jk}
                  f_j f_k W_{ijk}(g)\mathbf1_{\epsilon_i\ne\epsilon_j}.
$$
因 $\zeta_k/\zeta_j$ 的实部在 $[0,1]$，而 $-\mathrm i\epsilon_j\zeta_k/\zeta_j$ 实部非正。

用 $-\epsilon_i\Im G_i'\le-S_i'(b)$ 与上述带交叉项的上盖按 $1-\delta,\delta$ 作凸组合，$\delta=1/32$。对实部用
$R=\sqrt b+(R-\sqrt b)$，第一份在积分后非正，因为 $\Re(G_i(Y)-G_i(0))\le0$。故
$$
 \begin{aligned}
  J&=\int_0^Y\sum_i f_i\Re(\zeta_i G_i')\,dy\\
   &\le L\big[-S'(b)-\delta U_{ij}\big]
                       +(I+\delta Y^2/4) S''(b),\\
  L&=\int_0^Y V\,dy=2b^{3/2}/3,\qquad
  I=\int_0^Y y(R-\sqrt b)\,dy
            =\sqrt3/5-4b^{5/2}/15-3/(8\sqrt2).
 \end{aligned}                                                       \tag{4}
$$
这里用了 $0\le V\le1/2$。反向直接用 $G_i^0{}'$ 替换 $G_i'$。若三标同色，$\Re[\zeta_i(-\mathrm i\epsilon_j \zeta_k/\zeta_j)]=V$，其余情形离 $V$ 至多二。由 (3)，
$$
           |J+ L S'(b)|\le C\big[U_{ij}+ S''(b)\big].               \tag{5}
$$

## 回到实谱

沿路径对 $H$ 求导，两个一阶项抵消，得到 $\Re H(z)=H(g)-J$。用 $Q(rf)=\int r/(1+xr^2)\,d\mu_f$，有
$$
  H(g)+ L S'(b)=\tfrac23 H_5(g)
         =\tfrac83 b^{5/2}\int\frac{x^2}{(1+bx)^3}\,d\mu_f,\qquad
  0\le S''(b)\le10\int\frac{x^2}{(1+bx)^3}\,d\mu_f.
$$
由于 $I+\delta Y^2/4<4 b^{5/2}/15$，(4) 给 (1) 下盖，(5) 给上盖。两色共站先用[双路径稿末节](../wedge/unit.md#同站与极限)的大键拆站法。固定格上有限支撑及切线的有界紧支体窗以两种源各自取格胞积分，按[临界角稿的传递](edge.md#实际切线)及有限维实轴、复轴的固定阶导数收敛，即得全部结论。

特别，若 $a>1$，
$$
          \Re[Q(z)-a^{-1}Q(az)]
          \asymp \int_1^a
              \big[H_5(tg)-D^2Q(tg)[t f_+,t f_-]\big]\frac{dt}{t^2}.
$$
绝对常数也对 $a$ 统一。这里仅处理同一场调单位，两个场的最佳相对单位由另一项比较决定。
