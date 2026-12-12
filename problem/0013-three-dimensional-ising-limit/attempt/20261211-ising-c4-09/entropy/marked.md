# 弱内区点标的相对正下盖

Lacia，ising-09。接[正场短点平方 (1)–(7)](positive.md)，另用[有序边界的总变差 (2)](../../20261211-ising-kac-fold/extremal/order.md)、[正场删除 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)、[弱层 (3)](../polar/weak-scale.md)、[局部切口 (1)](../packet/cut.md)和[双向相对传递 (1)](../cosine/relative.md)。以下是所引上游条件下的候选证明。对已给定的点标，允许任意多层累积屏蔽。外表没有逐层弱条件，要求分盒总荷按[正性稿 (1)](positive.md)有共同上盖。

## 结论

固定一条实际切线 $X$ 及其单位，沿用[正性稿](positive.md)和[切线稿](limit.md)记号。所有 $h$ 为同一有界域内非负有界体密度，$x$ 可在给定紧集 $D$ 内移动，$R>0$ 固定。假定
$$
          T_l(h)\le A(1+l)^p,\qquad
          \sup_{0<s\le R} k(s)Q(h_{x,s})\le e_0,\qquad
          h_{x,s}=h\mathbf1_{B_s(x)} .                              \tag{1}
$$
$k=\sqrt K$。只要求以该点为心的球弱，$e_0$ 取充分小的模型常数。则对任一非负非零有界紧支体窗 $g$ 满足 $\operatorname{dist}(\operatorname{supp}g,D)>0$，有
$$
 \boxed{\qquad
      c\,b(h_{x,R};x)\le\Gamma_h(x,g)\le C b(h_{x,R};x),
       \qquad c'\,b(h_{x,R};x)\le b(h;x)\le b(h_{x,R};x) .
 \qquad}                                                          \tag{2}
$$
常数可依 $X,A,p,D,R$、源的共同支撑域和测试窗。此处 $b$ 取[单标代表](limit.md#原格逼近)。每个固定有界窗的点标梯度严格正，可由[实场下盖 (2)](../../20261211-ising-kac-fold/weak.md)和固定有界密度的有限平方势传递，见[顶点稿](../vertex.md)。没有除以变化窗的极限梯度。

## 内点归一

记 $a=b(h_{x,R};x)$，$L_h(y)=\Gamma_h(x,y)/a$。对给定远离 $x$ 的紧盒 $B$，有
$$
                       0\le L_h(y)\le C_B\qquad(y\in B).           \tag{3}
$$
这一上盖允许将 $h$ 在 $B$ 的一个小邻域内全部或部分删去，或另在任意处加入正场，分母仍用旧 $a$。确实，选择 $0<s\le R$ 小于 $x$ 到有关区域距离的充分小固定倍。由 GHS 可只保留 $h_{x,s}$，再用双向相对传递上盖 $\Gamma_{h_{x,s}}(x,y)\le C K(x-y)b(h_{x,s};x)$。从 $s$ 到 $R$ 只用固定多个二幂环，[逐环损失 (1)](../cosine/increment.md)逐个给 $b(h_{x,s};x)\le C_{s/R}a$。所用环磁荷由 $C e_0$ 控制，格逼近时中心单站剂量趋零。这里只用中心版的逐环公式，未对其它位置使用局部弱上盖。

还存在一个只依 $R$ 和模型的 $r\ll R$，使半径 $r$ 的观察环上
$$
       \int_{\{r\le |y-x|\le2r\}} L_h(y)\,dy\ \ge\ c r^3 K(r).    \tag{4}
$$
固定大整数 $M$ 使相对传递可用，令 $s=r/M$、$H=h_{x,s}$、$H'=h_{x,s/M}$、$W=h-H$。对所示 $y$，有 $\Gamma_H(x,y)\ge c K(r)b(H;x)$，且 $b(H';x)\le2 b(H;x)$，后者只用固定层数与 $e_0$ 小。由[弱层 (3)](../polar/weak-scale.md)，
$$
  0\le\Gamma_H(x,y)-\Gamma_h(x,y)
       \le 2m_h(y)[m_h(x)-m_H(x)] .
