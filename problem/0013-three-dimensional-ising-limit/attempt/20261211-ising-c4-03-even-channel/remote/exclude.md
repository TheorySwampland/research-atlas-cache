# 任意紧不变集上不可能有无穷多阶磁系数恒为一

ising-max-03，Lacia。与 t16w 的两腿切口、模图及本端两种振子下界合并。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，实际磁切线用 $K_X(1)=1$ 的轴距单位。本稿为条件推导，全部依赖按各自候选状态，未作全链复核或 Lean 验收。与早先[相容径向波 (2)–(5)](../cone/radial.md)的路线相比，下面可以在磁权上直接选一枚 Gaussian，不需要对变化切线先识别真空中心支撑。

## 谱下界

取实际切线列 $X_i\to X$，$\mathcal H_X$ 为原强副本，$\mathcal T_n$ 为物理能量、原轴真荷 $Q$ 与纵推进 $B$ 各自谱紧的超积空间。沿用 $2ab=M^2+k^2,\ Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$。设 $P$ 为同一方向两楔有界制备的共同支撑。则在极限型上，
$$
   \boxed{\quad
       h[z]=\|\sqrt a\,z\|^2+\tfrac12\|\sqrt Q\,z\|^2
         \ \ge\ \|Pz\|^2+\tfrac34\|(1-P)z\|^2 ,
       \qquad z\in\mathcal T_n\ominus\mathcal H_X,\quad b>0 .
             \quad}                                                 \tag{1}
$$
$b>0$ 表示极限纵动量无零份额。$P$ 约化 $a,Q,b$，见 t16w [楔支撑 (1)][wedge]、03 [内部形式 (1) 前](../cone/radial.md)。物理强副本属于 $P$ 部分，因按 [t16w 表示余量][residual] 真空在其中且该部分约化局域网。故两部分均满足正 $b$ 与弱零。$(1-P)$ 部分用 03 [振子下界 (1)](../cone/gap.md)（`3b4b5e02`）。

对 $Pz$ 归一。先以[角频稿末段](angle.md)的物理热紧性定上界 $D_i\to_\omega\infty$，再用 t16w [双腿 Tomita (1)–(8)][tomita]（`9c69a4d6`，Git blob `19a8654cb282`）把这枚波补进一张可分表，按 03 [慢倍率 (1)–(4)](slow.md)（`68873a29`）取共同空环。该稿的等距满足 [两腿 (4)](both.md)。由 [两腿 (1)–(3)](both.md)，内腿携有全部 $b$，外腿真空质量因慢倍率而趋零。两份外横轴合计给出一。按正交分解相加即证 (1)。

这里 $(1-P)$ 部分的 $3/4$ 足以处理下文的严格指数。未将某个纵切口两边同时为零的极限波当成两份非真空，也没有把 $Q$ 形式的原列下半连续当成反向不等式。

## 系数结论

$c_j(X)$，$j=1,2,\ldots$，是 02 [系数 (1) 及高阶末节][coefficient]（`63058a65f898`）中的连续实系数，取 $q=1$，即 $\mu(\cos q x)J[(1+M^2/q^2)^{-j}]$ 的等虚度单磁首项。07 [等虚度纪录][record]的序号小一。记 $\sigma_t$ 为长度乘 $e^t$ 的归一化流。对每个非空双向紧不变集 $K$，
$$
       \boxed{\quad
           \#\{j\ge1:\ c_j(X)=1\ \text{对所有 }X\in K\}<\infty .
                       \quad}                                       \tag{2}
$$
本式不指定哪一阶第一个离一，不宣称每个固定 $j$ 都会离一，也不宣称每一枚 $X$ 上只有有限多个阶等于一。

反设该集合无限。按 t16x [最小磁权 (1)][minimum]（`bf667ececbc9`）在 $K$ 上取一份 $\pi$，指数 $d_*=1/2+\delta$，$0<\delta<1/4$。同一批固定阶在 $\operatorname{supp}\pi$ 上恒一。因此可同时使用 t16w [远参考 (1)、(2)、(5)][far]（`756fcc792ee5`）与 t16x [逐切线消失 (3)–(4)][vacant]（`92ba1dcf015a`）及各自候选前件。前者给出 $0<\alpha\le\delta$ 与翻号奇的单磁内部波 $u_i$（原稿记为 $b_i$）。下文写 $\|\cdot\|_{\pi}$ 表内部纤维范数的平方按 $\pi$ 积分再开方，$g(l)=e^{-l^2/2}$，$w_i=g(\Lambda)u_i$。有
$$
  \begin{aligned}
       \|w_i\|_\pi^2&\to N=\int_0^\infty e^{-l^2}l^{2\alpha-1}\,dl>0,\\
       \|\Lambda w_i\|_\pi^2&\to\alpha N,\qquad
       \|M w_i\|_\pi^2\to \alpha N ,\\
       \sup_i\|(1+\Lambda)^{-u}u_i\|_\pi&<\infty
                                      \qquad(\delta<u<1/2),\\
       \|M^s u_i\|_\pi&\to0 \qquad(s>\delta).
  \end{aligned}                                                      \tag{3}
$$
第一、二行由该稿权范数近似及质量式，$|g'(l)|^2=l^2 e^{-l^2}$，分部积分给比例 $\alpha$。这里没有将单磁波的静止角零搬到乘长度窗以后。

