# 逐格同点收缩没有二次对角余项

采用[有限计数标准楔 (2)](inverse.md)、[奇偶自同构](../commutator/parity.md)、[逐原子内相位 (1)、(7)](../global/inner.md)及 cone 分支的[标记表示 (1)–(5)](../cone/module.md)和[保留选中原子 (1)](../cone/resonance.md)。在一枚实际切线上，取有界横向区间 $Z$。可只压到 $N_Z<\infty$ 的条件期望子空间，也可在纯有限原子约化中工作。以下 $\mathcal N,\mathcal N'$ 为所取子空间的标准楔和对楔。$N=N_Z$ 是 $Z$ 内的严格正光向动量原子数，$L=L_Z=\sum_{y\in Z}l_y$，$P=\mathbf1_{\{N=0\}}=\mathbf1_{\{L=0\}}$。允许子空间含有非原子部分。

## 结论

令 $\mathcal P$ 为 $Z$ 的递增细分有限分割，最终分开任意不同点。写
$$
         U_D=(-1)^{N_D},\qquad R_D=(1-U_D)/2
                    \quad(D\in\mathcal P).
$$
对每个固定 $B\in\mathcal N'$ 及 $\xi\in\operatorname{Dom}\sqrt N$，
$$
     \boxed{\qquad
          \lim_{\mathcal P}\sum_{D\in\mathcal P}
                          \|P B R_D \xi\|^2=0 .
          \qquad}                                                   \tag{1}
$$
同样适用于 $B\in\mathcal N$。特别若 $\xi$ 在 $Z$ 内恰有一枚原子，$R_D$ 就是按其位置取第 $D$ 块的正交分解。结论并未把 $P B \xi$ 判成零，因不同 $D$ 的输出可相干相加。

## 以动量分片实现总计数

所用标记空间可以在上述约化楔**重新构造**，只需将各逐原子内相位先限制到该空间，它们仍向内且酉，见[约化标准楔](inverse.md#约化标准楔)。有界 $b$ 带及 $db/b$ 的表示仍有效，因为有限性和纯原子性不变于推进。该构造在取得内相位以后不再要求物理法向平移保持约化空间。

取 $0\le\chi\le1$ 为实光滑偶紧支函数，在零附近取一且在正半轴非增。对 $j\in\mathbb Z$ 令
$$
       \varphi_j(l)=\chi(2^{-j}l)-\chi(2^{1-j}l),\qquad
       S_j=\sum_{y\in Z}\varphi_j(l_y).
$$
每份 $\varphi_j$ 支在正紧段，且 $\sum_j\varphi_j(l)=1$ 对 $l>0$ 成立。用[Schur 实现 (1)–(3)](../cone/schur.md)及[计数导数 (3)–(4)](../cone/leibniz.md)，得到
$$
     F_j=S_j-i\sum_{y\in Z} g_{\varphi_j}(l_y),
      \quad\delta_j,\quad \pi_j,\pi'_j,\quad \mathcal K_j .
$$
以下所有原子和均仅在 $l_y>0$ 处取。直接有
$$
          \sum_{|j|\le m}F_j\to N,\qquad
          \sum_{|j|\le m}F_j^*\to N
                     \quad\text{强于 }\operatorname{Dom} N .       \tag{2}
$$
实部由望远镜和给出。虚部逐原子是 $g_\chi(2^{-m}l)-g_\chi(2^{m+1}l)$ 再取负号，其中 $g_\chi$ 是实轴上对偶延拓的 Hilbert 变换，符号按所引稿 (1)。它光滑有界，零点为零，且无穷远处趋零。可直接把正负半轴拼成 $\pi^{-1}\operatorname{pv}\int_{\mathbb R}\chi(\lambda)/(\lambda-l)\,d\lambda$，近极点扣常数。故整个和的模由 $C N$ 控制，得 (2)。

取直和 $\mathcal K=\bigoplus_j\mathcal K_j,\ \pi'=\bigoplus_j\pi'_j,\ \delta\xi=(\delta_j\xi)_j$，则
$$
               \|\delta\xi\|^2=\|\sqrt N\,\xi\|^2 .
$$
令 $\widetilde V(t)$ 为 $e^{itL}$ 在各标记表示的提升直和，$\widetilde V(t)=e^{it\widetilde L}$。按[保留选中原子 (1)](../cone/resonance.md)对每个动量片，$\widetilde L|_{\mathcal K_j}$ 有严格正下界。这里可直接取位置窗 $Z$ 的原子荷做该证明。具体在该稿 (5) 中若物理 $L$ 小于某个 $q$，则 $Z$ 内任意原子动量至多 $q$，与选在 $l>q+\eta$ 的格极点有固定间隔。其余 (2)、(4)、(6)–(7) 原样成立，无需在 $Z$ 端点有连续性。因此
$$
                 \mathbf1_{\{0\}}(\widetilde L)=0 .                 \tag{3}
$$
这里没有统一于 $j$ 的正谱隙。

## 与逐格奇偶差的核相同

对任意 $B\in\mathcal N'$ 及 $\xi,\eta\in\operatorname{Dom}\sqrt N$，
$$
       \lim_{\mathcal P} \sum_{D\in\mathcal P}
                \langle R_D\xi,B R_D\eta\rangle
                  =\langle\delta\xi,\pi'(B)\delta\eta\rangle .       \tag{4}
$$
先在 $\xi=A\Omega,\eta=C\Omega$，$A,C\in\mathcal N$ 且 $A\Omega,C\Omega,C^*A\Omega\in\operatorname{Dom} N\cap\operatorname{Dom} b$ 时证明。令 $K_\mathcal P=\sum_D R_D$，则 $K_\mathcal P\le N$，逐有限构形最终等于 $N$。因 $U_D$ 在两端实施自同构，有
$$
 \begin{aligned}
  2\sum_D\langle R_D\xi,B R_D\eta\rangle
     ={}&\langle K_\mathcal P\xi,B\eta\rangle
          +\langle\xi,B K_\mathcal P\eta\rangle\\
         &-\langle K_\mathcal P C^*A\Omega,B\Omega\rangle .
 \end{aligned}                                                       \tag{5}
$$
确实 $2R_D B R_D=R_D B+B R_D-(B-U_D B U_D)/2$，最后一项在 $\mathcal N'$，可将 $C$ 移到第一槽。取极限得到以 $N$ 代 $K_\mathcal P$ 的同一式。另一方面[计数导数 (4)](../cone/leibniz.md#正规性和矩阵元)在右侧表示有同式，$K_\mathcal P$ 换成 $F_j$。所需的三个向量在 $\operatorname{Dom}b$ 已足够，因为各项在物理乘子处求导，或按所引稿以光滑卷积取图极限。对 $j$ 求对称部分和再用 (2) 得 (4)。特别没有对 $B\Omega$ 作计数图域假设。

给出满足上述条件的稠密测试。令 $A_0,C_0$ 为正侧 $b$ 平移光滑、推进整解析的楔算子，由单侧光滑卷积后再作 Gaussian 推进即可。取
$$
            A=\Phi_s(A_0),\qquad C=\Phi_t(C_0),
                          \qquad 0<s,t<1/32 ,
$$
其中 $\Phi_s$ 为[计数系数稿](../commutator/degree.md)的保真空收缩，$\Phi_s(A_0)\Omega=s^N A_0\Omega$。它和模群及正向 $b$ 平移共轭交换，在真空上即可核验。故 $A,C$ 仍 $b$ 光滑，上式还给各自真空向量的任意计数幂域。$C^*A\Omega$ 的计数域需另证。由推进整解析，存在 $A_0'\in\mathcal N'$ 满足 $A_0'\Omega=A_0\Omega$，可取 $J\beta_{i\pi}(A_0^*)J$，$\beta$ 为实推进作用。于是
$$
                C^*A\Omega=\Phi_t(C_0^*)\Phi'_s(A'_0)\Omega .
