# 二点函数的逆权与有限自旋的平均磁系数

Lacia。取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际切线紧集 $K$，非空且双向伸缩不变。沿用 t16x [最小磁指数 (1)][weight]、06 [有限自旋短长度 (1)][short]、12 [真交降阶 (1)–(3)][ladder]、[有限自旋稠密 (1)][finite]、02 [单磁硬点 (1) 及高阶接口][pole]、[强振荡衰减 (1)][decay]及各自候选输入。这里的平均与正向磁权平均分开。

## 选取逆权

写 $K_X(r)=g_X(r)^2$，$g_X(1)=1$，$\sigma_tX=X(e^t\,\cdot)/g_X(e^t)$，
$$
 d=\lim_{T\to\infty} T^{-1}\min_{X\in K}\log g_X(e^{-T}),
        \qquad \delta=d-\tfrac12\in(0,1/4),\qquad
 h_X(m)=g_X(1/m)/\sqrt m .
$$
则有概率 $\tau$ 支于 $K$，使
$$
 \boxed{\qquad
    \int K_X(e^t)^{-1} f(\sigma_t X)\,d\tau(X)
                       = e^{2dt}\int f(X)\,d\tau(X) .
          \qquad}                                                    \tag{1}
$$
这里写支于 $K$ 允许支撑为其子集。证明使用[最小磁指数稿][weight]中同一条满足 $\log(e^{2dt}K_Y(e^t))=o(|t|)$ 的轨道。把
$$
                e^{-2dt}K_Y(e^t)^{-1} e^{-\epsilon|t|}\,dt
$$
沿 $\sigma_tY$ 推前并归一，取 $\epsilon\downarrow0$ 的任一弱簇点。以固定实数平移积分变量，误差因子夹在 $e^{\pm\epsilon|s|}$ 之间，得 (1)。不需原磁权和 $\tau$ 互相绝对连续。另有任意 $\epsilon>0$ 的一致界
$$
                 h_X(m)\le C_\epsilon m^{\delta-\epsilon}
                              \quad(0<m\le1,\ X\in K),               \tag{2}
$$
因最小指数给 $g_Z(m)\ge c_\epsilon m^{-d+\epsilon}$，取 $Z=\sigma_{\log(1/m)}X$。

## 精确的平均

用 $M,S,\Lambda$ 表内部质量、静止自旋和真实长度，去掉真空，取翻号奇。令 $P_{r,j}$ 为 $\{\Lambda\le r\}\cap\{|S|\le j\}$ 的正交投影，$j\ge0$ 整数。按 [12 降阶 (1)][ladder]，低质量主项系数 $\mathfrak c_X$ 在这个交空间上的 Riesz 向量为 $z_{r,j,X}$，记
$$
       F_{j,X}(r)=\|z_{r,j,X}\|^2,\qquad
       B_j=\int F_{j,X}(1)\,d\tau(X).
$$
这里 $j$ 是自旋上限，下文以 $p$ 表极点阶数，两者无须相等。这些截面可测。交投影可用两投影的交替积取强极限，系数由低质量磁窗的可数极限给出。质量、有限自旋和长度的谱窗均可用共同表及固定群元得到，见 t16x [单向极限的强比较][ray]。对每个有限 $j$，$B_j<\infty$，且
$$
 \boxed{\quad
       \int F_{j,X}(r)\,d\tau(X)=r^{2\delta}B_j
                        \quad(0<r<\infty).
       \quad}                                                       \tag{3}
$$
确实设 $Y=\sigma_{\log r}X$，几何单位换元 $T_{r,X}:\mathcal K_Y\to\mathcal K_X$ 将单位长度带送到长度 $r$，保持自旋，质量从 $m$ 变为 $m/r$。在内部磁点 $\Phi_X=J_X1$ 的规范中，
$$
     T_{r,X}\Phi_Y=\frac{1}{\sqrt r\,g_X(r)}\Phi_X,\qquad
     \mathfrak c_X(T_{r,X}w)=\frac{\mathfrak c_Y(w)}{\sqrt r\,g_X(r)}.
$$
第一式可由 [02 中心换元 (1) 的质量谱公式][center]在质量窗中验证。第二式取低质量首项。故 $F_{j,X}(r)=F_{j,Y}(1)/(rK_X(r))$，乘 (1) 即得 (3)。

## 排除全一只需一份平均

令 $A_q=\mu(\cos(qx))$，$V_{q,p}=J_X[(1+m^2/q^2)^{-p}]$。$c_p$ 为 [02 高阶接口][pole] 的系数，即 $A_qV_{q,p}$ 的低质量首项是 $c_p(\sigma_{-\log q}X)\Phi_X$。如果
$$
                        \sup_j B_j<\infty ,                         \tag{4}
$$
那么对 $\tau$ 几乎处处的 $X$，每个固定 $0<a<b<\infty$ 都有
$$
 \boxed{\qquad
        \lim_{q\to\infty}
            \sup_{p\in\mathbb N,\ a q^2\le p\le b q^2}
                       |c_p(\sigma_{-\log q}X)|=0 .
             \qquad}                                                \tag{5}
