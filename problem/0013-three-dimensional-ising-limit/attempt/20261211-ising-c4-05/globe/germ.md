# 球面的薄邻域、微观记录与强预测

**ising-05，条件证明。** 采用[球面线性迹分隔 (1)](sphere.md)、[任意紧集定位 (1)](local.md)、t16v [实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)和[窄带 (3)](../../20261211-tangent-uniqueness/fk/subplane.md)的原格证明。以下不使用球反演正性。所有格距均沿产生任一实际切线 $X$ 的同一列。

## 结论

$\Sigma$ 是任一固定球面，$\mathcal T$ 为其线性迹资料。$\Gamma_R$ 为任意格站集，物理位置在 $\Sigma$ 的 $h_R$ 邻域内，$h_R\downarrow0$。若有界格变量 $Z_R$ 只读 $\Gamma_R$，一致有界且与体场共同收敛至 $Z,X$，则
$$
                \boxed{\qquad E[Z\mid X]=E[Z\mid\mathcal T].\qquad} \tag{1}
$$
由此有
$$
             \boxed{\quad
         \mathcal G_\Sigma=\bigcap_{h>0}\mathcal F(\Sigma_h)
                            =\mathcal T.\quad}                       \tag{2}
$$
若 $\Gamma_R$ 足以均方恢复每枚固定线性片迹，例如取球面一格的完整离散层，则对每个固定有界连续体磁柱测试 $F_R$，在体场和迹读数依概率收敛的共同耦合下
$$
       \boxed{\quad E[F_R\mid \sigma_{\Gamma_R}]
                      \longrightarrow E[F\mid\mathcal T]
                                 \quad\text{于 }L^2 .\quad}         \tag{3}
$$
这里的充分采样条件指存在可由 $\Gamma_R$ 读取的线性和，其与对应的[球面标准读数 (2)](sphere.md)之差在二次中趋零。因该稿 (5) 的行和估计，站到球面的物理误差只需一致趋零，允许从一侧以有界重叠读出，且取样面积权应有相应的局部行和。特别是包含标准最近站的整层无需其他条件。

## 互隔小球帽

先设 $K\subset\Sigma$ 为一个闭片，存在单位向量 $v$ 和 $c>0$，使 $v\cdot n(x)\ge c$ 于 $K$，$n$ 为球外法向。任意 $H\in L^2(\mathcal G_K)$ 随场平移依二次连续，可先对有界连续体柱函数验证，再用稠密性和平移等距。把 $K$ 的 $c\epsilon/4$ 邻域整体平移 $\epsilon v$ 即落在球外，反向平移即落在球内，$\epsilon>0$ 充分小。故 $H$ 可分别由球内、球外体场函数二次逼近。按[球面分隔 (1)](sphere.md)，
$$
                     \mathcal G_K\subset\mathcal T.                 \tag{4}
$$

若 $K=\bigcup_{i=1}^m K_i$ 为**互隔正距**的这种闭片之并，(4) 仍成立。取固定 $h_0>0$ 使 $K_{i,h_0}$ 两两相隔正距。各开邻域的体场资料联合律与各自边际积律双向密度有界。由原格实场赔率逐片给出，固定几何的常数可依赖 $h_0$ 与片数，先对有限体柱分类传递，再用单调类。因而两种律的二次范数等价，且零集相同。对乘积律，给定各片 $h$ 邻域的联合条件期望就是各自条件投影的张量积。当 $h\downarrow0$ 时在有限张量和上二次收敛到各自交资料的乘积投影，由压缩和稠密性覆盖整个空间。因此 $\mathcal G_K=\bigvee_i\mathcal G_{K_i}$。每一份的 (4) 可分别使用，毋须一份刚体平移同时送所有片到同侧。

## 切去窄缝

取球面上一份固定有限细剖分，每片的闭包均有上段所需法向余量，边界为有限条有限长分段光滑曲线。可用立方体各面细分后做径向投影。删去剖分线宽 $\epsilon$ 的邻域，留下互隔的闭片 $K_i$，令 $K=\bigcup_i K_i$。将 $\Gamma_R$ 按最近球面位置分成落在 $K$ 的主部 $J_R$ 及缝部 $L_R$。对 $\epsilon$ 固定及 $R$ 充分大，有 $h_R<\epsilon$，故缝部可由 $C/\epsilon$ 枚直径 $C\epsilon$ 的物理球覆盖。先取体磁柱测试 $|F_R|\le1$，支撑离球面正距。逐球给出未给定的缝部站，任一步给定 $J_R$ 及过往站后，与 $F_R$ 所读站组间的双向对数密度至多 $C_F\epsilon^\alpha$，只用任意共同场的赔率。故该步条件互信息至多 $C_F\epsilon^{2\alpha}$。由链式法则与条件 Pinsker，
$$
  E|E(F_R\mid\sigma_{\Gamma_R})-E(F_R\mid\sigma_{J_R})|^2
                             \le C_F\epsilon^{2\alpha-1}.          \tag{5}
$$
这里 $\alpha>1/2$。即使 $h_R R$ 无界，局部球数也不增加。

令 $Z_R'=E[Z_R\mid\sigma_{J_R}]$。归一化 $|Z_R|\le1$ 即可。由 (5) 与塔式法则，
$$
                     |E[(Z_R-Z_R')F_R]|
                              \le C_F\epsilon^{\alpha-1/2}.
$$
固定 $\epsilon$ 先抽 $Z_R'$ 的联合极限，按[紧集定位 (1)](local.md)，$E[Z'\mid X]$ 可测于 $\mathcal G_K$，由 (4) 即可测于 $\mathcal T$。取 $\epsilon\downarrow0$，对所有离球面正距的有界磁柱测试，$E[Z'\mid X]$ 与之配对趋于 $E[Z\mid X]$ 的配对。这类测试在整个 $L^2(X)$ 稠密，因为光滑窗可按二点行和切去球面邻带再作有界连续柱逼近。各投影范数至多一，故 $E[Z\mid X]$ 在闭子空间 $L^2(\mathcal T)$ 中，证 (1)。

## 交资料与预测

若 $H$ 为 $\mathcal G_\Sigma$ 中上界一的读数，对每个 $m$ 取同样上界、支在球面 $1/m$ 邻域内的体柱函数 $H_m$，二次误差 $\le1/m$。对 $m$ 固定先作原格逼近，再按可数收敛决定族取 $m\to\infty$ 的对角列，使 $H_{m,R}$ 与体场联合趋于 $H,X$。格支撑在宽度趋零的邻域里。由 (1) 有 $H\in\mathcal T$。反向包含来自线性迹薄层逼近，故有 (2)。

对 (3)，取 $Z_R=E[F_R\mid\sigma_{\Gamma_R}]$，任意联合子列极限记为 $Z$。若标准线性迹可从 $\Gamma_R$ 恢复，对有限片迹的有界连续柱测试由塔式法则有 $E[Z\mid\mathcal T]=E[F\mid\mathcal T]$。由 (1) 和二次矩恒等式，
$$
         E Z^2=E[ZF]=E\big[E[F\mid\mathcal T]^2\big] .
$$
条件 Jensen 取等使 $Z=E[F\mid\mathcal T]$。最后用有界连续片迹函数二次逼近该极限，再调用共同耦合即可得 (3)。一致有更高矩的固定体磁窗多项式可先截断。

若有多张相互正距的固定球面，(1)–(3) 同样适用于其并集。只需在 (4) 对各张球面分别使用已证 (2)，按分离资料的等价乘积律合并。上述结果不比较内侧与外侧的转移算子是否在反演后相同。
