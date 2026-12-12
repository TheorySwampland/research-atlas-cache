# 任意观察点的相对对数梯度由三标核确定

取固定三维最近邻临界自由态的任意实际磁切线 $Z$，允许乘正的场单位。采用[相对三次变分 (9)](value.md)、[相对切胞的粗界 (1)](cut.md)和 09 端的[无缝窗口 (1)–(3)][window]。对非负有界紧支密度 $h$，$e_Z(h)=\sup_{s,y} g_Z(s)Q_Z(h_{B_s(y)})$。$x$ 是任意观察点，支撑内外都可以，用站梯度的逐点版本。以下不要求首根倒数、总质量或 $-\log b_Z(h;x)$ 统一有界。

## 只读三标核

取以 $x$ 为心的二幂环 $2^j\le |y-x|_\infty<2^{j+1}$，$j\in\mathbb Z$。任取 $m\ge2$，记 $J_l=[l,l+m-1]$，$h_J$ 为相应的限制密度，$w_J$ 是[三次变分式][var]在输入 $h_J$ 的极大质量，故 $\int w_J=V_Z(h_J)$。零输入取零。置
$$
     D_{m,Z}(h;x)=\frac1{2m}\sum_{l\in\mathbb Z}\iint
        \rho_Z(x,y,z)\, w_{J_l}(y) w_{J_l}(z)\,dy\,dz.
$$
当 $e_Z(h)\to0$，对 $h\ne0$ 一致有
$$
  \boxed{\quad
      \left|\frac{D_{m,Z}(h;x)}{-\log b_Z(h;x)}-1\right|
                        \le C/m+o_m(1).
  \quad}                                                           \tag{1}
$$
这里 $m$ 先固定，再令局部荷上盖趋零。$C$ 不依赖 $m$。分母严格正由[同根下盖 (6)][pair]给出。三标核允许碰撞延拓，包含 $\rho(x,y,y)=2K_Z(x-y)$，故 $D_{m,Z}$ 的输入只有这份核与源本身。

先将[原格窗口][window]转至切线。记 $t_j=g_Z(2^j)Q_Z(h_{\{j\}})$，$S=\sum_j t_j^2$。每个固定密度有 $S<\infty$，近端由质量乘滑动幂上盖，远端有紧支。沿实现列，原格环半径可从给定角点距观察点的任意固定正倍数开始；原估计用到的倍率只是相邻环之比，最小允许格半径取一即可。也可先只保留物理半径段 $[2^{-N},2^N)$，再让 $N\to\infty$。固定段在格上可取半径 $\lfloor R/2^N\rfloor$ 起步，其后连续加倍，边界舍入的总质量趋零。各固定环荷、分配及三标积分由[分组稿](packet.md)传递；在单个窗内所有三标直径至少为最小半径，故没有核对角问题。窗尾级数按 $C_m S$ 控制。固定有界密度下，去掉小内球对梯度的影响由 Wick 或[斜率式 (3)][slope]趋零。原稿因此给出
$$
    c S\le-\log b_Z(h;x),\qquad
    \left|-\log b_Z(h;x)-D^{\mu}_{m,Z}(h;x)\right|
                                         \le(C/m+o_m(1))S,          \tag{2}
$$
其中上标 $\mu$ 表示将 $w_J\,dx$ 换成真实分配 $\mu_{h_J}$。第一条无需局部荷充分小，第二条仅在本文的小量条件下使用。

## 同一窗内的分配

固定一个窗，记 $r=2^l$，$u=h_{J_l}$，$Q=Q_Z(u)$。用边长 $\sigma r$ 的随机平移格网切割，$0<\sigma<1/20$ 先固定，保留的胞数至多 $C_m\sigma^{-3}$。则
$$
             \mathbb E \sum_P Q_Z(u_P)
                         = Q\big(1+O_{m,\sigma}(e_Z(h)^2)\big).   \tag{3}
$$
确实，任一点 $y$ 到新切面的距离 $d$ 满足 $\Pr(d<v\sigma r)\le C v$。令 $P$ 为该点所在胞。对所有剂量比例在该点用[切胞 (1)](cut.md)第二上盖，取 $R=2^{m+2}r$。因 $d\mu_{u_P}/d\mu_u$ 至多为 $\exp(C e_Z(h)^2(1+\log(R/d)))$，在该尾界上积分即得 (3)，下盖直接用 $\mu_{u_P}\ge\mu_u|_P$。这里及下文总和只对非空胞。

