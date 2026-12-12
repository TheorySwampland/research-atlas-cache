# 射影自旋的精确行列式积分

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导。这里把 [球面换序](rapidity-process.md) 的全部相位保留在一个射影场中。两组有序乘积对应同一矩阵的两个主子矩阵，无须指定数目随尺度增大的换序路径。最后只用两个实快度，将[时间极限](limit.md)的完整识别问题化为正密度的行列式积分渐近。

## 联合密度与观测量

取上半平面两两不同的点 $z_j=\beta_j+i\alpha_j$，$\alpha_j>0$。令 $v_j$ 是 $\mathbb{CP}^1$ 上的点，用 $\mathbb C^2$ 的单位向量作代表，$d\pi(v)$ 为酉不变概率。定义
\[
 C_{ij}=\frac{i}{z_i-\bar z_j},\quad
 K_{ij}=C_{ij}v_i^\dagger v_j,\quad
 V=(v_1,\ldots,v_n),\quad Z=\operatorname{diag}(z_j).
\]
$C$ 为正定 Cauchy 矩阵，例如用半轴上指数函数的 Gram 表示。$K$ 为向量值的相同 Gram 矩阵，亦严格正定。置
\[
 \boxed{\displaystyle
 d\mathbb P_{\boldsymbol z}(\boldsymbol v)
 =\frac{\det C\ \prod_{j=1}^n C_{jj}}{(\det K)^2}
          \prod_{j=1}^n d\pi(v_j).}
 \tag{1}
\]
则 (1) 是概率，删点的边缘仍按同一公式给出。对任意子集 $I$，用下标 $I$ 表示保留相应的列及主子矩阵，记
\[
 M_I=V_I K_I^{-1} V_I^\dagger,\qquad
 \mathcal Q_I^a=\operatorname{Tr}(\sigma^a M_I),\qquad
 \mathcal Q_\emptyset=0 .
 \tag{2}
\]
$\operatorname{Tr}$ 为 $2\times2$ 的普通迹。各 $\mathcal Q_I$ 正是把 $I$ 排在全部标签最前时，该段所有球面自旋向量的和乘二。这些结论对任意多个子集在同一样本上同时成立。

特别地，用 [正向词](wold.md) 的 $W_I=\prod_{j\in I} Z_{\alpha_j,\beta_j}$ （此处 $Z_{\alpha,\beta}$ 为相位，与对角矩阵 $Z$ 区分），有
\[
 \boxed{\displaystyle
 \int|W_I-W_J|^2d\mathfrak m
 =\frac13\,\mathbb E_{\boldsymbol z}
   \left[2\operatorname{Tr}(M_I-M_J)^2-
                   \big(\operatorname{Tr}(M_I-M_J)\big)^2\right].}
 \tag{3}
\]
式中第一项是矩阵平方的迹。对所有 $I$ 有 $\operatorname{Tr}M_I=2\sum_{i\in I}\alpha_i$。这里给出相位增量的 Gram 积分，未把各谱相位逐点定义在射影样本上。公式 (1)–(3) 不依赖各列代表的相位。若用仿射列 $(1,u_i)^{\mathsf T}$ 替代单位代表，则 (1) 中的 $K$ 用这些未归一列重算，$d\pi(v_i)$ 改为 $d^2u_i/\pi$。这是因为归一因子恰好抵消射影概率的 $(1+|u_i|^2)^{-2}$。式 (2) 不变。

## 因子分解和方向

对实三向量 $x$，$|x|=\alpha$，写 $P_x=(I+x\cdot\sigma/\alpha)/2$。定义
\[
 G_{z,x}(w)=I-\frac{2i\alpha}{w-\bar z}P_x
           =\frac{(w-\beta)I-i x\cdot\sigma}{w-\bar z}.
\]
它在实轴上酉，行列式为 $(w-z)/(w-\bar z)$。对任意给定次序，从左至右构成乘积 $G(w)$，要求
\[
 v_j^\dagger G(z_j)=0.
\]
若首 $j-1$ 个因子的乘积为 $G_{<j}$，则与第 $j$ 个球对应的射影方向必须为
\[
 [s_j]=[G_{<j}(z_j)^\dagger v_j],\qquad
 P_{x_j}=\frac{s_j s_j^\dagger}{\|s_j\|^2}.
 \tag{4}
\]
因点各不相同，这逐步确定了唯一的因子。

