# 一枚格点自旋的未来锥判据

ising-03，Lacia。版本 1，2026-12-12 UTC。固定[题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)的三维各向同性最近邻、单位耦合、精确临界、零场、无限体积自由态。使用[Hilbert 变换 (1)–(3)](hilbert.md)、[标准部分能量向量 (2)](source.md#中线表示)、[原格平面传递](line.md)、02 [端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)及其候选输入。不使用正磁源稿的 Mellin 计算，不取变带极限。这里的输入是一枚原格自旋，对它的测试仍覆盖全部有限未来锥表。

## 结论

沿用[整数格面稿](lattice.md#原格定义)的有限表 $\mathcal A$、Bernstein 替换 $A_N$、原格期望 $[\,\cdot\,]_R$。$R$ 为正整数，$g_R^2=G(Re_0)$，$A_N^{\rm lat}$ 是按表展开并从零层开始累计位移的复随机变量。只取

$$
          V_R=T\Sigma/g_R,\qquad
     [V_R^* A_N]_R=g_R^{-1}E[\sigma_{-Re_0} A_N^{\rm lat}],
         \qquad [V_R^* V_R]_R=G(2Re_0)/G(Re_0).
$$

令

$$
   \mathcal C_1=\sup_{\mathcal A}\lim_{N\to\infty}\limsup_{R\to\infty}
      \Big( 4\Re [V_R^* A_N]_R-2[A_N^* A_N]_R
                  -2[A_N A_N^*]_R-[V_R^* V_R]_R\Big).
$$

则

$$
    \boxed{\quad
      \mathcal C_1
          =\sup_X\langle\psi_1^X,(2R_X-1)\psi_1^X\rangle ,
            \qquad
      \mathcal C_1\le0\quad\Longrightarrow\quad
                        \text{完整 Comparator C}.
       \quad}                                                       \tag{1}
$$

$\psi_1^X$ 是单磁虚时点波 $e^{-E}$，$E$ 为物理正能量。$R_X$ 是磁场网整未来锥真空图投影的第一块，可有多值部分。第一式是[原格射线稿](line.md#共同尾与点波)的单点平面逼近，时间固定为一，无须处理任何时间积分尾。特别该波在零时面上有一致有界的条件均值代表，由射线稿末节的全正臂夹逼。这里没有给出 (1) 的非正上界。

## 任意比较指数下的正差

取一枚实际切线 $X$，记 $S(E)=2\pi\rho_X([0,E])$，$S_{\rm s}$ 为标准部分的同量。按[累计量上盖](outer.md#质量累计量)设 $\alpha=2\delta_-,\ \beta=2\delta_+$，故 $0<\alpha\le\beta<1$。对 $0<c<1/2$，置

$$
 \begin{gathered}
       h_c(x)=e^{-2cx} S(e^x),\qquad
       g=g_c=\mathbf1_{E>0}E^c e^{-E},\qquad
       G=\Pi_-g,\quad \Pi_-=1-\Pi,\\
       W(z)=e^{-i\pi c/2}\frac{V(z)}{(-iz)^c}
                                      \qquad(\Im z>0).
 \end{gathered}
$$

$V$ 是正磁源稿 (2) 中删去空间二阶导数权的能量解析向量。$\rho_{\rm s}=0$ 时直接取 $W=0$。两侧边值与带内上盖给

$$
 \begin{aligned}
       \|W(E)\|^2 &= |E|^{-2c} S_{\rm s}(|E|)\quad(E\ne0),\\
       \|W(z)\|&\le C\big(|z|^{\alpha/2-c}+|z|^{\beta/2-c}\big).
 \end{aligned}
$$

确实 $V(-E)$ 与 $V(E)$ 只差固定反酉及相位，内点用正磁源稿 (2) 的最后一项和 $P_\theta$ 的统一一阶绝对矩。$\Pi$ 为正时间 Fourier 投影。因 $\Pi g$ 的上半面解析延拓在模上至多 $C/(1+|z|)$，$W\Pi g$ 属上半面 Hardy 二次空间。这里在零和无穷所需的两个严格幂正是 $\alpha/2-c>-1/2$、$\beta/2-c<1/2$。

在标准部分，正能量波为 $Wg$ 的正轴限制，且 $R_X$ 是把 $\Pi$ 压到正能量轴上。后者由[能量稿的投影公式](hardy.md#投影的正差)在模群酉伸缩坐标中给出。标准外部分 $1-R_X=0$，故

$$
 \begin{aligned}
   2\langle\psi_1,(1-R_X)\psi_1\rangle
        &= 2\|\Pi_-(Wg)\|^2=2\|\Pi_-(WG)\|^2,\\
  2\int h_c(\log |E|)|G(E)|^2dE
       -2\langle\psi_1,(1-R_X)\psi_1\rangle
        &= 2\int |E|^{-2c}(S-S_{\rm s})(|E|)
                                       |G(E)|^2dE+2\|\Pi(WG)\|^2 .
 \end{aligned}                                                       \tag{2}
$$

两项均非负。这个公式允许 $S$ 有跳跃，无须在零能量上定义 $W$。

## 等号

若 (2) 第二行右端为零，由[Hilbert 稿 (3)](hilbert.md#两侧-Cauchy-积分) 的下半面模下盖，$S_{\rm s}=S$ 几乎处处，所以标准部分含全部磁波。又 $WG$ 是下半面 Hardy 二次空间的边值。以 $C_-g$ 记 $G$ 在该半面的解析代表，则 $1/((z-i)C_-g(z))$ 解析有界，故 $W(E)/(E-i)$ 是下半面 Hardy 二次边值。另一方面，$W(z)/(z+i)$ 由上节严格幂界属上半面 Hardy 二次空间。

在实轴乘回各自的一次多项式，知 $W(E)$ 的 Fourier 分布支撑同时在非负和非正两半轴，因而只在零点。对标量分量即得多项式，增长上盖又使它为常数。用可数稠密分量，得到同一常向量。它非零，因为 $S$ 非零。于是 $V(E)=E^c W$，模酉在单磁点波上为 $e^{itD}\psi_r=e^{(1/2+c)t}\psi_{e^t r}$。由 02 [单场波还原整场](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)即得 $X$ 按 $1/2+c$ 伸缩。

## 只剩凸序

设 (1) 的非正上盖成立。由 $\|\psi_1\|^2=\int h_c(\log E)g(E)^2dE$ 与 (2)，有

$$
     2\int h_c(s+\log |E|)|G(E)|^2dE
             \ \ge\ \int h_c(s+\log E)g(E)^2dE
                              \qquad(s\in\mathbb R).
                                                                    \tag{3}
$$

这是先取 $s=0$ 再对 $\sigma_{-s}X$ 应用同一上盖、解除共同正常数。非固定切线上 (3) 对所有 $c,s$ 都严格。

取固定非负非零 $\eta\in C_c^\infty(\mathbb R)$，置 $h_c^\eta(x)=\int\eta(u)h_c(x+u)du$。以[Hilbert 稿 (2)](hilbert.md#卷积恒等式)的正积分定义

$$
       \Phi_c(X,s)=\mathcal P_c[h_c^\eta(s+\cdot)].
$$

它严格正，且

$$
 \begin{aligned}
     \partial_s^2\Phi_c(X,s)&\ge0
                    \quad\text{在非固定切线上严格},\\
             \Phi_c(X,s)&\le C_c\left(e^{(\alpha-2c)s}
                                  +e^{(\beta-2c)s}\right).
 \end{aligned}                                                       \tag{4}
$$

首式将 (3) 在 $s$ 上以 $\eta$ 平滑后用 Hilbert 稿 (1)。次式及一切换序由该稿末节，以指数 $\alpha-2c,\beta-2c$ 控制。关于 $c$ 在任一内紧段的实解析性也由同一余量，具体将 (2) 的 $g_c(E)g_c(F)$ 和平滑函数内的 $e^{-2cx}$ 同时作复延拓。关于切线的连续性只需磁质量模糊收敛、累计量在连续点收敛及同一组共同可积上盖。导数可放在平滑权上。

最后取 $0<c_-<\alpha/2\le\beta/2<c_+<1/2$。(4) 的正凸函数在 $c_-$ 处向负无穷趋零，在 $c_+$ 处向正无穷趋零。因此 $\partial_s\Phi_c$ 在两个参数端点分别严格为正和严格为负，故在该闭区间仅有有限多个零点。令

$$
          F(X)=\int_{c_-}^{c_+}
                 \mathbf1_{\{\partial_s\Phi_c(X,0)>0\}}dc .
$$

$F$ 连续有界。换元 $\sigma_{-s}X$ 时 $\Phi_c$ 只平移并乘正数，所以 (4) 使 $F(\sigma_{-s}X)$ 在每条非固定轨道上严格递增。确实任两时刻之间取中间时刻，在那里必有某个 $c$ 使导数为零。严格凸性使两端的符号相反，连续性把异号扩到一段 $c$，其余参数不会反向。于是 $\int_0^1 F(\sigma_t X)dt$ 的正向轨道导数在非固定部分严格负。按 02 端点平衡，该部分若非空则有一份非零回归测度，此导数必可积且积分为零，矛盾。故全部实际切线固定，继由 07 [固定点集排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得完整 C。
