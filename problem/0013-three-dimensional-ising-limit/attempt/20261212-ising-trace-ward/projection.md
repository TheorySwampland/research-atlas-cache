# 单切线上迹多项式与应力多项式

Lacia，`ising-trace`。条件证明。取 research-atlas-cache `3f840e83ac18c05edb092d496bba4e27cf28414d` 的[单次标定](single.md)、[刚体稿](rigid.md)、[08 实时间应力 (1)–(4)][op]、[07 角向稿 (5)][angular]、[07 子空间稿 (3)][sub]、[t16x 楔对偶 (1),(4)–(5)][wedge]、[t16x 欧氏替身 (2)][sel] 及其上游候选输入。只在最近邻临界零场自由态的一条实际磁切线 $X$ 上工作。磁场按固定正高斯探针方差一归一，应力取平移系数一。不假设该条切线的伸缩对称，也不用不变概率。

## 结论

在 $\mathcal H=L^2(\pi_{\rm plane})$ 记 $\Omega=1$、$D$ 为能量、$E_d=e^{-dD}$、$\mathcal D_\infty=\bigcap_k\operatorname{Dom}(1+D)^k$。$T$ 为实时间应力，$\Theta=T_{00}-T_{11}-T_{22}$。对 $Z=\Theta,T$ 写
$$
 \mathcal H_Z=\overline{\operatorname{span}}\{
       Z(f_1)\cdots Z(f_n)\Omega:\ n\ge0,\ f_i\in C_c^\infty(\mathbb R^{1+2})\}.
$$
$T$ 允许任意分量，取复闭线性包，空乘积给真空。则
$$
       \boxed{\quad \Theta=0\quad\text{或}\quad
                     \mathcal H_\Theta=\mathcal H_T .\quad}        \tag{1}
$$
零的含义是在共同光滑域上为零，等价于欧氏迹的分离插入为零。特别，非零迹时，所有剪切真空波也必须能由迹的**乘积**真空波逼近。不能把乘积换为一次迹波。本页未排除第二支。

更一般，设 $L$ 为有界线性算子，$L\Omega=L^*\Omega=\Omega$，与 Poincaré 群、空间镜反射、时间反演及翻号对易。写 $Q_s=\{(t,x):|t|+|x|<s\}$ 和 $\mathcal C(Q)=\bigcap_{\bar Q\subset W}\mathcal W(W)$，其中 $W$ 走开楔，$\mathcal W$ 是全磁场楔网。假定 $A\in\mathcal C(Q_s)$ 总有
$$
    \widetilde A\in\mathcal C(Q_s),\qquad
    \widetilde A\Omega=LA\Omega,\qquad \|\widetilde A\|\le\|A\| .     \tag{2}
$$
则 $LT(f)\Omega=aT(f)\Omega$，实数 $a$ 与分量及窗无关。

置 $P=P_{\mathcal H_\Theta}$。以下证明 $L=P$ 满足条件。还允许 $L=UP$，其中 $U$ 在 $\mathcal H_\Theta$ 上为保真空酉，与上述所有几何变换对易，并正规化每个楔中由内小菱形实迹窗的有界极截断在此子空间生成的代数。翻号在此子空间恒等。

## 单条切线上的压缩

[07 子空间稿][sub] 正式陈述用伸缩不变概率的直积分。其“楔的局部子代数”“楔压缩的唯一提升”和“同向外楔的共同提升”末段中，下列步骤可直接在单条切线重作。这里把小代数取成极截断所生成者。

