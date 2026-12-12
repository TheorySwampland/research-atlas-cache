# 射影扩散的 Gaudin 生成元与双槽循环性

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待外部复核。采用[射影自旋](projective.md)的左核约定。本文计算前置独立小自旋的精确扩散极限，证明其保持联合行列式密度，并确定两个不同正标签的共同自旋一扇区在这族半群下的循环闭包。

在原模型的正向共谱上，相应的是**伴随等距移位的压缩关系**。本文证明该压缩在双槽自旋一扇区单射。未证明它在该扇区保范，也未证明任意个槽的循环闭包或大矩形的 KPZ 渐近。

## 前置因子和有限列表

取上半平面两两不同的点 $z_j=\beta_j+i\alpha_j$，$\alpha_j>0$。射影列为 $[v_j]\in\mathbb{CP}^1$，记
\[
 C_{ij}=\frac{i}{z_i-\bar z_j},\qquad
 K_{ij}= C_{ij}v_i^\dagger v_j,\qquad
 V=(v_1,\ldots,v_n).
\]
单位代表下采用[射影自旋](projective.md)式 (1) 的概率
\[
 d\mathbb P_{\boldsymbol z}=
   \frac{\det C\,\prod_j C_{jj}}{(\det K)^2}\prod_j d\pi(v_j).
\]
$d\pi$ 是单个射影球的酉不变概率。对任一子集 $I$，记
$\mathcal Q_I^a=\operatorname{Tr}(\sigma_a V_I K_I^{-1} V_I^\dagger)$，
$a=1,2,3$。它等于把 $I$ 放在最前的二倍球面自旋之和的第 $a$ 分量。$\sigma_a$ 为 Pauli 矩阵。

在原列表前置标签 $y+i\epsilon$，$\epsilon>0$，取独立均匀单位向量 $n$，其因子为
\[
 G(w)=\frac{(w-y)I-i\epsilon n\cdot\sigma}{w-y+i\epsilon}.
\]
假设新点异于全部原点。若不带前置槽时的列为 $v_j$，则新列表中相应的左核列为
\[
 [v'_j]=[(G(z_j)^\dagger)^{-1}v_j]
   =\left[\left(I-\frac{i\epsilon\,n\cdot\sigma}{\bar z_j-y}\right)v_j\right].
 \tag{1}
\]
这由 $v_j'{}^\dagger G(z_j)\propto v_j^\dagger$ 和 $(n\cdot\sigma)^2=I$ 得到。对 $n$ 平均，定义 Markov 算子 $T_{\epsilon,y}f(\boldsymbol v)=\mathbb E_n f(\boldsymbol v')$。由射影删点公式，它保持 $\mathbb P_{\boldsymbol z}$。

两个这种前置平均相互对易。事实上，前置独立槽的两种次序由球面换序联系，换序保持独立均匀分布，且保持前置段的矩阵乘积。因而它们按 (1) 对旧列给同一转移律。重复同一前置标签时只需作独立多次平均。

## 共同扩散极限

对实数 $y$ 和 $a=1,2,3$，令 $S_y^a$ 为下列实向量场，复共轭列随列一起变化，
\[
 S_y^a v_j=-\frac{i\sigma_a}{\bar z_j-y}v_j .
\]
这是非零齐次列上的线性向量场，也诱导射影向量场。令
\[
 \boxed{\displaystyle
 L_y=\frac18\sum_{a=1}^3(S_y^a)^2,\qquad
 P_y(t)=e^{tL_y},\quad t\ge0.}
 \tag{2}
\]
所有标签共用三维 Brownian 驱动，三个 Stratonovich 系数为 $S_y^a/2$。例如先解每个列上的线性矩阵方程，所得矩阵行列式为一，再投射到射影空间。这给出全时间 Markov 半群。