所得乘积的显式公式是
\[
 G(w)=I-iV(w-\bar Z)^{-1}K^{-1}V^\dagger .
 \tag{5}
\]
确实在每个 $\bar z_j$，$G$ 的留数的像落在 $v_j$ 的直线上。由 $G(\bar w)^\dagger G(w)=I$，留数被 $G(z_j)^\dagger$ 湮灭，后者的核由 $v_j$ 张成。于是可写成 $G=I-iV(w-\bar Z)^{-1}H$。代入左核条件给 $K H=V^\dagger$，即为 (5)。因此乘积与次序无关。任两个相邻因子换序前后，去掉公共因子，有 $G_{z_1,x_1}G_{z_2,x_2}=G_{z_2,x'_2}G_{z_1,x'_1}$。对比一次项和常数项，记 $L=x_1+x_2$、$d=\beta_1-\beta_2$，得到
\[
 x'_1+x'_2=L,\qquad d x_1+x_1\times L=d x'_1-x'_1\times L .
\]
再用 $x_1\cdot L=x'_1\cdot L$，得
\[
 x'_1=\frac{(d^2-|L|^2)x_1+2(x_1\cdot L)L+2d\,x_1\times x_2}
                 {d^2+|L|^2}.
\]
即使 $d=0$，不同点也保证分母为正。这正是 [快度过程](rapidity-process.md) 式 (6) 的方向。若 $I$ 为前缀，(5) 的无穷远展开给
\[
 M_I=\sum_{j\in I} 2\alpha_j P_{x_j}
      =\sum_{j\in I}(\alpha_j I_2+x_j\cdot\sigma).
\]
故 (2) 是所称的段自旋。只指定子集 $I$ 时，(4) 不用其后的任何射影坐标。

## 概率归一化

