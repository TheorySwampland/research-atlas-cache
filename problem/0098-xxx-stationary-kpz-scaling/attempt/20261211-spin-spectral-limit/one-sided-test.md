# 用单侧载体检验 XXX 链的展宽

2026-12-11，端名 `atlas-98`。本次的纸面推导，待独立复核。沿用旧单元 `ab41c25f` 的辅助自旋变换和流的 Dirichlet 估计。下文包含这些输入所需部分的证明。新增步骤是让检验包与自旋包严格分离，用逆向变换保持可算的单侧矩阵元。本文给出随尺度衰减的下界，没有得出 KPZ 极限。

## 结论

用[原题](../../problem.md)的全迹、哈密顿量和极限次序。记
\[
 S_x=S_x^z,\quad
 j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,\quad
 \delta=i[H,\cdot],\quad \mathcal L=-i\delta,\quad
 F(k,t)=4\sum_x e^{-ikx} C(x,t).
\]
取 $\phi\in C^\infty_c(\mathbb R)$ 为实值非负非零函数，傅里叶变换用 $e^{-ipu}$。对所有充分大的实数 $R$ 和 $0<z\le1$，有
\[
 \boxed{\displaystyle
 \mathscr D_\phi(R,z):=
 \int_\mathbb R |\widehat\phi(p)|^2
 \left[1-z\int_0^\infty e^{-zt}F(p/R,t)\,dt\right]\frac{dp}{2\pi}
 \ \ge\ \frac{c_\phi R^{-3}}{z^2+R^{-7/3}} .}
 \tag{1}
\]
特别地在 $z=R^{-3/2}$ 得到 $c_\phi R^{-2/3}$，而旧稿的有限动量估计给出 $R^{-3/4}(\log R)^{-1/4}$ 量级。旧稿逐动量，本结果为固定测试的积分估计。无符号假设的空间关联由时间谱正性处理。

令 $\Phi(u)=\int\phi(v+u)\phi(v)\,dv$。则 (1) 左侧等于
\[
 z\int_0^\infty e^{-zt}
 \left[\Phi(0)-4\sum_x C(x,t)\Phi(x/R)\right]\,dt .
\]
这里每个时刻的中括号非负。若把指数平均换为 $T^{-1}\int_T^{2T}$ 且 $T=1/z$，结论只改变绝对常数。所用时间窗口内 $R$ 保持固定。

## 微观算子

以下均在内积 $\langle X,Y\rangle=\tau(X^\dagger Y)$ 的 Hilbert 空间中进行。物理动力学酉，$\mathcal L$ 自伴，$\delta S_x=j_{x-1}-j_x$。任一载体标签 $u=(a,\lambda)$ 取 $a=1,\tfrac32,2,\ldots$，$\lambda\in\mathbb R$。写
\[
 s=a-\tfrac12,\quad c_a=s(s+1)=a^2-\tfrac14,\quad \chi_a=c_a/3,\quad
 D=a^2+\lambda^2,\quad r=1-D^{-1}.
\]
令 $\boldsymbol J$ 是辅助自旋 $s$，$\operatorname{tr}_s$ 是归一迹。单点酉矩阵和一段有序乘积为
\[
 U_x=\frac{\tfrac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol J}{\sqrt D},
 \qquad W_{x,N}=U_x\cdots U_N.
\]
定义半链嵌入 $\iota_{u,x}(Z)$ 为 $W_{x,N}^\dagger ZW_{x,N}$ 的 $L^2$ 极限，$Z$ 作用于初始辅助因子。令 $B_{u,x}^\alpha=\iota_{u,x}(J^\alpha)$，省略上标时取 $z$ 分量。输入为 $[x,\infty)$ 上局域物理可观测量时，同一共轭的极限记为 $\theta_u$。下文用到
\[
 \begin{gathered}
 \|B_{u,x}\|_2^2=\chi_a,\qquad
 \iota_{u,x}(M_{2a})\text{ 与 }\theta_u(\mathcal M_{[x,\infty)})\text{ 交换且迹因子化},\\
 \theta_u S_x-S_x=B_{u,x+1}-B_{u,x},\qquad
 \delta B_{u,x}=(I-\theta_u)j_{x-1}.
 \end{gathered}
 \tag{2}
\]
这里 $\mathcal M_{[x,\infty)}$ 是半链的迹 von Neumann 代数。全链上 $\theta_u$ 是保迹自同构，和空间平移、$\alpha_t$ 及其他 $\theta_v$ 交换。文末补证这些事实。

