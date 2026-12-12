# 逐枚切线的剪切波在长时间上的严格差

Lacia，ising-06，v1，2026-12-12 09:04 UTC。仍是题定三维最近邻临界零场无限自由态。采用[正损失比较](comparison.md)（bcad4840）、[整锥排除](subnet.md)（92b70a23）、[单条判别](single.md)（0457b271）及其候选上游。另直接使用 02 [内部二次型](../../20261211-ising-c4-02-entropy/review/internal.md)（117ab71c）、[全切线换轴](../../20261211-ising-c4-02-entropy/balance/vector.md)（4c7ccc0e）及[光线连续性](../../20261211-ising-c4-02-entropy/infinite/continuity.md)（7ce975d7）。本页将[奇剪切压力](pressure.md)的实时间积分与逐枚切线的整锥问题相连。初始的 $X$ 可以是任一实际切线，不预设它在某份有限或无穷不变测度的支撑中。

## 一枚实 Gaussian 质量波

记 $H=\mathsf M^2$，$M$ 表质量谱变量。$dD_X$ 是一份剪切质量谱，$J_w$ 是奇剪切列，$\kappa=\Lambda^2$。固定 $\beta>0$，置
$$
 \begin{gathered}
      F(M)=M e^{-\beta M^2},\quad F_T=e^{-iTM^2} F,\quad
          \psi_T=J_w F_T,\quad A_X(\beta)=D_X[F^2],\\
      h=D_X[M^2F^2],\qquad N(T)=\|\Lambda\psi_T\|^2,\\
      k_X(T;\beta)=T h-\frac{N(T)}{4T},\qquad
            k_X(\infty;\beta)=\lim_{T\to+\infty} k_X(T;\beta).
 \end{gathered}
$$
方括号按谱积分。时间 $T$ 是质量平方生成的参数，外部光向动量 $b$ 固定时对应物理法向时间 $2bT$。令
$$
  \Psi_X(\beta)=\frac{1}{2\pi}\operatorname{pv}\int_\mathbb R
      \frac{\cosh u}{\sinh^2 u}\,
                  \big(A_{\sigma_u X}(\beta)-A_X(\beta)\big)du ,
