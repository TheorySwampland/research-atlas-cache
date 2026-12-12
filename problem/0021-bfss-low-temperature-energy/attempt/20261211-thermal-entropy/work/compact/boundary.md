# 在矩形边界替换实际 Hamiltonian

使用[费米对实现](pair.md)中的记号。先在九套辅助 $U(K)$ 的共同 singlet 内工作。$k\ge16$ 为固定整数，$K=kn$。目标是给出对真实环境压缩算符的有界矩阵字逼近。由于 (5) 的因子可能为零，不能直接对它全局取逆。

## 修正产生算符

定义
$$
 h_k(x)=\big(1-\min(x/k,3/4)\big)^{-1/2},\qquad
 \widetilde B=b\,h_k(T).
$$
按[配对式 (5)](pair.md)，对矩形内输入，它在真实 Fock 空间中的表达为
$$
 \widetilde B=B\,g(T),\qquad
 g(x)=\sqrt{1-x/k}\,h_k(x)\quad(x\le k).
\tag{1}
$$
令 $g(x)=0$ 在 $x>k$，从而 $0\le g\le1$，$x\le3k/4$ 时 $g(x)=1$。取 $B\,g(T)$ 和 $g(T)B^*$ 为在未截断空间中的延拓。矩形空间对二者不变，因越过右边界的产生系数为零，湮灭保持在矩形中。

在 $X,\Pi$ 的表达中用 $\widetilde B$ 代替 $B$ 得到 $\widetilde X,\widetilde\Pi$，取
$$
 \widetilde T_{\rm kin}=\frac n2\sum_i\operatorname{Tr}\widetilde\Pi_i^2,\quad
 \widetilde V=\frac n2\sum_{i<j}
       \operatorname{Tr}[\widetilde X_i,\widetilde X_j]^*
                           [\widetilde X_i,\widetilde X_j],
$$
且质量项及 Yukawa 按同样的代换。总和记为 $\widetilde H$。不同位置种类的费米对是不同模的偶算符，相互对易。这里矩阵乘法按所写次序，算符值的色迹一般不可循环。每种输入的 $T_{L,i}=I+T_i$ 见配对式 (2)。令 $w$ 是非负连续函数，$w(x)=0$ 在 $x\le k/3$，$w(x)=1$ 在 $x\ge k/2$，中间线性。置
$$
  W=\sum_{i=1}^9\operatorname{tr}_n w(T_{L,i}).
\tag{2}
$$
这是各配分的函数，总值在 $[0,9]$ 中。

## 防止单个大色行进入色迹

对任何矩形内单位向量 $\psi_n$（允许任意内部相关与额外系数），若 $\langle W\rangle_{\psi_n}\to0$，则
$$
 n^{-2}|\langle\widetilde H-H^{\rm amb}\rangle_{\psi_n}|\longrightarrow0
      \qquad(n\to\infty,\ k\text{ 固定}).
\tag{3}
$$
$H^{\rm amb}$ 用完整中心，算符期望取原空间的二次型。以下证明还涵盖各秩的混态序列。仅控制矩阵中一个改动因子的归一化 HS 模还不够，必须处理它在乘积内部的作用。

用 $\tau_\psi(A)=\langle\psi,\operatorname{tr}_n(A)\psi\rangle$，$\|A\|_\psi^2=\tau_\psi(A^*A)$，后者是作用在 $e_j\otimes\psi$ 上后对 $j$ 平均。固定一个玻色种类，略去下标，$T_L=B^*B,\ T_R=BB^*$。对 $P=T_L$ 和任意固定整数 $d\ge1$，由 (2) 得
$$
 \limsup_n \tau_\psi(P^d)\le (k/2)^d .
\tag{4}
$$
对 $P=T_R$ 同样成立。具体地，$T_R$ 的矩阵元为 $n^{-1}J_{ij}^R$，这里 $J_{ij}^R=\sum_l a_{li}^\dagger a_{lj}$ 是**未取对偶**的第二指标酉作用。$T_R$ 就是对偶基本表示与该作用的 Casimir 交叉项乘 $-1/n$。在配分 $\mu$ 上，谱点为 $(\mu_i+n-i)/n$，权为 $\dim V_{\mu-e_i}/(n\dim V_\mu)$，不可减者为零。最后一行即便 $\mu_n=0$ 也可按整数权减一，此时谱点为零。这由张量减一格的 Casimir 差直接得到。