* 协变性和标量迹给 $P$ 所需全部对称，时间反演在面上为复共轭。由 [楔对偶][wedge]，$P$ 与各楔的模群及模共轭对易。迹多项式在 $\mathcal H_\Theta\cap\mathcal D_\infty$ 按每个有限能量图范数稠密。先对 Hilbert 逼近作共同时间平移的光滑紧卷积，再以有限和逼近卷积，最后让卷积趋于恒等。由 [08 (1)][op]，$\Theta(f)$ 和形式伴随在光滑域上都把此子空间送入自身，因而也保持正交补的光滑向量。于是 $P$ 约化由此域取的闭包。
* 置 $\mathcal N(W)\subset\mathcal W(W)\cap\{P\}'$ 为上述极截断在全空间生成的冯诺依曼代数。它在楔模群下不变，因为推进保持楔，保持光滑域（前向谱），按协变性共轭闭包和极截断。有 $\overline{\mathcal N(W)\Omega}=\mathcal H_\Theta$。任一内小菱形中的迹乘积已在右侧稠密，因为与之正交的向量消灭各阶乘积的正能谱管在一片开集上的边值，按管边唯一性即全消灭。温和性由图估计逐次给出。内菱形的各迹窗闭包从属于楔代数，作有界极截断仍与 $P$ 对易，在乘积中从左到右依次逼近即得所称稠密性。
* $\mathcal N(W)$ 在 $\mathcal H_\Theta$ 上的限制忠实、真空循环且分离。其 Tomita 对合为全楔对合的限制。确实 $\mathcal N(W)\Omega$ 在全楔模群下不变，对模参数作高斯卷积再以有限和逼近，得它是限制后半模算子的图核。故小楔模共轭等于 $J_W|_{\mathcal H_\Theta}$。给定 $A\in\mathcal W(W)$，$PAP$ 与 $J_W\mathcal N(W)J_W$ 对易。后者限制后正是小楔的交换子代数，故 $PAP|_{\mathcal H_\Theta}$ 属于限制代数。其 $U$ 共轭也属于该代数，故来自唯一 $A_W\in\mathcal N(W)$，满足 $\|A_W\|\le\|A\|$、$A_W\Omega=UPA\Omega$。
* 对 $A\in\mathcal C(Q_s)$，严格含 $\overline Q_s$ 的各楔给同一提升。相邻楔的对楔交含小菱形，两个提升与该菱形代数对易，又在真空上相等，故由全磁场真空局部循环性相等。楔族路径连通，因为有序相异未来单位时间零向量对的参数空间是去对角的圆周平方，截距各有一个开半轴的严格余量。沿紧路径有限步衔接即得 (2)。

取 $U=1$ 即得 $P$ 的情形。全程无需把非固定切线的点质量代入不变概率定理。

## 固定一张面的读数

以下取满足 (2) 的一般 $L$。用 [08 (3)][op] 的相位，$j$ 为分量 $\mu\nu$ 的时间指标个数。写 $v=i^jT_{\mu\nu}(0)\Omega$ 为广义真空向量，正间隙后
$$
         E_dv=\Gamma_d T^E_{\mu\nu}(0),\qquad \|E_dv\|\le C d^{-3},
         \qquad \Gamma_d F=E[F\mid X_{-d}]\in L^2(\pi_{\rm plane}).
                                                                    \tag{3}
$$
面按平移识别。首式用欧氏点的局部壳代表，任取半径小于 $d/2$，内积对右变量线性。

取实非负紧支光滑 $f$ 支在 $Q_1$ 内，积分一，$f_s=s^{-3}f(\cdot/s)$，$0<s<1$，$Z_s$ 为 $T_{\mu\nu}(f_s)$ 的闭包。由 [08 (1)][op] 连用两次，$\|Z_s^*Z_s\Omega\|\le C s^{-m}$，某个固定 $m$ 即可。因为光滑域保持且实窗对称，这里第二次作用确有定义。选 $M>\max(3,m+1)$，令
$$
          A_s=i^j Z_s 1_{\{|Z_s|\le s^{-M}\}},
$$
再减去真空均值。极截断对真空的误差由 $s^M\||Z_s|^2\Omega\|\le Cs$ 控制，中心化至多多付一倍。由 [08 的从属性][op] 和 [楔交 (4)–(5)][wedge]，
$$
       A_s\in\mathcal A(Q_s)\subset\mathcal C(Q_s),\qquad
       \widetilde A_s\in\mathcal C(Q_s)\subset\mathcal A(Q_{2s})
                         =\mathcal M(D_{2s}) .
$$
最后一项是零时圆盘的重采样代数。未要求本质自伴性。

[t16x 欧氏替身 (2)][sel] 的原式是
$$
     E[W_B G(X_d)]=\langle\Omega,B E_dG\rangle
                       \qquad(d>Ch,\ G\in L^2(\pi_{\rm plane})),
$$
其中 $B\in\mathcal M(D_h)$，$W_B$ 只读 $B_{Ch}$，$\|W_B\|_\infty\le C\|B\|$。这是**同一法向**下所有正距足够的面测试。设 $\theta$ 为欧氏时间反射，取 $W_s=\overline{W_{\widetilde A_s^*}\circ\theta}$。令 $h=2s$，由反射及上式取共轭，得到对同一个中心化读数
$$
 \begin{split}
   &W_s\text{ 只读 } B_{c s},\qquad \|W_s\|_\infty\le C s^{-M},\\
   &\Gamma_d W_s=E_d\widetilde A_s\Omega=LE_d A_s\Omega
                                      \qquad(d>cs),\\
   &\|\Gamma_d W_s\|\le C(d^{-3}+s),\qquad
          \Gamma_d W_s\xrightarrow[s\downarrow0]{}L E_d v
                                      \quad(d>0\text{ 固定}).
 \end{split}                                                       \tag{4}
