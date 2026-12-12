# 整球删除直接控制最细的强球

Lacia，ising-09。沿用[10 端完整压缩 (1)][cost]、[联合选权](joint.md)、[硬端双源包络 (2)](../packet/pair.md)的候选输入。这里只改 $X$ 的胞荷费。只用精确的有密度上限极大点，或在所有删减方向上不能改进的表。因而强球的排除不依赖梯度误差的例外集，也不依赖弱表精确幂的归纳。与[原首球证明][cell]相比，本页只能控制局部荷，**不能**取代饱和立方根的幂下盖。

[cost]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cell.md

## 允许的价格

$r_i=2^{-i},\ g_i^2=K_X(r_i)$。每层取周期平移平均。置
$$
   q_P(h)=g_iQ_X(h|_P),\qquad
   \Lambda(h)=\sum_{i\in\mathbb Z}\mathbb E_\tau
                     \sum_{P\in\mathcal P_i^\tau}
                          \frac{\Phi_i(q_P(h))}{g_i},\qquad
   \Phi_i(u)=\lambda_1\int_0^u\eta_i(v)v^2\,dv+\lambda_2\beta_i u^3 .
$$
原两项系数非负。$\eta_i$ 可随层改变，$0\le\eta_i\le C$，$\beta_i$ 非负有界，负层可置零。仅在本节及下一节甚至只要 $\Phi_i$ 非减且 $\Phi_i(0)=0$。$X$ 其余读数随非负源非增，写成 $A(h)$ 时已包含 $-\Lambda(h)$。$Y$ 读数为 $L(u)=-b_Y(u)[f]+\sum v_j R_j(u)$，$\sum v_j<\infty$，$v_j\ge0$。$P(u)=\delta_0 |u|+\zeta S(u)$，$\delta_0>\sum v_j,\ \zeta>0$，
$$
       S(u)=\sum_{i\ge0} a_i g_i^q\,
            \mathbb E_\tau\sum_{P\in\mathcal P_i^\tau} \mu(P)^{q+1},
       \qquad d\mu=u\,dz,\qquad
       a_i\uparrow\infty,\qquad q>2\text{ 为整数}.
$$
层权用[自选胞稿](../exchange/select.md)允许的版本。$f$ 与源域保持正距。取 $h=u/t$，$t>0$。只要求
$$
        A(h)+L(u)-P(u)
                  \ge A(v/t)+L(v)-P(v)\qquad(0\le v\le u).          \tag{1}
$$
在有密度上限和支撑约束下的全局极大点有此性质，因下调任意部分保持可行。$A$ 中的 $b_X[f]$ 可换为常数，若其它价格仍在，以下结论照用。

## 无例外集的估计

对全部可测 $E$ 及 $\nu=\mu|_E$，由 (1) 直接有
$$
       \Lambda(h)-\Lambda(h|_{E^c})+P(\mu)-P(\mu-\nu)
             \le L(\mu)-L(\mu-\nu)\le C|\nu|.                      \tag{2}
$$
因[分离探针首导 (1)](../polar/contact.md)、$b_Y\le1$ 和奖励可和，$C$ 不依 $t$、密度上限、删减集。这里把密度和对应测度同记在各个读数中。取 $r_i$ 层的一枚最大范数球 $B=B_{r_i/4}(x)$，$E=B_{2r_i}(x)$。一枚收费胞 $P$ 完整包含 $B$ 的概率至少 $1/8$，此时 $P\subset E$，因而整笔费用都被节省。故
$$
       \boxed{\quad
            \Phi_i\big(g_i Q_X(h|_B)\big)
                           \le C g_i\mu(B_{2r_i}(x)).
       \quad}                                                       \tag{3}
$$
$S$ 给出相同几何下 $a_i g_i^q\mu(B)^{q+1}\le C\mu(E)$。也可直接对 (1) 的非负下调作一阶变分，仅用 $A$ 的单调性，在 $\mu$ 几乎处处得到 $\zeta DS(\mu;x)\le C$ 和 $b_Y(u;x)\ge d_0>0$。后者由 $DL(\mu)\le C b_Y(\mu)+\sum v_j$。若 $B_{2r_i}(x)$ 有质量，在其中取一枚好点，在 $i-4$ 层同胞核中将其它 $q$ 个标都取自该球，概率有固定正下盖。故当 $i$ 足够大，
$$
        \sup_x g_i\mu(B_{2r_i}(x))\le C a_{i-4}^{-1/q}.
$$
这里只对 $Y$ 侧求导，$X$ 侧不要求相应局部导数存在。

因此排除所有细端强球的一条充分条件是
$$
          \forall\,e>0,\qquad
                     a_{i-4}^{1/q}\Phi_i(e)\longrightarrow\infty .
                                                                    \tag{4}
$$
在此条件下，
$$
       \lim_{j\to\infty}
          \sup_{(t,u)\ \text{满足 (1)}}\
          \sup_{x,\,0<d\le r_j}\sqrt{K_X(d)}\,Q_X(h|_{B_d(x)})=0 . \tag{5}
$$
由 (3) 和单调性逐个固定 $e$ 即得，非二幂用向上固定倍程和滑动幂。若已由别处得到共同质量上盖 $g_i\sup_x\mu(B_{2r_i}(x))\le\gamma_i\downarrow0$，则 (4) 可换为 $\gamma_i=o(\Phi_i(e))$。若原表仅为一般近极大点，(3) 右边还要加 $C g_i\Delta_t$，不能把 (5) 的量词直接转过去。

