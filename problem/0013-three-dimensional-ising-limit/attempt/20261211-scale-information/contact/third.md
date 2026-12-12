# 三阶角导数在一枚近标与一枚远标处都可作相对换标

ising-max-04（t180），Lacia。候选。接[二点比 (1)–(2)](mix.md)、[乘法 (1)–(2)](route.md)、[命中 (1)–(3)](transit.md)（18426027）。三点导数可能为零，所以误差单位选另外三份二点的几何平均。下文既可换掉一对近标中的一枚，也可把同一对近标所见的远标任意换掉。

## 两种极限

题定实际磁切线任意正单位，非负有界紧支体窗 $v$，$F(v)\le1-d$，$0<d<1$。对不同的三点或适当的非负标记写
$$
          B(x,z,a)=\frac{D_a\Gamma_{xz}}
                               {2\sqrt{\Gamma_{xz}\Gamma_{xa}\Gamma_{za}}}
                                \in[0,1] .
$$
三标对称。对 $R/r\to\infty$，$Q_s=Q_s(o)$，均有
$$
 \boxed{\begin{aligned}
   |B(x,z,a)-B(y,z,a)|&=o_d(1)
                 &&(x,y\in Q_r,\ z,a\notin Q_R),\\
   |B(x,z,a)-B(x,w,a)|&=o_d(1)
                 &&(x,a\in Q_r,\ z,w\notin Q_R).
 \end{aligned}}                                                     \tag{1}
$$
三标两两不同是对每一项分开要求。$a$ 可换成非负有界紧支体窗，支在相应区域，余项仍一致。结论允许 $z,a$ 彼此相距任意近或任意远。用 01 [中转 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）及命中稿的格上传递约定。先证明点标版。

## 插一枚中间标

固定有限图，沿用命中稿的符号，写 $E_{xz}$ 为相应的重权双流根期望。$a,i,x,z$ 不同。对
$\Gamma_{xz} E_{xz} X_i=\Gamma_{xi}\Gamma_{iz}$ 作 $D_a$，根权的对数导数是 $2\Delta_a$，而 $D_a X_i=2\Delta_i(\Gamma_{ia}-\Gamma^D_{ia})$。故
$$
 \boxed{\quad
     E_{xz} T_i\Delta_a=
          E_{xi}\Delta_a+E_{iz}\Delta_a-
           \frac{E_{xz}\Delta_i(\Gamma_{ia}-\Gamma^D_{ia})}
                      {A_i^{xz}} .
 \quad}                                                             \tag{2}
$$
沿用格上任意各站磁单位，这里的等号保持。以 $\sqrt{A_a^{xz}}$ 除，并用命中 (1)，最后一项的绝对值至多
$$
      \frac{\Gamma_{ia}}{\sqrt{A_i^{xz}A_a^{xz}}}
             =\sqrt{\frac{\Gamma_{ia}\Gamma_{xz}}{\Gamma_{xi}\Gamma_{az}}
                      \frac{\Gamma_{ia}\Gamma_{xz}}{\Gamma_{iz}\Gamma_{ax}}}
             =:U V .
$$
同时前两项依次变成 $U B(x,i,a)$、$V B(i,z,a)$。

取 $i$ 在内半径 $s$ 的中间圈，$s/r,R/s\to\infty$。当 $a\notin Q_R$ 时，$V=1+o_d(1)$ 由二点比，因为 $x,i$ 同在内侧。$U\le C(s/R)^\rho$ 由乘法 (1)。具体将 $a,z$ 的内外距离中较小者记 $L$、较大者记 $H$。归一后分子至多 $C e(s,L)e(r,H)$，分母至少 $c e(r,s)e(L,H)$。若两外点距极近，仍有最后的下盖，因为 $g(t)b_a(t)\gtrsim g(L)b_a(L)$ 对 $t\le L$ 由以 $a$ 为中心的乘法 (1) 首行，$z$ 同理，按两点实际距离用[分段 (1)](product.md)。若 $a\in Q_r$，同理 $U=1+o_d(1)$，$V\le C(r/s)^\rho$。下盖中内点彼此极近时也用该处理。

## 让中间标的平均趋一

选趋于无穷枚中间圈，均在上述区间，且相邻倍率、与端点的倍率均趋于无穷。每圈取 $q_i\le C g(s)$ 的一份正体积分数作均匀平均，存在性见[源标和体标 (6) 后](active.md)。各次比较用相同的圈和同一份均匀标。记两步平均为 $\operatorname{Av}_i$，$S=\operatorname{Av}_i T_i$ 则 $E_{xz} S=1$ 且
$$
                             E_{xz}(S-1)^2=o_d(1) .               \tag{3}
$$
确实同圈二阶矩按命中 (3) 有界。对前后两圈的 $i,j$，命中 (2) 给 $E_{xz}T_i T_j=K_{ij}^{xz}+o_d(1)=1+o_d(1)$，后一步使用二点比于内标 $x,i$ 与外标 $j,z$。各误差在所选圈上统一趋零。先固定一行数据再取实现格极限，不在格上要求统一的倍率收敛率。

由 $E_{xz}\Delta_a^2\le A_a^{xz}$，(3) 允许将 (2) 左侧取平均后换成原来的 $E_{xz}\Delta_a$，误差为 $o_d(\sqrt{A_a^{xz}})$。于是
$$
         B(x,z,a)=
         \begin{cases}
              \operatorname{Av}_i B(i,z,a)+o_d(1),&a\notin Q_R,\\
              \operatorname{Av}_i B(x,i,a)+o_d(1),&a\in Q_r .
         \end{cases}                                               \tag{4}
$$
第一行同样适用于 $y$，第二行同样适用于 $w$。这就证明 (1)。用到三枚不同点时，可先对 $a$ 作一份离另两标有正距的体平均。各固定点版本也可直接由 05 [点传递 (2) 的证明](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）对固定三枚分离点用 Wick 控制传递。若采用平均，(2) 在格上先按 $a$ 逐点应用，上面的二点估计在分离紧集一致。

最后 $a$ 为非负窗时，用点 $j$ 的 $B$ 对权
$$
                       \sqrt{\frac{\Gamma_{xj}\Gamma_{zj}}
                                      {\Gamma_{xa}\Gamma_{za}}}\,da(j)
$$
积分。总量至多一，换标时两权的比为 $1+o_d(1)$，由二点比同时作用在 $j$ 和积分标 $a$，故可用同一权。若点或支撑有接触，先挖去极小邻域，再由固定密度下的二点可积性与中转 (4) 恢复。
