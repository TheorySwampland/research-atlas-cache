# 两端速度算子的全空间估计

2026-12-12 UTC。纸面证明，使用 [旧稿的平衡规范](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/balanced-descendant.md) 和 [端点行](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/endpoint-kernel-low-frequency.md)。这里保留单字和空内部，去除原估计的有限秩余项，允许任意动量、任意待比较的标量速度及一段横场变化。最后给出两个动量的谱投影之间的夹角下界。

## 定义与结论

在左锚定字空间取 $D_p=i L_p/2$，$\xi=e^{-ip}$，$z=e^{ip}$。令 $D_{p,a}$ 在长至少二的字上，把最左、最右两个占据点的横场系数改为 $a$，即 $Z\mapsto aY,\ Y\mapsto-aZ$。其余横场，包括单字的，保持 $g$。这是反自伴生成元的有界反自伴扰动。记 $S_L,S_R$ 分别交换首、末字母 $Y,Z$，遇 $X$ 给零，令
$$
C=-g(S_L-S_R).
$$
它是自伴算子，单字上为零。以下取题定 $g,h$ 和 $g/\sqrt2\le a\le g$。

**定理。** 存在统一常数 $c>0$，使对所有 $p,a$、任意实 $v$、任意向量 $b$ 有
$$
\boxed{\displaystyle
\|(C-v)b\|+\|[D_{p,a},C]b\|+
\|[D_{p,a},[D_{p,a},C]]b\|\ \ge\ c\|b\| .}
\tag{1}
$$
迭代对易子用有界延拓。因而对任意实 $\omega$，在生成元定义域内有
$$
\|(C-v)b\|+\|(D_{p,a}-i\omega)b\|\ge c'\|b\|.
\tag{2}
$$
更一般地，任意 $T>0$ 有一致的 $c_T>0$ 使
$$
\int_0^T\|(C-v)e^{sD_{p,a}}b\|^2\,ds\ge c_T\|b\|^2 .
\tag{3}
$$
在旧稿定义的零动量不可观测本征空间中不剩任何向量。特别地，[旧稿的辅助耗散预解式界](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/endpoint-damping-resolvent.md) 适用于整个空间。本题没有这种耗散，本篇没有以其代替原动力学。

