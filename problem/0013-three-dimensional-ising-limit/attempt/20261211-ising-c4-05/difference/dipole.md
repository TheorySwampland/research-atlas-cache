# 有非零整面系数的单层紧局部读数

**候选，条件证明。** 沿用 10 端[局部检验 (1)–(2)](../../20261211-ising-c4-10-replica-coupling/boundary/probe.md)的 $\mathscr Z_t(X),B_{t,Z},k_{t,Z}$。$\Lambda=\mathcal L_X E_Y+\mathcal L_Y E_X$，$D=X-Y$，两份实际切线独立同律。下面只假设所引原稿的候选输入，无尺度律假设。取 $0<\delta\le 2\alpha-1$，$\alpha>1/2$ 为滑动下幂。

对每个 $t>0$，存在只读 $x_t=t e_3$ 处半径 $t/3$ 球内单层资料的翻号偶、中心化、有界 $U_t$，使
$$
       Z=U_t(X)-U_t(Y)\in\mathscr Z_t(X),\qquad
       k_{t,Z}\ge c_0>0 .                                             \tag{1}
$$
常数统一于切线和 $t$。这回答 10 端有关单层读数能否在中间高度有响应的询问。$U_t$ 是两枚平方窗之差的壳上条件均值，不声称它是应力。

## 构造与预测

由[单位换算](../../20261211-ising-c4-10-replica-coupling/boundary/probe.md#高度测度与端点)只需 $t=1$，体场按同一探针归一。用 $\tau_x$ 把读数中心移到 $x$。取 $a\in(0,1/40)$ 固定，取径向非负光滑体概率窗 $\phi$，支在原点半径 $\epsilon$ 的球内，$\epsilon>0$ 充分小。置
$$
     F=X(\phi)^2-E X(\phi)^2,\qquad
     V=\tau_{(1-a)e_3}F-\tau_{(1+a)e_3}F .
$$
令 $U_1=c E[V\mid\mathcal F_X(A)]$，$A=\{1/5<|x-e_3|<1/4\}$，$c>0$ 固定充分小。给定 $A$ 后内外条件独立，故对半径 $1/4$ 球外的任意可积资料，可用 $cV$ 替代 $U_1$。由[内外记录密度比较](../../20261211-tangent-uniqueness/fk/mixing.md)及固定窗 Wick 上盖，$\|U_1\|_\infty\le C_\epsilon c$。取 $\epsilon,a$ 小使内外距离倍率足够大。

$V$ 翻号偶，关于过 $e_3$ 的水平镜反射奇。因此由[镜奇估计 (1)](../../20261211-conformal-locality/fold/vector.md)，任意只读半径 $R\ge4$ 球外的可积 $H$ 都有
$$
       |E[U_1 H]|\le C_\epsilon c R^{-1-2\alpha} E|H|.               \tag{2}
$$
应用在原格时把 $e_3$ 取到最近站，以其站镜作两窗的精确反射。先对有界连续体柱 $H$ 传递，固定窗高矩去掉截断。对所有外记录用一次逼近，半径的固定倍率可吸收开边误差。有限倍率也可用 $U_1$ 的上确界。另一证法是对 $F$ 整体平移用[平移公式 (2)](../../20261211-conformal-locality/local/translation.md)，中间壳给 $C/R$，再将壳乘 $H$ 作为外测试，对中心化的 $F$ 用[偶混合 (4)](../../20261211-tangent-uniqueness/fk/even.md)得 $C_\epsilon R^{-2\alpha}$，最后对高度积分。独立性让 (2) 分别用于两层。缩小 $c$ 后正好得到 $\mathscr Z_1$ 的两项上盖。

## 计算整面系数

记 $K_F(s)=\mathcal L_X[F X(se_3)]$，$s\ge1-a$，其中分离点用[小壳投影](../../20261211-conformal-locality/local/point.md)解释。欧氏不变性和[磁荷传递 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)保证核只依赖距离。由[孤立远腿 (1)](../../20261211-tangent-uniqueness/thermal/far-leg.md)及[磁荷次项的下界证明](../../20261211-tangent-uniqueness/thermal/read.md#两种投影各保留一项)，有
$$
       K_F(s)\ge c_\epsilon>0\quad(1-a\le s\le1+a),\qquad
       |K_F(s)|\le C_\epsilon s^{-2\alpha}\quad(s\ge1-a).           \tag{3}
$$
下界具体在 $\phi$ 的正区取两个互离小体盒，只保留一磁点在各盒的项，其余由 GKS 非负。在格分母 $N$ 上，两点间距 $r\asymp_\phi N$，且 $r/N$ 小到可用孤立远腿。该式的双域臂 $p(sN)\gtrsim_\phi q_r$，由[固定倍径比较 (1)](../../20261211-tangent-uniqueness/thermal/separation.md)及 $p(2r)\asymp q_r$。三枚磁腿和一枚远荷留下归一因子 $\asymp1/q_N$，故有统一正下盖。先用第三腿的任意窄概率窗，后取点即得。上界将 $F$ 与磁点分别投到半径 $s/8$ 的壳，远段偶混合付 $C_\epsilon s^{-2\alpha}$，磁点的 $g(s)$ 与总磁荷的 $1/g(s)$ 相消，有限倍率如前处理。

对平面点 $w$ 与平面平移 $z$，独立性、中心化及壳替代给
$$
 \Lambda[(\tau_z Z)D(w)]
  =2c\left[K_F\!\left(\sqrt{|z-w|^2+(1-a)^2}\right)
            -K_F\!\left(\sqrt{|z-w|^2+(1+a)^2}\right)\right].
$$
该差在平面上绝对可积，由 (2) 投到距离 $|z-w|$ 固定小倍的壳，所余磁点和远荷仍互相抵消。单项不必绝对可积。先积 $|z-w|\le L$，两项分别换元为 $s$，面积元 $2\pi s\,ds$。上端两半径的平方相差 $4a$，故由 (3) 上端差趋零。再对任一面概率窗的 $w$ 积分，得到
$$
            \boxed{\quad k_{1,Z}
                   =4\pi c\int_{1-a}^{1+a}s K_F(s)\,ds>0 .\quad}   \tag{4}
$$

## 对整层估计的后果

由 [10 端局部检验 (4)](../../20261211-ising-c4-10-replica-coupling/boundary/probe.md#统一估计)，对固定光滑奇柱 $W$，小高度下 $B_{t,Z}(W)=k_{t,Z}d(W)+o(1)$。对任意实际切线，取该端[外层读数 (2)](../../20261211-ising-c4-10-replica-coupling/boundary/join.md#构造外端)使 $p(W_n)\to0$、$d(W_n)\to1$、逐表梯度由同一固定窗控制。逐个 $n$ 取充分小 $t_n$ 和 (1) 的 $Z_n$，则 $B_{t_n,Z_n}(W_n)\ge c_0/2$。横向可截到同一固定紧片，因为支撑外留正缓冲后的尾由 (2) 对每个固定 $n$ 随 $t_n$ 趋零。把平面积分写成网步 $L t_n$ 的点阵对网格原点的平均，固定 $L$ 足够大。存在某个网格原点使对应的离散有号和至少 $c_0/(3L^2)$，此时各小球的固定倍缓冲互离。故即使只用紧局部单层偶读数，整层逐片绝对和也不能统一由随 $p$ 消失的函数上盖。

这条论证单独使用时没有分辨率代价的控制，也没有证明应力本身的 $k$ 非零。后两点的区别见[应力片](stress.md)。
