# 用外侧测试的角平均降低抛物线矩阶

ising-max-03，Lacia。2026-12-12 UTC。数学候选，沿用[两根轴](turn.md)、[长角锥](horn.md)、[强紧性](compact.md)及[低谱交](band.md)的题定模型、常数约定和全部候选前提（`fc930ba0`）。本页只在原网逐条使用角平均应力。不预设不同光轴上的荷彼此强对易。

## 结论

[强紧性 (1)](compact.md) 和 [低谱交稿末段](band.md#紧预解和缩放) 的矩阶可以降低为
$$
                        \boxed{\qquad p>2-\sqrt2 .\qquad}           \tag{1}
$$
特别，实际磁切线上，物理能量与**两根不同轴的抛物线荷之型和**
$$
                           D+Q_{n_1}+Q_{n_2}
$$
有紧预解。等价的紧性陈述用三项各自的一次期望上盖，不需要共同低谱交。若两根轴保持固定正角距，给定能量门槛时维数有跨切线共同上盖。没有从两个独立的定性谱紧性推出 (1)。

只须处理 $2-\sqrt2<p\le1$、$\mathbf1_{D\le B}z=z$、$\|z\|=1$ 和
$$
                         \sum_{i=1,2}\|Q_{n_i}^{p/2}z\|\le B .
$$
去能带的尾估计见低谱交稿末段，平方根余弦传播适用于任意 $p>0$。由 $G_{n_i}^2\le bQ_{n_i}$ 和相同幺幂分解，[两根轴 (3)](turn.md) 变成
$$
                       \|(U(g)-1)z\|\le C_B |g-1|^{p/2}.           \tag{2}
$$
要证明的是远代数上有限 Lorentz 变换的态差仍有严格幂。不能将 $\|(G-H_{g_r})z\|\le Cr^{1-p}$ 直接用于此处。以下在真空表示内对外部测试后的向量也计一次截断荷。只在小角段上作二次平均。

## 外部测试与整光线荷

固定 $n_i$，角参记为零。$C\in\mathfrak E_R$ 为收缩。取实偶 Schwartz 核 $l$，$\widehat l$ 光滑紧支，在 $[-B_*,B_*]$ 为一，$B_*$ 足够大，依赖 $B$ 和下节有界零旋转段。记
$$
      C_0=\int l(t)\tau_{te_0}(C)\,dt,\qquad
      H_\theta=H_{n_\theta,g_r},\qquad g_r(y)=r g(y/r)
$$
如两根轴稿 (4)。以下 $r=R^\epsilon$，$\epsilon>0$ 最后取充分小。对于任一固定 $d>0$，可以使所有共同固定能带内的单位向量 $v$ 都满足
$$
   \boxed{\quad
       \int_{-1/4}^{1/4}\|[H_\theta,C_0]v\|^2\,d\theta
                                               \le C_{d} r^{-d}.
         \quad}                                                     \tag{3}
$$
同样适用于 $C_0^*$。这里的序为先选 $d$ 再定 $\epsilon$，不是对固定 $\epsilon$ 取任意大 $d$。

证明先在 $D\le B'$ 上将 $H_\theta$ 作法向时间宽 $r^{-M}$ 的磨光 $A_\theta$，$\widehat h$ 如两根轴稿。由 $|g'_r|\le C$、[基面稿 (2) 的单荷计算](../flank/base.md#剖面要先截掉一个谱尾)，固定 $b$ 带上 $\Gamma_a(H_\theta)\le C b$，因而
$$
 \|\sqrt a\, H_\theta v\|^2
     =\Re\langle a v,H_\theta^2 v\rangle+
                          \langle v,\Gamma_a(H_\theta)v\rangle
     \le C_{B'}(1+r^2).
$$
故磨光在该带的像范数误差为 $O_{B'}(r^{1-M/2})$。$C_0 v$ 仍在共同固定能带，因而两槽都可使用。固定足够大的 $M$ 后，[两根轴 (5)](turn.md) 的证明只把固定 $3$ 换为 $M$，仍有某个固定 $r$ 的多项式作系数。将 $A_\theta$ 作宽度 $r^{-M'}$ 的光滑角平均，$M'$ 充分大，则在 (3) 的两个输入 $v,C_0 v$ 上，平方积分误差均为所需任意预定的 $r$ 负幂。这里用的是对任何固定输入的角积分，故不需要 $C_0 v$ 在空间转动下一致连续。

每枚角平均由[两根轴稿末节](turn.md#由应力到外代数)的应力实现，按所需精度可截至 $|t|+|\mathbf x|<R/4$，只须在选好 $M,M'$ 后令 $\epsilon$ 充分小。截后应力与 $C_0$ 在 $|t|\le R/4$ 的卷积部分精确交换。时间尾乘一枚平滑截断后仍在任一固定能量图上花费 $O_N(R^{-N})$，由时间导数移到 Schwartz 核及共同输入能带即得。截后应力的固定图代价至多 $R$ 的固定次幂。将两个截断误差代回，即得 (3)。

## 小角区间中测试同一份导数

在本轴上用宽 $r^{-\delta}$ 的实光滑紧支概率核将 $z$ 按 $e^{isG}$ 卷积，记结果为 $w$，其中 $G=G_{n_i}$、$0<\delta<1$ 充分小。$w$ 和 $G w,G^2 w$ 均在一份共同固定物理能带，且
$$
       \|w-z\|\le C r^{-p\delta},\qquad
       \|G^k w\|\le C_k r^{k\delta}\quad(k=1,2),\qquad
       \|Q_{n_i}^{p/2}w\|\le B .
$$
最后由同轴强交换。也允许先把 $z$ 换成同一零旋转的有界参数段上的 $e^{isG}z$，以上常数统一。$w$ 和 $Gw$ 的旋转模分别由 (2) 及积分表示控制，后一份多付 $r^\delta$。角度 $\theta$ 上取 $w_\theta=U(\mathrm{rot}_\theta)w$，$G_\theta w_\theta=U(\mathrm{rot}_\theta)Gw$。角区间取 $I=[-r^{-m},r^{-m}]$，$m$ 是充分大的固定数。

由 (3) 取 $d>m+10$，以及
$\|H_\theta\mathbf1_{D\le B'}\|\le C_{B'}r$，在 $C_0$ 和 $C_0^*$ 两处先把 $w_\theta$ 换成 $w$，再作归一角平均，得
$$
    \fint_I
       \left(\|[H_\theta,C_0]w_\theta\|^2+
                   \|[H_\theta,C_0^*]w_\theta\|^2\right)d\theta
          \le C(r^{m-d}+r^{2-mp})\le C r^{-4}.
$$
所以可选同一个角使两项范数都至多 $C r^{-2}$。此角可以依赖测试和 $s$。取 $B_*$ 足够大，用 $C_0$ 或 $C$ 读 $w_\theta,G_\theta w_\theta$ 之间的矩阵元完全相同。这些矩阵元与零角之差至多 $C r^{\delta-mp/2}$。因此只需在选出的角估计 $G_\theta$ 的交换子。下文省略 $\theta$，置 $\psi=w_\theta$，$H=H_\theta$，$Q=Q_{n_\theta}$，$G=G_\theta$。由 $\|Q^{p/2}\psi\|\le B$ 和
$$
          |H|\le C\min(rb,\sqrt{bQ})\le
                       C r^{1-p} b^{1-p/2} Q^{p/2},
$$
有 $\|H\psi\|\le C r^{1-p}$。所选角遂给
$$
          \|H C_0\psi\|+\|H C_0^*\psi\|\le C r^{1-p}.               \tag{4}
$$
特别这不是由 $C_0\psi$ 的任何 $Q$ 矩假设推得。

## 只在一个谱尾换槽

令 $\gamma=2-p$，$J={\bf1}_{Q>r^\gamma}$。有 $\|J\psi\|\le C r^{-p\gamma/2}$。$G,H,Q$ 强对易。对 $C'=C_0$ 或 $C_0^*$，
$$
 \begin{aligned}
  |\langle (G-H)(1-J)\psi,C'\psi\rangle|
       &\le C r^{-1}\|Q(1-J)\psi\|
        \le C r^{-1+\gamma(1-p/2)},\\
  |\langle GJ\psi,C'\psi\rangle|
       &\le C\|J\psi\|^{1/2}\|G^2\psi\|^{1/2}
        \le C r^{\delta-p\gamma/4},\\
  |\langle HJ\psi,C'\psi\rangle|
       &\le\|J\psi\|\|H C'\psi\|
        \le C r^{1-p-p\gamma/2}.
 \end{aligned}                                                       \tag{5}
$$
第一行只用 $|y-g_r(y)|\le C y^2/r$。第一、三行指数相同，均为 $1-2p+p^2/2<0$。取 $\delta<p\gamma/4$，再取上述 $m,d$ 及 $\epsilon$。连同 $H$ 的小交换子，零角回代即得对未旋转的 $w$ 及原测试
$$
  |\langle Gw,Cw\rangle-\langle w,C Gw\rangle|\le C R^{-c}.
$$
对 $e^{isG}w$ 一致，故积分及撤去磨光给有限参数零旋转的严格幂态差。按两根轴稿在群上的有界字分解及单位段迭代，得到该稿 (2) 第二行与 (6)，即便 $z$ 本身没有零旋转的一阶导数也可用。

[长角锥稿](horn.md) 的多副本步把 $L^{-1/20}$ 改为 $L^{-p/20}$ 即可，仍有严格幂。共同纵移只需 $q\le C L^{-p/4}$，其余步骤及[整环求和](compact.md#尾与紧性)不变，得 (1)。这一路线尚未给出任意小正矩或定性谱紧的结论。
