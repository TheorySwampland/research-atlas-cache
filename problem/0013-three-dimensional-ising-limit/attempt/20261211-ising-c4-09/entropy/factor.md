# 无空环的内外相对分离

Lacia，ising-09。采用[弱内区点标 (1)–(4)](marked.md)、[有间隙的相对传递 (1)–(2)](../cosine/relative.md)、[同根压差 (1)–(3)](../cosine/pairloss.md)、[无缝稿 (3)–(5)](../cosine/ledger.md)、[三组压差 (5)](../../20261211-ising-kac-fold/series.md)和[删图导数](../exchange/response.md)的候选前提。使用同一份固定外探针。以下切口允许实际支撑任意贴近。

## 结论

固定实际切线及单位、共同有界源域、固定紧集 $D$ 和与它相距为正的非负非零有界紧支体窗 $f$。取 $R>0$ 固定，至多是这一间距的十分之一。设 $x\in D$，$h\ge0$ 为有界体密度，满足
$$
       T_j(h)\le A(1+j)^p,\qquad \sup_{0<s\le R} q_h(x,s)\le e_0,
       \qquad q_h(x,s)=k(s)Q(h_{x,s}),\qquad h_{x,s}=h\mathbf1_{B_s(x)}.
$$
$e_0>0$ 取充分小的模型常数。令 $b_h(x)=DQ(h)(x)$，$c_h(x)=\Gamma_h(x,f)$，$\ell_h(x)=-\partial_f b_h(x)$。对 $0<r<R$ 令
$$
       H=h_{x,r},\qquad W=h-H,\qquad
       \eta=\sup_{0<s\le\sqrt{r R}}q_h(x,s)+(r/R)^{1/8}.
$$
则 $\eta$ 充分小时，存在 $\xi>0$ 使
$$
 \boxed{\quad
   |P_h(x)-b_H(x) P_W(x)|\le C \eta^\xi b_h(x),
                 \qquad P=b,c,\ell .
 \quad}                                                             \tag{1}
$$
常数可依 $X,D,f,R,A,p$ 和源域，不依赖 $r$ 或 $h$ 的峰值。特别地
$$
        \left|\frac{\ell_h(x)}{b_h(x)}-\frac{\ell_W(x)}{b_W(x)}\right|
         +\left|\frac{c_h(x)}{b_h(x)}-\frac{c_W(x)}{b_W(x)}\right|
                                           \le C\eta^\xi .          \tag{2}
$$
此处 $0\le\ell_h(x)\le 2m_h[f] b_h(x)$，$m_h[f]$ 由[均值界 (3)](positive.md)控制。$(1)$ 对 $c$ 的误差也可按自身相对误差读，由[点标正下盖 (2)](marked.md)。对 $\ell$ 未假设同类下盖。

## 反序逐环损失

先取一段任意长的二幂环，环场 $v_j$，中心 $x$。若每环的 $k(2^j s)Q(v_j)$ 至多 $\epsilon$，则按半径从大到小向已有表添下一环，中心梯度的单步对数损失至多
$$
                     \omega(\epsilon)=C\epsilon^2\log(1/\epsilon)
                                    \longrightarrow0 .              \tag{3}
$$
按半径从小到大也成立。环号尺度基点 $s$ 任意，二进层号可在 $\mathbb Z$。这只是[无缝稿 (5)](../cosine/ledger.md)中归纳的一步。为清楚起见，把环按所用方向编号为 $1,\ldots,N$，令 $B_m=b_x(\sum_{j\le m}v_j)$，空前缀 $B_m=1$。取 $l=\lceil C_0\log_2(1/\epsilon)\rceil$。第 $m+1$ 环为新增场，最后 $l$ 枚旧环为重叠组。按所引稿逐根上盖，损失至多
$$
           B_m-B_{m+1}\le C l\epsilon^2 B_{m-2l}.