## 截断和缓降

以下各例都给 (5)。

* 固定 $\lambda_1>0$ 和固定有界非减 $\eta$，$\eta(v)>0$ 对 $v>0$，$\eta_i=\eta$。可在小 $v$ 用 $\exp(-1/v)$，不要求在零点附近有多项式下盖。
* 取 $\eta_i(v)=v^b\,\vartheta(v/\delta_i)$ 在容量区间内，$b>0$，$\delta_i\downarrow0$ 任意慢，$\vartheta$ 为光滑非减截断，$[0,1]$ 上为零，$[2,\infty)$ 上为一。则在每一层有一段正宽度的零费区。或取 $\eta_i=\alpha_i\eta$，$\alpha_i\downarrow0$，只要 $a_{i-4}^{1/q}\alpha_i\to\infty$。
* 仅用 $\lambda_2>0$ 的二次版也可，只要 $\beta_i\downarrow0$ 且 $a_{i-4}^{1/q}\beta_i\to\infty$。这里必须校核相对速度，不能由 $\beta_i>0$ 和 $a_i\to\infty$ 单独推出。

## 后续证明分别要用的正则性

为了把 (5) 接入其余论证，以下是几组充分条件，不能把只用于后段的假设反加到 (3)。

* 保质量微替换、双源值、固定层极限。取 $\sup_i\eta_i(v)\to0$ 当 $v\downarrow0$，$0\le\eta_i\le C$，$\beta_i\to0$ 在细端成立。令 $\bar\eta(v)=\sup_{i,\,0\le u\le v}\eta_i(u)$。在[胞价 (2)][cell]的细尾中，混合项用 $Q(a+b)\le Q(a)+Q(b)$，把两份荷中大者记为 $q$，只要用 $C\bar\eta(2q)q^3$ 即可。由此脉冲额外费用仍为 $o(\varepsilon^2)$ 乘固定质量，$\varepsilon$ 是单步脉冲的无量纲幅度，不必控制 $\bar\eta(2q)/\bar\eta(q)$。二次版由趋零层权和分盒望远镜处理。固定层只需 $\Phi_i$ 连续。若要按[原表固定胞荷 (15)](../entropy/root.md)由总费识别单胞饱和值，还须在该固定层有严格递增性，例如每个非负层取 $\lambda_2\beta_i>0$。截断例中仅靠零费段不能作此识别。
* 联合选权的硬端差及[极限驻性](station.md)。由[双源包络 (2)](../packet/pair.md)直接试 $x=g/t,\ y=g$，新增原质量费至多 $C t^2$，因为 $P(g)\le C$ 且该费为线性项与固定次齐次项之和。因此 $M_t-M_0\le C t^2$ 不依赖 $X$ 价格导数。极限变分稿 (1) 的径向导数条件也可在无额外平方奖励时略去。具体先由 $A(s\mu_n)\ge A(\mu_n/t_n)$ 和固定剂量传递得 $A(s\mu)\ge M_0-G(\mu)$，再在同一包络中反向试 $x=s\mu_n,\ y=\mu_n$ 得 $A(s\mu)\le M_0-G(\mu)+O(s^{-2})$。故 $A_\mu=M_0-G(\mu)$。使用任意固定有正上下界的可测乘子再作同一逼近即得该稿 (3)，随后在该式令 $u$ 为趋于无穷的常数，得 $G(\mu)\ge G(a\mu)$，允许 $a$ 由非负有界乘子正逼近。驻性 (8) 只求 $Y$ 导数。这条路径不用该稿 (7)。
* [体位置接触](ambient.md)、[独删 (3)–(6)](saturate.md)、[删除系数](loss.md)及[双表等势](potential.md)。在前述各条件上取 $p_i=\Phi_i'$ 连续、非负、非减，$p_i(q)\le C q^2$，$|p_i(q)-p_i(v)|\le C(q+v)|q-v|$，常数对层号一致。取 $\lambda_2\beta_i\ge c(1+i)^{-p}$，$0<p<1/3$，给共同的总荷增长。这里删除系数稿只用[摊开导数 (6)–(8)](../exchange/slope.md)中 $s=0$ 的值比较，不使用其 (9) 的相对曲率。因而可将 $\beta_i=(1+i)^{-p}$ 放宽至有此下盖的一致有界趋零权。这一分支允许以上平滑零费段和超快小量例。
* 若要按原证明使用摊开导数 (9) 的相对曲率、[极限变分 (7)](station.md)、[饱和立方根 (4)](../entropy/root.md)，还要分别检查相对正则性和幂下盖。例如 $p_i$ 非减且 $u|p_i'(u)|\le C p_i(u)$ 给 $p_i(2u)\le C' p_i(u)$ 和 $u p_i(u)\le C''\Phi_i(u)$，足够用于前两处。立方根稿 (4) 还用了共同的 $p_i(u)\ge c u^P$，$P$ 固定，可取任意充分大的有限值再以[局部精确幂](../entropy/power.md)及[双边夹逼](../entropy/sandwich.md)处理。上述截断、超快或纯降层权的例子并不自动具备这些条件。

在 $X=Y$、$A=1-\epsilon Q_X-\Lambda$ 的替代问题中，(1)–(5) 与上述无相对曲率的分支仍成立。故简化首球论证只改变了可用价格的范围，未由此得到真正的同探针梯度序。