极大质量有 $w_J(P)\le V_Z(u_P)$，与[相对变分稿 (2)](value.md)同证，即在胞上积分驻点方程再去掉其余标记。又 $\mu_u(P)\le Q_Z(u_P)$。由 $w_J$ 及 $\mu_u$ 的总质量、(3) 和[相对变分 (9)](value.md)，
$$
 \mathbb E\sum_P
     \left(|w_J(P)-V_Z(u_P)|+|\mu_u(P)-V_Z(u_P)|\right)
                           =o_{m,\sigma}(1)Q .                    \tag{4}
$$
因此可在每个胞的窗内取定代表点 $y_P$，代表全部标记。由[三标核幂模 (2)](packet.md)及窗内直径范围，两种分配各自的二次积分均为
$$
     \sum_{P,T}\rho_Z(x,y_P,y_T) V_Z(u_P)V_Z(u_T)
           +O_m(\sigma^\gamma g_Z(r)^2 Q^2)
           +o_{m,\sigma}(1)g_Z(r)^2 Q^2 .                           \tag{5}
$$
这里可选一张满足 (4) 右端上盖的格网。若需两份不同场或两张核同时成立，先将各自误差按各自总荷归一再相加，仍可共同选择。只比较有限张表。对空窗使用零式。因 $\sum_l g_Z(2^l)^2 Q_Z(h_{J_l})^2\le C_m S$，先取局部荷上限再让 $\sigma$ 趋零，(5) 和 (2) 即证 (1)。

## 两表的统一比较

取两张核 $X,Y$，两份非零正密度 $h,H$。假定所有轴平行矩形与二幂环窗的交集 $P$ 都有
$$
      V_Y(H_P)\le a V_X(h_P),\qquad
      \rho_Y(x,y,z)\le d\rho_X(x,y,z)
                  \quad (y,z\in\operatorname{supp}h\cup\operatorname{supp}H),
$$
三标式只须检查直径非零的表。则当 $e_X(h)+e_Y(H)\to0$ 时
$$
       \boxed{\quad
          -\log b_Y(H;x)\le (1+o(1))a^2d[-\log b_X(h;x)] .
       \quad}                                                       \tag{6}
$$
$0<a,d<\infty$ 可随表变化。对每一窗使用共同格网和代表点，(5) 的离散主项有逐项比较。两种分配的积分各自至少 $c_m g_Z(r)^2 Q^2$，故各自可以相对误差比较，不用把 $a,d$ 假定为常数。随后按 (2) 先取局部小量极限、再送 $m$ 趋无穷。也可把条件中的 $V$ 换成实际 $Q$，用 (9) 传递。对非负光滑紧支观测窗若要比较梯度本身，须先取 (6) 的逐点版本，再对 $b$ 积分。

特别对 $H=t h$，若 $A_X(v)\le M A_Y(v)$ 对所有 $0\le v\le h$ 成立，则可取 $a^2=\max(t^2,M)$，直接比较两边的单位质量代价。$d$ 则只用一枚指定外标的二次型。若 $X,Y$ 的三标比在整个小区内为 $c^2(1+o(1))$，观察点也在该区内，那么
$$
    \frac{-\log b_Y(c h;x)}{-\log b_X(h;x)}\longrightarrow1 .
$$
用两边相反的 (6) 即得。这里 $c$ 是 $\rho_X/\rho_Y$ 比的平方根。两张切线在共同缩小和同一单位下趋向相同非零极限时，三标比在该缩小尺度的固定分离表上趋一；若要对任意更细尺度一致，需在**所有**更短尺度上都有这样的接近，不能只使用一列共同极限。

[window]: ../../20261211-ising-c4-09/cosine/ledger.md
[var]: ../../20261211-ising-c4-09/deform/value.md
[pair]: ../../20261211-ising-c4-09/cosine/pairloss.md
[slope]: ../../20261211-ising-c4-09/slope.md

## 强剂量与弱剂量的严格方向

取 $Y=X(k\cdot)$，固定 $k>1$。设 $\rho_X/\rho_Y$ 在直径趋零时一致趋于固定 $c^2\in(0,\infty)$。这一额外条件例如在轨道短端只有一枚尺度不变极限时成立，$c=k^{\Delta_-}$；按[硬钉序稿 (2)][order]的换单位，在每档直径上由紧性及碰撞连续性即可。

取有界非负密度 $f_n$ 和 $t_n\downarrow0$，假设

