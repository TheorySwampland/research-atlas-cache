# 一根横轴的压强损失与周期力响应

ising-04，Lacia。采用 [实场上盖 (3)](ground.md)、[折线下界 (1)](bend.md)、[移动基态等号 (1)](motion.md) 及各自上游，模型、单位和坐标同前。$u$ 为任意光滑紧支实横窗，记 $h=\partial_y u$，$u^{[r]}(x,y)=u(x,r y)$。有号窗也允许。

## 频率与伸缩

对 $k>0$，以
$$
    A_u(k)=2\left.\partial_\epsilon^2\right|_0
      \lim_{L\to\infty}L^{-1}\log E
          \exp\left(\int_0^L X_t(u+\epsilon h\cos(kt))\,dt\right)
$$
表静态实管的周期响应。写 $A_u(0)=p''(u)[h,h]$，零频不保留因子二，$M_u=\operatorname{Var}^u X_0(h)$。定义
$$
   J_u(k)=\frac{A_u(0)-A_u(k)}{k^2}.
$$
则
$$
 \boxed{\quad
   \frac{A_u(0)^3}{4 M_u^2}
         \le \lim_{k\downarrow0}J_u(k)=\sup_{k>0}J_u(k)
         \le D_y(u)=-p(u)-p'(u)[y\partial_y u] .
       \quad}                                                       \tag{1}
$$
$M_u=0$ 时首项取零。对实际非零 $u$，$M_u>0$ 在下述小镜奇范围内成立。$J_u$ 关于 $k^2$ 非增，其各阶导数交替变号。$u$ 关于 $x=0$ 镜奇且上确界范数充分小时，(1) 最后一项取等。尤其
$$
 \boxed{\quad
    p(u)=\int_1^\infty D_y(u^{[r]})\,dr
       \ \ge\ \lim_{k\downarrow0}
                     \int_1^\infty J_{u^{[r]}}(k)\,dr .
       \quad}                                                       \tag{2}
$$
同一小镜奇条件下 (2) 也是等号。此时右边是一列非负响应积分单调上升到真实静压强。把上限取成 $R$，左边应换成 $p(u)-R p(u^{[R]})$。这给任意两个有限横向长度之间的真实比较。

## 正谱

沿用 [折线稿](bend.md) 的 $c_u(t)$。它在 $[0,\infty)$ 连续，因有限时段近似连续，远端测试误差由 [实场 (3)](ground.md) 对固定时长紧集一致，实差分可以统一传递二阶矩。核 $c_u(s+t)$ 在 $s,t\ge0$ 上半正定，由时间镜反射同时用于各枚中心化读数。又 $c_u(t)\le c_u(0)$。

说明谱表示无需先有原面空间中的静态基态。形式向量 $e_s$ 取内积 $c_u(s+t)$，对零范数商掉后完备。平移 $T_r e_s=e_{s+r}$ 是收缩。事实上对形式有限和 $f=\sum f_j e_{s_j}$，$F(r)=\|T_r f\|^2$ 一致有界，且 $F(r)^2\le F(0)F(2r)$，迭代即证。对称强连续半群的谱定理给有限正测度 $\mu_u$，
$$
                 c_u(t)=\int_{[0,\infty)}e^{-\lambda t}\,d\mu_u(\lambda).
$$
总量为 $M_u$，因 $c_u$ 可积，零点无原子。由 [周期二阶式 (4)](bend.md#二阶导数) 同样的两次实求导，去掉静态窗二阶变分项，正频余弦的周期平均给
$$
     A_u(k)=2\int\frac{\lambda}{\lambda^2+k^2}\,d\mu_u(\lambda),
       \qquad
     J_u(k)=2\int\frac{d\mu_u(\lambda)}{\lambda(\lambda^2+k^2)} .
$$
第一式在 $k=0$ 仍成立。正频率处的导数可直接在积分内取。单调收敛给
$$
         \lim_{k\downarrow0}J_u(k)
             =2\int\lambda^{-3}\,d\mu_u(\lambda)
             =\int_0^\infty t^2 c_u(t)\,dt .
$$
于是 Jensen 给 (1) 首项，末项由 [折线 (1)](bend.md) 及 [移动公式 (1)](motion.md) 给出。在小镜奇范围内，静态管的单面律是 $\psi_u^2 d\pi$，$\psi_u>0$ 几乎处处。$u\ne0$ 时 $h$ 不是零窗，原磁谱正性给 $X_0(h)$ 在 $\pi$ 下方差严格正，故 $M_u>0$。在该范围还得到 $D_y(u)>0$。

## 任意长度的尾部

微分 $r p(u^{[r]})$ 得 $-D_y(u^{[r]})$。对 $r\ge1$ 所有窗的支撑仍在一个固定横片内，镜奇与小范数也保持。最后只须证明 $r p(u^{[r]})\to0$。由 [实场上盖](source.md#实场的长度极限) 的逐站协方差比较，两次积分给
$$
         0\le p(u^{[r]})
                   \le \tfrac12\int_\mathbb R
                  E[X_0(|u^{[r]}|)X_t(|u^{[r]}|)]\,dt
                   \le C_u r^{-2}.
$$
最后在一对横窗的 $y$ 坐标先预留各一份宽 $O(1/r)$。对 $|t|\ge1$ 用 $C|t|^{-2a}$，对 $|t|\le1$ 用
$C(1+((x-x')^2+t^2)^{-b})$。
前者因 $2a>1$ 可积，后者因 $2b<2$ 在 $x-x',t$ 内可积。于是 (2) 成立。

**边界。** 这里的 $A_u(k)$ 只含两个时变槽，读数在静态背景中。并未把它们单独当作 [全部平衡频率混合矩](plane.md)。
