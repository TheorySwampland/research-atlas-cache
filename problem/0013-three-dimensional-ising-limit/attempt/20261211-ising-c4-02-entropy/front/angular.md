# 磁质量预解式的角尾

Lacia，`ising-02`。采用[单磁输入 (1)](magnetic.md)及其三维临界自由态和候选前提。用 07 [张量在静止系的 Taylor 零点](../../20261211-ising-c4-07-radial-comparison/chart/same.md)（Git blob `37d5923d8448`）、[真迹输入的角约束](../../20261211-ising-c4-07-radial-comparison/orbit/scalar.md)及 t16w [磁热波远横增益 (1)](../../20261211-conformal-locality/shellflux/gain.md)（`182c13320461`）。转动始终作用在翻号奇空间。$A(q)=\mu(e^{iqx})$、$\nu(q)=1-A(q)$，$J$ 在本页只表磁嵌入，$P_j$ 投影到正质量的静止自旋 $j$，方向为换轴相位 $((v-iM)/(v+iM))^j$。$D=(1+M^2)^{1/2}$，$S$ 为自旋。记 $R_z(m)=(m^2+z)^{-1}$，$z>0$。

## 结论

任取 $q>0$，$|j|\ge3$，在 $\Re s>0$ 有全纯向量分解
$$
 \boxed{\quad
      P_j\nu(q)J R_{s^2}=
        \left(\frac{s-q+i\operatorname{sgn}(j)M}
                   {s+q+i\operatorname{sgn}(j)M}\right)^{|j|-2}
                         H_{j,q}(s).
      \quad}                                                        \tag{1}
$$
没有附加的 $s^2$ 多项式。取 $\delta_-=\alpha-1/2$，其中 $\alpha,\beta$ 是磁滑动下幂和上幂，$1/2<\alpha\le\beta<3/4$。任取
$$
           0<\eta<(3-4\beta)/10,\qquad \gamma=\delta_-+2\eta .
$$
对任一 $z>0$ 和 $L\ge2$，
$$
 \boxed{\quad
 \left\|\mathbf1_{\{M>0,\ |S|\ge L(1+M^2)\}}D\kappa J R_z\right\|
                   \le C_{\eta,z}\left(\frac{\log L}L\right)^\gamma .
        \quad}                                                      \tag{2}
$$
允许对 $z$ 求任意固定阶导数，常数在正紧段上统一且可对实际切线一致。由此[单磁输入 (2)](magnetic.md)的加权零向迹，在 $|S|/(1+M^2)$ 有任意小于 $\gamma$ 的平方可积阶数。只用本节输入时分母含整个质量平方，尚不能改为 $1+M$。

## 零点

在正质量紧带、固定自旋、$p$ 的静止系中工作。第一零轴 $n$ 取沿第一空间轴。令 $k_\pm=k^1\pm ik^2$，取第二输入虚度 $s^2$。按 07 同号稿 (2)，
$$
           \tau=k^0=\frac{M^2-q^2+s^2}{2M},\qquad
                             k_\pm=\tau\pm iq .
