# 普通条件方差为零就固定整场

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意实际磁切线，沿用[共线 (1)–(7)](collinear.md)及[约化 (1)–(5)](extension.md)（Git blob db09f49aba37、b6ffbe83352b）。另用 e1f1eb36 的[旋转](rotation.md)、[局部估计](local.md)、[密度下盖](lower.md)和[单枚等号](equivalence.md)，均保留原候选前提。下面只需单条切线的常数。

## 判据

固定任意 $z>0$，写
$$
   U=J_X[(m^2+z)^{-1}],\qquad V=J_X[(m^2+z)^{-2}],\qquad
   \begin{pmatrix}p&b\\\bar b&q\end{pmatrix}dr
           =\begin{pmatrix}
               \langle U,dE_\Lambda U\rangle&\langle U,dE_\Lambda V\rangle\\
               \langle V,dE_\Lambda U\rangle&\langle V,dE_\Lambda V\rangle
             \end{pmatrix}.
$$
这是普通真实长度上的矩阵密度，与前稿额外型 $q$ 的符号分开。则
$$
 \boxed{\begin{aligned}
       X\text{ 的全场律伸缩协变}
       &\quad\Longleftrightarrow\quad
             \mathfrak b_X(z):=\int_0^\infty
                         (q-\mathbf1_{\{p>0\}} |b|^2/p)\,dr=0\\
       &\quad\Longleftrightarrow\quad
             V\in\overline{\{f(\Lambda)U:f\text{ 有界可测}\}} .
 \end{aligned}}                                                     \tag{1}
