# 零静止自旋的局部调和判据

Lacia，`ising-max-02`，2026-12-12。取三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线 $X$，轴距一的二点为一。全篇使用增广网的光面内部空间。下述为有候选前提的数学推导，未复核上游全链，未作 Lean 验证。**仍缺下面 (2) 的消去或 (9) 的等号。**

采用 t16w [单条磁谱及长度支撑 (1)–(2)][mass]（`bb97a01b`）、[转动的支撑性质 (4)][turn]（`9f26d535`）、本端[参考磁波与支撑 (2)–(6)](../scalar.md)（`c3192d8c`）、[硬阈值 (1)–(4)](../loss/threshold.md)（`d1fd14a0`）、12 [有限静止自旋交的稠密性 (1)][dense]（`4f1fd667`）及各稿所列候选前提。使用标量比较选定实际切线时另用 t16w [选择第一步][select]（`bb97a01b`）与[固定点双向长度交织][fixed]（`49e6101b`）。有限自旋时只用逐向量稠密，不要求 06 [短长度 (1)][short]（`aa8b0f2e`）在自旋上有一致常数。该稿只在最后的范数表述中用到，且只用 $j=2$。

## 一条切线

$M,\Lambda,S$ 分别是内部质量、真长度和有号整数静止自旋，$M,S$ 强对易。$J_X:L^2(\rho_X)\to\mathcal K_X$ 是单磁嵌入，$M J_X=J_X m$。在翻号奇部写
$$
      \mathcal U_R=\operatorname{ran}\mathbf1_{\Lambda\le R}
                   \cap\ker S,\qquad \Pi_R^0=\operatorname{Proj}_{\mathcal U_R}.
$$
给定 $0<\delta<1/4$，置 $d=1/2+\delta$，
$$
 \begin{aligned}
      b_\nu(z)&={}_0F_1(\nu;-z^2/4)
                   =\sum_{k\ge0}\frac{(-z^2/4)^k}{(\nu)_k k!},\\
      F_R(m)&=R^{2\delta} b_{\delta+1}(Rm),\qquad
      \eta_R=J_X F_R .
 \end{aligned}                                                     \tag{1}
$$
则 $X$ 整场以 $d$ 伸缩协变，当且仅当
$$
 \boxed{\quad
    \langle\eta_R,M^2 w\rangle=0
       \quad (R>r>0,\quad w\in\mathcal U_r\cap\operatorname{Dom}M^2).
       \quad}                                                      \tag{2}
$$
内积右线性。等价地，$\eta_R$ 到 $\overline{M^2(\mathcal U_r\cap\operatorname{Dom}M^2)}$ 的正交投影为零。这里每一枚输入严格限于零静止自旋。对照 [06 短长度][short] 的 $\mathcal U_{r,j}$，本页的 $\mathcal U_r$ 不允许包含 $S=\pm1,\pm2$。不预设 $K_X$ 是幂律。

$b_{\delta+1}(z)$ 是 $e^{izs}$ 在 $[-1,1]$ 上按归一化 $(1-s^2)^{\delta-1/2}ds$ 的平均，逐项积幂级数即可。特别 $F_R$ 作为 Fourier 变换的支撑预算为 $R$。对 $|z|\ge1$ 的实轴，端点长 $|z|^{-1}$ 的两段直接积分，其余分部一次，得 $|b_{\delta+1}(z)|\le C_\delta |z|^{-\delta-1/2}$。故由质量累计上盖有 $\eta_R\in\mathcal U_R$，先乘支撑预算趋零的偶 Schwartz 近似单位的 Fourier 变换，再由闭性从 $R+\epsilon$ 降到 $R$。同样有 $R\mapsto\eta_R$ 的普通范数连续性。

## 先由标量测试识别二点

(2) 只取 $w=J_X\chi$，$\chi$ 偶 Schwartz、Fourier 支在 $[-r,r]$。由 (1) 对 $R>r$ 微分，用
$\partial_R F_R=2\delta R^{2\delta-1} b_\delta(Rm)$ 得
$$
                 \int m^2\chi(m)b_\delta(Rm)\,d\rho_X(m)=0 .
                                                                    \tag{3}
$$
以下说明这已经足够确定磁谱，特别无需先有质量密度。

