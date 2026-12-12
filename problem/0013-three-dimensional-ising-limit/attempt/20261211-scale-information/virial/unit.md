# 一枚固定正时间上的位移响应积分

ising-04，Lacia。固定 [题定模型](../../../problem.md) 的实际三维磁切线族，取 [单位压强流 (1)–(7)](../gradient/flow.md) 的单位 $P_X(1)=1$。写 $P_X(t)=P(X,X;t)$。采用 [相对位移谱](../relative/spectrum.md)、[仿射界 (2)](../relative/affine.md)、[高质量界 (7)](../relative/short.md)、[局部连续性 (1)–(4)](../relative/continuity.md)、[不变平均 (1)–(4)](../relative/average.md) 及其所引的候选前提。特别，反向推出完整 C 使用 07 端的 [非定常轨道平均 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md) 及消漂，不要求不变测度有限。

## 判据

对每个 $t>0$，取 [两切口 (1)–(3)](response.md) 的一维时间核，令
$$
    R_t(s)=R_{E,t}(s)+\tfrac43 R_{P,t}(s)
            =\tfrac12\int m e^{-ms}\big(d\chi_{E,t}+\tfrac43d\chi_{P,t}\big),
           \qquad s>0 .
$$
$R_t'$ 只微分距离。任取一个预定 $c>0$。下式中第一项只需**一枚固定正时间**，再在剂量上积分，第二项只用两个固定压力的逆值，
$$
 \begin{aligned}
     B(X)
        &=\frac23\int_0^\infty
             \left[2R_t(1)+\frac{\log P_X(t)}{3}
                             (R_t(1)+R_t'(1))\right]
                                      \frac{dt}{tP_X(t)},\\
     Q_c(X)&=\frac{\log P_X^{-1}(e^{3c})-\log P_X^{-1}(e^{-3c})}{6c}.
 \end{aligned}                                                       \tag{1}
$$
该积分绝对收敛。则
$$
 \boxed{\quad
    \text{完整 Comparator C}
       \quad\Longleftrightarrow\quad
             B(X)+Q_c(X)\ge1
        \quad\text{对每条单位压强的实际磁切线 }X .
       \quad}                                                       \tag{2}
$$
亦可把 $Q_c(X)$ 换成 $1/P'_{X,-}(1)$。对每条已有尺度律的切线，两版均取等。时间一可换成任意给定的常数 $s_0>0$，相应地将 (1) 第一式中的 $R_t(1),R_t'(1)$ 分别换成 $s_0 R_t(s_0),s_0^2 R_t'(s_0)$。

这是[反向伸缩的充分条件 (3)](../relative/affine.md) 的另一种比较。它没有给出 (2) 的右端。不能从谱质量为正推出 (1) 中含对数权的符号。

## 谱的归一和连续性

让 $E_X=tP'_{X,-}(t)|_{t=1}$，$e_X,p_X$ 是本切线在剂量一上的两份谱总量，$v\in\mathbb R$。置
$$
        l_X(v)=\frac{2e^v R_1(e^v)}{E_X},\qquad
        b_X(v)=2l_X(v)+v l_X'(v).
$$
为简化记号，$e^v$ 中的 $e$ 是自然对数底。存在 $\delta>0$，在紧切线族上一致有
$$
         |l_X(v)|+|l_X'(v)|+|b_X(v)|\le C e^{-\delta|v|}.           \tag{3}
$$
确实，$1\le E_X\le C$ 由凸性与压强连续性。两份谱总质量一致有界，由 [仿射稿 (6)–(7)](../relative/affine.md) 的紧支二次型上盖及 [谱稿 (2)](../relative/spectrum.md)。这里的证明只要求局部得分的一致矩和快速尾，直接给两枚乘子在零点的二阶导数上盖。时间大时，谱的负矩一致有界，因 [Hankel 构造](../relative/spectrum.md#fourier-乘子与镜面) 中的正时间核有一致快速尾，故 $sR_1(s)$ 和 $s^2R_1'(s)$ 也有一致快速尾。时间小时，[高质量界 (7)](../relative/short.md#正谱的逐档上盖) 给每份 $\chi([M,2M])\lesssim M^{4\beta-3}$，$M\ge1$，$\beta<3/4$。在该稿用半径 $r=1/M$，碰撞界和局部输入上盖只用归一族的共同参数。二幂求和即给 $O(s^{3-4\beta})$，故有 (3)。

各固定 $v$ 下，上述读数是 Borel 函数，且在任意尺度协变切线处连续。具体地，若 $X_i\to X$ 且 $P_X$ 在一可微，则压力的凸性给 $E_{X_i}\to E_X$，[双层连续性](../relative/continuity.md) 给输入的局部弱收敛。对任一固定盒中的光滑紧支速度，$p_D$ 及其一阶强导数在白噪下各固定有限次平均收敛。逐阶磁矩核在互异位置连同所需导数收敛，用统一的 [分离核 (1)](../../20261211-conformal-locality/stress/kernel.md)、紧性和分布极限唯一性。碰撞处的共同平方可积包络与各阶求和按 [固定盒微分](../../20261211-conformal-locality/stress/local.md#微分)，同页倒数矩也统一。因此该盒内得分有同样的收敛。用 [速度局部化 (3)](../relative/spectrum.md) 即得 $M$ 在紧支测试上收敛。利用快速尾将速度按单位片分割，得乘子逐点收敛。各份谱通过低、高两端上一段的质量界一致紧，按 [谱式 (1)](../relative/spectrum.md) 与 Stieltjes 唯一性，得到弱收敛，遂得 $l_X,l_X',b_X$ 所需的连续性。Borel 性也可沿有限域逼近和唯一谱识别取得，同 [不变平均稿](../relative/average.md#点态和奇异部分)。尺度协变切线的 $P_X$ 为幂函数，故满足这里的可微条件。

## 沿伸缩轨道搬移

记 $\rho_X(u)=\log P_X^{-1}(e^u)$，
$$
       \sigma_a X(x)=e^{\rho_X(-3a)/2+3a/2} X(e^a x) .
$$
若 $t=e^{\rho_X(3v)}$，则 $P_X(t)=e^{3v}$。以 $Y=\sigma_{-v}X$ 在剂量一计算时，体积密度乘 $e^{-3v}$，质量参数乘 $e^{-v}$。精确地，若 $E_X(t)=tP'_{X,-}(t)$，则
$$
       E_Y=e^{-3v}E_X(t),\qquad
       R_1^Y(s)=e^{-4v}R_t^X(e^{-v}s).
$$
第一式用压强换元。第二式可在固定盒将速度 $u(y)$ 换成 $e^{-v}u(e^v x)$，在 $X$ 的坐标上计算二次型 $M$，再按 [谱式 (1)](../relative/spectrum.md) 和唯一性换质量。也可直接在 [两切口 (3)](response.md) 中变换横向面积及两次平移参数。这给出
$$
         \boxed{\qquad B(X)=\int_{\mathbb R} b_{\sigma_{-v}X}(v)\,dv .\qquad}     \tag{4}
$$
这里 $l_Y'(v)$ 对自变量微分时先固定 $Y$。换元 $dv=E_X(t)\,dt/(3tP_X(t))$ 按局部绝对连续函数使用，凸性和正斜率保证在正紧段双 Lipschitz，故压力角点无贡献。由 (3)，(1) 绝对收敛。

选择 $b_X$ 时保留了零次矩并消掉一次矩，
$$
     \int b_X(v)dv=\int l_X(v)dv=\frac{e_X+4p_X/3}{E_X},
     \qquad \int v b_X(v)dv=0 .                                   \tag{5}
$$
这两式都是一次分部积分。令
$$
               J(X)=\int_{\mathbb R}dv\int_0^v b_{\sigma_{-u}X}(v)\,du .
$$
负 $v$ 时内积分按定向取。(3) 给一致有界和 Fubini。在尺度协变集 $\mathcal F$ 上 $\sigma_{-u}X=X$，故由 (5) 有 $J=0$。由所证连续性，$X$ 趋近该紧集时 $J$ 一致趋零。沿任一轨道，$J$ 局部绝对连续且
$$
             \partial J=(e_X+4p_X/3)/E_X-B(X)                       \tag{6}
$$
按几乎处处及分布两种意义成立。确实，计算 $J(\sigma_a X)$ 时将内区间改成 $[-a,v-a]$，只需对移动端点积分。把 $J$ 中的 $b_X$ 换成 $l_X$ 会保留 (6) 的形式，却未必给出 $J|_{\mathcal F}=0$。在无穷总质量测度上不可忽略此处的边界值。

## 边界项和严格性

反设 C 失败，按 [不变平均 (1)–(4)](../relative/average.md) 在 $\mathcal U=\mathcal K\setminus\mathcal F$ 上取非零伸缩不变 Radon 测度 $\mu$。写 $g(X)=1/P'_{X,+}(1)$，则 $\mu$ 几乎处处有 $g=1/E_X$。该稿 (4) 给局部有限测度恒等式
$$
        \left(1-g-\frac{e_X+4p_X/3}{E_X}\right)\mu
                            =N-\tfrac13\partial g,\qquad N\ge0 .   \tag{7}
$$
其中 $N$ 对 $\mu$ 的绝对连续部分的密度几乎处处严格为正，还含斜率的奇异部分。$\partial$ 表沿流的分布微分。由 [斜率稿 (1)、(8)](../slope.md)，
$$
       Q_c(X)=\frac1{2c}\int_{-c}^c g(\sigma_aX)\,da,\qquad
       Q_c-g=\partial J_c,\qquad
       J_c=\frac1{2c}\int_{-c}^c da\int_0^a g(\sigma_u X)\,du .
$$
$J_c$ 一致有界，趋近 $\mathcal F$ 时趋零，因为 $g$ 在该集处连续，且取了对称平均。由 (6)–(7)，
$$
            (1-Q_c-B)\mu
                  = N-\partial H,\qquad H=g/3-J+J_c .              \tag{8}
$$
若取 $1/E_X$ 代替 $Q_c$，只要将 $J_c$ 置零。

当 (2) 右端成立时，$\partial H\ge N$。由 [不变平均稿消边界所用的两点读数](../relative/average.md#消去导数)，有一个有界连续函数 $G$ 在 $\mathcal F$ 上等于 $g/3$，且对每个 $a>0$，$G\circ\sigma_a-G$ 绝对可积且积分为零。因 $H-G$ 趋近 $\mathcal F$ 时一致趋零，其超过任意固定阈值的部分支在 $\mathcal U$ 的一枚紧集。由 $\partial H\ge N$，$H\circ\sigma_a-H$ 几乎处处非负且在某正测集严格为正。具体地，此差乘 $\mu$ 是 $\partial H$ 沿 $-u$ 推前、$0\le u\le a$ 的积分，先对沿流光滑的紧支测试积分分部，再作局部稠密延拓即可。故 $(H-G)\circ\sigma_a-(H-G)$ 的负部可积。将 $H-G$ 截成 $\operatorname{sgn}(H-G)(|H-G|-\delta)_+$，截后差分的积分为零，正负部在 $\delta\downarrow0$ 时分别单调上升。因负部可积，原差分亦可积且积分为零。因此 $H\circ\sigma_a-H$ 积分为零，矛盾。

反之 C 成立时每条切线都尺度协变，故由 (4)–(5) 与 [仿射稿 (2)](../relative/affine.md)，$B(X)=(E_X-1)/E_X$，且 $Q_c(X)=1/E_X$。时间 $s_0$ 的版本将 $l_X(v)$ 中出现的 $e^v$ 统一改成 $s_0e^v$，其余步骤不变。

**限制。** (2) 是待证符号的固定距离版本，使用每个剂量下的两份相对谱。它没有把 [挖空层的能量方差](gap.md) 与持续耦合的两切口响应作逐时间比较。
