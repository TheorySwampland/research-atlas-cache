# 只比较一个小盒的高阶关联即可选择完整场律

使用[密度稿](density.md)的原格、格胞场、题面高斯参考窗和 $A_R$。以 $\mathcal K$ 记所有方差归一的磁场切线。以下对[全宽尺度比较][scale]和[有限图四点定理][fourth]之外只需有一条半径列满足 $w_R=B_R R^3/\chi_R^2\le C$。这已经由[非高斯子列稿][seq]的正下密度集合给出。实际只须 $\sup_R B_R=\infty$ 且增长上指数严格为正。下文不假定 $w_R$ 在别的半径受控。

设 $D$ 为任意一枚有内点的固定有界开立方，$\mathcal N$ 为任意无界的偶数阶子集，$n\in\mathcal N$ 均有 $n\ge4$。以下四项等价：

1. 原格场的方差归一极限在所有实宽上唯一。
2. 对每个非负 $f\in C_c^\infty(D)$ 和每个 $n\in\mathcal N$，单窗连通矩 $\kappa_n(X_R(f))$ 有极限。
3. 对每个 $n\in\mathcal N$，原格胞的 $n$ 点连通核在 $L^2(D^n)$ 中收敛。
4. 下节定义的共同观测在一个固定的足够小信号强度上，其完整密度在 $L^2(\gamma)$ 中收敛。

因此若唯一性失败，则在任一这样的 $D$ 中，任意高的阶数上都能检测到不收敛。即使只问二点，把第 2 项减到**一个**指定偶数阶也足以使所有切线在每个倍率上的方差规范相同，进而给出高斯参考窗下径向协方差的唯一性。最后这一单阶结论还需仓内原格协方差的[径向性][radial]。四项等价本身不需要旋转对称、全体 Schwinger 核的实解析性，也不需要预先比较两点极限。

## 一份可以使用无界平方泡比的观测

取与原信号独立的中心高斯噪声 $Z_R$，协方差为 $I-tA_R$，$t>0$ 充分小并固定。读出
$$
                  V_R=\sqrt t S_R+Z_R .
$$
总协方差恰为恒等算子。令 $J_R=d\mathcal L(V_R)/d\gamma$，$\gamma$ 是 $D$ 内单位白噪声的律。此处 $J_R$ 是测度密度，与[磁化稿](../field/positive-field.md)里的平方泡单层记号无关。$V_R$ 保留全部空间分辨率。噪声用每一个实际 $R$ 的二点矩阵校准，只从总协方差中扣除原信号已贡献的部分。

**沿任意场收敛子列，$J_R$ 都依 $L^2(\gamma)$ 强收敛到相应的 $J_X$。** 事实上在[密度稿](density.md)取 $\lambda=2t$，选择 $t$ 使 $\|2t A_R\|_{\rm op}$ 充分小。由该稿 (5)，$U_R=(I+2tA_R)^{-1/2}Y_R$ 的密度 $L_R$ 有一致的二次范数上界。取
$$
 T_R=(I+2tA_R)^{1/2}/\sqrt2,\qquad \|T_R\|\le\theta<1 .
$$
以 $W'$ 记新的独立白噪声，则 $T_RU_R+(I-T_R^2)^{1/2}W'$ 与 $V_R$ 同律。在第 $n$ 阶 Hermite 系数张量上，这一步恰为 $T_R^{\otimes n}$，由条件高斯矩母函数直接得到。故 $J_R$ 的 $n>m$ 诸阶平方质量总和至多 $\theta^{2(m+1)}\|L_R\|_2^2$。逐阶收敛由[密度稿的 Wick 核估计](density.md)或[原层状配对界][cut]，因
$$
 E e^{V_R(f)-\|f\|_2^2/2}
       =E e^{\sqrt t S_R(f)-t A_R(f,f)/2}.                            \tag{1}
$$
右边对数从四次开始，每一阶为该阶连通矩乘相应的幂次及阶乘系数。逐阶收敛和几何尾给出结论。此法不要求 $\sup_R\operatorname{tr}A_R^2<\infty$，也无需把两点矩阵的某部分经平滑以后再加回观测中。

## 一枚切线可排除其自身的任何高斯余项

采用[正场估计 (1)](../field/positive-field.md)，记 $v_R=\chi_R/R^3$、$a_R=(R^3\chi_R)^{-1/2}$。于是 $a_R\asymp b_R$，$a_R\sqrt{v_R}=R^{-3}$。在 $w_R$ 有界的任一原宽列上，给实光滑紧支窗 $f$，由正磁场的有序比较及零场自旋矩非负性，
$$
 0\le \log E e^{tX_R(f)}
    \le C_f R^3 \int_0^{C_f |t| a_R} m(h)\,dh
    \le C'_f(|t|^{6/5}+|t|^{4/3}).                                  \tag{2}
$$
中间不等式可先把磁源取绝对值，再用其最大值乘包围盒的指示，逐站磁化由同强度全格均匀场 $m$ 上盖。取这样一列的极限场律 $\mu$。固定源的指数矩在任意场收敛列上收敛，由零场 Wick 上界和二矩比较即可。于是
$$
             \lim_{t\to\infty} t^{-2}\log E_\mu e^{t X(f)}=0.         \tag{3}
$$
对每一非零非负光滑紧支窗，$\mu$ 的方差严格正，由[尺度比较][scale]和窗内一个正子球可见。因此这些边缘分布均非高斯。

