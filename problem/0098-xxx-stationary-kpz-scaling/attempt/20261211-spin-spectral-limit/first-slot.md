# 首个非标量载体的逐动量估计

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。本文增强 [跨尺度比较](bridge.md) 式 (10)，使探针参数 $R$ 的下限独立于 $H=N/b^2$。用该文式 (4) 的任一种流差 $Y$、六层参数、零快度词 $U_I$ 及平均 $P(z)$，仍取 $D=1024$。$E_{\ge x}$ 表示到物理站点 $[x,\infty)$ 的迹条件期望，$E_+=E_{\ge0}$。所有矩阵迹均归一，$\|\cdot\|_2$ 是全迹的 Hilbert–Schmidt 范数。对充分大 $R$，有
\[
 \boxed{\begin{aligned}
 \sup_k\|E_+U_IY\|_k&\le CbR^{-130},\\
 \sup_k\|(I-E_{\ge-l})U_IY\|_k&\le Cb\,e^{-c l/b^2}\qquad(l\ge2),\\
 \sup_{k,\ |z_i|=1}\|P(z)Y\|_k&\le Cb\sqrt{\log R}\,R^{-63/2}.
 \end{aligned}}
 \tag{1}
\]
常数独立于 $b,R$ 和各个词。最后一行中的 $z$ 允许逐个动量另选。证明只用 [跨尺度比较](bridge.md) 式 (1)–(9) 及其输入。每组固定参数下可用 [切口分段](split-current.md) 开头的指数局域性来定义纤维。具体地，先将 $Y$ 截到有限左区间，再给正向词的每一行分配同样宽度的右侧吸收区间。各行的等距性和固定标签的指数吸收给出指数局域近似，取任意站点集合的条件期望仍保留这一性质。

## 一个载体上的梯度

对任一自旋三元组 $\boldsymbol A$，记
\[
 d_A(X)^2=\sum_{\gamma=1}^3\|[A^\gamma,X]\|_2^2 .
\]
设目标自旋 $\boldsymbol A$ 的偏移标签为 $a$，快度为 $\lambda$，$|\lambda|\le a$。新探针自旋 $\boldsymbol C$ 的偏移标签为 $c\ge2a$，快度为零。$X$ 可带任意旁观因子，在新探针上为恒等。以 $\mathbb R$ 表示 [单侧检验](one-sided-test.md) 式 (15) 的换序门。置 $X'=\mathbb R X\mathbb R^\dagger$，则有绝对常数 $C_0$ 使
\[
 d_A(X')+d_C(X')\le C_0 d_A(X).
 \tag{2}
\]