首末有限位替换的有限阶迭代对易子一致有界，理由同 [单端证明](speed.md#左边界代数)，两端接触时只多有限秩项。若 (3) 失败，使左边趋零的单位向量序列必有 $v$ 有界。向量函数 $e^{-sD_{p,a}}(C-v)e^{sD_{p,a}} b$ 的前三阶导数一致有界。先从积分得一致趋零，再以差商依次得一、二阶导数趋零，与 (1) 矛盾。(2) 由 (3) 及 $\|e^{sD_{p,a}}b-e^{is\omega}b\|\le s\|(D_{p,a}-i\omega)b\|$ 得到，$|v|$ 大时直接用第一项。

## 内部字母的移位

内部字空间为所有有限字的 $\ell^2$，含空字 $o$，两端均允许 $I$。记 $L_A,R_A$ 为在内部字左、右添加字母 $A$ 的等距算子，$J_L,J_R$ 只在内部首、末位交换 $I,Z$，其余为零，空字上也取零。这里 $L_A$ 的下标是字母，与动量下标区别。取
$$
B_L=\xi L_X+z L_X^*,\qquad B_R=R_X+R_X^* .
$$

下面用一个离散半线事实。若 $S$ 为等距算子、$Q=1-SS^*$，有界自伴 $B$ 与 $S,S^*$ 对易，$\|B\|$ 一致有界，则对任意有界向量序列 $f$，
$$
(S+S^*-B)f\to0\quad\Longrightarrow\quad Qf\to0 .
\tag{4}
$$
各算子可以随序列变化。令 $f_j=Q(S^*)^j f$，则对固定 $j$ 有 $f_j-u_j(B) f_0\to0$，其中 $u_0=1,\ u_1=t,\ u_{j+1}=t u_j-u_{j-1}$。对每个实 $t$，$\sum_j |u_j(t)|^2=\infty$，由特征根或正弦公式直接得到。连续的部分和单调增加，在每个紧集上一致趋于无穷。由谱定理及 $\sum_j\|f_j\|^2\le\|f\|^2$ 即得 (4)。

分出纯 $X$ 内部串（含 $o$）子空间。其余每个内部字可唯一写成 $X^i w X^j$，$w$ 非空且两端不是 $X$。在各个这样的 $w$ 上，两个添加 $X$ 的算子是独立坐标上的单边移位。故由 (4)，
$$
\begin{array}{ll}
(4a-B_L-B_R)v_0\to0
&\Longrightarrow\quad
(1-L_X L_X^*)v_0,\ (1-R_X R_X^*)v_0\to0,\\
(B_R-B_L)u+\beta o\to0
&\Longrightarrow\quad
L_Y^*u,\ R_Y^*u,\ J_Lu,\ J_Ru\to0 .
\end{array}
\tag{5}
$$
$u,v_0$ 均为有界序列。第二行无需分析纯 $X$ 子空间，因为右边的算子在那里全为零。第一行的纯 $X$ 子空间上，$B_L+B_R$ 是同一个单边移位乘 $1+\xi$ 再加伴随。若系数模趋零，则 $4a$ 远离零，整个分量趋零。否则沿系数模有正下界的子列除以其模后用 (4)，得到空字分量趋零。这样覆盖所有子列。

## 零速度的接触行

若 (1) 失败，取单位反例序列，因 $C$ 只有谱值 $0,\pm g,\pm2g$，沿子列可令 $v$ 固定为其中一个，并把 $b$ 投到相应特征空间。所改范数趋零，迭代对易子的界不变。以下省略序列下标，记 $D=D_{p,a}$。在所选特征空间内，$[D,C]b\to0$ 保证 $D b$ 投到其它特征空间的部分趋零。这些交叉块按有界对易子解释。

先取 $v=0$。写
$$
b=s_X X+s_Y Y+s_Z Z+(XX)f+(YY+ZZ)u+(YZ+ZY)v_0.
$$
括号表示把内部字放到两个端点之间，不用归一化。取 $D b$ 在下表中的坐标。端点写成和差时，读取相应坐标的和差。各行均在 $\ker C$ 的正交补。
$$
\begin{array}{c|l}
YY-ZZ &(4a-B_L-B_R)v_0\\
XY+YX &(2h+J_L+J_R)(u-f)+(zL_Y^*+R_Y^*)v_0\\
XZ &-R_Y f+zL_Y^*u+(h+J_L)v_0+s_Y o\\
ZX &-\xi L_Y f+R_Y^*u+(h+J_R)v_0+\xi s_Y o\\
YZ-ZY &(B_R-B_L)u+(\xi-1)s_X o .
\end{array}
\tag{6}
$$
这些等式逐字成立。场作用在首、末位分别用 $a,h$，作用在内部的项对各端点组合相同而消失。左外延将活动首位 $X,Y$ 送到 $-\xi ZY,\xi ZX$，左收缩将 $ZX,ZY$ 送到 $-z Y,z X$。右端同理而无相位。内部首键在首位活动时给出 $J_L$，末键给 $J_R$。两个端点相邻时，键有作用只会缩成单字，对表内的双端输出为零。单字 $Y$ 的两个外延给第三、四行的空字项，单字 $X$ 的外延给末行。这些正是不能由长字公式省略的项。

令各行趋零。(5) 给 $J_Lv_0,J_Rv_0,L_Y^*v_0,R_Y^*v_0\to0$，也给 $L_Y^*u,R_Y^*u,J_Lu,J_Ru\to0$。故第三行成为
$$
-R_Y f+h v_0+s_Y o\to0.
$$
三项两两渐近正交，因为 $v_0$ 渐近集中在末字为 $X$ 的内部串上。因此 $f,v_0,s_Y\to0$。第二行再给 $2h u\to0$，故 $u\to0$。末行还给 $(\xi-1)s_X\to0$。

只剩 $b_0=s_X X+s_Z Z$。有 $C b_0=0$ 且 $C D b_0\to0$，后者支撑在长至多二的字上。因此二阶对易子条件给 $C D^2 b_0\to0$。在 $D^2 X$ 中，跨度三只有 $-2\xi ZXZ$，而 $D^2 Z$ 的跨度至多二。因为 $C(ZXZ)$ 范数为 $\sqrt2 g$，先得 $s_X\to0$。再由 $D^2 Z$ 的双字部分 $g(XZ+\xi ZX)$ 得 $s_Z\to0$，矛盾。

## 非零速度

记 $E_s=(Y+s Z)/\sqrt2$，$s=\pm1$。若 $|v|=2g$，相应空间为 $(E_s E_{-s})f$，$v=-2gs$。读取 $D b$ 的 $(E_{-s} E_{-s})$ 坐标，得到
$$
s(a-B_L/2)f\to0 .
$$
确实，首位横场贡献 $sa$，外延 $Y\to\xi ZX$ 和收缩 $ZX\to-zY$ 投向另一符号后给 $-s B_L/2$。其它项不能给该输出。由 (4) 得 $(1-L_X L_X^*)f\to0$。再取 $(X E_{-s})$ 输出，
$$
(h+J_L+s z L_Y^*)f/\sqrt2\to0 .
$$
此时 $J_L f,L_Y^* f\to0$，故 $f\to0$，矛盾。

若 $|v|=g$，写为 $(E_s X)f+(X E_{-s})u$，$v=-gs$。取 $(E_s E_s)$ 和 $(E_{-s}E_{-s})$ 输出，分别只有第一项改动右端、第二项改动左端的贡献。于是
$$
(h+J_R+s R_Y)f\to0,\qquad
(h+J_L-s\xi L_Y)u\to0 .
$$
将第一式投到内部末字为 $Y$ 的部分，第二式投到首字为 $Y$ 的部分。$J_R,J_L$ 项消失，添加字母的项保持全范数。因 $|h|<1$，得 $f,u\to0$，矛盾。这样所有谱值均已排除，(1) 成立。

## 不同动量的谱投影

取 [平衡规范](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/balanced-descendant.md)，记跨度为 $N$，首末位活动投影为 $\Gamma_L,\Gamma_R$，
$$
G_k=\exp(ik(N-3-\Gamma_L+\Gamma_R)/2),\qquad
\widehat L_k=G_k L_k G_k^*.
$$
在该规范中，左伸缩和右伸缩均无相位。长至少二的首位 $Z\to Y$ 带 $e^{-ik/2}$，末位带 $e^{ik/2}$，反向取共轭。其它作用不变。给定实动量代表 $k_1,k_2$，要求 $|k_1-k_2|\le\pi$，置
$$
p=(k_1+k_2)/2,\quad d=4\sin((k_1-k_2)/4),\quad
a=g\cos((k_1-k_2)/4).
$$
从上述相位知
$$
H_i=G_p^*\widehat L_{k_i}G_p,\qquad
H_1-H_2=d C,\qquad
(H_1+H_2)/2=-2i D_{p,a}.
\tag{7}
$$

**推论。** 给定任意两个谱窗，中心 $\omega_i\in\mathbb R$，半宽 $\epsilon_i\ge0$，令 $P_i$ 为 $\widehat L_{k_i}$ 的对应谱投影。有统一常数 $c_0>0$，使每个单位向量 $b$ 都满足
$$
\|(1-P_1)b\|+\|(1-P_2)b\|+\epsilon_1+\epsilon_2
\ge c_0 |k_1-k_2|.
\tag{8}
$$
因而若两半宽之和至多 $c_0|k_1-k_2|/2$，则 $\|P_2P_1\|^2\le1-c_0^2|k_1-k_2|^2/4$。这里比较的是**平衡规范中的两个向量空间**，并非任意动量依赖的规范变换都保持这种夹角。

证明时同时共轭回 (7) 的空间。若 (8) 不成立，取 $d\ne0$ 且左侧为 $o(|d|)$ 的序列。则对 $|t|\le1$，
$$
e^{it H_i}b=e^{it\omega_i}b+o(|d|)
$$
一致成立。两演化之差的算子范数至多 $|t d|\|C\|$。故 $v=(\omega_1-\omega_2)/d$ 一致有界。具体地，可先固定足够小的时间区间使 $|td|\|C\|<1$，相位差在该区间不能过 $\pi$，再在端点用正弦下界。

令 $F(t)=e^{-it(\omega_1-\omega_2)}e^{-itH_2}e^{itH_1}$。有
$$
(F(t)-1)b=o(|d|),\qquad
F'(t)=i d e^{-it(\omega_1-\omega_2)}e^{-itH_2}(C-v)e^{itH_1}.
$$
因为 $H_1-H_2=d C$、$[H_2,C]$ 一致有界，二阶导数算子范数为 $O(|d|)$。差商给 $(C-v)b\to0$。由 (7) 和 Duhamel 公式，用 $H_1-dv/2$ 的演化逼近平均生成元的演化时，误差至多
$$
\tfrac{|d|}{2}\int_0^t\|(C-v)e^{isH_1}b\|\,ds=o(1)
\qquad (0\le t\le1).
$$
因此 $e^{2tD_{p,a}}b=e^{it(\omega_1+\omega_2)/2}b+o(1)$，与 (3) 矛盾，证毕。

这里的夹角下界随动量间隔趋零。平衡规范中的能量向量在 $k=0$ 附近只变 $O(k^2)$，故极窄谱窗至少要转动一阶。这种约束和连续性方程相容，仍未给出在 $k^2$ 窗口中的完整谱质量。