$$
[计数系数 (1)](../commutator/degree.md#结论)给右端在两参数的原点附近有半径至少 $1/16$ 的全纯展开，第 $i,j$ 项只涉及计数不超过 $i+j$ 的层。故在所取参数范围内，该级数乘任意计数幂仍绝对收敛。$b$ 域由 $A,C$ 平移光滑性直接得到。

上述 $A\Omega$ 在 $\operatorname{Dom}\sqrt N$ 图中稠密。事实上固定一枚 $0<s<1/32$，$s^N$ 从 Hilbert 空间有界进入该图，在每个有限层都是严格正标量。$A_0\Omega$ 在 Hilbert 空间稠密即可。两边的配对均受 $\|B\|\|\sqrt N\xi\|\|\sqrt N\eta\|$ 一致控制，故 (4) 得证。

## 对输出作低能投影

对 $t\ge0$，有 $B_t=B^* e^{-itL} B e^{itL}\in\mathcal N'$。因 $R_D$ 与 $L$ 交换，由 (4) 和[标记提升 (2)](../cone/module.md#固定权及目标)，
$$
 \begin{aligned}
    \lim_{\mathcal P}\sum_D
       \langle B R_D\xi,e^{-itL}B R_D\xi\rangle
        &=\langle\delta\xi,\pi'(B_t)\delta(e^{-itL}\xi)\rangle\\
        &=\langle\pi'(B)\delta\xi,e^{-it\widetilde L}
                                           \pi'(B)\delta\xi\rangle .
 \end{aligned}                                                      \tag{6}
$$
反号 $t$ 由共轭得到。用 $P\le e^{-T^2 L^2}$，先固定 $T>0$，把 (6) 对相应的 Fourier 概率密度积分。按 $\|B\|^2\|\sqrt N\xi\|^2$ 支配收敛，(1) 左边的上极限至多
$$
                \langle\pi'(B)\delta\xi,e^{-T^2\widetilde L^2}
                                                \pi'(B)\delta\xi\rangle .
$$
由 (3) 送 $T\to\infty$ 得零。另一侧可用模共轭或交换两端。特别此证明不需要在超积中把不连续的物理零能投影当成提升后生成元的零谱投影。
