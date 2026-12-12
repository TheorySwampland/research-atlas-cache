# 单磁高斯波的对角压力与全格距选择

ising-03，Lacia。版本 1，2026-12-12 UTC。使用本端[整锥判据](cone.md)和 t16w [单条磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[单条差型](../../20261211-conformal-locality/light/single.md)，02 [对角压力 (1)](../../20261211-ising-c4-02-entropy/glide/diagonal.md)、[截锥模酉 (2)](../../20261211-ising-c4-02-entropy/loss/limit.md)、[对数预解](../../20261211-ising-c4-02-entropy/charge.md)及 07 [整锥标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)的候选输入。单条差型、对角压力、截锥模酉、标准部分四稿的 Git blob 依次为 `a5fdb4085`, `a885f9c46`, `0182759c4`, `af1b6fb6f`。增广网与磁场网的比较取 t16w [磁权稿的单向支撑段](../../20261211-conformal-locality/light/magnet.md#单向支撑与涂抹)。以下只在一条任意实际切线 $X$ 上运算，回到题面时才要求所有 $X$ 的同一符号。

## 判据

按 $G_X(1)=1$ 定标。用增广网的内部质量 $\mathsf M$、真长度 $\Lambda$ 和单磁等距 $J$。记

$$
 \begin{gathered}
 f_z(m)=e^{-z m^2},\qquad
 d_X(f)=\int_0^\infty |f'(m)|^2d\rho_X(m)-\|\Lambda J f\|^2,\\
 \mathcal D_X[\bar f(m)g(n)]=d_X(f,g),\qquad
 H_X[\Phi]=-\frac1{32\pi^2}\mathcal D_X[(m^2-n^2)^2\Phi].
 \end{gathered}
$$

$d_X(f,g)$ 由极化得到，使用分变量偶的 Schwartz 测试。$H_X$ 完全沿用 02 对角稿的分布规范。对 $a>0$ 两个极限都存在于 $\mathbb R\cup\{+\infty\}$，且

$$
 \boxed{\displaystyle
   L_X(a):=\lim_{t\to\infty}\frac{d_X(f_{a+it})}{4t}
     =8\pi^2\lim_{\epsilon\downarrow0}
           H_X\!\left[
           \frac{\epsilon\,e^{-a(m^2+n^2)}}
                {\epsilon^2+(m^2-n^2)^2}\right] .}                  \tag{1}
$$

若对每枚实际切线，仅有 $L_X(1)\le0$，就得到**完整 Comparator C**。因而 C 失败时，必有一条切线在指定的单一 Gaussian 和指定的对角逼近上出现严格正极限。无须压力有点态对角值、在所有二幂质量带上一致可控或在某个对角邻域内为测度。任意一列 $t\to\infty$ 或 $\epsilon\downarrow0$ 都给同一判据。尚未证明此符号。

此外，若一枚实际切线有某个 $a>0$ 使 $L_X(a)<\infty$，则该切线的磁质量谱 $\rho_X$ 在正半轴绝对连续。特别，保留任何非零奇异部分均使该切线每个 $L_X(a)$ 等于正无穷。

## 一个单调量

用 02 旧坐标 $u=t_{\rm phys}-x,\ v=t_{\rm phys}+x$，光向动量 $\alpha,b$ 满足 $4\alpha b=\mathsf M^2+k^2$。令 $B$ 为推进生成元，$Q=b((i\partial_k)^2+\Lambda^2)$。在 $C_s=V_+\cap\{u<s\}$ 的增广网，$s>0$，记 $K_s=-\log\Delta_{C_s}/(2\pi)$。截锥模酉给

$$
              K_s=e^{is\alpha}(B-Q/s)e^{-is\alpha} .
$$

这里在 $e^{-is\alpha}$ 后属于两算子共同域的向量上取期望，来自酉公式的一阶导数。$K_s$ 的期望随 $s$ 非减，因为实图嵌入给第一图块的序，再按对数预解积分即可。

定义

$$
    q_a(t)= t\|m f_a\|^2_{L^2(\rho_X)}
               -\frac{\|\Lambda J f_{a+it}\|^2}{4t}
           = \frac{d_X(f_{a+it})-\|f_a'\|^2_{L^2(\rho_X)}}{4t}.
$$

则 $q_a(t)$ 在 $t>0$ 非减。证明如下。取实 $A\in C_c^\infty((0,\infty)\times\mathbb R)$，波为 $w=A(b,k)J f_a$。计算得

$$
       \langle w,K_s w\rangle
        =\int\frac{db\,dk}{b}
           \left(|A|^2 q_a\!\left(\frac{s}{4b}\right)
               -\frac b s |\partial_k A|^2\|f_a\|^2_{L^2(\rho_X)}
           \right).                                               \tag{2}
$$

确实 $e^{is\alpha} B e^{-is\alpha}=B+s\alpha$ 在此测试上，$\langle B\rangle=0$ 因 $B=-i b\partial_b$ 且 $A$ 实。$e^{-is\alpha}$ 的横向相位导数平方恰消去 $s k^2/(4b)$，与 $\partial_k A$ 的交叉项实部为零。内部只余 $q_a$。在共同域的核验中，任意偶 Schwartz 波 $J f$ 都在 $\Lambda^2$ 域。用 t16w 余弦支撑，将 $\widehat f$ 按二幂频带光滑分割，则每段 $\Lambda^2$ 代价至多相应带宽平方乘普通范数，后者由质量多项式增长及频率快降支付任意逆幂。此论证也给 $q_a(t)$ 的局部连续性，质量微分和固定次参数微分均允许。

在 (2) 取分离的 $A$。令横向波为单位二次范数的越来越宽的伸缩，$\partial_k$ 范数趋零。再令 $b$ 波的平方关于 $db/b$ 集中到任一正点。于是对 $s_1<s_2$ 的比较直接传到两个 $q_a$，证毕。故 (1) 第一极限存在且等于 $\sup_{t>0}q_a(t)$。

## 对角正则化

$d_X(f_{a+it})$ 是

$$
  \mathcal D_X\left[e^{-a(m^2+n^2)}
                         \cos\big(t(m^2-n^2)\big)\right],
$$

因为实结构使核实对称。在 $\epsilon>0$ 时，按 $\epsilon^2 e^{-\epsilon t}/4$ 积 $t>0$。Schwartz 半范数关于 $t$ 至多多项式，故可把积分移入分布。直接化简得

$$
 \int_0^\infty\epsilon^2 t e^{-\epsilon t}q_a(t)\,dt
   =8\pi^2 H_X\!\left[
           \frac{\epsilon\,e^{-a(m^2+n^2)}}
                {\epsilon^2+(m^2-n^2)^2}\right]
                   -\frac{\epsilon}{4}\|\Lambda Jf_a\|^2 .          \tag{3}
$$

左边以 $v=\epsilon t$ 换元，是概率权 $v e^{-v}dv$ 下的 $q_a(v/\epsilon)$ 平均。由单调性及固定正 $\epsilon$ 时的可积性，$\epsilon\downarrow0$ 给 (1) 的第二极限，且 (3) 的右边在该方向非减。需要减去最后一项才能直接使用此单调性。

## 回到单点

用 $K_X^{\rm aug}(r)$ 表增广网的整锥模期望，规范同[整锥稿](cone.md)，不除以点波范数。则有

$$
 \boxed{\displaystyle
    K_X^{\rm aug}(r)
        =\sqrt{\frac{2\pi}r}\int_0^\infty
                b^{-1/2}e^{-2rb}
                      L_X\!\left(\frac r{4b}\right)db .}            \tag{4}
$$

确实 $\psi_r$ 的外波为 $A=e^{-r b-r k^2/(4b)}$，内部为 $J f_{r/(4b)}$。在 (2) 用这个依赖 $b$ 的实内波，推进的期望仍为零，因整个波实。以实光滑 $\chi_n(b)$ 截断，支在正紧带，$0\le\chi_n\le1$，趋于一且 $b\chi_n'$ 一致有界、逐点趋零。$b\partial_b$ 只引入 $b$ 和 $(m^2+k^2)/b$ 的多项式，由正能量阻尼支付，故有 $B$ 的图收敛。以下直接核验 $Q$ 的图收敛。

令 $u=r/(4b)$。固定 $s/r$ 后，用同一枚无量纲 Gaussian 的 Fourier 分带，换为 $m\mapsto\sqrt u\,m$，支撑给每段 $\Lambda^2$ 代价至多 $C u$ 乘频带半径平方。二次范数用质量上盖，故

$$
    \|\Lambda^2 J f_{u(1+i s/r)}\|
          \le C_{s/r}\,u (u^{-\delta_-/2}+u^{-\delta_+/2}) .
$$

乘 $b$ 后 $bu$ 固定，外部 $k$ 的二次积分给常数倍 $\sqrt b$，在零端对 $db/b$ 可积，大端由 $e^{-2rb}$ 支付。横向二阶导数同理，$b\partial_k^2$ 只花 $k/\sqrt b$ 的固定多项式。故 $Q$ 图收敛，(2) 直接成立。最后一项是固定有限常数除以 $s$，第一项对 $s$ 非减，在固定 $s_0>0$ 时绝对可积。令 $s\to\infty$ 即得 (4)。

按 t16w 的质量与长度换元，$X_h=X(h\,\cdot)/\sqrt{G_X(h)}$，$h>0$，有

$$
                   q^{X_h}_a(t)
                 =\frac{q^X_{h^2a}(h^2t)}{hG_X(h)},\qquad
                   L_{X_h}(a)=\frac{L_X(h^2a)}{hG_X(h)} .
$$

所以全体切线的 $L_X(1)\le0$ 推出所有 $a>0$ 的同一非正性。由 (4)，$K_X^{\rm aug}(1/2)\le0$。磁场网的整锥真空图包含于增广网的图，故 $K_X(1/2)\le K_X^{\rm aug}(1/2)$。按[整锥稿的第二条判据](cone.md#判据)得完整 C。

## 有限极限排除奇异质量

若 $L_X(a)<\infty$，取 (2) 中任一非零实外波，右边极限为 $L_X(a)\|A\|^2$。因此 $w$ 属于增广整锥的标准直和部分，即整锥第一图块特征值一空间的正交补。理由是预解积分可先扣除固定 $s_0$ 的期望，若特征值一有该波的非零分量，极限只能为正无穷。

按 07 [整锥内的标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)逐切线的论证，该正交补约化全部平移，整锥标准实空间的模群在此处把平移参数按全部正倍率伸缩。不需有物理几何伸缩群。于是此处任意正质量 Lebesgue 零集 $N$ 的质量谱投影为零。确实每个固定向量在 $e^t N$ 的谱质量对几乎处处 $t$ 为零，按对数质量 Fubini 即可。在可分空间取可数稠密向量的共同满测集，再用模群的伸缩等价还原 $N$。特别上述 $w$ 的质量谱 $\|A\|^2 e^{-2am^2}d\rho_X(m)$ 绝对连续，因权处处正得所述结论。
