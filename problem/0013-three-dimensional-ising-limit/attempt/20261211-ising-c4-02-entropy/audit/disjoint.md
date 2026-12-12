# 分离横窗的二重对易子

本端 ising-c4-02，Lacia。下文为 2026-12-11 本机候选推导，依赖 [08 的增广代数与型域界](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[混合推进荷](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)、[有界剖面通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)、[应力真空谱](../../20261211-ising-c4-08-even-spectrum/parabola.md) 和 [本端二重对易子](../metric.md)。这些输入尚未全部独立复核。使用伸缩不变概率与增广代数。工作对象为其直积分，不把此结果直接转移给磁权平均。

## 结论

坐标为 $2du\,dv-dy^2$，$a=P_u,b=P_v,E=1+a+b$。$H_g=bG_g$ 是有界光面剖面 $g$ 的模平移。令
$$
      K_g=i[a,H_g],\qquad
      D_{fg}=\tfrac12[G_f,[\mathsf L,G_g]],\qquad
      \mathsf L=2ab=k^2+M^2 .
$$
前者指 $\operatorname{Dom}\sqrt E$ 上的连续型，后者在 $b>0$ 的内部与横向空间上有界。若 $f,g\in C_c^\infty(\mathbb R)$ 实且支撑相距正数，则
$$
              \boxed{\quad [K_g,H_f]=-i b D_{fg}=0.\quad}          \tag{1}
$$
二重对易子的因子由 $a=\mathsf L/(2b)$ 得出，采用右线性内积。$b=0$ 上各电荷为零。证明不先假定 $D_g$ 保持任何正次法向能量域。

思路是同时把 $H_f$ 与 $K_g$ 在法向上磨光，再截断纵向的两个尾部。为把真空上的尾估计移到算子作用上，需要同一向量的正、反楔两种有界代表。用推进 Gaussian 取得这样的代表，再由 Tomita 图和 Gevrey 尾把原紧测试的通量公式传给这批代表。

## 输入的形式

$H_p(w)=e^{iwa}H_p e^{-iwa}$，$p$ 是任一实光滑有界剖面且各阶导数有界。使用
$$
  \|H_p\xi\|\le C_p\|b\xi\|,\qquad
  |K_p(\xi,\eta)|\le C_p\|\sqrt E\xi\|\|\sqrt E\eta\|,\qquad
  \|\sqrt E H_p\eta\|\le C_p\|E^{3/2}\eta\| .                       \tag{2}
$$
第一条来自与 $b$ 强对易及模序。第二条见 [08 型估计 (5)–(6)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#法向半阶域)。最后一条由第二条移 $a$ 至另一槽，再用 $H_p$ 的 $b$ 界及 $b$ 对易，亦可由 [metric (1)](../metric.md) 的图域界按 $b$ 纤维积分得到。具体地在 $\mathcal D_\infty=\bigcap_n\operatorname{Dom}E^n$ 上，
$$
 |\langle E\xi,H_p\eta\rangle|
 \le |K_p(\xi,\eta)|+
        |\langle H_p\xi,E\eta\rangle|
 \le C_p \|\sqrt E\xi\|\|E^{3/2}\eta\|.
$$
对 $E$ 截断即得。三条都适用于平移后同一生成元。

$W(d,e)=\{u<d,\ v>e\}$，$W'(d,e)=\{u>d,\ v<e\}$。测试为相应开楔内紧局域、有界、Hermitian、经紧支 Poincaré 磨光的算子，允许有限和。若 $A_0,C_0$ 在 $W(w,0),W'(w,0)$ 两侧，其支撑的 $v$ 坐标分别严格高于、低于某个小开区间，$\rho$ 是零到一的实光滑阶跃，导数支在这一区间，则 [08 通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md) 在平移后给
$$
 \langle C_0\Omega,H_f(w) A_0\Omega\rangle=
 \int f(y)\rho(v)\,
        \mathcal I(T_{vv}(w,v,y)\Omega,C_0 A_0\Omega)\,dv\,dy,
 \qquad \mathcal I(j,z)=\langle j,z\rangle-\langle z,j\rangle .       \tag{3}
$$
允许 $\rho$ 在 $v=0$ 附近的共同余量内过渡。不同过渡相减紧支，在此为空间类空的配对差。$\mathcal D_\infty$ 上的实应力涂抹保持该域，真空二点给各分量范数，紧支小片的闭包从属于相应局部代数，见 [08 应力算子](../../20261211-ising-c4-08-even-spectrum/operator.md)。下文只对紧支流谈算子作用。

## 法向磨光

固定 $1<\sigma<2$。取实 Gevrey $\sigma$ 窗 $\lambda$，支于 $(-1,1)$、积分一，$\lambda_\delta(w)=\delta^{-1}\lambda(w/\delta)$。另取 Gevrey $\sigma$ 阶跃 $\rho$，在 $(-\infty,-1]$ 为零，在 $[1,\infty)$ 为一，$\rho_+(v)=\rho(v/\delta)$，$\rho_-=1-\rho_+$。定义
$$
   F_\delta=\int\lambda_\delta(w)H_f(w)dw,\qquad
   G_\delta=-\int\lambda_\delta'(w)H_g(w)dw.                        \tag{4}
$$
本页 $G_\delta$ 专指 $K_g$ 的法向平均，与 $G_g=H_g/b$ 的下标相区别。$F_\delta$ 由 $Cb$ 控制，$G_\delta$ 由 $C\delta^{-1}b$ 控制，二者在 $\operatorname{Dom}b$ 对称。作为型 $G_\delta=\int\lambda_\delta(w)K_g(w)dw$。

与 (4) 对应的局部应力密度分别为
$$
        L_F=f(y) T_{vv},\qquad L_G=-g'(y)T_{yv}.
$$
令 $j_\pm^P$ 为 $\lambda_\delta(u)\rho_\pm(v)L_P$ 全积分的真空向量，$P=F,G$。先沿 $v$ 加光滑大截断再取 Hilbert 极限，下一节给出估计。对任意紧测试 $A_0,C_0$，若分别在
$$
     W(-\delta,\delta),\qquad W'(\delta,-\delta),
$$
设 $x_0=A_0\Omega,c_0=C_0\Omega$，则
$$
 \begin{aligned}
 \langle c_0,P_\delta x_0\rangle&=\mathcal I(j_+^P,C_0 x_0),\\
 \langle x_0,P_\delta c_0\rangle&=\mathcal I(j_-^P,A_0 c_0).
 \end{aligned}                                                      \tag{5}
$$
$F$ 的第一式直接积分 (3)。$G$ 用 $\partial_u T_{vv}=\partial_yT_{yv}-\partial_vT_{uv}$。因阶跃导数项的支撑与两测试均类空，$\rho_+' T_{uv}$ 的配对差为零。可在 Fourier 侧 $b>0$ 把守恒移入法向积分。阶跃变换由其导数除以 $b$ 给出，$T_{vv}$ 与 $T_{yv}$ 分别含 $b^2,b$，下面的真空范数极限排除 $b=0$ 附项。最后 $j_+^P+j_-^P=0$，取共轭即第二式。

## 真空向量的远尾

取实光滑 $\zeta$，$|s|\le1$ 取一，$|s|\ge2$ 取零。$L=d_0/\delta$，$d_0>0$ 固定。以 $\zeta(v/L)$ 乘上述窗得到 $j^{P,\mathrm{loc}}_\pm$，差记为 $r^P_\pm$。有
$$
      \|r^F_\pm\|=O(\delta),\qquad
      \|r^G_\pm\|=O(1),\qquad r^G_\pm\rightharpoonup0 .             \tag{6}
$$
事实上远尾的纵窗在两侧分别是 $\mathbf1_{\pm v>0}(1-\zeta(v/L))$，其变换在 $b>0$ 有 $C_N b^{-1}(1+Lb)^{-N}$ 界。按 [08 应力谱](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)，测度是 $db\,dk\,dM/b$，$a=(M^2+k^2)/(2b)$。两类系数的上界为
$$
 C_N b (1+Lb+\delta a+|k|)^{-N},\qquad
 C_N (M+|k|)(1+Lb+\delta a+|k|)^{-N}.
$$
令 $b=\delta B$ 即得 (6)。积分在 $B=0$ 收敛可见于 $k,M$ 同按 $\sqrt B$ 缩放，在无穷端增大 $N$ 即可。$G$ 的范数集中在趋零的正 $b$ 带，故弱趋零。固定 $\delta$ 后让 $L\to\infty$ 则两者都范数趋零，同一估计用于整条 $\zeta(v/L)$ 也给出全流真空向量为零。更严格地，所有变换先对有限截断写出，截断间的差只用上面两个远端长度的界相加即可。这给 $j^P_\pm$ 的真空极限和 (5) 中的和为零。

## 两种有界代表

以下先处理正楔一端。固定 $A_*$ 为 $W(0,0)$ 内任一紧测试，取扩楔 $W_x=W(4\delta,-4\delta)$，代数记 $M_x$。令 $B_x=-\log\Delta_x/(2\pi)$，$V_s=e^{isB_x}$，按楔模协变是关于扩楔顶点的推进。固定 $\tau>0$，令 $p(s)$ 为归一化 $\exp(-s^2/\tau^2)$。设
$$
 A=\int p(s)V_s A_* V_s^* ds,\qquad x=A\Omega .
$$
$A$ 属于 $M_x$ 自伴，关于 $V_s$ 的共轭为整解析元。设 $J_x$ 为模共轭，$\alpha_s=\operatorname{Ad}V_s$，则
$$
        D'=J_x\alpha_{i\pi}(A)J_x\in M_x',\qquad
        D'\Omega=x .                                               \tag{7}
$$
确实 $\alpha_{i\pi}(A)\Omega=e^{-\pi B_x}A\Omega=J_x A\Omega$。整延拓把核换成 $p(s-i\pi)$。所以 $\|A\|,\|D'\|$ 一致有界，两族在 $\delta\downarrow0$ 时强星收敛，因为模数据为平移共轭，核绝对可积。

取实 Gevrey $\sigma$ 截断 $\chi$，在 $[-1/2,1/2]$ 取一，支于 $(-1,1)$。设 $T=\tfrac12\log(1/\delta)$，令 $A_0$ 把 $A$ 的核换为 $p(s)\chi(s/T)$，$x_0=A_0\Omega$。对充分小 $\delta$，$A_0$ 局域于 $W(-\delta,\delta)$ 的紧子集。因为原测试的两侧余量均固定为正，推进后至少为 $c\sqrt\delta-4\delta$。同时
$$
       \|A_0-A\|+\|E^m(x_0-x)\|
           \le C_m\exp[-c_\tau\log^2(1/\delta)]                     \tag{8}
$$
对每个固定 $m$ 成立，$c_\tau>0$ 可取与 $m$ 无关。平移能量的第 $m$ 阶图范数至多多付 $C_m e^{m|s|}$。故 $x_0,x$ 对 $\delta$ 取零均在各平移图范数收敛至原点推进下的同一 Gaussian 卷积。$A_0$ 可用有限个搬运后测试的和逼近，固定 $\delta$ 在所有所需图范数收敛。因此 (5) 适用，不需要一整条推进轨道共含于一枚小菱形。

反端取紧测试 $C_*$，对 $W'_c=W'(-4\delta,4\delta)$ 自身的模推进作相同卷积，记为 $C,C_0$，$c=C\Omega=D\Omega$，$D\in\mathcal M(W'_c)'$。对应的模推进是通常推进换号再平移。$C_0$ 在 $W'(\delta,-\delta)$，两端的界相同。

## Tomita 图的恢复

固定 $P=F$ 或 $G$，暂记 $j=j_+^P$。对正端定义
$$
           z=P_\delta x_0+A_0 j-D'j .
$$
$A,A_0$ 都在 $M_x$。取任意有界 Hermitian 紧测试 $C_1$ 于 $W_x'$，$c_1=C_1\Omega$。因 $j$ 是 $M_x$ 的实真空向量，$\langle c_1,D' j\rangle=\langle j,C_1 x\rangle$。这可先将 $j$ 以 $M_x$ 的有界自伴真空向量逼近，逐个交换 $D'$ 和 $C_1$ 与实正楔测试。由 (5)，
$$
      \langle c_1,z\rangle
        =\langle j,C_1(x_0-x)\rangle
        =\langle (A_0-A)j,c_1\rangle .                             \tag{9}
$$
这里不要求 $D'$ 与 $C_1$ 对易。$j$ 的实归属可由切向有限截断及 [08 增广网 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 得到，因 $|u|<\delta$ 及 $v>-\delta$。对楔紧测试的真空向量在 $M_x'$ 的标准实空间实稠密，由楔对偶、内菱形生成和局部平滑逼近得到。于是 (9) 蕴含
$$
    z\in\operatorname{Dom}S_x,\qquad S_x z=(A_0-A)j,
           \qquad S_x=J_x e^{-\pi B_x}.                            \tag{10}
$$
例如令 $w=(A_0-A)j$，则 $(z+w)/2$ 及 $(z-w)/(2i)$ 均与对楔实空间虚内积正交，故均在 $M_x$ 的标准实空间。

还要避免把 $S_x$ 的逆当作有界算子。以下界中 $p_0$ 为某个固定常数，独立于 $n$ 和 $\delta$，
$$
             \|B_x^n z\|+\|B_x^n j\|
                    \le C^{n+1}(n!)^\sigma\delta^{-p_0}.            \tag{11}
$$
逐项验证如下。

* 对 $A_0,D'$ 的共轭轨道，把导数移到卷积核，$L^1$ 导数界为 $C^{n+1}(n!)^\sigma$。这里 $T\ge1$，Gaussian 连同固定虚位移可用单位圆 Cauchy 界，有额外 $e^{|s|}$ 权时也成立。因此 $V_s x_0$ 的导数在 $b$ 图中有相同界。
* 对 $P_\delta$ 的共轭，$H_p(w)$ 换成 $e^s H_p(d+e^{-s}(w-d))$，$d=4\delta$，因为纵向平移与 $H_p$ 对易。按 $w/\delta$ 换元后，核变换在尺度一的紧集，导数 $L^1$ 界为 $C^{n+1}(n!)^\sigma$，若原为 $\lambda_\delta'$ 则多一个 $\delta^{-1}$。由 (2) 在 $b$ 图上读此估计。
* 对 $V_s j$，应力张量指标只添固定指数，横窗不动。$(u-4\delta)/\delta,(v+4\delta)/\delta$ 上的两窗受相反的一次伸缩。$n$ 次导数后再取任意固定阶的尺度一导数，都有 $C^{n+1}(n!)^\sigma$ 上界。阶跃的非常数部分只需对其纵向导数取紧支半范数。由上一节的 Fourier 估计把 $L$ 换成 $\delta$，每个向量范数至多增加一个固定的 $\delta$ 逆幂。例如粗略地在 $a,b$ 取 $\delta$ 尺度的迅降，令 $b=B/\delta,M=N/\delta,k=K/\delta$ 即可。

上述紧窗的 Gevrey 界也可直接展开 $(r\partial_r)^n=\sum_j S(n,j)r^j\partial_r^j$，其中 $j!S(n,j)\le j^n$。因 $j\le n$，用 $n^n\le e^n n!$ 和 $(j!)^{\sigma-1}\le(n!)^{\sigma-1}$ 收入同一上盖。算子与向量的乘积用 Leibniz 即得 (11)。

由 (11) 优化 $n$，高推进谱尾 $\|\mathbf1_{|B_x|>L_0}z\|\le C\delta^{-p_0}\exp(-cL_0^{1/\sigma})$。低谱则由 (8)、(10) 得
$$
   \|\mathbf1_{|B_x|\le L_0}z\|
       \le e^{\pi L_0}\|(A_0-A)j\|
       \le C\delta^{-p_0}e^{\pi L_0-c_\tau\log^2(1/\delta)} .
$$
取 $L_0=c_\tau\log^2(1/\delta)/(2\pi)$。因 $\sigma<2$，高低两项均快于任意正幂趋零。结合 (8) 并对反端用 (5) 第二式重复，即得
$$
 \begin{aligned}
       P_\delta x_0&=(D'-A)j_+^P+O_N(\delta^N),\\
       P_\delta c_0&=(D-C)j_-^P+O_N(\delta^N).                       \tag{12}
 \end{aligned}
$$

## 局部流的交换

以 $P^{\rm loc}$ 表示 $\lambda_\delta(u)\zeta(v/L)L_P$ 的紧平滑流。对 $x,c$，有
$$
 \begin{aligned}
      P^{\rm loc} x &=D' j_+^{P,\mathrm{loc}}+A j_-^{P,\mathrm{loc}}+O_N(\delta^N),\\
      P^{\rm loc} c &=C j_+^{P,\mathrm{loc}}+D j_-^{P,\mathrm{loc}}+O_N(\delta^N).
 \end{aligned}                                                     \tag{13a}
$$
正端的正半片紧含于 $W_x$，反端的负半片紧含于 $W'_c$，故分别用 $D',D$ 交换，精确得到相应项。另两项需先换为紧截断。具体地，负半片未必在 $W'_x$，但与 $A_0$ 严格类空。正半片也与 $C_0$ 严格类空。因此对 $x_0,c_0$ 分别得到 $A_0 j_-^{P,\mathrm{loc}}$ 与 $C_0 j_+^{P,\mathrm{loc}}$。由 (8) 的各阶图估计，局部流的有限阶能量界只有涂抹 Schwartz 半范数的固定多项式损失，故换回 $x,c$ 和 $A,C$ 各只损失 $O_N(\delta^N)$。

由 (6)、(12) 及 (13a)，
$$
 \begin{array}{ll}
    F_\delta x_0-F^{\rm loc}x=O(\delta),
       &F_\delta c_0-F^{\rm loc}c=O(\delta),\\
    G_\delta x_0-G^{\rm loc}x\rightharpoonup0,
       &G_\delta c_0-G^{\rm loc}c\rightharpoonup0 .                \tag{13}
 \end{array}
$$
弱收敛使用两端代表在 $\delta\downarrow0$ 时的强星收敛。$F_\delta x_0,F_\delta c_0$ 在 $\sqrt E$ 图中强收敛到 $H_f x_\infty,H_f c_\infty$，$x_\infty,c_\infty$ 是上述 Gaussian 极限，见 (2) 和 (8)。同时
$$
        \|G_\delta x_0\|+\|G_\delta c_0\|=O(\delta^{-1/2}).
$$
事实上 $\|(H_g(w)-H_g)x_0\|\le C\sqrt{|w|}$，因为一侧用 $\sqrt a H_g x_0$，另一侧用 $b\sqrt a x_0$，再用 (4) 的导数积分零。$c_0$ 相同。

若两支撑距离为 $d_1>0$，取 $16 d_0<d_1^2$。两个局部流的支撑严格类空，因 $2|\Delta u||\Delta v|\le16\delta L=16d_0$。用小片从属性和实应力在 $\mathcal D_\infty$ 上的对易性，
$$
       \langle G^{\rm loc} c,F^{\rm loc} x\rangle
         -\langle F^{\rm loc} c,G^{\rm loc} x\rangle=0 .
$$
由 (13)，换成 $G_\delta,F_\delta$ 与 $c_0,x_0$ 后误差趋零。按 (2) 及 $G_\delta$ 的型平均取极限，得
$$
      K_g(c_\infty,H_f x_\infty)-K_g(H_f c_\infty,x_\infty)=0 .
$$
这是 (1) 左端的矩阵元。令固定 Gaussian 宽度 $\tau\downarrow0$，在平移图中恢复任意原始紧测试。由 [08 图稠密性](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#有界测试的混合公式)，两端复张成各自于 $\sqrt b$ 图中稠密。而 $bD_{fg}$ 的型在该图上连续。故得 (1)。

本页只核对从光面通量和局部应力输入到 (1) 的推导。最后从横窗分离到一般剖面的推广须另用 (1) 的双线性及正型上盖。
