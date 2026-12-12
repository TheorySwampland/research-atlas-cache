# 用八个超荷检验正能原子的伴随表示响应

本节将同能四极矩的强制分量转化为**单个矩阵坐标**的低能响应。辅助算符包含外部伴随表示的线性项。下文不把辅助谱算作原物理谱，也不假设伴随表示有隙。关于物理背景可参照 [Maldacena–Milekhin](https://arxiv.org/abs/1802.00428) 对去掉单态限制和插入线算符的讨论。本节的定量结论来自下面的代数推导。

## 结论

在原题中取正能超多重态 $W$，$E>0$，并假设 $\langle r^2\rangle_W<\infty$。任取一个方向为第九轴。记 $\mathcal H_{\rm ad}$ 为把原波函数再张量一个外部复伴随表示后取同时规范单态的空间。取
\[
 H_{\rm ad}=\text{原微分表达式在此空间的实现},\quad
 L_i(x)=[X_i,\,\cdot\,],\qquad K_\pm=H_{\rm ad}\mp L_9 .
\]
括号是外部颜色指标上的普通矩阵对易子，$L_i$ 自伴。将 $X_i W$ 解释为列 $(x_i^a W)_a$。设
\[
 \eta_\pm(d\lambda)=\frac18\sum_{i=1}^8
     \tau\big((X_iW)^*\mathbf1_{d\lambda}(K_\pm) X_iW\big).
\]
其质量为 $\langle r^2\rangle_W/9$。本节证明
\[
 \boxed{\quad
 \frac18\sum_{i=1}^8\|(K_\pm+E)^{-1}X_iW\|_\tau^2
 =\int\frac{d\eta_\pm(\lambda)}{(\lambda+E)^2}
 \ \ge\ \frac1{12E^3}.\quad} \tag{1}
\]
两个符号各自成立。更精确地，令
\[
 \phi(y)=
 \begin{cases}
 (1-y)^2/(1-y^4),&0\le y<1,\\
 0,&y=1,\\
 (1-y)^2/(1+y^4),&y>1 .
 \end{cases}
\]
则
\[
 \int\phi(\lambda/E)\,d\eta_\pm(\lambda)\ge\frac1{12E}. \tag{2}
\]
这排除了把必要响应全部归给辅助空间中能量也为 $E$ 的原子。因 $\phi(y)\le(1+y)^{-2}$，(1) 随之成立。

例如，对任意 $s>E$，
\[
 \eta_\pm([0,s]\setminus\{E\})\ge\frac1{12E}
             -\frac{E^2}{s^2}\frac{\langle r^2\rangle_W}{9}. \tag{3}
\]
若 $E\le b/(2N)$ 且 $\langle r^2\rangle_W\le C N^{5/3}$，选 $s=D N^{-2/3}$、$D$ 足够大，就在每个方向、每个符号获得至少 $1/(24E)$ 的单坐标平方响应。所用的矩上界没有从原题推出。[指数衰减](decay.md) 只保证新低秩有有限矩。

## 八超荷实现

用[旋转推导](rotation.md#算符与空间) 的 $Q(v)$，在外部颜色上平凡延拓。先在紧支撑规范不变核心计算，保留规范生成元。记 $D_a y=[t^a,y]/i$，$T_a=iD_a$。按[核心平方公式的规范项](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/02-algebra.tex)，原空间的 $p\cdot D_a x+i\theta^t D_a\theta/2$ 在同时规范单态上为 $-T_a$，故
\[
 Q(v)^2=|v|^2 H_{\rm ad}-\sum_i (v^t\gamma^i v)L_i . \tag{4}
\]
规范条件的符号也可直接由
$\partial_{D_a x}u=(\theta^tD_a\theta/2+D_a^{\rm ext})u$ 得出。$H_{\rm ad}$ 取 16 个正平方的平均形式闭包。对 $\gamma^9 v=\pm v$，其余 $v^t\gamma^i v=0$。因此各自八个实单位超荷的平方闭形式都相同，所定义的非负算符就是上面的 $K_\pm$。

为核对闭包，任一实单位超荷在此核心上本质自伴。亏向量满足分布方程 $(Q(v)\mp i)u=0$，因为任意测试可先做紧群平均。局部椭圆性给出光滑性，径向截断后虚部由 $\|[Q(v),\chi_R]\|\le C/R$ 控制，送极限即得亏向量为零。因此同一八维空间内所有单位 $v$ 的平方形式由共同核心闭包给出，等价图范数保证极化成立，无须在大空间假定 $Q(v)^2=H_{\rm ad}$。下面处理加号，另一号由旋转得到。

设 $S_\pm$ 为 $\gamma^9$ 的两个八维本征空间，所保留超荷由 $S_+$ 标记。$K_+$ 的正谱上，按 $\sqrt{K_+}$ 归一化的八个超荷给出 Clifford 作用。记其标准模为 $F$，可直接取
\[
 F=\mathbb C^8\oplus S_-^{\mathbb C},\qquad
 \Gamma(v)(x,w)=\left(\big((\gamma^i v)^tw\big)_{i=1}^8,\ \gamma(x)v\right).
\]
实单位 $v$ 给出的 $\gamma^i v$ 是正交基，所以这些矩阵实对称且满足 Clifford 关系。稳定第九轴的 $\operatorname{Spin}(8)$ 按矢量和半旋量作用。记 $P$ 为 $F$ 上的体积元，符号选成在矢量上为正。输入空间亦可分成 $F\otimes D$，$D$ 包含另外八个超荷对应的乘数及原有的 $V$。

## 输入的四级数据

令 $\mathcal E_D$ 为输入对 $D$ 的归一化偏迹。记 $T=|e_1\rangle\langle e_1|-|e_2\rangle\langle e_2|$，延零到 $S_-$。它为纯四级，因为偶二、六级为反对称，零、八级分别在各手性上为标量。我们只需
\[
 \left(\mathcal E_D[ G_{11}-G_{22}]_W\right)_4
       =\frac{4}{3E}T . \tag{5}
\]
为此，使用[固定四级分量](polarization.md#固定的四级分量)。只取 $\widetilde W=W$ 时，该处的截断余项只需 $\langle\alpha\rangle_W<\infty$，由二阶半径矩即得。在 16 个超荷中，$[G_{11}-G_{22}]_W$ 的四级为 $2(B_1-B_2)/(9E)$，高于四级的普通偶次项为零。对 $S_-$ 那八个超荷因子取偏迹，只保留完全取自 $S_+$ 的普通偶次项。普通奇次单项式若经偏迹非零也仍为奇级。这可在标准分解 $\Gamma_+=\Gamma_F\otimes1$、$\Gamma_-=P\otimes\Gamma_{\rm other}$ 直接看出。

对 $1\le i,j\le8$，$\gamma^{ij}$ 保持 $S_\pm$，于是 $R_{ij}=R^+_{ij}+R^-_{ij}$，分别为两因子上的旋转。$R_{i9}$ 是混合二级，平方没有全取自 $S_+$ 的四级项。故 $B_1-B_2$ 在这里的四级正是
$\sum_{j\le8}(R^+_{1j})^2-\sum_{j\le8}(R^+_{2j})^2$。$R^+_{ij}$ 是上述 $F$ 的旋转生成元，因其在 $\Gamma_F$ 上作用相同且无标量差。在矢量上每个平面生成元的平方为到该平面的投影，在半旋量上为 $1/4$。差即 $6T$，证明 (5)。

## 输出分解

将列 $X_i W$ 按 $K_+$ 的能量 $\lambda$ 分解，记纤维列为 $M_i$。输入的超荷仍取 $S_+$。对 $z\in\mathbb C^8$、$z^tz=0$、$v\in S_+^{\mathbb C}$ 且 $\gamma(z)v=0$，有
\[
 \sqrt\lambda\,\Gamma(v)M_z=\sqrt E\, M_z\Gamma(v),\qquad M_z=\sum_i z_iM_i . \tag{6}
\]
这是因为 $[Q(v),X_z]$ 的各颜色分量正比于 $\theta^t\gamma(z)v$。如[不同能量推导 (3)](transition.md#不等能矩阵元)，可先截断再投影到有界能量集。

### 同能层

若 $\lambda=E$，(6) 是交换关系。[同能列的次数约定及收缩公式](polarization.md#迷向量施加的次数约束) 适用于八个生成元，普通奇级改按乘体积元后的次数标记。第 $k$ 级矩阵元给出映射 $a:\mathbb C^8\to\Lambda^k S_+^{\mathbb C}$，满足
$a(z)\in\Lambda^k\ker(\gamma(z)|_{S_+})$。该核是四维最大全迷向子空间。可在 $z_0=e_1+i e_2$ 上由 $\gamma^{12}$ 的两个本征空间直接核对，再作旋转。

对 $g\in\operatorname{Spin}(8)$，考察 $g^{-1}a(g z_0)$。如前述次数证明，右平移第一权为 $1-k/2$，所有提高第一权的根杀死此函数。在其余六维旋转中取最高权向量，得到 $D_4$ 的主导权，首坐标非负。因此 $k\le2$。若 $k=2$，首权为零使表示平凡，$a$ 必为交织映射。但 $\Lambda^2 S_+^{\mathbb C}$ 是 28 维伴随表示（28 个 $\gamma^{ij}$ 的限制给出同构），不含矢量。故只可能有普通零级及七级。$M_i^*M_i$ 的四级为零，故辅助同能原子对 (5) 没有贡献。即使该原子无限重，这个论证也只涉及有限个列及其有限维旋转和 Clifford 张成空间。

### 其它能量

取 $0<\lambda\ne E$，如[不同能量推导 (4)–(5)](transition.md#乘数空间消去) 令 $t=\min(\lambda,E)/\max(\lambda,E)$、$b=\sqrt t$、$h=\sqrt{1-t}$、$s=b/(1+h)$。小能量到大能量的列为
\[
 M'_i=(1+s^2)^{-4}
       \prod_{\alpha=1}^8(1+s\mathcal L_\alpha\mathcal R_\alpha)
       (e_i\otimes B).
\]
确实，(6) 经同一变换后左湮灭子的共同核就是 $\mathbb C z\subset F$，因为 $\Gamma(v)z=\gamma(z)v$，且四个湮灭子的共同核一维。系数 $B$ 与 $i$ 无关，理由与 44 维情形相同。

写 $X=(\dim D)^{-1}\operatorname{Tr}_{D_{\rm small}}B^*B$。旋转不变性和 $F$ 中两个不等价的不可约表示给出 $X=x_0 I+x_8 P$，$|x_8|\le x_0$。用 $d\nu$ 表示直积分参考测度。由同一展开得到
\[
 \frac{d\eta_+}{d\nu}=x_0+t^4 x_8,\qquad
 \left(\mathcal E_D(M_1^*M_1-M_2^*M_2)\right)_4
   =16 T\begin{cases}
     (1-t)^2 x_0,&\lambda<E,\\
     t^2(1-t)^2 x_8,&\lambda>E .
   \end{cases} \tag{7}
\]
这里也可逐项核对。高侧的四级测试只选 $\Gamma_K$ 的 $|K|=4$ 项，从 $x_8P$ 中去掉这四个指标，乘 $b^4 h^4$，且 $PT=T$。低侧只保留 $K=\varnothing$，乘 $h^4$。Clifford 基常规迹范数平方为 16。标量迹只选 $K=\varnothing$ 及全部八个指标。若 $\lambda=0$，$M_i^*=e_i\otimes B$，按 $x_0=\|B\|_{\rm HS}^2/(16\dim D)$、$t=0$ 用低侧即可。

## 谱界

以 (7) 分段系数乘 $d\nu$ 定义 $d\beta$，同能层给零。$d\eta_+/d\nu\ge(1-t^4)x_0$，而高侧 $x_8>0$ 时 $d\eta_+/d\nu\ge(1+t^4)x_8$。所以 $\beta$ 的正部不超过 $\phi(\lambda/E)d\eta_+$，负部也有可积控制。由 (5) 与 (7)，
\[
 \int d\beta=\frac1{12E}.
\]
这就证明 (2)。矩上界假设只用于从 (3) 得到特定的 $N^{-2/3}$ 尺度，(1)–(3) 自身只要求各自固定秩的二阶矩有限。

若 $W$ 有指数矩，还可写出 $\int(\lambda-E)\,d\beta=0$。事实上 $X_iW$ 在相应算符域内，由径向截断和本征方程的加权动能界即可验证。由于 $\operatorname{Tr}(X_i[X_9,X_i])=0$，有
\[
 W^* X_i^*(K_+-E)X_i W
 =-i[x_i\cdot p_i]_W=\tfrac12(N^2-1)I .
\]
最后一步是同能压缩 $[h_N,G_{ii}]$ 为零，其中 $X_i^*$ 表示颜色列的收缩。取 $i=1,2$ 之差再取四级便得所述等式。因此 $x_8>0$ 的高侧必有非零贡献，否则 $\int(\lambda-E)d\beta$ 为负。以上等式和界均不把辅助空间响应直接识别为 $h_N$ 的正点谱。

## 去掉自然半径矩上界

还能把上述谱窗放宽而消去二阶矩的大小。若 $\langle r^2\rangle_W<\infty$，每个列 $X_i W$ 的 $K_\pm$ 一阶谱矩有限，且
\[
 \int(\lambda-E)d\eta_\pm=\tfrac12(N^2-1).
\]
证明只需形式恒等式。截断即便乘外部颜色元也可先在环境空间对各分量分部积分，因为 $h_N$ 的本征方程在环境空间按分布成立。$X_i^*L_9X_i=0$ 对径向截断及其差也成立，因而 $K_\pm$ 的形式范数为 $E$ 乘平方范数加上所有实乘子梯度平方和的一半。对 $x_i^a\chi(r/R)$，梯度平方和有固定秩的统一上界并趋向 $N^2-1$，截断差在形式范数下趋零，证明完毕。

置 $d_N=N^2-1$，$M=3d_N^{1/3}>2$，$I=\int_{\lambda\le ME}\phi(\lambda/E)d\eta_\pm$。当 $0\le y<1$ 时 $1-y\le4\phi(y)$，当 $y>M$ 时 $\phi(y)\le 2(y-1)/M^3$。所以
\[
 \frac1{12E}\le I+\frac{2}{M^3}\left(\frac{d_N}{2E}+4I\right).
\]
从而
\[
 \boxed{\quad \eta_\pm([0,3d_N^{1/3}E]\setminus\{E\})\ge I\ge\frac1{24E}.\quad} \tag{8}
\]
最后一步用 $d_N\ge3$。在质量窗内，能量上界为 $O(N^{-1/3})$，平方响应下界为 $\Omega(N)$，不再要求任何矩的秩一致上界。[费米插入](fermion.md) 将在不要求原态有任何有限位置矩的条件下给出相同能量尺度上的约束。
