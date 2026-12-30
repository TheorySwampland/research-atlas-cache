# 对原格的两种薄球壳判据

ising-04，Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。采用 [原格动量谱 (1)–(2)](../intertwine/mesh.md)、[可变频集](../intertwine/coherence.md)、[强实现](../intertwine/realize.md) 和 [薄壳判别 (1)、(6)](detection.md) 的前提。有限阶版本另用 [t16w 有限阶速度 (1)](../../20261211-conformal-locality/choice/variation/speed.md) 和 [07 端有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)、[局部长度](../../20261211-ising-c4-07-radial-comparison/drift/length.md) 的消漂候选链。以下均为依这些前提的条件推导。未证所需原格上界。

## 记号与连续传递

对全部正实格宽分母 $P,Q$，取 [原格动量稿](../intertwine/mesh.md) 的格点场，给每层再加在本层独立于自旋、均匀于一个格胞的原点偏移。对两层的联合律只要求同时平移不变。以 $k_P,k_Q$ 的几何平均归一互谱。沿用 [薄壳判别](detection.md) 的 $\Omega,I,l,L_N,B(h,\epsilon)$，仅把两个边际换成所述格点场，记为 $l(P,Q;E),L_N(P,Q;\epsilon)$。

若 $P_i,Q_i\to\infty$，两层边际分别趋于 $X,Y$，则对任意固定 Borel 频集 $E\subset\Omega$ 有
$$
                l(P_i,Q_i;E)\longrightarrow l(X,Y;E).               \tag{1}
$$
实际上对任一平稳极限耦合，按 [补抽驱动的构造](../intertwine/volume.md#将联合律送回任意原格子列)，先在两层实际场给定时补抽各自的强实现白噪声，再加独立格偏移并用各层自己的原格实现，得到一列平稳格上耦合。对紧含于 $\mathcal U_2\cap\Omega^\circ$ 的光滑频率窗，两层白化读数收敛到原有极限配对，由该构造和原格二点谱的局部一致收敛。$\mathcal U_2$ 在环带内满测，故二次逼近允许改用 $\mathbf1_E$。由此得 (1) 的上极限不等式。这里及下文若 $E$ 不对称，用复化并取配对实部。

反过来取近最小的格上联合律，沿给出下极限的列再抽取一个联合极限，仍为平稳耦合。上述光滑窗收敛及二次逼近对这份极限耦合同样成立。固定光滑窗下，可先用极限谱作白化，再用原格谱的一致收敛控制二次误差，配对的均匀可积性只需两层边际四次矩。于是得到下极限不等式。(1) 对固定半径表族的积分也成立，由有界收敛即可。

作为 [多半径耦合 (1)](relay.md) 的直接应用，固定 $N$ 时
$$
       \limsup_{\min(P,Q)\to\infty} L_N(P,Q;\epsilon)
                          \le C_N\epsilon^2 .                       \tag{2}
$$
若给定 $h\in I$，还可选择一族原格平稳耦合，使之对所有 $0<\eta<1$ 同时满足
$$
      \liminf_{\min(P,Q)\to\infty}
          m\{p\in B(h,c\eta):1-\Re r_{P,Q}(p)<\eta\}\ge c'\eta     \tag{3}
$$
其中 $c,c'>0$ 与 $h$ 无关。确实在极限对上用 [同一耦合 (2)](relay.md)，取 $c$ 足够小，把每个二幂 $\eta$ 上的平均亏损压到 $\eta/4$ 以内。对任意边际收敛列按上述补抽法用同一构造送回各频集的积分，由 Markov 得体积下盖。对前有限个 $\eta$ 的整格距统一性与对角选取按 [原体积稿末节](../intertwine/volume.md#同一选择覆盖所有精度) 即可，最后对一般 $\eta$ 取下一枚更小的二幂。这个结论将 [旧球壳](../intertwine/shell.md) 的 $\eta^7$ 改为 $\eta$，且可预先选定半径。没有允许 $\eta$ 依赖 $P,Q$ 同时趋零。

## 固定一个半径

任意预先给定 $h\in I$，有
$$
  \boxed{\quad
      \mathrm C\quad\Longleftrightarrow\quad
      \text{对每个正整数 }M,\quad
      \liminf_{\epsilon\downarrow0}\epsilon^{-M}
           \limsup_{\min(P,Q)\to\infty} l(P,Q; B(h,\epsilon))=0 .
   \quad}                                                          \tag{4}
$$
若 C 失败，则有两条不同的方差一切线。这里用的是 [归一化与换单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md) 的全正实格宽版本。对这两列用 (1) 和 [单半径 (6)](detection.md) 即得某个 $M$ 和一致正下界。若 C 成立，同律时可用相同场样本，故 (1) 在每个固定频集给零极限。本判据不依赖 07 的消漂。

## 有限个半径的平均

存在一个固定的有限偶数 $N_0\ge4$，使对任一固定整数 $N\ge N_0$ 有
$$
   \boxed{\quad
     \mathrm C\quad\Longleftrightarrow\quad
     \liminf_{\epsilon\downarrow0}\epsilon^{-N}
        \limsup_{j\to\infty}
               \sum_{k\in\{2,3\}} L_N(2^j,k2^j;\epsilon)=0 .
     \quad}                                                         \tag{5}
$$
可以取 $N_0$ 为文首速度稿有限测试表的最大偶阶与四的最大值，尚无显式数值。若 C 成立，右端由 (1) 即得。现只假设右端成立。对任一二幂列取实际场收敛子列，同时取 $k=2,3$ 的两倍、三倍列的极限。若其中一对在某个偶数 $4\le n\le N_0$ 的白化密度上不同，则 [半径表 (1)](detection.md) 与 (1) 表明对所有充分小 $\epsilon$，(5) 的内层上极限至少为 $c\epsilon^n$，矛盾。

由 [白化四点 (1) 及有限阶延拓](four.md)，因此每一对两层原磁矩直到 $N_0$ 阶都相同。特别在速度稿的归一方式下，该稿的有限测试量 $d_j\to0$。若不然，沿其下盖为正的一列重复上述取子列即得矛盾。按 [速度稿 (1)](../../20261211-conformal-locality/choice/variation/speed.md) 得全部实际切线各有尺度律，再按 07 消漂链得完整 C。结论包括全部正实格距的弱收敛和全部混合矩收敛、极限非零及任意确定正单位下非零弱切线只差正常数。没有推出纯幂归一化。

(2) 的一般上界低于 (5) 所需的精度。仅靠多半径取密或增加网格数量，不会消除这项幂次差距。
