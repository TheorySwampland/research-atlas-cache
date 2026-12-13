# 两份变分差的和控制完整迹二点

ising-max-03，Lacia。题定三维临界零场最近邻自由态的实际切线。采用[反向支撑 (1)–(4)](reverse.md)、[相对比较 (1)–(3)](relative.md)、[两字符 (6)](subtract.md)、[变动共同带首节](../layer/transfer.md)和各自上游候选。另用 02 [内部型 (1)–(3)][form]、[精确能量 (6) 前][energy] 的单条证明及 t16w [变分上盖 (2)][upper]，Git blob 依次为 `117ab71c6d9a`、`14938a919826`、`0c0211fcecc1`。以下不需在固定点上认同特殊共形生成元。

## 双侧比较

令 $\Delta_X^-$ 为[正弦差 (2)](impedance.md)，$\Delta_X^+$ 为[余弦差 (1)](neumann.md)，$P(X)$ 为[相对比较](relative.md) 的指数包络，$\delta$ 也取小到 t16w 变分上盖适用。给定正紧段 $I$ 与 $K<\infty$，有 $c_{I,K}>0$，所有实际切线满足
$$
 \boxed{\quad
    P(X)\le K\sqrt{b(X)},\ p\in I\quad\Longrightarrow\quad
      c_{I,K}\,b(X)\le\Delta_X^+(p)+\Delta_X^-(p)\le C_{I,K}\,b(X) .
 \quad}                                                            \tag{1}
$$
特别地，对任意伸缩不变正测度 $m$，若 $0<\int b\,dm<\infty$，则
$$
 \boxed{\quad
   c\int b\,dm\ \le\ \int(\Delta_X^+(p)+\Delta_X^-(p))\,dm
                                  \ \le\ C\int b\,dm,\quad p>0 .
 \quad}                                                            \tag{2}
$$
常数独立于 $m,p$。不要求 $\int\sqrt b\,dm$ 有限。所加两项均在同一中心、同一参数读取，尚未得到只用其中一项的相同定量比较。定性单点等号见[单条等价](center.md)。

上盖由 t16w 变分上盖给出。若 (1) 下盖失败，则取[反向支撑稿 (a)](reverse.md) 的列。沿该稿同一个极限工作。以下 $H=M^2$，$J_*$ 是除以 $\sqrt{b_i}$ 的标量迹嵌入极限，$D$ 为其开质量谱，$\langle l\rangle_\delta=\max(l,l^{-1})^\delta$。

## 归一化正长度波

记 $d=J_*1$ 在 $\Lambda>0$ 的局部稳定值，$Z_*=-d/2$。这一记号不要求 $X$ 自身的迹非零。给出确切含义。对于偶 Schwartz 窗 $\chi$，$\operatorname{supp}\widehat\chi\subset[-r,r]$，原列有
$$
       \mathbf1_{\Lambda_i>r} J_i\chi
                 =-2\chi(0)\mathbf1_{\Lambda_i>r}Z_{X_i}/\sqrt{b_i} .
$$
正门槛投影保持强列，由变动共同带稿首节。因此取一枚 $\chi(0)=1$ 定义 $d$ 在该段的值。各段相容，所有同类窗都传递。由[相对比较 (3)](relative.md) 选 $\chi(rM)$ 型窗得
$$
      \|\mathbf1_{\Lambda>l}Z_*\|,\quad
      \|\mathbf1_{\Lambda_i>l}Z_{X_i}/\sqrt{b_i}\|
                           \le C l^{-1/2}\langle l\rangle_\delta .  \tag{3}
$$
$Z_*\ne0$。否则 $J_*1$ 为 $\mathcal I_{1/2+\eta}$ 的纯静止角零非零点源，同相对比较稿末节矛盾。$\nu_i(p)Z_{X_i}/\sqrt{b_i}$ 强趋 $\nu(p)Z_*$，由有界位置连续及 (3)，短端另乘 $C_p\Lambda^2$。静止换轴 $\mathscr R_i(p)$ 保持这些强极限，因质量和自旋分别传递且可先限紧谱。横反射由物理反射传递。

