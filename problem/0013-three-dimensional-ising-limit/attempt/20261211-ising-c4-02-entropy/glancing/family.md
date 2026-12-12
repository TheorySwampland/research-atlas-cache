# 覆盖全部实际切线的单个边缘检验

Lacia，ising-max-02。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。目标是 [Comparator C][statement]（e07f0cf4）。接[静止角零检验 (1)–(6)](scalar.md)（8259c28c）、[有号边缘](edge.md)、[磁波](magnet.md)、[参考比较](order.md)、[识别磁点](spin.md)（50212c08）。尤其用 06 [固定自旋短长度 (1)][short]、t16w [换单位 (3) 后][inverse]、[有限层能量 (1)–(3)][integer] 和本端[零静止角判据 (2)][threshold]。接回 C 用 t16v [格胞与格站][mesh]、07 [共轭 (3)–(4) 的推论][drift]（Git blob d2ea639b5ae5、d61ac55f1cee）及实际切线紧性、矩和滑动幂输入，保留各稿的候选状态。以下没有确认新的 Lean 结果或完整全链。

本页不用伸缩平均，不预先给定指数。在一份同时记录全部实际切线的二次空间上，给出一个**严格正的下盖**，其取等与 C 等价。现在缺的就是取等，不能据此声称 C 成立。

## 一份固定的可数记录

取实际磁切线紧集，改用 $K_X(1)=1$ 的二点单位，$g_X(t)^2=K_X(t)$，$h_X(u)=g_X(1/u)/\sqrt u$。从中取可数稠密表，将表中各元素按
$$
          X\longmapsto\sigma_l X=X(l\,\cdot)/g_X(l)
                                 \quad (l\in\mathbb Q_{>0})
$$
的所有像也放入。这里 $\sigma$ 按**倍率**记，等于逆权稿的 $\sigma_{\log l}$。可重复项。记表为 $(X_i)$，取任意固定 $w_i>0,\ \sum_i w_i=1$，例如按正整数编号的 $2^{-i}$。可数记录用紧性及可数决定族，不假定另有动力系统遍历性。直接取带权 Hilbert 直和 $\mathcal K=\bigoplus_i^{w_i}\mathcal K_i$ 及相应的物理直和。测量同一张网的真实长度、静止角、共同光荷和磁列，绝不在各个量处分别选切线。

在 $\mathcal K_i$ 写 $L_{s,i}^0=\{\Lambda_i\le s\}\cap\ker S_i$。$z_{s,i}$ 为 $L_{s,i}^0$ 上真实低质量首项 $c_{X_i}$ 的 Riesz 代表。令
$$
 \begin{aligned}
      z_s&=(z_{s,i})_i,\quad F_i(s)=\|z_{s,i}\|^2,\qquad
      F(s)=\|z_s\|^2=\sum_i w_i F_i(s),\\
      q(t)&=\frac{z_{|t|}}{F(|t|)}\quad(t\ne0).
 \end{aligned}
$$
$M=\bigoplus_i M_i$ 为真实质量。由 06 短长度估计及用频宽 $s$、频率零点值一的磁余弦窗测试，有共同两面界
$$
       F_i(s)\asymp h_{X_i}(1/s)^{-2}
                       =\frac{1}{s K_{X_i}(s)} .                    \tag{1}
$$
特别各 $F_i$、$F$ 在正紧带一致上下有界，右连续且非减。对每个 $i$，投影嵌套且在任意固定大带上可用同一代表截短，右连续由真交投影从上取交。按直和得到同一结论。写 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$ 为滑动幂的两端，$0<\delta_-\le\delta_+<1/4$，则 $s\ge1$ 时 $c s^{2\delta_-}\le F(s)\le C s^{2\delta_+}$，$s\le1$ 时交换两端指数。$q$ 是二次空间值的偶温和分布，零端普通局部可积。

## 内部条件

以下条件与 C 等价，
$$
    \boxed{\quad
      \operatorname{supp}\mathcal F_t
             \big(\mathbf1_{M\le L}q(t)\big)\subset[-L,L]
                              \qquad(L>0).
       \quad}                                                       \tag{2}
$$
只用 $L$ 的可数稠密正集也足够，由谱投影从上逼近和分布收敛。关键是先在直和中取 $F$，不是逐条以 $F_i$ 作分母。

### 送低质量上端至零