$$
闭包是普通范数。在 $p=0$ 处只留 $q$，故没有漏掉第一枚波完全不可见的位置。第二个等价由长度谱上的正交投影直接得，固定时由[图等号](equivalence.md)知普通等号。反向只须证明普通共线时，[额外型测度](collinear.md#缺失的型) $\mu_*$ 消失。换单位把参数取为一，因两枚磁波分别只乘非零常数，长度换正倍率。

## 紧横窗看不到额外能量

假设普通共线。依约化稿，$U$ 的普通长度循环空间就是单磁空间，$p$ 连续、几乎处处正于开轴，任意图向量 $v$ 的径向投影用三个坐标 $a_v,d_v,c_v$ 表示。对有限个实光滑紧位置窗的读数的任意实多项式 $A$，
$$
           \boxed{\qquad
                      c_{AU}=0,\qquad
                 d_{AU}(r)=\mathbb E_r\Gamma(\Lambda,A).
                 \qquad}                                           \tag{2}
$$
$\mathbb E_r$ 是在 $U$ 的位置谱测度下给定真长度 $r$ 的条件均值，$\Gamma$ 为[内部质量二次型 (1)–(3)](../review/internal.md)。第二式由
$$
           \langle k(\Lambda)U,A U\rangle_L
                 =\int k'\mathbb E_r\Gamma(\Lambda,A)\,p\,dr
$$
对实内紧窗成立，实结构下极化即可，源被 $k$ 杀掉。为确定导数坐标本身，可取 $k$ 为任意实内紧窗的从零原函数，允许大端恒定，仍无源项。$\Gamma(\Lambda,\mu(f))=\mu(xf')/\Lambda$ 由链式得，故右端条件均值在内紧段有界。这里 $D=\sqrt{1+M^2},L=D^2$。

用[任意横窗 (1)](../pencil/profile.md)，$D^{2-\theta}AU$ 属于普通空间，$1/3<\theta<1/2$。确实对一份读数已知。对两份或乘积递推使用
$$
       L(F G U)=F L(G U)+G L(F U)-FG L U-2\Gamma(F,G)U .
$$
$F,G$ 是读数多项式，在 $D$ 一阶图及普通空间有界，故在 $D^{-\theta}$ 的负阶空间也有界。$L U$ 按同一负阶读取，由磁谱上幂 $\delta_+<1/4<\theta$ 可知。这给上述递推。

取任一实内紧窗 $g$，由约化稿，$Z(g)=k_g(\Lambda)U$，其中
$$
            k_g(r)=\int_{(0,r]}\frac{g(s)}{P(s)}\,d\mu_*(s).
$$
取实内紧截断 $\psi$ 在 $g$ 支撑上恒一。按三坐标式，$\psi Z(g)$ 的坐标为 $(0,\psi' k_g,g)$，因为 $dk_g$ 奇异且与 $dr$ 互斥，径向投影已满。于是
$$
      \langle \psi Z(g),AU\rangle_L
                      =\int \psi' k_g d_{AU}p+\int g c_{AU}\,d\mu_* .
$$
另一方面，按[共线稿 (6) 后的卷积论证](collinear.md#唯一允许的支撑)，可以普通磨光 $\psi k_g$ 后在 $D^\theta$ 图逼近，借 $D^{2-\theta}AU$ 的上盖计算同一内积。绝对连续导数部分收敛到第一项。奇异部分的卷积在极限中无贡献，因为支于连续密度 $p$ 的零集，$d_{AU}$ 有局部本质上盖。具体将卷积核非负化，对每个奇异测度点使用邻域内的 $\sup p\to0$ 后支配收敛。故第二项为零。$\mu_*$ 在零点无原子，证 (2)。

## 回到旋转

由 (2)，条件乘积均值的导数就是混合梯度条件均值。对 $\prod\mu(f_i)$ 代入，得到
$$
      \frac{d}{dr}\mathbb E_r\prod_i\mu(f_i)
           =r^{-1}\sum_i\mathbb E_r
                  \left[\mu(x f_i')\prod_{k\ne i}\mu(f_k)\right] .
$$
没有跨越密度零集的额外奇异导数。如[旋转稿 (2)](rotation.md#条件分布)换为 $f_i(x/r)$，得归一化位置概率的条件分布不随长度变。旋转稿 (1)、(3) 只要求 $h(\Lambda)U$ 在静止零行及横窗图，均已满足。对每个正长度点仍有两枚实窗使 (3) 的系数离零。否则归一化位置概率确定为 $2dt/(\pi(1+t^2)^2)$，与奇窗梯度严格正矛盾，见同稿 (4)，此处不用跨切线的版本。

最后按[局部估计 (1)–(3)](local.md)，对每个固定正内段，在式 (2) 只取低段系数的上确界，使用[约化稿 (4)](extension.md#三份坐标)给 $C_X N^{1+\theta}$。不需要该系数的普通弱导数。高段用同一稿 (3)，因为所需旋转式已经证明。若某个内点 $p=0$，对这条切线本身直接用[密度下盖 (2) 的逐级估计](lower.md#低段只付一阶导数高段用传播)，不取列极限，得到 $p(x)\le C_X |x-x_0|$。违反 $1/p$ 的局部可积性。于是 $p$ 在开轴处处为正，(6) 的支撑为空且已排除零端原子，$\mathfrak a_X(1)=0$。由[单枚等号 (1)](equivalence.md)证 (1)。

**范围。** 普通共线不要求预先知道单磁空间约化长度，或假定任何给定阈值的投影可由光滑窗在质量一阶图逼近。尚未证明实际模型给出 (1) 的普遍等号。若可对每条实际切线各取任一参数使普通条件方差为零，才可按[全格距与同一极限律](equivalence.md#全格距)接完整 C。

## 与已有条件的关系

2026-12-12 10:21 PST。08 [Fisher 取等 (1)](../../20261211-ising-c4-08-even-spectrum/charge/fisher.md)（Git blob 319c36d47a84）在已假定对所有 $s>0$ 有 $\Lambda^2 U_s$ 属于单磁空间时，给出了相同信息等号的充分性。其[普通共线稿](../../20261211-ising-c4-08-even-spectrum/charge/collinear.md)（e382492d3e1f）以一枚预解和零能初值比较。本端 e2821ee7 的增量在于无需预先假定磁压缩，只用两枚正虚度波 $U_1,U_2$ 在同一参数的普通共线，先从额外型的奇异性及[两槽消项 (7)](collinear.md#额外型与普通正交方向不能交换能量)推出单磁约化。由此也可在采用 08 所引前提时直接接 08 的 Fisher 取等。上游未全链复核。