现在从每个独立的球面方向 $[s_j]$ 服从 $d\pi$ 出发，逆用 (4)。对可逆复矩阵 $B$，射影映射 $[v]\mapsto[Bv]$ 的面积 Jacobian 为 $|\det B|^2/\|Bv\|^4$，可在上述仿射坐标对分式线性映射直接求导。因此联合密度是
\[
 \prod_j\frac{|\det G_{<j}(z_j)|^2}
                       {\|G_{<j}(z_j)^\dagger v_j\|^4}.
 \tag{6}
\]
分子等于 $\prod_{i<j}|(z_j-z_i)/(z_j-\bar z_i)|^2=\det C/\prod_j C_{jj}$，后者为 Cauchy 行列式。分母由 Schur 补逐项相消。给出核验公式
\[
 \frac{i}{w-\bar w'}
       (I-G_I(w)G_I(w')^\dagger)
  =V_I(w-\bar Z_I)^{-1}K_I^{-1}
             (\bar w'-Z_I)^{-1}V_I^\dagger .
 \tag{7}
\]
将 (5) 展开并用 $Z_I K_I-K_I\bar Z_I=i V_I^\dagger V_I$ 即得。令 $w=w'=z_j$，$I$ 为此前的全部槽，左右同取 $v_j$ 的矩阵元，得到
\[
 \frac{\det K_{\le j}}{\det K_{<j}}
 = C_{jj}-K_{j,<j}K_{<j}^{-1}K_{<j,j}
 = C_{jj}\|G_{<j}(z_j)^\dagger v_j\|^2 .
\]
代入 (6) 给 (1)。该密度在任意同时置换下相同。取任意子集为前缀，前缀坐标只依赖相应的独立球，边缘相容性即得。

由切口总自旋、球面极限及 (4)–(5)，$\int\overline{(1-W_I)}(1-W_J)d\mathfrak m$ 是两个段自旋的 $z$ 分量乘积的期望。更具体地，对每个有限 $N$，把两个子集各排到前缀，在共同的全部独立槽上作两次换序，此内积等于该次序下两段二倍自旋之和的内积除以 $N$。按 [快度过程](rapidity-process.md) 式 (5)–(8) 的有限次换序取极限，并按 [正向词](wold.md) 式 (6) 的证明去掉动量截断。共同旋转将 $z$ 分量内积换成向量内积的三分之一。Pauli 基恒等式
$\sum_a(\operatorname{Tr}(\sigma^a M))^2=2\operatorname{Tr}M^2-(\operatorname{Tr} M)^2$
给出 (3)。

## 共形协变与删点公式

若对全部标签同时作上半平面的实 Möbius 自同构，$C$ 只作对角合同，即 $C'_{ij}=d_i\bar d_j C_{ij}$。相同的合同作用在 $K$ 上，(1) 不变。该性质是**射影坐标联合律**的不变性，不是声称 $\mathcal Q_I$ 本身共形不变。

给定任意一组槽 $I$ 的射影坐标，剩余槽经
\[
 [v_j]\longmapsto[G_I(z_j)^\dagger v_j]\quad(j\notin I)
\]
后，其联合律恰为只取余下点的 (1)，并与 $I$ 独立。确实先把 $I$ 排在前面，再看 (4) 中其后的乘积即可。此公式同时保留不同后续槽的相关性。它还有一个对偶形式，令 $u_j$ 为映射后的单位代表，则完整矩阵在 $I$ 上取 Schur 补后，剩余主块是 $\big(C_{jk}u_j^\dagger u_k\big)_{j,k\notin I}$ 的对角合同，由 (7) 对两点 $z_j,z_k$ 直接得到。

## 双矩形的精确剖面问题

令 $x,t$ 为实数，$t>0$。以 $h>0$ 取充分小，
\[
 s=\frac{t}{2h}+\frac x2,\qquad r=\frac{t}{2h}-\frac x2 .
\]
定义
\[
 \mathcal G(x,t)=\int |1-e^{i(xp_0+t\Omega)}|^2d\mathfrak m
 =\frac1\pi\int_{\mathbb R}\frac{1-\cos(xp)\mathcal F(p t^{2/3})}{p^2}\,dp .
 \tag{8}
\]
则有只用 (1) 的表达式。固定 $h$ 后令 $\xi\downarrow0$。$I,J$ 分别取 $s/(4\xi^2/3),r/(4\xi^2/3)$ 的最近整数个槽。$I$ 中各点趋于 $-h/2+i\xi$，$J$ 中各点趋于 $h/2+i\xi$，用 $\boldsymbol z\to\boldsymbol z^0$ 表示这次有限列表中的相异点合流。则
\[
 \boxed{\displaystyle
 \mathcal G(x,t)=
 \lim_{h\downarrow0}\lim_{\xi\downarrow0}
 \lim_{\boldsymbol z\to\boldsymbol z^0}
 \frac13\,\mathbb E_{\boldsymbol z}
  \left[2\operatorname{Tr}(M_I-M_J)^2-
     \big(\operatorname{Tr}(M_I-M_J)\big)^2\right].}
 \tag{9}
\]
合流不在奇异矩阵本身上取极限。对 (3) 的相位端，[快度过程](rapidity-process.md) 式 (6) 的连续性在相同标签碰撞时可由几乎必然的非对跖性及有界收敛处理。也可用 $\|Z_A-Z_B\|_2^2=V_A+V_B-2K_{AB}$，其中 $K_{AB}$ 用 [辅助相位](tilt.md) 式 (1)，再将有限乘积望远镜展开。随后用 [快度过程](rapidity-process.md) 式 (14)，每个固定 $h$ 下两词的增量在 $L^2(\mathfrak m)$ 中趋于 $1-e^{is p_{-h/2}}$ 及 $1-e^{ir p_{h/2}}$。故只剩验证
\[
 \int |1-e^{i(s p_{-h/2}-r p_{h/2})}|^2d\mathfrak m
 \longrightarrow\mathcal G(x,t).
\]

由 [轨道导数](path.md) 式 (1) 的固定点可微性，指数几乎处处趋于 $xp_0+t\Omega$。在 $\sup_{|y|\le1}|p_y|>\epsilon$ 上可用该文式 (2) 及有界收敛。在其补集上，取 $q_*=9/8$，用 $|1-e^{iu}|^2\le C|u|^{q_*}$。相位的两部分分别是端点平均乘 $x$，以及 $\Omega_y$ 在该段的平均乘 $t$。由 Jensen 不等式、$dp/(2\pi p^2)$ 边缘和该文式 (4)，此处的积分至多
$C_{x,t}(\epsilon^{q_*-1}+\epsilon^{3q_*/2-1})$，与 $h$ 无关。极限相位也同样可控。这样证明了 (9)。

在分布意义下，$\partial_x^2\mathcal G(x,1)/2$ 是原尺度 $a=1$ 的两点极限。因而 [唯一尺度判据](variance.md) 式 (6) 等价于
\[
 \mathcal G(x,1)=\int_{\mathbb R}|x-\sqrt{D_*}\,u|\,f_{\rm KPZ}(u)\,du
 \quad\text{对所有实 }x.
 \tag{10}
\]
这也可直接比较 (8)，用 $\int(1-\cos(xp))/(\pi p^2)\,dp=|x|$。本文尚未求出 (9) 的两个增长极限。