若 $V_\epsilon=4\epsilon^2/3$，$m$ 为 $t/V_\epsilon$ 的最近非负整数，则对连续函数有
\[
 T_{\epsilon,y}^{\,m}f\ \longrightarrow\ P_y(t)f
 \quad\text{一致收敛}.
 \tag{3}
\]
为验证系数，对 (1) 中的矩阵取一阶生成元的指数，在射影坐标的二阶展开完全相同，因为矩阵指数二阶项为标量。奇数次项对 $n$ 平均后消失，$\mathbb E n_a n_b=\delta_{ab}/3$，所以
\[
 T_{\epsilon,y}f=f+\frac{\epsilon^2}{6}\sum_a(S_y^a)^2f
                      +O_{\boldsymbol z,y}(\epsilon^4\|f\|_{C^4}).
\]
在任一固定时间区间 $P_y(s)$ 将光滑函数映到一致 $C^4$ 有界的函数族。可从上述线性矩阵方程直接得到，矩阵及其逆的每个固定阶矩在有限时间上一致有界，而射影作用的四阶以内导数由这两种矩阵范数的固定多项式控制。有限阶矩界也可对矩阵与逆矩阵的张量幂作 Itô 展开，期望满足固定维的常系数线性方程。对半群两次积分生成元即得相同的一步展开。逐步望远镜与收缩性给光滑函数的 (3)，再用一致逼近处理连续函数。于是 $P_y(t)$ 保持射影概率，各 $P_y(t)$ 彼此对易。对任一子列表函数，算子 (1) 和 (2) 均只作用在该子列表的坐标上。

## 行列式的微分恒等式

在非零齐次列上计算，暂不把代表归一。置
\[
 D=\operatorname{diag}((\bar z_j-y)^{-1}),\qquad
 A=VD,\qquad F=A K^{-1}A^\dagger,\qquad \Phi=\log\det K .
\]
$\operatorname{tr}$ 以下用于槽矩阵的普通迹，$\operatorname{Tr}$ 用于二阶矩阵的普通迹。逐项有
\[
 \begin{aligned}
 S_y^aK&=A^\dagger\sigma_a A,&
 A^\dagger A&=-i(KD-D^\dagger K),\\
 (S_y^a)^2K&=-i(A^\dagger A D-D^\dagger A^\dagger A),&
 S_y^a\Phi&=\operatorname{Tr}(\sigma_a F)=:b_a .
 \end{aligned}
 \tag{4}
\]
例如第一式的标量因子是 $iC_{ij}((z_i-y)^{-1}-(\bar z_j-y)^{-1})$。由第二式，
$\operatorname{Tr}F=-i\,\operatorname{tr}(D-D^\dagger)=\sum_j 2\alpha_j/|z_j-y|^2$。
又因
$K^{-1}A^\dagger A=-i(D-K^{-1}D^\dagger K)$，有
\[
 \operatorname{tr}(K^{-1}(S_y^a)^2K)
  =\operatorname{tr}\big((K^{-1}A^\dagger A)^2\big)
  =\operatorname{Tr}(F^2).
\]
代入行列式二阶微分，并用
$\sum_a\sigma_a F\sigma_a=2\operatorname{Tr}(F)I-F$，得到
\[
 \boxed{\begin{aligned}
 \sum_a(S_y^a)^2\Phi
   &=4\operatorname{Tr}(F^2)-2(\operatorname{Tr}F)^2
     =2\sum_a b_a^2,\\
 \sum_a(S_y^a)^2(\det K)^{-2}&=0 .
 \end{aligned}}
 \tag{5}
\]
第二式中的行列式保留了各列的齐次次数。

在射影空间上，$b_a$ 不依赖代表。作用在光滑函数上的形式伴随为
\[
 (S_y^a)^*=-S_y^a+2b_a,\qquad L_y^*1=0 .
 \tag{6}
\]
事实上，各列的流矩阵 $M_j$ 行列式为一。射影 Jacobian 是 $\|M_jv_j\|^{-4}$，恰与 $(\det K)^{-2}$ 由 $M_jv_j$ 换成单位代表时的因子抵消。对变换逆向换元，再在零时刻求导，给出 (6) 第一式。由 (5) 有 $\sum_a S_y^a b_a=2\sum_a b_a^2$，即得 (6) 第二式。这独立验证了不变性。

## 有理 Gaudin 形式

引入 $2n$ 个位置 $\zeta_j=\bar z_j$、$\zeta_{n+j}=z_j$。$J_j^a$ 为 $v_j\mapsto-i\sigma_a v_j$ 的全纯射影微分，$J_{n+j}^a$ 为其复共轭微分。于是
\[
 S_y^a=\sum_{\ell=1}^{2n}\frac{J_\ell^a}{\zeta_\ell-y}.
\]
不同位置的微分彼此交换。同一位置满足同一组 $\mathfrak{sl}_2$ 关系，
$[J_\ell^a,J_\ell^b]=-2\sum_c\varepsilon_{abc}J_\ell^c$。
负号来自以函数的拉回取向量场。每一位置的二次 Casimir 都为零，因为仿射坐标 $u=v_2/v_1$ 上三个系数为
$-i(1-u^2),1+u^2,2iu$，它们的平方和为零，对此式求导还消去一阶微分项。