设 $E_{\ge x+1}$ 为对 $[x+1,\infty)$ 的保迹条件期望。单点计算给出
\[
 \begin{aligned}
 E_{\ge x+1}B_{u,x}&=r B_{u,x+1},\\
 E_{\ge x+1}\delta B_{u,x}&=-\lambda D^{-2} B_{u,x+1},\\
 \langle j_y,B_{u,x}\rangle&=\chi_a\lambda D^{-2}r^{y-x}\quad (y\ge x).
 \end{aligned}
 \tag{3}
\]
递推中令 $\boldsymbol B=\boldsymbol B_{u,x+1}$，则
\[
 B_{u,x}^\alpha=rB^\alpha+
 D^{-1}\sum_\beta\sigma_x^\beta
 \left(c_a\delta_{\alpha\beta}
 -\tfrac12\{B^\alpha,B^\beta\}
 +\lambda\sum_\gamma\epsilon_{\alpha\beta\gamma} B^\gamma\right).
 \tag{4}
\]
这给第一式。第二式用文末 (16) 对站点 $x-1,x$ 取迹。第三式只须算 $y=x$，反对称收缩消去 (4) 中的对称张量，再用 $\tau(\sigma_{x+1}^\alpha B^\beta)=2\chi_a\delta_{\alpha\beta}/D$ 即得。

## 单侧矩阵元

记 $W=\theta_{v_1}\cdots\theta_{v_m}$ 为任意有限正向变换序列，$v_i=(b_i,\mu_i)$。定义
\[
 B_{W,l}=\sum_{i=1}^m\theta_{v_1}\cdots\theta_{v_{i-1}}B_{v_i,l}.
\]
空序列取 $W=I$ 和 $B_{I,l}=0$。由 (2) 及逐层迹因子化，
\[
 \delta B_{W,l}=(I-W)j_{l-1},\qquad
 \|B_{W,l}\|_2^2=\sum_i\chi_{b_i}.
 \tag{5}
\]
对 $y\ge x$ 有精确恒等式
\[
 \begin{aligned}
 \langle j_y,W^{-1} B_{u,x}\rangle
 &=\langle Wj_y,B_{u,x}\rangle\\
 &=\langle j_y,B_{u,x}\rangle+\langle B_{W,y+1},\delta B_{u,x}\rangle\\
 &=\frac{\lambda}{D^2}r^{y-x}
 \left(\chi_a-\langle B_{W,y+1},B_{u,y+1}\rangle\right).
 \end{aligned}
 \tag{6}
\]
最后一步用 $B_{W,y+1}$ 的右半链支撑，先取 (3) 中的第二个条件期望，再用第一个条件期望推进 $y-x$ 步。这里若在试探载体上用正向序列，右半链支撑论证便失效。