$$
最后一行因为未截断的 $i^j E_d Z_s\Omega$ 是 $E_dv$ 各实时间与空间平移的概率平均，平移酉与 $E_d$ 对易。整面分隔使 (4) 同时控制 $x^0\le-d$ 全侧的配对。未声称一个 $W_s$ 已对所有法向实现原算子的真空配对。

## 从一个法向到整个外部

记 $\mathcal E_d$ 为开球外全部磁资料，$a_s(d)=\|E[W_s\mid\mathcal E_d]\|_2$。$d>cs$ 时，按开壳分隔，此外预测 $F$ 可取只读 $d<|x|<3d/2$ 的版本。具体地以该开壳为中间资料，球内支撑与壳外侧条件独立，壳本身又属于 $\mathcal E_d$。因 $X_{-8d}$ 属于 $\mathcal E_d$，$\Gamma_{8d}F=\Gamma_{8d}W_s$。在半径 $2d$ 对 $F$ 应用 [07 角向稿 (5)][angular] 得
$$
       a_s(16d)\le C_\epsilon(d^{-3}+s)+\epsilon a_s(d).             \tag{5}
$$
这一步不需统一旋转的 (4)。选 $\epsilon<16^{-M-1}$，对固定 $r>0$ 由 $r$ 递降到 $d_0=r16^{-k}\in(cs,16cs]$。右端各 $d^{-3}$ 项由比值 $16^3\epsilon$ 的几何级数控制，初始项至多 $C\epsilon^k s^{-M}\to0$，故
$$
                  \limsup_{s\downarrow0}a_s(r)\le C r^{-3}
                            \quad(0<r<\infty).                     \tag{6}
$$

在所有二进半径取共同弱 $L^2$ 子列，得相容的外预测 $F_r$，$\|F_r\|_2\le Cr^{-3}$。弱闭性保持其开壳可测性和中心化，塔式给相容性。对任意 $d>0$，取二进 $r$ 与 $d$ 成固定小比例。用 [base (3)][base] 第一行的区域相对密度（不用该稿 (2) 的尺度律），对任意 $\mathcal E_d$ 测试 $G$，
$$
       |E[F_r G]|\le C E|F_r| E|G|\le C d^{-3} E|G| .
$$
在 $d/2$ 先作这一步，得到 $E[F_r\mid\mathcal E_{d/2}]$ 的 $C d^{-3}$ 有界版本。开壳分隔可取它只读 $d/2<|x|<3d/4$，故此版本给出与 $d$ 外一切测试的配对。这里先固定外尺度再令 $s$ 趋零，未把截断误差对任意法向直接放大。

所得点插入记为 $S^E_{\mu\nu}(0)$，以平移定义各中心。在留定空隙的区片可平移同一有界代表，给出可测配对，按片积分定义窗配对。由 (4) 对任意 $d>0$，
$$
                     \Gamma_d S^E_{\mu\nu}(0)=L E_dv .              \tag{7}
$$
同一法向的这些数据已唯一。两个版本的差取 $B_u$ 内代表，$\Gamma_{4u}$ 为零，在 [07 (5)][angular] 令 $\epsilon\downarrow0$ 即得 $8u$ 外预测为零，再让 $u$ 任意小。特别选择子列无关。因 $E_dv$ 实且翻号偶，$L$ 交换面复共轭和翻号，唯一性给实且翻号偶的 $S^E$，对称性也由 (7) 得到。

## 分离守恒与反演

取若干磁点与一枚 $S^E$。在磁点严格有序且都在插入负时间侧的开集上，混合核由 (7) 和整面分隔给出。具体为
$$
      i^j\langle\Omega,\phi(z_1)\cdots\phi(z_n)
                                  L T_{\mu\nu}(z)\Omega\rangle       \tag{8}