给出从 (2) 转移到 $T_R$ 的细节。$T_L$ 的谱点为 $x_i=1+(\mu_i+1-i)/n$，$T_R$ 的谱点为 $x_i-1/n$。令 $\nu$ 为这些 $x_i$ 的等重分布，$\nu^+$ 为加格权的 $T_L$ 分布，$\nu^-$ 为先保留 $x_i$、改用减格权的分布。由[配对式 (7)](pair.md)及改为负号的同一留数公式，
$$
 1+G_{\nu^+}(z)=\prod_i(1+(n(z-x_i))^{-1}),
 \qquad
 1-G_{\nu^-}(z)=\prod_i(1-(n(z-x_i))^{-1}).
$$
对任意确定配分子列取弱极限，若 $\int w\,d\nu^+\to0$，则 $\nu^+$ 的任一极限支撑于 $[0,k/2]$。在无穷远，$\nu^-$ 的同子列极限满足
$G_- =G_+/(1+G_+)$。因 $1+G_+$ 在上半平面的虚部严格为负，该表示可解析延拓到整个上半平面。从而在实 $z>k/2$ 上该表示解析且实值，因 $G_+>0$。由 Stieltjes 反演，$\nu^-$ 的极限在 $k/2$ 上方没有质量。这也可通过正实轴上光滑测试函数的 Poisson 核反演得到。对配分混合态，先由 Markov 丢掉 $\int w\,d\nu^+$ 大于其均值平方根的配分，再用紧性使其余配分的估计一致，最后用 (4) 的[矩阵范数界](pair.md)处理丢掉的部分。故 (4) 亦适用于 $T_R$。

记 $P$ 为上述两种之一，$J$ 为任意一个未修正的基本玻色矩阵 $B_i$ 或 $B_i^*$。要证
$$
 \lim_n\|\mathbf1_{\{P>3k/4\}} J\|_\psi=0 .
\tag{5}
$$
若为 $P=T_L,\ J=B^*$ 或 $P=T_R,\ J=B$ 的同种类组合，用 $T_L B^*=B^* T_R$ 及 $T_R B=B T_L$，由 (4) 和一致有界性直接得到。不同种类时，$P$ 的矩阵元与 $J$ 的矩阵元对易。对任意 $d\ge1$，
$$
 \tau_\psi(J^* P^d J)=\tau_\psi\big((J J^*+\varepsilon_J I)P^d\big),
\tag{6}
$$
其中 $J=B_i$ 时 $\varepsilon_J=1$，取 $B_i^*$ 时为 $-1$。这是将最右因子的**矩阵元**向左移动后，由 CCR 算出
$\sum_j (J_{a j})^*J_{b j}=(JJ^*)_{ba}+\varepsilon_J\delta_{ab}$。
Cauchy–Schwarz 及 (4) 使右端的绝对值上极限至多 $C_k(k/2)^d$。

尚余同种类的 $P=T_L,\ J=B$ 和 $P=T_R,\ J=B^*$。此时
$$
 [P_{ab},J_{ij}]=\varsigma\,\delta_{a j}J_{i b}/n ,
 \qquad\varsigma=1\ \text{或}\ -1
$$
分别由 $J^L$ 和 $J^R$ 给出。逐项展开矩阵幂对易子，
$$
 \sum_b[(P^d)_{ab},J_{b j}]
  =\varsigma\sum_{r=0}^{d-1}(P^r)_{a j}\operatorname{tr}_n(J P^{d-1-r}).
$$
因此 (6) 右端还要加
$$
 \varsigma\sum_{r=0}^{d-1}
  \left\langle\operatorname{tr}_n(J^*P^r)
                 \operatorname{tr}_n(JP^{d-1-r})\right\rangle_\psi .