设 (2) 成立，固定一条记录 $i$。取 $0<u<1$，$\Phi_i=J_{X_i}1$，在第 $i$ 坐标用
$$
        a_{i,u}(t)=
         \frac{\langle\mathbf1_{M_i\le u}\Phi_i,z_{|t|,i}\rangle}
              {\|\mathbf1_{M_i\le u}\Phi_i\|^2 F(|t|)} .
$$
则 Fourier 支在 $[-u,u]$，这是连续坐标测试，允许常数依赖 $u,i$。对每个 $t\ne0$，$u\downarrow0$ 极限为 $F_i(|t|)/F(|t|)$，因为 $c_{X_i}(z_{s,i})=F_i(s)$。这一极限还在温和分布意义成立。确实在 $s=|t|\le1/u$ 上，06 稿 (1) 给
$$
      |a_{i,u}(t)-F_i(s)/F(s)|
               \le C (us)^\eta F_i(s)/F(s) .
$$
用了 (1) 及 $\|\mathbf1_{M_i\le u}\Phi_i\|\asymp h_{X_i}(u)$。在 $s>1/u$ 上，直接 Cauchy，因 $h_{X_i}(u)\gtrsim h_{X_i}(1/s)$，上盖仍为 $C F_i(s)/F(s)$。后者不超过 $C/w_i$。这也说明无需对所有 $i$ 同时取极限。

故分布 $F_i(|t|)/F(|t|)$ 的 Fourier 支在原点。它是有界函数，只能为常数。由正半轴右连续性，
$$
                F_i(s)=a_i F(s),\qquad a_i>0,\quad s>0 .           \tag{3}
$$

### 从相同比例到齐次

若 $Y=\sigma_l X$，真实单位换元将 $Y$ 上半径 $r$ 的真交带送至 $X$ 上半径 $lr$ 的真交带，低质量系数乘 $(\sqrt l\, g_X(l))^{-1}$。所以
$$
                 F_X(lr)=F_Y(r)/(l K_X(l)).
$$
对记录内每枚有理倍率的像用 (3)，除以 $r=1$ 时的同一式，
$$
           F(lr)/F(l)=F(r)/F(1)\qquad(l\in\mathbb Q_{>0},\ r>0).
$$
从上取有理极限覆盖所有 $l>0$。由单调乘法函数的分类和 (1)，存在 $\delta\in[\delta_-,\delta_+]$ 使
$$
               F(s)=F(1)s^{2\delta},\qquad
               F_i(s)=F_i(1)s^{2\delta}
                                   \quad(i\text{ 任意}).             \tag{4}
$$
此步只确定真交上的首项范数。还没有把实际二点 $K_X$ 当作纯幂。

### 逐条识别全律

