# 反演球壳的同形磁窗与指数分离

**ising-05，条件证明。** 取固定题定原格。采用[共同次高斯 (1)–(3)](concentration.md)、[磁切线紧性与单位](../../20261211-conformal-locality/field/base.md)中变换到尺度律**之前**的结果、混合矩一致可积、所有实际切线的欧氏不变性，以及 07 端[排慢漂移主稿](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及相应上游候选。最后一条只用来从 C 失败得到一条无尺度律的实际切线。下文不要求单面重建，不要求球面线性迹具有 Markov 性。

## 结论

给定 $R$，以 $\mathcal L\subset [r_0,c_0R]$ 表任意有限组相邻倍率至少二的半径。定义下文一对原格读数 $Y_{rz}^\pm$。它们来自同一张球的外侧与内侧，标签是同一套对数径、角坐标。每张角网 $Z_r$ 取球面 $S_R^2$ 上任一极大的 $r$ 分离网，故 $|Z_r|\asymp(R/r)^2$。令
$$
          S_r^\pm=\frac rR\sum_{z\in Z_r}Y_{rz}^\pm ,
      \qquad P^\pm=\operatorname{Law}\big((S_r^\pm)_{r\in\mathcal L}\big).
$$
若 Comparator C 失败，则有**一份固定紧支实光滑窗** $f$ 和常数 $c>0$，使得对每个 $n$ 可取 $n$ 个任意充分大的分离半径 $r_1<\dots<r_n$，在所有充分大 $R$ 上均有
$$
 \boxed{\begin{gathered}
     E S_{r_j}^+-E S_{r_j}^-\ge c\quad(1\le j\le n),\\
     D_{\rm KL}(P^\pm\Vert P^\mp)\ge c' n,\qquad
     \int\sqrt{dP^+\,dP^-}\le 2 e^{-c'n}.
 \end{gathered}}                                                    \tag{1}
$$
第一行允许全体乘同一个负号。可以逐个规定下一个半径的任意大下限。允许在各 $S_r$ 后分别加独立的固定方差高斯噪声，因同一份次高斯界只需改变常数。近处或远处的格点相位误差不能乘 $R/r$ 后丢掉，本页用一格平移平均精确消去。

## 仪器

固定 $p\ge0$ 径向非零光滑，和 $f$ 都紧支在 $\mathbb R^3$ 的单位球内。写 $q=(y,v)\in\mathbb R^2\times\mathbb R$，$J(y,v)=(y,-v)$，$s=r/R$，固定 $\ell=4$。取正交标架 $O_z e_3=z/R$，内外两坐标为
$$
   \Psi_\pm(q)
       =R e^{\pm s(\ell+v)}O_z
           \left(\frac{\sin(s|y|)}{|y|}\,y,\ \cos(s|y|)\right).
$$
故 $\Psi_-=R^2\Psi_+/|\Psi_+|^2$。取立方格胞常值场 $X^0(x)=\sigma_{\lfloor x\rfloor}$，一格平移 $u\in[0,1)^3$。设
$$
 \begin{aligned}
    B^\pm_b(u)&=\int b(q) X^0(u+\Psi_\pm(q))\,d^3q,
       &V^\pm&=\left(E\int B^\pm_p(u)^2\,du\right)^{1/2},\\
    Y^\pm_{rz}&=\frac12\int
       \left[\cos(B^\pm_f(u)/V^\pm)+
                  \cos(B^\pm_{f\circ J}(u)/V^\pm)\right]du .
 \end{aligned}                                                      \tag{2}
$$
$u$ 的积分只在该单位格胞上。每个 $u$ 的反演球心都是 $u$，两侧同取。$V^\pm$ 是确定的仪器单位，允许依赖 $r,R,z$ 和标架。两份读数均有界、翻号偶，所读格站满足[共同次高斯稿](concentration.md)的支撑条件，只要 $r_0$ 充分大、$c_0$ 充分小。改变格胞约定可同样处理。

## 原格恒等式

记 $\operatorname{sinc}(x)=\sin(x)/x$，令
$$
        H_s(y,v)=\left(e^{sv}\operatorname{sinc}(s|y|)y,\
                     \frac{e^{sv}\cos(s|y|)-1}{s}\right).
$$
取 $H_0=\mathrm{id}$。在固定单位球的小邻域内，$H_s$ 光滑趋于恒等，$s$ 足够小时为微分同胚到其像。直接展开，
$$
 \begin{aligned}
    \Psi_+(q)&=R e^{s\ell}O_z e_3+r e^{s\ell}O_z H_s(q),\\
    \Psi_-(q)&=R e^{-s\ell}O_z e_3+r e^{-s\ell}O_z H_s(J q).
 \end{aligned}                                                       \tag{3}
$$
$V^\pm$ 中的期望和平移积分可同时移去各自首项，因为被积函数对平移量按每一坐标一周期。余下的 $J$ 可在 $p$ 上消去，在 $Y^\pm$ 的两个余弦之间交换。具体定义
$$
 \begin{aligned}
       C_b(\lambda,u)&=\int b(q)X^0(u+r e^\lambda O H_s(q))\,d^3q,
       &V(\lambda)&=\left(E\int C_p(\lambda,u)^2\,du\right)^{1/2},\\
       m(r,O,s,\lambda)&=\tfrac12 E\int
           \left[\cos(C_f(\lambda,u)/V(\lambda))+
                      \cos(C_{f\circ J}(\lambda,u)/V(\lambda))\right]du .
 \end{aligned}
$$
于是精确地
$$
      E Y_{rz}^\pm=m(r,O_z,s,\pm s\ell).                             \tag{4}
$$
移去球心项只对**均值和定标量**使用。联合律始终保留整张球的真实几何。两端共用同一形变 $H_s$，这使形变的一阶代价无需另估。

## 伸缩检测

对任一非零实际切线 $X$，以 $\widetilde X_\lambda=X(e^\lambda\cdot)$ 表分布拉回，设
$$
        M_f(X,\lambda)
          =E\cos\left(\widetilde X_\lambda(f)/
                                 \|\widetilde X_\lambda(p)\|_2\right).
$$
若 $X$ 没有自身尺度律，则存在紧支光滑实窗 $f$ 及某个 $\lambda$ 使 $\partial_\lambda M_f(X,\lambda)\ne0$。确实，若对所有窗和所有 $\lambda$ 导数均为零，则翻号对称性与特征泛函给全部伸缩后的归一律相同，正单位按复合乘性及连续性为纯幂，矛盾。这里最初的 $f$ 可有任意紧支撑。为把它和 $p$ 同时缩入单位球，最初允许对 $p$ 取各半径的径向复本。若对每对同在单位球的窗在所有 $\lambda$ 导数都为零，从较小单位窗的方差或特征函数也得任意两份小径向参考窗的标准差比在所有 $\lambda$ 恒定。再对任一有限组窗与原参考窗同时缩小，把缩小倍率并入 $\lambda$，仍得全空间的归一律相同。等价地，只要固定单位球内一枚 $p$，测试 $f$ 中包括所有更小的径向窗的实倍数即可。由伸缩仍为实际切线，可将非零导数移至 $\lambda=0$，写所获切线为 $X_*$，非零值为 $d$。

沿任意原格列 $r_j\to\infty$ 在确定正单位下趋向 $X_*$，只要 $s_j\to0,\ \lambda_j\to0$，就有
$$
        \partial_\lambda m(r_j,O,s_j,\lambda_j)\longrightarrow d
                  \quad\text{对全部标架一致}.                    \tag{5}
$$
证明时先把 $C_b$ 中每个 $\lambda$ 及 $u$ 的仿射与 $H_s$ 合成，换元成 $X^0(r_j\,\cdot)$ 作用于光滑窗。平移量变成 $u/r_j$。任取 $O$ 的收敛子列，此窗及其一阶 $\lambda$ 导数在共同紧集上光滑收敛，极限就是 $O$ 旋转的标准窗及其伸缩导数。磁窗一致二次矩界给归一前的测试连续性，沿同一原格列有联合律与二阶矩收敛，$V$ 除以场单位的倒数后趋向正数。分母求导只需二次矩，余弦求导后用一次矩一致可积。极限由欧氏不变性消去 $O$ 和 $J$。因此 (5) 对所有标架和整个一格平移一致。这一证明不要求格上非整数平移为对称。

由 (4)–(5)，在同一列中凡 $j$ 足够大、$s=r_j/R$ 足够小，均有
$$
       \frac{R}{2\ell r_j}(E Y_{r_j z}^+-E Y_{r_j z}^-)
                       =d+o(1),                                    \tag{6}
$$
其中 $o(1)$ 指 $j\to\infty$ 与 $s\to0$ 的联合极限，允许二者任意相对速率。确实对 $\lambda\in[-s\ell,s\ell]$ 积分 (5) 即可。取子列相邻倍率至少二，按网格计数和[共同次高斯 (3)](concentration.md)得到 (1)。若采用 07 端的排慢漂移候选链，C 失败保证存在上述 $X$，故结论成立。

反过来，若已有 C，所有切线均有尺度律，紧性与 (5) 给每个固定 $f$ 在 $r\to\infty$ 且 $r/R\to0$ 时
$$
                    E S_r^+-E S_r^-\longrightarrow0 .
$$
这只说明均值消失。两份高维报告的熵是否小，还涉及同一尺度和不同尺度间的联合波动。尚缺直接由原格推出的亲和度下界或其它足以排除 (1) 的输入。
