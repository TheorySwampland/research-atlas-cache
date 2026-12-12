# 一枚检测尺度上的上盖与两种角宽

ising-10，Lacia。沿用[首态磁点输运](flow.md)，t16y 的[两光动量 (1)–(4)](../../20261211-scale-rigidity/sphere/light.md)、[长段双曲线 (1)](../../20261211-scale-rigidity/sphere/hyperbola.md)、[弱极限 (1)–(7)](../../20261211-scale-rigidity/sphere/residue.md)、[角平均下盖 (1)–(5)](../../20261211-scale-rigidity/sphere/average.md)、[单边检验 (1)–(2)](../../20261211-scale-rigidity/sphere/bound.md)及各稿候选输入。另用 07 [梯度的水平 Fourier 表示 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)与 t16v [推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)。t16y 核过角局域的计划，建议用三项 Gram 控制加权角尾。没有假设同半径公式。

## 对实际切线的结论

固定任一实际切线 $X$。在一列任意趋零的 $s>0$ 上，取
$$
    l_s=\sqrt{s-s^2/2},\qquad r=l_s^{-1},\qquad
    Y=X_{[r]},\qquad \lambda_Y\longrightarrow d<3/2 .
$$
$K_X(1)=K_Y(1)=1$。以下 $v=v_Y$ 是 $Y$ 上半径一的单位递增首态，$\lambda=\lambda_Y$，$P$ 是一轴水平动量，$g_Y=\sqrt{K_Y}$。按 t16y 的规范写
$$
 \begin{aligned}
    Z_\sigma &= e^{(1-\sigma)P}v,\quad
    L_Y(s)=s^{\lambda/2}g_Y(\sqrt s)\|Z_s\|,\\
    \mathcal D_Y(s)&=(2\sqrt2\,l_s^2)^\lambda\|Z_s\|^2
         \frac{2}{\pi}\int_0^{\pi/2}(2\sqrt2\cos t)^\lambda
                                  K_Y(2\sqrt2\, l_s\cos t)\,dt .
 \end{aligned}
$$
这里采用 t16y [有限尺度勘误](../../20261211-scale-rigidity/sphere/bound.md)，用 $l_s^2$ 取代早稿前因子中的 $s$，固定时 $\mathcal D_Y(s)=2^\lambda$ 对每个 $s$ 精确成立。$\mathcal D_Y(s)\asymp L_Y(s)^2$，只用滑动幂。$b(Y)$ 为[带边 (1)](flow.md)的连续实系数。则有
$$
  \boxed{\quad
   \liminf_{s\to0\text{ 沿所取列}}\!
          \big[\mathcal D_Y(s)-|b(Y)|^2\big]\ge0 .
   \quad}                                                          \tag{1}
$$
若下极限为零且达到此下极限的某一子列上 $b(Y)\to b_*\ne0$，则 $X$ 自身的整场有尺度律，且 $K_X(R)=R^{-d}$。特别，在每条 $X$ 上各找到一条 $s\downarrow0$ 的列，使 $\limsup\lambda_{X_{[r]}}<3/2$、$\liminf |b(X_{[r]})|>0$ 以及 $\liminf\mathcal D_{X_{[r]}}(s)/|b(X_{[r]})|^2\le1$，就能接到完整 C。

相对于 t16y 弱极限稿的 (1)，这里**不用检测点以前一段的范数上盖**。列可任意稀。代价是此处只处理末端首谱严格小于 $3/2$ 的列，未证明所需反向界。若有 C，唯一切线的二点指数小于 $3/2$，带边非零，全部检测点均取等。

## 角宽不同的两份向量

取 $s\le \sigma\le u\le1$，满足 $\sigma u=s$，$\sigma<1/2$。这里 $\sigma$ 是中间参数，不作伸缩作用。用 $Y$ 的单位写
$$
 N=(A+P)/2,\quad B_-=A-P,\quad
 x=\sigma N,\quad z=u B_-,\quad y=\sqrt{s}\,k,\quad
 a=\lambda/2,\qquad C=D^*|\,\cdot\,|^2D .
$$
$k$ 是另一轴水平动量。取上述两光动量稿的磁波
$$
        \psi=f(x)D_0(z)g_0(y)\xi(0),\qquad
                  \operatorname{supp} f\subset[c,C_1]\Subset(0,\infty)