每一切线 $\nu$ 在非负窗上的矩母函数都有 Lee–Yang 表示
$$
 E_\nu e^{z X(f)}=e^{c z^2}\prod_{j\ge1}(1+\alpha_j z^2),\qquad
 c\ge0,\quad \alpha_j\ge0,\quad
 c+\sum_j\alpha_j=\operatorname{Var}_\nu X(f)/2 .                   \tag{4}
$$
在有限体，正窗分量的 Lee–Yang 零点只在虚轴，整函数至多为指数型，Hadamard 分解配合翻号对称性给式中乘积；窗的零坐标可先由正数逼近。有限体自由耗尽和缩放极限时，二矩有界，排序的 $\alpha_j$ 逐项取极限。任意固定复圆盘在去掉足够多头项后，余项对数的四次及以上误差由 $C\sum_{j>k}\alpha_j^2\le C'/(1+k)$ 上盖；唯一可能损失是二次项，按非负系数记入 $c$。[同一表示的原格使用][lee]。由 $\mu$ 的 (3) 可知其 $c=0$，且每个非零非负窗至少有一项 $\alpha_j>0$。对每个 $n=2k\ge4$，
$$
 \frac{(-1)^{k+1} k}{(2k)!}\,\kappa_{2k,\nu}(X(f))
       =\sum_j \alpha_j^k .                                         \tag{5}
$$
尤其 $\mu$ 的任一这类窗在所有这些阶上都有非零关联。

## 一个局部阶数给出全部尺度的规范

现只设第 2 项对一个 $n\ge4$ 成立。由平移不变性，把 $D$ 内的一个小球移到以零为心。在此小球选择非零正窗 $g$。取任意 $\nu\in\mathcal K$，定义
$$
 a_\nu(\ell)^2=E_\nu X(\psi(\cdot/\ell))^2,\qquad
 (T_\ell X)(f)=a_\nu(\ell)^{-1}X(f(\cdot/\ell)).
$$
$T_\ell\nu\in\mathcal K$，由同一格上的半径乘 $\ell$ 后精确重归一即知。$a_\nu(\ell)>0$ 来自固定倍率方差比较。对 $\ell\ge1$，$g(\ell\cdot)$ 仍在这个小球内。比较 $T_\ell\mu$ 与 $T_\ell\nu$ 在它上的连通矩，由原来的 $\kappa_{n,\mu}(X(g))=\kappa_{n,\nu}(X(g))\ne0$ 得
$$
                             a_\nu(\ell)=a_\mu(\ell).
$$
$\ell<1$ 的结论由伸缩合成取倒数也成立。于是同一格距轨道上任意两条子列的 $\psi$ 方差比在所有倍率一致；其共同函数连续且乘法，必为纯幂。若使用[径向性][radial]，由高斯窗自卷积，$a_\nu(\ell)^2/\ell^3$ 给位移协方差测度在 $|x|^2$ 上推前的 Laplace 变换（自变量为固定正数除以 $\ell^2$），因而已识别径向二点。

更一般地，对每个在小球内已知相等的偶数阶、每个非负实光滑紧支 $f$，取 $\ell$ 足够大使 $f(\ell\cdot)$ 落入该球。再次比较 $T_\ell\mu,T_\ell\nu$ 并乘回共同分母，同一阶便在全空间的 $f$ 上相等。

## 不限阶距的恢复

若已知第 2 项的无界集合 $\mathcal N$，则 (5) 在 $k\in\mathcal N/2$ 给每一非负窗 $f$ 的两份同值幂和。任何趋无穷的此种 $k$ 都能恢复 $\alpha_j$ 的全部正项：取 $k$ 次根极限得到最大项，除以最大项的 $k$ 次幂再取极限得到其重数。减去这些项逐次进行，各步由可和性合法。没有正项时幂和恒零。于是两律对每个以非负窗作源的对数矩母函数至多相差二次项。

在有限组正窗的全部非负线性组合上使用此结论，并对各阶极化，可知任何带号光滑紧支窗的所有高于二阶的累积量也相同；每个带号窗都是两个非负光滑紧支窗的差。整函数唯一性给
$$
 E_\nu e^{t X(f)}
   = E_\mu e^{t X(f)}\,\exp\{t^2 (A_\nu-A_\mu)(f,f)/2\} .
$$
左端至少为一，(3) 因而使 $A_\nu-A_\mu$ 半正定。二矩的共同 Schwartz 半范数控制将结论延拓到 Schwartz 空间。$\psi$ 的全部平移都在该差的零空间中，因两律在它们上的方差同为一。此族张成稠密子空间：若有缓增分布消去所有平移，Fourier 变换后与处处非零的高斯函数相乘为零，局部除法即得该分布为零。半正定性及连续性于是给 $A_\nu=A_\mu$。全部混合矩相同，由共同次高斯估计得到场律相同。

第 1 项推出第 3 项与第 4 项，均由[密度稿](density.md)和本稿第一节。第 3 项推出第 2 项，由格胞平均和原窗值之间的消失误差；第 4 项推出第 2 项，由 (1) 或比较各切线的观测密度。第 2 项已推出第 1 项。最后从唯一切线回到全部实宽的场律及矩收敛，用[原格紧性与一致可积性][seq]即可。

这一判据排除了“仅有高阶关联已选定而二点仍漂移”的失败方式。它没有证明原尺度上 (1) 的密度是 Cauchy 列。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[fourth]: ../../20261211-critical-magnetic-path/paper/fourth.tex
[seq]: ../../20261211-critical-magnetic-path/paper/field.tex
[cut]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/connected-matching-cut.md
[radial]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md
[lee]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/recurrent-interacting-field.md
