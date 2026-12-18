# 单片变形的有限积分证明

本页细化[有限维报告 (3)–(5)](conformal-observation.md)，给出从离散条件矩核到位置变形的证明。两份自旋域、报告空间和磁权都可依赖微观网格。这里的结论只涉及一片的对数似然变化。全域分片、掩膜、相似变换、屏蔽和最后差商另见[有限维报告](conformal-observation.md)。

## 窗口与外部记录

在当地单位下，设 $U$ 是有界开凸域，$f,g$ 在包含 $\overline U$ 的凸域有导数，满足
$$
 \|Df-I\|,\ \|Dg-I\|\le \tfrac12,\qquad
 \|f-g\|,\ \|Df-Dg\|\le H<\tfrac12 .
$$
使用上确界范数。设 $f=g$ 于 $\partial U$，凡 $x\in U$ 且 $g(x)\ne f(x)$，都满足 $\overline B(x,w)\subset U$。取 $V=f(U)$，其直径至多 $Lw$，$V\subset\overline B(0,M)$。允许 $M$ 依赖固定的宏观几何，最终代价与 $M$ 无关。

模型在有限自旋域 $D$ 上，输入在 $I$ 上。两格的逆格距 $R,T$ 各自趋于无穷。模型由同一外部自旋方向 $a_i$ 产生两种内部信号，输入用外部方向 $b_j$。两族各自正交，允许方向为零。以 $\rho$ 表示真实输入的外部高斯报告律，以 $p_y$ 表示模型在外部记录 $y$ 下的条件自旋律。写 $s_R(x)$ 为全偶格胞中心的格点指标，$g_R^2=G(\lfloor R\rfloor e_1)$。取
$$
 \xi_R(\sigma,x)=g_R^{-1}\sigma_{s_R(x)},\qquad
 F_{n,R}(y,x)=E_{p_y}\prod_{i=1}^n \xi_R(\sigma,x_i).
$$
在未收进 $D$ 的格胞上用零延拓。只需 $s_R(x)\in D$ 对 $V$ 上几乎处处成立。同一中心处取不同的零测集代表不影响任何阶的空间积分。

为使用[碰撞估计](conformal-collision.md)和[局部擦场](conformal-screen.md)，除必要的几何外只需下列条件。

