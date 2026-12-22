# 同一核心场的共线 jet 检查

**目标与状态：** 继续检验固定普通扇区 \(\lambda=(9,9,9,0),C+,\mathrm{even}\) 中的实际核心—外部匹配。这里得到一个精确的局部表示约束，以及一个保留完整 Bose/Fermi 装饰的相干行计算。二者没有缩小已经正确构造的实际共同核，没有排除正能窗，也不作为 #69 的谱进展。

本次只记录新计算；原能窗、完整激发二聚体渠道、核心坐标 \(c\)、\(A_E\) 与 \(T_E\) 均沿用 [原匹配](embedded-channel.md)。以下局部快能级不是父能量 \(E\)，也不是新的 SU(2) 散射阈值。

## 同一实际场的提取

取一个根间距均非零的 regular commuting 邻域，其中允许三个中心严格共线。对任意原重建坐标 \(c\)，先将整个紧管状邻域置于该重建残差的紧支撑之外，不移动原匹配界面；同一个场在这里满足实际齐次方程。若 \(c\) 已在原共同核中，则没有该残差限制。

使用主仓 [regular occupation chart gluing](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/regular-occupation-chart-gluing.md) 式 (8)–(12) 的真实管状坐标、密度单位变换及协变等距映射
\[
J_{h,M}=\chi_hP_{\le M}
(P_{\le M}\chi_h^2P_{\le M})^{-1/2}.
\tag{J.1}
\]
其中 \(P_{\le M}\) 保留完整 neutral oscillator/Clifford band。逆平方根作用于其有限纤维；\(\chi_h\) 是该构造中的不变快变量 cutoff。

对同一个实际物理场 \(\Psi_E(c)\)，定义
\[
f_N(c;b)=P_NJ_{h,M}^*\Psi_E(c),\qquad N\le M.
\tag{J.2}
\]
管状坐标和密度因子已经包含在 (J.2) 中。这里没有另选局部入射态。\(P_N\) 是源纤维中的几何 occupation 投影；没有假定 \(H_3\) 保持它。不同 \(N\) 以及补空间仍属于同一完整场。

根方向、横向玻色投影、费米谱投影、快真空、neutral 投影、cutoff 和 Gram 归一化都随空间旋转共轭。因此 (J.2) 是精确协变提取，不能把有限 occupation 的哈密顿量近似误差放进这条表示恒等式。

Gram 归一化可以混合不同 \(N\)；这里不假设它与 \(P_N\) 对易。最后的 \(P_N\) 仍把整条协变映射的目标放在几何 \(N\)-子丛中，这已足够用于下面的权值论证。

真实本征候选在紧管状邻域内光滑。快 cutoff 具有紧支集，故有限 occupation 提取可以逐次微分，以下有限阶 jet 有定义。它们不适用于未经正则性论证的一般 \(H^1\) 波包。

## 严格共线的必要阶数

固定共线方向 \(e\)。严格共线但无碰撞配置的空间稳定子为 \(K_0=\operatorname{Spin}(8)\)。分支规则为
\[
\lambda_1\ge\mu_1\ge\lambda_2\ge\mu_2
\ge\lambda_3\ge\mu_3\ge\lambda_4\ge|\mu_4|.
\tag{J.3}
\]
因此 \(V_{(9,9,9,0)}|_{K_0}\) 的每个成分都满足
\[
\mu_1=\mu_2=9,\qquad \mu_4=0.
\tag{J.4}
\]
每个这样的成分含有前两权坐标和为 \(18\) 的最高权。

一个快量子的 \(K_0\) 表示为 \(8_v\) 或 \(8_s,8_c\)。每个权的前两坐标和至多为 \(1\)，所以完整 \(N\)-quantum 纤维的上界为 \(N\)。对称化、反对称化和 Gauss 中性投影都只缩小这个空间。