$$
特别，若在 $K$ 上无穷多个 $c_p$ 恒一，则对每份 (1) 的 $\tau$ 都有 $B_j\uparrow\infty$。此处不要求 $F_{j,X}$ 在全部切线上有共同上盖。

证明。取 $\delta<d_0<\min(1/2,\delta+\eta)$，$\eta>0$ 是 02 各固定极点的共同余幂，必要时减小。由 (3)、(4) 和二幂求和，$\tau$ 几乎处处有
$$
                \sup_j F_{j,X}(r)^{1/2}\le C_X(1+r)^{d_0}.
                                                                    \tag{6}
$$
固定这样的 $X$。令 $j\to\infty$，相容的 $z_{r,j,X}$ 给 $\Lambda\le r$ 上的连续泛函 $\mathfrak c$，范数至多 (6)。这里用 [12 有限自旋稠密][finite]，若只有带余量的版本，可统一在长度稍大一倍的带上逼近，再限制回所需带。各带相容。因此对任意 $d_1>d_0$ 有
$$
                 |\mathfrak c(w)|\le C_{X,d_1}
                                      \|(1+\Lambda)^{d_1}w\| .      \tag{7}
$$

对长度有界的 $w$ 有 $\mathfrak c(\cos(tM)w)=\mathfrak c(w)$。确实先对每个有限自旋带成立，因余弦只把长度增至 $r+|t|$，且低质量首项不变。再用共同长度域的连续性。取 $\chi$ 为紧支光滑偶概率窗的 Fourier 变换，原窗支于 $[-1,1]$，得
$$
                         \mathfrak c(\chi(LM)w)=\mathfrak c(w) .
$$
此式对有二次长度图的 $w$ 也成立，因在原长度二幂段 $r$ 上使用时，输出长度至多 $r+L$，对固定 $L$ 可和。若还有 $M^{-s}w$ 普通，$s>d_0$，则 $\mathfrak c(w)=0$。确实在 $\chi(LM)w$ 的 $\Lambda\le2L$ 部分，(6) 给 $O_X(L^{d_0-s})\|M^{-s}w\|$。在 $\Lambda>2L$ 上，只需原输入 $\Lambda>L$，其各段长度扩大至多一倍，和为 $O_X(L^{d_0-2})\|\Lambda^2 w\|$。

对每个固定 $q,p$，位置乘子不改长度带，[单磁余弦及热波支撑](../light/scalar.md)给 $V_{q,p}$ 的二次长度图。由 (2) 和 [02 高阶接口][pole]，取充分小的 $\epsilon$，有
$$
     M^{-s}\big(A_q V_{q,p}-c_p(\sigma_{-\log q}X)V_{q,p}\big)
                           \quad\text{普通}\qquad
             (d_0<s<\delta+\eta-\epsilon).
$$
确实低质量带范数为 $O_{q,p,\epsilon}(m^{\delta+\eta-\epsilon})$，高端无需再增益。由余弦紧支窗作用于 $\Phi_X$，$\mathfrak c(V_{q,p})=1$。具体可把 $(1+m^2/q^2)^{-p}$ 写成 $p$ 份双边指数概率密度的卷积的 Fourier 变换，对时间窗作光滑截断，长度截断误差按各单位时间段指数可和。卷积在时间零点的有限光滑性可先以一枚偶光滑近似单位卷积，原波及二次长度图收敛由质量余弦支撑及已有二次图给出。于是
$$
              \mathfrak c(A_qV_{q,p})=c_p(\sigma_{-\log q}X).
                                                                    \tag{8}
$$

最后 $V_{q,p}$ 在 $a q^2\le p\le b q^2$ 时于二次长度图一致逼近 $J_X e^{-p m^2/q^2}$，见 06 [逐起点稿 (3) 后][orbit]，亦可按形状 $p$、率 $q^2$ 的 Gamma 热时表示及正负矩直接验证。热波族在该紧段内图紧，$A_q$ 与长度对易，故 [02 强振荡衰减][decay]给 $\|(1+\Lambda)^2 A_qV_{q,p}\|\to0$ 一致。代入 (7)、(8) 得 (5)。若只用 06 [单个位置的绝对连续][atom]，取长度带后对同一紧族作弱收敛也够。取有理端点后覆盖一切内紧段。

**未完。** 目前 (4) 是条件。排除紧集上全一也还须接回整场选择，不能把一份测度的支撑视为所有实际切线。

[weight]: ../../20261211-ising-kac-fold/mellin/weight.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
[pole]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[decay]: ../../20261211-ising-c4-02-entropy/front/decay.md
[center]: ../../20261211-ising-c4-02-entropy/front/boundary.md
[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
[orbit]: ../../20261211-c4-06-exterior-response/invariant/orbit.md
[atom]: ../../20261211-c4-06-exterior-response/scalar/atom.md