对 (1) 用 Cauchy–Schwarz 已足够。只要 $\sum_i\chi_{b_i}\le\chi_a/4$，(6) 中的括号就至少为 $\chi_a/2$。另有适合更多变换的精确版本。定义
\[
 t_u(v)=1-\frac{\langle B_{v,l},B_{u,l}\rangle}{\chi_a}.
\]
则
\[
 \boxed{\displaystyle
 \chi_a-\langle B_{W,l},B_{u,l}\rangle
 =\langle W B_{u,l},B_{u,l}\rangle
 =\chi_a\prod_{i=1}^m t_u(v_i),\quad
 0\le1-t_u(v)\le 2\chi_b/\chi_a .}
 \tag{7}
\]
第一等号来自 $B_{W,l}+WB_{u,l}=B_{u,l}+\theta_u B_{W,l}$ 和 (2)。这个等式可由逐个交换载体得到，或对两边取空间差分再用平移遍历性和零均值。单个探针的等式交换 $u,v$，再用 $|\langle\theta_u B_{v,l},B_{v,l}\rangle|\le\chi_b$ 得到界。为证乘积，在同一切口按 $u,v_1,\ldots,v_m$ 的顺序嵌入独立的辅助因子。把 $u$ 依次移至最后，每次交换都由文末 (15) 的两体酉矩阵共轭给出。于是 $WB_{u,l}$ 在此坐标中是 $J_u^z$ 经这些共轭的结果。按最外层共轭到最内层的次序逐个对探针取偏迹，每个步骤只遇到一次对应的两体共轭。所得单步映射对共同的 $\mathrm{SU}(2)$ 旋转协变，故在 $\operatorname{span}\{J_u^\alpha\}$ 上为数乘，因为 $\operatorname{End}(V_s)$ 中自旋一仅出现一次。系数由单步等式恰为 $t_u(v_i)$。这也证明了重合标签时的乘积公式。

## 展宽证明

令 $A=\lceil\sqrt R\rceil$，取 $u=(A,A)$，故 $D=2A^2$、$r=1-1/D$。取
\[
 b=n=\left\lfloor\tfrac12 R^{1/3}\right\rfloor,\quad
 \Theta=\theta_{b,0},\qquad P=\frac1n\sum_{m=0}^{n-1}\Theta^{-m}.
\]
充分大时 $b\ge2$ 且 $n\chi_b\le \chi_A/4$。取另一非负非零光滑紧支函数 $f$，满足 $\sup\operatorname{supp} f<\inf\operatorname{supp}\phi$。置
\[
 X=R^{-1/2}\sum_y\phi(y/R)S_y,\qquad
 Y=R^{-3/2}\sum_x f(x/R)P B_{u,x}.
 \tag{8}
\]
有 $\|X\|_2+\|Y\|_2\le C_{\phi,f}$，其中 $\|Y\|_2$ 用三角不等式和 $\sqrt{\chi_A}\le C\sqrt R$ 即可。写 $\phi_y=\phi(y/R)$、$f_x=f(x/R)$。由 (6)，
\[
 \langle \delta X,Y\rangle=
 R^{-2}\frac{A}{D^2}
 \left[\frac1n\sum_{m<n}\big(\chi_A-\langle B_{\Theta^m,0},B_{u,0}\rangle\big)\right]
 \left(\sum_x f_xr^{-x}\right)
 \left(\sum_y(\phi_{y+1}-\phi_y)r^y\right).
 \tag{9}
\]
最后因子等于 $(r^{-1}-1)\sum_y\phi_yr^y$，收敛到 $\tfrac12\int e^{-v/2}\phi(v)\,dv>0$。前一个因子除以 $R$ 收敛到 $\int e^{v/2}f(v)\,dv>0$。所以
\[
 |\langle\delta X,Y\rangle|\ge c_{\phi,f}R^{-3/2}.
\]
另一方面，(2) 和变换的交换性给出
\[
 \delta Y=R^{-3/2}(I-\theta_u)P\sum_x f_x j_{x-1}.
\]
由下一节 (12) 及 $\sum_x|f_x|^2\le C_fR$，
\[
 \|\delta Y\|_2^2\le C_f R^{-2}(n^{-1}+n/b^2)\le C'_f R^{-7/3}.
 \tag{10}
\]
$\mathcal L$ 的谱定理和 Cauchy–Schwarz 遂给
\[
 \left\langle X,\frac{\mathcal L^2}{z^2+\mathcal L^2}X\right\rangle
 \ \ge\ \frac{|\langle\delta X,Y\rangle|^2}{z^2\|Y\|_2^2+\|\delta Y\|_2^2}
 \ \ge\ \frac{c R^{-3}}{z^2+R^{-7/3}}.
 \tag{11}
\]
这里使用未投影的微观生成元。无需对多体空间作封闭假设。

