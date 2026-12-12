# 单列球面扩散与全空间一致的剖面逼近

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。由 [整次幂估计](iteration.md) 得到一个计算原题形状的有限维 Markov 表达式。只用一列等参数的独立球面方向和三维布朗驱动，无需复动量的边缘极限或在时间上反演分布。结果包括整条实轴上一致的高度误差。

## 有限列

固定 $z=\beta+i\alpha$，$\alpha>0$，$\beta\ne0$，记
$V=4\alpha^2/3,\ D=\alpha^2+\beta^2$。令 $n_1,\ldots,n_m$ 在单位二球面上初始独立均匀。对 $n$ 及三维向量 $e$ 置
\[
 M(n)e=\alpha (I-nn^{\mathsf T})e+\beta\,e\times n,\qquad
 O(n)=I-\frac{2\alpha}D M(n).
\]
对 $b=1,2,3$ 定义球面乘积上的切向向量场
\[
 \nabla_b n_j=D^{-1} M(n_j)O(n_{j-1})\cdots O(n_1)e_b,
 \qquad
 L_m=\tfrac12\sum_b \nabla_b^2 .
 \tag{1}
\]
空乘积为恒等。取光滑函数 $Q=2\alpha\sum_j n_j^3$，上标三表示第三个分量。令
\[
 C_m(s)=\langle Q,e^{s L_m}Q\rangle,\quad s\ge0 ,
\]
内积用独立球面概率。此扩散保持该测度，不要求时间可逆。定义
\[
 b_m=(2|\beta| V m)^{2/3},\qquad
 s=mV+b_m X,\qquad
 G_m(X)=
 \begin{cases}
 X+2C_m(s)/b_m,&s\ge0,\\
 -X,&s<0 .
 \end{cases}
 \tag{2}
\]
两个定义在 $s=0$ 处相接，因为 $C_m(0)=mV$。

令 $G(X)=\mathcal G(X,1)$ 如 [实谱输运](holonomy.md) 式 (2)，则
\[
 \boxed{\displaystyle
 \sup_{X\in\mathbb R}|G_m(X)-G(X)|
       \le C_{\varepsilon,z}\,m^{-\varepsilon},
 \qquad 0<\varepsilon<\tfrac23-\tfrac{\sqrt5-1}2 .}
 \tag{3}
\]
于是 $G_m''/2\to f_*$ 分布收敛，误差在任一 Schwartz 测试 $\varphi$ 上至多为 (3) 的上界乘 $\|\varphi''\|_1/2$。特别
\[
 \boxed{\displaystyle
 |G(X)-|X||\le C_\gamma(1+|X|)^{-\gamma},
       \qquad 0<\gamma<\tfrac{7-3\sqrt5}{2}.}
 \tag{4}
\]
这是带符号高度的尾界，未给 $f_*$ 的绝对尾或全局正性。

## Markov 实现及准确的高度式

在 [双向重构](wiener.md) 的空间切口，把 $n_j$ 取为
$D_z^{j-1} n_z$。由该文式 (2) 及删点独立性，分布为上述乘积概率，且 $Q$ 就是 $Q_{D_z^m}^3$。从右向左扫描白噪声，按 [射影扩散](gaudin.md) 式 (10)，单球方向的导数为 $M(n)e/D$，传给下一球的输入为 $O(n)e$。这给出 (1) 的 Stratonovich 方程。重复标签时可直接逐次使用 [切口输出](output.md) 式 (8) 后所述的过滤论证。每次传下去的输入在它自身过滤中仍是白噪声，在当前较大过滤下是半鞅，Stratonovich 链式法则给各方向场的复合。单球方程也直接由 [双向重构](wiener.md) 式 (6) 的射影矩阵对布朗方向求导得到。系数在球面乘积上光滑，初值独立于左侧输入。平移保测给出乘积概率不变性及
\[
 C_m(s)=\langle Q,T_s Q\rangle,\qquad s\ge0.
\]
这一步只使用空间方向，未把物理时间本身看成这一有限列上的 Markov 群。

记 $W_s=W^3([0,s])$ 为有向增量。对 $s\ge0$，
\[
 Q+D_z^m W_s=W_s+T_sQ,\qquad
 \langle Q,D_z^m W_s\rangle=0.
\]
第二式用前置的 $m$ 个槽与后续像代数独立。对 $s<0$ 则 $Q$ 与 $W_s$ 独立。故有完全精确的等式
\[
 \boxed{\displaystyle
 b_m G_m(X)=\|Q-W_s\|_2^2
       =\int|Z_z^m-e^{isp}|^2 d\mathfrak m .}
 \tag{5}
\]
这里 $Z_z$ 表示 $Z_{\alpha,\beta}$。最后一个等号用有向增量的等距。特别 $G_m$ 非负。单独非负并不推出它是凸函数。