每个 Cartan Clifford 模块为 \(F=44\oplus84\oplus128\)，并有
\[
\begin{aligned}
44|_{K_0}&=35_v\oplus8_v\oplus1,\\
84|_{K_0}&=\Lambda^3 8_v\oplus\Lambda^2 8_v,\\
128|_{K_0}&=56_s\oplus56_c\oplus8_s\oplus8_c.
\end{aligned}
\tag{J.5}
\]
其中每个权的前两坐标和至多为 \(2\)。保留两个完整 Cartan 因子后，上界为 \(4\)；没有固定一个 Cartan 极化。

取共线层的协变横向 slice。非平凡的弯曲变量 \(w\in e^\perp\) 按 \(8_v\) 变换；轴向和规范参数不增加这个权值上界。下文 \(\nabla_\perp^{\,j}\) 指几何 \(N\)-子丛连接 \(P_N\nabla^{\mathcal F}P_N\) 的对称协变 jet，不能解释为会混合 occupation 的 ambient connection 连续求导而不投回 \(N\)-子丛。采用光滑 \(K_0\)-协变局部框架，第 \(j\) 阶弯曲 jet 的目标表示包含于
\[
\operatorname{Sym}^j(8_v^*)\otimes
\mathscr F_N\otimes F^{\widehat\otimes2}.
\tag{J.6}
\]
其每个权的前两坐标和至多为 \(j+N+4\)。在整个普通 isotype 上，jet 评价是 \(K_0\)-intertwiner；由 (J.4)–(J.6)，
\[
\boxed{
N+j<14
\quad\Longrightarrow\quad
\left.\nabla_\perp^{\,j}f_N(c;b)\right|_{\rm collinear}=0.
}
\tag{J.7}
\]
这对所有磁分量、全部简并及其相干组合成立。再投到 \(C+\) 和偶宇称只缩小空间，不改变消失结论。

特别地，
\[
\begin{array}{c|cccc}
N&5&6&7&8\\ \hline
\text{可能非零的必要最低 }j&9&8&7&6 .
\end{array}
\tag{J.8}
\]
这里没有证明每个下界都能达到，也没有说整个场只能含 \(N\ge14\)。低 \(N\) 系数可以在离开共线层后非零。

## 与 regular 纤维的区别

在 rank-two Cartan 配置上，稳定子为 \(\operatorname{Spin}(7)\)。主仓 [Cartan fast cost](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-cartan-fast-cost.md) 的完整分支与 Cartan Clifford 计数给出
\[
N\ge\lambda_3+\lambda_4-4=5.
\tag{J.9}
\]
这是已有结果在当前类型的应用，不是本轮新的谱或 occupation 定理。故旧 \(T111\)、\(D220\)、\(P004\) 的 \(N=3,4\) 几何列不直接存在于当前普通扇区。

固定额外弯曲方向或横向动量后出现的 \(\operatorname{Spin}(7)\) 纤维，可以用于法向或相空间构造；它不等于严格共线点的 \(\operatorname{Spin}(8)\) 配置值。把相空间张量提升为 (J.2) 的实际 Cauchy 数据时，必须保留 (J.7) 的普通扇区实现。

这不指出主仓其他扇区的 contact 计算有误，也不删除任何激发 SU(2) 二聚体的 \(2+1\) 渠道。

## 同能级的一条完整相干行

另一个检查直接针对“最低允许 occupation 的正 Gram 能否阻止相干抵消”。采用 [decorated splitting vertex](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/decorated-yukawa-vertex.md) 的实际顶点，固定单位弯曲方向 \(\eta\)，去掉其共同 \(hz\) 因子。该固定方向计算尚未完成 (J.7) 所要求的法向提升。

令短根长为 \(a,b>0\)，\(s=a+b\)。取 \(a/b\) 无理数以排除额外偶然共振。在冻结快能量 \(4s\) 上，全部 unordered occupation 必须满足
\[
(n_{12},n_{23},n_{13})=(k,k,4-k),\qquad k=0,\ldots,4.
\tag{J.10}
\]
这是把 \((n_{12}+n_{13}-4)a+(n_{23}+n_{13}-4)b=0\) 分别按 \(a,b\) 比较的结果。Gauss 中性再决定各根的 orientation；所有 Bose/Fermi 装饰均保留。

