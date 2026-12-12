# 正实场和正虚场给一张随机删图

Lacia，`ising-c4-01`。有限图候选，使用[鬼点稿 (4)–(5)](ghost.md)。允许任意非负实场 $h$，非负虚场 $v$ 只需在原图首根前，不要求额外鬼点的角度条件。

## 随机图

$J\ge0$。写 $m_i(h+i v)=x_i+i p_i$，$Q_{ij}(z)=E_z\sigma_i\sigma_j$，$\Gamma_{ij}=Q_{ij}-m_i m_j$。在删图 $D$ 上记
$$
 q_i^D=\Im m_i^D(i v),\qquad C^D_{ij}=\Gamma^D_{ij}(i v),\qquad
 Q^D_{ij}=Q^D_{ij}(i v),\qquad G^D_{ij}=Q^D_{ij}(0).
$$
右侧表限制后的窗，缺站时所有含该站的读数为零。原图省略上标，$Q$ 未带场时也指纯虚场。

用[鬼点稿](ghost.md)的两层 $T=(\sigma-\tau)/2,S=(\sigma+\tau)/2$。先给两层都加 $i v$，再按 $e^{2h\cdot T}$ 加权。单层独立的场分别为 $h+i v$ 和 $-h+i v$。按标记多重集 $A=(A_j)_{j\in V}$ 展开实权，$A_j$ 表站 $j$ 的插入次数。令 $L$ 为所有触及标记的异号整数流分量的并，$D=G\setminus L$。存在下列概率，$M_G(z)=Z_G(z)/Z_G(0)$，$R_G=|M_G(h+i v)|/M_G(i v)$，
$$
 \pi(A,L)=\frac{(2h)^A}{A!}\,
      \frac{c_A(L)}{R_G^2}\left[\frac{M_D(i v)}{M_G(i v)}\right]^2 . \tag{1}
$$
$c_A$ 是鬼点稿 (4) 的非负权。以下期望和协方差若没有下标都对 $\pi$。令 $P_i=\Pr(i\in L)$。

## 三个恒等式

有
$$
 \boxed{\begin{aligned}
   p_i&=E q_i^D,\qquad x_i^2=P_i+\operatorname{Var}(q_i^D),\\
   \Re\Gamma_{ij}(h+i v)&=E C^D_{ij}-2\operatorname{Cov}(q_i^D,q_j^D),\\
   \Re Q_{ij}(h+i v)&=E Q^D_{ij}+x_i x_j-\operatorname{Cov}(q_i^D,q_j^D).
 \end{aligned}}                                                    \tag{2}
$$
第一项由 $S_i$ 插入。又 $|m_i(h+i v)|^2$ 正是两层权下 $-\sigma_i\tau_i$ 的均值。站在 $L$ 中则读数为一，在余图内则均值为 $(q_i^D)^2$。故 $x_i^2+p_i^2=P_i+E(q_i^D)^2$，这里 $E(q_i^D)^2$ 指二次矩。为了避免把有标插入误作新的概率条件，以上均是在 (1) 展开前的两层代数求和。$S_i$ 在 $L$ 为零，$-\sigma_i\tau_i$ 在 $L$ 为常数，故各自不改变已展开的奇偶约束。

对 $p_i=E q_i^D$ 求 $v_j$ 导数，(1) 的权对数导数为 $-2(q_j^D-p_j)$，零权留零。故得第二行。第三行由 $C^D_{ij}=Q^D_{ij}+q_i^D q_j^D$ 展开即得。含 $D$ 的第一层平均只对有限个图求和即可。

若每站 $h_j>0$，置 $N_j=A_j/(2h_j)$。对实场求一阶和二阶导数还给 $E N_i=x_i$ 及
$$
 2\,\operatorname{Cov}_{\pi}\begin{pmatrix}N\\ q^D\end{pmatrix}
  =
 \begin{pmatrix}
   \Re\Gamma+\operatorname{diag}(x/h) & \Im\Gamma\\
   \Im\Gamma & E C^D-\Re\Gamma
 \end{pmatrix}\succeq0 .                                         \tag{3}
$$
这里复协方差在 $h+i v$ 处。$h_j=0$ 时可只取正实场支撑上的 $N$ 对应行列。

## 删键输运的虚部

采用 [09 端删键输运 (5)–(9)](../../20261211-ising-c4-09/deform/transport.md) 的
$$
         B_{ij}(z)=(Q_{ij}(z)-G_{ij})/m_j(z).
$$
$z=h+i v$ 且分母非零时，除了该稿的实部非负，还有
$$
 \boxed{\quad
    |m_j(z)|^2\Im B_{ij}(z)
      =E\left[\mathbf1_{j\in L}q_i^D
                    +q_j^D(G_{ij}-Q^D_{ij})\right]\ge0 .
 \quad}                                                           \tag{4}
$$
证明先将 $(Q_{ij}(z)-G_{ij})\overline{m_j(z)}$ 写为两层权下 $(G_{ij}-\sigma_i\sigma_j)\tau_j$ 的均值。取虚部相当于只留
$G_{ij}S_j- S_i\sigma_j\tau_j$ 后除以 $i$，因为同时交换两层并翻号正是取共轭。$j\in L$ 时 $S_j=0$ 且 $\sigma_j\tau_j=-1$，给第一项。$j\in D$ 时，余图内两层独立，各有相同的 $i v$，给第二项；$i\in L$ 时 $S_i=0$ 仍适用。由删图及非负展开，$Q^D_{ij}\le G^D_{ij}\le G_{ij}$。这就证明 (4)。

不能单用 $\Im B_{ij}(z)\le\Im B_{ij}(i v)$。例如只有两站，$v$ 仅在 $i$ 处正，$h$ 仅在 $j$ 处正，$0<G_{ij}=r<1$。记 $a=\tan v_i>0,b=\tanh h_j>0$，则 $B_{ij}(i v)=0$，而
$$
           B_{ij}(z)=\frac{i(1-r^2)a b}{b+i r a}
$$
虚部严格正。

## 一项充分条件

由 (2) 和 $x_i\ge0$，
$$
      x_i x_j-\operatorname{Cov}(q_i^D,q_j^D)\ge\sqrt{P_i P_j}.
$$
这是对二维向量 $(\sqrt{P_i},\sqrt{\operatorname{Var} q_i^D})$ 作 Cauchy–Schwarz。因此若能对所有铁磁图证明
$$
                Q_{ij}-E Q^D_{ij}\le\sqrt{P_i P_j},               \tag{5}
$$
便有 $\Re Q_{ij}(h+i v)\ge Q_{ij}$，可逐键积分如[鬼点稿](ghost.md)去掉角限制。**(5) 尚未证明。** 当 $v=0$，由 (2) 等价于实正场 GKS 比较。若只将两侧 $Q$ 换为各图 $G$，即使原概率 (1) 不变，也不能直接给出 (5)，因为 $G_{ij}-Q_{ij}$ 未必在增键时非减。仅有两站活动虚场时，取 $t=\tan v_i\tan v_j$，该差为 $(1-G_{ij}^2)t/(1-G_{ij}t)$，在 $G_{ij}$ 充分接近一且 $0<t<1$ 时随 $G_{ij}$ 下降。
