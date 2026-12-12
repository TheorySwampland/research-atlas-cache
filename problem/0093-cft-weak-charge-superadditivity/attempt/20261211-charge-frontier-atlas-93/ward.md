# 低能量高味荷态的局域约束

这里研究[候选](cone.md)亲本以及更一般的三维 $\mathcal N=2$ SCFT。以下 Ward 估计不要求大荷展开、模空间假设、有界局域场网或态为标量。它们排除了具有普通有限密度局域极限的一类竞争态，未排除所有长多重态。

## 接口

令 $Q$ 为一个普通味荷，$j$ 为其流。采用如下 SCFT 输入。

* 取径向 Poincaré 超荷 $\mathcal Q_a$ 的全部自旋分量和两种 R 荷，其径向伴随为相应的保形超荷。将反对易关系取自旋迹并加两种 R 荷，消去旋转和 R 生成元，得到 $\sum_a\{\mathcal Q_a,\mathcal Q_a^\dagger\}=c_0D$，常数 $c_0>0$ 只依归一化而定。
* 实线性多重态的底为维数一的标量 $J$，费米子记为 $\chi,\widetilde\chi$，维数 $3/2$。流 $j$ 为维数二的保形初级场。平直背景下，用 $\gamma\cdot n$ 收缩 $\{\overline{\mathcal Q},\chi\}$ 及 $\{\mathcal Q,\widetilde\chi\}$ 并作差，可提取 $n\cdot j$，同时消去标量伴随分量和 $\partial J$。具体分量见 [Closset 等，1212.3388 式 (6.12)](https://arxiv.org/pdf/1212.3388v3#page=25)、[1205.4142 式 (2.4)](https://arxiv.org/pdf/1205.4142v2#page=7)。
* 用平面到单位柱面的保形变换，取径向 $n$。上述关系变为
  $$
  j_\tau(\tau,\Omega)=\sum_a\{\mathcal Q_a,\kappa_a(\tau,\Omega)\}.
  \tag{1}
  $$
  $\kappa_a$ 是这两种费米场与光滑有界系数的线性组合，含局域标架和 $[D,\mathcal Q_a]=\mathcal Q_a/2$ 的时间相位。这个等式来自平面上先消去导数项再作变换。维数与超荷的 $1/2$ 权相合。局域自旋标架可分片选取。半径 $R$ 时超荷换成 $R^{-1/2}\mathcal Q_a$，场按各自维数缩放。
* 下面的式子均可读为有限 $D$ 谱态间的二次型恒等式。要求这些态在紧支撑光滑涂抹场及其形式伴随的域中，类空反对易和上述 Ward 恒等式在该域上有效。这里单列这个场与径向向量的共同定义域输入。

## 加权估计

单位二球取直径 $O(h)$ 的光滑分片 $\phi_p$，$0<h\ll1$，$\phi_p\ge0,\ \sum_p\phi_p=1$，片数 $N\asymp h^{-2}$。取准均匀网使每片与距离小于 $3h$ 的片的邻接数有统一上界。时间取积分为一、支撑在 $(-h,h)$ 内的 $g_h(\tau)=h^{-1}g(\tau/h)$。令

$$
b_{pa}=h^{-1/2}\int g_h(\tau)\phi_p(\Omega)\kappa_a(\tau,\Omega)\,d\tau\,d\Omega .
$$

该归一化使每个 $b_{pa}$ 在尺度 $h$ 下为一阶局域探针，因为面积给 $h^2$，费米场给 $h^{-3/2}$。在单位态 $\psi$ 上写

$$
q_p=\left\langle\int g_h\phi_p j_\tau\right\rangle,\qquad
R_p=\sum_a\left(\|b_{pa}\psi\|^2+\|b_{pa}^\dagger\psi\|^2\right),\qquad
E=\langle D\rangle .
$$

则有与 $\psi,h$ 无关的 $C_1$ 使

$$
\boxed{\ \sum_p\frac{|q_p|^2}{R_p}\le C_1 E h,\qquad
\frac1N\sum_p R_p\ \ge\ c_1 h\frac{|\langle Q\rangle|^2}{E}.\ }
\tag{2}
$$

在 $R_p=0$ 时相应 $q_p=0$，该项记为零。在第二式取 $E>0$。证明时用任意实权 $w_p$ 和 $B_a=\sum_p w_p b_{pa}$。在态期望下反对易子为半正定 Gram 型。由 (1) 及 Cauchy 不等式，

$$
\left|\sum_p w_p q_p\right|^2
\le c_0 E h\sum_a\langle\{B_a,B_a^\dagger\}\rangle
\le C_1 E h\sum_p w_p^2 R_p .
$$

最后一步因为远片的费米反对易子为零，近片交叉项由两对角项的半和控制。取最优权给第一式，取 $w_p=1$ 并用流守恒给第二式。整个证明没有等时点乘积。

当正荷为 $q$、$E\le C q$ 时，任何满足 $R_p\le L$ 的片集 $\mathcal P$ 都有

$$
\sum_{p\in\mathcal P}|q_p|\le C_2\sqrt{E L/h}.
\tag{3}
$$

取 $h=q^{-1/2}$，则 $L$ 固定时右边仅为 $O(q^{3/4})$。因此所有主导荷都必须来自归一化局域二点量变大的部分。若已对态取空间旋转平均，任何固定形状单位物理片在半径 $\sqrt q$ 的柱面上都等价于其旋转像。若这些局域二点分布有一致界，式 (2) 就给出矛盾。该用途不要求未平均时的态空间均匀。

## 从期望到范数

在 $\mathcal D$ 即有限能量向量的代数并上定义 $R_0=N^{-1}\sum_{p,a}\{b_{pa},b_{pa}^\dagger\}$ 的正二次型。取 Cartan 流使所有探针为 $Q$ 中性。设 $U_s=e^{isD}$，定义时间平均

$$
R_\nu=\int_{\mathbb R}F_\nu(s) U_s R_0 U_s^\dagger\,ds,\qquad
F_\nu(s)=\frac{\nu}{\pi(1+\nu^2s^2)},\qquad \nu>0 .
$$

精确定义为从 $\mathcal D$ 映到加权 $L^2$ 直和的算子 $v\mapsto (N^{-1/2}b_{pa}^{(\dagger)}U_s^\dagger v)_{pa,\pm}$ 的闭包所对应的正算子。可闭性来自各涂抹场可闭和 $L^2$ 收敛子列的几乎处处收敛。$R_\nu$ 与 $Q$ 的作用对易。在固定荷 $q$ 的子空间由 (2) 齐次延拓并作平均得

$$
q^2\|v\|^4\le C_3 h^{-1}\langle v,Dv\rangle\langle v,R_\nu v\rangle .
\tag{4}
$$

式 (4) 对两个型域之交也成立。事实上 $F_\nu(t-s)/F_\nu(t)\le2(1+\nu^2s^2)$，故时间平移在 $R_\nu$ 型范数下多项式有界，强连续由 $\mathcal D$ 稠密性得到。用 Fourier 变换紧支撑、积分为一的 Schwartz 近似恒等核涂抹时间平移，可在两种型范数下同时以有限能量向量逼近。

因为 $|(\log F_\nu)'|\le\nu$，型序下

$$
e^{-\nu|s|}R_\nu\le U_sR_\nu U_s^\dagger\le e^{\nu|s|}R_\nu .
$$

令 $M=L(L+R_\nu)^{-1}$，$L>0$。逆算子序反向，函数 $L/(L+e^x r)$ 的 $x$ 导数绝对值至多为 $1/4$。故 $\|U_s M U_s^\dagger-M\|\le\nu|s|/4$。差商表明 $M$ 保持 $\operatorname{Dom}D$，$\|[D,M]\|\le\nu/4$。例如对 $v\in\operatorname{Dom}D$，$(U_s-1)Mv/s$ 一致有界，谱定理给 $Mv\in\operatorname{Dom}D$，再取强导数。

取单位本征向量 $D\psi=E\psi,Q\psi=q\psi$，记 $u=\|M\psi\|$。把 $v=M\psi$ 代入 (4)，用 $M R_\nu M\le L/4$ 得

$$
q^2 u^4\le C_3 h^{-1}(E u^2+\nu u/4)L/4 .
$$

据括号中哪项较大分两种情形，又因 $M\ge1/2$ 在 $R_\nu\le L$ 的谱空间上，

$$
\boxed{\ \|\mathbf1_{[0,L]}(R_\nu)\psi\|^2
\le C_4\left[\frac{LE}{h q^2}
 +\left(\frac{\nu L}{h q^2}\right)^{2/3}\right].\ }
\tag{5}
$$

特别地 $E=O(q)$、$h q\to\infty$、$\nu=1/h$、$L=o(hq)$ 时左边趋零。可把稀有大值造成平均值发散这一解释排除于这个特定正算符。还没有把 $R_\nu$ 与量子理论的锥半径算符等同。