(11) 左侧等于 $\mathscr D_\phi(R,z)/4+O_{\phi,N}(R^{-N})$，误差对 $z>0$ 一致。事实上，$\{2S_x\}$ 正交归一，酉演化压缩到此子空间的乘子为 $F(k,t)$，故 $|F|\le1$。归一化的时间谱是概率测度，由平稳性和反射对称性可用余弦表示。由 Fourier 反演与 Poisson 求和，精确的包权在 $|p|\le\pi R$ 上为 $|\sum_{l\in\mathbb Z}\widehat\phi(p+2\pi lR)|^2$。去掉 $l\ne0$ 的项并扩到实轴只付任意逆幂误差，取 $N>3$ 即得 (1)。对晚时窗，用
\[
 1-\frac{\sin(2w)-\sin w}{w}\asymp\frac{w^2}{1+w^2},\qquad w=\omega T,
\]
逐谱值比较。左边是 $1-\cos(vw)$ 在 $1\le v\le2$ 的积分，除 $w=0$ 外严格正，在零点二阶消失且无穷远趋一。

## 对平均自旋流的估计

重给 [旧 Dirichlet 引理](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/current-source-dirichlet.md) 的有限包版本。对任意 $b\ge1$、正整数 $n$ 和有限支向量 $h$，令 $\Theta=\theta_{b,0}$，
\[
 \boxed{\displaystyle
 \left\|\frac1n\sum_{m=0}^{n-1}\Theta^{-m}\sum_x h_xj_x\right\|_2^2
 \le C\left(\frac1n+\frac n{b^2}\right)\sum_x|h_x|^2 .}
 \tag{12}
\]
正向平均与逆向平均的范数相同。写 $C_m(x)=\tau(j_x\Theta^m j_0)$，$m\ge1$。当 $x<0$ 时站点 $x$ 的 Pauli 矩阵孤立，故 $C_m(x)=0$。两个近邻项为
\[
 C_m(0)=\alpha^m/8,\quad
 C_m(1)=m\beta\alpha^{m-1}/8,\quad
 \alpha=-\frac{1-b^{-2}}3,\qquad
 \beta=4\chi_b/b^4 .
\]
为验证，记 $\mathbb E$ 为对站点 $0,1,2$ 的条件期望。在 $[0,\infty)$ 上有 $\mathbb E\Theta=\mathbb E\Theta\mathbb E$。把输入写成前三站算子乘其余尾算子即可看到，前三站的像只用到这些站和切口 $3$ 的载体，尾算子的像与之迹独立。由 (4) 和 (16)，零快度时
\[
 (\Theta\boldsymbol j_0)^\alpha
 =\sum_\beta\left[\left(-1+\frac1{2b^2}\right)\delta_{\alpha\beta}
     +\frac{\{B^\alpha,B^\beta\}}{b^2}\right]j_0^\beta
     +\frac{(\boldsymbol\sigma_1\times\boldsymbol B)^\alpha}{2b^2},
 \qquad \boldsymbol B=\boldsymbol B_{(b,0),2}.
\]
投影 $\boldsymbol B$ 到站点 $2$ 得 $(2\chi_b/b^2)\boldsymbol\sigma_2$；对称二次项只留下标量，因为单个物理自旋矩阵代数没有自旋二分量。因此 $\mathbb E\Theta j_0=\alpha j_0+\beta j_1$ 且 $\mathbb E\Theta j_1=\alpha j_1$。迭代即得上述近邻项。

对尾项，在单个物理站点 $p$ 取 $m$ 个独立辅助因子，置 $V=U_m\cdots U_1$，每个门都用 $(b,0)$，定义
\[
 \mathcal J_V(F)=\operatorname{tr}_p(V^\dagger F V),\quad
 E(X)=\mathcal J_V(I\otimes X),\quad
 R^\alpha=\mathcal J_V(\sigma^\alpha\otimes I).
\]
反向符号 $R_-^\alpha$ 将 $V$ 换为 $V^\dagger$。两者均满足
\[
 \|R^\alpha\|_2^2=\|R_-^\alpha\|_2^2=1-t^m,\qquad
 t=1-\frac{4\chi_b}{b^4}\in[0,1].
\]
事实上单门把 $\sigma^\alpha$ 分为物理标量部分 $2J^\alpha/b^2$ 和物理 Pauli 部分。后者三个分量的 Gram 矩阵是 $tI_3$，由旋转对称性和范数守恒得出。串接门时，已经是物理标量的部分在后续新辅助因子下不变，仍含物理 Pauli 的部分每次把三分量 Gram 矩阵乘以 $t$，故得到公式。逆序同理。

