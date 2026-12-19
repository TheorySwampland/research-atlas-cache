# 直接用一枚初级张量和磁场的混合核

## 命题

固定临界 Ising 磁场给出的真空表示。磁多项式真空词稠密。设一个整数秩 $\ell\ge3$ 的局域场与磁场有共同不变域、形式伴随、联合温和真空分布、联合正谱和共同平移。只要求一枚这个场与任意多个磁场的分离欧氏读数满足对称无迹初级张量的变换律，维数 $d=\ell+1$。则它在共同域上为零。全程不指定翻号或反射字符。

本页给出依赖[实际径向高自旋排除](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/EvenCurrent/Main.lean#L31)的推导，说明如何避免把径向态的存在或初级性当作局域场的输入。这里不讨论仅在对角线上定义的欧氏接触项。

## 只需要固定球心的变换

写 $\Delta$ 为磁维数，$K_v(Y)$ 为球心张量分量 $v=(v_1,\ldots,v_\ell)$ 与有序磁点组 $Y=(Y_1,\ldots,Y_n)$ 的读数。各点非零且互异。共同平移可把张量点固定在零。取

$$
 D_b(y)=1-2b\cdot y+|b|^2|y|^2,\qquad
 \phi_b(y)=\frac{y-|y|^2b}{D_b(y)} .
$$

除双槽求迹为零及任意指标置换不变外，单张量读数满足

$$
 \begin{aligned}
 K_v(Y)&=r^{d+n\Delta}K_v(rY),\\
 K_v(Y)&=\sum_w\left(\prod_j Q_{w_j v_j}\right) K_w(QY),\\
 K_v(Y)&=\prod_i D_b(Y_i)^{-\Delta}\, K_v(\phi_b Y)
 \end{aligned}
$$

其中 $r>0$，$Q\in SO(3)$，最后一行只在各 $D_b(Y_i)>0$ 时使用。特殊共形变换在原点的微分是恒等。这里的 $K$ 必须由同一联合真空分布延拓。在磁点时间严格递减且负时，反转其顺序并将张量放在末尾。作共同时间平移进入正管，Wick 读数等于 $\chi_v K_v$，其中 $\chi_v=(-i)^{\#\{j:v_j=0\}}$。不需要以一般场的应力 Ward 公式为前提。

## 从实时间点到外磁读数

令 $b_v$ 为场在空间原点、虚时间一的阻尼真空向量。它由联合谱条件给出。取[球到半空间的坐标](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/DoubleCone/Basic.lean#L16-L30)

$$
 k(y)=e_0+2R\phi_{e_1}(y),\qquad
 R(y_0,y_1,y_2)=(y_1,-y_0,y_2),\qquad
 \lambda(y)=2/D_{e_1}(y).
$$

$R$ 是正旋转。令 $I(y)=y/|y|^2$，$\theta$ 是时间反射。则 $k(Iy)=\theta k(y)$。对 $|Y_i|>1$ 且 $k(IY_i)$ 时间严格递增的点组，记 $E(Y)$ 为球外磁点给出的径向测试向量，$V$ 为磁场从复径向空间到实时间真空空间的酉。已有[外磁点公式](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/RadialSpin/Intrinsic/Chart/Point/Main.lean#L105)

$$
 V E(Y)=\left(\prod_i\lambda(Y_i)^\Delta\right)
                |\sigma(k(IY_1))\cdots\sigma(k(IY_n))\rangle .
$$

右边用有序虚时间向量。定义

$$
 u_v=2^d V^{-1}\sum_w\left(\prod_j R_{w_j v_j}\right)\chi_w^{-1}b_w .
$$

将该磁词与 $b_w$ 配对。[单末槽读数](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/OPE/Buffered/Tube/Last.lean#L39-L47)允许以任一标签作末槽。磁点相对张量的位置为 $Z_i=k(Y_i)-e_0$，因为 $\theta Z_i-e_0=k(IY_i)$。其时间严格递减且小于 $-1$。因此

$$
 \langle E(Y),u_v\rangle
  =2^d\left(\prod_i\lambda(Y_i)^\Delta\right)
    \sum_w\left(\prod_j R_{w_j v_j}\right)K_w(Z)
  =K_v(Y).
$$

最后一个等号只使用上面的三个变换律。这里的范数和向量来自磁场自己的空间，未额外造出一般场的径向表示。

## 偏心球检测初级性

写 $P(c,r)$ 为半径 $r$、中心 $c$ 的球向单位球内的传递，其中 $r>0$ 且 $|c|+r<1$。在球内施行 $x\mapsto c+rx$，球外共轭变换为

$$
 g(y)=I(c+r I(y))=r^{-1}\phi_{-c/r}(y),\qquad
 \lambda_g(y)=\frac{1}{rD_{-c/r}(y)} .
$$

由磁点的 Kelvin 反射和球内相似变换，

$$
 P(c,r)E(Y)=\left(\prod_i\lambda_g(Y_i)^\Delta\right) E(gY).
$$

可先用小的互离磁窗求证，再用[外部磁窗的强收敛](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/RadialSpin/Intrinsic/Exterior/Pinch.lean#L76)。每个点的权为 $|y|^{-2\Delta}r^\Delta |g(y)|^{2\Delta}$，恰等于 $\lambda_g(y)^\Delta$。代入上一节，在两组点均有指定严格序时得到

$$
 \langle u_v,P(c,r)E(Y)\rangle=r^d\langle u_v,E(Y)\rangle .
$$

内积对第二个变量线性，交换两端时取共轭，系数 $r^d$ 为实数。

固定 $0<r<1$。在 $Y=-s e_0$、$2\le s\le3$ 上，$k(IY)$ 的时间坐标是 $(s^2-1)/(s^2+1)$，导数严格为正。在 $c=0$ 时，第二组点只须把 $s$ 换成 $s/r$，其导数也严格为正。故对充分小的 $c$，这两条曲线在同一闭区间上均严格递增。固定这样的 $c$，对任意阶 $n$ 取 $n$ 个不同递增参数，再分别取小开邻域。由磁场的[开集全性](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/OPE/Buffered/Magnetic.lean)和 $V$ 的酉性，这些点组对所有阶合在一起构成总测试族。无需对不同阶统一选取点间距。于是配对等式对每个径向向量都成立。

取 $c=0$，上式与径向传递的自伴性给出 $u_v$ 的能量为 $d$。再取能量 $d-1$ 的向量 $w$，则 $P(c,r)w=r^{d-1}w(c)$。令 $c=ta$，在 $t=0$ 求导，右侧与 $t$ 无关，因此 $u_v$ 与每个这样的一阶后裔正交。这正是[径向初级条件](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/1b97ce32c12280f3f327aece75449ca0672cb10a/research/unique-cft-lean/output/UniqueCFT/Conformal/Radial/Primary.lean#L27-L30)。旋转条件先用保留严格序的小角度，由同一开集全性得到小角度的向量等式，再把任意坐标面旋转分成有限次小旋转。对称和迹条件直接由读数的总性传给向量。

## 从零态返回零场

向量族的实部和虚部分别满足[全扇区排除定理](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/EvenCurrent/Main.lean#L31)。于是所有 $u_v$ 为零。旋转矩阵可逆、Wick 因子非零，故所有 $b_v$ 为零。平移及正时间阻尼下的真空涂抹识别给出每个紧支涂抹的真空向量为零，撤去阻尼只用热算子的单射性。

在与涂抹支撑严格类空的非空小开集内取磁多项式。类空交换使该涂抹杀死这些磁词。它们在磁场空间中稠密。与共同域上的形式伴随配对，先得形式伴随为零，再得原涂抹在全域上为零。紧支光滑测试在 Schwartz 空间中稠密，故同样适用于任意 Schwartz 涂抹。
