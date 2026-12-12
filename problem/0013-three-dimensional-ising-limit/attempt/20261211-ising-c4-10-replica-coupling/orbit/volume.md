# 压力投影的孤立例外要求有限体积

Lacia，ising-max-10。固定[题定模型](../ATTEMPT.md)的一枚实际切线和其增广网。采用[点源 (1)、(3)–(6)](zero.md)及其上游，在翻号奇部分另用 12 [有限自旋交的稠密性 (1)](../../20261212-ising-12-scale-flow/finite.md)、t16w [转动支撑 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)。沿用 02 [零自旋与质量幂 (7)](../../20261211-ising-c4-02-entropy/origin/threshold.md) 的消元法。该稿在选定磁维数的 Bessel 空间工作。这里对一枚实际预解波给出可变权的版本，不设二点幂。

## 结论

只要求[压力局部条件 (1)](leak.md)在一个 $z>0$ 成立，例如单次压力投影 $d(z)=0$。用该稿的 $U=U_z,\ p,\ E(r),\ R$，记 $E=E(0)$，在 $0\le r<R$ 定义
$$
    g(r)=E\exp\left(-\int_0^r E(s)/p(s)\,ds\right),\qquad
    w=p/g^2,\qquad Wf=(f/g)(\Lambda)U .
$$
$W$ 是 $L^2(w\,dr)$ 到普通径向空间 $\mathcal H_U$ 的酉，$g>0$，$Wg=U$。$W1$ 起初只在内紧长度上使用。$w$ 是每份标定一初值在 $U$ 径向线上共同分量的密度，见压力稿 (3)。则
$$
 \boxed{\quad
      \int_0^R w\,dr=\infty
                 \quad\Longrightarrow\quad
                   X\text{ 的整场有尺度律}.
        \quad}                                                       \tag{1}
$$
故若 $X$ 不固定，$C^\circ=W1$ 是普通向量，满足
$$
 \boxed{\begin{aligned}
       C^\circ&\in\operatorname{Dom} M,\qquad
       M C^\circ=k/E,\qquad H C^\circ=s/E,\qquad H=M^2,\\
       \tau(C^\circ)&=m_z/E,\qquad
       \|M C^\circ\|^2=(m_z-E)/E^2>0 .
 \end{aligned}}                                                     \tag{2}
$$
$k,s,\tau$ 沿用点源稿，$H C^\circ$ 按质量型反对偶读。$s$ 非零且无有限自旋上端。因此本分支的 $C^\circ$ 只在正轴内部调和。未排除本分支，也未从原格得到局部条件。特别注意 (1) 只对**共同分量**计数，每份完整初值本来就有无限总量。

## 变权方程

记 $\mathcal V=\operatorname{Dom}M$，$P=WW^*$。由[点源稿 (3)–(6)](zero.md)，对 $v\in\mathcal V$，取 $b_v=W^*v=g a_v$，则
$$
 \boxed{\begin{aligned}
      b_v(0)&=E A(v),\quad b'_v=g j_v,\quad
           \int_0^R w|b'_v|^2\le\|M v\|^2,\\
      \|M P v\|^2&=\int_0^R w|b'_v|^2+
                            \alpha |b_v(0)|^2/E^2,\qquad
                     \alpha=m_z-E .
 \end{aligned}}                                                      \tag{3}
$$
事实上 $\mathcal D(Pv)=j_v U$，且余量向量是 $A(v)k$。这里 $w,w^{-1}$ 在每个 $[0,l],\,l<R$ 可积，$b_v$ 取局部绝对连续代表。