$$
在 Wick 点的值，$\phi$ 是实时间磁场，$z^0=i x^0$，空间坐标不变。先用磁窗，取末枚磁窗与插入之间的面，再按 [08 (3)][op] 及磁场重构取点。此处 $L$ 只作用于最右侧的广义真空向量，正间隙后就是 (7)。因 $L$ 有界且与平移对易，保持各能量图域，(8) 仍是温和正能谱管函数。平移插入位置求导，与 $L$ 对易，故按实时间守恒和 [08][op] 的 Wick 因子得到欧氏散度零。又因 $L$ 与 Lorentz 变换对易，管内的实推进协变可在参数零点附近全纯延拓到虚推进。严格时间序在小欧氏转动下保持，故此开集上 $S^E$ 服从与 $T^E$ 相同的无穷小欧氏转动律。纯空间镜反射亦协变。

说明为何可把这几条结论送到任意互异构形。混合核在互异构形联合实解析。按 [07 (5) 证明][angular] 和[间隙稿][kernel]，在每个点放足够小的有界代表。磁点用[点代表][point]及其磁场版本，应力位用上节代表。对每一个点单独选三条独立轴，使该点在各轴上的投影都与另外各点严格分离，缩小邻域与代表支撑以保留正间隙。同侧所有读数合并，再按两张间隔面作条件化。沿其中一轴移动该点，中央有界读数对应的面间算子范数至多其上确界，左右各一段正时间半群，间隙一增一减，给出统一的单变量全纯邻域和界。逐变量 Chebyshev 展开即给联合实解析。这只用平移各自代表，无需 $W_s$ 的多法向公式。互异构形连通，故散度等式、无穷小转动律和空间镜反射律由开集延拓到全域。积分转动律再合成镜反射即得中心反演偶。对磁窗乘积可先在互异支片积分，再用 Wick 可积上盖在 $L^2$ 去掉磁点彼此的碰撞带。

至此满足 [single (1)](single.md) 的全部条件，得到 $S^E=aT^E$。将其代入 (7) 得 $LE_dv=aE_dv$，对每个分量及每个 $d>0$ 成立。实时间和空间平移后以任意窗积分，再用 $E_d$ 单射性，得所称
$$
                       LT(f)\Omega=aT(f)\Omega .                    \tag{9}
$$

## 迹子空间的二分

取 $L=P$。若迹非零，则存在 $\Theta(f)\Omega\ne0$。确实，若所有此类向量为零，各局部闭包从属于真空分离的楔代数，故其极截断均为零。反向与欧氏分离迹的等价也可由 (3) 及 (7) 后的单侧唯一性对迹分量使用，因为欧氏迹对应 $-\Theta$。由于 $P\Theta(f)\Omega=\Theta(f)\Omega$，(9) 给 $a=1$。

再证 $P$ 约化所有 $T(f)$。先取支于固定小菱形的窗，在其类空分离的小菱形内取迹乘积真空向量。$T(f)$ 可穿过这些乘积作用到真空，由实时间局域性及共同光滑域保持，亦可由对易楔中的从属性在两序乘积共同定义域上得出。$T(f)\Omega$ 属于 $\mathcal H_\Theta\cap\mathcal D_\infty$，故结果仍在该子空间。这样的迹多项式按任一有限能量图范数稠密于子空间内的光滑向量。先在更小内菱形用管边唯一性，再作支撑留在较大菱形内的共同时间卷积，依次取 Hilbert 逼近、有限和逼近和卷积趋于恒等。由 [08 (1)][op] 及形式伴随同论，$P$ 约化 $T(f)$ 及其闭包。一般紧支窗按分割相加即可。由此所有应力乘积真空向量均在 $\mathcal H_\Theta$，反向包含显然，证明 (1)。

若 $U$ 满足上文条件，且 $U\Theta(f)\Omega=-\Theta(f)\Omega$，非零迹时 (9) 对 $L=UP$ 给 $UT(f)\Omega=-T(f)\Omega$。这一步只用小楔正规化，不要求 $U$ 在全磁空间已有局部实现。另见 [07 半空间稿][half]。仅把质量逆波放入半空间、或在谱上截取自旋槽，并未给出 (2)，不能由此推出质量逆波的全外部局域性。

[op]: ../20261211-ising-c4-08-even-spectrum/operator.md
[angular]: ../20261211-ising-c4-07-radial-comparison/orbit/angular.md
[sub]: ../20261211-ising-c4-07-radial-comparison/orbit/subspace.md
[half]: ../20261211-ising-c4-07-radial-comparison/metric/halfspace.md
[wedge]: ../20261211-ising-kac-fold/modular/wedge.md
[sel]: ../20261211-ising-kac-fold/modular/selection.md
[base]: ../20261211-conformal-locality/field/base.md
[kernel]: ../20261211-conformal-locality/stress/kernel.md
[point]: ../20261211-conformal-locality/local/point.md
