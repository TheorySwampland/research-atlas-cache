# 用有限种费米矩阵实现振子配分

本节构造[矩形配分](rectangle.md)的有限维实现，并说明如何由规范生成元矩阵的迹多项式一致逼近最高权的一范数。所用表示论为普通酉群的 Schur–Weyl 对偶、Pieri 法则、Weyl 维数公式及钩长公式，无大秩表示的极限假设。

## 复模和指标

取单个完整 Hermitian 振子。写 $a_{ji}^\dagger$ 为单粒子 $E_{ji}$ 模的产生算符，$a_{ji}$ 为其伴随，满足 $[a_{ji},a_{lk}^\dagger]=\delta_{jl}\delta_{ik}$。为使颜色收缩正确，定义
$$
 B_{ij}=a_{ji}^\dagger/\sqrt n,\qquad
 X=(B+B^*)/\sqrt2,\qquad
 \Pi=\mathrm i(B-B^*)/\sqrt2 .
\tag{1}
$$
$*$ 为包含矩阵转置的 Hilbert 伴随。由 Hermitian 正交基的完备关系，$X$ 是原位置的乘法矩阵，$\Pi=P/n$。特别是 $[X_{ij},\Pi_{kl}]=\mathrm i\delta_{il}\delta_{jk}/n$。

对 $U(n)$ 的任一酉表示，写 $J_{ij}=d(E_{ij})$ 为复化生成元（$J_{ij}^*=J_{ji}$），
$$
 T(J)_{ab}=J_{ba}/n .
$$
记 $J^L_{ij}=\sum_d a^\dagger_{i d}a_{j d}$，它是第一单粒子因子的作用。由 CCR 得
$$
  T=T(J^L),\qquad B^*B=I+T=:T_L,\qquad BB^*=:T_R .
\tag{2}
$$
若输入配分为 $\mu$，$T$ 在 $\mathbb C^n\otimes S_\mu$ 的 $\mu+e_i$ 分量上恰为
$$
 c_i/n,\qquad c_i=\mu_i+1-i .
\tag{3}
$$
这是因为 $nT$ 为基本与该表示的 Casimir 交叉项，计算
$(\mathcal C_{\mu+e_i}-\mathcal C_\mu-n)/2$。$B$ 把该分量送到**增加第 $i$ 行一格**的振子分量。确实对左群，输入的辅助列指标随基本表示变换，$B$ 的输出矩阵行只是右群的指标，故 $B$ 对左群交织。由 (2)、(3)，在所有 $\mu_1\le kn+d$ 的输入（$d$ 固定）上
$$
 \|B\|+\|B^*\|\le C_{k,d}.
\tag{4}
$$
对 $B^*$ 取前一层 $B$ 的伴随即可。这里的算符范数在 $\mathbb C^n$ 与整个系数 Hilbert 空间的张量积上。每个固定长度的矩阵字只需把 $d$ 增大该长度。

## 两种矩形费米模

用 $K=kn$，取两族独立的复费米子 $f_{j\alpha},g_{i\alpha}$，$1\le i,j\le n,\ 1\le\alpha\le K$，全部服从联合 CAR。产生算符按三群
$U(n)_L\times U(n)_R\times U(K)$ 的表示
$$
 (\mathbb C^n,1,\mathbb C^K)
       \quad\text{及}\quad (1,\overline{\mathbb C^n},\overline{\mathbb C^K})
$$
变换。令
$$
 b_{ij}=\frac1{\sqrt{nK}}\sum_\alpha
               f^\dagger_{j\alpha} g^\dagger_{i\alpha},
 \qquad J^L_{uv}=\sum_\alpha f^\dagger_{u\alpha} f_{v\alpha}.
$$
这些都是辅助 $U(K)$ 的不变量。辅助 singlet 子空间与矩形振子空间有等距同构，使在该同构下
$$
 b=B(1-T/k)^{1/2},\qquad T=T(J^L).
\tag{5}
$$
右边先作谱函数再用未截断的真实产生矩阵。当右边要增加第 $K+1$ 列时，系数恰为零。