## 对全部 $X$ 的共同界

在 (5) 中用 [快度过程](rapidity-process.md) 的膨胀律，取 $a=b_m^{-1/2}$，$V_a=a^2 V$，定义
\[
 B_m(p)=\mathbb E_p[(Z_{az}e^{-i V_a p})^m].
\]
因谱膨胀的推前系数为 $a^2$，(5) 除以 $b_m$ 即为
\[
 G_m(X)=\frac1\pi\int
      \frac{1-\operatorname{Re}(e^{-iXp} B_m(p))}{p^2}\,dp .
 \tag{6}
\]
由于 $2\beta maV_a=\operatorname{sgn}\beta$，时间谱的偶性和 [整次幂估计](iteration.md) 式 (1) 给
\[
 |B_m(p)-\mathcal F(p)|
       \le C_{d,z}\min(1,|p|m^{d-2/3}),\qquad
             d_*<d<2/3 .
 \tag{7}
\]

为了在原点直接控制复值的误差，再用
$u=Z_{az}e^{-i V_a p}$。由 [辅助相位](tilt.md) 式 (2)，在 $|p|\le1$ 有
\[
 |\mathbb E_p(u-1)|\le C_z a^4p^2,\qquad
 \mathbb E_p|u-1|^2\le C_z a^4p^2 .
\]
第一项用 $\mathbb E_p Z_{az}=1+i V_a p/(1-i a^2Dp)$ 抵消线性项。对 $|u|=1$，有
$|u^m-1-m(u-1)|\le m(m-1)|u-1|^2/2$，用两次望远镜即可。因此
\[
 |B_m(p)-\mathcal F(p)|\le C_z m^{2/3}p^2
            \qquad (|p|\le1).
 \tag{8}
\]
在 $|p|\le m^{-1}$ 用 (8)，在 $m^{-1}<|p|\le m$ 用 (7)，再在更远处用二。于是
\[
 \int_{\mathbb R}\frac{|B_m(p)-\mathcal F(p)|}{p^2}dp
 \le C_{d,z}\big(m^{-1/3}+m^{d-2/3}\log(em)+m^{-1}\big).
\]
这给 (3)，包括 $X$ 任意增长或超出有限列的正时间范围。取固定的 $z$，在 $X$ 充分负时可选 $m$ 与 $|X|^3$ 同阶且 $mV+b_m X<0$。用 (2) 的第二个分支及 $G$ 的偶性即得 (4)。

## 拐点和接触项

令 $\rho_z=1-V/D$。在 $s=0+$ 有
\[
 C_m'(0)=-(1-\rho_z^m).
\]
事实上由 (1)，$\nabla_b Q$ 为
$(I-O(n_m)\cdots O(n_1))_{3b}$。每个 $O(n)$ 正交，均匀球平均为 $\rho_z I$。用不变性将 $L_m$ 作用于 $Q^2$，得到 $C_m'(0)=-\frac12\sum_b\|\nabla_bQ\|_2^2$，即得上式。故可将 (3) 中的分布二阶导数写为
\[
 \frac12G_m''(X)
   =\rho_z^m\,\delta_{-mV/b_m}
     +\mathbf1_{s>0}\, b_m\,C_m''(s)
 \tag{9}
\]
（后一项按密度）。取 $\beta=\alpha/\sqrt3$ 使 $\rho_z=0$，就完全去掉原子。$\rho_z<0$ 且 $m$ 奇数时该原子为负。本文只在固定 $m$ 处对扩散半群作通常微分，它作用于紧流形上的光滑函数，因此式 (9) 也可以直接用 $L_m^2Q$ 配对计算。尚未证明即使在无原子的角度下，连续部分也处处大于等于零。

[方差极限](variance.md) 式 (6) 的剩余判定等价于以下有限列渐近。是否对每个 $X$ 都有
\[
 \lim_{m\to\infty}\frac{2}{b_m}C_m(mV+b_m X)
    =\int|X-\sqrt{D_*}u| f_{\rm KPZ}(u)\,du-X ?
\]
左侧的存在及其减去 $G(X)-X$ 后的明确界已由 (3) 证明。右侧的等式仍需识别。
