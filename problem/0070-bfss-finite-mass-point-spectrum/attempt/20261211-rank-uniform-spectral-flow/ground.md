# 全图域常数已经测到零模的尺寸

仅改进[全图域估计](graph.md) 的常数有一个尺度障碍。下面的等式和估计对任意存在的零模成立，既不假定维数也不使用固定秩的已知矩。若每秩零模存在，可对全部秩使用，所需存在性是[来源记录](source.md#论文边界) 中 OpenAI 阈值稿的主张。

## 精确的非同能范数

固定实单位超荷 $Q=Q_{\rm kin}+M$，$Y=C(x)$，$Y^2=r^2/2$，令 $A_N^{\rm opt}$ 为[全图域式 (1)](graph.md#结论) 对该超荷的最小常数。对任意 $\Omega\in\ker h_N$，
\[
 \boxed{\quad \sup_{\substack{v\in D(h_N)\\h_Nv\ne0}}
       \frac{|\mathfrak m[v,\Omega]|}{\|h_N v\|}
   =\frac{\|Y\Omega\|}{3}
   =\frac{\|r\Omega\|}{3\sqrt2}
   \le A_N^{\rm opt}\|\Omega\| .\quad} \tag{1}
\]
左边测到的是有一侧在零能层的矩阵元。对同能矩阵元不能作此代换。

简记 $h=h_N$。由[全图域估计](graph.md)，$h v\mapsto\mathfrak m[v,\Omega]$ 在 $\operatorname{Ran}h$ 上定义有界共轭线性泛函，写为 $\langle h v,Z\rangle$，其中 $Z\in(\ker h)^\perp$。这里内积对第二项线性。零模由[非平凡旋转型 Hardy 界](hardy.md) 为旋转单态，因此 $Z$ 和分布列 $Y\Omega$ 都在十六维旋量等型内，前者由超荷标签协变性得出。

在核心上 $i[h,Y]=Q-3M$，见[膨胀计算](scale.md#普通膨胀的全秩局部图界)。由 $Q\Omega=0$，
\[
 h(Y\Omega)=3 i h Z
\]
按分布成立。差列 $U=Y\Omega-3i Z$ 局部光滑，且 $\langle r\rangle^{-1}U\in L^2$。对半径 $R$ 的标准紧截断 $\chi_R$，
\[
 \|h^{1/2}(\chi_R U)\|^2=
       \tfrac12\||\nabla\chi_R|U\|^2\longrightarrow0 .
\]
只用局部方程与加权尾。再用[非平凡旋转型的界](hardy.md)，$\chi_R U$ 在任一固定球上的范数趋零。因此 $U=0$。这同时证明了二阶半径矩有限及 (1) 的精确值，因为 $\operatorname{Ran}h$ 在零核正交补内稠密。由此每个单位零模有 $\|r\Omega\|\le(C N)^{C N}$ 的显式秩阶上界。

## 下界与饱和方向

取 $\|\Omega\|=1$，$d=N^2-1$。点态 Yukawa 势下界 $-4\sqrt{2Nd}\,r$ 来自[剪切推导](shear.md#单方向估计)。由 (1) 已有二阶矩，乘截断后用零能方程估计再取极限，普通梯度和四次势期望均有限，且
\[
 \tfrac12\|\nabla\Omega\|^2
   \le4\sqrt{2Nd}\,\|r\Omega\| .
\]
在 $9d$ 维环境中 $\|r\Omega\|\|\nabla\Omega\|\ge 9d/2$，由径向分部积分得出。因此
\[
 \|r\Omega\|\ge
 (81/(32\sqrt2))^{1/3}\sqrt d\, N^{-1/6},\qquad
 \boxed{\quad A_N^{\rm opt}\ \ge\ c\, N^{5/6} .\quad} \tag{2}
\]
最后的结论在该秩存在零模时适用。若每个高秩均有零模，则通过 $E\ge(6A_N^{\rm opt})^{-2}$ 这一条直接比较，最好的下界至多为 $O(N^{-5/3})$。所以即使把全图域最小常数算到最优，也无法靠这一条比较覆盖固定的正质量窗。

推导没有把 (2) 解释成实际有小正点能量。它只解释了该双线性范数中的大贡献来自何处。特别地，物理点态上 $Q/3$ 与二次项的同能压缩不包括 (1) 所测的跃迁；在改进估计时可以先剥去不同能量间不需要的部分。