$$
和其中允许的固定多项式变体，$g_0$ 是紧支横窗。对任何固定 $m_0>0$ 有
$$
 \boxed{\quad
    |C(\psi,Z_\sigma)|
       \le C_{m_0} g_Y(\sqrt s)\|Z_\sigma\|
                  [u^{3/4}+(\sigma/u)^{m_0}] .
   \quad}                                                          \tag{2}
$$
这里 $C(\cdot,\cdot)$ 表型。增益来自在水平动量角变量上，比磁测试更窄的首态虚移分布。

令 $p=\sqrt{P^2+k^2}$，水平转动的反自伴导数记为 $\mathcal R$。由两光动量稿 (2)，
$$
 \|\psi\|+u^{-1/2}\|C^{1/2}\psi\|\le C g_Y(\sqrt s),\qquad
 \|\mathcal R\psi\|+u^{-1/2}\|C^{1/2}\mathcal R\psi\|
                        \le C\sqrt{u/\sigma}\,g_Y(\sqrt s).          \tag{3}
$$
确实 $\mathcal R P=-k,\ \mathcal R k=P,\ \mathcal R A=0$ 的规范下，
$$
   \sqrt{\sigma/u}\,(\mathcal R x,\mathcal R z,\mathcal R y)
      =\big(-\sigma y/(2u),\ y,\ x-\sigma z/(2u)\big).
$$
磁点是标量，乘积法则后仍是有限份相同支撑条件的窗，$D_0'$ 在两个半面上仍有要求的光滑边界值和迅降。横窗的导数不需要在零处为一，因两侧表示上盖只用固定光滑半范数。转动导数可在磁谱二次空间求出；其落在 $C$ 型域后，按旋转与 $C$ 强交换，原向量也在该型图中可对角度求导。