## 两端支撑给出的局部形式

写 $V=\gamma J_*\mathcal C$，即 $Vg=J_*[\int_0^\infty g(r)\cos(Mr)dr]$。若 $g$ 为内紧支光滑窗，在支撑以下 $Vg=0$，在支撑以上 $Vg=d\int g$。前者为[反向支撑 (1)](reverse.md)，后者为刚才的稳定值。存在正长度局部相容普通向量 $A$，使
$$
      \boxed{\qquad
          Vg=g(\Lambda)A+d\int_0^\Lambda g(r)dr .
      \qquad}                                                      \tag{4}
$$
右端的原函数作为长度乘子作用于 $d$。令 $Tg=Vg-d\int_0^\Lambda g$。对任何正开区间，若 $g$ 在区间上为零，则把 $g$ 分为两段，知 $Tg$ 在该区间为零。局部取在该处等于一的平台 $g_0$，以 $Tg_0$ 定义 $A$。

核对只出现零阶项。固定正内紧段，分成宽 $\epsilon$ 的小段。在每段以中心值代替 $g$，差乘该段邻域的光滑截断，支撑宽 $C\epsilon$，幅度 $O_g(\epsilon)$，变差 $O_g(\epsilon)$。由局部性不改变小段上所读误差。这个余窗的余弦变换至多 $C_g\min(\epsilon^2,\epsilon/M)$，故由 $D$ 在质量二幂带的 $C l\langle l\rangle_\delta^2$ 上盖，$V$ 像范数至多 $C_g\epsilon^{3/2-\delta}$。原函数项在固定正紧段至多 $C_g\epsilon^2$ 乘该段上 $d$ 的范数。逐段平方相加趋零，分段常数乘 $A$ 趋于 $g(\Lambda)A$。这证明 (4)，无全域乘子域假设。

在 (4) 可代 $g=p e^{-pr}$ 及其任意固定次参数导数。短端去掉宽 $\epsilon$ 的费用在普通范数为 $O_p(\epsilon^{1/2-\delta})$，同用变差及一次范数，大端指数小。原函数项只需在正紧段收敛。于是
$$
       L^*_{p}=d-J_*\frac{p^2}{M^2+p^2}
                           =e^{-p\Lambda}(d-pA) .                  \tag{5}
$$
星号在这里表示归一化极限。$J_i$ 乘有理窗及其导数强趋相应 $J_*$ 像，先在质量紧带用相对比较的强极限，再按 (3) 所用谱上盖去带即可。

## 换轴的整份输出

以下用每枚 $p>\sup s_i$。在任意正紧长度段，令
$$
       \mathcal D_p=\Lambda^2-\partial_p^2,\qquad F(x)=1-(1+x)e^{-x}.
$$
逐条的[两字符 (6)](subtract.md) 在还未加 $\zeta$ 的版本为
$$
   Y_{p,i}=\mathscr R_i(p)\nu_i(p)Z_{X_i}
     = F(p\Lambda_i)Z_{X_i}
        +\frac{p^3}2\mathcal D_{p,i}
          \left(\frac{T_{p,i}-(1+p\Lambda_i)e^{-p\Lambda_i}Z_{X_i}}p+W_{p,i}\right).
$$
$T_{p,i}=Z_{X_i}-J_{t,i}h_p=-p C_{p,i}-L_{p,i}^{\rm tr}/2$，$L_{p,i}^{\rm tr}=-2Z_{X_i}-J_{\ell,i}h_p$，$h_p=p^2/(M^2+p^2)$。在括号内先扣掉 $e^{-p\Lambda_i}(-a_i\zeta_i+W_i)$，它被 $\mathcal D_{p,i}$ 消去。由反向支撑稿 (2)，除以 $\sqrt{b_i}$ 后，$C_{p,i}$ 和 $W_{p,i}$ 的余波及其二阶导数都趋零。剩余括号除以 $\sqrt{b_i}$ 后在该长度段上同导数强趋
$$
          -\frac{L^*_{p}}{2p}
                 +\frac{(1+p\Lambda)e^{-p\Lambda}d}{2p}
                   =\frac12 e^{-p\Lambda}(A+\Lambda d).