为证等距同构，先把振子齐次多项式中的 $a_{ji}^\dagger$ 替换为 $\sqrt n b_{ij}$，作用于费米真空。偶产生对之间对易，映射在两侧群下交织。按外代数的对偶 Cauchy 分解，$f$ 的配分 $\mu$ 在左侧对应 $S_\mu(\mathbb C^n)$、辅助侧对应 $S_{\mu^{\mathsf t}}(\mathbb C^K)$，故正好有 $\mu_1\le K$。$g$ 给另一配分和对偶辅助模。两侧配分相同才有一次辅助 singlet。要核算该替换的模方，在相干指数向量上取内积。令两个相干参数为 $Z,Z'$，原核及替换后核分别为
$$
 \exp(\operatorname{Tr} Z^* Z'),\qquad
 \det(I+Z^* Z'/K)^K .
$$
第二式对每个 $\alpha$ 展开外代数的子式并用 Cauchy–Binet，再乘 $K$ 份。相干参数的转置约定对核不产生差异。若 $d=|\mu|$，第一式中 $s_\mu(Z^*Z')$ 的系数为 $f^\mu/d!$，$f^\mu$ 为标准表数，来自 $(\operatorname{Tr}A)^d$ 的 Schur–Weyl 分解。第二式中为 $K^{-d}\dim S_{\mu^{\mathsf t}}(\mathbb C^K)$。各配分的核确实分别是这些 Schur 项，因左侧中心等型投影可在 $(\mathbb C^n)^{\otimes d}$ 的置换分解中逐个施加。由钩长及钩内容公式，替换映射在该块的模方为
$$
 t_\mu=\prod_{(i,j)\in\mu}(1-(j-i)/K).
$$
在矩形内为正，外为零。取极分解的等距部分，单次产生的新旧模比为 $\sqrt{t_{\mu+e_i}/t_\mu}=\sqrt{1-c_i/K}$，即 (5)。

九个矩阵用九套独立的辅助群和费米种类。原有的八个复伴随费米矩阵保留，必要时加入每种一个平凡中心模，使整个模型只用完整复费米矩阵。中心模不出现在色对易子和生成元中，热迹对数只增加 $8\log2$。相对 Yukawa 可直接将完整矩阵代入，因中心对易子为零，外侧中心与内侧色对易子的迹也为零。替换后的 $B$ 若由偶费米多项式给出，仍与原费米子对易。

## 有限迹恢复一次荷

令 $J$ 是任意 $U(n)$ 的生成元，所有最高权 $\lambda$ 满足 $|\lambda_i|\le C n$，$C$ 为固定常数。允许中心非平凡。则
$$
 \frac{\sum_i|\lambda_i|}{2 n^2}
 \quad\text{可由有限个}\quad
    \operatorname{tr}_n(T(J)^d),\quad
 \operatorname{tr}_n=n^{-1}\operatorname{Tr}
\tag{6}
$$
的实多项式在所有这些表示上**统一**逼近到任意精度，只要求 $n$ 足够大。这里多项式的系数及次数均与 $n$ 无关。其在重数空间上为标量。这允许用范数有界的矩阵字及归一化迹代替一次荷罚项。

令 $c_i=\lambda_i+1-i$，$w_i=\dim V_{\lambda+e_i}/\dim V_\lambda$，不可增加的行记 $w_i=0$。定义概率
$$
 \nu_n=\frac1n\sum_i\delta_{c_i/n},\qquad
 \mu_n=\frac1n\sum_i w_i\delta_{c_i/n}.
$$
按 (3) 的同一证明，$T(J)$ 的归一化色迹谱测度恰为 $\mu_n$。具体地，该色迹在表示上中心，取整个张量空间的迹后用 Pieri 得权重。Weyl 维数公式给 $w_i=\prod_{j\ne i}(1+1/(c_i-c_j))$。因此由留数分解，
$$
 1+\int\frac{d\mu_n(x)}{z-x}
   =\prod_i\left(1+\frac{1/n}{z-c_i/n}\right).
\tag{7}
$$
在固定大圆周及外部，对数在无穷远为零的分支满足
$$
 \log(1+G_{\mu_n}(z))=G_{\nu_n}(z)+O_C(1/n),
 \qquad G_\mu(z)=\int(z-x)^{-1}d\mu(x).
$$
一致性来自每项的二次 Taylor 余项。由 Laurent 系数，每个固定阶 $\nu_n$ 矩是有限多个 $\mu_n$ 矩的通用多项式加 $O_C(1/n)$，反向由指数同样成立。另一方面，(6) 左端为 $\nu_n$ 到 $n^{-1}\sum_i\delta_{(1-i)/n}$ 的一维 Wasserstein 一阶距离的一半。这个等式由两组坐标均已降序排列得到。将后者换成 $[-1,0]$ 上的均匀分布只改 $O(1/n)$。在固定紧区间支撑的所有概率测度上，该距离连续，矩多项式由 Stone–Weierstrass 一致稠密。故得 (6)。

还要使用一个后果。两组配分若相差固定个数的加格、减格，且行宽至多 $kn+O(1)$，则 $T$ 上任意固定连续函数的归一化色迹之差为 $o_n(1)$，在这些配分上一致。因为先有 $\nu_n$ 的同一结论，再按 (7) 传给 $\mu_n$ 的矩，最后作区间上的一致多项式逼近。