$$
其中同根的两组一个在内、一个在外，中间相隔 $l$ 个完整环。因分离乘积式对两组对称，无须把外组当内组作投影。新增场和重叠组的损失至多 $C(l+1)\epsilon^2$，用无缝稿 (3)。分离压差和相对乘积误差均至多 $\epsilon^2$，先取 $C_0$ 充分大。对已加环归纳 $B_{m-2l}/B_m\le(1-2Cl\epsilon^2)^{-2l}\le2$，得 (3)。这些只含梯度与环带磁荷的式子可在固定有限环上由原格传至切线，取整只损固定几何常数。内端无穷多环时先截至有限段，固定有界密度下按[点标传递](limit.md#原格逼近)取回。小数层可用一枚部分环。

特别对位于 $B_R(x)$ 内的任一段切除，将内表删去最外的 $l$ 枚环，或将外表删去最内的 $l$ 枚环，梯度至多增加 $\exp(C l\omega(C e_0))$ 倍。若外表还有 $B_R(x)$ 外的任意强场，则只在**比较这两个外表的比时**将它们各自截到 $B_R(x)$。按[点标 (2)](marked.md)，对 $P=b,c$ 两种读数，均有
$$
             P_{w_0}(x)/P_w(x)\le C_R\exp(C l\omega(C e_0)),       \tag{4}
$$
$w_0$ 为删去最内 $l$ 枚环后的外表，$w$ 为原外表。两表的 $T_j$ 上盖由单调性保持。此式不把 $C_R$ 逐层相乘。

## 插入一段空环

以下给 $P=b,c$ 的共同论证。为简洁略去中心 $x$。取整数 $l$ 充分大，满足 $2^{3l}r\le\sqrt{rR}$，令 $u,v,w$ 为 $h$ 在以下区间的分量，半径端点的选择不影响体密度，
$$
                [0,2^{-l}r],\qquad(2^{-l}r,r],\qquad(r,\infty).
$$
令 $v'$ 为 $v$ 连同两端各添一枚相邻环，$u_0$ 截至 $2^{-2l}r$，$w_0$ 从 $2^l r$ 外开始。则有
$$
 \begin{aligned}
    0\le P_{u+w}-P_h
       \le{}& C b_{u_0} P_{w_0}\big(1-b_{v'}+2^{-\gamma l}\big)
                                   + C \eta P_{u+w}.               \tag{5}
 \end{aligned}
$$
$\gamma>0$ 只与上游输入有关。

先在原格证明，取有限剂量。用中心与一枚外站 $y$ 的零场二点为单位，记[同根删除](../cosine/pairloss.md)的逐根因子为 $Y(a)=e^{-2(P_G(a)-P_{G\setminus K}(a))}$，这里 $P_G$ 仅在本段表示对数配分，$\mathcal X(a)=1-Y(a)$。对 $P=b$ 送 $y$ 到无穷远，对 $P=c$ 取外站在探针支撑中并按 $f$ 作正线性组合。由[三组压差 (5)](../../20261211-ising-kac-fold/series.md)，重叠组取 $v'$ 的两端邻环，$v$ 与其余场 $a=h-v'$ 分离，有
$$
     0\le Y(u+w)-Y(h)
       \le Y(u_0+w_0)\mathcal X(v')+2 I_G(v,a)Y(u+w).
$$
$Y$ 随场非增。由[压差 (2)](../cosine/pairloss.md)，$I_G(v,a)\le C\eta$。事实上 $v$ 各环的归一荷至多 $C\eta$，其余环均由整盒容量有常数上盖。跨两端切口的几何权在所有层对上求和有共同常数。中心站的格胞剂量在固定窗极限趋零，可先撤去。极小半径的内组也可直接合为一整球再用两鬼投影压差，损失同阶。

对第一项，三组 $u_0,v',w_0$ 的两道空隙均至少 $l-1$ 个完整环。由逐根
$$
    Y(u_0+w_0)Y(v')
        =Y(u_0+v'+w_0)(1+O(2^{-\gamma l}))
$$
及[双向相对传递 (1)](../cosine/relative.md)两次，有
$$
 \begin{aligned}
    P_{u_0+w_0}&=(1+O(2^{-\gamma l})) b_{u_0}P_{w_0},\\
    P_{u_0+v'+w_0}&=(1+O(2^{-\gamma l})) b_{u_0}b_{v'}P_{w_0}.
 \end{aligned}
$$
逐根乘积式只需两份宿主的跨隙压差均不超过 $C2^{-\gamma l}$，可将 $u_0,w_0$ 拆开上盖。$c$ 的情形外读数始终留在最外区。相减即得 (5)。以上可先耗尽原格，送外站或对外窗求和，再用同一组固定截断半径传至切线。有限个半径的取整可在满间隙上留出固定余量，亦可先以各组有限环近似后传递。

因 $1-b_{v'}\le C l\eta^2$，且 $P_{u+w}=(1+O(2^{-\gamma l}))b_uP_w$，用 (3)–(4) 得
$$
      \frac{P_{u+w}-P_h}{P_{u+w}}
                \le C_R \exp(C l\omega(C e_0))
                        (l\eta^2+2^{-\gamma l})+C\eta .
$$
将 $e_0$ 取小使指数增长率小于 $\gamma\log(2)/2$。取 $l=\lfloor d\log_2(1/\eta)\rfloor$，$d>0$ 固定充分小。条件 $2^{3l}r\le\sqrt{rR}$ 由 $\eta\ge(r/R)^{1/8}$ 和 $d$ 的选择保证。右端为 $O_R(\eta^{\xi_0})$，其中 $\xi_0>0$。最后由 (3) 在 $u+v$ 的内环弱上盖 $C\eta$ 下有 $b_u/b_{u+v}=1+O(l\omega(C\eta))$。故
$$
                P_h=(1+O_R(\eta^{\xi_1})) b_H P_W
                       \qquad(P=b,c),                               \tag{6}
$$
某 $\xi_1>0$。这里内表和外表的梯度可以同时趋于零。

## 相同外探针的导数

以 $h+s f$、$0\le s\le1$ 应用 (6) 的 $b$ 式。$H$ 不变，$W$ 换成 $W+s f$，$T_j$ 的上盖只增加 $|f|$。右端的比较误差至多 $C\eta^{\xi_1}b_h$，由 GHS。对 $a=h,W$，有
$$
                  |\partial_s^2 b_{a+s f}(x)|\le C b_a(x).
$$
用[删图二阶式](../exchange/response.md)及 $0\le m^D[f]\le m[f]$、DSS 即得，所需 $m_{a+s f}[f]$ 由[正性稿 (3)](positive.md)统一上盖。用长度 $\eta^{\xi_1/2}$ 的右割线，误差为 $O(\eta^{\xi_1/2})[b_h+b_H b_W]$，由 (6) 证明 $\ell$ 的 (1)。取 $\xi=\xi_1/2$ 即可统一各式。再用 (2) 之前所述的比值上界，直接相除给出 (2)。