令 $\mathcal C_{\ell m}=\sum_a J_\ell^a J_m^a$，则光滑函数上
\[
 \boxed{\displaystyle
 L_y=\frac14\sum_{\ell=1}^{2n}\frac{\mathcal G_\ell}{\zeta_\ell-y},
 \qquad
 \mathcal G_\ell=\sum_{m\ne\ell}
                 \frac{\mathcal C_{\ell m}}{\zeta_m-\zeta_\ell}.}
 \tag{7}
\]
这个式子使用了零 Casimir 及简单分式分解。对两两不同的实 $y,y'$，上文的半群对易给出 $[L_y,L_{y'}]=0$，只须在光滑函数上分别对两个半群参数求右导数。取两个有理变量的各个留数，即得 $\mathcal G_\ell$ 彼此对易。这是有理 Gaudin 生成元在这里的微分表示。对易性没有给出大列表中的谱分解或完备性。

## 与正向共谱的连接

令 $\mathscr E$ 为所有有限射影列表上取值于 $\mathbb C^3$、对共同旋转等变的平方可积柱函数所生成的 Hilbert 空间，内积为 $\tfrac13\mathbb E\,\overline f\cdot g$。有限列表通过加上无关坐标嵌入更大的列表，内积的相容性由[射影删点](projective.md)给出。记相应的有限槽空间为 $\mathscr E_I$。上文的 $P_y(t)$ 逐分量作用，保持共同旋转等变性。由一致的子列表作用和概率不变性，在 $\mathscr E$ 上得到共同的收缩半群。

记
\[
 \mathscr K=\overline{\operatorname{span}}\{\mathcal Q_I:I\ \text{为有限子集}\}
       \subset\mathscr E .
\]
[射影自旋](projective.md)式 (3) 及其内积证明将[正向词](wold.md)式 (6) 的 $\mathscr H_+$ 等距映到 $\mathscr K$，其中 $1-W_I\mapsto\mathcal Q_I$。这里仅用不同点已足够。重复标签由 $Z_A$ 的 $L^2$ 增量连续性和乘积望远镜逼近，基本平移由[快度过程](rapidity-process.md)式 (14) 逼近。一般正权先截到紧支，再以正原子测度逼近。后一步逐连续路径收敛，而且增量的平方积分总为权重的质量，故由有界的 $L^2$ 范数、逐点收敛和范数收敛得强收敛。截断误差同样由正权质量控制。

在 $\mathscr K$ 上记 $U_y(t)$ 为正向共谱乘子 $e^{itp_y}$ 的等距实现。$P_{\mathscr K}$ 记正交投影。则
\[
 \boxed{\begin{aligned}
 P_{\mathscr K}P_y(t)\big|_{\mathscr K}&=U_y(t)^*,\\
 P_y(t)^*\big|_{\mathscr K}&=U_y(t),\\
 P_{\mathscr K}P_y(t)&=U_y(t)^*P_{\mathscr K}.
 \end{aligned}}
 \tag{8}
\]
为证第一式，先作一次 (1) 中的前置。在新槽和旧列表的独立球坐标中，原 $\mathcal Q_I$ 按新左核列 $\boldsymbol v'$ 计算。共谱中 $Z_{\epsilon,y}(1-W_J)$ 是长增量减去前置槽增量，故对应新槽以后只用 $J$ 的段自旋，正是原列 $\boldsymbol v$ 上的 $\mathcal Q_J$。取内积，先对新槽平均，得
\[
 \langle 1-W_I,\ Z_{\epsilon,y}(1-W_J)\rangle_{L^2(\mathfrak m)}
   =\langle T_{\epsilon,y}\mathcal Q_I,\mathcal Q_J\rangle_{\mathscr E}.
\]
对 $m$ 个不同前置槽可同样逐个平均，取各前置标签合流就给 $T_{\epsilon,y}^m$。固定 $m$ 取此合流时 (1) 的矩阵作用对旧点光滑，旧点与前置点仍然分离。再用 (3) 和[快度过程](rapidity-process.md)式 (14) 令 $\epsilon\downarrow0$，即得 (8) 第一式。共谱侧乘在有界的 $1-W_J$ 上即可使用该平方误差。

取第一式的伴随得 $P_{\mathscr K}P_y(t)^*|_{\mathscr K}=U_y(t)$。右侧保范，$P_y(t)^*$ 又为收缩，故在 $\mathscr K$ 上投影前后范数已经相等，得到第二式。第三式是它的伴随。这里没有推出 $P_y(t)$ 本身保持 $\mathscr K$。