对光滑内紧窗 $f$，$Wf\in\mathcal G$ 且 $\mathcal D(Wf)=Wf'$。可把 $f/g$ 的导数在支撑稍大的内紧段上按 $L^2(p\,dr)$ 逼近，保持两端值零。因为 $1/p$ 在这段可积，积分条件是连续的，且函数一致逼近。用[压力稿 (5)](leak.md)与共同导数乘法式即得。故对 $v\in\operatorname{Dom}H$，
$$
          \int \bar f b_{Hv}w=\langle MW f,Mv\rangle
                         =\int \bar f' b'_v w,
       \qquad -(w b_v')'=w b_{Hv}\quad(0<r<R).                     \tag{4}
$$
此处第一槽消掉了边界项。没有对整个 $P$ 和 $H$ 作交换。

令 $v_y=U_y/m_y,\ y>0$。$m_y=\tau(U_y)$ 趋于无穷当 $y\downarrow0$。用 $\tau(v_y)=1$、$s=Mk$、$\|M v_y\|\le1/\sqrt{m_y}$，
$$
              b_{v_y}(0)\to1,\qquad
                     \int_0^R w|b'_{v_y}|^2\to0 .                  \tag{5}
$$
如果 $\int_0^R w=\infty$，则也有 $\int_0^R w^{-1}=\infty$。否则 Cauchy 使 (5) 的函数在整个区间上一致趋于一，不可能属于 $L^2(w\,dr)$。所以在该分支，任一 $(r_0,R)$ 上的 $b\in L^2(w\,dr)$ 满足 $(wb')'=0$ 且 $\int w|b'|^2<\infty$，必有 $b=0$。先用倒数积分迫使 $wb'=0$，再用体积。

## 去掉自旋消元的质量幂

记 $\Pi_0=\mathbf1_{S=0}$。先取支在 $\Lambda\le l$ 且 $|S|\le n$ 的普通向量 $v$，用一枚逆 Fourier 支半径 $\epsilon$ 的偶 Schwartz 质量窗磨光为 $v_\epsilon$，仍在同一自旋带且 $\Lambda\le l+\epsilon$。可令 $v_\epsilon\to v$ 强。由 02 零自旋稿 (7)，
$$
         H^n \Pi_0 v_\epsilon
             =\prod_{j=1}^n(H-\mathcal J^2/j^2)v_\epsilon,
                    \qquad \mathcal J=MS .
$$
右侧支在原磨光后的长度带内。每一项用余弦有限传播的二阶差商及转动支撑，且各步保质量和转动的所有幂域。$\Pi_0 v_\epsilon$ 自身的长度支撑未知。

在 $(l+\epsilon,R)$ 上，$W^*H^n\Pi_0 v_\epsilon=0$。按 $n-1,\ldots,0$ 的次序，每次对 $H^i\Pi_0 v_\epsilon$ 用 (4)，其径向坐标的源项已经为零，且由 (3) 导数能量有限。因此在无限体积分支每次都得该坐标为零。撤去磨光，再由 12 的稠密性对任意 $\Lambda\le l$ 的向量插入有限自旋逼近，允许任意小的长度放宽，得
$$
       \boxed{\quad
          \mathbf1_{(l,R)} W^*\Pi_0\mathbf1_{\Lambda\le l}=0
                                   \qquad(0<l<R).
              \quad}                                                \tag{6}
$$
这里 $W^*\Pi_0$ 自身有界，完全不需控制随 $n$ 变化的常数。

以 $W$ 送入 (6)，$W^*\Pi_0W$ 保持每个低段，自伴故与全部长度窗对易。又 $W^*\Pi_0 W g=g$，因为 $U$ 是单磁波。$g$ 不消失，故由阶梯窗乘 $g$ 的稠密性有 $W^*\Pi_0 W=1$。因此 $\mathcal H_U\subset\ker S$。点源稿 (1) 的 $s=\Phi-E A$ 也只在自旋零，因为 $A(v)$ 只用 $W^*v$，而 $\Phi$ 是零自旋。用该稿 (2) 得 $s=0$，再用[压力稿 (6) 后](leak.md#回到共同导数)及 t16y [一次取等选择](../../20261211-scale-rigidity/lacunary/saturation.md)证明 (1)。

## 有限体积时

若 $\int_0^R w<\infty$ 且 $\int_0^R w^{-1}<\infty$，用 (5) 的一致收敛，$P v_y\to W1$ 于普通范数。由 (3) 及点源稿 (6)，$M P v_y\to k/E$。若 $\int_0^R w^{-1}=\infty$，取 $0\le f_i\le1$ 在扩大的 $[0,l_i]$ 上为一，再在 $[l_i,d_i]$ 上按 $1/w$ 的原函数降至零，$d_i<R$ 且倒数积分趋无穷。则 $\int w|f_i'|^2\to0$，$W f_i\to W1$。这些 $W f_i$ 在型域，仍把 $f_i/g$ 的导数按 $L^2(p\,dr)$ 逼近并用压力稿 (5)，这次近零取常值，导数内紧支。代入 (3) 及点源稿 (6) 亦得 $M W f_i\to k/E$。由闭性和 $\tau(Pv)=m_z A(v)$ 即为 (2)。对非固定分支 $\alpha>0$，否则已由压力稿识别。

## 证据范围

本端点源稿 Git blob 为 005d8a6983c8，压力稿 0a17c42c3961，共同导数稿 c95145024660。12 的有限自旋、t16w 的转动支撑、02 的消元稿分别为 bb8b5d8b90b8、e27e43c81517、773825c63544。本文是保留这些输入的数学候选，未独立复核整链或作 Lean 核验。单枚结论先只给同一律的尺度性质。逐实际切线取得 (1) 前件后才可接 07 选择与[全格距归约](../../../../../research-task/task/research-swarm/ising/review/uniqueness/README.md)。
