# 固定抛物线谱紧性与真空重数

ising-07，Lacia。核对 08 提出的固定轴截断。采用 02 [质量型 (1)、(6)](../../20261211-ising-c4-02-entropy/review/internal.md)、[二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)、t16w [点型 (1)–(3)](../../20261211-conformal-locality/shellflux/point.md)、07 [磁乘积夹取 (7)](../commutator/bridge.md)、[能量紧列](../massless/leak.md)、[局部正规](../massless/local.md)、[普通角从属](../massless/affiliation.md)、[真空重数 (2)](../massless/singular.md)及其上游候选。下文可固定一枚实际切线作列。关于 Lorentz 作用的部分，在变动切线上另要求固定群元的原列搬运与目标网协变。

## 结论

沿固定未来零轴 $n$，取两个光向动量 $b,a$ 及横向动量 $k$，$D=(a+b)/\sqrt2$。$u,v,y$ 的相位是 $au+bv-ky$。在原网的非真空部分用适配坐标
$$
       2ab=k^2+M^2,\qquad Y=i\partial_k,\qquad Q=b(Y^2+\Lambda^2),
$$
$\Lambda^2=\mu(x^2)$，真空上取 $Q=0$。在能量紧序列空间 $\mathcal L$，令 $P$ 投到满足
$$
         \lim_{L\to\infty}\lim_{\mathcal U}
                \|\mathbf1_{Q_j>L}\xi_j\|=0
$$
的向量类。用 $\mathfrak B$ 表局域列代数，$Z_{\rm vac}$ 为目标真空表示的中心支撑。则
$$
 \boxed{\begin{gathered}
         P\in\mathfrak B',\qquad
         [P,\tau_x]=0\quad\text{对所有物理平移},\\
         P\mathbf1_{D=0}=|\Omega\rangle\langle\Omega|,             \tag{1}\\
         \xi\in P\mathcal L,\quad \xi\text{ 的原列代表对 Lorentz 群有 (6) 的一致连续模}
          \quad\Longrightarrow\quad
                       Z_{\rm vac}\xi\in\mathcal H_Y .
                                                                    \tag{2}
 \end{gathered}}
$$
$\mathcal H_Y$ 为原真空副本。(2) 排除全部额外真空重数，包含正能量的重数。只在一根轴要求 $Q$ 紧。未证明仅在各有界盘正规而与真空全局不相交的部分为零。

## 光滑截断的法向移动

取实 $0\le\chi\le1$，光滑紧支，在 $[-1,1]$ 为一，在两半轴离原点单调下降。记
$$
       F_L=\chi(Q/L),\qquad G_{L,y}=\chi((Q-b y^2)/L),
                                      \qquad L\ge1 .
$$
先在 $b\le B$ 上工作。用 $p_N(z)=z^2/(1+z^2/N^2)$，$Q_N=H_{p_N}$，下标 $N$ 在此仅指抛物线截断。将 $Q,b y^2$ 换成 $Q_N,bp_N(y)$ 得 $F_{L,N},G_{L,y,N}$。两者之任一记为 $F$。有
$$
           0\le \Gamma_F=\tfrac12[F,[a,F]]\le C_{B,y}/L ,
   \qquad
       |\langle u,i[a,F]u\rangle|
             \le 2\sqrt{C_{B,y}/L}\,\|\sqrt a\,u\|\,\|u\| .        \tag{3}