对整线偶 Schwartz 函数 $g$，令
$$
     B g(m)=\int_0^\infty g(R)b_\delta(Rm) R^{2\delta-1}\,dR ,
                   \qquad T(g)=\int m^2 B g(m)\,d\rho_X(m).
$$
$b_\delta=b_{\delta+1}+z b'_{\delta+1}/(2\delta)$，故在实轴至多线性增长，允许上面微分。由幂级数，$b_\delta(Rm)$ 是
$-\partial_R^2-(2\delta-1)R^{-1}\partial_R$ 的特征值 $m^2$ 解。把此算子反复移到 $g$ 上，零端的边项为零，因为每次所得函数光滑偶，导数是 $O(R)$。由此 $B g(m)$ 在无穷端有任意阶幂降，各阶上盖由 Schwartz 半范数控制，故 $T$ 连续。

对支离零的偶紧支光滑 $g$，在 (3) 先乘 $g(R)R^{2\delta-1}$ 积分，然后用 $\chi(m)=\chi_0(\epsilon m)$，$\chi_0(0)=1$，Fourier 支在 $[-1,1]$，令 $\epsilon\downarrow0$。前一步由固定 $\chi$ 的快降允许换序，后一步由 $B g$ 的上盖支配，故 $T(g)=0$。于是 $T$ 为零点有限阶偶导数的线性组合。具体可取在 $[-1,1]$ 控制该分布的最高阶 $N$，若 $g$ 在零处至 $N$ 阶均为零，乘以支在 $[-\epsilon,\epsilon]$ 的缩放平台后所有这些阶导数一致趋零，且不改 $T(g)$。一般无穷尾先作光滑截断即可。

代入 $g(R)=e^{-R^2/(4t)}$，$t>0$。固定 $m$ 时按幂级数绝对积分得 $Bg(m)=(4t)^\delta\Gamma(\delta)e^{-tm^2}/2$。故
$$
         \int m^2e^{-tm^2}\,d\rho_X(m)=t^{-\delta}p(1/t)
                                                                    \tag{4}
$$
其中 $p$ 为多项式。左侧受 $C(t^{-1-\delta_-}+t^{-1-\delta_+})$ 控制，$0<\delta_-\le\delta_+<1/4$ 由磁谱稿给出。送 $t$ 到无穷排除常数项，送到零排除二次及以上项。因此 $p$ 只余严格正的一次项。按 $m^2$ 的 Laplace 唯一性、零质量排除及 $K_X(1)=1$，得
$$
     d\rho_X(m)=c_d^2 m^{2\delta-1}\,dm,\qquad
         c_d^2=\frac1{2\pi\Gamma(2\delta)},\qquad K_X(r)=r^{-2d}.
                                                                    \tag{5}
$$

## 反向支撑先取零行

