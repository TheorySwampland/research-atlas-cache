# 算子束的两通道表示与边界匹配

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。承接 [切口算子](cut-operator.md)。$\mathscr D$ 上的 $B$ 看起来含三次微分。在各通道用一次布朗输运重写后，它是直线上一阶微分加一个范数恰为一的有界项。其定义域的匹配条件可以完全写出。该有界项仍是非局域算子。

## 微分恒等式

沿用 [切口算子](cut-operator.md) 的 $x=0,y=1,\nabla_x,\nabla_y$。以下两个槽可互换，先写 $d=x-y$。令 $J_b v=e_b\times v$，$(J_b)_{ac}=\varepsilon_{abc}$。对三分量函数定义
\[
 (\mathcal D_y^x X)_{ab}
       =\nabla_y^b X_a-d^{-1}(J_b X)_a,\qquad
 M_y^x=\tfrac12\sum_b(\nabla_y^b-J_b/d)^2
       =L_y-d^{-1}\sum_b J_b\nabla_y^b-d^{-2}.
\]
对标量光滑柱函数 $F$，
\[
 \boxed{\begin{aligned}
 \mathcal D_y^x \nabla_x F&=(\mathcal D_x^y \nabla_y F)^{\mathsf T},\\
 \nabla_x L_y F&=M_y^x\nabla_x F+d^{-2}\nabla_y F .
 \end{aligned}}
 \tag{1}
\]
确实由射影线性向量场的交换关系及部分分式，
\[
 [\nabla_x^a,\nabla_y^b]
     =-d^{-1}\sum_c\varepsilon_{abc}(\nabla_x^c-\nabla_y^c).
\]
这立即给第一式。为算 $\nabla_x^a$ 与 $L_y$ 的交换子，先得到
$-(2d)^{-1}\sum_{b,c}\varepsilon_{abc}\{\nabla_x^c,\nabla_y^b\}$，其中两个 $y$ 场的反对易项因反对称性消去。把 $\nabla_x^c$ 移到右侧，额外项为 $-d^{-2}(\nabla_x^a-\nabla_y^a)$，得到第二式。

## 带旋转的平移

以 $\mathscr V=L^2(\mathbb P;\mathbb C^3)$、$\mathscr B=L^2(\mathbb P;\mathbb C^{3\times3})$ 记两个空间。用 [双向重构](wiener.md) 的单侧 $W_y$，以及实点 $x$ 上的 [布朗环](loop.md) $M_{y,s}(x)$，令
\[
 O_{y,s}(x)=\operatorname{Ad} M_{y,s}(x),\qquad
 \widehat D_y^x(s)X=O_{y,s}(x)D_y(s)X .
 \tag{2}
\]
这里 $M_{y,s}(x)$ 是随机二阶矩阵，与带上标的微分算子 $M_y^x$ 区分。$O$ 是实正交矩阵，满足按 $s$ 的乘积恒等式
$O_{y,s+t}(x)=O_{y,s}(x)D_y(s)O_{y,t}(x)$。
故 (2) 是 $\mathscr V$ 上的强连续等距半群。

其 Hilbert 伴随 $\widehat P_y^x(s)$ 在光滑柱函数上生成元就是 $M_y^x$。事实上对独立前缀取平均时，先将末态的各射影列用 $M_{y,s}(z)^{-\dagger}$ 输运至首端，再在函数值上作用 $O_{y,s}(x)^{-1}$。无穷小布朗方向在列上产生 $\nabla_y^b$，在函数值上产生 $-J_b/d$。两者使用同一个三维驱动。对乘积使用 Stratonovich 链式法则或单步二阶展开即得生成元。该作用保持光滑柱函数且在有限时间内可逐阶微分，与 [射影扩散](gaudin.md) 式 (3) 的论证相同，额外实矩阵及其逆范数为一。

$\widehat P_y^x(s)$ 在整个 $\mathscr V$ 上强趋零。对只使用 $W_y$ 在 $[0,L]$ 增量的输入，取 $s>L$，其后的旋转独立且平均为 $e^{-(s-L)/d^2}I$，由 $\sum J_b^2=-2I$ 得出。再以有界区间柱函数的稠密性推广。注意这里包括输入常向量。

