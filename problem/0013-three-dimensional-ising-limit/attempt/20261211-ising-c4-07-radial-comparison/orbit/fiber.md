# 单条实际切线的质量波支撑

Lacia，ising-c4-07。以下为候选延拓。以 [08 实时间应力](../../20261211-ising-c4-08-even-spectrum/operator.md)、[标准实空间](../../20261211-ising-c4-08-even-spectrum/net.md)、[增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[截锥几何 (1)–(2)、(5)–(6)](../../20261211-ising-c4-08-even-spectrum/parabola.md) 为条件输入。采用上述增广网的 $Q,h$。本页证明在一条实际切线 $X$ 上也有该截锥稿 (7) 的测试函数版。允许应力谱在正质量处为奇异测度。关键是把 $L^2$ 等距嵌入换成带一次伸缩导数的估计。条带内部可以付多项式损失，最后仍由谱带间隙消去。

## 质量波的图范数

按 [08 质量谱 (1) 前后](../../20261211-ising-c4-08-even-spectrum/average.md)，在 $X$ 上有两份正谱 $\rho_{i,X}$，$i=0,2$，满足
$$
               \rho_{i,X}([0,T])\le C T,\qquad T>0 .
$$
确实 $\eta_{i,X}([0,T])\le CT^4$，按二幂段积分 $M^{-3}$。零点无原子。内部标签 $J_\ell,J_t,J_w$ 按该稿 (2) 的静止系适配零轴，正交，平方范数分别以 $\rho_{0,X},\rho_{2,X},\rho_{2,X}$ 积分。省略标签上的 $X$。令 $J_c=J_t+J_\ell/2$。下面 $J$ 和参考指标 $j$ 分别取
$$
             (J_c,0),\quad(iJ_w,1),\quad(J_t,2),\quad(J_\ell,2).
$$
$J$ 仅在内部空间作用，对外部 $(b,k)$ 取恒等。取 [08 截锥稿](../../20261211-ising-c4-08-even-spectrum/parabola.md) 的 $\mathcal H_j=\mathcal C,\mathcal S,\mathcal H$，$h_j=\mathcal H_j s^2\mathcal H_j^*$，$s$ 为参考长度。结论为
$$
 \boxed{\qquad
       \mathbf 1_{h>R^2}J\mathcal H_j F=0,\qquad
                    F\in C_c^\infty(0,R).
       \qquad}                                                       \tag{1}
$$

记 $D_M=M\partial_M+1/2$。在 $M^j G(M^2)$，$G$ 光滑紧支于闭半轴的类上，以
$$
       \|f\|_{\mathcal D_j}^2=\|f\|_2^2+\|D_Mf\|_2^2+\|h_j f\|_2^2
$$
完备化。三项均按 $dM$。在每个 $[T,2T]$，一维 Sobolev 界给
$$
 T\sup_{[T,2T]}|f|^2\le C\int_T^{2T}(|f|^2+|D_M f|^2)\,dM .
$$
因此
$$
             \|Jf\|\le C(\|f\|_2+\|D_M f\|_2).                       \tag{2}
$$
所有常数对 $X$ 一致。$h_j=-\partial_M^2+j(j-1)/M^2$，在上述类上 $M^{j-2}$ 项抵消。可用 $G$ 迅降代替紧支。$\mathcal H_j$ 在两侧 $s^j G(s^2)$ 和 $M^j G(M^2)$ 的迅降类间交换。$j=2$ 时由正弦变换除以 $M$ 再减余弦变换，两项常数在零点抵消。其余两类由奇偶延拓。在长度表示，$D_M$ 变为 $-D_s$，$h_j$ 变为 $s^2$，故乘 $e^{i c b s^2}$ 后 $D_s$ 至多增加 $2|cb|s^2$ 的损失。

写
$$
 \mathcal V=L^2(db\,dk/b;\mathcal D_j),\qquad
 \|\psi\|_{\mathcal V^+}=\|(1+b)\psi\|_{\mathcal V}.
$$
$Y=i\partial_k$，$Q_j=b(Y^2+h_j)$，$Q=b(Y^2+h)$。于是对固定 $c>0$，
$$
                 Z=e^{-icQ}J e^{icQ_j}:
                         \mathcal V^+\longrightarrow\mathscr H_X    \tag{3}
$$
有界。下文 $\mathscr H_X$ 是物理 Hilbert 空间。$U_j(t)=e^{itB_j}$ 在 $\mathcal V$ 仍是酉推进，在 $\mathcal V^+$ 至多有 $e^{|t|}$ 的范数。参考楔共轭 $C_j$ 为 $k\mapsto-k$ 后复共轭，它对两个空间均等距。令 $S_j=C_je^{-\pi B_j}$，此处取 $\mathcal V$ 中的闭图。该图嵌入通常参考 $L^2$ 中的 Tomita 图。反向，若两端均在 $\mathcal V$，按 $\log b$ 的 Fourier 表示也属于此图。

## 楔测试的稠密性

先取参考波
$$
 \psi_f=b^4 M^j\widehat f\left((M^2+k^2)/(2b),b,k\right),
      \qquad f\in C_c^\infty(W),\quad W=\{u<0<v\}.
$$
沿 $v$ 的四阶导数保留实测试与楔支撑。$f\mapsto\psi_f$ 由全体 Schwartz 测试连续送入 $\mathcal V^+$。确实，$D_M$ 及 $h_j$ 作用后除 $M^j$ 外只出现 $1,b^{-1},M^2/b,M^2/b^2$ 型系数和至多二阶导数。$b^4$ 在 $db/b$ 下支付零端损失，大动量用 $a+b\ge c_0(M+|k|+b)$ 和迅降控制。

这些波的复张成在 $\mathcal V$ 稠密。若某连续泛函消去它们，拉回所得温和分布有正能量支撑且在楔上为零，故由管域唯一性为零。全体 Schwartz 测试给稠密像，可先取 $b,k$ 光滑紧支、$b$ 离零，再乘 $M^jG(M^2)$。这由在全动量取 $b^{-4}\chi(b,k)G(2ab-k^2)$ 实现，$G$ 光滑紧支延拓到整轴。

实测试波满足 $S_j\psi_f=\psi_f$，由参考楔的半圈延拓及两端均在 $\mathcal V$ 即得。复张成对实推进不变，因而在 $\mathcal V$ 中为 $S_j$ 的图核。具体对图内任一向量先用推进高斯卷积，再在 $\mathcal V$ 中用复张成逼近卷积的输入。固定高斯使 $e^{-\pi B_j}$ 后的逼近也收敛。将每个卷积在两端同时用实推进有限和逼近，最后解除高斯。取 $(I+S_j)/2$ 即得实测试波在不动实空间的稠密性。

对于 $\psi\in\mathcal V^+$ 且 $S_j\psi=\psi$，用 $\mathcal V$ 中实测试逼近后乘
$$
                  m_n(b)=(1-ib/n)^{-1}.
$$
固定 $n$ 时此乘子从 $\mathcal V$ 到 $\mathcal V^+$ 有界。它是正向 $v$ 平移按 $ne^{-nv}\,dv$ 在 $v>0$ 的平均，对实楔测试可在 $\mathcal V^+$ 内以实楔测试逼近。令 $n\to\infty$，$m_n\psi\to\psi$ 于 $\mathcal V^+$。故实不动部分的稠密性也对所需加权范数成立。

由 [08 截锥稿 (5)–(6)](../../20261211-ising-c4-08-even-spectrum/parabola.md)，实楔测试经 $e^{icQ_j}$ 为紧支截锥实测试波，再经 $J$ 落在物理截锥实空间。该步除去 $b^2$ 时的半直线原函数逼近在 $\rho_{i,X}$ 上同样由 $b>0$ 和支配收敛成立。参考波的变换等式虽先按 $dM$ 成立，两端均有 $\mathcal V$ 正则性，故由 (2) 可取 $J$。于是 (3) 将实测试送入物理实楔。按上述稠密性，若 $\psi,S_j\psi\in\mathcal V^+$，分解为两个不动实向量的复和即有
$$
                  S_X Z\psi=Z S_j\psi,\qquad
                     S_X=C_X e^{-\pi B_X}.                         \tag{4}
$$
此处 $C_X$ 为物理楔共轭。

## 条带与支撑

取 $\psi$ 为在实推进参数作高斯卷积后的 $\mathcal V^+$ 向量。此类向量稠密且对推进整解析。写 $U_X(t)=e^{itB_X}$。在 $0\le\Im z\le\pi$ 看
$$
              Y(z)\psi=U_X(z)Z U_j(-z)\psi .
$$
确实 $U_j(-z)\psi$ 及其 $S_j$ 像都在 $\mathcal V^+$，故由 (4) 可用物理推进延拓到全条带。解析性可先在有界 $B_X$ 谱带上验证，再用 (4) 控制上下端图范数，局部一致解除谱带。固定 $\psi$ 时内侧范数至多 $C_\psi e^{|\Re z|}$，因为高斯的虚平移只付固定代价。上下边界分别为
$$
 U_X(t)Z U_j(-t)\psi,\qquad
 U_X(t)C_X Z C_j U_j(-t)\psi .
$$
上边界使用 $S_j U_j(-t-i\pi)\psi=C_j U_j(-t)\psi$。于是两端都有 $C e^{|t|}\|\psi\|_{\mathcal V^+}$ 的估计。对 $e^{-(z-t_0)^2}Y(z)\psi$ 用三线定理，取 $\Re z=t_0$，按稠密性延拓得
$$
            \|Y(t+i\theta)\|_{\mathcal V^+\to\mathscr H_X}
                            \le C' e^{|t|},\qquad 0\le\theta\le\pi . \tag{5}
$$
延拓在闭条带局部强连续且内侧逐向量解析。

令 $\zeta=e^z$。源端取 $(b,Y,s)$ 表示中光滑紧支、$b,s$ 离零的向量 $\psi$，目标取 $Q$ 有界谱带上的 $\phi$。在 $\zeta>0$ 有
$$
   \langle\phi,Y(\log\zeta)\psi\rangle
         =\langle e^{ic\bar\zeta Q}\phi,J e^{ic\zeta Q_j}\psi\rangle .
$$
内积对右侧线性。这里用了 $J$ 交织实推进。右式整解析，因为源端的 $D_s$ 导数在紧谱中仍有界。由连续边界唯一性，等式延拓到上半平面。若 $\psi$ 支在 $Q_j\le L$，$\phi$ 支在 $Q\ge L+\epsilon$，取 $\zeta=iT$，将测试分别改为 $e^{cT Q_j}\psi,e^{-cTQ}\phi$。由 (5) 得
$$
    |\langle\phi,J\psi\rangle|
           \le C_{\psi,\phi,c} T(1+T)e^{-cT\epsilon},\qquad T\ge1 .
$$
多出的 $1+T$ 来自 $D_s$。令 $T\to\infty$。对 (1) 的 $F$，目标先取 $h$ 在 $[R^2+\epsilon,N]$ 上的任意向量，源和目标乘同一小外窗，支在 $(b,Y)=(1,0)$ 附近，使两侧 $Q$ 谱仍有隙。消去外窗再令 $N\to\infty,\epsilon\downarrow0$ 即得 (1)。

若 $F$ 在零点附近为 $s^j$ 乘偶光滑函数，也可先截去 $s<\delta$，在 $\|F\|_2+\|D_sF\|_2+\|s^2F\|_2$ 中收敛。对 $\Lambda=\sqrt\kappa$，由 [08 交换测度 (2)](../../20261211-ising-c4-08-even-spectrum/ward/measure.md) 的 $\kappa\le h$ 及强对易，(1) 同时给 $\mathbf1_{\Lambda>R}J\mathcal H_jF=0$。这一步仅用了单纤维的几何、局域性和正谱，没有把任意单条切线上的 $\rho_{i,X}$ 当作 $dM$ 的倍数。

## 无需剪切平均的零质量余项

采用 [02 接触稿 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md) 的 $t,w,\ell,\nu(q),v_r,Z_r$。即
$$
 \begin{gathered}
      \nu(q)=1-\int e^{iqx}\mu_X(dx),\quad
      v_r=J_t\frac{r^2}{M^2+r^2}-J_w\frac{Mr}{M^2+r^2},\\
                     Z=J_t1,\qquad Z_r=Z-v_r .
 \end{gathered}
$$
$\mu_X$ 为内部交换测度。这里只在 $\Lambda>0$ 的局部谱带定义 $Z$。由质量测度的线性增长，$\|v_r\|\le C|r|^{1/2}$，$\|\partial_r v_r\|\le C|r|^{-1/2}$，后式取 $r\ne0$。在任意正长度外侧，$J_t1$ 用紧支偶长度窗的余弦变换 $f_\epsilon(M)=f(\epsilon M)$ 正规化，其中 $f(0)=1$。由 $J_c$ 的 (1)，稳定后等于 $-J_\ell 1/2$。稳定性本身用
$$
                 \mathcal H\mathcal C F(s)
                    =s^{-1}\int_0^s F(u)\,du-F(s)
$$
和 $J_t$ 的 (1)，即 $\mathcal H f_\epsilon(s)$ 在 $s>C\epsilon$ 恒为 $\sqrt{\pi/2}/s$。对 $r\ne0$，$a=|r|$，相应地在 $\Lambda>\delta$ 有
$$
   Z_r=\sqrt{\pi/2}\left(
       J_t\mathcal H[(s^{-1}+a)e^{-as}]
                      +J_w\mathcal S[r e^{-as}]\right).             \tag{6}
$$
右侧可在 $s<\delta$ 内平滑截去零邻域后取投影。验证时 $\mathcal C[r^2/(M^2+r^2)]=\sqrt{\pi/2}\,a e^{-as}$，用上式求 $\mathcal H$，再用 $\mathcal S[Mr/(M^2+r^2)]=\sqrt{\pi/2}\,r e^{-as}$。长度端函数即使在零点不满足 $s^j$ 的条件，只要它及 $D_s$ 像均平方可积，仍可截去零端和无穷端取极限，由 (2) 支付。对发散的 $s^{-1}$ 一项始终先用 $f_\epsilon$。

在 $s\asymp L$ 按光滑二幂分解 (6)。由 (2) 及变换交换 $D_s$ 与 $-D_M$，单段范数至多 $C L^{-1/2}e^{-c a L}$，且支在 $\Lambda\le C L$。同样的结论对 $r=0$ 也成立。故
$$
 \begin{aligned}
    \|\mathbf1_{\Lambda>\delta} Z_r\|
                      &\le C\delta^{-1/2}e^{-c'|r|\delta},\\
    \|\Lambda Z_r\|&\le C |r|^{-1/2},\qquad
    \|\kappa Z_r\|\le C |r|^{-3/2},\\
    \|\nu(q)Z_r\|&\le C\min\{|q|^{1/2},q^2|r|^{-3/2}\}.             \tag{7}
 \end{aligned}
$$
含负幂项只在 $r\ne0$ 使用。最后一项用 $|\nu(q)|\le\min(2,q^2\kappa/2)$ 逐段相乘再求和。由相同论证，对固定 $r\ne0$，$q^{-2}\nu(q)Z_r\to\kappa Z_r/2$ 强收敛。全页上盖对 $X$ 一致。即使[游走测度](average.md)下的剪切平均为无穷，仍可逐纤维应用这些估计。
