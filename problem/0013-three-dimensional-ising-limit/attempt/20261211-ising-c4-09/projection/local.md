# 无源盒的虚磁化及任意外方向的局部变化

Lacia，ising-max-09。候选。题定三维临界零场最近邻单位耦合无限自由原格。$g_s^2=G(0,\lfloor s\rfloor e_1)$，$s\ge1$。采用[启动 (1)][start]（71cd759d）、05 的[复鞅差 (1)、(4)][mart]及[方向版][direction]（49a80232）、[正钉覆盖 (1)][cover]（ce77770f）、[实中转 (2)–(3)][relay]（cb03ec58）和[有序翻转 (1)][order]（dffe9819）。这里把正方向导数同**给定中心点的导数**比较。只在局部虚磁化小的尺度使用，角表的全局首根余量不计费。

## 局部估计

$u\ge0$ 为有限支撑角表，$F(u)<1$。取 $Q_{5L}(o)$ 内无源，$w$ 为支在该盒外的非负有限表。置
$$
   q_j=-D_j\log M(u),\qquad p_j=D_w q_j,\qquad
   p_*=\sup_{j\in Q_L(o)}p_j .
$$
对任意固定 $m>0$，存在 $d_m>0,C_m<\infty$ 和不依赖 $m$ 的 $\eta>0$ 使
$$
 \boxed{\begin{aligned}
       q_o\le d_m g_L,\qquad 1\le s\le c L
      \quad\Longrightarrow\quad
       &\sup_{j\in Q_s(o)}|q_j-q_o|\le C(s/L)^\eta q_o,\\
       &\sup_{j\in Q_s(o)}|p_j-p_o|
          \le C_m[(s/L)^\eta p_o+(s/L)^m p_*].
 \end{aligned}}                                                   \tag{1}
$$
$c>0$ 是固定小常数。可将 $p_j$ 换成 $h_j=D_j J$，$J$ 为远磁荷，即取 $w$ 为远站除以其对原点的二点，逐固定表先送远。此时
$$
     \sup_{j\in Q_{c L}(o)} h_j\le 1+C J(u) q_o .                \tag{2}
$$
因而 (1) 右侧的 $p_*$ 也可换成 (2)，只须把起始半径减为固定小倍数。第二项的相对大小未必仅由 $s/L$ 决定。

## 先取小相位

对盒 $P$ 写 $\Phi_P$ 为全正钉扎相位，$D_P=D_w\Phi_P$，$U_P$ 为给定图样后归一特征函数的虚部，$V_P=D_w U_P$，按[复鞅差][mart]的定义。先保证 $\Phi_{Q_L}\le B$，$B$ 可任意预定小。具体地，由[启动 (1)][start]先得 $\Phi_{Q_L}<1/32$。$U_{Q_L}$ 递增居中，只读内壁，$E[U_{Q_L}\sigma_o]=q_o$。与[面积式 (1) 的初分片][area]相同，用[实中转 (3)][relay]得
$$
       \Phi_{Q_{c_0 L}}\le C q_o/g_L .
$$
这里只需保留固定小的 $c_0>0$。因此下文写 $L$ 时先把 $L$ 换成这个小倍数，取 $d_m$ 充分小。所有原先的 $p_*$ 仍可作上盖。

若 $H$ 是仅读 $Q_l(z)$ 内壁的递增奇函数，$l$ 充分大，则
$$
 \begin{aligned}
      E[H\mid Q_{\lfloor l/K\rfloor}(z)+]
                       &\le C E[H\sigma_z]/g_l,\\
      |E[H(\sigma_j-\sigma_z)]|
                       &\le C(s/l)^{\eta_0} E[H\sigma_z]
                    \qquad (|j-z|_\infty\le s\le c_1 l).         \tag{3}
 \end{aligned}