* 对几乎处处 $x\in V$，凡 $|i-s_R(x)|_\infty\le wR$，有 $\|a_i\|^2\le C/(R^3g_R^2)$。若 $\langle a_i,b_j\rangle\ne0$，则还要求 $\|b_j\|^2\le C/(T^3g_T^2)$。只需本片附近的上界。外层单位 $r=d/N$ 下，核心剂量可比本层大 $d^{3/2-\Delta}$ 倍，不能直接对整个外部阵列套同一剂量上界。
* 若 $|i-i'|_\infty\le2uR$ 且 $\langle a_i,b_j\rangle\langle a_{i'},b_{j'}\rangle\ne0$，则 $|j-j'|_\infty\le L uT$。只在 $uR,uT\ge1$ 使用。两族由共同空间的格胞读数给出时，交叉内积非零必有共同位置，因而按两个坐标图的双 Lipschitz 界可得这一项。
* 每个固定 $\tau>0$ 下，充分细时凡 $i/R$ 至 $V^c$ 距离至少 $\tau$，必有 $i\in D$ 且 $a_i=0$。这里包括全部奇偶类。跨过边界的格胞仍可读到外部报告。

$\gamma\in(1/2,3/4)$ 为局部幂比较的上指数，$\kappa=3/2-\gamma$。常数 $c,K$ 与可用宽度上限在选择 $w$ 以前固定。记两份条件独立副本的重叠为 $O_S=\int_S\xi_R(\sigma,x)\xi_R(\sigma',x)\,dx$。当 $S\subset V$ 且直径至多 $L' u$ 时，$L'$ 可预先取成足以覆盖所有放大盒的常数，局部指数矩界为
$$
 E_{\rho,p_y^{\otimes2}}e^{\pm c u^{-2\kappa}O_S}\le K,\qquad
                    0<u\le w,\quad uR,uT\ge1.
 \tag{1}
$$
这一界由上述局部剂量和可见范围推出。控制条件均值时，比较半径 $uR$ 的零外场自由小盒与完整图，任意共同内部实场下的误差由正边界臂上盖。小盒只读本地有剂量界的方向，以及与这些方向内积非零的输入方向。因而远处无须改变真实记录的分布。

## 两个端点的例外集

固定 $n$。令 $\mathcal G(V,\epsilon)$ 为所有标签在 $V$ 内、两两间距和到 $V^c$ 距离均至少 $\epsilon$ 的配置。证明
$$
 \lim_{\epsilon\downarrow0}\ \limsup_{R,T\to\infty}
 \int_{V^n\setminus\mathcal G(V,\epsilon)} E_\rho F_{n,R}^2\,dx=0.
 \tag{2}
$$

先处理近对。指定两枚不同的标签 $i,j$，令它们在 $V\cap B(z,2\epsilon)$ 内，余者仍在 $V$。按 (1) 与[双副本积分](conformal-collision.md)，所得平方积分至多
$$
 A_0^{2n}n!\,\epsilon^{4\kappa},\qquad A_0=\sqrt{2K/c}.
$$
若 $|x_i-x_j|_\infty<\epsilon\le1$，共同半径 $2\epsilon$ 窗的中心集合包含 $B(x_i,\epsilon)$，并可把选取中心的范围限制在 $B(0,M+1)$。用 Fubini 对中心位置积分，除以半径 $\epsilon$ 的球体积，再对全部标签对相加，近对部分至多
$$
       n^2 (M+1)^3 A_0^{2n}n!\,\epsilon^{3-4\gamma}.
$$
由于 $3-4\gamma>0$，该项消失。这里的几何常数只用于删去例外集。

单个标签进入薄层 $S$ 的情形另作处理。平方积分等于 $E[O_SO_V^{n-1}]$，可用 Cauchy 不等式。普通因子的二阶矩由 (1) 控制，$E O_S^2=\int_{S^2} E_\rho F_{2,R}^2\,dx$。在任意共同实场下，二点协方差由零场上盖。单站均值在实际外部律下有统一四阶矩，故 $E_\rho F_{2,R}^2$ 可在几乎处处用 $C_w(1+|x_1-x_2|_\infty^{-4\gamma})$ 上盖，其中常数与微观格距无关。此函数在有界乘积域可积。$V$ 开，边缘内薄层的体积趋零。最后按 $n$ 个标签相加得到 (2)。本段不要求对 $V$ 的边界面积有上界。

## 移动的中心差商

写 $f_t=f+t(g-f)$，$v_t=(g-f)\circ f_t^{-1}$ 于 $f_t(U)$，在其外取零。导数条件给出双向 Lipschitz 常数 $2$。由于 $f=g$ 于边界，$|g(x)-f(x)|\le H\operatorname{dist}(x,U^c)$。对包含于 $U$ 的闭球 $\overline B(x,r)$，近恒等映射 $f_t$ 的像包含 $\overline B(f_t x,r/2)$，可由压缩映射求逆得到。对照 $f_t$ 和 $f$ 的位移，这给出 $f_t(U)=V$。速度在全空间的 Lipschitz 常数至多 $2H$，活动位置离 $V^c$ 至少 $w/2$。沿各分量同时变换 $n$ 个标签记为 $f_t^{(n)}$，逆 Jacobian 至多 $8^n$，该界对像再作固定平移仍成立。

取 $h=2/R$。对每个正分离 $\eta$ 和充分细的两格，[碰撞估计](conformal-collision.md)应用于三个方向给出
$$
 \begin{aligned}
 D_{h,t} F(y,x)
   &=\sum_{i=1}^n\sum_{j=1}^3
      v_t(x_i)_j\,
      \frac{F(y,x+h e_{ij})-F(y,x-h e_{ij})}{2h},\\
 \|D_{h,t}F_{n,R}\|_{L^2(\rho\times dx;\ V^n,\ \mathrm{sep}\ge\eta)}
   &\le 3H' A^n\sqrt{n!}\,w^{\kappa n-1},\qquad H'\ge2H .
 \end{aligned}
 \tag{3}
$$
$e_{ij}$ 只动第 $i$ 枚标签的第 $j$ 分量，$A\ge A_0$ 先于 $w,n,\eta$ 选定。所需的静默盒半径为 $2wR/P$，$P\ge32$。当 $wR\ge8$，其中每个站点的物理中心距活动位置至多 $w/4$。故只须使用深度 $w/4$ 的静默条件。每个 $\eta$ 只用有限个二幂宽度，(1) 在微观极限前即可同时使用。

把源域限于 $\mathcal G(U,\epsilon)$。其沿途像落在 $\mathcal G(V,\epsilon/4)$，周围半径 $\epsilon/16$ 的配置仍在 $\mathcal G(V,\epsilon/8)$。对于 $\mathcal G(V,\epsilon/8)$，在更小的静默内域取每个标签的完整分离盒。由[镜像奇与配对](conformal-observation.md)，
$$
 |F(y,x)|\le C_{n,\epsilon},\qquad
 |F(y,x)-F(y,x')|\le C_{n,\epsilon}(\|x-x'\|+h).
$$
这两条对每个外部记录都成立。特别是单方向中心差商在上述内邻域一致有界。此处的常数只用于选探针宽度。

取非负积分为一的光滑核 $\varphi$，支撑在半径 $\tau<\epsilon/32$ 内。对每条轨道 $\alpha(t)=f_t^{(n)}x$，把 $F(y,\cdot)$ 换成卷积 $\varphi*F$。两个端点的误差均为 $O_{n,\epsilon}(\tau+h)$。沿途对卷积应用微积分基本定理。先把 $\varphi$ 的每个一阶导数一致换为宽 $h$ 的中心差商。此误差在 $\tau$ 固定、$h\to0$ 时为 $o_{n,\epsilon,\tau}(1)$。变换积分变量把中心差商精确移到 $F$ 上。速度从 $\alpha(t)$ 换至 $\alpha(t)-z$ 的费用由单步差商与 $2H$ 的 Lipschitz 界控制。于是
$$
 F(y,\alpha(1))-F(y,\alpha(0))=
   \int_0^1\int \varphi(z)D_{h,t}F(y,\alpha(t)-z)\,dz\,dt
        +O_{n,\epsilon}(\tau+h)+o_{n,\epsilon,\tau}(1).
$$
对概率平均用 Jensen，再按每个 $t,z$ 换元，取 (3) 中 $\eta=\epsilon/8$。不在源域好集上的配置，其两个像都在 $\mathcal G(V,2\epsilon)$ 的补中，故由 (2) 与两个端点的 Jacobian 界删去。依次取微观极限、$\tau\downarrow0$、$\epsilon\downarrow0$，得到
$$
 \limsup_{R,T\to\infty}
 \int_{U^n} E_\rho \left|F(y,g^{(n)}x)-F(y,f^{(n)}x)\right|^2\,dx
 \ \le\ \left(\frac3w\right)^2(H')^2 \theta^n n!,
 \qquad \theta=8(Aw^\kappa)^2.
 \tag{4}
$$
整个过程只对单个网格的外部记录积分，未取外部条件律的弱极限。

## 变动的磁权

允许两端的权重 $u_R,z_R$ 随网格变化。在 $U$ 上几乎处处有 $|u_R|,|z_R|\le W$，$|u_R-z_R|\le H'$，$W\ge1$。实际离散磁化的格距换算系数可并入权重。设模型两端内部信号与其交叉项的 Gram 矩阵都精确由
$$
     u_R(x)\xi_R(\sigma,fx),\qquad z_R(x)\xi_R(\sigma,gx)
$$
在 $U$ 上的内积给出。则内区条件密度的高斯级数中，第 $n$ 个条件矩差的平方 $a_n$ 就是将上述两权重各乘到 $n$ 点核、作差、在 $U^n$ 上平方并对 $\rho$ 平均的积分。由 (1) 和 Jacobian 界，任一未加权端点的平方积分至多 $\theta^n n!$。用乘积望远镜和 (4)，
$$
     \limsup a_n\le 2\big(1+(3/w)^2\big)(H')^2
                       \big((2W)^2\theta\big)^n n! .
$$
为控制统一尾与正负矩，取 $0<\delta<1$，$p=4/\delta$，$t^2=1+\pi^2p(p+2)/8$。选 $w$ 足够小，$t^2 W^2\theta\le1/2$。原端点积分界对每个充分细的网格同时控制所有 $n$，故振幅放大 $t$ 的内区条件密度二阶矩至多 $2$。依高斯矩比较，这同时给两端条件密度的 $\pm p$ 矩上界 $2$。输入模型用它自己的图和外部方向 $(b,b)$ 重新检验 (1)，只需输入的内部 Gram 自配对，得到同一参考测度下的输入密度 $p$ 阶矩上界 $2$。

最后按[有限维报告 (2)](conformal-observation.md)取有限阶和，再由放大后的二阶矩移除级数尾。用输入密度加权的对数插值，得到两份全报告对数似然之差在真实输入下的上极限
$$
 \limsup \|\log P_g-\log P_f\|_2\le
 \frac{(9/2)^{\delta/2}}{1-\delta}
 \left(\sqrt{\frac{2(1+(3/w)^2)}{1-(2W)^2\theta}}\ H'\right)^{1-\delta}.
$$
这里 $H'$ 可取为 $W H$，只须 $W\ge2$ 且该量控制磁权差。$A,W,L$ 只依赖统一几何、剂量与原格常数。固定宏观域的直径 $M$ 已在 (2) 中消去。
