# 截锥模谱的精确分解与伸缩半阶图

本端 ising-03，Lacia。2026-12-12 UTC。采用本端[二次相位 (1)–(3)](../chirp.md)（Git blob 62894ff861）、[内部质量作用量 (1)–(4)](../action.md)（ceebb9b681）及其共同候选输入，沿伸缩不变直积分，允许总质量无穷。仍在翻号偶、$b>0$、正质量表示，未假定整锥的真空分离性。本页没有二原子假设。

## 记号与结论

内部空间 $\mathscr K=L^2(\mathbb R_+,dm;\mathcal W)$，质量 $M$ 即乘 $m$，$H=M^2$，$\kappa=\Lambda^2$。本页的 $B$ 专指**内部几何伸缩**生成元，
$$
       e^{itB}=\mathcal U_{e^t},\qquad
       (\mathcal U_a v)(m)=\sqrt a\,v(am),\qquad
       B=-i(m\partial_m+1/2).
$$
$E$ 为整未来锥标准投影，$e^{itL}$ 为其模群与几何伸缩的剩余群。$E$ 和剩余群只作用在重数上。取
$$
 \begin{gathered}
   T_R=e^{i\pi/4} e^{-iR\kappa}\mathcal U_{2R}^{-1}e^{-iRH},
       \qquad Y_R=T_R^* B T_R,\qquad Y_\infty=-B-2L
                                          \ \text{在 }E\mathscr K,\\
   f_c(x)=\frac1{1+e^{\pi(x-c)}},\qquad
      Q_R(c)= f_c(Y_R),\qquad
      Q_\infty(c)=1-E+f_c(Y_\infty)E .
 \end{gathered}
$$
则对任意 $c\in\mathbb R$，
$$
 \boxed{\qquad
       \mathbf1_{\{\Lambda=0\}} f_c(B)
            \ \xleftarrow[R\downarrow0]{}\ Q_R(c)\
            \xrightarrow[R\to\infty]{}\ Q_\infty(c)
          \qquad}                                                   \tag{1}
$$
沿 $R$ 递增强单调。两个端点的值不依赖任何先给的测试向量。

固定 $R_0>0$，设 $T_{R_0} v\in\operatorname{Dom}|B|^{1/2}$。则
$$
 \boxed{\begin{aligned}
  \liminf_{R\to\infty}\||B|^{1/2}T_R v\|<\infty
      &\quad\Longleftrightarrow\quad
      v\in E\mathscr K\cap\operatorname{Dom}|B+2L|^{1/2},\\
   \|g(B)T_R v-T_R g(-B-2L)v\|&\longrightarrow0
                       \qquad\text{在上述等价条件下}.
 \end{aligned}}                                                      \tag{2}
$$
第二行适用于所有连续 $g$ 满足 $|g(x)|\le C(1+\sqrt{|x|})$，且 $R\ge R_0$ 时左侧总有定义。

设 $v\in\mathscr V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 且 $v\in\operatorname{Dom}|B|^{1/2}$。此时 $T_{R_0}v$ 的前提自动满足，且 (2) 的条件恰为 $k_v(\infty)<\infty$，其中
$$
     k_v(R)=R\|Mv\|^2-\frac1{4R}\|\Lambda e^{-iRH}v\|^2 .
$$
按二次型读，有
$$
   \boxed{\qquad
       2 k_v(R)=\langle v,Bv\rangle-\langle T_Rv,BT_Rv\rangle .
           \qquad}                                                  \tag{3}
$$
无须 $v$ 归一。未要求 $B$ 与 $Y_R$ 强对易。

## 剥去外部伸缩

令 $\mathscr F=L^2(db\,dk/b)$。令 $\mathscr J$ 为 $\mathscr F\otimes\mathscr K$ 上的酉，及 $C$ 为 $\mathscr F$ 上的自伴生成元，
$$
    (\mathscr J y)(b,k)=\mathcal U_{1/\sqrt b} y(b,k),\qquad
    (e^{itC}\phi)(b,k)=e^t\phi(e^{2t}b,e^{2t}k).