由 (2)–(4)，每一 $i$ 上
$z_{|t|,i}/(F_i(1)|t|^{2\delta})$ 都满足相同质量带宽。可直接逐条用[静止零行的参考比较](scalar.md#参考比较只需能量上盖)。该节用逆权的步骤只是幂律 Gram，已由 (4) 替代。具体以 $d(F_i(1)r^{2\delta})$ 作参考长度测度，等距 $\mathscr E_i$ 把区间指标送至 $z_{r,i}$。由[带宽 (4)](order.md)得参考低质量投影上盖；由[有限层能量 (3)][integer]得 $\|M_i\mathscr E_i h\|^2\le\int|h'|^2d(F_i(1)r^{2\delta})$，与低谱上盖的积分反向。于是参考质量完全交织。随后用[识别原磁点](spin.md#识别原磁点)中 (4) 及静止零行的低质量唯一性，得
$$
          z_{r,i}=F_i(1)r^{2\delta} J_{X_i}[b_{\delta+1}(rm)] .
$$
这里也可直接取 $r\downarrow0$，因为 (4) 已令该节的 $a_t(X_i)=1$。故[零静止自旋条件 (2)][threshold]对每个 $i$ 成立，即每个 $X_i$ 的全律以 $d=1/2+\delta$ 伸缩协变。固定 $d$ 的全律伸缩在实际切线紧集上为闭条件，可先取可数有理倍率和可数决定测试，再用连续性。稠密性给出**每一枚实际切线**的同一全律伸缩。至此才可接 07 的慢漂移消去。

反向，若 C 成立，固定探针方差一的实际切线只一枚，换单位关系给其伸缩协变及比值指数。按[门槛检验的伸缩固定部分](test.md#伸缩固定时可达)，$F_i(s)=B_* s^{2\delta}$，$q(t)$ 逐条为 $J_{X_i}[b_{\delta+1}(tm)]$。由该 Bessel 函数的 Beta 密度表示，得 (2)。

## 一枚固定磁波

也可用一个普通极限下盖的等号表述 (2)。取[静止零行检验 (1)](scalar.md)中的 $\mathcal A_R,\mathcal Z_R^0,\pi_R$，换成上述带权直和及对应 $z_s$。取 $g(r)=(r-i)^{-6}$，固定 $\chi(0)=1$ 如[到达波](magnet.md)。以同一有号包络
$$
       f_i(r)=\sqrt{2r}\,g(r)\chi(M_i/r)\Phi_i,\qquad
       w_R=\mathcal G_R(f_i)_i
$$
作测试，负岸取 $-i\sqrt{2|r|}$。定义
$$
 \begin{aligned}
      D&=\int_{\mathbb R}\frac{2|r||g(r)|^2}{F(1/|r|)}\,dr,\qquad
      b_g(r)=\sqrt{2r}\,g(r)q(1/r).
 \end{aligned}
$$
$0<D=\|b_g\|^2<\infty$ 由 (1)。有
$$
 \boxed{\quad
   \liminf_{R\to\infty}\|\pi_R w_R\|^2
           \ \ge\ D+\|H_+(e^{iM/r} b_g)\|^2
           \ \ge\ D,\qquad
   \liminf_{R\to\infty}\|\pi_R w_R\|^2=D
                   \quad\Longleftrightarrow\quad \mathrm C .
       \quad}                                                       \tag{5}
$$
两份不等式用[静止零行检验 (4)–(5)](scalar.md)，只需以下三点。首先磁波逼近逐条成立，普通范数上盖共同。其次有号弱极限的必要支撑用真 $P$，不调用逆权下的 $p_l$ 投影极限。计入 $\mathcal Z_R^0$ 时，在 $b=R B'$ 处的正交性直接对固定 $z_{1/\sqrt{B'}}$ 读取。其在实际长度、静止零行的更小带上是相应的截短代表，由嵌套可得，无须所用 $F$ 连续。最后在 $L^0_{1/|r|}$ 上扣去一维代表的代价正是 $1/F(1/|r|)$，不使用幂。若取等，用[门槛检验 (3) 后](test.md)的下半面换元与正则化得到 (2)，只需 $q$ 在零端有可积幂上盖、无穷端有多项式上盖。反向在 C 下用同一 Beta 密度逼近，极限确为 $D$。同理，单个非负数 $\|H_+(e^{iM/r} b_g)\|^2$ 为零也与 C 等价。

## 全格距、混合矩及正归一化

本页接 07 [有限阶共轭的末段][drift]，保留其球面源流、梯度及解析分块等候选前提。它用每条实际切线各自有全律伸缩这一输入，排除慢漂移，给固定方差规范的唯一切线。具体取 [题面][statement] 的
$$
       M_a(f)=a^3\sum_{x\in\mathbb Z^3}\sigma_x f(ax),\qquad
       z(a)=\big(\mathbb E_\nu M_a(p)^2\big)^{-1/2}
$$
和固定的非负非零高斯探针 $p$。$\nu$ 始终为题定精确临界零场无限体积自由态。由格胞换算、任意正实格距序列紧性和沿弱极限的混合矩一致可积，各条子列的进一步收敛子列指向同一 $\Phi$，故沿**全部** $a\downarrow0$ 的律及任意有限组实 Schwartz 混合矩收敛。$\mathbb E\Phi(p)^2=1$。这里不要求 $z$ 是纯幂。

固定该 $\nu$。任意确定正 $\tilde z$ 若在 $b_j\to0$ 上给非零弱极限，则 $c_j=\tilde z(b_j)/z(b_j)$ 有上界。否则沿趋无穷的子列，标准探针方差一且四阶矩至多三，平方的 Paley–Zygmund 给固定正概率的非小值，和新探针的紧性矛盾。$c_j$ 亦不能沿子列趋零，由标准场律收敛及数乘连续性那将给零律。取任一正聚点 $c$，原非零弱极限就是 $\operatorname{Law}(c\Phi)$。反向用 C 比较标准归一化的每一条非零子列，探针方差一固定比较常数，得到标准规范唯一。以上只比较同一态。未把 A、B、D、E 由不同场给出的存在见证并入 $\Phi$。

**未决。** 尚未由实际模型取得 (2) 或 (5) 的等号。本页给一个不需要知道磁指数、逆权支撑或全自旋增长的检验。该等价不等于证明 C。

[statement]: ../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[integer]: ../../20261211-conformal-locality/horizon/integer.md
[threshold]: ../origin/threshold.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