$$
$K$ 是固定大整数。首行即[实中转 (3)][relay]对全正内图样的结论。次行按该稿证明用 FKG 将 $H$ 乘真实零场壁边际分解为有序图样差的正组合。对每一份在半宽 $2s$ 的盒上用[有序翻转 (1)][order]，先将 $\sigma_j$ 换成在该盒壁的预测，磁系数为一，预测至多 $C g_s$，故余项有共同相对幂。对 $\sigma_z$ 的预测同理。$s$ 有界可直接用原站。取 $H=U_{Q_L}$ 得 (1) 的首行，因为给定盒不会改变与盒内自旋的配对。(2) 来自 $h_j\le1+J q_j$。

## 外方向的费用回到中心

若 $P=Q_l(z)\subseteq Q_L(o)$，则 $\Phi_P\le B$。由[复鞅差 (1)][mart]及其[方向版][direction]，
$$
       H_P=V_P+C_2 B D_P U_P
$$
为递增奇函数，$V_P(+)\ge c D_P$，$\|U_P\|_\infty\le C B$。$H_P$ 只读内壁，因为 $u,w$ 都支在盒外，这是用无源条件处。对 $A=Q_{\lfloor l/K\rfloor}(z)$，塔式及 $U_A(+)\ge0$ 给
$$
      cD_A\le E[H_P\mid A+]
         \le C (p_z+C_2 B D_P q_z)/g_l .
$$
又 $q_z=E[U_P\sigma_z]\le C B g_l$，用中心预测即可。因此
$$
       D_A\le C p_z/g_l+C B^2 D_P .                              \tag{4}
$$
$D$ 在本节只表示角导数，不是一次范数。中心相同可反复用 (4)。

需要控制 (4) 的起点。先在 $Q_L$ 内取所有满足 $|z-o|_\infty+2l\le L$ 的盒，$l\ge1$，另取盒内任意单站。令 $T$ 为 $g_lD_{Q_l(z)}$ 及单站 $D$ 的最大值。单站值为 $p_z/(1+q_z^2)\le p_*$，有界半径由[正钉覆盖 (1)][cover]得 $O_K(p_*)$。大半径时，以中心在 $Q_l(z)$ 内、半宽 $\lfloor\lfloor l/2\rfloor/K\rfloor$ 的至多 $C_K$ 个小盒覆盖它。每个小盒的同心半宽 $\lfloor l/2\rfloor$ 盒仍在最大值所用范围。逐个用 (4)，再用已知总相位小的正钉覆盖及固定倍率比较，得到 $T\le C_K p_*+C_K B^2 T$。取 $B$ 足够小，有 $T\le C p_*$。

固定中心 $o$ 后从 $\lfloor L/2\rfloor$ 反复用 (4)，将 $B$ 再减小，使 $C B^2 g_{\lfloor l/K\rfloor}/g_l\le (2K)^{-2m-2}$ 于所用各步。逐级求和，整数截断及末次宽度变化用 $D$ 对盒的包含单调性，得
$$
       g_l D_{Q_l(o)}\le C_m[p_o+(l/L)^{2m+2}p_*],
                                \qquad 1\le l\le L/2 .            \tag{5}
$$
不定中心不能把 (5) 中的 $p_o$ 换成盒内的最小值而保持同一套嵌套盒。

最后选 $l$ 可比于 $\sqrt{sL}$，用 (3) 次行分别作用于 $H_P,U_P$，$P=Q_l(o)$。$V_P$ 与 $P$ 内任一站的配对给 $p_j$。误差至多为
$$
       C(s/l)^{\eta_0}(p_o+C B D_P q_o)
         \le C_m(s/l)^{\eta_0}\left[p_o+(l/L)^{2m+2}p_*\right].
$$
这给 (1)，可取 $\eta=\eta_0/2$，常数吸收最初半径损失。取 $c$ 充分小使 $s\le c_1 l$。格上各次条件化均在有限站集，先在充分大的自由宿主做有限图部分，再传有限站图样及其导数。整个论证无需给连续场选择逐点条件概率版本。

[start]: ../rank/start.md
[area]: area.md
[mart]: ../../20261211-ising-c4-05/zero/martingale.md
[direction]: ../../20261211-ising-c4-05/zero/direction.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[relay]: ../../20261211-ising-c4-05/relay.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