在光滑柱函数上有能量恒等式
\[
 \|\mathcal D_y^x X\|^2=-2\operatorname{Re}\langle X,M_y^x X\rangle
\]
由 $J_b$ 反对称及 $\mathbb E L_y |X|^2=0$ 得出。因而
\[
 \boxed{\displaystyle
 (R_y^x X)(s)=\mathcal D_y^x \widehat P_y^x(s)X,
 \qquad
 R_y^x:\mathscr V\ \simeq\ L^2(\mathbb R_+;\mathscr B)}
 \tag{3}
\]
延拓为酉映射。等距由积分能量式，满射由 [切口算子](cut-operator.md) 式 (4) 的左右平移论证。这里边界值稠密性也成立，因为用 $X=H Q_{y+i\alpha}^b e_a$ 时，$\mathcal D_y^x$ 中附加的矩阵项一致趋零，余下部分弱趋于 $(4/3)H e_a e_b^{\mathsf T}$。在 (3) 下，$\widehat P_y^x(s)$ 成为左移，其闭生成元成为 $d/ds$，定义域 $H^1(\mathbb R_+;\mathscr B)$。这是半线平移的强差商刻画，也可按弱导数和积分公式分别验证两个包含。

## 连接两条半线

定义酉映射 $U:\mathscr D\to L^2(\mathbb R;\mathscr B)$ 为
\[
 (U(X,Y))(s)=
 \begin{cases}
 (R_y^x X)(s),&s>0,\\
 (R_x^y Y)(-s)^{\mathsf T},&s<0.
 \end{cases}
\]
置 $\mathcal J=U J U^{-1}$，其中 $J(X,Y)=(Y,-X)$。$\mathcal J^*=-\mathcal J,\ \mathcal J^2=-I$，且与乘以 $\operatorname{sgn}s$ 的算子反对易。则 [切口算子](cut-operator.md) 的自伴束精确满足
\[
 \boxed{\begin{aligned}
 U(B+pA)U^{-1}&=-i\partial_s-i\mathcal J+p\operatorname{sgn}s,\\
 U\operatorname{Dom}B&=H^1(\mathbb R;\mathscr B).
 \end{aligned}}
 \tag{4}
\]
在核 $\Gamma F$ 上，$X=\nabla_x F/\sqrt2$、$Y=\nabla_y F/\sqrt2$。由 (1) 第一式，两条半线在零点的迹相同，因此所拼函数在整线 $H^1$ 中。由第二式及 $d^2=1$，
\[
 iB(X,Y)=(M_y^x X+Y,\ -M_x^y Y-X).
\]
于是 (4) 的算子等式先在核上成立。右端是整线自伴动量加有界自伴扰动，故自伴。左端在上述核上本质自伴，因而两个闭算子相等。这一步同时说明匹配条件充分。

源 $e=2^{-1/2}(e_l,e_l)$ 与 $u=Ae$ 化为
\[
 Ue=e^{-|s|}v,\qquad Uu=\operatorname{sgn}(s)e^{-|s|}v,\qquad
 v_{ab}=-\frac{\varepsilon_{abl}}{\sqrt2\,d}.
 \tag{5}
\]
这里 $v$ 是 $\mathscr B$ 中的常矩阵，范数一。因为 $\widehat P_y^x(s)$ 作用在常列上是乘 $e^{-s}$，(5) 由 (3) 直接给出。特别地 $\mathcal J Ue=Uu$，$\mathcal J Uu=-Ue$。其中 $e$ 在 $B$ 的定义域内并且 $Be=0$，而 $Uu$ 的跳跃使 $u$ 不属于该定义域。若再以乘子 $e^{-ip|s|}$ 共轭 (4)，则
\[
 e^{ip|s|}U(B+pA)U^{-1}e^{-ip|s|}
  =-i\partial_s-i e^{ip|s|}\mathcal J e^{-ip|s|}.
 \tag{6}
\]
由于 $|s|$ 在两条半线零点同值，乘子保持 $H^1$，无附加点项。

## 辅助谱高频尾的核验

(4)–(5) 可在不使用短边展开的情况下复原 [双 Laplace 变换](dual-rectangle.md) 式 (7)。写 $D=-i\partial_s$，$g=Uu$。按 $\widehat g(k)=\int e^{-iks}g(s)ds$，自由谱密度为
\[
 \frac{\|\widehat g(k)\|^2}{2\pi}
      =\frac{2k^2}{\pi(1+k^2)^2}.
\]
故
\[
 \left\|D(R-iD)^{-1}g\right\|^2
   =\int\frac{k^2}{R^2+k^2}\frac{2k^2\,dk}{\pi(1+k^2)^2}
   \sim\frac2R .
\]
由预解式恒等式及 $\|\mathcal J\|=1$，将 $D$ 换成 $D-i\mathcal J$ 后，范数内的向量变化至多 $1/R$。故 $B$ 在 $u$ 上也满足同一等价式。由该文式 (6)–(7) 的正测度反演，尾概率与 $4/(\pi R)$ 等价。

有界耦合只在高频首项中可以这样忽略。临界问题是 $p\asymp R^{2/3}$、谱窗 $R\downarrow0$ 时，源 (5) 的谱质量如何分配。式 (4) 保留了两种布朗坐标之间的整套换元，尚未算出这一窗口的压缩。
