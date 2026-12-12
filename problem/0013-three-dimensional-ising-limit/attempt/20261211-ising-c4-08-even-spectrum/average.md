# 伸缩不变的概率平均与三维应力质量谱

本端 `ising-c4-08`。采用 t13t [切线紧性与换元](../20261211-conformal-locality/trace/compact.md)、[迹二点判据](../20261211-conformal-locality/stress/trace.md)、[质量谱 (4)–(7)](../20261211-conformal-locality/choice/comparison/mass.md) 和[剪切下界](../20261211-conformal-locality/choice/comparison/shear.md)，按本机 `5f3ffff` 对应的候选手稿使用。本页不假设已有一条尺度协变切线。谱的计算在这些前提下已逐式核对。

## 平均的范围

令 $K$ 为单位轴距二点定标的实际切线紧集，记
$$
        \sigma_s X=X(e^s\,\cdot)/g_X(e^s),\qquad
        b_X(u)=\langle \Theta(0)\Theta(ue_3)\rangle_X .
$$
这里 $g_X(r)^2=E_X[X(0)X(re_3)]$，$X$ 也表示相应的场律。取任一对 $\sigma_s$ 全实流不变的 Borel 概率 $\pi$，其存在性由任意一条轨道在 $[0,L]$ 上的均匀平均及弱极限得出。也可在任何非空紧不变子集上取。记 $S$ 为水平、对称、无迹且 $S:S=1$ 的二阶张量，
$$
  k_{2,X}(u)=\int_{\mathbb R^2}\langle T_S(y,u)T_S(0)\rangle_X\,d^2 y,
  \qquad k_{0,X}(u)=2\pi\int_u^\infty r b_X(r)\,dr .
$$
两者随 $X$ 连续，按 $k_{j,\sigma_s X}(u)=e^{4s}k_{j,X}(e^su)$ 换元。令
$$
             B=\int b_X(1)d\pi(X),\qquad
             J=\int k_{2,X}(1)d\pi(X).
$$

**命题。** 有 $0\le B\le C$，$c\le J\le C$。按所引质量谱的 Fourier 约定，两份质量测度的平均为
$$
 \boxed{\qquad
      \overline\rho_0(dM)=\frac{\pi_{\rm c} B}{6}\,dM,\qquad
      \overline\rho_2(dM)=\frac{J}{6}\,dM .
 \qquad}                                                          \tag{1}
$$
从这里起 $\pi_{\rm c}$ 表圆周率，以区别于概率 $\pi$。当且仅当 $\operatorname{supp}\pi$ 中每一条切线分别伸缩协变时 $B=0$。

证明。流不变性给 $\int b_X(u)d\pi=B u^{-6}$ 和 $\int k_{2,X}(u)d\pi=J u^{-4}$。故 $\int k_{0,X}(u)d\pi=(\pi_{\rm c} B/2)u^{-4}$。若 $k_j(u)=\int e^{-uM}d\eta_j(M)$，所引质量谱采用 $d\rho_0=2M^{-3}d\eta_0$，$d\rho_2=M^{-3}d\eta_2$。一致界 $\eta_j([0,R])\le CR^4$ 与 Laplace 变换的唯一性给 $\eta_{j,X}$ 关于 $X$ 的模糊连续性，确实任何收敛列可先按紧区间取子列，指数尾一致小，极限由全部正 $u$ 确定。该增长界也允许积分 $M^{-3}$ 到零点，零点无原子。由 $\int_0^\infty M^3 e^{-uM}dM=6u^{-4}$ 即得 (1)。$B=0$ 的等价式由非负连续性与单距离迹判据得出。

## 固定质量上的两个正交分量

在伪欧氏号差 $(+,-,-)$ 下用 $p^2=M^2$，$L_{\mu\nu}=p_\mu p_\nu-M^2\eta_{\mu\nu}$。正时间反射配对的谱，用 $d^2\mathbf p/((2\pi_{\rm c})^2 2p^0)$ 乘质量测度表示。按所引质量谱的横向分解，平均的自旋二部分张量为 $L_{\mu\rho}L_{\nu\sigma}+L_{\mu\sigma}L_{\nu\rho}-L_{\mu\nu}L_{\rho\sigma}$，自旋零部分为 $L_{\mu\nu}L_{\rho\sigma}/4$。这里仅涉及真空二点，正距上的 Laplace 变换已唯一确定这些正谱，接触多项式不起作用。

在 $p$ 的静止系令 $z$ 为给定零向量 $n$ 的空间方向，$i$ 为另一单位方向。把 $M^{-2}T$ 的空间二乘二矩阵写作
$$
   \begin{pmatrix}\ell/2+t&u\\u&\ell/2-t\end{pmatrix}.
$$
于是 $\ell=-\Theta/M^2$ 是质量波上的记法。静止系的 $L$ 空间块为 $M^2 I_2$，所以三个标签两两正交，去掉 $dM$ 后
$$
       \|\ell\|^2=\pi_{\rm c}B/6=:A,\qquad
       \|t\|^2=\|u\|^2=J/6=:D,\qquad
       T_{nn}/(p\cdot n)^2=c_T=\ell/2+t.                         \tag{2}
$$
具体地，$zz,zz$ 的自旋二系数为 $1$，$zz,ii$ 为 $-1$，$zi,zi$ 为 $1$，故无迹对角的一半差和非对角有同一范数。用 $a,b$ 记两个零动量分量，$k$ 为横向动量，$2ab=M^2+k^2$。质量壳测度中的 $dp_\parallel/(2p^0)$ 等于 $db/(2b)$，$b=p\cdot n>0$。因此在固定 $b,k$ 的内部空间中，这些标签作用在 $L^2(\mathbb R_+,dM)$，与四维的 $M\,dM$ 不同。$A=0$ 时可直接把 $\ell$ 当成零向量。

## 何时可以使用平均

不变概率的最小和最大 $B$ 都达到，且
$$
 \begin{aligned}
   \min_\pi B&=\lim_{L\to\infty}\min_{X\in K}
        L^{-1}\int_1^{e^L}r^5 b_X(r)\,dr,\\
   \max_\pi B&=\lim_{L\to\infty}\max_{X\in K}
        L^{-1}\int_1^{e^L}r^5 b_X(r)\,dr .                         \tag{3}
 \end{aligned}
$$
每个有限区间的最小和最大夹住一切不变平均。反向取相应的极值轨道段，任何长度趋于无穷的子列都可抽到经验测度弱极限，移动固定时间只丢两端的消失份额，故极限不变。换元把积分写成 $b_{\sigma_s X}(1)$ 的时间平均，即证 (3)。

所以只要对一枚不变平均证明 $A=0$，就取得一枚具尺度律的实际切线。对所有不变平均证明 $A=0$，能再得全体轨道上任意长段的一致次线性积分。此步仍允许稀疏的非共形经过，也未排除各个尺度协变切线之间的慢漂移。

**核验边界。** 本页只用各切线的应力真空配对作概率平均。既没有把概率混合当成某一条实际切线，也没有使用平均场的聚类或假定它有局部伸缩流。中心标签的变化可能只由整体伸缩实现。由 (2) 得到的 $\ell$ 只是一份真空谱向量，尚不是局部标量插入。若它有同一切线上的翻号偶、中心化、短距阶一的局部实现，则 [低阶排除](../20261211-conformal-locality/local/number.md) 使其为零。
