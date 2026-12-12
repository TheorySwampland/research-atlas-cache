# 临界热磁波上的全部固定动量多项式

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[临界热磁波 (1)–(6)](heat.md)的实际磁切线、模型和候选输入，另用 t16x [推进与静止自旋 (1)](../../20261211-ising-kac-fold/mellin/boost.md)、[实 Lorentz 换元 (5)](../../20261211-scale-rigidity/traceprobe/tube.md#一组共同光滑向量)及 02 [角嵌入 (3)](../../20261211-ising-c4-02-entropy/front/hankel.md#一份等距变换)。$E,\mathbf p$ 是物理能量动量，$M^2=E^2-|\mathbf p|^2$。$U_t=e^{itK_n}$ 满足 $i[K_n,E]=-\mathbf p\cdot n,\ i[K_n,\mathbf p]=-nE$。固定 $\alpha,\beta$ 如热磁波稿，特别 $1/2<\beta<3/4$。

## 结论

对任意固定齐次多项式 $q(E,\mathbf p)$，次数 $m\ge0$，取 $s$ 充分大，$a>0$ 为固定常数。定义
$$
    w_{s,q}^{a}=s^{-2m-1}e^{(s-a)P} q(E,\mathbf p)\psi_{1/s},
                    \qquad w_s^a=w_{s,1}^a .
$$
$P$ 为共同光荷的谱序上界，$D=(D_1,D_2)$ 是相应 $\log P$ 的推进速度。记 $\mathcal I_S$ 为 $[S,2S]$ 上的 $ds/S$ 积分，$\ell_S=\log(2+S)$。有
$$
 \boxed{\quad
 \mathcal I_S\big\|w_{s,q}^{a}
              -q(-P,-P D)w_s^a\big\|^2
             \le C_{a,q} S^{4\beta-3}\ell_S^{2m+4}
                     \longrightarrow0 .
      \quad}                                                        \tag{1}
$$
这是原物理空间的绝对误差。特别 $q=M^2$ 时两项分别趋零，因 $1-|D|^2\le6(1-4V_0)$。更一般地，$q$ 含 $M^{2j}$ 因子时，逐次还可利用相同估计的局部化版本，见[质量增益](gain.md)。本页先证 (1) 及单磁角读数，不用该增益。

## 一次实倾斜给全部固定阶上盖

对 $t\in(0,1]$，$\lambda\ge0$，$L=\lambda/t$，有
$$
 \big\|\mathbf1_{\{P>\lambda\}} q(E,\mathbf p)\psi_t\big\|
     \le C_q\sqrt{K(t)}\, t^{-m}
               (1+L)^{\beta-1/2+m}\log^m(2+L)e^{-L}.              \tag{2}
$$
先取 $q=(cE+\mathbf k\cdot\mathbf p)^m$，$|c|+|\mathbf k|\le1$。考虑 $|\zeta|<1/2$ 上的向量
$$
     H(\zeta)=\mathbf1_{\{P>\lambda\}}
        \exp[-t((1+c\zeta)E+\zeta\,\mathbf k\cdot\mathbf p)]
                                  X(0)\Omega .
$$
其范数至多 $C\sqrt{K(t)}$。在实直径上，它是一次实推进后的热磁点再作投影。热时为 $t'=t\sqrt{(1+c\zeta)^2-\zeta^2|\mathbf k|^2}$，推进参数的绝对值 $\eta$ 满足
$t'e^\eta=t(1+c\zeta+|\zeta||\mathbf k|)$。由于原 $P\le\lambda e^{-\eta}$ 的谱带被送到 $P\le\lambda$，由热尾有
$$
  \|H(\zeta)\|\le C\sqrt{K(t)}(1+L)^{\beta-1/2}
                                      \exp(-L+C L|\zeta|)
                                  \qquad(\zeta\in\mathbb R).
$$
这里 $t'\asymp t$，常数统一。输入是标量点，故实推进无额外自旋项。

说明复邻域的费用。除去 $C\sqrt{K(t)}(1+L)^{\beta-1/2}e^{-L}$，在上下两个半径 $1/3$ 的半盘上对任一标量单位测试的配对取对数模。圆弧上至多 $C(1+L)$，实直径上至多 $C L|\zeta|$。在 $|\zeta|\le d_0<1/10$ 上，圆弧的调和测度为 $O(d_0)$，直径上 $|x|$ 的调和延拓为 $O(d_0\log(2/d_0))$。后一式可直接用半平面 Poisson 核积分 $|x|\mathbf1_{\{|x|\le1/3\}}$，另加非负圆弧上盖。取
$$
                    d_0=\frac{c_0}{(1+L)\log(2+L)}
$$
得归一后的统一上盖。在零点用 Cauchy 求 $m$ 次导数后除以 $t^m$，给出 (2)。一般 $q$ 由实线性式的幂作有限复张成。

用 (2) 分层积分指数权，任一固定 $a>0$ 有
$$
                  \|w_{s,q}^{a}\|
                         \le C_{a,q}s^{2\beta-1}\ell_s^m .         \tag{3}
$$
具体在热磁波稿 (4) 的积分中多出 $s^{2m}(1+s\lambda)^{2m}\log^{2m}(2+s\lambda)$。乘 $s^{-4m-2}$ 后，$e^{-2a\lambda}$ 可支付剩余的 $\lambda$ 幂。这个上盖也可在 $a$ 的正紧段一致使用。

## 倒热时的导数

下列步骤只求导 $w_{s,q}^a$ 的实参数，不先要求它属于 $E$ 的算子域。对每个固定 $l\ge0$，
$$
         \big\|\partial_s^l w_{s,q}^a\big\|
                       \le C_{a,q,l} s^{2\beta-1-l}\ell_s^{m+l}.
                                                                    \tag{4}
$$
先把 $P$ 截在 $P\le N$，用 $z$ 代替 $s$。在 $\Re z\ge a/2$，$\psi_{1/z}$ 的热时实部为 $(\Re z)/|z|^2$，故 $q\psi_{1/z}$ 有 $C_{a,q}(1+|z|)^{2m+2\beta}$ 上盖，由能量多项式及二点滑动幂即得。$\Re z=a/2$ 上指数权为压缩，正实轴上用 (3) 及紧段的 (2)。以 $a/2$ 为顶点在两个直角域分别用 Phragmén–Lindelöf，得整个右半面的固定多项式上盖，常数独立于 $N$。确实先除 $(1+z)^k$，$k$ 固定充分大。对每个固定 $N$ 整体至多指数一阶增长，小于直角域允许的二阶。可在角平分线方向乘 $\exp(-\epsilon w^{3/2})$，其中 $w$ 是以顶点平移并旋转使辐角在 $[-\pi/4,\pi/4]$ 内的变量。最后撤去 $\epsilon$。

在以实 $s$ 为中心、半径 $s/3$ 的两半盘用两常数定理。直径上是 (3) 的常数倍，圆弧上只有固定多项式损失。在 $|z-s|\le c s/\ell_s$，圆弧调和测度至多 $C/\ell_s$，故仅损失固定倍数。对所有有限谱截断一致，可由谱定理合成局部有界全纯向量，也可先对紧谱测试读弱全纯。Cauchy 即给 (4)。由频率截断时的普通微分，再去截断，
$$
              w_{s,Eq}^a+P w_{s,q}^a
                  =\partial_s w_{s,q}^a+(2m+1)s^{-1}w_{s,q}^a .
                                                                    \tag{5}
$$
因此时间因子的误差范数至多 $C_{a,q}s^{2\beta-2}\ell_s^{m+1}$。这里乘任意固定的 $P$ 幂也可先把 $a$ 减半再用余下的指数阻尼。

## 推进因子及能量上盖

对 $q\psi_t$ 同样有热演化。沿 $\sigma(t)=1/(t+c)$ 采用[热磁波 (3)](heat.md#有界权的微分)的有界权微分，取 $\tau=1/(2S),\ T=1/S,\ c=a/(16S^2)$。此时 $s-\sigma(t)\le a/4$。用 (3) 控制起始加权范数，保留 $e^{-aP/4}$ 后得到
$$
 \begin{aligned}
   \mathcal I_S\|\sqrt E\,w_{s,q}^a\|^2
       &\le C_{a,q} S^{4\beta-1}\ell_S^{2m},\\
   \mathcal I_S\|\sqrt{P(1-4V_0)}\,w_{s,q}^a\|^2
       &\le C_{a,q} S^{4\beta-3}\ell_S^{2m}.
 \end{aligned}                                                       \tag{6}
$$
具体记 $\Phi=e^{\sigma P} q\psi_t$。起始平方范数至多 $C S^{4m+4\beta}\ell_S^{2m}$。积分后换元 $ds/S=s^2|dt|/S$，乘 $s^{-4m-2}$，第一行得到 $S^{4\beta-1}$。次行还可除 $\sigma^2\asymp S^2$。余下指数乘子 $e^{-(a-s+\sigma)P}$ 在能量型上有共同上盖，因作为 $Z=\sqrt P$ 的函数有共同的 Schwartz 半范数，应用 02 的相位型上盖作 Fourier 积分。

$t$ 为实热时，原输入 $q\psi_t$ 在一切推进域中。写 $p_n=\mathbf p\cdot n$，$B_n=p_n\partial_E+E n\cdot\partial_{\mathbf p}$。则
$$
       iK_n w_{s,q}^a
         =(s-a)P D_n w_{s,q}^a+
                        s w_{s,p_nq}^a-w_{s,B_nq}^a.               \tag{7}
$$
先在指数权加 $\chi(P/N)$ 的紧截断，链式中多出 $(P/N)\chi'(P/N)$，由 (2) 的指数余量随 $N\to\infty$ 消失。靠近零的函数可用 $Y=\log P$ 的光滑截断再撤掉。其余各项强收敛，闭图给出 (7)。$\psi_t$ 的微分由标量 Lorentz 协变，$iK_n\psi_t=t p_n\psi_t$。

为计费左边，在 (6) 的首行先以 $a/2$ 代 $a$，再写 $w_{s,q}^a=e^{-aP/2}w_{s,q}^{a/2}$。把 $e^{-aP/2}$ 按 $P$ 的宽度一光滑分片，近零保留常数，远处第 $j$ 片在能量半阶图上的乘子代价至多 $C_a e^{-aj/4}$，仍由 Fourier 法。t16x 推进稿 (1) 对每片付 $C\sqrt{j+2}$ 乘能量半阶范数，因 $M\le E$。按三角和闭性，
$$
          \mathcal I_S\|K_n w_{s,q}^a\|^2
                       \le C_{a,q} S^{4\beta-1}\ell_S^{2m}.
$$
将 (7) 除以 $s$，得
$$
 \boxed{\quad
     \mathcal I_S\|w_{s,p_n q}^a+P D_n w_{s,q}^a\|^2
                  \le C_{a,q} S^{4\beta-3}\ell_S^{2m+2}.
       \quad}                                                       \tag{8}
$$
对 $B_n q$ 一项只用了 (3)，因仍为 $m$ 次多项式。$P,D$ 强对易，故逐次用 (5)、(8)，多余的 $P$ 幂用稍小的固定阻尼支付，得到 (1)。

## 整个单磁角带的首项

在 02 的无旋转标架记 $p_\pm=p_1\pm i p_2$，$D_\pm=D_1\pm i D_2$。令 $\mathcal A_{m,\pm}$ 为先投单磁的角波 $e^{\pm i m\phi}$ 再取 02 嵌入，普通角的有号编号按该相位确定。静止自旋为零，嵌入的两指数均为 $m$，有 $m+1$ 行。对 $u>0$，
$$
             L_{u,m,\pm}=e^{uh}\mathcal A_{m,\pm}e^{-uP}
$$
按[热磁波 (5)](heat.md#带支撑的指数共轭)是收缩，也有同样的光滑换元误差。

在物理质量 $M$ 固定时，$p_\pm^m\psi_{1/s}$ 的径向振幅是 $[r(r+2M)]^{m/2} e^{-(r+M)/s}$，其中 $r=E-M$。第 $j$ 行，$0\le j\le m$，由
$$
       \int_0^\infty J_l(2\sqrt{hr})\,r^{l/2}e^{-r/s}\,dr
                             =h^{l/2}s^{l+1}e^{-sh}
$$
得精确式
$$
    (L_{s-a,m,\pm} w_{s,p_\pm^m}^a)_j
       =\binom mj^{1/2}
           \left(\frac{\sqrt{2M}}s\right)^{m-j}
                      h^{(m+j)/2} e^{-ah-M/s} .                    \tag{9}
$$
积分式可由 Bessel 级数或二维 Gaussian 的调和导数验证。所有 $j<m$ 行的平方范数至多
$C_{a,m}s^{2\beta-1-(m-j)}$，因 $M$ 的固定阶带权矩按热质量累积支付。故这些行无须相对归一即趋零。写 $\mathbf e_m$ 为末行的单位向量，对 $f\in C_c^\infty(0,\infty)$，
$$
 \boxed{\quad
  \mathcal I_S\left\|
      L_{s-a,m,\pm} f(P)D_\pm^m w_s^a-
              (-1)^m f(h)e^{-ah-M/s}\mathbf e_m
               \right\|^2\longrightarrow0.
      \quad}                                                        \tag{10}
$$
确实 (1) 在输出前乘 $f(P)P^{-m}$，再由 (5) 式光滑换元上盖与 (3) 支付 $C S^{2\beta-2}\ell_S^m$ 的范数误差，最后用 (9)。允许在两边加 $M\asymp s$ 或任意其他质量投影。还可在左边的 $w_s^a$ 前加[热磁波 (2)](heat.md#读数)的近光速投影。

**范围。** (1) 识别了所有固定动量阶在同一列临界向量上的主项。(10) 固定每一角带，不允许角阶自行随 $s$ 增长。未证明这列向量在原空间有非零有界极限。