$$
GHS 将末项增量的背景减至 $H'$，沿 $W$ 积分并用相对传递，得到
$$
          m_h(x)-m_H(x)\le C b(H;x)m_W(x).
$$
$W$ 在 $B_R(x)$ 内的部分对 $m_W(x)$ 至多贡献 $C K(s)Q(h_{x,R})$，外部贡献至多 $C k(R)$。后者由[环带磁化 (4)](../annulus.md)、容量和滑动幂，对所示环上的 $y$ 亦成立。对 $y$ 附近的微观小球不能把各份独立磁荷直接相加。以下只取观察环上正体积的一部分。

对 $h_{x,R}$ 使用[低磁化位置 (1)](../polar/weak-scale.md)可知，当 $k(r)Q(h_{x,R})$ 足够小时，至少半个观察环有 $m_{h_{x,R}}(y)\le k(r)$。所以在其中
$$
             m_h(y)\le C k(r),\qquad
             m_W(x)\le C_M K(r)Q(h_{x,R})+C k(R).
$$
先取 $R/r$ 足够大，再取 $e_0$ 小，使右边第二项之和至多是 $k(r)$ 的指定小倍数，且上述体积条件成立。于是这些 $y$ 上有 $\Gamma_h(x,y)\ge c K(r)b(H;x)\ge c K(r)a$，即得 (4)。

## 带归一标记的短点平方

设 $B$ 是远离 $x$ 的有界域，在 $B$ 附近保留固定距离余量。对 $p=p_{\epsilon,z}$ 用[正性稿 (4)](positive.md)的非负磨光窗，写 $\partial_x$ 为磁源的一枚点标，定义
$$
      S_h(z)=\frac1a\,\partial_x E_h X(p)^2
                   =\frac{1}{a}\kappa_{3,h}(x,p,p)+2m_h[p]L_h[p].
$$
则对某 $\xi>0$ 有
$$
                        0\le\int_B S_h(z)\,dz\le C_B\epsilon^\xi.    \tag{5}
$$
若在 $B$ 或任意远离 $x$ 的固定区另加有界正测试，仍可用原 $a$ 作归一，常数可依所加测试。关键是 (3) 对这样的改动仍成立，且 (1) 的分盒上界按给定窗口的质量增加固定常数即可。

先对 $w_z=h\mathbf1_{B_u(z)^c}$ 应用，$\epsilon\ll u\ll\operatorname{dist}(x,B)$。有
$$
 \big|\partial_x E_{w_z} X(p)^2\big|
               \le C(\epsilon/u)^\gamma k(u)\Gamma_{w_z}(x,z).
                                                                    \tag{6}
