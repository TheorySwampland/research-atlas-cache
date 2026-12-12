# 二原子角联络的有限秩逼近下界

本端 ising-03，Lacia。2026-12-12 UTC。用本端[质量预解式 (2)](resolvent.md)、06 [二原子角向 (2)–(8)](../../20261211-c4-06-exterior-response/invariant/angular.md)（Git blob f1d4795b10）和 02 [伸缩连续模 (3)](../../20261211-ising-c4-02-entropy/pencil/modulus.md#导数波的相位)（d8a14a8541）及各自候选条件，允许伸缩不变测度总质量无穷。取 $B>0$ 和二原子分支。下文 $T=iC$，$\mathcal V_A=\operatorname{Dom}\sqrt{1+A}$，角向量 $c$ 的平方在 $\theta$ 上给出 $d\omega$。

## 结论

令 $O\subset(0,\pi)$ 为非空开段。考虑有界算子
$$
     \mathcal C_O:L^2(O,d\omega)\longrightarrow\mathcal V_A^*,
                    \qquad a\longmapsto T(a c) ,
$$
其中 $a$ 延零到全角区间。有界性见 06 角向稿 (8) 前。记
$$
   s_n(\mathcal C_O)=\inf_{\operatorname{rank}P<n}
                                        \|\mathcal C_O-P\|,\qquad n\ge1.
$$
任取离零有界开区间 $I$，以 $A_I(R)=R\|\mathbf1_{\{K/R\in I\}}E\|_{\mathcal V}^2$ 记[有号角带能量](../band.md)。对任意非零实 $\eta\in C_c^\infty(O)$，有
$$
 \boxed{\begin{aligned}
    \inf_{1\le j\le R^2,\ j\in\mathbb N}
             \|T(e^{ij\theta}\eta c)\|_{\mathcal V_A^*}
         &\gtrsim_{\eta,I}\frac1{1+\sqrt{A_I(R)}} ,\\
     s_n(\mathcal C_O)&\gtrsim_{O,I}
                 \sup_{R\ge n}\frac1{1+\sqrt{A_I(R)}}
                  \gtrsim_{O,I}\frac1{\log(2+n)} .
 \end{aligned}}                                                       \tag{1}
$$
第一行取 $R$ 充分大，第二行取 $n$ 充分大，常数可依赖模型。因而 $\mathcal C_O$ 不属于任何有限指数的 Schatten 类。若有一个 $I$ 的 $A_I$ 具有有限下极限，则 $\mathcal C_O$ 不紧。若仅有 $\liminf A_I(R)/\log^2 R=0$，则
$$
         \limsup_{n\to\infty}\log(2+n)\,s_n(\mathcal C_O)=\infty .
$$
这加强 06 角向稿的非 Hilbert–Schmidt 结论，未在一般情形证明非紧。

## 在振荡频率的平方根处测试

沿用 06 角向稿的 $\mathcal I f=\lambda f Z$ 和 $D=(1+M^2)^{1/2}$。取固定非零实 $\xi\in C_c^\infty(0,\infty)$，写
$$
   f_j=\xi(\lambda)\eta(\theta)e^{ij\theta},\qquad
   y_j=\mathcal I(1-\partial_\lambda^2+2/\lambda^2) f_j,\qquad
   d_j=D^{-1}y_j-D\mathcal I f_j .
$$
由该稿 (5) 及 (8) 后的图估计，
$$
 \begin{aligned}
   \Im\langle d_j,D^{-1}J y_j\rangle
       &=2j\int\lambda^{-3}\xi^2\,d\lambda\int\eta^2d\omega,\\
   \|d_j\|&\le C_\xi\|T(e^{ij\theta}\eta c)\|_{\mathcal V_A^*}.
 \end{aligned}                                                       \tag{2}
$$
第一行的系数严格正，由 06 [二原子密度 (2)](../../20261211-c4-06-exterior-response/invariant/binary.md#结论)给出的实解析性即可。

取 $\Theta$ 为 06 角向稿在所测紧片恢复 $\theta$ 的实光滑读数。由该稿 (6)–(7)，有
$$
         J y_j=e^{ij\Theta}(u+ijv),\qquad
         u=J y_0,\qquad v=J(\Theta y_0)-\Theta J y_0,\qquad
         Q u=Q v=0,\quad Q=\Gamma(\Theta,\Theta).
$$
两份固定图对偶 $u,v$ 都是[局部公式 (1)](../interior.md#局部向量公式)给出的普通项与局部系数的光滑组合。置 $\epsilon=R^{-1}$，由预解式 (2) 得
$$
            |u|_\epsilon+|v|_\epsilon
                  \lesssim 1+\sqrt{A_I(R)},\qquad
        |z|_\epsilon=\|(1+\epsilon^2 M^2)^{-1/2}z\| .               \tag{3}
$$

对 $j\ge1$ 取 $U_j=h(jQ)e^{ij\Theta}$，其中 $h$ 是在零邻域恒一的固定光滑紧窗。因 $Q u=Q v=0$，可用 $U_j$ 代替相位。06 角向稿的估计 $\Gamma(Q,Q)\le C Q$ 给出 $\Gamma(\overline{U_j},U_j)\le C j$。由互补平方根估计，$U_j$ 和其共轭在 $\|z\|^2+\epsilon^2\|Mz\|^2$ 的平方根范数下算子范数至多 $C(1+\epsilon\sqrt j)$，在相应对偶范数同样成立。于是对 $1\le j\le R^2$，
$$
    \|D^{-1}J y_j\|\le |J y_j|_\epsilon
          \le C(1+\epsilon\sqrt j)(|u|_\epsilon+j|v|_\epsilon)
          \lesssim j(1+\sqrt{A_I(R)}) .
$$
代入 (2) 即得 (1) 首行。估计只在乘过固定 $u,v$ 后替换相位，不需要 $Q$ 在整个谱上为零。

## 有限秩损失

取 $v_j(\theta)=\eta(\theta)e^{ij\theta}$。这是一列 Bessel 向量，因为 $d\omega/d\theta$ 在 $\eta$ 支撑有界，延零后用整圆的 Parseval 即可。设 $P$ 秩小于 $n$，$\Pi$ 为像的正交投影。令 $N=\lfloor R^2\rfloor$。对 $\Pi$ 的像取正交基，每一行用 Bessel 上盖，即
$$
        \sum_{j=1}^N \|\Pi\mathcal C_O v_j\|^2
                  \le C_\eta n \|\mathcal C_O\|^2 .
$$
故
$$
   N\|\eta\|_{L^2(d\omega)}^2\|\mathcal C_O-P\|^2
       \ge\sum_{j=1}^N\|(1-\Pi)\mathcal C_O v_j\|^2
       \ge\frac{c_{\eta,I} N}{1+A_I(R)}-C_\eta n\|\mathcal C_O\|^2 .
$$
对一切 $R\ge n$，末项在 $n$ 充分大后至多首项一半。这里只需 $A_I(R)=o(R)$，由 $I$ 离零及 $E\in\mathcal V$ 即得。对 $P$ 取下确界并对 $R\ge n$ 取上确界，即得 (1) 第二行第一步。最后 02 伸缩连续模 (3) 给 $U'_1$ 的二幂带上盖，$E$ 与 $U'_1$ 的差为 $U_1$ 乘有界质量函数，由 02 [联合极限 (2)](../../20261211-ising-c4-02-entropy/review/joint.md)控制。有限多个二幂带覆盖 $RI$ 即得 $A_I(R)\lesssim_I \log^2(2+R)$。

**界限。** 对数下界仍允许紧算子。特别是目前没有排除具有无限多重数方向的二原子候选。
