# 首态梯度的径向能量与精确通量

ising-10，Lacia。采用 07 [水平乘子 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)、[首态连续 (2)](../../20261211-ising-c4-07-radial-comparison/ground/strong.md)和 t16y [位置梯度 Fourier 表示 (1)](../../20261211-scale-rigidity/lacunary/trap.md)及其候选输入。t16y 在讨论中告知其组内独立得到用带指数修正的比较函数作单调的版本。这里用一维精确解，目的是从非负通量积分读取[整场选择的壳条件](shell.md)。本页没有使用磁长度的上界。

## 规范

固定一枚实际切线 $Y$，工作在去常数空间。记半径一的递增单位首态为 $v$，$(A+C)v=\lambda v$，$C=D^*|y|^2D$，$A=D^*D\ge p=|\mathbf P|$。$\lambda$ 在 $(1,\infty)$ 的共同紧段中。将 $D v$ 作水平酉 Fourier 变换，在极坐标半径 $p$ 处把角变量及标记内变量一起看作 Hilbert 向量 $\Phi(p)$，常数归入角测度，准确约定为
$$
 \begin{aligned}
    \langle v,A\,\mathbf1_{p\in I}v\rangle
                           &=\int_I p\|\Phi(p)\|^2\,dp,\\
    \langle v,\mathbf1_{p\in I}v\rangle
                           &=\int_I n(p)\,dp,\qquad
                                0\le n(p)\le\|\Phi(p)\|^2 .
 \end{aligned}                                                      \tag{1}
$$
第二行先对正半轴用谱锥。零频处若有质量，第一行在零点给零，故只可能在真空，已排除。$\Phi$ 在正紧段上有连续版本，因为 $\nabla\widehat{D v}$ 平方可积。以下取这个版本。角导数 $\partial_\varphi$ 用固定标架，未扣除内指标随角转动的代价。

对实 $\lambda$ 在上述紧段，有共同的 $p_0>1$ 和正函数 $U=U_\lambda$，满足
$$
          (p U')'=(p-\lambda)U,\qquad
             U(p)=e^{-p}p^{(\lambda-1)/2}(1+O(1/p))
                         \quad (p\ge p_0).                          \tag{2}
$$
令 $\delta=(\lambda-1)/2,\ U=e^{-p}p^\delta w$。直接代入得 $(e^{-2p}p^\lambda w')'=-\delta^2e^{-2p}p^{\lambda-2}w$。令 $w(\infty)=1$，取
$$
       w(p)=1-\delta^2
            \int_p^\infty e^{2q}q^{-\lambda}
                       \int_q^\infty e^{-2u}u^{\lambda-2}w(u)\,du\,dq .
$$
积分算子在上确界范数下代价 $O(1/p_0)$，故取 $p_0$ 足够大即有唯一有界解，$w'=O(1/p^2)$，$w\ge1/2$。相同迭代对 $\lambda$ 连续。无需将 $U$ 延到零点。

## 非负三项

在 $p\ge p_0$ 定义
$$
       Z=\Phi/U,\qquad m_Y(p)=\|Z(p)\|^2,\qquad
       \mathcal E(p)=p U^2\|Z'\|^2+
           p^{-1}\|\partial_\varphi\Phi\|^2+
                     \lambda\big(\|\Phi\|^2-n(p)\big).
$$
则
$$
 \boxed{\begin{aligned}
    (p U^2 m_Y')'&=2\mathcal E\ge0,\\
    -m_Y'(p)&=\frac{2}{p U(p)^2}\int_p^\infty\mathcal E(q)\,dq,\\
    m_Y(p)&=m_Y(\infty)+
        2\int_p^\infty\mathcal E(q)
                         \int_p^q\frac{du}{uU(u)^2}\,dq .
 \end{aligned}}                                                     \tag{3}
$$
因此 $m_Y$ 非负、非增，有与 $Y$ 无关的一致上盖。最后一行的 $m_Y(\infty)$ 还不能丢掉。

确实以任意实光滑径向紧支乘子 $j(p)v$ 测本征式。$D$ 交织水平平移，乘子保型域，取实部得到
$$
 \int\left[pj\|\Phi'\|^2+\frac j p\|\partial_\varphi\Phi\|^2
             +\frac{p j'}2(\|\Phi\|^2)'
                         +pj\|\Phi\|^2\right]dp
                       =\lambda\int j n\,dp .
$$
故 $(p(\|\Phi\|^2)')'/2$ 等于上式其余三项的密度减 $\lambda n$。代入 $\Phi=UZ$，用 (2) 消去零阶项和交叉项，正得 (3) 首行。特别 $p U^2 m_Y'$ 局部绝对连续，$m_Y$ 是 $C^1$。此通量若在某处严格正，此后 $m_Y'$ 至少是 $1/(pU^2)$ 的正常数倍，故 $\int p U^2 m_Y\,dp$ 发散，矛盾。通量极限若严格负，$m_Y$ 终将变成负数。因此极限为零，积分得到后两行。共同上盖只需在 $p_0$ 处用一维 Sobolev 和首谱的统一上盖。

也可以用 $Z$ 的**长度**作同样的比较。在 $m_Y>0$ 的开集上令 $z=\sqrt{m_Y}$，$W=Z/z$。分布式有
$$
      (pU^2 z')'=pU^2 z
       \left[\|W'\|^2+p^{-2}\|\partial_\varphi W\|^2
          +\frac{\lambda}p
              \left(1-\frac{n}{\|\Phi\|^2}\right)\right] .          \tag{4}
$$
这是在首行中扣去 $pU^2(z')^2$。不要求 $Z$ 在每处非零，用于整段时取 (3)。例如在 $m_Y$ 非零且 $\lambda$ 已知的半径带上，(4) 将长度衰减与方向变化分开。

## 原始观测

由首态水平转动不变，$P$ 为任一固定方向的水平动量时有
$$
    \|e^{\theta P}v\|^2
       =\int_0^\infty I_0(2\theta p)n(p)\,dp,\qquad
      I_0(x)=\frac1{2\pi}\int_{-\pi}^\pi e^{x\cos u}\,du .           \tag{5}
$$
这里 $0\le\theta<1$。在 $p\ge p_0$，右侧可用 $U^2 m_Y$ 代替 $n$ 作上盖。反向没有逐半径的精确等号。定义 $m_Y$ 的能量壳只用真面的一次物理能量，无需预设 $v$ 在单磁空间内，也没有对磁质量谱假定密度。它可改写成 $\langle v,A\,\mathbf1_{p\in[p_*,p_*+h]}v\rangle/h$ 在 $h\downarrow0$ 的极限除以 $p_* U(p_*)^2$。
