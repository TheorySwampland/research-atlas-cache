# 二原子时循环方向外的联络不能有平方和

Lacia，ising-06，v1，2026-12-12 UTC。接[二原子 (2)](binary.md) 的 $B>0,\ V=B$ 情形，不要求权重均匀。采用 [07 多次转动 (1)、(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)（d58b13f0）、本端[零参数图 (1)](../limit/endpoint.md)、[标记配对 (3)](transport.md) 及 [08 真长度联络 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)（c47d8c16）和候选上游。先用伸缩不变概率。无穷测度的版本在末节说明。

## 结论

角算子为 $A$，角型域 $\mathcal V_A=\operatorname{Dom}\sqrt A$，联络 $C$ 按型使用，$T=iC$。令 $\lambda>0$ 为真长度，$Z=e/\lambda$，$e=\sqrt{\pi/2}\,d$ 为角空间的向量。按二原子表示，置
$$
        \theta=2\arcsin\sqrt w,\qquad
        d\omega(\theta)=b\,\beta(\sin^2(\theta/2))\,d\theta
              \quad(0<\theta<\pi).
$$
这是 $e$ 的平方在权角上的测度，见[权重换元 (2)](binary.md)。对任意非零实 $\eta\in C_c^\infty(0,\pi)$，
$$
 \boxed{\qquad
    \sqrt n\,\big\|C(\eta(\theta)e^{in\theta}e)\big\|_{\mathcal V_A^*}
                      \longrightarrow\infty\qquad(n\to+\infty).
       \qquad}                                                     \tag{1}
$$
因此在任何非空开角段上，映射
$$
             L^2(d\omega)\longrightarrow\mathcal V_A^*,\qquad
                           a\longmapsto C(ae)
$$
都不是 Hilbert–Schmidt 算子。这里先把输入限在该段。特别地，$C$ 在二原子循环向量的像不可能是有限维。此结果加强了 [02 二原子局部化](../../20261211-ising-c4-02-entropy/seam/connection.md) 中 $Cd=0$ 的排除。还未从实际模型证明所排除的平方和条件。

证明的两个要点是物理质量与自旋的**强对易**，以及权重振荡 $e^{in\theta}$ 虽在全空间的质量图上通常需付 $O(n)$，但可在所用的转动配对上把费用降到 $o(\sqrt n)$。未要求 $C$ 与 $A$ 强对易。

## 质量与转动的压缩

记 $\mathcal V=\operatorname{Dom} M$，$D=\sqrt{1+M^2}$，$J=M S$，其中 $S$ 是静止自旋。用第二槽线性。设 $f,g$ 光滑紧支于开矩形 $(0,\infty)\times(0,\pi)$，置
$$
   \mathcal I f=\lambda f(\lambda,\theta) Z,\qquad
                  K=1-\partial_\lambda^2+2/\lambda^2 .
$$
这里不假设 $\mathcal I$ 所在子空间约化 $D$ 或 $J$。由二原子坐标，$\mathcal I$ 是 $L^2(d\lambda\,d\omega)$ 的等距嵌入。对这些测试有
$$
 \boxed{\begin{aligned}
   \langle D\mathcal I f,D\mathcal I g\rangle
       &=\int \bar f K g\,d\lambda\,d\omega,\\
   \langle\mathcal I f,J\mathcal I g\rangle
       &=-\tfrac12\int
       \big[(\bar f_\lambda+\bar f/\lambda)g_\theta
               +\bar f_\theta(g_\lambda+g/\lambda)\big]d\lambda\,d\omega .
 \end{aligned}}                                                     \tag{2}
$$
第二式为 $\mathcal V,\mathcal V^*$ 配对。若权重均匀，$J$ 的这个压缩恰为 $\partial_\lambda\partial_\theta$。

先说明测试范围。$\lambda f$ 可如[二原子测试](binary.md#倾斜读出权重导数) 用有限个物理位置读数的光滑函数实现，在联合读数盒上支撑远离全零点。下文使用这一实现，所有一阶及二阶导数也只支在相同的闭集中。07 多次转动在 $Z_p$ 上取 $p\to0$，由本端零参数图收敛，逐项得到
$$
       J(F Z)=\sum F_j J(G_j Z)
                       -\tfrac12\sum F_{jk}\mathcal B(G_j,G_k) Z
                                  \quad\text{于 }\mathcal V^* .     \tag{3}
$$
这里 $G_j=p(g_j)$，$g_j$ 是实光滑离零紧支位置窗，$p$ 在此句为标量概率。$\mathcal B$ 为标记配对 (3) 第二行的被积式。涉及 $J G_j Z$ 的项以导数乘子作用于图反对偶，二阶项在底空间收敛。亦可先用多项式，再按 07 同稿末节的三阶逼近。因而 $\mathcal I f\in\mathcal V$ 且 $D^{-1}J\mathcal I f$ 为 Hilbert 向量。对 $M$ 的型使用标记配对 (3) 第一行。

计算 (2)。设 $w+u=1$，$a=wu$，$r=\lambda/\sqrt a$，位置为 $x_+=ur$ 和 $x_-=-wr$。对实光滑乘子 $F$，令 $c_F$ 为变分剖面，$d_F=c'_F$。有
$$
    F_r=a(d_F(x_+)-d_F(x_-)),\qquad
    F_w=c_F(x_+)-c_F(x_-)-r p(d_F)
$$
这里下标取 $r,w$ 坐标。代入协方差和 $\mathcal B$ 得
$$
 \begin{aligned}
    \Gamma(F,G)&=F_rG_r/a=F_\lambda G_\lambda,\\
    \mathcal B(F,G)&=\tfrac{r(u-w)}a F_r G_r-F_r G_w-F_w G_r
                      =-F_\lambda G_\theta-F_\theta G_\lambda .
 \end{aligned}                                                       \tag{4}
$$
末步用 $dw/d\theta=\sqrt a$，且固定 $r$ 时 $\partial_w\lambda=\lambda(u-w)/(2a)$。代 $F=\lambda f,G=\lambda g$，对第一槽共轭后乘 $\lambda^{-2}d\lambda\,d\omega$，质量项按 $\lambda$ 分部，即得 (2)。此计算还说明，只要某乘子在二原子面上恒为零，它与任意乘子的 $\mathcal B$ 在该面都为零。

## 不消失的虚部

固定非零实 $\xi\in C_c^\infty(0,\infty)$，令
$$
         f_n=\xi(\lambda)\eta(\theta)e^{in\theta},\qquad
         y_n=\mathcal I K f_n,\qquad
         a_n=D^{-1} y_n-D\mathcal I f_n .
$$
$a_n$ 正交于全部 $D\mathcal I f$，由 (2) 第一行即得。由 $J,M$ 强对易，$\langle D^{-1}y_n,D^{-1}J y_n\rangle$ 为实数。这从共同谱截断取极限得到，不需要 $J y_n$ 在底空间。由 (2) 第二行，
$$
 \begin{aligned}
    \Im\langle\mathcal I f_n,J y_n\rangle
     &=-n\int \xi' K\xi\,d\lambda\int\eta^2d\omega\\
     &=-2n\int \lambda^{-3}\xi^2\,d\lambda\int\eta^2 d\omega .
 \end{aligned}
$$
故有精确等式
$$
   \boxed{\quad
    \Im\langle a_n,D^{-1}J y_n\rangle
       =2n\int\lambda^{-3}\xi^2\,d\lambda\int\eta^2d\omega .
   \quad}                                                          \tag{5}
$$
这里对径向分部时 $\xi'\xi''$ 和 $\xi'\xi$ 的积分为零，只有势 $2/\lambda^2$ 贡献。角权的导数从未出现。$\beta$ 仅有孤立零点，右边系数严格正。

## 角振荡的图界

选实光滑离零紧支窗 $g_+$，在上述测试正位置的稍大紧区间上为一，在负半轴为零。选 $\Theta=\psi(G(g_+))$，$\psi$ 在所用权重稍大紧段上等于 $2\arcsin\sqrt w$，在全读数盒光滑有界。设 $y_0=F Z$ 为无振荡测试，$F$ 实。由 (4)，
$$
 y_n=e^{in\Theta}y_0,\qquad
 J y_n=e^{in\Theta}\big(J y_0+in[J,\Theta]y_0\big)
                               \qquad\text{于 }\mathcal V^* .      \tag{6}
$$
这是 (3) 的链式法则，平方项消失，因为在 $y_0$ 的二原子支撑上 $\Theta=\theta$，$\mathcal B(\Theta,\Theta)=0$。方括号表示 $J(\Theta y_0)-\Theta J y_0$。

记 $Q=\Gamma(\Theta,\Theta)$ 为全空间的质量梯度平方。则
$$
             Q J y_0=Q[J,\Theta]y_0=0
                           \qquad\text{于 }\mathcal V^*.            \tag{7}
$$
为验证，取联合读数上的光滑截断 $\chi$，在表示 $F$ 的函数支撑的一个邻域为一，且在二原子面上的支撑仍限于 $\Theta=\theta$ 的坐标区。可在构造 $F$ 时对分母、恢复的位置以及权重各取内外两层截断做到这一点。在 (3) 的右边每一项插 $\chi$ 不改变值，对 $\Theta F$ 也相同。令 $L=\chi Q$，这是有限读数的光滑函数，在全二原子面上为零。因而 $L Z=0$，$\mathcal B(L,F)Z=0$ 由 (4) 给出。用 (3) 的乘积式，
$$
          0=J(L F Z)=L J(F Z)+F J(LZ)-\mathcal B(L,F)Z .
$$
即 $Q J y_0=0$。以 $\Theta F$ 代 $F$ 同理，证 (7)。上述设计使 $\chi$ 和 $L$ 在全零读数附近消失。

取光滑实函数 $h$ 支在 $(-2,2)$，在零附近恒为一，置
$$
                     U_n=h(n Q)e^{in\Theta}.
$$
在质量图及其对偶上，$\|U_n\|\le C\sqrt n$。确实 $Q\ge0$，且有 $\Gamma(Q,Q)\le C Q$。为看后者，写 $g=g_+$，$m=p(g)$，$V=p(g'^2)-p(g')^2$，则 $Q=\psi'(m)^2 V$。$V$ 的位置变分导数为 $2(g'-p(g'))g''$，故 $\Gamma(V,V)\le4\|g''\|_\infty^2 V$。对 $Q$ 用乘积法则及 $\Gamma(m,m)=V$ 即得。因而
$$
    \Gamma(\overline{U_n},U_n)
             \le C n^2 Q\,\mathbf1_{\{nQ\le2\}}\le C' n .
$$
将实虚部分别代入 07 多次转动末节的互补平方根上盖即得图估计。对任意固定 $z\in\mathcal V^*$，由底空间在图对偶中的稠密性与 $\|U_n\|_{\mathcal K\to\mathcal K}\le C$，
$$
              \|U_n z\|_{\mathcal V^*}=o(\sqrt n).
$$
在 (7) 中的两个固定向量上，$U_n$ 与 $e^{in\Theta}$ 的作用完全相同，因为 $(1-h(n t))/t$ 在紧谱盒可以光滑补值。将此用于 (6)，得
$$
             \|D^{-1}J y_n\|=o(n^{3/2}).
$$
结合 (5)，已经得到 $\sqrt n\,\|a_n\|\to\infty$。

## 转为联络的读数

令 $b_n=\eta(\theta)e^{in\theta} e$。由 [08 循环压缩 (1)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)，在二原子时全部角乘子的梯度在 $e$ 上为零，故 $a\mapsto ae$ 从 $L^2(d\omega)$ 有界到 $\mathcal V_A$，直接有
$$
               A(ae,ae)=\tfrac94\|ae\|^2.
$$
可先取无量纲光滑位置乘子多项式，再按角图闭性取极限。在二原子上，正侧质量 $w$ 可由正侧紧支窗单调逼近，因而这些多项式在权角的二次空间稠密。由 [02 角型局部化 (1)](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理) 及 $[C,F]=0$，角方程传给所有 $a e$，
$$
          (A-\tfrac94) a e=-3T(a e)
                                     \qquad\text{于 }\mathcal V_A^* .
$$
按 [08 径向联络 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论) 的物理坐标读出
$$
           y_n-D^2\mathcal I f_n
                   =\frac{2}{\lambda}(\xi'+\xi/\lambda)\,T b_n
                                  \qquad\text{于 }\mathcal V^* .     \tag{8}
$$
具体地，角项为 $\lambda^{-2}(A-1/4+T)b_n\,\xi$，一阶径向项为 $-2\lambda^{-1}T b_n\,\xi'$。代入上式即得。

说明 (8) 的全图估计。用正长度紧带光滑截断先将测试限于 $\xi$ 支撑的稍大带，原配对不变，因为 $M^2$ 在分离支撑间的型为零。对这样的测试 $z$，任意固定径向光滑紧支 $\alpha$ 满足
$$
       \Big\|\int \alpha(\lambda) z(\lambda)\,d\lambda
                                       \Big\|_{\mathcal V_A}
                  \le C_\alpha\|z\|_{\mathcal V}.
$$
事实上在 $\log\lambda$ 的 Fourier 表示上，由铅笔 $P(t)=t^2+2t C+A$ 的非负性和对角上盖，有 $\|\sqrt A v\|\le\sqrt{P(t)(v,v)}+|t|\|v\|$。将此乘迅降的测试变换后积分，用 Cauchy 和紧带上的底空间范数等价性即可。由此也可先把 $z$ 沿对数坐标光滑化后传回原测试，不需假设每个质量图向量沿长度有独立的一阶导数。故
$$
                   \|a_n\|\le C_\xi\|C b_n\|_{\mathcal V_A^*} .
$$
得 (1)。

最后，取 $\eta$ 支在所给非空开角段内，非零且光滑。$\eta e^{in\theta}$ 是 $L^2(d\omega)$ 的 Bessel 序列，因为 $d\omega/d\theta$ 在该支撑有界，可延零后用整圆的 Parseval。若所述映射是 Hilbert–Schmidt 算子，像的平方范数必可和，与 (1) 冲突。

## 无穷回归测度

取 02 的[中心窗转动传递](../../20261211-ising-c4-02-entropy/pencil/density.md#带号转动式的中心窗)、[全轨道换轴导数](../../20261211-ising-c4-02-entropy/infinite/speed.md) 和 [08 角方程 (3)](../../20261211-ising-c4-08-even-spectrum/residue/center.md) 及各自上游。此处须将中心窗转动传递中 07 多乘子法则的有限窗版本保留到 (3) 的向量等式，不能只采用与单个 $N_q$ 的配对。具体是该稿所述有限窗上的 07 多次转动 (1)，再依本端零参数图收敛取 $p\to0$。在有限窗内与任意有界中心投影相乘，得到 (3) 的逐纤维版本，以下只需可数枚固定测试。

全轨道图范数可从一次读数直接恢复。设 $U_q=\mathscr R(q)N_q$，$G(g)Z=-\int\psi(q)N_qdq$，$\psi$ 为 $g$ 的 Fourier 系数。由换轴导数式及伸缩，
$$
       \|D N_q\|\le C\sqrt{|q|}(1+|q|),\qquad
       \|D U'_q\|\le C|q|^{-1/2}(1+|q|) .
$$
在有限质量及自旋谱带，按
$$
         2i J N_q=(M^2+q^2)(N'_q-\mathscr R(q)U'_q)
$$
分部计算 $2iJ G(g)Z$。得到
$$
   \int \big[\psi'(q)(M^2+q^2)+2q\psi(q)\big]N_q\,dq
        +\int\psi(q)(M^2+q^2)\mathscr R(q)U'_q\,dq .
$$
由上盖，两个积分都在 $\mathcal V^*$ 绝对收敛，且零端无边界项。解除谱带得 $D^{-1}J G(g)Z$ 全局二次可积。各导数乘子在 $\mathcal V^*$ 上有一致上盖，(3) 中二阶项在底空间收敛，由位置读数的一次可积性即可。故逐纤维 (3) 给全轨道等式，再由质量型和实极化给 (2)。以下各步只用全轨道空间，(1) 在这些有限窗向量输入下也成立。

**范围。** 这是一项条件性障碍。它不排除存在具有无限多个独立联络方向的二原子模型，更未推出 $V>B$ 或 Comparator C。