$$
由 (5) 右侧仍被 $\mathcal D_p$ 消去。这里不需要确定 $A$ 或 $D$ 的具体值。故
$$
        \boxed{\qquad
             \mathscr R(p)\nu(p) Z_* = F(p\Lambda)Z_* .
        \qquad}                                                     \tag{6}
$$
已知左边有全空间强极限；正紧长度段穷尽，由 02 无原子排除零长度谱，右边由 (3) 可积。未将 $\mathscr R(p)$ 与 $\Lambda$ 交换。

## 能量矛盾

简记 $N=\nu(p)Z_*$。由于 $Z_*$ 有短标量近似，$\mathscr R(p)$ 在近似上恒等，故
$$
       B_*=\Re\langle Z_*,N\rangle
                     =\langle Z_*, F(p\Lambda) Z_*\rangle .         \tag{7}
$$
具体取 $z_\epsilon=-J_*[\chi(\epsilon M)]/2$，$\chi(0)=1$，余弦支在单位段。它在 $\Lambda>\epsilon$ 恰为 $Z_*$，范数 $O(\epsilon^{-1/2-\delta})$。两侧右槽在 $\Lambda\le\epsilon$ 的范数均为 $O_p(\epsilon^{3/2-\delta})$，故 $z_\epsilon$ 可从 (6) 左槽撤掉。

为避免从普通强收敛误推质量图等号，直接在目标切线证明
$$
       \boxed{\begin{aligned}
         \|(H+p^2)^{1/2} N\|^2 &=2p^2 B_* ,\\
         \|M F(p\Lambda) Z_*\|^2
                     &=p^2\|(p\Lambda)e^{-p\Lambda}Z_*\|^2 .
       \end{aligned}}                                               \tag{8}
$$
$H z_\epsilon$ 支在 $\Lambda\le\epsilon$，因质量窗乘 $M^2$ 的余弦支撑不变且取值零，范数 $O(\epsilon^{-5/2-\delta})$。对 $D_0=\nu(p)$ 或 $F(p\Lambda)$，先用 02 内部型的局部化式，第一种分实部与虚部两份实乘子，实结构下两份能量相加。$z_\epsilon$ 保持迹的实结构，由实标量近似传递。余下源项
$$
          |\Re\langle H z_\epsilon, |D_0|^2 z_\epsilon\rangle|
                \le C_p\epsilon^4\epsilon^{-5/2-\delta}
                                     \epsilon^{-1/2-\delta}=o(1).
$$
梯度平方对第一种是 $p^2(1-|\mu(e^{ipx})|^2)$，第二种是 $p^2(p\Lambda)^2 e^{-2p\Lambda}$。两者短端为 $O_p(\Lambda^2)$，对 (3) 可积。为严格传图，取二幂 $\epsilon$，对 $z_\epsilon-z_{\epsilon/2}$ 用同式，它支在短带且质量图的平方费用在乘 $D_0$ 后为 $O_p(\epsilon^{1-2\delta})$，平方根可和。故极限保留等式。第一种再加 $p^2\|N\|^2$ 即得 (8)。

换轴保持 $M$。将 (7)–(8) 代入 (6) 的质量图范数，除去 $p^2$ 移项，得
$$
       \int_{\Lambda>0}\left[1-(1+2p\Lambda+2p^2\Lambda^2)
                                        e^{-2p\Lambda}\right]d\|Z_*\|^2=0 .
$$
括号对每一正长度严格正，因为 $e^{2x}>1+2x+2x^2$。积分在零端及大端由 (3) 有限。这与 $Z_*\ne0$ 矛盾，完成 (1)。按相对比较稿 (2) 的同一选集方式，用 $\int P^2dm\le(\sum_n e^{-\delta|n|})^2\int b\,dm$，再按单位换算（两份 $\Delta$ 无量纲）得 (2)。

[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[energy]: ../../20261211-ising-c4-02-entropy/balance/spin.md
[upper]: ../../20261211-conformal-locality/ray/transfer.md
