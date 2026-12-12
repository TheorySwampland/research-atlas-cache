# 固定角与有限质量阶的磁谱带交

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[纯时间磁谱带交 (1)–(7)](radial.md)的实际磁切线和上游，另用 02 [四根与 Hankel (3)](../../20261211-ising-c4-02-entropy/front/hankel.md#适配标架中的四个复点)、t16y [普通平移微分不增上端 (4)](../../20261211-scale-rigidity/traceprobe/tube.md#一组共同光滑向量)。以下的常数允许依赖两个固定整数 $\ell\ge0,\ N\ge1$。不假定 $P$ 约化单磁空间。

## 矩阵权

取 $\epsilon=1$ 或 $-1$，$p_\epsilon=p_1+i\epsilon p_2$。物理单磁波的普通角取相位 $e^{i\epsilon\ell\varphi}$，静止自旋为零，$M$ 表质量。令 $\mathcal R^{(\ell,N)}$ 为全部下列振幅有有限物理范数的闭子空间
$$
           p_\epsilon^\ell\sum_{j=0}^{N-1} M^{2j}F_j(E) .
$$
用列 $F=(F_0,\ldots,F_{N-1})^\top$ 表示，其范数平方等于 $\int_0^\infty F(E)^* W(E) F(E)\,dE$，其中
$$
 \begin{gathered}
 W_{jk}(E)=2\pi\int_{0<M\le E}(E^2-M^2)^\ell M^{2(j+k)}d\rho_X(M),\\
 w(E)=2\pi\rho_X([0,E]),\qquad d_j=\ell+2j,\qquad
                         \Delta(E)=\operatorname{diag}(E^{d_j}).
 \end{gathered}
$$
则有矩阵序的双边比较
$$
 \boxed{\quad
          c_{\ell,N} w(E)\Delta(E)^2\le W(E)
                           \le C_{\ell,N}w(E)\Delta(E)^2 .
       \quad}                                                       \tag{1}
$$
上盖直接。下盖将 $F$ 改以 $\Delta(E)F$ 作为系数，在 $M/E$ 的正轴上考察次数至多 $N-1$ 的多项式 $\sum_j c_j(M/E)^{2j}$。由纯时间稿 (1) 的严格正下幂和上幂，可在 $(0,1/2)$ 内取 $N$ 枚互相分开的正紧段，使每段的 $d\rho_X(M)$ 质量均不低于 $c_N w(E)$。具体每个上端 $b$ 配足够小的相对下端 $b/C_0$，再将下一段放在其左侧，取有限步即可。任取每段一枚点，Vandermonde 矩阵在这些点的平方上有共同的正最小奇异值。取各段内模的最小点，且 $(1-(M/E)^2)^\ell$ 有共同正下盖，便得 (1)。这也证明表示唯一、空间闭及其约化能量 $E$。

为简记省去 $(\ell,N,\epsilon)$，以 $\mathcal R$ 表本页的子空间，定义
$$
          \mathcal R_r=\mathcal R\cap P_{r^2}\mathcal H,\qquad
          \Pi_r=\operatorname{Proj}_{\mathcal R_r}\ \text{于 }\mathcal R,
                       \qquad \Pi_r=\mathbf1_{\{\widetilde Z\le r\}} .
$$
以下先证明谱族存在。其重数及能量速度见[矩阵积分核](chain.md)和[矩阵取等](contact.md)。

## 精确支撑

仍以 $\mathcal A_0$ 表核 $J_0(2\sqrt{hE})$ 的酉。对所有 $r>0$，
$$
 \boxed{\qquad
    \mathcal R_r=
       \{F\in\mathcal R : F_j\in L^2(dE),\
           \operatorname{supp}\mathcal A_0 F_j\subset[0,r^2]
                              \quad(0\le j<N)\}.
        \qquad}                                                     \tag{2}
$$
必要性先在良好固定 $M$ 的物理能壳上应用 02 的四根论证。其抽去 $(E-M)^{\ell/2}(E+M)^{\ell/2}$ 后的整函数恰为
$$
                      G_M(E)=\sum_{j<N} M^{2j}F_j(E) .
$$
由同稿 Hankel 嵌入的最高行，$(E-M)^\ell G_M(E)$ 是 $J_{2\ell}(2\sqrt{h(E-M)})$ 在 $h\le r^2$ 上的逆变换。因而
$$
         |G_M(z)|\le C_{r,M}
                  \exp\big(2r|\Im\sqrt z|\big).
$$
确实 $|J_{2\ell}(z)|\le e^{|\Im z|}$ 由角积分，且 $|\Im\sqrt{z-M}|\le|\Im\sqrt z|+\sqrt M$，在 $|z-M|<1$ 另用整性。取 $N$ 个互异的良好质量反演 Vandermonde 矩阵，得各 $F_j$ 在共同大端的整延拓和同一指数型。由 (1) 可取这些质量都趋零，所得延拓在重叠实段相同，故恢复正轴上原各分量。近零用整性，大端用 (1)，得普通二次可积。按[纯时间稿 (2)](radial.md#从交到-hankel-带)的二维径向 Paley–Wiener 论证，逐分量得到右侧支撑。

反向先对 $F_j$ 的 Hankel 原像取紧支光滑径向窗。相应纯时间波已有共同谱带。其物理能量任意阶图有限，故可按 t16y 的 (4) 逐次乘 $p_\epsilon^\ell M^{2j}$，不增 $P$ 的门槛。一般向量逐分量把二维径向 Fourier 原像用支撑半径 $\eta$ 的光滑概率窗卷积。实轴乘子模至多一，逐点趋一，由 (1) 在对应加权空间强收敛。半径只放大 $\eta$ 的固定倍，最后从右取交得到 (2)。

同[纯时间稿的连续谱族](radial.md#连续谱族与评价)，(1) 允许以 $F_j(cE)$、$c\uparrow1$ 从内逼近，故各正端无原子。零端交为零，紧径向窗在每个 $w(E)E^{2d_j}dE$ 空间稠密。于是 $\Pi_r$ 确给一份无原子谱族，且各开区间非零。在固定有限带上，每份 $F_j$ 的普通二次范数均受 $\|F\|_{\mathcal R}$ 的固定倍控制，由普通 Hankel 逆变换先吸收零端的小区间即可。故在每个复点的列评价有界。

## 负能量的评价矩阵

定义 $V_{z,r}:\mathbb C^N\to\mathcal R_r$，$V_{z,r}^*F=F(-z)$，$z>0$。各 $V_{z,r}$ 单射，因为逐坐标可以取在 $-z$ 非零的光滑 Hankel 波。对于 $0<r_0<r_1<\infty$，在 $r\in[r_0,r_1]$ 上有一致的矩阵序比较
$$
 \boxed{\quad
       c\,d_z(r)I\ \le\ \Delta(z)V_{z,r}^*V_{z,r}\Delta(z)
                 \ \le\ C\,d_z(r) I,\qquad
              d_z(r)=\frac{e^{4r\sqrt z}}{z\, w(z)}
                         \quad (z\gg1).
       \quad}                                                       \tag{3}
$$
按 (1) 用直和范数比较各向量评价的对偶范数，故只须证明标量权 $w(E)E^{2d}$ 的版本。乘 $E^d$ 后，向量恰对应于原纯时间带中在 $E=0$ 有至少 $d$ 阶零点的子空间。确实整函数乘多项式至多在二维 Paley–Wiener 上盖增加多项式因子，反向除掉零点后仍同型，实轴两端的可积性均由原权及整性保证。此变换下 $z^d$ 倍的原评价只与新评价相差符号。因此上侧来自[纯时间稿 (6)](radial.md#负能量点的精确数量级)。

下侧仍用该稿 (7) 的 $K_{r,z}$，先修正其在零点的前 $d$ 枚导数。取固定 $d$ 枚型小于 $2r_0$ 的 Schwartz 实轴波 $H_0,\ldots,H_{d-1}$，使 $H_j^{(k)}(0)=\mathbf1_{k=j}$ 于 $k<d$。可取同一枚在零非零、Hankel 原像支在 $[0,r_0^2/4]$ 的光滑窗，乘 $1,E,\ldots,E^{d-1}$，再作下三角消元。由 Bessel 级数和 (7) 首行，
$$
     |K_{r,z}^{(k)}(0)|
          \le C_{k,r_1}\int_0^{r^2} I_0(2\sqrt{hz})\,dh
          \le C_{k,r_0,r_1}e^{2r\sqrt z} z^{-3/4}.
$$
故 $K_{r,z}-\sum_{k<d} K_{r,z}^{(k)}(0)H_k$ 的加权范数仍至多 $C e^{2r\sqrt z}\sqrt{w(z)/z}$。在 $-z$ 的修正项只有固定幂乘 $e^{(2r+r_0)\sqrt z}$，严格小于首项 $K_{r,z}(-z)\asymp e^{4r\sqrt z}/z$。归一化后得 (3) 下侧。固定阶的零点约束没有留下额外的 $z$ 幂。

## 有限维交叉式

设 $T=(1+E)^{-1}$ 乘法。任取 $a>0$，取整函数 $S_a$，$S_a(-1)=1$，普通 Hankel 支撑在 $[0,a^2]$，实正轴为 Schwartz，例如一枚归一化的光滑非负 Hankel 窗。用
$$
             U_a c=\frac{S_a(E)}{E+1}c,\qquad c\in\mathbb C^N .
$$
对 $r>a$，
$$
 \boxed{\quad
         (1-\Pi_r)T\Pi_r
                     =(1-\Pi_r)U_a V_{1,r}^* .
        \quad}                                                       \tag{4}
$$
因 $(F(E)-S_a(E)F(-1))/(E+1)$ 的各分量仍在 (2) 的同一带，由[单重稿的除法](single.md#秩一的交叉块)即可。$(1-\Pi_r)U_a$ 单射，因为 $-1$ 的极点不可去。不同 $S_a$ 的相应列在 $r$ 以外相同，差有可去极点且属 $\mathcal R_r$。因此 $U_a$ 在离开零端后的各谱段上有相容表示。$T\Pi_r$ 仍紧，确实有限能带上按 (2) 的普通二次范数上盖和矩阵权的局部可积性得到 Hilbert–Schmidt 映射，高端用 $T$ 的一致衰减。

**范围。** 每枚固定普通角上这些有限列的总并在全部单磁该角的普通范数中稠密。可先在每个 $E$ 的质量区间 $[0,E]$ 上用 $M^2$ 的多项式稠密性，$|\mathbf p|^\ell$ 只在 $M=E$ 消失，该对角在 $dE\,d\rho_X(M)$ 下为零测，再用可数测试读出正交补为零。此结论没有将有限阶交空间的并认作全空间的固定谱带。