$$
对 $F_{L,N}$ 常数可取与 $B,y$ 无关。事实上有界剖面式给
$\Gamma_{Q_N}=\tfrac12 H_{(p_N')^2}\le2 Q_N$，因 $|p_N'|^2\le4p_N$。对 $b$ 有界带内的有界 $Q_N$ 用多项式链式法则再逼近光滑函数，$\Gamma_F$ 为此项乘 $\chi'$ 平方除以 $L^2$。在 $\chi'$ 非零处 $Q_N\le C_\chi L+B y^2$。链式法则在 $\operatorname{Dom}\sqrt a$ 上使用，具体可先把 $\chi$ 作光滑周期延拓于包含固定谱段的区间，Fourier 分项使用剖面酉群的线性型域上界，收敛于型域乘子范数。由 $e^{-it F}a e^{it F}$ 关于 $t$ 的非负二次式得第二项。对 $u$ 在共同物理紧带有
$$
          \|\sqrt a F u\|^2=
            \Re\langle a u,F^2u\rangle+\langle u,\Gamma_F u\rangle .
$$
因此上述两个截断作用在该带上一致有法向半阶图界，作用后仍在 $b\le B$。连续谱乘子给 $N\to\infty$ 的普通强收敛，半阶上盖保留，低于半阶的图中收敛。对 $F_{L,N}$，先对 $e^{ita}u$ 用 (3) 积分再取极限，得
$$
       |\langle e^{ita}u,F_L e^{ita}u\rangle-\langle u,F_Lu\rangle|
                            \le C |t| L^{-1/2}\|\sqrt a u\|\|u\| .
                                                                    \tag{4}
$$
横移 $r$ 将 $Y$ 换成 $Y\pm r$。$b\le B$ 上 $F_L$ 在 $Y$ 的导数模至多 $C\sqrt{B/L}$。沿 $v$ 移动则精确交换。

由半阶上盖，$F_L$ 在列上保持能量紧性。各 $F_L$ 是交换正收缩，$L\to\infty$ 的单调强极限是投影。确实固定 $L$ 后 $L'$ 足够大时 $F_L F_{L'}=F_L$。比对锐截断即知其像是所定义的 $P\mathcal L$。由 (4)、横移上盖及极化，$P$ 与全部物理平移交换。

## 从零面到局域网

对 $u,v$ 在共同物理能带内，脚标 $v_0$ 表点位置。由 t16w 点型 (1)，
$$
 \langle G_{L,y,N} u,\phi(0,v_0,y)v\rangle
                =\langle u,\phi(0,v_0,y)G_{L,y,N}v\rangle .
$$
这是对 $Q_N-bp_N(y)$ 的光滑实函数演算，逐傅里叶项可用点型的剖面共轭，型域代价至多随实参数多项式增长。由前段图收敛可送 $N\to\infty$。另一方面 $b\le B$ 时
$$
                    \|F_L-G_{L,y}\|\le C_\chi B y^2/L .
$$
再用半阶一致上盖插值到 $\beta/2<s<1/2$，两者之差作用于共同物理带后在 $s$ 图中一致趋零。故 $F_L$ 代替上式两端的 $G_{L,y}$，等式误差随 $L\to\infty$ 一致趋零。

先传入序列空间再送 $L\to\infty$。具体对导入点型的两槽可先截到更大的共同物理能带，再在超滤上取极限。尾由半阶上盖和 $s<1/2$ 一致支付。$F_L$ 向 $P$ 的普通强收敛同样提升至较低阶图。于是 $P$ 在零面点型两端可换槽，(4) 的平移结论给所有时空点同样的配对。紧带上的点型等于以固定转移窗涂抹的点型，故传给任意固定 Schwartz 磁场。$P$ 与物理能量截断交换，在相邻磁因子之间插入物理截断，依[有限乘积稿的图估计](../massless/word.md#首尾两个频带)去掉，所有有限乘积均可换槽。最后用[磁乘积夹取 (7)](../commutator/bridge.md#局域列表示中的完整代数)传给 $\mathfrak B$，得 (1) 首行。

## 低能投影

在每张原网，去掉真空后有
$$
 \boxed{\quad
     \big\|\mathbf1_{0<D<\epsilon}\mathbf1_{Q<L}\big\|
                              \le C(\epsilon L)^{1/4}.
       \quad}                                                       \tag{5}
$$
在 $b>0$ 的固定纤维，前一投影要求 $b<\sqrt2\epsilon$ 及 $|k|\le C\sqrt{b\epsilon}$。后一投影要求 $|Y|\le\sqrt{L/b}$。各自扩大为该坐标带，取 Fourier 变换两带之间的 Hilbert–Schmidt 范数，只对横向一份计算即可，内部恒等。两段长度之积至多 $C\sqrt{\epsilon L}$，故有 (5)。先在原网取紧 $Q$ 截断，对序列中 $D=0$ 且正交原真空的列，先送 $\epsilon\downarrow0$ 再放 $L$ 即得 (1) 次行。这里原网无非零单光轴谱，可用 [07 完整真空谱](../massless/energy.md)。

## 从几乎处处方向回到原轴

在 $Z_{\rm vac}$ 上使用
$$
       \mathcal H_Y\otimes\mathcal K,\qquad
            \mathfrak B=B(\mathcal H_Y)\otimes1,\qquad
           \tau_x=\tau^Y_x\otimes V_x .
$$
把原真空向量在重数中的标签记为 $e_0$。记 $p=|\Omega_Y\rangle\langle\Omega_Y|\otimes1$ 在其余部分延零。$p$ 属于 $\mathfrak B$，与物理平移和原列的 Lorentz 共轭酉交换。固定实际切线时，后一点可直接用固定群元搬运任一紧支撑平移光滑元，它在全局表示中仍为同一目标网共轭。因真空表示协变且真空不变，其整个中心支撑保持，$p$ 亦然。换切线版本若采用相同的协变识别，可照此使用。

先取 $\eta\in pP\mathcal L$ 有共同物理紧带且原代表满足 (6) 的一致连续模。对固定非负紧支光滑横窗 $g$，按[普通角从属](../massless/affiliation.md)及[真空副本 (2)](../massless/singular.md#真空副本)，角常值 $\eta$ 与 $H'_{n(t),g}$ 的期望对任一紧角段积分为零。这里 $n(t)$ 为原轴附近的光向，几何标架可用[普通角 (1)](../massless/ordinary.md)。该积分结论本身只给普通角压缩，不能直接作定点代入。

在这里可核对一致连续性。取将 $n$ 及横轴送到相应标架的零旋转 $S_t$。写 $\eta=[\eta_j]$，则
$$
          \langle \eta_j,H_{n(t),g}\eta_j\rangle
            =\langle U_j(S_t)^*\eta_j,H_{n,g} U_j(S_t)^*\eta_j\rangle .
$$
在紧角段内搬运后仍是共同物理带，故右侧有一致 $b$ 上界。由于原代表在此角参数下关于 $t$ 有超滤一致连续模，即
$$
       \lim_{\epsilon\downarrow0}\lim_{\mathcal U}
             \sup_{|t|\le\epsilon}
                       \|(U_j(S_t)-1)\eta_j\|=0,                    \tag{6}
$$
每个足够短的固定角段平均与原轴值相差任意小。因而原轴的定点读数为零。下文说明 (6) 如何在切出第一因子真空时保留。

对任一取值在 $[0,1]$、原点附近为一的光滑紧支窗 $f$，置 $f_R(y)=f(y/R)$。原网有
$$
           0\le b-H_{n,f_R}\le C R^{-2} Q .                       \tag{7}
$$
这是 $\mu$ 的二阶矩，由 $1-f_R(y)\le C R^{-2} y^2$ 得出。在 $b$ 有界带上同时以 $b$ 控制。由 $Q$ 谱紧性，先在 $Q\le L$ 用 (7)，余下用 $b$，得 $\langle\eta,b\eta\rangle=0$。前向锥迫使物理谱在 $n$ 的闭射线上。由 (6) 给出的旋转范数连续性，不同非零射线谱互相正交，故只能是零谱。由 (1) 得 $\eta\in\mathbb C\Omega$。

(6) 对全 Lorentz 群的版本指在恒等元收缩的紧邻域取上确界，可用有限组局部坐标的一参数群表示。满足它的向量类构成闭子空间 $\mathcal L_{\rm c}$，不依赖代表。任一固定共同的光滑紧能量截断保持此空间。确实群元令截断乘子改为相应线性变换后的动量函数，靠近恒等元时在前向锥上一致趋回。故前段可去掉 $\eta$ 的能带要求。另一方面 $\mathcal L_{\rm c}$ 约化 $\mathfrak B$。取固定菱形上局域算子的平移和 Lorentz 小群卷积。可用[共同局域提升](../massless/local.md#共同有界区域的提升)及群卷积，固定切线时还可直接取常值列。共轭的算子范数连续模由卷积核的一次范数平移差给出，故乘这些算子及其伴随保持 $\mathcal L_{\rm c}$。在固定切线上，小群卷积支撑在同一略大菱形，强星趋于原元，由局部正规性知这些磨光元在 $\mathcal L$ 上生成 $\mathfrak B$。在变动切线上若已知提升的群卷积同样给目标网的群卷积，此证明照用。仅知道各**固定** Lorentz 元的作用，不自动给序列代表的 (6)，所以 (2) 明取该条件。

于是对 $\xi\in P\mathcal L_{\rm c}$ 的含义宜写成 $\xi\in P\mathcal L\cap\mathcal L_{\rm c}$，无需断言 $P$ 自身保持 $\mathcal L_{\rm c}$。对任一 $A\in\mathfrak B$，$pA\xi$ 同时属于 $pP\mathcal L$ 和 $\mathcal L_{\rm c}$，故为原真空倍数。在 $Z_{\rm vac}$ 上可取 $A$ 为第一因子上的任意矩阵单位乘重数恒等，得 $Z_{\rm vac}\xi\in\mathcal H_Y\otimes e_0$，即 (2)。

## 尚未触及的表示

以上只用抛物线剖面及其法向型，未由半侧模包含建立全局正规性。若 $\xi$ 还弱零，则 (2) 给 $Z_{\rm vac}\xi=0$。要在此基础上排除 $\xi\ne0$，例如可再证明其平移循环子空间对某枚有界盘的整个外部代数正规，接 [07 外部判据 (1)–(3)](../massless/exterior.md)。目前未得到该输入。