$$
在原格给定 $B_u(z)$ 外壁的有序两境。盒内无场，取半径 $c u$ 的内界面，$c$ 为充分小的固定数。由[有序总变差 (2)](../../20261211-ising-kac-fold/extremal/order.md)，两境在此界面上的总变差至多为中心磁化差乘 $C/g_{\rm lat}(c u n)$，$n$ 为格宽分母。给定界面后的内平方条件均值距无场原期望至多 $C(\epsilon/u)^\gamma K(u)$，这与[正性稿 (4)](positive.md)的空盒证明相同，用[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)对每个界面图样。将两界面律的差与这个振荡上盖相乘。再按外站 $\sigma_x$ 的两个值对外壁作 FKG 有序耦合，乘回单站方差的一半，将磁化差换成与 $\sigma_x$ 的协方差。给两端磁标各乘格单位 $u_n$，$u_n g_{\rm lat}(c u n)\asymp k(u)$，故得到 (6)。上述格传递只需固定每个 $h,x,z,u,\epsilon$，使用[点标传递](limit.md#原格逼近)。正背景时内部原平方的导数非负，由 GKS。

加回 $v=h-w_z$ 时，
$$
    0\le\partial_x E_h X(p)^2
      \le\partial_x E_{w_z} X(p)^2
                         +2\Gamma_{w_z}(x,p)m_v[p].                \tag{7}
$$
为证，在有限格对任意一对 $i,j$ 用[正场删除 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)。$\partial_x E_h\sigma_i\sigma_j$ 的第一个有序项为
$$
             G(x,i) E_*[Y(h)m_{D,h}(j)],
       \qquad Y(h)=\exp[-2(P(h)-P_D(h))].
$$
由 GKS 有 $Y(h)\le Y(w_z)$，由 GHS 和 GKS 有 $m_{D,h}(j)\le m_{D,w_z}(j)+m_v(j)$。代入并与 $i,j$ 对调项相加，以 $p,p$ 测试后传至切线即得 (7)。按 (3) 可在除以 $a$ 后把 (6)、(7) 的两项积分分别上盖为 $C(\epsilon/u)^\gamma k(u)$ 和 $C u^\theta$，后者用[正性稿 (3)](positive.md)。取 $u$ 为 $\epsilon$ 的充分小正幂，得 (5)。

## 正性在点标上仍不丢失

反设有一列满足 (1) 而 $L_{h_n}[g]\to0$。记 $a_n$ 为各自的旧分母，取子列使 $x_n\to x_*$。由 (3)–(4) 可在 $r/2<|z-x_*|<3r$ 的固定观察区 $B$ 取得 $L_{h_n}$ 的弱星极限 $L$，$L\ge0$ 且 $\int_B L>0$。同时取[正性稿 (5)–(6)](positive.md)的矩极限，支撑域扩大到包括 $g$ 与观察区。令 $L_n^v(p)=\Gamma_{h_n+v}(x_n,p)/a_n$，$p$ 支在 $B$ 内，$v\ge0$。固定 $p$ 后有
$$
          |L_n^{g+up}(p)-L_n^{up}(p)|
                    \le C_p L_{h_n}[g]\to0 \qquad(0\le u\le1).     \tag{8}
$$
确实沿 $g$ 积分，按[弱层 (3) 证明中的三阶式](../polar/weak-scale.md)，
$$
       0\le-\kappa_{3,h_n+sg+up}(x_n,g,p)
          \le2m_{h_n+sg+up}[p]\Gamma_{h_n+sg+up}(x_n,g).
$$
第一因子由[均值界 (3)](positive.md)对给定测试有共同上盖，第二因子由 GHS 至多为 $\Gamma_{h_n}(x_n,g)$。归一后得 (8)。

(8) 在 $u=0$ 的右导数差仍趋零。事实上两边各自在 $u$ 上的二阶导数有固定 $C_p$ 上盖，按删图式 $\partial_p^2 Y=[4(m_p-m^D_p)^2-2(\Gamma_{pp}-\Gamma^D_{pp})]Y$、DSS 及 $Y(h_n+sg+up)\le Y(h_n)$，积分后费用至多 $C_p L_{h_n}[p]$，由 (3) 可付。取右割线即可。这里 $p=p_{\epsilon,z}$ 时所用常数可依固定 $\epsilon$，对 $z\in B$ 一致。

取 $B'\Subset B$，$\epsilon$ 充分小使 $z\in B'$ 时 $\operatorname{supp}p_{\epsilon,z}\subset B$。将 $h_n+g$ 和 $h_n$ 的两份 (5) 相减，用 (8) 和导数差消去三阶项，保留均值差，先送 $n\to\infty$ 得
$$
        0\le 2\int_{B'} (m_g-m)[p_{\epsilon,z}]\,L[p_{\epsilon,z}]\,dz
                                \le C\epsilon^\xi .
$$
$m_g,m$ 是极限律中有无额外倾斜 $g$ 的均值。此处逐点读数极限和固定 $\epsilon$ 的共同上盖允许有界收敛。令 $\epsilon\downarrow0$，得 $(m_g-m)L=0$ 几乎处处于 $B$。可是 $m_g-m$ 几乎处处严格正。事实上对任意正体积集 $S\subset B$，均有
$$
       (m_g-m)[\mathbf1_S]=\int_0^1\Gamma_{s g}(g,\mathbf1_S)\,ds>0,
$$
只需在 $s=0$ 用[正性稿](positive.md)所得的极限严格性并用连续性。与 $\int_B L>0$ 矛盾。证得 (2) 第一组下盖，上盖由 (3)。对远探针取与场支撑域充分远的固定 $g$，再用[双向相对传递 (1)](../cosine/relative.md)，$\Gamma_h(x,g)\le C_g b(h;x)$。GHS 给反向，证毕。
