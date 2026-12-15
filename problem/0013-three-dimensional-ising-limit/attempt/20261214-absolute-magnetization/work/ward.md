# 从菱形的模生成元到全部磁矩的特殊共形恒等式

采用[菱形的平移公式 (1)](diamond.md)、[共同域 (1)–(2)][domain]、[实时间磁场的能量界 (2)–(4)][energy]、[标量磁场选择 (4)–(5)][magnet]及各自候选前件。这里只处理[两个盘 (6)][two]适用的实际切线，特别包括[内角取等 (7)](inner.md)中经由净损失获得整份趋锥等号的 $Q$。沿用该切线的 OS 重构、局域性、平移正能量、严格滑动幂、分离点的管内解析性和矩可积上盖。这里的目标是从**模等号**取得固定场的保角搬运，省掉在这一步另行调用[分离应力的迹][stress]。没有把这些模等号推广到任意有尺度律的场。

令 $\phi$ 为重构的标量磁场，$\Omega$ 为真空，$D,H,B_j,K_R,Q_0$ 如[菱形稿](diamond.md)。真空在这些生成元下为零。按[磁场选择][magnet]，伸缩由 $e^{isD}$ 实现，
$$
 e^{isD}\phi(x)e^{-isD}=e^{s\Delta}\phi(e^s x),
           \qquad \Delta<1 .
$$
点式按算子分布读取。写 $x=(t,\mathbf y)$，定义实时间一阶算子
$$
       \mathcal L_0=t\Delta+\tfrac12(t^2+|\mathbf y|^2)\partial_t
                                      +t\,\mathbf y\cdot\nabla_{\mathbf y}.
$$
**结论。** 对每个 $n$，真空磁矩 $W_n$ 以分布满足
$$
       \boxed{\qquad\sum_{j=1}^n\mathcal L_{0,j}W_n=0 .\qquad}     \tag{1}
$$
从而分离欧氏磁矩有维数 $\Delta$ 的 Möbius 协变。所用的零时面真空和开片代数有相应的空间保角搬运。

## 小窗上的余项

取实非负光滑单位积分的时空窗 $g$，支于原点单位小菱形，写 $g_h(x)=h^{-3}g(x/h)$。先对 $\phi(g_h)\Omega$ 再作一份宽 $h$ 的实时间光滑概率平均，所得向量为 $v_h=\phi(\widetilde g_h)\Omega$，$\widetilde g_h$ 是另一固定形状的尺度窗。由伸缩和[共同域 (2)][domain]，取 $R_h=C_1 h$，$C_1$ 为固定充分大数，
$$
   \|v_h\|\le C h^{-\Delta},\qquad
   \|H v_h\|\le C h^{-1-\Delta},\qquad
   \|K_{R_h}v_h\|\le C h^{-\Delta}.
$$
第一式也适用于磨光前。第二式把时间导数移给磨光核。第三式对磨光前的实场用[能量界][energy]的自伴闭包，它从属于支撑小菱形。$K_{R_h}$ 的内、外各有共同尺度的测试菱形。故
$$
          \|Q_0 v_h\|
       =\|(\tfrac12R_h^2 H-R_h K_{R_h})v_h\|
                      \le C h^{1-\Delta}\to0 .                     \tag{2}