\tag{7}
$$
不能丢掉这些项。对第二个因子作用于 $\psi$ 的范数由色迹的 Cauchy–Schwarz 至多 $C_k\sqrt{\tau_\psi(P^{2(d-1-r)})}$。对第一个因子的伴随 $\operatorname{tr}_n(P^r J)$，需把 $P^r$ 的矩估计放到输出一侧。为此按 $W$ 的谱把 $\psi$ 先限于 $W\le\epsilon_n$，其中 $\epsilon_n\downarrow0$ 选得使丢弃范数趋零。固定 $d$ 时丢弃误差由 (4) 的[逐字范数界](pair.md)控制。$J$ 的每个矩阵元在配分上只改变一格。由[配对末节](pair.md#有限迹恢复一次荷)，在可能的输出配分上仍有 $W=o_n(1)$ 一致成立，$T_R$ 的结论按上述紧性同样适用。$\operatorname{tr}_n(P^rJ)$ 的输出也在这些配分上。对其中任意单位 $\phi$，
$$
 \left|\left\langle\phi,\operatorname{tr}_n(P^r J)\psi\right\rangle\right|
 \le\sqrt{\tau_\phi(P^{2r})}\sqrt{\tau_\psi(J^*J)} .
$$
对 $\phi$ 取上确界得到第一因子所需的上极限 $C_k(k/2)^r$。由此 (7) 总和的上极限至多 $C_k d(k/2)^{d-1}$。合并 (6)，用谱不等式
$\mathbf1_{\{P>3k/4\}}\le(3k/4)^{-d}P^d$，先让秩增大再让 $d\to\infty$，证得 (5)。

## 差项只需控制两个相邻因子

由 (1)，$B-\widetilde B=B(1-g(T))$，以及
$B^*-\widetilde B^*=B^*(1-g(T_R-I))$。后式用 $B^* T_R=T_L B^*$。所以差项 $E$ 在右侧只能作用于 (5) 的高谱。$E$ 和 $E^*$ 各自的 $\|\cdot\|_\psi$ 均趋零，$\|EJ\|_\psi$ 也趋零。$J$ 换为修正后的单个矩阵仍成立，因为两者之差已在 $\|\cdot\|_\psi$ 中趋零。

对每个长度至多四的纯玻色字作望远镜展开。差项若在最左或最右，由 Cauchy–Schwarz 及其余固定字的一致范数即得。处在内部则离某一端至多隔一个因子，对应 (5) 或其伴随版本。每种 Yukawa 项只有一个玻色矩阵。若差项在中间，记两侧除以 $\sqrt n$ 后的原费米矩阵为 $A,D$。因玻色矩阵元与之对易，$\tau_\psi(A E D)=n^{-1}\sum_{j,k}\langle E_{jk}^*\psi,\sum_i A_{ij}D_{ki}\psi\rangle$，绝对值至多 $\|E^*\|_\psi\|A^{\mathsf t}\|\|D\|$。这里没有循环移动两个费米矩阵元。原费米矩阵及色转置的联合算符范数有绝对界，证明见[有限 CAR 矩阵](reduction.md#有界性)。所有项均按 $n^{-2}$ 归一化写成这些有界矩阵的归一化色迹。故得 (3)。

## 墙和有限压力

设 $G_n(k,l,r)$ 为上述辅助 singlet 中
$$
 \widetilde H+l\mathsf j_n+r n^2 W
$$
的压强对数密度，取 $r>0$，$l>0$。$\mathsf j_n$ 按物理色作用定义，在等距同构下与振子空间的作用完全相同。则
$$
 \begin{aligned}
 \limsup_{r\to\infty}\limsup_n\sup_{\beta\in I}
             (G_n(k,l,r)-\pi_n(l))&\le0,\\
 G_n(k,l,r)&\ge F_n(\lfloor k/4\rfloor,l)
 \end{aligned}
\tag{8}
$$
对第二行约定 $n$ 足够大，$\pi_n(l)$ 为[原环境一次荷压力](../linear/result.md#软约束的同秩极限)，若不含中心则第一式另有消失的 $O(n^{-2})$。第二行将振子态嵌入大矩形。当 $\mu_1\le kn/4$，各 $T_L$ 的谱不超过 $1+k/4\le k/3$，$W=0$。长度至多四的乘积不过修正阈值，所有期望与直接压缩原 Hamiltonian 相同。由 Gibbs 原理即得。

对第一行，固定 $k,l$，空间对数维数至多 $C_k n^2$（直接计费米维数）。$\widetilde H$ 的绝对范数至多 $C_{k,m}n^2$，由 (4) 的[配对范数界](pair.md)和 $h_k$ 有界得到。真空试探和 Gibbs 原理因此给 $\langle W\rangle\le C_{k,l,m,I}/r$。任取 $r\to\infty$ 后各自选择趋无穷的秩与逆温逼近内层上极限，(3) 可用。回到原环境振子空间作变分并舍去非负墙项，即证 (8)。