依次迹掉首对物理站点、中间站点、末对站点得到
\[
 \begin{aligned}
 C_m(x)&=\langle D_0,E^{x-2}Q\rangle,\qquad x\ge2,\\
 Q&=\mathcal J_V(F_Q),\qquad
 F_Q=(\sigma^y\otimes R^x-\sigma^x\otimes R^y)/4,\\
 D_0&=\mathcal J_{V^\dagger}(F_D),\qquad
 F_D=(\sigma^x\otimes R_-^y-\sigma^y\otimes R_-^x)/4 .
 \end{aligned}
 \tag{13}
\]
具体地，把 $m$ 层有限乘积按站点重排，每一站都是 $V$。首对先迹掉站点 $0$ 再迹掉站点 $1$，这给出 $Q$。尾端将两门循环移至 $j_x$ 一侧，按 $x+1,x$ 的次序取迹，给出 $D_0$。有限矩形以外的门在迹中约掉，(2) 保证独立的辅助归一迹正是所需边界。两个提升 $F_Q,F_D$ 的物理偏迹为零，平方范数均为 $(1-t^m)/8$。

取 $|\zeta|<1$ 和 $\mathfrak d(X)=\operatorname{Re}\langle X,(I-\zeta E)X\rangle$。从定义中减去物理标量项得
\[
 |\langle Q,X\rangle|
 =|\langle F_Q,V(I\otimes X)V^\dagger-\zeta(I\otimes X)\rangle|
 \le\|F_Q\|_2\sqrt{2\mathfrak d(X)}.
\]
差的平方范数为 $2\mathfrak d(X)-(1-|\zeta|^2)\|X\|_2^2$。对 $D_0$ 用 $E^*$、$\bar\zeta$ 有相同估计。令 $X=(I-\zeta E)^{-1}Q$，利用 $\mathfrak d(X)=\operatorname{Re}\langle X,Q\rangle$，得到
\[
 \left|\sum_{x\ge2}\zeta^{x-2}C_m(x)\right|
 \le (1-t^m)/4\le m/(3b^2).
 \tag{14}
\]
只需 $\zeta=\rho e^{ik}$，最后令 $\rho\uparrow1$。有限包的协方差只用到有限多个 Fourier 系数，故一致圆盘界足够，无需统一的辅助矩阵谱隙。合并近邻项后，$\sum_{x,y}\bar h_x h_y C_m(x-y)$ 的绝对值至多为
\[
 \left[(|\alpha|^m+m\beta|\alpha|^{m-1})/8+m/(3b^2)\right]\|h\|_{\ell^2}^2 .
\]
以 $2(n-m)/n^2$ 加权求和，加上 $m=0$ 的 $\|h\|^2_{\ell^2}/(8n)$ 项即证 (12)。

## 载体构造的证明

以下对每个有限标签分别取热力学极限，无需随标签统一的收敛速率。与[旧边界代数](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/boundary-spin-algebra.md)相比，可直接用辅助矩阵代数的有限步单射性证明吸收。

