# 固定启用网格下的密度方向与脉冲费用

Lacia，ising-09。接[联合选权](rate.md)、[直接首球](first.md)、[体位置式](ambient.md)、[无全局弱荷的独删下盖](rough.md)、[细脉冲的计数](../entropy/scale.md#一枚较细的体脉冲)及各自的候选输入。这里只处理每一笔新增费都固定一层启用网格，或另已证下文 (3) 的情形。取整段祖先最小密度时的额外问题见末节。不声称相应的启用网格已由选权取得。

## 记号和方向

固定 $q>4$ 为整数，$g_i^2=K_X(r_i)$，$r_i=2^{-i}$。取固定的增量 $b_m>0$、递增的非负整数 $s_m$，$B_m=\sum_{h\le m} b_h$，要求
$$
                 B_m\le C\log(2+s_m).
$$
沿用[联合选权稿](rate.md)的 $c_i=2-W_i/\xi_0\in[1,2]$。以 $A_m(y)$ 表包含 $y$ 的宽 $2^{-K_m}$ 的格胞。该格平移独立于计费细格的平移。不同 $m$ 可取同一平移。记
$$
   d_m(y)=\frac{\mu(A_m(y))}{|A_m(y)|},\qquad
   G_m(\mu;y)=\chi_m(d_m(y)).
$$
$\chi_m$ 非减、光滑且取值在 $[0,1]$，在 $[0,\xi_m e^{-T_m}]$ 上为零，在 $[\xi_m,\infty)$ 上为一，$\xi_m>0,\ T_m\ge1$，且 $v\chi_m'(v)\le C/T_m$。$|A|$ 是体积。写 $P_i(y)$ 是第 $i$ 层细格胞，定义
$$
 \begin{aligned}
     J_m(\mu;y)&=\sum_{i\ge s_m} c_i g_i^q\,\mathbb E_i
                                               \mu(P_i(y))^q,\\
     S_m(\mu)&=b_m\mathbb E_A
                        \int G_m(\mu;y)J_m(\mu;y)\,d\mu(y),
                       \qquad S=\sum_m S_m,\quad
                  P(\mu)=\delta_0|\mu|+\zeta S(\mu).
 \end{aligned}                                                       \tag{1}
$$
用 $\mathbb E_A$ 表启用格的平移平均。$\zeta>0$ 固定。$S$ 的每一项非负，随输入非减。

假定 $\mu$ 支于固定有界域的闭包，且有
$$
               \sup_y\sum_i [g_i\mu(B_{4r_i}(y))]^2\le C .
                                                                    \tag{2}
$$
这由联合近极大列的活跃下盖与三点能量传递取得，如[高次门控 (2)](gate.md)的引证。特别 $\|J_m(\mu;\cdot)\|_\infty\le C'$。沿 $\mu+v w$ 的共同 (2) 对下文固定体窗或单枚脉冲同样成立，常数可变，$0\le v\le1$。

导数中只对 $G_m$ 求导的一项记为 $T_m^{\mathrm{dir}}(\mu)[w]$，则任意非负方向 $w$ 有
$$
 \boxed{\quad
   T_m^{\mathrm{dir}}(\mu)[w]
      = b_m\mathbb E_A\sum_A
         \chi_m'(\mu(A)/|A|)\frac{w(A)}{|A|}
                        \int_A J_m(\mu;y)\,d\mu(y)
       \le \frac{C b_m}{T_m}|w| .
 \quad}                                                             \tag{3}
$$
这一步用的是对每一份平移，$A$ 都只有单层、互不交。旧质量为零的胞不贡献。除固定层外，亦适用于事先固定的可测不交胞分割，若不作平移平均则下文有关粗层移动的部分须另查壁质量。由此整笔费用随增量 $w$ 的改动可在 $G_m$ 上直接花费 $C b_m |w|/T_m$，只须区间上有共同 (2)。若固定旧质量及 $J_m(\mu)$，只把 $G_m(\mu)$ 换成 $G_m(\mu+w)$，也可用同一上盖，因正向变化时测度与 $J_m$ 均只增。

## 体窗的一阶费用和原位置的删除

记 $\nu_C=\mu|_C,\ M_C=|\nu_C|$，$C$ 为宽 $r_J$ 的摊开胞，$w_C=M_C\rho_C$，$\rho_C$ 为[体位置稿](ambient.md)的有界体窗。写 $\Delta_C S=S(\mu)-S(\mu-\nu_C)$。以下选定一笔编号 $m$，令
$$
   \tau_m=\sum_{h\ge m} b_h/T_h,\qquad
                   \varepsilon_m=\sum_{h\ge m}b_h\xi_h .
$$
假定两尾有限。对 $J$ 充分大，体价满足
$$
 \boxed{\quad
     \mathbb E_{J,\sigma}\sum_C
      \left(M_C DP(\mu)[\rho_C]-\Delta_C P\right)_+
        \le C\left\{\tau_m+\varepsilon_m
                    + C_{<m}N^{-\lambda}\right\}.
 \quad}                                                              \tag{4}
$$
$J\in[N,2N)$ 均匀，$\lambda>0$ 固定，$C_{<m}$ 只需依赖旧参数 $h<m$ 及共同上盖。假定 $E_i^X$ 的部分和为 $O((1+i)^{p_0})$，$p_0<1/3$，在所有格胞上 $\mu(P)\le C Q_X(\infty\mu|_P)$，与[体位置稿](ambient.md)相同。因而在 $[\sqrt N,N]$ 上取 $1/J$ 归一平均也有该式，减小 $\lambda$ 即可。以下证明中可将 (4) 内的体窗方向改为对一份预给定允许体窗族的任意选择，常数只依共同几何上盖。

在每一项先把 $G_h$ 当作固定乘子，称这部分为直接导数。若层号 $i>J$，$\sum_{h:s_h\le i} b_h\le C\log(2+i)$，故直接导数在全部 $w_C$ 上的和由[细层体窗计数 (4)](../exchange/select.md)给出的几何和支付。具体地设 $w=\sum_C w_C$，则
$$
          g_i^2\mathbb E_i\sum_{P'} \mu(P')^2 w(P')
             \le C\, 2^{-2(i-J)}(K_i/K_J)^{1/3}
                                (E_J^X)^{1/3}(E_i^X)^{2/3}.
$$
其余 $q-2$ 个无量纲质量因子由 (2) 上盖。故这笔费用为 $O(N^{p_0-1}\log(2+N))$。

在 $i\le J$ 的直接导数中，对 $h\ge m$ 先全部使用 $G_h\le1$。把测试从 $w_C$ 移回 $\nu_C$，原位置也先不乘 $G_h$。平移同胞核给误差 $C\log(2+i)2^{i-J} E_i^X$，如[一阶移动](../exchange/select.md#原质量的慢增价)。对 $h<m$ 保留 $G_h$，未被测试的标记位置不变。若测试标带 $G_h$，从原胞移到体窗额外支付切开启用网格的概率 $C\min(1,2^{K_h-J})$，乘该层能量的固定倍，因启用平移与细格独立。这些旧项之和按 $C_{<m}N^{-\lambda}$ 支付。

在原位置恢复 $h\ge m$ 的 $G_h$。对同一层、每枚原收费胞 $P'$，直接导数为
$$
      b_h c_i g_i^q\left[
       q\,\mu(P')^{q-1}\nu_C(P')\int_{P'}G_h\,d\mu
                      +\mu(P')^q\int_{P'}G_h\,d\nu_C\right].
$$
因此遗漏折扣的总误差至多
$$
       (q+1)\sum_{h\ge m} b_h\mathbb E_A
             \int(1-G_h)J_h(\mu;y)\,d\mu(y)\le C\varepsilon_m .
$$
这里 $\mu\{d_h<\xi_h\}\le C\xi_h$，因为相应启用胞的总量至多为各自体积和乘 $\xi_h$。直接导数换成冻结 $G_h$ 的删除量，支撑在 $C$ 中的两枚标给出[删除系数 (4)](loss.md)的同胞二阶费用，按 $C\log(2+N)N^{p_0-1}$ 支付。对 $i>J$ 已舍去的直接删除也是非负的。

末后处理 $G_h$ 的变化。$h\ge m$ 时直接舍去该部分正的删除节省，一阶费用由 (3) 付 $C\tau_m$。$h<m$ 时每份启用格是固定有限层，导数密度在每枚启用胞内常值，故在 $w_C$ 与 $\nu_C$ 之间仍只付 $C_{<m}2^{-J}$ 的壁概率。将旧导数换为实际节省的误差至多 $C_{<m} M_C^2$，理由如下。$G_h$ 的一二阶变化分别按 $C_{<m} M_C$、$C_{<m} M_C^2$ 上盖。$J_h(\mu)d\mu$ 在删除后减少的总质量至多 $(q+1)\int J_h(\mu)d\nu_C\le C M_C$，用同胞多项式的非负槽。于是与直接项的交叉也按 $M_C^2$ 支付。$\sum_C M_C^2\le C/g_J$。这一段使用恒等分解
$$
      G_h(\mu)J_h(\mu)d\mu-G_h(\mu-\nu_C)J_h(\mu-\nu_C)d(\mu-\nu_C)
$$
$$
     = G_h(\mu)\{J_h(\mu)d\mu-J_h(\mu-\nu_C)d(\mu-\nu_C)\}
       +\{G_h(\mu)-G_h(\mu-\nu_C)\}J_h(\mu-\nu_C)d(\mu-\nu_C).
$$
两项各为非负测度，故同时计费不会重用同一节省。合并得 (4)。

## 试验脉冲对旧质量及新增质量的两笔费用

沿用[细脉冲稿 (4)–(5)](../entropy/scale.md#一枚较细的体脉冲)的 $l\ge2J+N$，$w$ 为非负体增量，满足
$$
     0\le w\le C_0 r_C U,\qquad U=h\,\pi_{l,z}/g_l,\qquad
        0<h\le1,\qquad r_C=M_C/x_C\le C_0 .
$$
$\pi_{l,z}$ 为固定有界体概率窗按第 $l$ 层缩放，支在 $B_{r_l}(z)$ 内，$z\sim\rho_C$。假定 $s_{m+1}\ge 2l$。写
$$
         \Gamma_m(z,w)=
            \mathbb E_A \int\pi_{l,z}(y) G_m(\mu+w;y)\,dy.
$$
对某个固定 $\nu>0$，有
$$
 \boxed{\quad
 \begin{aligned}
 &\frac{S(\mu+w)-S(\mu)-DS(\mu)[w]}{|U|}\\
 &\quad\le C\Big\{(B_{m-1})r_C^{q+1} h^q
        +\tau_m r_C+b_m r_C \Gamma_m(z,w)+C_{<m}g_l^{-1} h+2^{-\nu l}h
                                      + h e_{J,l}(z)+e_l'(z)\Big\},\\
 &\hspace{28mm} \int\rho_C(z)e_{J,l}(z)\,dz\le C 2^{-\nu N},\quad \int\rho_C e_l'\le C2^{-\nu l}.
 \end{aligned}
 \quad}                                                              \tag{5}
$$
可将每份 $e_{J,l}$ 取共同上盖，不依赖 $h$、$w$ 在上述限制中的选择。若层号满足 $J\in[\sqrt N,N]$，仍可使用 $l\ge2J+N$ 的同一式。

证明对 $j\ge m$ 先按
$$
 \begin{aligned}
    &\int G_j(\mu+w)J_j(\mu+w)\,d(\mu+w)
                   -\int G_j(\mu)J_j(\mu)\,d\mu\\
    &\quad=\int G_j(\mu)\{J_j(\mu+w)-J_j(\mu)\}\,d\mu\\
    &\qquad+\int\{G_j(\mu+w)-G_j(\mu)\}J_j(\mu+w)\,d\mu\\
    &\qquad+\int G_j(\mu+w)J_j(\mu+w)\,dw
 \end{aligned}
$$
拆开，省略启用格的期望。第二项在原质量槽上按 (3) 支付，$J_j(\mu+w)$ 有共同上盖，扣除相应的非负原导数只会有利。第三项在 $j=m$ 时以 $C b_m r_C \Gamma_m(z,w)$ 支付除以 $|U|$ 后的全部费用。对于 $j>m$，第三项只涉及 $i\ge s_{m+1}\ge 2l$，其中纯脉冲项由 $g_i\sup_{P'} w(P')\le C r_C h\,2^{-\nu_1|i-l|}$ 和系数上盖 $\log(2+i)$ 几何求和；混合项可用全旧量和全新量的常数倍上盖。对首槽是 $w$ 而其余全旧的量，按体平均有
$$
      \int \rho_C(z)\int\pi_{l,z}(y)
             \sum_{i\ge2l} \log(2+i)
                g_i^q\,\mathbb E_i\mu(P_i(y))^q\,dy\,dz
                     \le C 2^{-\nu_2 l} .
$$
这只要 (2) 及 $|\mu|$ 有界，因为 $g_i^q\sum_{P'}\mu(P')^q\le Cg_i|\mu|$，对 $y$ 的密度上盖至多 $C2^{3J}$。这笔位置误差记为 $e_l'(z)$。它与 $b_m r_C \Gamma_m$ 不必再乘一个 $h$。以单新槽的门变化单独逐点上盖时，若新增质量比原胞质量大，不能由 (3) 直接支付。

对 $j<m$，前缀的所有门均为固定有限层。每个 $G_j$ 的一二阶导数受 $C_{<m}|w|$ 和 $C_{<m}|w|^2$ 上盖。$J_j(\mu+w)d(\mu+w)-J_j(\mu)d\mu$ 的总质量至多 $C |w|$，由沿正线段的直接导数和 (2) 即得。故这部分的全部门变化减去其原导数后至多 $C_{<m}|w|^2$。对旧门的纯新项，按 $B_{m-1}$ 乘无权高次量的几何和给第一项。旧门及上述第一项中的混合项扣除原来的一阶质量导数后，至少两份标记来自 $w$，至少一份来自 $\mu$，用 $u^2v(u+v)^{q-2}/g_i$ 的形式，在按新首槽质量积分后只需支付
$$
     C h\sum_{i\ge0} \log(2+i)\,2^{-\nu_1|i-l|}
                          \mathbb E_i\int\pi_{l,z}(y)g_i\mu(P_i(y))\,dy .
$$
$i<2J$ 用 $l-2J\ge N$。$i\ge2J$ 用体平均 $C2^{3J-3i}g_i |\mu|$ 和几何权。若 $J\ll N$，将 $i$ 的分界改为 $2J+\lfloor N/2\rfloor$，即仍得 $C2^{-\nu N}$。这就证明 (5)。

## 何时可用于五次误差

若在一列窗口上 $r_C\to0$ 依概率，$r_C$ 有下盖 $d_m^2$ 至概率趋零的例外，$d_m\downarrow0$，取 $h=r_C^b$，其中 $b>0$ 固定，则 (5) 对 $r_C^3h^4$ 之比趋零的一组充分条件为
$$
   B_{m-1} r_C^{q-2+b(q-4)}\to0\text{ 依概率},\qquad
    \tau_m=o(d_m^{4+8b}),\qquad b_m\Gamma_m=o_{\Pr}(d_m^{4+8b}),
$$
并使 $C_{<m}g_l^{-1}+2^{-\nu N}=o(d_m^{6+8b})$。对 $e_l'$ 用 Markov 即可。若预先固定有限个窗位置偏移或形状上盖，可在同一组常数下使用这些估计。

## 多层最小值的范围

将 $G_m$ 改成[有限最小密度](../entropy/gate.md)时，直接导数的移动和新首槽的 $\Gamma_m$ 上盖照旧。对 $h<m$ 取该稿建议的平滑最小值，使正密度处光滑，在门值为零处也有常值邻域。固定有限层上后两阶导的常数允许进 $C_{<m}$。对 $h\ge m$，(4) 和(5) 仍需要如下两处输入。

* 在体位置用 $C\tau_m$ 控制所有 $h\ge m$ 的密度槽导数在 $w_C$ 上的总和。
* 在微脉冲上用 $C\tau_m|w|$ 控制旧首槽的门变化，对旧质量可用区间上的共同 (2)。

单网格的 (3) 同时给出这两项。多层情形若直接为每个旧标记选择一个达到最小密度的格胞，不同标记的选择可能嵌套。故不能仍以同一单层的互不交求和证明 (3)。在未另证这两项时，不以[选窗稿](../entropy/gate.md)的低密度结论替代。本文对同模型替代目标同样适用，所估计的是额外价格。
