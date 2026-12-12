# 可逆简单块前的有限宽边界

2026-12-12 UTC。证明 [有限维刚性稿](finite-state.md) 式 (5) 的降宽步骤。相位 $\xi=e^{-ik}$，谱参数 $\mu$ 任意。本篇 $I,Z,X,Y$ 表示物理字母，$U,V,P,Q$ 为相应辅助矩阵。矩阵的下标与物理位置分开。

## 追加一位的商

取 [简单块稿](simple.md) 最后一类。$U,V,P,Q$ 全可逆，$z=U^{-1}V$、$w=VU^{-1}$ 都是对合。置
$$
J=P Q^{-1},\quad K=Q^{-1}P,\qquad
J^2=K^2=-1,\quad wJ=-Kz .
$$
后两个结论来自 $QwP+PzQ=0,\ QwQ-PzP=0$。确实第一式给 $wJ=-Kz$，第二式给 $w=KzJ$。两式合并给 $J^2=-1$，再用相似性得 $K^2=-1$。存在 $M$ 使 $C_i=A_i M+F_i w,\ E_i=M A_i-z F_i$。

对辅助行 $a$，定义 $\mathbf A(a)=(aU,aV,aP,aQ)$，$\mathbf F(a)=(0,0,aQ,-aP)$ 和 $\mathbf G(a)=(aV,aU,0,0)$。有
$$
\mathbf G(a)=\mathbf A(a w)+\mathbf F(a K z).
\tag{1}
$$
在最末一位的四元组中模去 $\operatorname{ran}\mathbf A$，以横线表示所得类。因为 $U$ 可逆，每个类有唯一的首坐标（物理字母 $I$）为零的代表元。以
$$
c=(0,s,x,y),\qquad t=x-yK,\qquad \tau\bar c=(t,s)
$$
记该代表元及其两个坐标。$\tau$ 的核恰为 $\overline{\mathbf F(a)}$，参数 $a$ 唯一。故只要先在商中证明 $\tau$ 坐标为零，再消去 $a$，就可去掉末一位。

## 末位发出的项

在 (5) 中取 $N=r+1$，$a_r$ 是以非 $I$ 首位开始的系数张量，$a_{r+1}=a_r A,\ a_{r+2}=a_{r+1} A$。只看第 $r$ 位系数 $c$ 及新添的第 $r+1$ 位，新位场和最后的 $C$ 合为 $E$。新位及两位接缝贡献在 $i,j$ 行为
$$
c_i E_j+F_i(c)G_j+G_i(c)F_j
=(c_i M+F_i(c)w)A_j+\mathcal U_i(\bar c) F_j ,
\tag{2}
$$
其中 $F(c),G(c)$ 是物理操作，即按相同的四元组规则作用于 $c$，而
$$
\mathcal U_i=G_i(c)-c_i z+F_i(c)Kz,\qquad
\boxed{\mathcal U(\bar c)=(s,-s z,-t z,-t K z).}
\tag{3}
$$
(2) 来自 (1)。$\mathcal U$ 在 $\mathbf A(a)$ 上为零，可直接代入或用 Sutherland 方程。因此 (3) 可按 $c_I=0$ 计算。$\mathcal U$ 作为 $(t,s)$ 的函数是单射，值在一个物理字母及辅助行上。其 $I$ 分量为 $s$，$X$ 分量为 $-tz$。

还需要末位属于 $\mathbf F(a)$ 时的内部作用。此时发出的 $\mathcal U$ 为零，(2) 的第一项已经是追加 $\mathbf A$ 的形式。将系数 $c_i M+F_i(c) w$ 与第 $r$ 位场项 $H_i(c)$ 相加，对所得末位取 $\tau$，得到
$$
\boxed{\mathcal O(a)=g(-aV,aP).}
\tag{4}
$$
核对如下。四元组为
$$
\big(0,\ g aP,\ a(QM-hP-Pw),\ a(-PM-hQ-Qw)\big).
$$
用 $[M,Q]=gV-hP-Pw-zP$ 及 $[M,P]=hQ+Qw+zQ$，后两项成为 $a(MQ-gV+zP)$ 与 $a(-MP+zQ)$。因 $P K=-Q$、$Q K=P$，得 (4)。第 $r-1,r$ 键在末位产生的 $F(c),G(c)$ 其 $\tau$ 坐标都为零，因为 $G(c)=0$，$F(c)=(0,0,-aP,-aQ)$。其它不触末位的操作保留 $\ker\tau$。上述两式中的 $\mathcal U,\mathcal O$ 作用在多字母张量上时，只作用在最右侧的辅助坐标。

## 一步降宽

记式 (5) 左侧为 $\mathcal D_N$。以下讨论 $r\ge2$。先说明为什么可以在 $N=r+1$ 使用方程，即使当初只知道大 $N$ 时成立。把任一首位非空的张量 $a_r$ 向右不断追加 $A$，从 $N=r+1$ 开始，$\mathcal D_{N+1}=\mathcal D_N A$。第一位的外延和收缩均与末位追加相容。末端多出的相邻键、末位场及 $C$ 正好由 $C_i A_j=A_i E_j+F_i G_j+G_i F_j$ 合并。这一等式也适用于 $r=1,N=2$。因追加是单射，可从充分长的方程退回到所需的第一条方程。

