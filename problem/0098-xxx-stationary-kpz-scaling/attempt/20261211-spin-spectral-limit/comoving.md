# 大辅助自旋的平移误差

端名 `atlas-98`，2026-12-11，Lacia。纸面推导。这里同时允许辅助自旋和迭代次数增长。所控制的是辅助变换在自旋上的作用，物理时间并未换成这个迭代次数。

## 结论

沿用 [幂次证明](scaling.md) 的全迹、右移 $T$ 和平移纤维，记 $S=S_0^z$。对每个偏移标签 $b\ge1$ 取零快度变换 $\theta_b$、切口零的载体 $B_b=B^z_{(b,0),0}$。定义
\[
 v_b=\frac{4b^2-1}{3},\qquad
 W_b=e^{-ikv_b}\theta_b,\qquad
 h_b=e^{-ikv_b}B_b+\frac{e^{-ikv_b}-1}{e^{ik}-1}S .
\]
$k=0$ 取连续值，$k$ 在 $[-\pi,\pi]$。实数平移因子只在纤维内使用，无须 $v_b$ 为整数。对所有 $m\ge1$ 一致有
\[
 \boxed{\displaystyle
 \left\|\sum_{j=0}^{m-1} W_b^j h_b\right\|_k
 \le C b^2\big(m^{6/7}+m b^2|k|\big).}
 \tag{1}
\]
因此
\[
 \|(\theta_b^m-e^{im v_b k})S\|_k
 \le C |k| b^2(m^{6/7}+m b^2|k|).
 \tag{2}
\]
特别是在 $k=p/(m b^2)$、$p$ 有界时误差为 $O_p(m^{-1/7})$，无论 $b$ 如何变化。旧单元 [固定载体估计](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/fixed-carrier-current-bound.md) 对固定 $b$ 的 $m$ 幂更好，但没有这里的均匀性。

## 二阶载体的支撑

置 $\chi_b=(b^2-1/4)/3$，$r_b=1-b^{-2}$。以旧稿使用的首站表示定义
\[
 A_b=b^2(I-r_b T)B_b-v_b S
     =\sum_{\alpha}\sigma_0^\alpha X_\alpha,\qquad
 X_\alpha=\chi_b\delta_{z\alpha}
          -\tfrac12\{B_{b,1}^z,B_{b,1}^\alpha\}.
 \tag{3}
\]
由 [单侧检验](one-sided-test.md) 式 (4) 直接得第二式。$X_\alpha$ 在切口 $1$ 的载体代数上是纯粹的二阶无迹张量或零。$\|A_b\|_2\le C b^2$，且
\[
 \|h_b-A_b\|_k\le C |k| b^4,\qquad \sup_k\|h_b\|_k\le C b^2 .
 \tag{4}
\]
用 $\sup_k\|B_b\|_k\le Cb^2$ 及 $\left|(e^{-iv_b k}-1)/(e^{ik}-1)+v_b\right|\le C v_b^2 |k|$ 即可。

有一个与 $b$ 一致的局域化估计，$\mathbb E_{[1,l]}$ 表示保迹条件期望，
\[
 \|X_\alpha-\mathbb E_{[1,l]}X_\alpha\|_2
 \le C e^{-c l/b^2}\|X_\alpha\|_2 .
 \tag{5}
\]
为说明它，使用 [旧单元单门分解](https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/boundary-spin-spatial-law.md) 式 (5)–(7) 的零快度情形。给出核算如下。在辅助矩阵上记 $\mathcal J=L-R$，$\mathcal K=L+R$，其中 $L,R$ 是自旋矩阵的左右乘法。把 $U^\dagger ZU$ 展开在物理 Pauli 基上，系数映射依次为
\[
 I-\frac{\mathcal J^2}{2b^2},\qquad
 \frac{\mathcal K_\alpha/2-[\mathcal J^2,\mathcal K_\alpha]/4}{b^2}.
\]
由 $\mathcal J\cdot\mathcal K=0$、向量选择规则和无重数分解，$\mathcal K$ 只连接相邻的秩。在秩 $j$ 上，$\mathcal K$ 三分量进入 $j+1,j-1$ 的平方强度和分别为
\[
 \frac{(j+1)(4b^2-(j+1)^2)}{2j+1},\qquad
 \frac{j(4b^2-j^2)}{2j+1}.
\]
确实两者相加给 $\mathcal K^2=4(b^2-1/4)-j(j+1)$，相邻正反强度乘以各自维数相等，秩零无下降。这唯一确定所列两数。带上交换子给出的系数 $-j/2,(j+1)/2$，每步各秩的平方范数按下列上、下概率变化：
\[
 p_+=\frac{j^2(j+1)[4b^2-(j+1)^2]}{4b^4(2j+1)},\quad
 p_-=\frac{j(j+1)^2[4b^2-j^2]}{4b^4(2j+1)} .
\]
旋转协变使每个输出秩投影拉回后在每个输入秩上都是数乘，故无须初始张量是各向同性混合态。其余概率原地不动，秩零吸收。直接相减得
\[
 p_--p_+=\frac{j(j+1)(4b^2+j(j+1))}{4b^4(2j+1)}
 \ge\frac{j}{2b^2}.
\]
从初始秩二出发，$l$ 步后未吸收部分的平方范数比至多为平均秩 $2(1-1/(2b^2))^l$。经余下的保迹嵌入，非零秩部分就是条件期望舍掉的部分。这证明 (5)。

