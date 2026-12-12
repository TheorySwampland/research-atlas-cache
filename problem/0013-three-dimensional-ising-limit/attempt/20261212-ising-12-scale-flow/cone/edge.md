# 长度指数域临界边的极限与整锥质量条带

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线 $X$，$K_X(1)=1$。采用[逐纤维压力](fiber.md)、02 [截锥模酉 (2)](../../20261211-ising-c4-02-entropy/loss/limit.md#截锥模酉)、07 [整锥标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)与 03 [标准磁质量](../../20261211-ising-c4-03-even-channel/support/current.md#磁质量的标准部分)、[质量内函数](../../20261211-ising-c4-03-even-channel/support/inner.md)及各自候选输入。后四份 Git blob 依次为 0182759c4、af1b6fb6f、1531da864、a2fdf4ea3。逐条切线用增广网的正向截锥和整未来锥，截锥始终标准。整锥未预设分离性或模期望有限。

**重叠说明。** (1) 的测度极限已见 03 [实热窗 (1)](../../20261211-ising-c4-03-even-channel/balance/window.md#固定切线的局部极限)，中线密度见 02 [Stieltjes 余项 (3)](../../20261211-ising-c4-02-entropy/ray/stieltjes.md#实热核还原模振幅)，上盖与严格性见 03 [回归判据 (3)](../../20261211-ising-c4-03-even-channel/balance/criterion.md#单切线严格上盖)。本页给出另一条从有限截锥到该极限的推导，为 (2) 的尖锐尺度和[零端约束](origin.md)使用整族归一曲线。取 $r=1/(4\sigma)$，$a_{\rm heat}=1/(4d^2)$ 即和旧稿对齐。核 (3) 的极限也与 03 [实热稿 (6)–(8)](../../20261211-ising-c4-03-even-channel/balance/thermal.md#同一个全纯向量)相容。其 $a_{\rm heat}=1/4$、$S=1/\sqrt s$ 的热时 $1/(4z^2)+iS/(4z)$ 是此处精确热时 $[4(s-i\sqrt s\,z)]^{-1}$ 的前两项。

## 结论

沿用 $u_\sigma=J[e^{-m^2/(4\sigma)}]$，$g(\sigma)=\|u_\sigma\|^2$，$\kappa=\Lambda^2$ 为真长度平方。记 $P$ 为整锥标准部分投影，投到标准部分的单磁质量在 $x=\log m$ 坐标为 $w(x)dx$，其向量振幅为 03 质量内函数稿的 $a(x)$，$\|a(x)\|^2=w(x)$。振幅在 $0<\Im x<\pi$ 解析。若标准磁质量为零，以下约定 $a=0$。

定义正测度

$$
     \nu_\sigma=(\lambda\mapsto2\sigma\lambda)_*
          \bigl[e^{2\sigma\lambda^2}
                      d\|E_\Lambda(\lambda)u_\sigma\|^2\bigr]
                       \qquad(\sigma>0) .
$$

$E_\Lambda$ 表长度的谱分解，只要求局部有限。则在含端点零的半轴上模糊收敛，且每个固定 $d>0$ 有

$$
 \boxed{\begin{aligned}
    \nu_\sigma&\longrightarrow
       \nu_0(dm)=\|a(\log m+i\pi/2)\|^2\,\frac{dm}{m},
                                                   &&\sigma\downarrow0,\\
    \int e^{-m^2/(2d^2)}d\nu_0(m)
      &=\lim_{\sigma\downarrow0}
         \|e^{(\sigma-\sigma^2/d^2)\kappa}u_\sigma\|^2\\
      &\le
          \exp\int_{\mathbb R}\log g(t^2)
                              \frac{d\,dt}{\pi(t^2+d^2)} .
 \end{aligned}}                                                     \tag{1}
$$

最后一行取等只需**一处** $d>0$，即等价于 $X$ 的整场伸缩固定。该收敛不要求 $\rho_X$ 绝对连续。若整锥标准部分没有磁质量，目标测度为零。特别，非固定切线的[逐纤维余项](fiber.md#结论)满足

$$
 \boxed{\quad
  \liminf_{s\downarrow0}\frac{R_X(s)}{\sqrt s}
    \ \ge\ \frac1d\left(
       1-\frac{\int e^{-m^2/(2d^2)}d\nu_0(m)}
          {\exp\int_{\mathbb R}\log g(t^2)\,d\,dt/(\pi(t^2+d^2))}
                     \right)>0\qquad (d>0).
       \quad}                                                       \tag{2}
$$

这加强了[有限热参数传播 (3)](transport.md) 的零端阶。证明核心为下述全核极限。它把实际有限截锥的热波直接接到整锥磁质量的开条带，尤其给出整锥标准部分在磁质量上的权重。

## 全核

对 $s>0$ 取上半面变量 $z$，置

$$
 \begin{aligned}
     O_s(z)&=o_s(-z/\sqrt s),\qquad
     U_s(z)=F_s(-z/\sqrt s)
        =\frac{e^{-i\sqrt s\,z\kappa} u_{s-i\sqrt s z}}{O_s(z)},\\
     |O_s(t)|^2&=g(s+t^2)\quad(t\in\mathbb R),\qquad O_s(i)>0 .
 \end{aligned}
$$

在 $s=0$ 只先定义 $O_0$ 为实边模平方 $g(t^2)$ 的同向外函数。按[质量增长 (3)](fiber.md#固定一个动量的收缩)，$\log g(s+t^2)$ 对 $0\le s\le1$ 由 $C(1+|\log|t||)$ 控制，故 $O_s\to O_0$ 在开上半面局部一致，离开零的实段上也局部一致。后者例如先把边值分为稍大紧段内的光滑截断和其余部分，前者局部二阶收敛，后者在段上可直接求共轭积分。

$z$ 在上半面，$\log z$ 取 $0<\arg z<\pi$。记 $\mathcal N$ 为标准部分中内部质量重数空间。令

$$
     U_0(z)(r)=
       \frac{e^{-r^2/4}a(\log r+\log z)}{O_0(z)}
                    \in L^2(\mathbb R_+,dr/r;\mathcal N).
$$

若 $a=0$ 即置 $U_0=0$。有

$$
 \boxed{\quad
     \langle U_s(z),U_s(z')\rangle\longrightarrow
                      \langle U_0(z),U_0(z')\rangle .
       \quad}                                                       \tag{3}
$$

在两变量开上半面局部一致，在两实边的乘积上按 $L^\infty(\mathbb R^2)$ 弱星收敛。内积对第二槽线性。实轴对角线上的点态收敛不在断言内。

先证 $U_0$ 是解析收缩。假设标准磁质量非零。以 $\omega_z$ 表上半面 Poisson 概率。03 [振幅上盖](../../20261211-ising-c4-03-even-channel/support/inner.md#解析向量和外函数) 通过指数映射给出

$$
  \frac{\|a(\log r+\log z)\|^2}{|O_0(z)|^2}
     \le \exp\int_{\mathbb R}\log
               \frac{w(\log(r|t|))}{g(t^2)}\,d\omega_z(t)
     \le \int_{\mathbb R}
               \frac{w(\log(r|t|))}{g(t^2)}\,d\omega_z(t).
$$

对 $e^{-r^2/2}dr/r$ 积分，最右侧至多一，因标准磁质量是全磁质量的子测度。紧 $r$ 支测试给弱解析，配合共同界即得全纯。在正实边 $b>0$，上述 $U_0(b)$ 仍按显示公式用 $a(\log r+\log b)$。确实在每段 $r$ 紧带上用 03 稿振幅的二次边值识别即可，乘 $e^{-x^2}$ 后的条带二次边值对水平移动也强连续。有限正 $b$ 时 $O_0$ 已有连续非零边值。

## 将整锥读数还原为正实边核

取 $L>0$，$s=L^{-2}$。用 $4\alpha b=\mathsf M^2+k^2$，$Q=b((i\partial_k)^2+\kappa)$，$B$ 的酉群将 $b$ 换成 $e^t b$，测度 $db\,dk/b$。在 $C_L=V_+\cap\{u<L\}$ 有

$$
  K_L=-\tfrac1{2\pi}\log\Delta_{C_L},\qquad
  V_L=e^{-iQ/L}e^{-iL\alpha},\qquad
  e^{itK_L}=V_L^*e^{itB}V_L .                                      \tag{4}
$$

这正是 02 截锥模酉 (2)，合并后 $Q$ 的系数为 $(1-e^t)/L$。任取 $\chi\in\mathcal S(\mathbb R)$，$\|\chi\|_2=1$，对 $f\in C_c^\infty(0,\infty)$ 取磁波

$$
          W_f(b,k)=b^{-1/2}f(b)\chi(k/b)\,u_{b^2}.
$$

在紧正 $b$ 段上一致有

$$
 e^{-ib\kappa/L}
      J\!\left[e^{-(1/(4b^2)+iL/(4b))m^2}\right]
         = O_s(b)U_s(b)+o(1).
$$

确实 $[4(s-i\sqrt s\,b)]^{-1}=1/(4b^2)+iL/(4b)+O(L^{-1})$，质量误差用 $m^2$ 乘固定高斯控制。真实长度上的指数两边相同且酉。横向取 Fourier 核 $(2\pi)^{-1/2}e^{-ipk}$，将输出作酉换元 $k=2p/L$ 并乘 $\sqrt{2/L}$，记此换元为 $T_L$。则

$$
     T_L V_L W_f
       = e^{-i\pi/4}f(b)\widehat\chi(p)O_s(b)U_s(b)+o(1)             \tag{5}
$$

在 Hilbert 范数中成立。核对此式。$e^{-ib(i\partial_k)^2/L}$ 的传递核为
$(L/(4\pi i b))^{1/2}\exp(iL(k-k')^2/(4b))$，输入的横相位 $e^{-iL(k')^2/(4b)}$ 消去二次项，余下 $e^{ip^2/(Lb)}\widehat\chi(p)$ 及显示相位。去掉 $e^{ip^2/(Lb)}$ 只用支配收敛。$T_L$ 与推进对易。

把 $W_f,W_h$ 代入 (4) 后按 $\eta(t)dt$ 平均，$\eta\in C_c^\infty(\mathbb R)$。令 $L\to\infty$，所得极限为

$$
           \int\eta(t)\langle PW_f,e^{itD_+}PW_h\rangle dt ,
                                                                    \tag{6}
$$

$D_+$ 为标准部分的整锥模生成元。此处不交换未截断模期望。按 02 [递增图](../../20261211-ising-c4-02-entropy/charge.md#域与极限) 和 07 整锥标准部分，第一图块 $(1+e^{-2\pi K_L})^{-1}$ 强趋于标准部分的 $(1+e^{-2\pi D_+})^{-1}$ 直和非标准部分的一。$\int\eta(t)e^{itx}dt$ 是无穷两端趋零的连续函数，以第一图块为变量就在 $[0,1]$ 连续且两端为零。这给 (6)。

在 03 [模群坐标](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标) 的 $db\,dk\,dx/b$ 表示中，$x=\log m$，标准部分的伸缩为
$\Phi(b,k,x)\mapsto e^{t/2}\Phi(e^t b,e^t k,x+t)$。$PW_f$ 为
$b^{-1/2}f(b)\chi(k/b)e^{-e^{2x}/(4b^2)}a(x)$。
对 $k$ 积分，并置 $e^x=br$，得

$$
     \langle PW_f,e^{itD_+}PW_h\rangle
       =\int_0^\infty \overline{f(b)}h(e^t b)
            \left\langle O_0(b)U_0(b),
                          O_0(e^t b)U_0(e^t b)\right\rangle\frac{db}{b}.
$$

若 $P$ 在磁波上为零，等式两边都为零。另一方面，(5) 给同一积分将 $O_0 U_0$ 换为 $O_s U_s$，误差 $o(1)$ 对实 $t$ 一致。取 $\eta$ 在两个外窗支集允许的全部 $t$ 上等于一，令 $b'=e^t b$。由张量测试稠密、$O_s$ 的紧段收敛和统一收缩，证 (3) 在正实边乘积上的弱星收敛。

## 另三象限与指数边

有界核的弱星聚点由该正象限唯一确定。确实聚点的每一槽与另一槽任一一次可积测试配对，仍是有界解析或反解析函数的边值，由 Poisson 积分内点收敛可见。先固定第一槽的紧正段测试，第二槽的差在正实边消失，故整条实边消失。再交换两槽即得全核唯一。这里的边值唯一性也可用对数模的 Poisson 上盖，在零边值段将 $\log|f|$ 从下以 $-N$ 截断再送 $N\to\infty$。因而实边上整列弱星收敛，双 Poisson 公式给开半面上的局部一致收敛。

取 $s=\sigma^2/d^2$，$z=i(d-\sigma/d)$，则 $s-i\sqrt s\,z=\sigma$，$-i\sqrt s\,z=\sigma-s$。由 (3) 取范数平方，得到 (1) 的高斯积分极限与上盖。各高斯矩在 $\sigma\downarrow0$ 时有界，故有限段质量一致有界。用稍宽高斯控制每一较窄高斯的尾，任一模糊聚点具有相同的全部高斯矩。对 $m^2$ 用 Laplace 唯一性即得测度收敛，无需指数域在临界点本身闭合。

由[逐纤维稿 (9) 后](fiber.md#单个热窗的严格性) 的 Poisson 方差上盖，

$$
       1-\|U_s(id)\|^2\le (d/\sqrt s) R_X(s).
$$

取极限得到 (2) 的第一条不等式。使用 $id$ 本身，不需比较 $\sigma$ 的两个趋零速率。

## 严格性

若 (1) 在一个 $d$ 取等，$U_0(id)$ 为单位向量。由最大模，$U_0(z)$ 恒为一单位向量 $v(r)$。于是对几乎处处正实 $b$，

$$
      a(\log b+\log r)= O_0(b)e^{r^2/4}v(r)
                           \qquad\text{对几乎处处 }r>0 .
$$

因边范数为一，标准磁质量用正高斯积分给出全磁质量的同一值，故两测度相同。取模平方后两边只需在 $x=\log b$、$y=\log r$ 几乎处处满足
$w(x+y)=g(e^{2x})e^{e^{2y}/2}\|v(e^y)\|^2$。两因子几乎处处严格正。比较 $x$ 与 $x+t$，固定任意 $t$，得到 $g(e^{2x+2t})/g(e^{2x})$ 与 $x$ 无关。连续性和滑动幂给 $g(s)=C s^\delta$，$\delta_-\le\delta\le\delta_+$。所以 $O_0(z)=\sqrt C(-iz)^\delta$。回代向量等式得
$a(x)=e^{\delta x}a_*$ 几乎处处，$a_*$ 是常向量。

于是整条单磁空间在标准部分内，且整锥模酉在该空间按维数 $\delta+1/2$ 作真实伸缩。直接在 (6) 前的坐标中代入常向量乘幂即可。特别，所有虚时点波在整锥第一图块上给出恰好一半的范数平方。此处已知单条切线二点纯幂，故 02 [时间轴图](../../20261211-ising-c4-02-entropy/axis.md#时间轴的比较图) 的比较图可在该切线直接嵌入磁场自身的整锥图，后者又在增广整锥图内。第一图块上下夹紧，在每个虚时点取等。该稿由单场波恢复真空分离及整场伸缩的推导遂适用。反向若 $X$ 固定，逐纤维稿给每个 $F_s$ 恒为单位向量，(3) 的任一内点对角值皆为一。

## 界限

本稿的 (5) 以平方根尺度换元、双实边核的模平均与向整带的恢复得到 (3)，不调用临界热链的非交换乘积。03 [正磁源的中线表示](../../20261211-ising-c4-03-even-channel/support/source.md#中线表示) 已用 $a(\cdot+i\pi/2)$ 处理时间能量谱，本稿在真实长度平方上取得同一振幅决定的**质量**测度。02 截锥模酉稿已把磁权直积分的相邻长度带紧性接回单场波，此处允许单枚切线、非纯幂和无标准磁质量的情形。尚未从实际格子证明临界指数边的反向下盖，亦未排除非标准部分。