将 $a_r$ 唯一分成一个末位坐标 $I$ 为零的部分 $f$ 和一个 $uA$，其中 $u$ 长 $r-1$。两部分第一位仍都无 $I$。对 $r$ 足够大，这个分解从 [前缀空间](finite-state.md#边界方程) 构造出的 $a_r$ 出发。以后只需这些张量延拓出的同一个长前缀序列。

**最高输出宽 $r+1$。** 在最末位模 $\operatorname{ran}\mathbf A$。来自 $u A$ 的全部项在该商中为零。来自 $f$ 的只有 (3) 发出的 $\mathbf F$ 和首位外延 $\xi Z\otimes F_1 f$。写 $f_A$ 为第一位 $A=X,Y,Z$ 的坐标。第一位是 $X,Y$ 时 (3) 给
$$
f_X=\mathbf F(a_X),\qquad f_Y=\mathbf F(a_Y),
$$
其中 $a_X,a_Y$ 各有 $r-2$ 个内部物理指标。等式按末位理解，内部指标保留。因 $f$ 的末位已取规范代表，这里不是仅在商中相等。第一位是 $Z$ 时，读 $\mathbf F$ 的参数得
$$
\xi(X\otimes a_Y-Y\otimes a_X)+\mathcal U(\bar f_Z)=0 .
\tag{5}
$$
这里 $\mathcal U$ 在内部指标之后添一位。上述最高宽度两类项在原向量中都已是末位 $\mathbf F$，故它们在商中抵消之后在原空间也完全抵消。

为明确较短项的记账，用 $\mathcal E(c)$ 表示 (2) 左侧的两位输出，$d_i(c)=c_i M+F_i(c)w$，省略靠左不受作用的内部指标。去掉新追加的 $A$ 后，所余整行方程为
$$
\begin{aligned}
0={}&\mathsf P_1 D_r f-\mu f+d(f)+\xi^{-1}(B^- f)A\\
&+(\mathsf P_1 D_{r-1}u-\mu u)A+\mathsf P_1\mathcal E(u)
+\xi Z\otimes F_1 u+\xi^{-1}(B^-(uA))A .
\end{aligned}
\tag{5a}
$$
后一行就是较短前缀在宽 $r$ 的完整方程。$r=2$ 时它保留了 $B^-(uA)$，不对单字 $u$ 单独作收缩。$\mathsf P_1$ 还去掉了 $\mathcal E(u)$ 首位为 $I$ 的部分。

**宽 $r$ 的活动首位。** 去掉新追加的 $A$，再对第 $r$ 位取 $\tau$。在首位 $X,Y$ 上，较短部分 $u$ 的右外延只产生 $\mathbf F$，左外延以 $Z$ 开头。$f$ 的左收缩来自 $B^- f$ 再追加一位 $A$，故无贡献。首个物理位从 $Z$ 变为活动只能靠横场产生 $gY$。两端恰好相邻时也成立，因键对首位 $Z$ 只会变成 $I$ 或给零。用 (4) 得
$$
\mathcal O(a_X)=0,\qquad \mathcal O(a_Y)+g\,\tau\bar f_Z=0 .
$$
因此 $a_X=0$，$\tau\bar f_Z=(a_Y V,-a_Y P)$。代回 (5) 得
$$
\xi X\otimes a_Y=\mathcal T(a_Y),\qquad
\mathcal T(b)=-\mathcal U(bV,-bP).
\tag{6}
$$
这里把 $\mathcal U$ 写成两坐标的函数。$\mathcal T(b)$ 的 $I$ 分量是 $bP$，故它是单射。若 $a_Y$ 无内部指标，取 $I$ 分量即得 $a_Y=0$。若有内部指标，比较首个指标知 $a_Y$ 只能以 $X$ 开始。剥去公共 $X$ 后仍是相同方程，有限次后归结到无内部指标情形。于是 $f$ 只余
$$
f=Z\otimes\mathbf F(b)
$$
（仍省略 $b$ 上的 $r-2$ 个内部指标）。

**消去最后一项。** 若 $r\ge3$，取较短的 $u$ 的首位 $X,Y$ 分量，再在末位读 $\tau$ 坐标，记为 $d_X,d_Y$。宽 $r$ 的首位 $X,Y$ 输出在末位商中只剩 (3) 和 $Z\mapsto gY$ 的项，故
$$
\mathcal U(d_X)=0,\qquad \mathcal U(d_Y)=-g b .
$$
宽 $r$ 首位 $Z$ 的输出再取 $\tau$，由 (4) 和 $u$ 的左外延给
$$
g(-bV,bP)+\xi(X\otimes d_Y-Y\otimes d_X)=0 .
$$
于是 $d_X=0$，对上式施加 $\mathcal U$ 于最右端，得到 $\xi X\otimes b=\mathcal T(b)$。用 (6) 的同一推理得 $b=0$。

若 $r=2$，$u$ 只有一个物理位。以 $\tau\bar u=(t,s)$ 记最末位坐标。在宽二、首位 $X,Y$ 的行，左外延仍以 $Z$ 开始，左收缩退到一位。故只需 (3) 中的 $X,Y$ 项，得 $-t z=0,\ -t K z+g b=0$。于是 $b=0$。此处左收缩不能在一般的一字方程中抹去，在本步骤只因它再追加了一位 $A$ 而不进入末位商。

综上 $f=0$，即 $a_r=uA$。有限次重复后只剩 $a_1$，且可在 $N=2$ 使用 [边界方程 (5)](finite-state.md#边界方程)。这完成降宽。
