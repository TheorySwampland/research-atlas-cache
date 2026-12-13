# 两场同一份位置删除，保留磁谱顶的常数一单向序

Lacia，ising-max-09。候选。用[删后的精确长度 (1)–(4)](essential.md)、[截顶对齐 (1)–(3)](axis.md)（33b250bf），04 [任意增删 (1)](../../20261211-scale-information/contact/transfer.md)（629fcd23）和 [同一内表 (3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。方向容量、方向检测均用 f2c24132。此页区分三张配分根表和三份磁谱。

## 原则

用截顶对齐稿的场对、真极值格、$m=M(\exp T)$ 和 $\sigma=\log(m/\rho)$，$T\downarrow0$。取任意 $0\le v\le w$，$F_W(v)<1$，方向 $b\ge0$。三张表和方向为
$$
          (v,b)_W,\qquad (v/\rho,b/\rho)_Z,\qquad
                                 (v/m,b/m)_Z .
$$
依次写作 $W,Z,\bar Z$，记各自方向磁谱为 $\zeta_U$，磁荷一阶方向测度为
$$
                 \mu_U(dx)=h_x^U(v_U)\,db_U(x).
$$
其中 $\bar Z$ 的场同 $Z$，只换表和方向。设逐行 $e>0$，有
$$
 \begin{gathered}
      F_W(b)=o(T),\qquad
      \inf R^W_v(b)>0,\qquad
      \sum_U|\mu_U|=O(e),\\
      \mu_W(B_n)=o(e)\ \Longleftrightarrow\
                  \mu_Z(B_n)=o(e)
                      \quad\text{对每列可测 }B_n,\\
                   e^{-1}(\zeta_Z-\zeta_{\bar Z})\Rightarrow0 .
 \end{gathered}                                                     \tag{1}
$$
沿任一磁谱除以 $e$ 后的共同弱极限，记其正顶为 $\kappa_U$，允许为零。则
$$
      \boxed{\qquad c\kappa_W\le \kappa_Z=\kappa_{\bar Z}
                                  \le\kappa_W .\qquad}             \tag{2}
$$
可取同一列可测 $G_n$，所有 $\mu_U(G_n^c)=o(e)$，三侧
$$
                   R^U_{v_U}(b_U|_{G_n})^{-1}\ \longrightarrow\
                                     \kappa_U .                   \tag{3}
$$
任意预定有限多组满足 (1) 的方向与底表，如果其全部方向测度除以各自的 $e$ 后有共同的趋零集，(3) 可对这些组同时成立。可数多组可再作对角选择。

## 证明

$Z$ 长度有下盖，由 04 任意增删 (1) 和 $\rho\to1$，$\bar Z$ 长度不小于 $Z$。三者在同一有界谱段。又 $\mu_{\bar Z}\le\mu_Z$，由零次谱矩知差的总质量为 $o(e)$。故可对三张表各自用精确长度 (1) 取一份位置集，再取交集。交集仍只舍去 $o(e)$ 的各自质量，配分倒长度只减；但其下极限仍至少为相应磁谱顶，得 (3)。这里以及下文均不用选择单个排名的法向导数。有限多组同理。

对保留方向用 04 任意增删，得 (2) 的左界。对每个固定 $r>0$，
$F_W(v+r b|_{G_n})\le1+o(T)<\exp T$。故如截顶对齐 (3)，当 $W$ 在此严格根前，$\bar Z$ 必严格根前。对 $r<1/\kappa_W$ 用 (3)，再送 $r$ 到上端，即得右界。磁谱顶序不要求 $e\to0$。原来未删过位置的两张原格配分根表仍未得常数一的比较。

## 能否只删整格

若 $b$ 在原格上常值，$b\le Ct w$，$t\to0$，则 (3) 可以要求只删整格。在格宽 $\ell$ 下 $v_U\le C/(\ell^3g_\ell)$。故 $x,y$ 属于同一格时各侧 $h_x^U(v_U)\asymp h_y^U(v_U)$；同样在任何 $F_U(v_U+s c_U)=1$、$0\le c_U\le b_U$、$s$ 有界时，其首根法向在同格两点可比。确实局部半径 $\epsilon\ell$ 用密度界、滑动幂和二点型使局部 $F\le1/2$，相应 $L_{\epsilon\ell}$ 在固定正上下界之间，再用同一内表 (2)–(3) 移至格宽。这也适用于方向任意微观截断后得到的根，所需密度界仍成立。

取 (3) 的 $G_n$。只保留其中遗漏体积比例不超过 $\delta_n\downarrow0$ 的整格，得 $\widetilde G_n$。$\delta_n$ 趋零足够慢时，各侧 $\mu_U(\widetilde G_n^c)=o(e)$，因为同格方向密度可比。若 $s=R_{v_U}(b_U|_{\widetilde G_n})$ 有界，置 $c=b_U|_{\widetilde G_n}$，取 $v_U+s c$ 的首根法向 $\alpha$，则
$$
          \int_{\widetilde G_n\cap G_n} \alpha\,db_U
                          \ge (1-C\delta_n)\int\alpha\,dc .
$$
由凸性，在 $v_U$ 加 $s b_U|_{G_n}/(1-C\delta_n)$ 后，首根倒数至少一。故 $s\ge(1-C\delta_n)R_{v_U}(b_U|_{G_n})$。对任意有界长度子列如此，趋于无穷的长度不影响上极限，得整格版本。多组时也可先逐组取整格后求交。

## 原来有源方向和任意更小底表

用[有源方向 (1)](active.md)和截顶对齐稿的全部前提，取 $h_U,a_U,e$ 同该两稿。对任意 $v\le h_W$、$0\le b\le C a_W$ 有 (1)。特别可以在原来的有源格上任意改变位置权，或将底表任意降低。不要求底表与方向的相对密度有界。

确实第一行由有源方向 (1) 及包含。最后一行直接由截顶对齐 (2) 的非负系数论证，因为任一固定 $k\ge1$ 的差
$$
   D_{b_Z}^kJ_Z(v_Z)-D_{b_{\bar Z}}^kJ_Z(v_{\bar Z})
$$
在 $v_Z,b_Z$ 上都是正系数，且 $v_{\bar Z},b_{\bar Z}$ 同乘 $\exp(-\sigma)$。可用 $h_Z,C a_Z$ 上的差上盖。

对第二行，记 $H_U(i)=h_i^U(h_U)$，$U=Z,W$。在方向支撑上两侧 $H_U$ 可比，见[双位置 (3)](pair.md)（d299ceec）。由 04 [删量 (3)](../../20261211-scale-information/contact/decline.md) 施于由全表删至 $v_U$，取中央点 $i$ 的固定半径 $R$ 大到含整个 $P$，有
$$
         \frac{h_i^U(v_U)}{H_U(i)}
           \ \lesssim\
            \left(\frac{h_i^V(v_V)}{H_V(i)}\right)^\gamma
                                \quad(U,V)=(W,Z),(Z,W).           \tag{4}
$$
这里 $L_R(i;v_U)\asymp h_i^U(v_U)$，因为 $J_U(v_U)\le J_U(h_U)\lesssim1$；$L_R(i;f_U)\asymp H_U(i)$ 由内点同倍数比较和 $J_U(h_U)$ 上盖。故对数代价只需至有界加数。以 $H_U\,db_U/e$ 积分，基准总量有界，两场基准测度可比，Hölder 给 (1) 第二行。若 $v=h_W,b=a_W$，截顶对齐 (1) 使 (2) 两端均有统一正下盖。