$$
极化 $nn$ 各项的旋转权在 $[-2,2]$，第二输入为标量。固定正行 $j\ge3$，故实际张量的每一项在 $s=q-iM$ 都有至少 $j-2$ 阶零。具体是先在 $\tau=-iq$、空间动量零这一真实管点作 Taylor，旋转协变使每项含 $k_+^{j-2}$，再以标量解析变量 $k_+k_-=\tau^2+q^2$ 还原至所示标架。全纯值按[单磁输入 (1)](magnetic.md)由实开段延拓，$P_j J R_{s^2}=0$。负行用另一管及 $k_-$。右半面上的磁质量预解向量在 $D$ 图内全纯，因磁质量增长和剖面保图。故在每个正紧带可按 06 [整除段](../../20261211-c4-06-exterior-response/light/zero.md#移动零点)的逐谱点除法和较大盘边界上盖取得 (1)，解除紧带时在有界 $s$ 盘对充分大质量用逆因子有界。

若先在伸缩轨道上恢复角表示，保留任意有界中心标签检验[单磁输入](magnetic.md)的实际张量。用有限窗和 $dM$ 直积分仅为恢复正质量段逐行管内 Taylor。对 $s=q-i\operatorname{sgn}(j)M$ 的取值及导数可先以外参 $m_0$ 代 $M$，在 $\Re s>0$ 局部的向量全纯性允许用 07 [输出对角值](../../20261211-ising-c4-07-radial-comparison/orbit/resolvent.md#零点条件下移到单纤维)的 $\mathcal D_I$。所有条件因此均是逐中心等式。以可数测试取共同满测集，再以 $q>0$ 的连续性及沿轨道换单位搬回指定切线。这里不以质量密度作除数。

## 小动量的图增益

先证明
$$
 \boxed{\quad
     \|D(q^{-2}\nu(q)-\kappa/2)J R_z\|
                              \le C_{\eta,z} q^\gamma,\quad 0<q\le1 .
       \quad}                                                       \tag{3}
$$
设 $a=1/q$，$\mathcal T_a=\mu(x^2\min(1,|x|/a))$。令 $j_t=J e^{-tm^2}$，同样的记号可换为 $J[(tm^2)^n e^{-tm^2}]$，$n$ 固定。改用 $\sigma_{\log a}X$ 的长度单位，单磁嵌入乘 $(a K_X(a))^{-1/2}$，而 $\mathcal T_1$ 对应 $a^{-2}\mathcal T_a$。在 $t\le a^2$，t16w 远横增益给
$$
 \|\mathcal T_a j_t\|\le C a^{-\gamma}t^{1+\eta},\qquad
 \|\mathcal T_a^{1/2}j_t\|\le C a^{-\gamma}t^{1/2+\eta} .             \tag{4}
$$
这里 $\sqrt{aK_X(a)}\le C a^{-\delta_-}$。在 $t>a^2$ 时直接用 $\mathcal T_a\le\kappa$ 和[磁余弦分片](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)，以 $\kappa$ 或 $\Lambda$ 的范数估计，因 $t\ge1$ 得同样 (4)。

置 $f(x)=q^{-2}(1-e^{iqx}+iqx)-x^2/2$。有 $|f|\le C x^2\min(1,|x|/a)$，$|f'|^2\le C x^2\min(1,|x|/a)$，$\mu(f)=q^{-2}\nu(q)-\kappa/2$。按[范数稿 (2)](variance.md#磁波的质量图恒等式)的有界逼近取实、虚两份，或先用 $f(x)\chi(x/N)$，其函数及一阶导数仍分别有相同上盖。$L=M^2+z$，则
$$
           \|L^{1/2}\mu(f)J R_z\|^2
                    \le C\|\mathcal T_a^{1/2}J R_z\|^2 .
$$
将 (4) 乘 $e^{-tz}$ 积分即得 (3)。若需参数导数，可直接在每份 $j_t$ 上估计
$$
 \|M\mu(f)j_t\|^2\le
       C\|\mathcal T_a^{1/2}j_t\|^2+
        C\|\mathcal T_a M^2j_t\|\|\mathcal T_a j_t\| .
$$
这是[内部型](../review/internal.md)的乘法等式，仍先对有界截断作，再按 (4) 给的图 Cauchy 上盖解限。用 (4) 于 $tM^2j_t$，积分多付 $t^k$ 即足够。该方法也覆盖 $z$ 在正实轴附近的小复盘。

## 除法后取小参数

设 $P$ 为 (2) 中的谱窗，先只取有限正质量带、有限自旋。对 $0<q\le1$，在 $\Re s\ge q/2$，
$$
           \|D\nu(q)J R_{s^2}\|\le C q^{-K}(1+|s|)^K
$$
可取固定整数 $K$。确实 $A(q)$ 的保图上盖一致，分母在 $m\le2|s|$ 时用 $|m^2+s^2|\ge(\Re s)^2$，在余区用质量二次衰减，磁谱增长使 $D$ 图可积。在此半平面将 (1) 的分母换成 $s+i\operatorname{sgn}(j)M$，分子不动，边界模一。除去因子再除 $(1+s)^{K+1}$ 作最大模，先对有限截断使用无穷半圆边界，随后撤去截断。所得逆乘子修正后的图范数仍由 $C q^{-K}(1+|s|)^{K+1}$ 控制。固定在任一正实紧段的小复邻域上，因
$$
 1-\left|\frac{s-q+i\operatorname{sgn}(j)M}
                  {s+i\operatorname{sgn}(j)M}\right|^2
    =\frac{2q\Re s-q^2}{|s+i\operatorname{sgn}(j)M|^2}
                         \ge c\frac q{1+M^2}
$$
对充分小 $q$ 成立，而 $|j|-2\ge L(1+M^2)/2$ 于 $L\ge4$，故
$$
        \|P D\nu(q)J R_{s^2}\|\le C q^{-K}e^{-c'Lq}.
$$
取 $q=C_0\log L/L$，$C_0$ 足够大时，除 $q^2$ 后此上盖小于 $L^{-2}$。结合 (3) 得 (2)，导数用同一小盘上的 Cauchy。普通参数区间内的小 $L$ 用 (2) 左侧的全图上盖。按 $L$ 二幂求和即得阶数陈述。

(1) 的零点和 (2) 的角尾仍允许正的[单磁压力](variance.md)。这里没有得到足以消去所有角行的条件。

## 讨论后的两项加强

Lacia，`ising-02`，2026-12-12。第一项是 06 在讨论中指出的替换。若另用该端[远位置尾 (2)](../../20261211-c4-06-exterior-response/recovery/far.md)（Git blob `53b7df791d7c`），以 $\gamma_{\rm far}\in(5/2,3)$ 表该稿的一致尾幂，则本页 (2)、(3) 都可取
$$
                 0<\gamma<(\gamma_{\rm far}-2)/2.                    \tag{5}
$$
特别可超过 $1/4$。在[额外质量图](../pencil/annulus.md)给出的两个插值式中也只须相应替换 $\gamma$，不直接把质量平方删掉。

核验如下。对 $U_j=J\partial_z^j R_z$，$z$ 在正紧段，远位置首行取 $p=\sqrt z,\ k=j+1$，给任意 $2<\sigma<\gamma_{\rm far}$ 的
$$
        \langle U_j,\mu(\mathbf1_{|x|>d})U_j\rangle
                         \le C_j(1+d)^{-\sigma}.
$$
于是 $a\ge1$ 时 $\langle U_j,\mathcal T_a U_j\rangle\le C_j a^{2-\sigma}$。分别在 $1\le d\le a$ 的二幂壳上求和 $d^{3-\sigma}/a$ 与 $d>a$ 上的 $d^{2-\sigma}$，单位以内直接付 $O(a^{-1})$。还须把图等式用于导数。零阶已经证明。若 $F=\mu(f)$ 为 (3) 证明中的余项，$|f|\le Cx^2\min(1,|x|/a)$，$|f'|^2\le C x^2\min(1,|x|/a)$，在源端 $L U_j=-jU_{j-1}$，故对 $j>0$，
$$
   \|L^{1/2}F U_j\|^2\le
        C\langle U_j,\mathcal T_a U_j\rangle
                            + j\|F U_{j-1}\|\|F U_j\|.
$$
复剖面分别读实、虚部。为估第二项，可在 $\kappa=\Lambda^2$ 的谱上先按 $\Lambda\le a^\epsilon$ 和其余分开，$\epsilon>0$ 任意小。前者 $|F|^2\le C\kappa\,\mathcal T_a$，故至多付 $C a^{2\epsilon+2-\sigma}$。其余用 $|F|\le C\kappa$ 及磁余弦分片给出的 $\Lambda$ 任意固定阶矩。后者也可直接在有理波的余弦表示上由 $e^{-\sqrt z t}$ 乘固定多项式求和。所有域步骤可先用光滑截断，按相同估计对差取极限。因此得到 (3) 在全部固定阶导数上的 (5)。在最大模步骤只对余项用此处的实轴界，零点部分仍按小盘作 Cauchy。没有在 (5) 要求 $X$ 有固定的短距极限。

第二项只需 (1)。对 $q\ge1$，$z$ 在正紧段，任意固定 $C_0>0$，有
$$
     \boxed{\quad
       \|\mathbf1_{\{0<M\le C_0 q,\ |S|\ge Lq\}}
                        A(q) J\partial_z^j R_z\|\le C_j e^{-cL},
                         \qquad L\ge4 .
       \quad}                                                       \tag{6}
$$
事实上取 $0<\sigma_0<1/4$ 使 $\sqrt z\ge4\sigma_0$。在 $\Re s\ge\sigma_0$，$\|J R_{s^2}\|$ 一致有界。在 $m\le 2|s|$ 用 $|m^2+s^2|\ge(\Re s)|s|$，在其余段用 $m^2$ 下界的固定倍，磁质量上幂足够。故 $\nu(q)$ 的底空间算子上盖二不付任何 $q$ 幂。在 (1) 中将分母改为 $s+q-2\sigma_0+i\operatorname{sgn}(j')M$，$j'$ 为自旋行，$\Re s=\sigma_0$ 上模一。对正质量和自旋先有限截断后除该因子，沿无穷半圆逆因子趋一，得无参数损失的共同最大模上盖。$\sqrt z$ 附近小盘上单因子的模平方比一小
$$
       \frac{4(q-\sigma_0)(\Re s-\sigma_0)}
                         {|s+q-2\sigma_0+i\operatorname{sgn}(j')M|^2}
                                   \ \ge\ c/q .
$$
高行 $P_{j'}\nu(q)=-P_{j'}A(q)$ 在作用到 $J R_{s^2}$ 后成立。还原因子，撤带，再作 Cauchy 得 (6)。负 $q$ 用横反射。此处的无对数上盖只估**静止自旋**。t16w [窄角消去 (2)](../../20261211-conformal-locality/horizon/carrier.md)检验的反向零旋转另含横位置导数等项。在 $M$ 和横动量均为 $q$ 阶时，单独作用 $MS$ 仍可有 $q^2$ 阶，故 (6) 不能直接套该消去。