为证此式，写 $\boldsymbol J=\boldsymbol A+\boldsymbol C$，$H_0=\boldsymbol J^2$，$\mathcal M Z=(H_0Z+ZH_0)/2$，$u_t=t^2-1/4$。对 $B^\gamma=\mathbb R^\dagger A^\gamma\mathbb R$ 用 [快度过程](rapidity-process.md) 式 (8) 的 $-\lambda$ 版本，有
\[
 (\lambda^2+\mathcal M)B^\gamma
  =(\lambda^2-\mathcal M)A^\gamma+
    (H_0+u_a-u_c)J^\gamma
    -2\lambda(\boldsymbol A\times\boldsymbol C)^\gamma .
\]
因 $[C^\gamma,X]=0$ 和 $H_0=u_a+u_c+2\boldsymbol A\cdot\boldsymbol C$，有 $\|[H_0,X]\|_2\le C c\,d_A(X)$。另有 $\|A^\gamma\|_\infty,\|B^\gamma\|_\infty\le a$、$\|J^\gamma\|_\infty\le 2c$。用
\[
 [\mathcal M Z,X]=\mathcal M[Z,X]
             +\tfrac12\{[H_0,X],Z\}
\]
把上式与 $X$ 取交换子。右侧三项各自的交换子及左侧额外的反交换子范数都至多 $C c^2 d_A(X)$。总自旋最小值为 $c-a$，故 $\lambda^2+\mathcal M\ge(c-a)^2 I$ 作为矩阵 Hilbert 空间上的算子成立。由此 $\|[B^\gamma,X]\|_2\le C d_A(X)$，即得 $d_A(X')$ 的界。再用 $\mathbb R$ 与总自旋交换，$d_J(X')=d_J(X)=d_A(X)$，而 $d_C(X')\le d_J(X')+d_A(X')$。这就证明了 (2)。

## 右半链投影的载体坐标

设某词有 $n$ 个槽，每槽偏移标签记作 $c_j$，$c_{\max}=\max_j c_j$。空词时 $E_+Y=0$，以下取 $n\ge1$。按 [长列展开](column.md) 式 (1) 在切口零使用整个探针列表的嵌入 $\iota_I$，写
\[
 E_+ U_I Y=\iota_I(Z),\qquad
 \operatorname{tr} Z=0,\qquad
 \|Z\|_2\le C R^{-224}.
 \tag{3}
\]
最后一式是 [跨尺度比较](bridge.md) 式 (8)。在基本差中 $E_+U_I J_*$ 是同一投影公式在 $a=1,\lambda=0$ 对 $\lambda$ 的导数乘 $1/2$，探针嵌入不随 $\lambda$ 改变。零迹由 $Y$ 的零均值和保迹性给出。

对每个槽 $j$，用 $\boldsymbol C_j$ 表示该槽自旋。有与 $b$ 无关的绝对常数 $C_1>1$ 使
\[
 d_{C_j}(Z)\le C_1^{\,n+1}.
 \tag{4}
\]
先看两尺度之差。此时 $Z$ 是固定有限个下列矩阵的线性组合，系数绝对和有一致上界，
\[
 \operatorname{tr}_{A}\big[V(2A^z/b)V^\dagger\big],
 \qquad V=\mathbb R_{A,1}\cdots\mathbb R_{A,n}.
\]
这里 $2b\le a\le2(D+2)b$，快度为 $\pm\sqrt{a^2-1}$，各项分母给出的系数 $b^3/(4v_a\sqrt{a^2-1})$ 一致有界。$R$ 足够大时各 $c_j\ge 2a$。初始 $d_A(2A^z/b)\le C a/b\le C$。从 $n$ 到 $1$ 顺次共轭，每步使用 (2)，因为当步所触及的探针初始为恒等。以后的门均不再触及该探针，保持已得到的该槽梯度，最后目标偏迹与该槽交换子对易且收缩。这给出 (4)。基本差有 $b=1$，所以也可直接用 $d_{C_j}(Z)\le C c_j\|Z\|_2$ 和 $c_j\le C R^{135/8}$ 代入 (3)，无需对 (2) 求导。

## 首个非标量槽

记 $\mathcal E_j$ 是在探针张量积中只保留 $j,\ldots,n$ 的迹条件期望，$\mathcal E_{n+1}$ 是全迹。令
\[
 Z_j=(\mathcal E_j-\mathcal E_{j+1})Z,\qquad
 t_j=\|Z_j\|_2,\qquad g_j=d_{C_j}(Z_j).
\]
$Z=\sum_j Z_j$ 是正交分解，$\sum_j t_j^2=\|Z\|_2^2$。这两个条件期望均与该槽的旋转作用交换，故 $g_j\le d_{C_j}(Z)$。$Z_j$ 在槽 $j$ 上偏迹为零，在所有更早的槽上为恒等。

设 $U_{[j]}$ 是前 $j$ 个槽对应的正向变换乘积。对 $X_j=U_{[j]}^{-1}\iota_I(Z_j)$，槽 $j$ 是物理 $(-\infty,-1]$ 上的左载体，槽 $j+1,\ldots,n$ 仍是 $[0,\infty)$ 上的独立切口因子。这是因为第 $i$ 个槽的像为 $U_{[i-1]}$ 作用在相应载体上。消去前缀后，槽 $j$ 恰好还受自身的逆变换，给出切口 $-1/2$ 的左反射。于是 $E_+X_j=0$，且 $X_j$ 与 $\iota_I(Z_j)$ 的平移协方差完全相同。

把 $Z_j$ 在槽 $j$ 上按不可约张量秩 $r$ 正交分解为 $Z_{j,r}$，其余槽作为旁观因子。按 [平移误差](comoving.md) 式 (5) 的秩递推，零快度从秩 $r$ 出发，经过 $\ell$ 站后的未吸收平方质量比至多 $r e^{-\ell/(2c_j^2)}$。同一界对不同秩的叠加可逐秩相加，因为未吸收投影经迭代等距映射拉回后与旋转交换，在单独一个槽的每个秩上为数乘。又有 $g_j^2=\sum_r r(r+1)\|Z_{j,r}\|_2^2$。所以
\[
 \|(I-E_{\ge-\ell}) X_j\|_2^2
 \le e^{-\ell/(2c_j^2)}\sum_{r\ge1}r\,\|Z_{j,r}\|_2^2
 \le e^{-\ell/(2c_j^2)} t_j g_j .
\]
$T^\ell E_{\ge-\ell}X_j$ 完全在右半链，与 $X_j$ 正交。对 $\ell\ge1$，由此得到
\[
 |\langle X_j,T^\ell X_j\rangle|
 \le \min\left\{t_j^2,\,
   t_j^{3/2}g_j^{1/2}e^{-\ell/(4c_j^2)}\right\}.
 \tag{5}
\]
这里无需控制其余各槽在空间中的衰减速度。

取 $\ell_j=\lceil A c_j^2(n+\log R)\rceil$，常数 $A$ 足够大。对 $|\ell|\le\ell_j$ 使用 (5) 的第一项，尾部使用第二项，结合 (3)–(4)，可令
\[
 t_j^{3/2}g_j^{1/2}e^{-\ell_j/(4c_j^2)}
 \le C R^{-448}.
\]
负位移由共轭对称性处理，零位移的值是 $t_j^2$。对几何尾求和，得到
\[
 \sup_k\|\iota_I(Z_j)\|_k^2
 \le C c_j^2\left[(n+\log R)t_j^2+R^{-448}\right].
\]
开方相加，用正交分解及 Cauchy–Schwarz 得
\[
 \sup_k\|E_+U_IY\|_k
 \le C c_{\max}\left[\sqrt{n(n+\log R)}\,\|Z\|_2+nR^{-224}\right]
 \le C b R^{-1401/8}.
 \tag{6}
\]
末步使用 $n\le C R^{32}$ 和 $c_{\max}\le CbR^{135/8}$。这强于 (1) 第一行。式 (4) 容许的指数损失在 (5) 中只影响选取的截断长度。

## 物理左尾和平均

写 $D_x=E_{\ge x}-E_{\ge x+1}$。因 $U_I$ 保持每条右半链，先截断 $Y$ 再施以 $U_I$，由 [跨尺度比较](bridge.md) 式 (5) 得
\[
 \|(I-E_{\ge-m})U_IY\|_2\le C e^{-c m/b^2}\qquad(m\ge2).
\]
每一项 $D_x U_IY$ 有确定的最左非恒等站点 $x$，故不同平移正交，其纤维范数等于点范数。把 $x<-l$ 的站点从右至左分成每段 $b^2$ 个站点，对第 $r$ 段（从零计）用 Cauchy–Schwarz 和段内正交性，得到
\[
 \sum_{x<-l}\|D_x U_IY\|_k
 \le b\sum_{r=0}^\infty
       \|(I-E_{\ge-(l+r b^2)})U_IY\|_2
 \le Cb e^{-c l/b^2}.
\]
该和在纤维范数中一致收敛，且各个有限参数的局域化给出连续的协方差 Fourier 和，故 (1) 第二行成立。

最后取 $l=2+\lceil C_* b^2\log R\rceil$，使左尾至多 $Cb R^{-130}$。先把 $z$ 固定为六个任意幺模数。$P(z)$ 展开系数绝对和为一，故两端的纤维误差由前两行控制。中间部分用 [跨尺度比较](bridge.md) 式 (7)，有
\[
 \left\|\sum_{x=-l}^{-1}D_xP(z)Y\right\|_k
 \le \sqrt l\,\|P(z)Y\|_2
 \le C b\sqrt{\log R}\,R^{-63/2}.
\]
对每个固定 $x$，所有词的 $D_x U_I Y$ 之间的纤维 Gram 矩阵等于点 Gram 矩阵，因为不同平移之间的交叉内积也为零。因此本估计可逐动量代入 $z=z(k)$。上述做法先在各词上取条件期望，不需要条件期望与依赖动量的乘子对易。这证明了 (1)。

由 $i\Delta q=b^{-2}(1-T)Y$，记 $H=N/b^2\ge1$、$D_N=N^{3/2}\Delta$，则在 $|k|\le K/N$ 上，对 [跨尺度比较](bridge.md) 式 (9) 的相位几乎处处有
\[
 \boxed{\displaystyle
 \mathbb E_{\mu_0}\!\left[|P(z(k))D_N|^2\mid k\right]^{1/2}
 \le C_K\sqrt{H\log R}\,R^{-63/2}.}
 \tag{7}
\]
确实乘子前的系数至多 $K\sqrt N/b^2$。按动量包积分也给出该文式 (10) 第二行去掉 $H R^{-224}$ 之后的界。这里 $R$ 只须超过固定常数，无须与 $H$ 联动。
