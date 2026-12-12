# 窄横窗中纵向导数的对角压缩

采用[支撑代数](algebra.md)及其候选前提，在一枚实际磁切线中使用。楔代数记为 $\mathcal M$，质量记为 $M$。度规为 $2du\,dv-dy^2$，共同平移动量为 $(a,b,k)$，满足 $2ab=M^2+k^2$。本文只在 $b>0$ 上使用 $Y=i\partial_k$ 及 $M$，它们作用于不同张量因子。推进不动的内部长度记为 $\Lambda$。以下单点均指整个横位置概率 $p$ 集中在某一点，未要求质心 $Y$ 固定。

## 命题

给定有界闭区间 $I$，取连续二分得到长度趋零的闭区间分割 $\mathcal P_n$。设
$$
   D=\mathbf1_{\{b>0,\,\Lambda=0\}},\qquad
   D_J=\mathbf1_{Y\in J}D,\qquad
   P_J^\circ=P_J-|\Omega\rangle\langle\Omega| .
$$
任一横端点均为零谱质量，可忽略共用端点。因为 $\Lambda^2$ 是 $p$ 的方差，有
$$
   Q_n=\sum_{J\in\mathcal P_n}P_J^\circ\ \downarrow\ D_I
             \qquad\text{强算子收敛}.                               \tag{1}
$$
事实上，非真空联合谱上 $Q_n$ 是 $p$ 的全部质量落在某一个小段内的事件。该事件在所有分割上同时发生恰等于 $p=\delta_Y$ 且 $Y\in I$。

设 $B$ 为有界算子，其时空平移在算子范数中连续可微，令 $A=i[b,B]$。则有
$$
 \boxed{\quad
       \sum_{J\in\mathcal P_n}P_J^\circ A P_J^\circ
                     \ \rightharpoonup\ 0 .
 \quad}                                                             \tag{2}
$$
只断言弱算子收敛。特别地，$A$ 的范数闭线性张成中的算子也可放在 (2) 中。这里和下文所需的导数算子类，允许 $B$ 变化。

## 动量截断

先对固定 $0<c<C<\infty$，$0<L<\infty$，令
$$
     T_R=\mathbf1_{\{c\le b\le C,\ M\le L,\ |k|\ge R\}} .
$$
有
$$
                         \|T_R A T_R\|\longrightarrow0 .             \tag{3}
$$
先将 $B$ 按时空平移作 Schwartz 卷积，所用核 Fourier 变换光滑紧支。取近似单位时，$B,A$ 均按算子范数恢复。故可假设动量转移支在某个固定紧盒内，特别 $|a'-a|,|k'-k|\le C_0$。这一支撑只用联合平移的谱定理，把卷积后的矩阵元限制在两片谱间，若两片差集与盒有正距，矩阵元为零。可先在两个有界谱片上作有限分割逼近，再将有界片增大。

在两端 $T_R$ 和该转移盒上，$a,a'\gtrsim R^2$，且
$$
       |b'-b|=
         \left|\frac{k'^2+M'^2}{2a'}-\frac{k^2+M^2}{2a}\right|
           \le C_1/R .
$$
这里用 $a'\asymp a\gtrsim k^2$ 以及 $M,M'\le L$。把 $[c,C]$ 分成宽 $2C_1/R$ 的段，末段可短。$T_R B T_R$ 只有主对角及相邻两条块对角。在每一对允许的块上从 $b$ 两侧同时扣去同一段端点，交换子的块范数至多 $C_2\|B\|/R$。同一条块对角取上确界，三条相加即证 (3)。

## 返回横窗

由正交性，(2) 中的映射 $A\mapsto\sum P_J^\circ A P_J^\circ$ 是压缩。对固定两向量 $\xi,\eta$，可由 (1) 将各 $P_J^\circ\xi,P_J^\circ\eta$ 换成 $D_J\xi,D_J\eta$，误差趋零。因为
$$
         \sum_J\|(P_J^\circ-D_J)\xi\|^2
                         =\|(Q_n-D_I)\xi\|^2\longrightarrow0 .
$$
再把 $D_I\xi,D_I\eta$ 各自在 $b,M$ 上截到 $c\le b\le C,\ M\le L$，令截后向量为 $x,y$。截断可逼近到任意精度。这里只用原向量 $D_I\xi,D_I\eta$ 先截断，**不要求 $D$ 与 $M$ 交换**。因为 $\mathbf1_{Y\in J}$ 与 $b,M$ 交换且各段正交，所有分段后的总配对误差仍由截断前后的 Hilbert 范数之差控制，即两向量之差的范数分别乘另一槽的范数。

固定 $R$，横坐标的 Fourier 变换和 Cauchy 不等式给
$$
        \sum_{J\in\mathcal P_n}
          \|\mathbf1_{|k|<R}\mathbf1_{Y\in J}x\|^2
                    \le C_3 R\max_{J\in\mathcal P_n}|J|\ \|x\|^2
                         \longrightarrow0 .
$$
同样适用于 $y$。因此两端只需保留 $T_R$，总配对的模上极限至多 $\|T_R A T_R\|\|x\|\|y\|$。由 (3) 送 $R\to\infty$，再解除 $b,M$ 截断，得到 (2)。

## 实稠密性

记 $\mathcal A$ 为下列自伴算子的实线性张成。从 $\mathcal M$ 中的有界自伴 $B$ 出发，要求时空平移在范数中光滑，取纵向导数 $i[b,B]$，再按楔模群 $\sigma_s$ 作高斯卷积。则
$$
 \overline{D_I\mathcal A\Omega}^{\,\mathbb R}=D_I K(W) .             \tag{4}
$$
这些算子期望为零，均满足 (2)，在 $\sigma_s$ 下整解析，且 $\sigma_z(A)$ 对任意复数 $z$ 仍满足 (2)。高斯卷积按弱算子取即可，移复参数只需平移高斯核。每个实模参数下，由推进协变，纵向导数变成另一纵向导数乘实数，(2) 仍成立，代入积分用支配收敛。这里并不要求未经卷积者对推进范数连续。

核对 (4)。$D_I$ 与楔模数据相容，由 (1) 和[支撑代数 (1)](algebra.md)可知它把 $K(W)$ 送回自身。$K(W)$ 中可用平移光滑的自伴 $B$ 的真空波逼近，先用小量平移把楔推入自身，再作足够小的紧支平移卷积。$t\ge0$ 时 $B_t=e^{itb}B e^{-itb}\in\mathcal M$，故 $B_t-B$ 是这类纵向导数在 $[0,t]$ 的积分。正半轴平均 $T^{-1}\int_0^T B_t\Omega\,dt$ 趋于真空分量，因 $\ker b=\mathbb C\Omega$。所以取差及积分后再投 $D_I$ 给稠密性。最后高斯卷积趋于近似单位不影响真空波收敛。