取 $j=\delta-1/2$，$U f=c_d m^j f$，$\mathcal B$ 为 [参考磁波 (3)](../scalar.md#参考磁波)的酉，$L=J_X U^{-1}\mathcal B^*$。$L$ 从参考长度 $L^2(ds)$ 等距嵌入，满足单向支撑 $\mathbf1_{\Lambda>R}L\mathbf1_{s\le R}=0$。此处只需要 (5) 和增广网包含磁测试，正如[选择稿第一步][select]。有
$$
       L[\mathbf1_{s\le R}s^j]=b_*\,\eta_R,\qquad
                 b_*=\frac1{c_d 2^\delta\Gamma(\delta+1)} .          \tag{6}
$$
对 $m^j e^{-tm^2}$ 测试，参考侧按该酉的 Gaussian 式积分；另一侧用 $F_R$ 的幂级数和 Gamma 积分，逐项相同。测试张成稠密。

设 $w\in\mathcal U_r\cap\operatorname{Dom}M^2$。由 (2)、(6)，对 $R>r$ 有 $\int_0^R s^j(L^*M^2w)(s)\,ds=0$。故 $L^*M^2 w$ 在 $(r,\infty)$ 上为零。由质量交织和参考磁波的微分式，
$$
      \left(-\partial_s^2+\frac{j(j-1)}{s^2}\right)L^*w=0
                                   \qquad(s>r).
$$
这里按开区间上的分布读，核验可用 [硬阈值 (4) 后](../loss/threshold.md#硬阈值) 的同一紧支测试。两个解 $s^j,s^{1-j}$ 均不在该尾部的二次空间，故 $L^*w$ 在尾部也为零。以 $\chi_0(\epsilon M)$ 磨光后撤窗，余弦传播至多放宽长度 $\epsilon$，且磨光保持 $S=0$，故这条反向支撑对所有 $\mathcal U_r$ 成立。

## 任意有限自旋的消去

现在允许 $w$ 支在 $\Lambda\le r,\ |S|\le k$ 的真交，$k\ge1$ 任意固定整数。令 $w_\epsilon=\chi_0(\epsilon M)w$。它有任意阶质量图及任意阶 $\mathcal J=MS$ 图，保留自旋带，长度至多 $r+\epsilon$。在同一向量上取
$$
   \boxed{\quad
        y=\prod_{l=1}^k\left(M^2-\frac{\mathcal J^2}{l^2}\right)
                          w_\epsilon
          = M^{2k}\mathbf1_{S=0}w_\epsilon
                       \in\mathcal U_{r+\epsilon} .
        \quad}                                                       \tag{7}
$$
每次作用 $M^2$ 由余弦二阶差商保闭长度带，每次作用 $\mathcal J$ 由 [转动支撑 (4)][turn] 保同一带。每步后仍在余下各图域，两个算子的乘积按联合质量和自旋谱读。最后等号只在整个乘积上使用；单独的 $\mathbf1_{S=0}w_\epsilon$ 未知有相同真长度上盖。

因 $L$ 的像在 $\ker S$ 内，$L^*y=L^*M^{2k}w_\epsilon$。刚证的零行反向支撑给
$$
     \left(-\partial_s^2+\frac{j(j-1)}{s^2}\right)^k
                      L^*w_\epsilon=0
                           \qquad (s>r+\epsilon).
$$
在 $x=\log s$ 换元并乘以 $s^{2k}$ 后是常系数方程，特征根为 $j+2a,1-j+2a$，$a=0,\ldots,k-1$。它们互不相同且全部大于 $-1/2$。因此没有非零的二次可积尾。撤窗后 $L^*w$ 支在 $s\le r$。这一步没有估计逆质量乘子的范数，也无需常数对 $k$ 一致。

由 12 [有限静止自旋交 (1)][dense]，对任意 $\epsilon>0$，$\Lambda\le r$ 的向量可用 $\Lambda\le r+\epsilon$ 的有限自旋向量逼近。用 $L^*$ 有界性再降 $\epsilon$，即得反向支撑。合并单向支撑有
$$
                   \mathbf1_{\Lambda\le r}L=L\mathbf1_{s\le r}
                                       \qquad(r>0).                \tag{8}
$$
按[选择稿第一步][select]得到 $X$ **整场**按 $d$ 伸缩。反向若整场有此尺度律，由[固定点稿][fixed]有 (5)、(8)。于是 (6) 与 $L^*M^2 w$ 支在 $[0,r]$ 给 (2)。为核验最后的积分为零，用参考质量变量的 $J_X[e^{-tm^2}]$ 配 $M^2 w$，再除以 $c_d(2t)^{-\delta}$。长度侧为 $s^j e^{-s^2/(4t)}$ 与支在 $s\le r$ 的向量之配对，$t\to\infty$ 得所求积分。物理质量侧绝对值至多 $C t^\delta\|m^2e^{-tm^2}\|_{L^2(\rho_X)}\|w\|\le C' t^{-1+\delta/2}\|w\|\to0$。

## 单个有界读数

由 [06 短长度 (1)][short]，在 $\mathcal U_R$ 上已有非零有界线性泛函 $c_X(w)$，定义为 $w$ 在 $M\downarrow0$ 的单磁首项系数，作用在 $J_X\chi$ 上给 $\chi(0)$。按任一共同长度带取同一系数。记其 Riesz 代表 $C_R^0$，有
$$
       \langle C_R^0,\eta_R\rangle=R^{2\delta},\qquad
         \|C_R^0\|\le C / \sqrt{R K_X(R)} .
$$
首式由 $F_R$ 零点偶光滑及 06 低带唯一性即可。这个 $C_R^0$ 在内部真交中，和 [物理空间的相容向量](../front/infrared.md)（`ff71aa73`）的相同处是零能首项的对偶性，两个投影不同。

因此 (2) 可等价地用下式替换，同一 $X$ 和同一个 $\delta$ 下要求
$$
       \boxed{\qquad \|C_R^0\|^2\,\|\eta_R\|^2=R^{4\delta}
                                         \qquad (R>0).\qquad}       \tag{9}
$$
若 (9) 成立，二向量共线，而 $c_X(M^2 w)=0$ 对 (2) 中的测试成立。确实 $M^2w$ 仍支在原长度内，且 $M\le t$ 投影范数至多 $t^2\|w\|=o(\sqrt{K_X(1/t)/t})$。反向由 (5)、(8) 知，在 $\Lambda\le R$ 的全部测试上，
$$
  \frac{\langle J_X[e^{-tm^2}],w\rangle}
       {\int e^{-tm^2}\,d\rho_X(m)}
  \ \longrightarrow\
       \frac{2^{1-\delta}}{c_d\Gamma(\delta)}
                  \langle L[\mathbf1_{s\le R}s^j],w\rangle .
$$
这是把 Gaussian 移到参考长度后取 $t\to\infty$。在 $\mathcal U_R$ 上左侧由 06 首项等于 $c_X(w)$ 的极限，低端按 $t^{-1/2}$ 二幂分片、远端由 Gaussian 指数吸收。由 (6) 得 (9)。

若只需几乎处处用单个半径，取 [磁权概率 (1)](../weight.md)（`701caa30`）及其指数 $d$，这里 $\delta=d-1/2$。不预设任何单条二点有幂律。置 $A=c_d 2^{\delta-1}\Gamma(\delta)$，则
$$
 \boxed{\quad
    A^2\int\|C_1^0\|^2\,d\mu-\frac1{2\delta}
        =\int\|A C_1^0-b_*\eta_1\|^2\,d\mu\ge0 .
       \quad}                                                       \tag{10}
$$
确实 $\int d\rho_X\,d\mu=c_d^2 m^{2\delta-1}dm$ 由混合二点和 Laplace 唯一性。于是 $\int\|b_*\eta_1\|^2\,d\mu=1/(2\delta)$ 由参考变换 (6) 的标量积分，且 $A b_*=1/(2\delta)$。两项有限，第一项用 $K_X(1)=1$。在通常可测直积分中，真交投影由两投影交替乘积的强极限取得，$C_1^0$ 可由上式的归一 Gaussian 先投到真交再取弱极限，故可测。这里**先逐切线归一，再取范数平方积分**。若把所有切线的低质量读数先除以混合分母，则还会出现 $K_X(1/t)$ 的二次矩，磁权关系本身不控制其相对大小。

(10) 取等时，几乎处处有单位半径共线。因磁权在伸缩下准不变，可同时在一切正有理倍率上应用。具体地 $Y=X(R\,\cdot)/\sqrt{K_X(R)}$，从 $Y$ 内部空间到 $X$ 的等距换元把 $J_Y f$ 送到 $J_X[f(Rm)]/\sqrt{R K_X(R)}$，且把 $\mathcal U_1(Y)$ 送到 $\mathcal U_R(X)$。故 $\eta_1(Y)$ 送到 $\eta_R(X)$ 的正倍数，零点泛函只差一份正倍数。这给有理 $R$ 处的 (2)，再用 $\eta_R$ 连续性得到一切 $R$，从而 $\mu$ 几乎处处的整场有此尺度律。固定 $d$ 的伸缩律在实际切线集上闭，故结论在支撑上成立。反向若支撑上都有该尺度律，则 (5)、(6)、(8) 及上式 Gaussian 极限给 $A C_1^0=b_*\eta_1$。

## 与全律选择的关系

若每一枚实际切线各有一份固定 $\delta$ 使 (2) 成立，允许 $\delta$ 依赖切线，则按 07 [有限阶共轭][drift]（`9d7e83fb`）及其候选前提排除慢漂移。指定自由态下可用固定非负非零 Schwartz 探针的实际标准差倒数，得到全正实格距的弱收敛、同一非零极限律的全部实 Schwartz 混合矩收敛，任意确定正单位的非零弱子列极限只差正常数。无需纯幂。单份磁权的 (10) 等号只选出其支撑，不推出所有切线的结论。当前未得任何一般切线上的 (2) 消去。可从 $R=1$ 的共线在整个伸缩轨道上是否成立续攻，所需范数已有一致上盖。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[turn]: ../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质
[dense]: ../../20261212-ising-12-scale-flow/finite.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[select]: ../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场
[fixed]: ../../20261211-conformal-locality/light/fixed.md#双向长度交织
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