$$
其中 $\sigma_u$ 是对数伸缩流。这个校正保留了非平坦质量谱的影响。令 $\mathcal J_X$ 为[光面压力型](pressure.md#单条切线)。则
$$
 \boxed{\begin{aligned}
    \partial_T k_X(T;\beta)
       &=\|\mathsf M e^{-i\kappa/(4T)}\psi_T\|^2\ge0
                                                      &&(T>0),\\
    k_X(\infty;\beta)
       &=\lim_{T\to+\infty}\frac18\int_{-T}^T
               (1-|t|/T)\mathcal J_X(\psi_t,\psi_t)dt,\\
    k_X(\infty;\beta)+\Psi_X(\beta)
       &\ge0,\qquad
   k_X(\infty;\beta)+\Psi_X(\beta)=0
                         \quad\Longleftrightarrow\quad Z_X=0 .
 \end{aligned}}                                                     \tag{1}
$$
末端允许 $+\infty$，$Z_X$ 的零值只在正长度上读取。**等号判别只用一枚固定的 $\beta$。** 进一步，
$$
        Z_X\ne0\quad\Longrightarrow\quad
             k_X(\infty;\beta)>0\quad\text{对某个 }\beta>0 .          \tag{2}
$$
若该枚切线的 $D_X$ 已经平坦，(1) 给每个 $\beta$ 的严格正性。由 (2) 与真实单位换元，在每枚实际切线上只要求 $k_X(\infty;1)\le0$ 就足以得到 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。也可用每枚实际切线上的 $k_X(\infty;1)+\Psi_X(1)\le0$。**这两个上界均未证明。**

## 单调性与时间积分

在固定时间的紧段内，$F_T$、$M^{2j}F_T$ 及其时间导数的正弦原像都是奇 Schwartz 函数在正半轴的限制。按[投影上盖 (3) 前](comparison.md#逐条位置投影的正平方)，这些波乘任意固定次长度后仍是普通向量，时间微分可在这些图范数中进行。于是
$$
       N'(T)=i\langle \psi_T,[H,\kappa]\psi_T\rangle,\qquad
       \mathcal J_X(\psi_T,\psi_T)=8h-N''(T).
$$
交换子只指两端展开后的配对。由 02 内部二次型，
$$
      \|\mathsf M e^{ic\kappa}\psi_T\|^2
                        =h+cN'(T)+4c^2 N(T).
$$
令 $c=-1/(4T)$ 得 (1) 首行。$N$ 实偶，积分两次得
$$
  \frac18\int_{-T}^T(1-|t|/T)\mathcal J_X(\psi_t,\psi_t)\,dt
                  = k_X(T;\beta)+\frac{N(0)}{4T}.
$$
故极限存在，且由于单调性不可能为负无穷。这里读物理压力时可同 08 [光面迹的图延拓](../../20261211-ising-c4-08-even-spectrum/charge/flux.md#压力的图延拓)先在固定外部正紧带及固定有限时间上工作。本页判据只需要显示的内部二次式。

## 质量谱的校正项

取 $\mathcal S$ 为归一正弦变换，$f_T=\mathcal S F_T$，$h_1=\mathcal S r^2\mathcal S$ 为参考长度平方。用[正损失比较 (3)](comparison.md#逐条位置投影的正平方)的 $\mathscr L_X$。下式在逐枚切线上成立，
$$
      \boxed{\qquad
       \lim_{T\to\infty}\frac{\mathscr L_X(f_T)}{4T}
                        =k_X(\infty;\beta)+\Psi_X(\beta).
             \qquad}                                                \tag{3}
$$

事实上将该稿 (3) 首项写成双正弦积分，$2u\,du$ 积分给 $\min(r^2,r'^2)$。先在有界质量段上用 Fubini。将此核写成
$$
 \frac{r^2+r'^2}2-\frac{|r^2-r'^2|}2,\qquad
           |b_0|=\frac1\pi\int_\mathbb R
                                 (1-\cos(vb_0))\,\frac{dv}{v^2}.
$$
按正弦变换得到
$$
 \begin{split}
  \mathscr L_X(f_T)
    ={}& \Re D_X[\overline{F_T}\, h_1 F_T]-N(T)\\
        &+\frac1{2\pi}\operatorname{pv}\int_\mathbb R
             \big(D_X[|e^{-ivh_1}F_T|^2]-D_X[|F_T|^2]\big)\frac{dv}{v^2}.
 \end{split}                                                       \tag{4}
$$
首行等于 $4T k_X(T;\beta)-D_X[F F'']$，其中导数是质量导数。核对去掉质量上截断。首项用 Schwartz 衰减，参考尾平方用正积分逐段放开。末项在 $v=0$ 以对称差和固定 $T$ 下的 Schwartz 图二阶导数控制。远端用下面的精确公式。

奇延拓后对高斯作 Fourier 变换，或在自由方程中直接微分，得
$$
 \begin{gathered}
     z=\beta+iT,\qquad B_v=1+4ivz,\\
     e^{-ivh_1}F_T(M)= B_v^{-3/2} M e^{-zM^2/B_v}.
 \end{gathered}
$$
沿实 $v$ 从零点连续选支。因为 $\Re(z/B_v)=\beta/|B_v|^2$，故
$$
       D_X[|e^{-ivh_1}F_T|^2]=A_{\sigma_{-\log |B_v|}X}(\beta)
$$
由 $D_{\sigma_u X}[g]=e^u D_X[g(e^u M)]$。此值一致有界，即使先作质量上截断也有同一上盖。令 $t=4Tv$，则 (4) 末项除以 $4T$ 等于
$$
    \frac1{2\pi}\operatorname{pv}\int_\mathbb R
       \frac{A_{\sigma_{-\log |1-t+i\beta t/T|}X}(\beta)-A_X(\beta)}{t^2}dt .
$$
$u\mapsto A_{\sigma_u X}(\beta)$ 有各阶一致有界导数，直接用谱线性上盖即可。$|t|\le1/2$ 先取对称二次差，其余部分由有界性控制。于是可送 $T\to\infty$，单点 $t=1$ 无影响。以 $|1-t|=e^{-u}$ 换元，两支的 Jacobian 连同分母之和恰为 $\cosh u/\sinh^2u$。零点处一侧的截断相对另一侧只差二次小量，故主值不变，得 (3)。这也证明 (1) 的非负性。

## 零值给单枚整锥等号

若 (3) 的右边为零，只需这一枚 $F$ 来使用[截锥群比较](comparison.md#截锥群的比较)。具体地，对 $F$ 乘外部任意紧支光滑窗 $\chi(b,k)$，$b$ 离零。在该稿 (5) 用时间 $T=L/(2b)$，另有与 $M$ 无关的共同相位。于是 (7) 的单纤维左端至多
$$
       C\int |\chi(b,k)|^2 L^{-1}\mathscr L_X(f_{L/(2b)})
                                                    \,\frac{db\,dk}{b},
$$
由 (3) 趋零。参考完整群的极限仍在单纤维成立，因为奇 Schwartz 函数的自由演化在紧时间段上保持 Schwartz 拓扑。由整锥图连续函数演算和 $t=0$ 的测试，得到该稿 (2) 对全部 $\chi(b,k)F(M)$ 成立。由群作用保范数，
$$
          e^t D_X[|F(e^t M)|^2]=D_X[F^2]\qquad(t\in\mathbb R).
$$
所以 $\int M^2e^{-sM^2}dD_X(M)$ 是常数乘 $s^{-3/2}$。Laplace 唯一性及无零质量使 $D_X$ 为常数乘 $dM$。进一步，群律给同一结论 (2) 于 $F$ 的全部伸缩。它们张成稠密，因为若 $h\in L^2(dM)$ 与全部 $M e^{-s M^2}$ 正交，对 $M\bar h(M)dM$ 先加一份固定高斯阻尼，再用 Laplace 唯一性。故得整份剪切的几何化。在零密度时可由 $J_t=0$ 直接取 $Z=0$，以下只看正密度。

## 用一条轨道的闭包

在上述几何化的单枚 $X$ 上，用[局部剪切场及压缩楔](subnet.md#生成剪切的局部场)到该页 (4)，即得整锥群在剪切生成的子空间内几何地伸缩 $\kappa$。令
$$
       u_p=J_w\frac{pM}{M^2+p^2},\qquad
       B_{p,q}(X)=\langle\Lambda u_p,\Lambda u_q\rangle
                                                   \qquad(p,q>0).
$$
单枚内部的伸缩给 $B_{ap,aq}(X)=a^{-1}B_{p,q}(X)$。再用不同切线之间的单位换元，$D_X$ 和全部 $B_{p,q}(X)$ 沿 $X$ 所在轨道不变。

这些量在轨道的闭包中仍相同。质量谱用 02 [光线连续性](../../20261211-ising-c4-02-entropy/infinite/continuity.md)中的二点谱连续性。为避免假定二次位置矩连续，对 $B_{p,q}$ 用
$$
  B_{p,q}
    =\frac{2}{q^2}\langle \mathscr R(q) u_p,N_q\rangle
                    -2q\left\langle u_p,
                              J_w\frac{M(M^2-3q^2)}{(M^2+q^2)^3}
                          \right\rangle .
$$
这里用奇部公式和横反射。第一项的 $\mathscr R(q) u_p$ 在正行以 $z=iM$ 写为真分式，极点只在 $z=\pm p,-q$，负行以 $-z$ 代 $z$。因此它是 $v_a$ 在 $a=\pm p,q$ 处及有限阶参数导数的实线性组合，重合点可直接作部分分式。$\langle v_a,N_q\rangle$ 的连续性由 02 光线连续性 (1) 让一槽或两槽去零得到。确实 $Z-Z_r=v_r$ 的普通范数为 $O(\sqrt{|r|})$，另一端已乘 $\nu(q)$ 的范数一致有界。参数导数用有限差商与有理波高阶导数的一致上盖。第二项只需谱连续性。于是也有 $\mathcal G_X(1)$ 在该闭包中恒定。

在同一闭包中，每个固定 $T$ 的 $\mathscr L_X(f_T)$ 都相同。因为此时谱共同平坦，可由[正损失比较 (3)](comparison.md#逐条位置投影的正平方)把第一项直接换成常数乘 $\|r f_T\|^2$。余项是长度内积，按正弦截锥上盖可用 $e^{-p r}$ 在线性组合中逼近，按 $\|f\|+\|r f\|$ 的图即可。其稠密性可先逼近紧支光滑函数，再令 $y=e^{-r}$ 对 $f(-\log y)/y$ 作多项式逼近。故由 $B_{p,q}$ 恢复所需内积。

以 $X$ 的长时间经验测度的弱极限在闭包内取一份伸缩不变概率。若 $Z_X\ne0$，则[单条零值排除](single.md)给整个闭包上 $\mathcal G(1)>0$，从而在这份概率下 $B>0$，亦可由单调式的积分上盖直接看出。此时[高频下盖 (1)](subnet.md#结论)适用。其证明在不变概率上不需无穷测度的端点平衡，所有有界差的积分自动消失。另一方面，取 (3) 的同一质量波，
$$
 \begin{aligned}
       f_T(r)&=(2z)^{-3/2}r e^{-r^2/(4z)},\\
       \left|\int_0^\infty r^{1/2+i\xi} f_T(r)dr\right|^2
          &=|z|^{-1/2} e^{-\xi\arg z}
                                      |\Gamma(5/4+i\xi/2)|^2 .
 \end{aligned}
$$
第一式直接由正弦变换得到。$-2T\le\xi\le-T$ 时，第二式由 Stirling 上下界至少为 $c_\beta T$，因为 $\pi/2-\arg z=O_\beta(T^{-1})$。在该概率上用[正损失比较 (4)](comparison.md#逐条位置投影的正平方)，
$$
       \frac{\mathscr L_X(f_T)}{4T}
          \ \ge\ c'_\beta T^{-2}
                 \int_{-2T\le\xi\le-T}e^{\pi|\xi|}d\tau(\xi)
$$
中的 $\tau$ 为该概率的奇部正谱。右边下极限严格为正，与 (3) 的零值相反。因此 $Z_X=0$。逆向若 $Z_X=0$，由[单条判别的正弦交织](single.md)得谱平坦且 $\mathscr L_X(f_T)=0$，故 (1) 全证。

## 去掉校正的读法

反设 $k_X(\infty;\beta)\le0$ 对所有 $\beta>0$ 成立。按 (1) 有 $\Psi_X(\beta)\ge0$。取 $a(t)=A_{\sigma_t X}(1)$，由单位换元 $a(t)=e^{3t}A_X(e^{2t})$。于是
$$
             \mathcal L a(t)=
             \operatorname{pv}\int_{\mathbb R}
                 (a(t+u)-a(t))\,\frac{\cosh u}{\sinh^2 u}\,du\ge0
                                           \qquad(t\in\mathbb R).
$$
此函数连续。取非负光滑紧支 $\chi$ 在零点邻域为一，$\chi_R(t)=\chi(t/R)$。对称核换位后
$$
 \left|\int\chi_R\,\mathcal L a\right|
      \le\|a\|_\infty\|\mathcal L\chi_R\|_1
      \le \frac{C}{R}\|a\|_\infty\|\chi''\|_1
                  \int_{\mathbb R} u^2\frac{\cosh u}{\sinh^2u}du .
$$
这里对称二次差给出右边。故 $\mathcal L a=0$，即 $\Psi_X(\beta)=0$ 对所有 $\beta$ 成立。应用 (1) 得 $Z_X=0$，证 (2)。最后 $k_{\sigma_t X}(\infty;1)=e^{3t}k_X(\infty;e^{2t})$，由 $T$ 与 $M^{-2}$ 同量纲直接得到。故对所有切线只用单位参数即足够。

**边界。** 本稿的单调时间是逐枚切线内部的质量平方演化时间。没有把它视作切线之间的伸缩时间。高频下盖只在已经产生闭包内不变概率后使用，不先对可能发散的单纤维压力交换伸缩极限和中心积分。