$$
$K_s(t)=e^{itD_s}$ 是 $C_s=V_+\cap\{u<s\}$ 的模酉，$V(t)$ 为几何伸缩。由[相位稿 (3)](../chirp.md#由模群得到强收敛和平均收敛)，
$$
    \mathscr J^* K_{2R}(-2t)V(2t)\mathscr J
                     =1\otimes T_R^* T_{R e^{-2t}} .
$$
同时 $\mathscr J^* V(2t)\mathscr J=e^{itC}\otimes\mathcal U_{e^t}$，因为伸缩使 $b$ 乘 $e^{2t}$，所选内部平凡化吸收一半对数参数。由
$T_R\mathcal U_a=\mathcal U_{1/a}T_{R/a^2}$，得到精确外内分解
$$
 \boxed{\quad
    \mathscr J^* K_{2R}(-2t)\mathscr J
                   =e^{-itC}\otimes e^{itY_R},
       \qquad
    \mathscr J^*(2D_{2R})\mathscr J=C\otimes1-1\otimes Y_R .
         \quad}                                                     \tag{4}
$$
最后一式是联合谱意义的强交换差。在整锥标准部分，用 $K_0(-2t)=W(-2t)V(-2t)$ 得同一分解，改用 $Y_\infty=-B-2L$。

截锥实空间递增穷尽，故对应 Tomita 图的第一块
$(1+\exp(-2\pi D_{2R}))^{-1}$ 强单调增至整锥图的第一块。后者在非标准部分为一，见 07 [标准直和项](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)。由 (4)，按 $C=c$ 分解即得 $Q_R(c)$ 和 $Q_\infty(c)$，指数为 $\pi$ 乘内部谱减 $c$。$C$ 的谱型为全轴 Lebesgue 型，可在 $k/b,\log b$ 上取酉坐标再对第二变量 Fourier 变换。$c$ 的依赖在算子范数中一致 Lipschitz，因 $|f'_c|\le\pi/4$。故可取集中在任一给定 $c$ 附近的单位外波，先用固定的带宽取强极限，再缩窄带宽，所得顺序和强极限在每个 $c$ 都成立。

核验零端。由 $T_R=e^{i\pi/4}\mathcal U_{2R}^{-1}e^{-i\kappa/(4R)}e^{-iRH}$，在 $R\downarrow0$ 考察 $Q_R(c)$ 时只需看 $f_c(B)e^{-i\kappa/(4R)}$。在正长度上 $B=i\partial_x$，$x=\log\lambda$，已作酉换元。对紧支光滑对数输入乘相位 $e^{-i e^{2x}/(4R)}$ 后，$B$ 的谱逃向正无穷。具体以 $B$ 的谱值 $p$ 作 $e^{ipx}$ 积分，在 $p\le p_0$ 上，相位导数 $p-e^{2x}/(2R)$ 的模下界为 $c_0(R^{-1}+|p|)$，固定 $p_0$ 后 $R$ 充分小即可。分部两次得该半轴二次范数趋零，上侧用 $f_c(p)$ 一致小。由稠密性适用于整个正长度空间。零长度约化几何伸缩，且相位为一。将外侧 $e^{iRH}$ 及其伴随强收敛至恒等，得到 (1) 左端。未假设零长度约化质量。

## 两份尾积分

写 $q_R(c)=\langle v,Q_R(c)v\rangle$，$p_R(c)=\|v\|^2-q_R(c)$。由标量积分及谱定理，
$$
 \begin{aligned}
       \int_{-\infty}^0 q_R(c)\,dc
         &=\left\langle v,\frac1\pi\log(1+e^{-\pi Y_R})v\right\rangle,\\
       \int_0^\infty p_R(c)\,dc
         &=\left\langle v,\frac1\pi\log(1+e^{\pi Y_R})v\right\rangle.
 \end{aligned}                                                       \tag{5}
$$
允许无穷。第一行随 $R$ 单调增加，第二行单调减小。右边函数分别与负部、正部相差一个不超过 $\pi^{-1}\log 2$ 的有界连续函数。若 (2) 左边有限，则第一行在无穷端有限。由 (1) 及单调收敛，必有 $v\in E\mathscr K$，此时右端的极限改用 $Y_\infty$。第二行由 $R_0$ 处的有限值支配，故正部亦有限。逆向在 (2) 右边成立时，同一两式给 $R\ge R_0$ 的两份一致上盖和精确极限。

在 $E$ 内对固定输入，$Y_R$ 的有界连续函数演算强趋于 $Y_\infty$ 的相应演算。可从 $Q_R(0)$ 的强极限出发，先取在 $[0,1]$ 两端连续的函数。极限在 $E$ 上两端都无谱原子，所以再以两端截断及固定向量谱测度放开。结合 (5)，得 $\langle v,|Y_R|v\rangle\to\langle v,|Y_\infty|v\rangle$。因此一阶绝对尾在 $R\to\infty$ 时一致可积，可先用 $|x|\wedge N$ 的收敛再送 $N\to\infty$。对 $g$ 在紧谱带近似即可得 (2) 的强收敛。

## 与作用量的关系

对 $v\in\mathscr V$，$w_R=e^{-iRH}v$ 仍在 $\mathscr V$，由[作用量稿 (2) 前后](../action.md#长度型的时间导数)。当 $v\in\operatorname{Dom}|B|^{1/2}$ 时，利用 $\mathcal U_{e^t}H\mathcal U_{e^{-t}}=e^{2t}H$，
$$
      \langle w_R,\mathcal U_{e^t}w_R\rangle
            =\langle v,e^{-iR(e^{2t}-1)H}\mathcal U_{e^t}v\rangle .
$$
右侧两因子作用在 $v$ 的增量都是 $o(\sqrt{|t|})$，且增量范数平方乘 $t^{-2}$ 在零附近可积。两点都直接由对应自伴算子的绝对一阶矩得到，用 $|e^{itx}-1|^2\le\min(4,t^2x^2)$ 并在第一因子换变量即可。三角不等式给 $w_R$ 的同一积分性质，故 $w_R\in\operatorname{Dom}|B|^{1/2}$。对两侧在零点取标量导数，交叉项是 $o(|t|)$，得到
$$
         \langle w_R,Bw_R\rangle
                       =\langle v,Bv\rangle-2R\|Mv\|^2.
$$
同理对 $e^{-i\kappa/(4R)}w_R$ 用伸缩权 $-2$，增量给半阶域，期望增加 $\|\Lambda w_R\|^2/(2R)$。再乘 $\mathcal U_{2R}^{-1}$ 不影响 $B$，得 (3)。

由于 $B$ 与 $L$ 强对易，在 $v\in E\mathscr K\cap\operatorname{Dom}|B|^{1/2}$ 下，$B+2L$ 的绝对一阶矩有限等价于 $B+L$ 的绝对一阶矩有限。后者正是[作用量稿 (1)–(2)](../action.md#内部量)的内部模条件。此时由 (3) 及 (2)，有 $k_v(\infty)=\langle v,(B+L)v\rangle$。

## 一侧指数

由 (1) 还可直接读出，对于 $0<a\le\pi$，
$$
 \begin{aligned}
   \langle v,e^{-aY_R}v\rangle &\nearrow
       \begin{cases}
          \langle v,e^{-aY_\infty}v\rangle,&v\in E\mathscr K,\\
          +\infty,&v\notin E\mathscr K,
       \end{cases}\\
   \langle v,e^{aY_R}v\rangle &\text{ 随 }R\text{ 单调不增}.
 \end{aligned}                                                       \tag{6}
$$
当 $0<a<\pi$，分别用 $\sin a\,e^{-ac} q_R(c)$ 和
$\sin a\, e^{ac} p_R(c)$ 在全实轴积分。常数由
$\int_{\mathbb R}e^{-ac}f_c(x)dc=e^{-ax}/\sin a$ 给出，换元 $e^{\pi(c-x)}$ 后为通常的 Beta 积分。第二行若在某个有限 $R_0$ 有限，则在无穷处极限也等于 $\langle Ev,e^{aY_\infty}Ev\rangle$，按支配收敛即可。$a=\pi$ 时第一行取 $\sup_{c\to-\infty}e^{-\pi c}q_R(c)$，可交换两次上确界。第二行取 $\sup_{c\to+\infty}e^{\pi c}p_R(c)$，只得单调性和极限下界。此处未将该端的下确界与上确界交换。

正端 $a=\pi$ 在两个有限截口之间可以给出更精确的图域等式。若 $\langle v,e^{\pi Y_R}v\rangle<\infty$，则对 $S\ge R$，
$$
             \langle v,e^{\pi Y_S}v\rangle
                          =\langle v,e^{\pi Y_R}v\rangle .
$$
事实上 Tomita 对合随实空间递增而作图延拓，故在较小图域上 $\|\Delta_{2S}^{1/2}\psi\|=\|\Delta_{2R}^{1/2}\psi\|$。取 $\psi=\mathscr J(\phi\otimes v)$，其中 $\phi$ 是任一非零有界 $C$ 谱带向量。按 (4)，两边平方中公共因子为 $\langle\phi,e^{-\pi C}\phi\rangle$，约去即得。如整锥在整个所取约化空间标准，同一论证包括无穷端。若整锥图有多值部分，则投到标准项可能损失第二槽范数。

**界限。** (2) 只给标准部分上有相应谱矩时的径向图极限。它不禁止重数方向随 $R$ 逃逸。