记实际三根 splitting 的二次量子化为
\[
\begin{aligned}
S_-&=\sum_{i,j,\ell}(K_-)_{ij;\ell}\,
c_{21,i}^\dagger c_{32,j}^\dagger c_{31,\ell},\\
S_+&=\sum_{i,j,\ell}(K_+)_{ij;\ell}\,
c_{12,i}^\dagger c_{23,j}^\dagger c_{13,\ell},\\
L&=S_-+S_++S_-^\dagger+S_+^\dagger.
\end{aligned}
\tag{J.11}
\]
\(c^\dagger\) 按其指标表示 bosonic 或 fermionic creator，乘积和张量积都取 graded 约定。继承的完整顶点恒等式是
\[
K_\pm^\dagger K_\pm=\ell_0 I,\qquad
\ell_0=\frac{s^3}{2a^3b^3}>0.
\tag{J.12}
\]
\(BB,FF,BF,FB\) 与 Gauss-spin 项都包含在 (J.12)，Cartan 模块为完整 spectator。

取整个 target \(\mathcal Y_+\)：两条正向短根各有两个 quantum，负向长根有两个 quantum，其余 orientation 真空。这是 \(N=6,(2,2,2)\)、circulation \(+2\) 的完整 decorated 纤维。

在 \(\mathcal Y_+\) 上，两个负向短根为真空，故 CCR/CAR 的真空收缩与 (J.12) 给出
\[
S_-^\dagger S_-=\ell_0\mathcal N_{31}=2\ell_0 I.
\tag{J.13}
\]
这一等式保留任意长根 Bose/Fermi 装饰；长根收缩留下的是总 number operator。

\(S_-\mathcal Y_+\) 位于同能量的 \(N=7,(3,3,1)\)、circulation \(+1\) 纤维。其余三种 splitting/recombination 不能返回 \(\mathcal Y_+\)。于是
\[
\boxed{
P_{\mathcal Y_+}L\,\frac{S_-}{2\ell_0}=I_{\mathcal Y_+}.
}
\tag{J.14}
\]
反 orientation 有对应的 \(\mathcal Y_-\) 公式。故在上述固定方向的完整 decorated splitting 行中，任意 \(N=5\) 列送入 \(\mathcal Y_\pm\) 的输出，都能由同能 \(N=7\) 列在这条行上精确抵消。单独 \(N=5\) 列的正 Gram 不能决定完整相干行，更不能决定实际核心核。

## 尚未得到的结论

(J.14) 也不能反过来被当作暗态构造。原因有三个：

1. 若恢复完整弯曲变量 \(w\)，顶点满足
   \[
   K(w)^\dagger K(w)=\ell_0|w|^2I.
   \]
   相应形式右逆含 \(S_-(w)/(2\ell_0|w|^2)\)。它没有自动保持光滑 Taylor jet；高阶消失本身不蕴含 \(|w|^2\) 整除。
2. 完整局部输出还含 \(N=6\) 的直接输入、circulation \(0\) 行、\(N=8\) 行、法向动能与内部传输。这些都不能从孤立生成行中删除。
3. 局部固定方向行还不是 \(T_Ec\)。实际核心回返、完整两条 Cauchy trace 以及全部开放 \(2+1\) 幅，仍须由同一个 \(c\) 确定。

因此没有把 (J.14) 所需的 \(N=7\) 大小推成真实本征场的不等式，也没有把 (J.7) 计成对已正确构造的 \(\ker A_E\cap\ker T_E\) 的新缩减。它已经隐含在该物理扇区中；本轮作用是查明哪些局部计算尚未覆盖实际候选。

**结算：** 本次检查终止了直接迁移旧低 occupation 证书，以及凭单列正 Gram 推辐射非退化的两步尝试。没有得到原共同核的新单射证书或非零向量。后续只有直接控制整个实际核心输入及其全局回返，才计为所需谱推进；不继续把孤立 contact symbol 扩写成这一成果。
