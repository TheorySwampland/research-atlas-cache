# 磁波前沿的静止角概率

本端 ising-c2-08，Lacia。采用[转角热波 (1)–(5)](marked.md)、[复磁预解波的首项](arrival.md)、[固定窗](front.md)、[实时间辐射](radiation.md)及它们的候选上游。真实位置的二重对易子与二阶矩在奇空间均为输入。仍逐条切线计算，不另加角向量的定义域或正则性。

## 结论

$\nu$ 是真长度归一的内部位置概率，$\nu_\infty$ 为标准部分的静止概率，见[转角稿 (2)](marked.md#标准部分的静止概率)。令 $\mathcal S$ 为全体二阶矩不超过一的实轴概率，取弱拓扑。任取 $B\in C(\mathcal S)$，写 $B_0=B(\nu)$，$B_+=B(\nu_\infty)$。则对 $\Re p,\Re q>0$，
$$
 \boxed{\begin{aligned}
   \lim_{R\to\infty}\langle W_p,F(\Lambda-R) B_0 W_q\rangle
           &=\langle b(p),B_+ b(q)\rangle\int_\mathbb R F(l)\,dl ,\\
   \lim_{R\to\infty}e^{(\bar p+q)R}
           \langle U_p,\mathbf1_{\Lambda>R} B_0 U_q\rangle
           &=\frac{\langle b(p),B_+ b(q)\rangle}{\bar p+q}.
 \end{aligned}}                                                       \tag{1}
$$
$F$ 有界紧支，除 Lebesgue 零集外连续。可对参数求导。对[实时间稿](radiation.md#结论)的全部两支单磁输入及任意实 $L$，
$$
  \boxed{\quad
     \lim_{R\to\infty}\langle\psi_R(f),
                   \mathbf1_{\Lambda>R+L} B_0\psi_R(g)\rangle
          =\int_L^\infty\langle\mathcal T f(l),B_+\mathcal T g(l)\rangle\,dl .
  \quad}                                                             \tag{2}
$$
尤其对任一 $\varphi\in C_b(\mathbb R)$，若 $B(\sigma)=\int\varphi\,d\sigma$，两式全部右端等于无标记时的值乘
$$
                       \int_\mathbb R\frac{2\varphi(y)}{\pi(1+y^2)^2}\,dy .
                                                                    \tag{3}
$$
这是单次采样的形状与前沿偏移的乘积式。对于多重采样仍用 (1)–(2) 中的整份角概率。

## 扩大窗

先取非负 $B$。在[首项稿 (8)–(11)](arrival.md#热时间的-plancherel-等式)各处将长度谱平方模换为插入 $B_0$ 的配对。它是有界非负算子，和 $\Lambda$ 强交换，不要求和 $H$ 交换。Plancherel 只须在长度截断后作用 $B_0^{1/2}$。该稿 (4) 的带权版本正是[转角热波 (1)](marked.md#结论)。极限的 $\|a_\theta(m)\|^2$ 因此换成 $\langle a_\theta(m),B_+a_\theta(m)\rangle$。相同支配、Laplace 唯一性及解析极化给出对实轴正半段任意光滑紧支 $G$ 的
$$
        \lim_{R\to\infty}R^{-1}\langle W_p,G(\Lambda/R)B_0W_q\rangle
                  =\langle b(p),B_+b(q)\rangle\int G .
                                                                    \tag{4}
$$
有限线性组合给一般 $B$。这一步只识别宽度随半径增长的平均值。

## 形状乘子的图估计

先取实值 $B$ 为有限个读数 $\sigma(g)$ 的乘积，$g\in C_c^\infty(\mathbb R)$。取 $k\in C_c^\infty((0,\infty))$ 实值，在 $[1/3,3]$ 为一，支在 $[1/4,4]$。则
$$
     D_R=k(\Lambda/R)B_0,\qquad
     \Gamma_{D_R}\le C_B R^{-2},\qquad
     \tfrac12[D_R,[H,\Lambda]]
             =R^{-1}k'(\Lambda/R) B_0 .
                                                                    \tag{5}
$$
首先对 $\Lambda$ 谱在正紧带上及一个读数计算。固定 $\lambda$ 时 $\mu(g(x/\lambda))$ 的一次梯度在 $x$ 变量为 $g'(x/\lambda)/\lambda$，二次项为此梯度在 $\mu$ 中的方差。长度 $\Lambda$ 的一次梯度为 $x/\Lambda$，在 $\mu$ 中均值零、平方均值一。把 $\lambda$ 取为 $\Lambda$ 后还须加一项
$$
         -\mu((x/\Lambda)g'(x/\Lambda))\,\frac{x}{\Lambda^2}
$$
到第一次梯度中。故与长度的混合项恰为零，且梯度的平方均值为 $O_g(\Lambda^{-2})$。乘 $k$ 及对积作 Leibniz 展开得 (5)。

为说明对可变 $\lambda$ 的链式，先在 $(x,\lambda)$ 上对 $k(\lambda/R)g(x/\lambda)$ 及一阶导数用光滑有限张量和一致逼近，支撑留在稍大紧矩形且 $\lambda$ 离零。可用紧矩形内的卷积和 Riemann 和。各项先按 02 [内部型 (1)、(5)](../../20261211-ising-c4-02-entropy/review/internal.md)及[长度链式](energy.md#零长度和源)计算，$\lambda$ 方向的导数乘 $x/\Lambda$ 在平方均值中受一阶上盖控制。两个近似之差的二次项趋零，乘子本身按一致范数收敛，故先对 $H$ 域用质量图等式，再以一致图界扩至 $M$ 域，得强图收敛。对多个读数可先在每一项附加长度截断，在所需带上均为一。由 (5) 与酉共轭有
$$
          \|M D_R v\|\le C_B(\|Mv\|+R^{-1}\|v\|).
                                                                    \tag{6}
$$
这里的上盖只含给定光滑测试的常数，不含任何对角空间上的联络图假设。

## 从宽窗到固定窗

取实 $F\in C_c^\infty(\mathbb R)$ 及 $G\in C_c^\infty((1,2))$，$\int G=\int F$。选
$$
      \zeta_R(\lambda)=\int_0^\lambda
                       \big(F(x-R)-R^{-1}G(x/R)\big)\,dx .
$$
对充分大的 $R$，$\zeta_R$ 支在 $[R/2,2R]$ 内，一致有界。由[固定窗稿的梯度上盖](front.md#平移的导数窗)有
$$
         \|M\zeta_R W_p\|\le C_p,\qquad
         \|\zeta_R W_p\|\le C_p\sqrt R .
$$
首式也可直接用[能量核 (5)–(6)](energy.md#截断等式)，配 $\eta_{3R}$ 作较大截断，因 $\|\zeta'_R W_p\|$ 由固定宽度及 $R$ 倍宽度的两段各自一致有界。由 (6)，$\|M\zeta_R B_0 W_p\|$ 也一致有界。故
$$
               \langle M\zeta_R B_0 W_p,\gamma_q\rangle\to0,
                         \qquad\gamma_q=\lim_L M\eta_L W_q .
$$
事实上先把 $\gamma_q$ 换成固定 $L$ 的 $M\eta_L W_q$，再由正间隔的长度带之间质量配对为零即可。另一槽相同。

在[单槽截断 (3)](front.md#只对一槽截断)以 $\zeta_R B_0$ 替换 $\zeta$。它只在远离零的长度带非零，故源和零点配对都为零。由 (5) 的混合项，所得精确等式为
$$
   \begin{aligned}
        2\bar p q\langle W_p,\zeta_R' B_0 W_q\rangle
           =\bar p\langle M\zeta_R B_0 W_p,\gamma_q\rangle
                     +q\langle\gamma_p,M\zeta_R B_0 W_q\rangle .
   \end{aligned}
$$
右端趋零。左端即要比较的固定窗和扩大窗的差乘常数，所以由 (4) 得 (1) 首式。

$\mathcal S$ 弱紧，光滑紧窗读数及常数分点，故有限乘积的线性组合在 $C(\mathcal S)$ 中一致稠密。由无标记单位带上盖可去掉 $B$ 的光滑限制。再用无标记对角测度的局部弱极限和 Cauchy 处理 $F$ 的零测不连续点。按[固定窗稿末节](front.md#尖窗和参数导数)处理指数尾和参数得整个 (1)。

## 实波和单次采样

对非负 $B$ 将[实时间稿 (5)](radiation.md#因果正弦测试)的波乘 $B_0^{1/2}$，将该稿 (7) 的右端乘 $B_+^{1/2}$。两边 Laplace 变换的 Gram 仍由 (1) 第二行收敛。等度连续性及稠密延拓不变，得 (2)。按线性组合去掉非负性。

最后 $a(\log z+i\pi/2)$ 及 $\mathcal T f(l)$ 均在静止自旋零的闭空间，后者按 Fourier 二次收敛读。由[静止概率 (3)](marked.md#标准部分的静止概率)对整个自旋零空间的压缩，或直接对旋转不变的两个向量极化，即得 (3)。这一结论限于前沿，不用它代替有限长度的真实位置读数。