## 双槽的生成

固定两个不同的上半平面标签 $A=(a,\beta_A)$、$B=(b,\beta_B)$，在次序 $(A,B)$ 的独立球坐标中写单位方向为 $x,z$。于是
\[
 \mathcal Q_{\{A\}}=2a x,\qquad
 \mathcal Q_{\{A,B\}}=2a x+2b z .
\]
以下证明
\[
 \boxed{\displaystyle
 \overline{\operatorname{span}}\{
 P_{y_1}(t_1)\cdots P_{y_m}(t_m) f:
 m\ge0,\ t_j\ge0,\ y_j\in\mathbb R,\ f\in\{x,z\}\}
 =\mathscr E_{\{A,B\}} .}
 \tag{9}
\]
所有 $y_j$ 可以只从三个不同的实数中取。式 (9) 的有限槽伴随版本同样成立。

置 $c=\beta_A-y$，$d=\beta_B-y=c+\delta$，$D_A=a^2+c^2$，$D_B=b^2+d^2$，
$P_x=I-xx^{\mathsf T}$，$R_x e=e\times x$，
$M_x=aP_x+cR_x$，$M_z=bP_z+dR_z$。在独立顺序中，$D_e=\tfrac12\sum_r e_r S_y^r$ 的作用为
\[
 D_e x=\frac{M_x e}{D_A},\qquad
 D_e z=\frac{M_z O_x e}{D_B},\qquad
 O_x=I-\frac{2a M_x}{D_A}.
 \tag{10}
\]
第一式由 (1) 的二分量射影变化直接得到，沿球面的实部为 $2aP_x e/D_A$，旋转项为 $2cR_xe/D_A$，再除二。新小槽先经过 $A$，其一阶方向变为 $O_xe$。可由总自旋守恒计算，半径为 $\epsilon$ 的新槽方向变化为 $-a$ 乘以 $x$ 的一阶变化除以 $\epsilon$。也可由 $G_A(y)^{-1}(e\cdot\sigma)G_A(y)$ 得到同一旋转。由于 $M_x M_x^{\mathsf T}=D_A P_x$，$O_x$ 是正交矩阵。

令 $L=D_A D_B L_y=\tfrac12 D_A D_B\sum_r D_{e_r}^2$，此处 $e_r$ 为正交坐标基。记
$\Gamma(f,g)=L(fg)-f Lg-g Lf$，作用到向量时按分量理解。由 (10)
\[
 \begin{aligned}
 Lx&=-D_B x,&
 Lz&=-D_A z+2a M_z x,\\
 \Gamma(x,x)&=D_B P_x,&
 \Gamma(z,z)&=D_A P_z,&
 \Gamma(x,z)&=(-aP_x+cR_x)M_z^{\mathsf T}.
 \end{aligned}
 \tag{11}
\]
例如单球生成元是球面 Laplace 算子除以 $2D_A$，因为旋转不变且二阶系数为 $P_x/D_A$。$z$ 的附加漂移来自 $\sum_r(D_{e_r}O_x)e_r=4a x/D_A$。交叉矩阵用了 $M_x O_x^{\mathsf T}=-aP_x+cR_x$。

令 $s=x\cdot z$，$w=x\times z$，$\rho=a^2+b^2+\delta^2$。展开 (11) 得
\[
 \begin{aligned}
 Ls&=ab(1-3s^2)-\rho s,&
 \Gamma(s,s)&=(\rho+2ab s)(1-s^2),\\
 \Gamma(s,z)&=(a^2-\delta c+ab s)(x-sz)+(bc+ad s)w,\\
 \Gamma(s,x)&=(b^2+\delta d+ab s)(z-sx)+(ad+bc s)w,\\
 \Gamma(s,w)&=-s(\rho+2ab s)w-(1-s^2)(ad x+bc z),\\
 Lw&=(-D_A-D_B+cd-3ab s)w
          +(3ad s+bc)x+(-ad+bc s)z .
 \end{aligned}
 \tag{12}
\]
例如 $Ls=x\cdot Lz+z\cdot Lx+\operatorname{Tr}\Gamma(x,z)$，
$\Gamma(s,z)=D_A(x-sz)+\Gamma(x,z)^{\mathsf T}z$，而 $Lw$ 的附加项为
$\sum_r[(-aP_x+cR_x)e_r]\times(M_z e_r)$。这三个展开及乘积法则即可逐项验证 (12)。

