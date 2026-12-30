# 同一张原格的四个系数

取[题面](../../../problem.md)指定的最近邻临界自由态，$\sigma,\tau$ 为独立副本，$D=\sigma-\tau,S=\sigma+\tau$，以下只读取 $\mathbb Z^2\times\{0\}$ 的**真实格站**。使用[局部中心速度](local.md)、[逐圈证明](smooth.md)的候选前提，包括 t13s [镜奇磁首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)、[任意有号磁首项](../../20261211-tangent-uniqueness/higher/signed.md)、[内外图样比较 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)在原格的版本。另用[平面迹](../../20261211-tangent-uniqueness/fk/trace.md)及[整数格距与任意格距的换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。本文为条件证明。

## 量及结论

对实表 $d$ 的光滑局部函数 $F$，记 $F_x=\partial_{d_x}F$，$x$ 为面站。要求 $F$ 关于整体翻号为奇，关于原点的格正方形对称群不变。符号 $\sigma,\tau$ 在分布上仍是原三维自旋。定义
$$
 \begin{aligned}
    \delta_i S_x&=(S_{x+e_i}-S_{x-e_i})/2,\qquad i=1,2,\\
    C(F)&=\sum_x S_xF_x(D),\\
    J_i(F)&=\sum_x (\delta_i S_x) F_x(D),\\
    B(F)&=\sum_{x,i}x_i(\delta_i S_x)F_x(D).
 \end{aligned}                                                      \tag{1}
$$
这里的 $B(F)$ 是在格站上给出中心差分的局部函数，本页不把它当作移动格点后的精确导数。用 $\ell=\ell_\sigma$ 记原格磁荷，$\ell\sigma_0=1$。用 $\mathcal D_i^{\rm lat}$ 表[镜奇磁首项 (1)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)中先取镜奇部的磁泛函乘二，于是 $\mathcal D_i^{\rm lat}(\delta_i\sigma_0)=1$。令
$$
 \begin{aligned}
    p(F)&=\ell E_\tau F(D),&
    d(F)&=\ell E_\tau C(F),\\
    b(F)&=\ell E_\tau B(F),&
    j(F)&=\mathcal D_i^{\rm lat} E_\tau J_i(F).
 \end{aligned}                                                      \tag{2}
$$
最后一项由对称性与 $i$ 无关，$J_i$ 是关于第 $i$ 坐标镜为奇的局部函数。$C,B,J_i$ 均交换偶及整体翻号奇。$F(d)=d_0$ 时四系数 $(p,d,b,j)=(1,1,0,1)$。

设 $U$ 是沿某列整数 $R\to\infty$ 得到的体磁切线，真实归一化磁单位为 $1/c_R$，即 $c_R\asymp g_R$。微观 $F$ 现在**固定**，$p=p(F)>0$。宏观 $V(d)=\Psi(d(f_l):l\le m)$ 如[平滑复合](smooth.md)，用格正方形群平均，仍有界的各阶正次导数。记 $\tau_x$ 作用在读数上将支撑移到 $x$，不与第二副本的符号混用。置
$$
   u_l=\frac1{R^2}\sum_x f_l(x/R)\frac{\tau_x F(D)}{p c_R},
                         \qquad F_R=p c_R\,\Psi(u_1,\ldots,u_m) .
$$
这里 $\tau_x F(D)$ 是 $F((D_{x+y})_y)$。沿该列有
$$
 \boxed{\begin{aligned}
    p(F_R)&\longrightarrow p(F)p_U(V),\\
    d(F_R)&\longrightarrow d(F)d_U(V),\\
    b(F_R)&\longrightarrow b(F)d_U(V)+j(F)b_U(V),\\
    j(F_R)&\longrightarrow j(F)p_U(V).
 \end{aligned}}                                                     \tag{3}
$$
$F$ 允许是前面若干个**固定**半径合成的读数。以下证明不需要宏观半径与固定微观半径的比有上界，也不对变化的微观半径要求收敛速度。

## 原格的一阶偶极

对第 $i$ 坐标镜为偶的任一局部单层函数 $H$，有
$$
       \mathcal D_i^{\rm lat}
          \frac{(\tau_{e_i}-\tau_{-e_i})H}{2}=\ell H.               \tag{4}
$$
写 $q_n=E\sigma_0\sigma_{n e_i}$，$a_n=E[H\sigma_{n e_i}]-q_n\ell H$。由有号磁首项 $a_n=O_H(q_n n^{-\epsilon})$，见[远端逼近 (2)](../../20261211-tangent-uniqueness/transport/charge.md)。要取一格差，按 05 端[大高度差稿 (4) 的核对](../../20261211-ising-c4-05/evolution/height.md#远高度送到无穷)，正自伴格层传递给每个固定 $m$ 有 $|\Delta^m a_n|\le C_{m,H}n^{-m}g_n$。具体把 $H$ 条件到包住其支撑的最后一层，传递一半距离给 $\sigma$，另一半用谱乘子 $(1-t)^m t^{\lfloor n/3\rfloor}$。在整数点 $n-1+l\lfloor n^{1-\gamma}\rfloor$，$0\le l<m$，用 $m-1$ 次插值求 $a_{n-1}-a_{n+1}$。取 $0<\gamma<\epsilon$。样本项至多 $C_{m,H}q_n n^{-1+\gamma-\epsilon}$，余项至多 $C_{m,H}g_n n^{-1-(m-1)\gamma}$。余项可按单位步长的差分 Newton 公式，先把各点替成同一低次多项式再乘样本差分系数得到。选 $(m-1)\gamma>\beta$，便有 $a_{n-1}-a_{n+1}=o(q_n/n)$。由 $q_{n-1}-q_{n+1}\asymp q_n/n$，(4) 得证。

## 原格的投影与逐圈估计

$\mathcal P$ 取 $c_R\ell E_\tau$ 或 $(c_R/R)\mathcal D_i^{\rm lat} E_\tau$，只作用于半宽 $K R$ 内的读数，$K$ 固定充分大。两者均可由距该区域正比于 $R$ 的原格外壳上确定性一致有界的权 $\mathcal W$ 表示。事实上在半宽 $2KR$ 的壳有限表上分别用磁首项和镜奇首项的一次范数界，取相对于壳边际的密度。最近邻分隔对每枚向远端的磁配对精确保留，取极限仍给等式。镜奇泛函可先同时对壳和内读数取镜奇部，因壳关于镜面不变而条件期望交换反射。

置
$$
       u_l^0=\frac1{R^2}\sum_x f_l(x/R)D_x/c_R.
$$
则 $u_l-u_l^0=o_{L^2}(1)$。更一般地 $F/p$ 可换成固定的局部整体翻号奇、交换偶读数 $A$，此时用 $aS_x$ 代替 $D_x$，其中 $a=\ell E_\tau A$。证明按[局部稿 (2) 和 (6)](local.md)，原格的 $\tau_x F/p-D_x$ 或 $\tau_x A-a S_x$ 的两层磁荷都为零。关于半径 $l$ 的外部预测上界为 $C_F g_l l^{-\epsilon}$，这里以及下文半径下限可依赖 $F$ 的固定支撑。传到两枚不交的壳，再用近端有界性与 $2\beta+2\epsilon<2$ 求和即可。对任意有界的确定权乘窗，误差仍一致，因两端用绝对值上盖，没有用到权的差分。

对于 $\psi$ 光滑，函数与前两阶导数有界，另有
$$
 \begin{aligned}
   E\left[\mathcal W\, \frac R{c_R} (\tau_x J_i(F))\,\psi(u)\right]
      =j(F)\,E\left[\mathcal W\,\frac R{c_R}(\delta_i S_x)
                                           \psi(u^0)\right]+o(1).
 \end{aligned}                                                      \tag{5}
$$
误差在 $|x|\le K R$ 的相关紧片上一致，以足够远的壳作 $\mathcal W$。核对[逐圈证明 (3)–(6)](smooth.md)的原格输入如下。

* $J_i(F)-j(F)\delta_i S_0$ 的两份磁偶极都为零，且关于第 $i$ 镜奇。逐层投影使用镜奇首项，密度积的混合项用[局部稿 (3)](local.md)同一估计。故支撑半径 $l$ 外的预测上盖为 $C_F(g_l/l)l^{-\epsilon}$，去掉相减时无 $l^{-\epsilon}$。这里的镜面以 $x$ 为心，始终穿过格站。乘 $R/c_R$ 后，物理半径 $r=l/R$ 上的上盖是 $C_F G_R(r)/r$，相减时额外付 $l^{-\epsilon}$，其中 $G_R(r)=g_{\lfloor rR\rfloor}/c_R\lesssim r^{-\beta}$。
* 删除半径 $r$ 内中心后，与下一档的输入差 $\Delta_r$ 的二次范数至多 $C_F r^2 G_R(r)$，由两层磁首项、壳分隔与格点计数得到。半径 $rR$ 降到依 $F$ 的固定常数档时，同样有四次界，且 $R(\tau_xJ_i)/c_R$ 有 $C_F G_R(r)/r$ 的四次界，均由局部有限表。
* 非末档先将 $J_i$ 投到该档内侧的原格壳，记乘单位后为 $J^*_r$。$E[J^*_r\Delta_r]=0$ 仍由交换性精确成立。与更远档的投影增益为 $(r/r')^\alpha$。于是[逐圈稿](smooth.md#逐圈控制)的两项逐档费用仍为 $C_F(r^{3-3\beta}+r^{1-2\beta+\alpha})$。取末档固定常数足够大吸收取整。先取固定小物理截断，再令 $R\to\infty$，最后将截断送零，即得 (5)。

## 四个系数的传递

$p$ 式直接将 $u$ 换成 $u^0$，用远端逼近传到切线。$C(F_R)$ 的链式求导给
$$
        C(F_R)=\sum_l\Psi_l(u)
                        \frac1{R^2}\sum_x f_l(x/R)\tau_x C(F) ,
$$
$\Psi_l$ 为一阶偏导。$C(F)$ 是上节所需的交换偶局部读数，故其和除 $c_R$ 后可在二次空间中换成对应的 $d(F)S$ 磁窗。同样可将 $\Psi_l(u)$ 换成 $\Psi_l(u^0)$，以二次范数配对控制成本。使用 $c_R\ell E_\tau$ 的有界代表，再传有限组真面读数和带远端的矩，得 (3) 次式。固定窗上有 Wick 一致矩，高度积分或面格站与格胞积分之差以二点行和控制。

$B(F_R)$ 在同一链式计算中将 $\tau_x C(F)$ 换成
$$
               \tau_x B(F)+\sum_i x_i\,\tau_x J_i(F) .
$$
第一项同上，给 $b(F)d_U(V)$。第二项应用 (5) 于 $\Psi_l$，然后在格站上精确求和分部。其连续极限的窗为 $-\partial_i(z_i f_l)$。具体有
$$
 \frac1{R^2}\sum_x f_l(x/R)\frac{x_i}{R}\frac R{c_R}\delta_i S_x
       =\frac1{R^2}\sum_x
                       \big[-\partial_i(z_i f_l)(x/R)+O(R^{-2})\big]S_x/c_R.
$$
右端括号的误差支在固定放大紧域中。换入 (5) 后 $\Psi_l(u^0)$ 不依求和指标 $x$，所以该步骤不再微分 $\Psi_l$。由 (1) 的宏观伸缩定义，极限为 $j(F)b_U(V)$，得第三式。

最后考察 $J_i(F_R)$，仅需在上述 $C(F_R)$ 的公式将 $C(F)$ 换成 $J_i(F)$。此时应用 (5) 的远偶极代表，得
$$
   j(F_R)= j(F)\mathcal D_i^{\rm lat} E_\tau
          \left[\sum_l\Psi_l(u^0)\frac1{R^2}\sum_x f_l(x/R)\delta_i S_x\right]+o(1).
$$
令 $H=c_R\Psi(u^0)$。括号内的表达在先对 $\tau$ 平均以后，与 $(\tau_{e_i}-\tau_{-e_i}) E_\tau H/2$ 的一次误差为 $O(c_R/R^2)$。确实把 $\sigma$ 整体移动 $\pm e_i$、$\tau$ 移动 $\mp e_i$，每个输入的改变量在二次空间为 $O(R^{-1})$，由离散求和分部及 Wick 界。保留一阶项恰得括号，二阶余项用有界 $\nabla^2\Psi$。先求 $\tau$ 期望后第二层的整体平移不改分布。$\mathcal D_i^{\rm lat}$ 的局部一次上盖 $O(R/c_R)$ 足够消去该误差。$E_\tau H$ 是镜偶，故 (4) 给所余一项为 $j(F)\ell E_\tau H\to j(F)p_U(V)$。至此 (3) 全证。

宏观 $V$ 可以按格正方形群直接平均，也可用在此群下封闭的有限窗族表示。格点上的窗口取样关于该群精确协变。所有有限步复合所得 $F_R$ 仍满足本页首节的对称和局部性。
