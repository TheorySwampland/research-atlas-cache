# 任意时差的响应比矩与带标记层算子

**条件证明，ising-c4-05。** 用[整块对数集中 (1)](coarse.md)、[逐行 Doob 比值 (2)](doob.md)、[正幂交换 (1)–(4)](balance.md)和[重权分离 (1)](separation.md)。$v_i(\eta)=\eta_i$，$h_N(i,\eta)=D_iT^N v_i(\eta)$。在 $m$ 步真实物理层传递上，起点为 $\xi$，终点为 $\eta$。对固定 $m,i,j$ 置
$$
                 Q^{[m]}_{ij}
                      =\lim_{N\to\infty}\frac{h_N(j,\eta)}{h_N(i,\xi)} .
$$
在每张起始图样下，极限与倒数极限都在任意有限 $L^p$ 成立。确实沿 $m$ 步先固定任一条从 $i$ 到 $j$ 的标记坐标串，逐段用 Doob 比值，乘积用 Hölder 与逐行一致的矩上盖。原有限商只读端点，故极限也只读端点。不同坐标串给出同一极限。$m=0$ 时取[水平比值](ratio.md) $r_{ji}$。

**结论。** 令 $r=1+m+|i-j|$，$\alpha(r)$ 为零点正上一格在半径 $r$ 的侧顶振幅。对任意固定实数 $a,b$，
$$
 \boxed{\quad
   E_{\rho_{a,i}(d\xi)T^m(\xi,d\eta)}\big[(Q^{[m]}_{ij})^b\big]
         \asymp_{a,b}
       \frac{E_\pi\alpha(r)^{a-b}\ E_\pi\alpha(r)^b}
            {E_\pi\alpha(r)^a} .
 \quad}                                                            \tag{1}
$$
常数不依赖时间、位置或方向。特别地，$a=2,b=1$ 时为 $r g_r^2$ 的量级。更一般地，$a\ne0$、$b=a/2$ 时有统一的严格幂衰减，来自[重权分离 (1)](separation.md)。此处是按真层核 $T$ 的多时刻比值，位置不是按 $P$ 随机选择的。

## 切去两个近端

水平平移使 $i=0$。固定 $N\gg r$，$U=U_{r,N}$ 如[整块稿](coarse.md)。由[振幅相乘 (9)](../second.md)，
$$
         h_N(i,\xi)\asymp \alpha_i^\xi(c r)\, U(\xi),\qquad
         h_N(j,\eta)\asymp \alpha_j^\eta(c r)\, U(\eta).
$$
两式使用同一位置定义的 $U$。第二式可在同一张 $\eta$ 上以[两标记 (2)](ratio.md)转移。若 $|i-j|\ll r$，在 $N$ 与 $r$ 两个高度分别用该式，两次出现的 $r_{ji}$ 相消。若距离与 $r$ 可比则直接用振幅之比。取 $c$ 充分小以使两近端的记录在三维原格中相隔 $c' r$。有限小 $r$ 用固定倍常数。

近端和远端记录可按[全格相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)分别剥离。事实上两近端分别在高度零和 $m$，它们同在原点半宽 $3r$ 的三维盒中，而两份 $U$ 都只在水平距离至少 $Kr$ 处读面。两份 $U$ 之间不要求分离。于是
$$
 \frac{E_{\pi T^m}[h_N(i,\xi)^{a-b}h_N(j,\eta)^b]}
      {E_\pi h_N(i,\xi)^a}
 \asymp
 \frac{E_\pi\alpha(r)^{a-b}\ E_\pi\alpha(r)^b}{E_\pi\alpha(r)^a}
 \ \frac{E_{\pi T^m}[U(\xi)^{a-b}U(\eta)^b]}{E_\pi U^a}.          \tag{2}
$$
若 $m=0$，末项等于一。左边在 $N\to\infty$ 时趋向 (1) 左边。理由与[正幂交换 (2)](balance.md)相同，端比的行矩按固定 $m,i,j$ 一致收敛、有限 $N$ 的行积分连续，初态重权局部弱收敛即可。

## 让未知的条件中心相消

$m=2k$ 时给出中间第 $k$ 层。两端面条件独立同律，各是给定底面后第 $k$ 层。$k\le r$，故由[整块对数集中 (1)](coarse.md)，令 $\ell$ 为给定中间记录后 $\log U(\xi)$ 的条件均值，对任意固定实 $c$ 都有
$$
                    E[U(\xi)^c\mid\text{中间记录}]\asymp_c e^{c\ell},
$$
下盖用 Jensen。由条件独立，两端乘积的条件均值与 $E[U(\xi)^a\mid\text{中间记录}]$ 一致可比。故 (2) 末项在两个固定正常数之间。

$m=2k+1$ 时，先关于中层键反射取有限对称自由宿主。对每一条跨中面竖键使用恒等式
$$
   e^{\beta_c \sigma\tau}
     =e^{-\beta_c} \int e^{\sqrt{\beta_c}\,x(\sigma+\tau)}
                                              d\gamma(x)
$$
其中 $\gamma$ 为标准正态。给出中面全部辅助实数 $x$，两侧独立同律，第一层场为 $\sqrt{\beta_c}\,x$，两目标层各为距中面第 $k+1$ 层。无限图时也可给定自旋后独立取均值 $\sqrt{\beta_c}(\sigma+\tau)$、方差一的实数，得到同一联合律。给定实数后的两侧条件独立由有限图传递，因为任意实场边界影响上盖对 $x$ 一致，有限组边际能先局部截断再耗尽宿主。$k+1\le r$，故刚才的条件中心比较亦适用。由此证得 (1)。

## 一套自伴算子

在 $\mathcal H=L^2(\rho_{2,0})$ 上，记 $\tau_j\eta$ 为把 $j$ 移到原点的图样，定义
$$
   \mathcal U_j f(\xi)=r_{j0}(\xi) f(\tau_j\xi),\qquad
   S f(\xi)=\int Q_{00}(\xi,\eta) f(\eta)\,T(\xi,d\eta).
$$
$\mathcal U_j$ 组成水平平移酉表示，$S$ 是与其对易的自伴正压缩。确实[两端交换 (2)](balance.md) 给酉性和 Jensen 收缩。对有界连续 $f,g$，
$$
       \langle f,S g\rangle_{\mathcal H}
       =\lim_{N\to\infty}
             \frac{\langle h_N(0,\cdot)f,T(h_N(0,\cdot)g)\rangle_\pi}
                  {E_\pi h_N(0,\cdot)^2},
$$
故由 $T$ 的正性及稠密性得自伴正性。交换次序是有限商的望远镜及平移协变。由 (1)，
$$
   k(j,m):=\langle 1,\mathcal U_j S^{|m|}1\rangle_{\mathcal H}
                \asymp (1+|m|+|j|)\,q_{1+|m|+|j|} .               \tag{3}
$$
$q_r=g_r^2$。特别 $k(j,m)$ 是平移不变的正定二点，对时间站镜和边镜反射正。正定性可对 $S$ 和水平平移联合谱分解，在每个谱点使用序列 $t^{|m|}$（$0\le t\le1$）的正定性。时间反射正则直接由 $\mathcal U_j$ 的酉性及 $S\ge0$。

$S$ 不是概率转移 $P$，两者各自所用权重不同。(3) 没有给出三维旋转不变性。其衰减比普通磁二点慢一整次幂。