将 $L$ 在参数 $c$ 中写为 $c^2 L_2+cL_1+L_0$。如 (11) 所示，次数至多二，故三个固定的 $y$ 足以取系数。令 $x_n=s^n x$，$z_n=s^n z$，$w_n=s^n w$。由 (12)，
\[
 \begin{aligned}
 L_1 z_n &= (n+2)a\,w_n
       \pmod{\operatorname{span}\{x_j,z_j:j\le n;\ w_j:j<n\}},\\
 L_0 z_n &= -ab(n+1)(n+2)\,z_{n+1}
       \pmod{\operatorname{span}\{x_j,z_j,w_j:j\le n\}},\\
 L_1 w_n &= (n+3)a\,x_{n+1}+(n+1)b\,z_{n+1}
       \pmod{\operatorname{span}\{x_j,z_j,w_j:j\le n\}} .
 \end{aligned}
 \tag{13}
\]
第二行的系数来自 $L_0z$、$n s^{n-1}(L_0s)z$、$n(n-1)s^{n-2}\Gamma_0(s,s)z/2$ 和 $n s^{n-1}\Gamma_0(s,z)$，相加为 $-ab[2+3n+n(n-1)+n]$。第三行用 $L_1w$ 和 $\Gamma_1(s,w)$，此处 $L_1s=\Gamma_1(s,s)=0$。

(9) 左侧的闭空间保持每个对应的半群。对空间中光滑的函数可在零时刻取右差商，故也包含其生成元像。由 $x_0,z_0$ 起，按 (13) 的次序依次生成 $w_n,z_{n+1},x_{n+1}$。这些向量多项式稠密。事实上，除去 $s=\pm1$ 的零测集，等变函数可按基 $x,z,w$ 展开，系数是共同旋转不变量，因而只依赖于 $s$。先截到 $|s|\le1-\epsilon$，基的逆一致有界，再按 $s$ 的均匀分布以多项式作平方逼近，最后去截断。对只按平方意义等变的函数，可先对旋转群作等变平均，使用 $\{x,z\}$ 不平行时轨道上的 Haar 分解。由此得 (9)。

有限槽空间上的 Hilbert 伴随也有 (9)。在独立球坐标中，(1) 是新球依次从左至右越过原列表，再对新球取平均。此换序可逆且保持全部独立均匀分布。故有限槽伴随是新球从右向左逆次越过列表再取平均。将列表次序反转，同时将所有球取负，逆向碰撞就变回同型的正向碰撞。具体地，逆向时球面换序公式的快度差反号，再将两个向量同时取负，叉积项相对线性项的符号也翻转。于是 $(x,z)\mapsto(-z,-x)$ 把有限槽的 $T_{\epsilon,y}^*$ 与逆序标签的 $T_{\epsilon,y}$ 酉等价。由 (3) 在内积中的极限，有限槽 $P_y(t)$ 的伴随也满足此等价。$x,z$ 的线性张成在此变换下仍为两个独立方向的张成，故有限槽伴随具有相同的循环性。这里的伴随是先限制到有限槽后再取伴随。

## 压缩的单射性及范围

记 $\mathscr E_{AB}=\mathscr E_{\{A,B\}}$。若 $f\in\mathscr E_{AB}$ 且 $P_{\mathscr K}f=0$，由 (8)，$P_y(t)f$ 仍在投影核中，并始终在 $\mathscr E_{AB}$。因此任意这些半群的乘积作用于 $f$ 后均与 $x,z$ 正交。由有限槽伴随的循环性，$f=0$。再由 (8)–(9) 的连续映射关系，
\[
 \boxed{\begin{aligned}
 P_{\mathscr K}\big|_{\mathscr E_{AB}}&\text{ 单射},\\
 \overline{P_{\mathscr K}\mathscr E_{AB}}
 &=\overline{\operatorname{span}}\{
    U_{y_1}(t_1)^*\cdots U_{y_m}(t_m)^*f:
    f\in\{x,z\},\ t_j\ge0,\ m\ge0\}.
 \end{aligned}}
 \tag{14}
\]
这里 $x,z$ 用它们在 $\mathscr K$ 内的像解释。三条固定的不同快度即可。这个结论给出双槽的全部 Markov 信息如何单射地进入正向共谱的伴随闭包。它没有给投影的有界逆，也没有证明投影核在无限槽极限中为零。原题仍需[方差与唯一尺度](variance.md)式 (6) 的函数恒等式。