**吸收。** 对单独的辅助矩阵 $Z$ 考虑共轭 $U^\dagger (I\otimes Z)U$。迭代 $2s$ 个物理站后，取归一辅助迹的线性映射从 $\operatorname{End}(V_s)$ 到物理算子是单射。事实上，对任一物理单点测试 $p$，对偶向量的递推为 $X\mapsto\operatorname{tr}_p[U(p\otimes X)U^\dagger]$，从辅助恒等矩阵起步。记 $\sigma_+=(\sigma^x+i\sigma^y)/2$，$J_+=J^x+iJ^y$，由 $2\times2$ 乘法有
\[
 \operatorname{tr}_p[U(\sigma_+\otimes J_+^d)U^\dagger]
 =\frac{d+2}{2D}J_+^{d+1}.
\]
空余步骤可先取 $p=I$。于是对偶像含 $J_+^d$，$0\le d\le 2s$，也含它们在共同旋转下的线性张成空间。它们分别是 $\operatorname{End}(V_s)=\bigoplus_{d=0}^{2s}V_d$ 的各个最高权向量，故对偶像满。

有限维单射给出正的最小奇异值 $\sigma_*$，所有范数均为归一 Hilbert–Schmidt 范数。已成为辅助标量的部分不会再次产生无迹辅助部分。将前面物理站点看作旁观张量因子，每 $2s$ 步剩余的无迹辅助部分的平方范数最多乘 $1-\sigma_*^2$。因此有限共轭指数收敛到纯物理算子，既适用于辅助输入，也适用于固定有限物理输入和两者的乘积。算子范数有界，使乘法与取极限相容。由有限共轭保迹得同切口迹独立和交换性。

局域物理输入左侧的门在正向共轭时抵消。逆向共轭改用 $U^\dagger$ 和相反空间次序，同一个单射性论证适用，因为 $U^\dagger$ 只改变 $\lambda$ 的符号。把正、逆两个有限共轭放在相同的增长区间上，先固定局域近似，再用等距性传过极限，其复合为恒等。所得全链映射在 $L^2$ 上酉。通过有界条件期望近似，亦为迹代数上的自同构。总自旋的单门守恒给出 (2) 的空间恒等式。

**载体交换。** 两个辅助标签 $u=(a,\lambda)$、$v=(b,\mu)$ 的公共物理门满足
\[
 \mathbb R U_u U_v=U_v U_u\mathbb R,\qquad
 \mathbb R=\sum_J P_J
 \prod_{l=J+1}^{a+b-1}\frac{\lambda-\mu+il}{\lambda-\mu-il},
 \tag{15}
\]
$P_J$ 投到辅助总自旋 $J$，求和范围 $|a-b|,\ldots,a+b-1$。验证时记 $\boldsymbol A,\boldsymbol B$ 为两个辅助自旋。物理标量和总自旋项与 $\mathbb R$ 交换，剩余物理向量系数在正、反两种乘积中分别是
$-i(\lambda-\mu)(\boldsymbol A-\boldsymbol B)/2\pm i\boldsymbol A\times\boldsymbol B$。
用 $[\boldsymbol A\cdot\boldsymbol B,\boldsymbol A-\boldsymbol B]=2i\boldsymbol A\times\boldsymbol B$，以及向量算子只连相邻或相等的总自旋，便得到上述相邻两投影的相位比。每个因子模为一。

把 (15) 乘过整个区间并取吸收极限，物理输入不含辅助矩阵，故 $\theta_u\theta_v=\theta_v\theta_u$。辅助输入的两个有序嵌入由 $\mathbb R$ 共轭联系。具体地，在坐标 $(\boldsymbol B_{u,l},\theta_u\boldsymbol B_{v,l})$ 中，反序的 $(\theta_v\boldsymbol B_{u,l},\boldsymbol B_{v,l})$ 是对这两个独立矩阵作 $\mathbb R(\cdot)\mathbb R^\dagger$ 的结果。有限个标签作同样的迭代，极限可逐层传递，因为每次有限共轭都是 $L^2$ 等距且层数固定。这证明 (7) 用到的重排。