$$
由[菱形稿末节](diamond.md#实时间磨光后的用法)，这里的 $Q_0 v_h$ 也可用任一固定的大 $R$ 计算。对实平移用该稿 (1)，得到
$$
 iQ_0 U(x)v_h
   =U(x)\big[iQ_0+t\,iD+t\,iP(x)
                 -\tfrac12(x,x)iH+\textstyle\sum_j y_j iB_j\big]v_h .
                                                                    \tag{3}
$$
左边始终按固定的 $R$ 计算。

以任意实紧支光滑 $f(x)$ 乘 (3) 积分。右边 $Q_0$ 项由 (2) 消失。$iD$ 在 $v_h$ 上给 $\Delta$ 和窗内变量 $z$ 的 $z\cdot\partial_z$，每个 $iB_j$ 只给窗内变量的 $z_j\partial_{z^0}+z^0\partial_{z_j}$。后两类带 $z$ 的项积分后都趋零。具体地，场的宗量为 $x+z$，在 $x$ 上将导数分部，测试为 $f$ 乘固定多项式后再求导。当 $|z|\le C h$ 时这些平移测试在同一光滑紧表内，另有 $O(h)$ 的系数。由场向量分布的连续性即得范数趋零。平移生成元给
$$
         t\, x\cdot\partial_x-\tfrac12(x,x)\partial_t
             =\tfrac12(t^2+|\mathbf y|^2)\partial_t
                                       +t\mathbf y\cdot\nabla_{\mathbf y}.
$$
左端的 $H$ 部分按测试的光滑收敛。$K_R$ 可先在每个固定 $h$ 时按图积分，(3) 右边连续且在积分窗有界，最后用 $K_R$ 的闭性。以 $\mathcal L^{\rm tr}$ 表作用于测试的分布转置，包括变系数的散度项。于是
$$
 \boxed{\quad
     iK_R\phi(f)\Omega=\phi(\mathcal L_R^{\rm tr}f)\Omega,\qquad
          \mathcal L_R=\tfrac R2\partial_t-\tfrac1R\mathcal L_0 .
      \quad}                                                        \tag{4}
$$
此处为每个固定 $f$ 取任意充分大的 $R$ 即可。没有要求整个模群已在这个小窗上作几何变换。

## 在交换子向量上取导

固定 $R$，$M$ 为相应大菱形代数。让 $A=\phi(f)$ 和 $B=\phi(\mathcal L_R^{\rm tr} f)$ 的支撑严格在菱形内，两者为从属于 $M$ 的自伴算子。令 $K=K_R$，$V(t)=e^{itK}$。对任意有界 $X,Y\in M'$，只要 $\eta=X\Omega,\ \xi=Y\Omega$ 在 $K$ 的定义域，就有
$$
       i\langle K\eta,A\xi\rangle-i\langle A\eta,K\xi\rangle
                                      =\langle\eta,B\xi\rangle .   \tag{5}
$$
内积对第二项线性。确实 $V(t)AV(-t)$ 仍从属于 $M$，在 $Y\Omega$ 上作用为 $YV(t)A\Omega$。按 (4) 对这个向量取导得到 $Y B\Omega=B\xi$。另一方面对
$\langle V(-t)\eta,A V(-t)\xi\rangle$
取导。在第一份差商中 $A V(-t)\xi$ 强收敛到 $A\xi$，因为它等于 $V(-t)YV(t) A\Omega$。另一份差商先把 $A$ 移到 $\eta$ 上即可。这样只用模群保持代数，不曾假设 $A$ 保持模生成元的定义域。

## 在联合图范数中移开空间限制

下面说明如何把 (5) 传给局部磁场多项式向量。所需的图范数为
$$
            \|\xi\|+\|K\xi\|+\|(1+H)\xi\| .                       \tag{6}
$$
由[能量界 (2)–(3)][energy]，(5) 两边关于 (6) 连续。选择足够小于 $R$ 的 $\rho$，使共同域稿所需的半径 $2\rho$ 菱形在 $M$ 和 $M'$ 都装得下。

先取半径小于 $\rho$ 的局部有界元 $Z$。对 $Z\Omega$ 作紧支光滑的实时间磨光，得 $v$。所有实平移 $U(y)v$ 均是 (6) 中如下向量线性组合的极限
$$
        X\Omega,\qquad X\in M',\quad X\ \text{有界},\quad
                       X\Omega\in\operatorname{Dom}K\cap\operatorname{Dom}H.
                                                                    \tag{7}
$$
为证之，将 (6) 的图嵌入三份 Hilbert 空间的直和。取任一连续线性泛函消去 (7) 的图。它作用于
$$
                  (U(z)v,\ K U(z)v,\ H U(z)v)
$$
为前管全纯函数，由[菱形稿的共同域核对](diamond.md#各时间方向的仿射关系)。对实平移有连续边值，至少沿每条固定未来类时射线可连续取到。给出所需的边界控制。磨光给出 $H$ 任意阶矩。沿固定类时方向 $b$ 有 $0\le P(b)\le C_b H$，可用[共同域 (2)][domain]证明中的
$$
             1-(1-e^{-\tau P(b)})^j
$$
逼近恒等，误差 $O(\tau^j)$。对每个有正虚时的项，该稿 (1) 沿 $b$ 仍有 $e^{-c_b \tau^3 L}$ 型的模尾，在实平移紧段统一，磨光只增大实平移紧段。取 $\tau=L^{-1/6}$ 给原向量的任意幂模尾。同一证明左乘 $e^{-sP(b)}$，$s$ 在零的固定小邻域内时仍一致。由截断可知 $s\downarrow0$ 有 (6) 收敛。

当实平移将整个磨光支撑移到大菱形的类空补时，算子是平移共轭的弱积分，属于 $M'$，泛函在这一实开集为零。沿每条未来类时方向用一元边界唯一性，先从开集内的实区间进入上半面。故在前管的一份开集上为零，继而处处为零。取回实边界就证明了 (7) 的逼近。这里需要**图范数**中的逼近，只用真空循环性不足。


现在令 $Z$ 为在这一小菱形内的有限个实测试磁场的有序乘积。按[能量界 (3)][energy]，共同域 $\mathcal D_\infty=\bigcap_m\operatorname{Dom}(H^m)$ 在所有因子下不变。取自然乘积的闭包，反序乘积在 $\mathcal D_\infty$ 上给出稠密的伴随定义域，故可闭。谱酉对易给自然乘积及其闭包从属于该小菱形。$Z\Omega,Z^*\Omega$ 的范数均有限。用极分解截断 $Z_j=Z\mathbf1_{\{|Z|\le j\}}$，有
$$
           Z_j\Omega\to Z\Omega,\qquad Z_j^*\Omega\to Z^*\Omega .
$$
固定实时间磨光时，第一和第三个图分量直接收敛，第二个由[共同域 (2)][domain]作用于有界差得到 Cauchy，常数只乘两份真空范数。因而实时间磨光后的 $Z\Omega$ 仍可以按 (7) 逼近。

最后撤去这个额外磨光。$Z\Omega\in\mathcal D_\infty$，且[共同域 (1)][domain]的正虚时模尾由刚才的有界截断传给 $Z\Omega$，使用谱投影的有界性即可。重复上一段以 $j$ 阶热差逼近的论证，给出实平移紧段上 $U(y)Z\Omega$ 的模谱任意幂尾。于是在 (6) 下时间平移连续，磨光可撤去。由此 (5) 对任意两份上述局部乘积向量成立，不需要两个乘积之间互相类空。

## 求和和欧氏延拓

给任意有限组实紧支光滑测试 $f_j$，先以一枚小菱形包住全部支撑，再把 $R$ 取到上述各步都有余量。写 $A_j=\phi(f_j)$，在 (5) 分别取
$$
         A=A_j,\quad
         \eta=A_{j-1}\cdots A_1\Omega,\qquad
         \xi=A_{j+1}\cdots A_n\Omega .
$$
相加时由 $K$ 对称性相邻项精确相消，两头用 $K\Omega=0$。故 $\sum_j\mathcal L_{R,j}W_n=0$。全体时间平移已经给 $\sum_j\partial_{t_j}W_n=0$，遂得 (1)。每组支撑可以另选 $R$，相减后的式子与 $R$ 无关。

按[管内边值 (4)][energy]，(1) 延到严格有序的正虚时间差。具体对多项式系数微分后的管内函数使用同样的分布边值，差时间 Fourier 变换后在每个紧频窗内用 Cauchy–Riemann 方程，零边值给出零内值。公共时间变量可先利用平移不变性，或在该变量的多项式上逐阶比较。取 $t=i\tau$，$\mathcal L_0$ 变为
$$
       i\left[\tau\Delta+\tfrac12(\tau^2-|\mathbf y|^2)\partial_\tau
                                     +\tau\,\mathbf y\cdot\nabla_{\mathbf y}\right].
$$
于是对分离欧氏核 $S_n$，以普通欧氏内积和 $z\in\mathbb R^3$ 记位置，有
$$
  \sum_j\left[
     2\Delta (a\cdot z_j)+
        (2(a\cdot z_j)z_j-|z_j|^2a)\cdot\nabla_{z_j}\right]S_n=0 .  \tag{8}
$$
先取 $a$ 为时间方向，再用欧氏旋转和线性。可先在时间互异的分离点取式子，任意有限组互异点都有开集上的方向使投影互异，已经足以由线性得到所有 $a$。分离处的光滑性也可先在这些严格有序方向使用管内解析，再作旋转。

特殊共形变换
$$
       g_a(z)=\frac{z-|z|^2a}{1-2a\cdot z+|a|^2|z|^2},
          \qquad
       \Omega_{g_a}(z)=(1-2a\cdot z+|a|^2|z|^2)^{-1}
$$
在复合下参数相加。故沿从零到 $a$ 的分段光滑路径使用 (8)，
$\prod_j\Omega_{g_a}(z_j)^\Delta\, S_n(g_a z_1,\dots,g_a z_n)$
恒定。路径只须避开有限个不许可参数 $z_j/|z_j|^2$，$z_j=0$ 无限制。平移 $T_e$ 取单位向量 $e$，则
$$
        T_e g_e T_e(z)=(z-2(e\cdot z)e)/|z|^2 .
$$
由反射得到反演，和平移、相似变换合并给所需的空间 Möbius 协变。对一般有极点的变换，可先平移极点至零、反演后再作相似变换，只需在最终像有限的各点使用。

在分离核上变换后，Wick 型局部可积上盖排除对角附加质量，磁窗矩决定性给出联合场律的变换。限制到零时面时，在不碰极点的紧片上用面迹逼近，$2\Delta<2$ 给二点奇性的面积可积性。对保持零时面的保角变换，由[混合对偶的平面作用][patch]中从面迹联合律到代数的构造，同时搬运开片乘法、条件更新和完整代数。具体就是在整面迹律的 $L^2$ 空间上作带磁权的坐标替换，保留常数一。极点和接缝由内部开片及[补缝][slice]处理。这一步只用该文的平面搬运构造，不先用混合对偶的结论。由此可在[两端估计](collar.md)、[薄环远部](interior.md)和[沿环滚动](roll.md)中使用空间反演。

**依赖范围。** 这一结果对[净损失][net]等号经[两半轴][sector]、[高度][level]和[两个盘][two]所得的场使用。若只先给一条无其它条件的伸缩固定场，(3) 所需的模公式尚未由这句话给出。本页没有从伸缩固定单独断言任意场都有共形性，也没有控制原格的磁振幅。

[domain]: ../../20261211-ising-c4-02-entropy/domain.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[magnet]: ../../20261211-ising-c4-02-entropy/magnet.md
[two]: ../../20261214-fixed-point-subtraction/work/twodisk.md
[level]: ../../20261214-fixed-point-subtraction/work/level.md
[sector]: ../../20261214-fixed-point-subtraction/work/sectorcut.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[patch]: ../../20261214-fixed-point-subtraction/work/patch.md
[slice]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
[stress]: ../../20261211-conformal-locality/stress/trace.md