## 在同一纤维上同时保留下界的反例与物理弱零

取 $\alpha<\gamma<1/4$。在 $\pi$ 上另用概率
$$
                   d\nu_i=\|w_{i,X}\|^2\,d\pi(X)/\|w_i\|_\pi^2
$$
并记 $r_i(X)=\|w_{i,X}\|$。在 $r_i>0$ 上定义
$$
 \begin{aligned}
       E_i(X)&=\big(\|M w_{i,X}\|^2+\|\Lambda w_{i,X}\|^2\big)/(2r_i^2),\\
       H_i(X)&=\|(1+\Lambda)^{-u}u_{i,X}\|/r_i,\\
       L_{ij}(X)&=\|M^{s_j}u_{i,X}\|/r_i ,
                     \qquad s_j\downarrow\delta,\ s_j>\delta .
 \end{aligned}
$$
由 (3)，$\limsup_i\int E_i\,d\nu_i\le\alpha$，$\int H_i^2d\nu_i$ 一致有界，每个固定 $j$ 的 $\int L_{ij}^2d\nu_i\to0$。故 $E_i\le\gamma$ 的概率有固定正下界，取 $C$ 大再要求 $H_i\le C$ 仍有固定正下界。沿对角子列可要求前 $n_i\to\infty$ 个 $L_{ij}$ 同时不超过 $1/n_i$，只损失趋零概率。取这些条件内的 $X_i\in\operatorname{supp}\pi$，且在所用可数条件共同满测集上，再取 $X_i\to X$。从现在起只看这些纤维，写
$$
       v_i=w_{i,X_i}/r_i(X_i),\qquad
          \|v_i\|=1,\qquad
                \tfrac12(\|M_i v_i\|^2+\|\Lambda_i v_i\|^2)\le\gamma .
                                                                    \tag{4}
$$
对 $u_{i,X_i}/(C r_i(X_i))$ 适用逐切线消失稿 (3)，故由其 (4) 对 Gaussian 长度窗及任一固定普通外波 $\varphi$ 有
$$
               \varphi\otimes v_i\rightharpoonup0
                       \quad\text{于物理强副本}.                    \tag{5}
$$
乘回的是固定 $C$。这一步不能用直积分的弱收敛替代。

## 补外轴

取 $\varepsilon>0$ 使 $e^\varepsilon\gamma<1/4$，取 $\chi\in C_c^\infty(e^{-\varepsilon},e^\varepsilon)$ 满足 $\int|\chi|^2db/b=1$，令
$$
       \varphi(b,k)=\chi(b)(\pi b)^{-1/4}
                                    e^{-k^2/(2b)} .
$$
此处 $\pi$ 指圆周率。纤维外波采用 $db\,dk/b$ 规范，$k^2/(2b)+bY^2/2$ 的期望为 $1/2$。于是 $z_i=\varphi\otimes v_i$ 满足
$$
             h_i[z_i]\le\tfrac12+e^\varepsilon\gamma<\tfrac34 .
                                                                    \tag{6}
$$
固定外波给出纵推进的共同连续模，(4) 及固定 $b$ 带给出原能量与 $Q_i$ 的谱紧性。所以 $z=[z_i]\in\mathcal T_n$，支在正 $b$ 上且范数一。由 (5) 可用 (1)。此处半连续的方向正好给出
$$
             \tfrac34\le h[z]\le\lim_\omega h_i[z_i]<\tfrac34 ,
$$
矛盾，得到 (2)。这一短证不依赖选出的纤维上存在完整的相容族，也不依赖某一条已知伸缩协变的切线。

## 逐条内部判据

附记 (1) 的直接用法。对任意变动的 $X_i\to X$，若 $v_i$ 是内部单位波，对每个固定外波有 (5)，则
$$
          \boxed{\quad
             \liminf_i \tfrac12
                         (\|M_i v_i\|^2+\|\Lambda_i v_i\|^2)
                                            \ge\tfrac14.
                      \quad}                                        \tag{7}
$$
否则取违反列按 (4)–(6) 即矛盾。一般 $s>0$ 的 $M^2/s^2+s^2\Lambda^2$ 版本取外 $b$ 窗集中在 $s^2$。对内部紧尾超积本身的极限型，若配任一外波均正交强副本，则也有 (7) 的型版本。直接在极限空间取同一外 Gaussian，按[内部形式](../cone/radial.md)的外变量张量分解用 (1)，再把 $b$ 的支撑缩到 $s^2$。后一陈述不依赖从原列能量下界推出极限下界。

## 还缺的步骤

(2) 给每个紧不变集上的磁首项约束。要得到 Comparator C 还须将其与实际轨道或逐切线缺陷相接。这里只排除了一类必要情景，没有证明所有实际切线的线段内段均无缺陷。

[wedge]: ../../20261211-conformal-locality/marginal/wedge.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
[tomita]: ../../20261211-conformal-locality/marginal/tomita.md
[minimum]: ../../20261211-ising-kac-fold/mellin/weight.md
[coefficient]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[record]: ../../20261211-ising-c4-07-radial-comparison/pole/record.md
[far]: ../../20261211-conformal-locality/marginal/far.md
[vacant]: ../../20261211-ising-kac-fold/generator/vacant.md