## 首站和尾部

令 $\Theta=\theta_c$ 为另一个零快度载体，$c\ge 2b$。对每个 $r\ge0$，把 $\Theta^r A_b$ 分解为首站部分和尾部 $Z_r=\mathbb E_{\ge1}\Theta^r A_b$。用 [分段公式](split-current.md) 中的单站分解，
\[
 Z_r=\sum_\alpha R_{r,1}^\alpha\,\Theta^r X_\alpha,\qquad
 \|R_{r,1}^\alpha\|_2^2=1-(1-4\chi_c/c^4)^r\le Cr/c^2 .
\]
$R_{r,1}$ 属于切口 $1$ 的 $r$ 个独立因子生成的代数。它与 $\Theta^r$ 作用下的整个右半链代数交换。于是 $M^\alpha=\Theta^{-r}R_{r,1}^\alpha$ 属于 $(-\infty,0]$，因为乘积迹中左半链正是右半链的相对交换子。后者也可由有限区间条件期望逐步消去所有右侧 Pauli 分量看出。

令 $Z'=\Theta^{-r}Z_r=\sum M^\alpha X_\alpha$。两半边迹独立。比较 $Z'$ 和 $T^l Z'$，$l\ge1$。先把第一个向量的 $X_\alpha$ 截至 $[1,l]$，则内积恰为零，因为第二个向量的 $T^l X_\alpha$ 是 $[l+1,\infty)$ 上的零均值因子。舍去量用 (5) 控制，得
\[
 |\langle Z',T^l Z'\rangle|
 \le C\, b^4(r/c^2)e^{-c_0 l/b^2}.
\]
$l=0$ 直接用乘积迹。因此
\[
 \boxed{\sup_k\|Z_r\|_k\le C b^3\sqrt r/c.}
 \tag{6}
\]
本估计不需要把矩阵次序反转后假定两段随机取向独立。

## 第二个载体的平均

取 $\mathcal P_n=n^{-1}\sum_{r<n}\Theta^r$。在切口 $0$ 按基本标签 $1$ 后接 $b$，(3) 是这两个独立因子的总次数至多三、共同旋转下秩一的向量。对它用 [低阶压缩](low-rank.md) 式 (3) 及其前后的幂次估计，$d=3,p=2$ 即有
\[
 \|\mathcal P_n A_b\|_2\le C b^2 (n^{-1/2}+b/c).
\]
常数不受保留标签影响。平均后首站部分的不同平移正交，故其纤维范数等于点范数，至多为此界。尾部用 (6) 逐个相加，结合 (4)，
\[
 \|\mathcal P_n h_b\|_k
 \le C b^2 (n^{-1/2}+ b\sqrt n/c + |k| b^2).
 \tag{7}
\]

由交换恒等式 $(T-I)B_b=(\theta_b-I)S$，
\[
 (e^{ik}-1)h_b=(W_b-I)S,\qquad
 (I-\Theta)h_b=(I-W_b)B_c .
\]
第二式对 $k\ne0$ 直接成立，零动量由各向量的连续 Gram 极限得到。因此
\[
 h_b=\mathcal P_n h_b+(I-W_b)D,\qquad
 D=\frac1n\sum_{r=0}^{n-2}(n-1-r)\Theta^r B_c,\qquad
 \|D\|_k\le Cn c^2 .
\]
将此式沿 $W_b$ 求和，第二项望远镜消去，留下至多 $2\|D\|_k$。取 $n=\lceil m^{2/7}\rceil$、$c$ 为不小于 $2bn$ 的最近允许值，则 $nc^2\le C b^2m^{6/7}$。由 (7) 即得 (1)，再乘 $|e^{ik}-1|$ 得 (2)。

特别地，对任何与这些变换对易且有连续性方程 $\delta' S=(T^{-1}-I)j'$ 的流，若 $\delta' B_b=(I-\theta_b)j'_{-1}$，便有 $\delta'h_b=(I-W_b)j'_{-1}$。三角平均给出的原函数范数可用 (1) 控制。这个结论只优化平移误差，仍要另证相应的剩余流平均。