* $b_Y(f_n;y)\ge\delta>0$ 在 $f_n\,dx$ 几乎处处；
* $h_n=f_n/t_n$ 在 $X$ 侧满足[第一枚强球 (4)](ball.md)，即所有趋细球的局部归一磁荷一致趋零。

则存在固定 $\eta>0$，对所有足够小半径和充分大的 $n$，任意该半径球 $D$、任一非负 $v\le f_n\mathbf1_D$、任意 $x\in D$，
$$
        \boxed{\qquad
           b_X(v/t_n;x)\le b_Y(v;x)^{1+\eta}.
         \qquad}                                                    \tag{7}
$$
可以把 $x$ 放在任何固定倍的同心球中。确实任意子源 $u\le v$ 有
$$
          Q_Y(2u)-Q_Y(u)\ge \delta^4 m(u).
$$
这里 $m(u)=\int u$。对每个活跃点，$b_Y(u;y)\ge\delta$ 由 GHS。又 $s\mapsto b_Y(\sqrt s u;y)$ 完全单调，在零取一，故 $b_Y(2u;y)\ge b_Y(u;y)^4$。该结论也可先对格站用[双流实剂量的完全单调性][delete]与 Laplace 表示的 Jensen，再取极限。对 $u$ 到 $2u$ 积分即得上式。由 (4) 的小量条件及固定倍容量比较，两表在 $2u/c,2u$ 上均为局部荷小的情形。于是[三次变分比较 (4)](transfer.md)两侧应用给
$$
       Q_X(u/t_n)\ge Q_X(2u/c)\ge
                   (1-o(1))c^{-1}(1+\delta^4)Q_Y(u).
$$
对 $P$ 上的限制同样成立。代入 (6)，右端取 $a=c/(1+\delta^4/2)$ 和 $d=(1+o(1))/c^2$ 即可。这里 $X$ 上的比较剂量为 $2u/c$，因为 $V_X(2u/c)$ 与 $V_Y(2u)/c$ 的三次代价按共同单位对应。

## 不限观察位置的版本

不需要两核在短端比值收敛，改要求整个所测子源 $v$ 的[原始质量势](deficit.md)满足 $\sup_y P_v^Y(y)\le\epsilon$。只要二点相互可比且 $t>0$，就有
$$
          -\log b_Y(v;x)
                  \le C (t^2+\epsilon)[-\log b_X(v/t;x)]
                       \qquad(x\text{ 任意}) .                     \tag{8}
$$
此式不必另加实际局部荷上盖。事实上[磁荷损失稿 (3)](deficit.md)下盖右侧对数为 $c U_{v/t}^X(x)$。由[连续容量][cap]和二点比较，对任意 $w\le v$，
$$
      Q_X(w/t)\ge c\,m(w)/\sqrt{t^2+\epsilon} .
$$
可用 $c' w/\sqrt{t^2+\epsilon}$ 作容量试验，因它的二次势一致有界。故 $U_{v/t}^X(x)\ge c P_v^Y(x)/(t^2+\epsilon)$。左端在 $\epsilon$ 充分小时由[同根上盖 (3)][window]至多 $C P_v^Y(x)$。式 (8) 只在这个小 $\epsilon$ 范围使用。

在 09 端[慢增权 (7)][tail]的近极值列，得到一个直接推论。对任意 $\epsilon>0$ 可先选足够细的固定宽度 $s$，从每份 $f_n$ 丢弃在 $f_n\,dx$ 下质量上极限至多 $\epsilon$ 的部分，使每枚半径至多 $s$ 球内所余子源的全空间 $P_v^Y$ 一致至多 $\epsilon$。确实 (7) 控制 $\int f_n\sum_{r_j\le A s} a_j(f_n;x)^2$ 的上极限趋零，$A$ 取固定大数。按 Markov 丢去超过 $c\epsilon$ 的点，在所余活跃点上，更大半径的势用整个球内质量和滑动幂加和，已被 $A s$ 附近一档控制。再用最近支撑点得到全空间上盖。因而 (8) 能对全部这些子源和任意外标同时使用。

(7)–(8) 都是限制到单个小球后重新加场。即使在每个小球都严格，仍没有把其余小球作为任意非零共同背景时的同一不等式。用它们直接断言整个支撑上的顺序会遗漏跨球的相互作用。

[order]: ../../20261211-ising-c4-09/polar/order.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
[tail]: ../../20261211-ising-c4-09/polar/tail.md