**时间导数。** 令 $h_x=\boldsymbol S_x\cdot\boldsymbol S_{x+1}$。由 $h_x=\tfrac12\operatorname{Swap}-\tfrac14I$ 和自旋乘法有
\[
 [h_x,U_xU_{x+1}]=(U_x-U_{x+1})/(2\sqrt D).
\]
沿区间求和，$W_{x,N}^\dagger H_{[x,N]}W_{x,N}-H_{[x,N]}$ 等于
\[
 \frac{\boldsymbol\sigma_N\cdot\boldsymbol J-
 W_{x+1,N}^\dagger(\boldsymbol\sigma_x\cdot\boldsymbol J)W_{x+1,N}}{2D}.
\]
这里 $H_{[x,N]}$ 是开区间内键和。辅助输入的有限共轭由此有极限导数
\[
 \boxed{\displaystyle
 \delta B_{u,x}^\alpha
 =i\left[h_{x-1}+\frac{\boldsymbol\sigma_x\cdot\boldsymbol B_{u,x+1}}{2D},
 B_{u,x}^\alpha\right].}
 \tag{16}
\]
右端点的辅助项对纯物理极限对易，外侧物理键 $h_N$ 的贡献由指数尾趋零。对局域物理输入 $Z$，取 $x$ 严格在其支撑左侧并且 $h_{x-1}$ 与 $Z$ 不相交。由上述有限公式可知左端点扰动与 $\theta_u Z$ 对易，理由见下段。

具体地，左端点扰动为 $W_{x+1,N}^\dagger(\boldsymbol\sigma_x\cdot\boldsymbol J)W_{x+1,N}/(2D)$，而 $W_{x,N}^\dagger ZW_{x,N}=W_{x+1,N}^\dagger Z W_{x+1,N}$。二者在有限区间已对易。故 $\delta\theta_u Z=\theta_u\delta Z$，极限的生成元定义域由闭性保证。局域算子是生成元的图范数稠密子空间，亦可直接由嵌套对易子的支撑每次增加至多两站及阶乘范数界得到局域解析向量，然后由群律得到 $\theta_u\alpha_t=\alpha_t\theta_u$。对 (2) 的空间恒等式求 $\delta$，用物理连续性可知 $\delta B_{u,x}-(I-\theta_u)j_{x-1}$ 平移不变。它为零均值，在乘积迹的 $L^2$ 空间中必为零。最后，(16) 第二项等于在 (4) 中仅对首门参数求 $-\tfrac12\partial_\lambda$，保留下一站载体不变。取物理偏迹即得 (3) 的第二式。

## 可提升的精确条件

除去对 (12) 的具体选择，上述论证还给出一个带必要成本的充分条件。保留 $u=(A,A)$、$f$、$\phi$ 和 $A=\lceil\sqrt R\rceil$，令
\[
 P=\sum_W p_W W^{-1},\quad
 \sum_W|p_W|\le C,\quad
 d_R=\frac1R\left\|(I-\theta_u)P\sum_x f_xj_{x-1}\right\|_2^2,\quad
 \eta_R=\sum_W p_W\prod_{v\in W} t_u(v).
\]
和为有限和，可随 $R$ 变。本段系数取实数。由 (7)–(11)，
\[
 \left\langle X,\frac{\mathcal L^2}{z^2+\mathcal L^2}X\right\rangle
 \ge c\,\frac{|\eta_R|^2}{R^3z^2+R\,d_R}.
 \tag{17}
\]
若 $|\eta_R|\gtrsim1$，则 $d_R\gtrsim R^{-1}$，这是令 $z\downarrow0$ 并利用 $\|X\|_2=O(1)$ 的必要条件。若又能使 $d_R\lesssim R^{-1}$，则在题定临界尺度得到量级为一的展宽。现有 (12) 只给 $d_R\lesssim R^{-1/3}$。对 $p_W\ge0,\ \sum p_W=1$，若每个变换都满足 $\chi_b\le\chi_A/4$ 且每个序列满足 $\sum_{v\in W}\chi_b\le C_0\chi_A$，(7) 和 $\log(1-x)\ge-2x$（$0\le x\le1/2$）保证 $\eta_R\ge e^{-4C_0}$。因而可以在多个辅助尺度上分配变换，精确问题是控制余下的物理流范数。

条件 (17) 即使达到最优幂次，也只排除冻结极限。判定原题还需辨认整个极限剖面以及统一的空间常数。