记 $\mathcal G(F)=\nabla_{\mathbf p}\widehat{D F}$。这是 $C$ 型的等距实现，积分包括角、半径与标记内变量。可取[05 的单点梯度坐标](../../20261211-ising-c4-05/boost/spin.md)，使转动同时作用于动量方向、梯度向量指标和一份固定内空间。将后两项在角度 $\varphi$ 处旋回同一标架，$\mathcal G(\psi)$ 便是取值于半径与内变量二次空间的圆周函数，弱角导数是旋回后的 $\pm\mathcal G(\mathcal R\psi)$。由一维 Sobolev 上盖 $\|F\|_\infty^2\le C\|F\|_2(\|F\|_2+\|F'\|_2)$，
$$
      \sup_\varphi\int_0^\infty\|\mathcal G(\psi)(p,\varphi)\|^2 p\,dp
                       \le C u\sqrt{u/\sigma}\,g_Y(\sqrt s)^2 .      \tag{4}
$$
Plancherel 常数计入上盖。$\widehat{D\psi}$ 自身的同式须把 $u$ 换成 $\sigma^{-1}$，因为 $\|\widehat{D\psi}\|^2=\langle\psi,A\psi\rangle$ 且 $\sigma A=x+\sigma z/(2u)$，角导数后的磁波也只多付此权。这里采用 t16y 对原草稿的更正。

## 首态角尾与低频补项

令 $\theta=1-\sigma$，$\varphi\in[-\pi,\pi]$ 从正 $P$ 轴计。对任意固定 $c_1>0$ 有足够小的 $c_2>0$ 使
$$
      \int_{p\ge c_1/\sigma} e^{c_2\varphi^2/\sigma}
                    \|\mathcal G(Z_\sigma)\|^2 d^2\mathbf p
                                \le C_{c_1}\|Z_\sigma\|^2 .         \tag{5}
$$
确实旋回标架后由 $v$ 径向，
$$
       \mathcal G(Z_\sigma)
          = e^{\theta p\cos\varphi}
                   [U(p)+V(p)(\cos\varphi-1)+W(p)\sin\varphi]
$$
在几乎每个半径成立，其中包含微分虚移因子时的常数方向向量。位置型域保证动量弱导数足够。提出 $e^{\theta p}$，角变量作 $\sqrt p\,\varphi$ 换元，三列取 $1,p(\cos\varphi-1),\sqrt p\sin\varphi$。在无附加权时，去掉公因子 $1/\sqrt p$ 后的 Gram 矩阵有共同正下盖。对 $p\to\infty$ 沿 $\theta$ 收敛子列极限为 Gaussian 下的三个线性独立多项式，在有限正紧段用连续性。在 (5) 的权下只要 $c_2/c_1$ 充分小，三列 Gram 仍有共同上盖，因 $1-\cos\varphi\ge2\varphi^2/\pi^2$。逐半径比较再用虚移本征式的实部 $\|C^{1/2}Z_\sigma\|^2\le\lambda\|Z_\sigma\|^2$，证 (5)。

取实光滑 $\chi$ 支于 $[c/4,2C_1]$，在 $[c/2,C_1]$ 的邻域为一。将 $\psi$ 分成 $\psi_1=\chi(\sigma P)\psi$ 和 $\psi_0=\psi-\psi_1$。第一项在 $p\ge c/(4\sigma)$。用 (4) 及其无导数版本，在 $\mathcal G(\psi_1)$ 中微分截断后的平方界只多付 $\sigma^2\sigma^{-1}=\sigma\le u$，故
$$
      \int e^{-c_2\varphi^2/\sigma}\|\mathcal G(\psi_1)\|^2 d^2\mathbf p
                               \le C u^{3/2}g_Y(\sqrt s)^2 .
$$
与 (5) 配对即为 (2) 的首项。这里直接对梯度场作加权 Cauchy，没有先给测试乘一枚窄角截断再微分。

对另一项不使用两侧表示估计截断后的磁波。因 $\sigma P=x-\sigma z/(2u)$，其支撑及微分截断的支撑都有 $z\ge c u/\sigma$。基本型域由水平 Lipschitz 乘子保持。用
$$
  \big[(1-\theta^2)A+C+2i\theta J-\lambda\big]Z_\sigma=0
$$
对 $\psi_0$ 测试，把 $J$ 与 $A$ 移至磁波。$J$ 作用于原窗只取 $x,z$ 的对数导数，截断导数另乘 $\sigma A=x+\sigma z/(2u)$，$(1-\theta^2)A$ 同样只耗固定多项式。由 $D_0$ 及其导数快降，三项范数至多 $C_{m_0}(\sigma/u)^{m_0}g_Y(\sqrt s)$，这里仅为磁谱的普通二次积分。证 (2)。

## 检测点以前的输运

由反射后 $\|Z_\sigma\|^2$ 为 $\cosh(2(1-\sigma)P)$ 的谱积分，$\sigma\ge s$ 给 $\|Z_\sigma\|\le\|Z_s\|$。所以 (2) 推出
$$
      \sigma^a |C(\psi,Z_\sigma)|
            \le C_{m_0}\,L_Y(s)u^{-a}
                           [u^{3/4}+(\sigma/u)^{m_0}] .             \tag{6}
$$
只需考虑 $L_Y(s)$ 一致有界的列，因为 (1) 若下极限有限，可取这样的子列。取 $a\le a_0<3/4$。对固定小 $\rho>0$ 走到 $\sigma=s/\rho,u=\rho$。照[双曲线稿](../../20261211-scale-rigidity/sphere/hyperbola.md#有限次代入)取
$$
        \sigma_0=s^{1/(2-\omega_0)},\qquad
                    u_0=\sigma_0^{1-\omega_0},
$$
$\omega_0$ 固定充分小。初端仍用该稿的增长阻尼公式。将 (6) 对 $u_0\le u\le\rho$ 作对数积分，第一项至多 $C\rho^{3/4-a_0}$。第二项至多 $C u_0^{-a_0}(\sigma_0/u_0)^{m_0}=o(1)$，取 $m_0\omega_0>a_0$ 即可。其余含输运量的三项按原递推，每次代入付 $C\sigma_0^{\omega_0}$。终端余项用 $\sigma^a\|\psi\|\|Z_\sigma\|\le C u^{-a_0}L_Y(s)$，固定足够多次便趋零。因此 t16y 弱极限稿的 (6) 仍成立，误差幂改为 $3/4-a_0$。

在该稿 (7) 前换动量与指数，固定 $\rho$ 时乘指数后的范数只须以 $\|Z_{s/\rho}\|\le\|Z_s\|$ 控制。该稿的弱方程只用检测端范数和本征式实部。于是同一推导给长度初值 (3)，可直接用 t16y 的[实际磁谱角平均 (1)](../../20261211-scale-rigidity/sphere/average.md)，得到去常数空间中任一弱聚点 $Z$（允许为零）的
$$
    |b_*|^2\le (2\sqrt2)^d\mathcal H_d(X)\|Z\|^2
                 \le \liminf \mathcal D_Y(s).
$$
此处已抽取 $Y\to Y_*$ 以及 $\mathcal D_Y(s)$ 达到选定下极限，$b_*=b(Y_*)$。若 $b_*\ne0$ 且取等，该稿 (5) 识别起始切线的纯幂及长度交织，接整场选择。即得 (1) 和所述条件归约。
