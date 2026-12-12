# 用波长控制完整转移误差

这一版改进[有序切片](slice.md) 的估计，使能量只通过一个波长进入半径门槛。保留原证明供核对；本节不需要先验位置矩。全程只用一个快核列，保留全部十六个原右作用。局部半径 $R$ 是当前被切分块的半径尺度，$N$ 是原总秩。

## 结果

在 [slice.md](slice.md#约定和结论) 同一掩码构造中，允许 $a\ge3/2$、$L\ge N^{4a+2}/q$，把快截断改为在 $|z|\le1$ 上为一、$|z|\ge2$ 时为零。定义
\[
 \delta_2(u)=\left(\tfrac1{16}\sum_\alpha
       \|Q_\alpha u-q u\Gamma_\alpha\|_\tau^2\right)^{1/2}.
\]
设 $0<q\le1,\ \|u\|_\tau\le1,\ \delta_2(u)\le1$。则对充分大 $N$，有
\[
 \begin{gathered}
 \epsilon=C N^{4a+1}/L,\qquad
 \delta_2(v)\le\delta_2(u)+\epsilon ,\\
 0\le \|u\|_\tau^2-\|v\|_\tau^2
 \le C\big(\epsilon^2+N^{3a} L^{-1}(\delta_2(u)+\epsilon)^2\big),\\
 |\mathcal S(v)-\mathcal S(u)|
 \le C N^2 q^{-1}(\delta_2(u)+\epsilon).
 \end{gathered} \tag{1}
\]
迭代时始终使用均方根，只在最后用 $\delta\le4\delta_2$。

由此[单块窄窗](reduction.md) 的结论成立，且
\[
 \boxed{\quad N^{30}/q\le L<2N^{30}/q,\qquad
    2L\le C_B x^{-61/2}.\quad} \tag{2}
\]
还有一版较小的半径与较宽的能窗，见末节。式 (2) 中 $E=q^2$ 是原秩点能量，$x$ 是选出的块能量中心。原质量窗内的半径原先取到 $O(N^{134})$，现在可用 $O(N^{61/2})$。当原能量更小时仍只付 $q^{-1}$。

## 带一个快坐标的估计

取 $g=R N^{-a}/100$。切前的每壳直和列记作 $U_0$。沿用 [slice.md 的精确坐标](slice.md#完整一阶分解)。变换前的公式 $Q^2=h$ 只用于物理列。由单块的负势下界 $-C N^{3/2}R$ 及全产品的非负性，
\[
 \|\nabla_{b,z} U_0\|+\|\sqrt{V_B}U_0\|
 \le C N^{3/4} R^{1/2},\quad
 \||z|U_0\|\le C N^{a+3/4}R^{-1/2}. \tag{3}
\]
上述导数界也适用于平坦化前的全部环境梯度。密度的对数导数界可用
$\|K_e^{-1}\|_{\rm HS}\|\partial K_e\|_{\rm HS}\le C N^{3/2}/g$，因为 $\|\operatorname{ad}_{\mathfrak k}Y\|_{\rm HS}^2=2n\|Y\|^2$。$|z|$ 的物理梯度至多 $CN^a$。对任一单位变化 $\dot X$，移动标架的跨块部分为 $-K_e^{-1}\dot X_{e,{\rm off}}$，其 Hilbert–Schmidt 范数至多 $1/g$，与其余矩阵的对易子合计至多 $C R/g$。块内标架不改变 $|z|$。

先乘 $f=\min(|z|,2)$。由乘积公式，新的物理超荷范数至多 $C N^a$，而其列范数至多 $C N^{a+3/4}R^{-1/2}$。再用一次上述势与动能界，得
\[
 \|\nabla_{b,z}(f U_0)\|+\|\sqrt{V_B}fU_0\|\le C N^{a+3/2},
 \qquad
 \||z| f U_0\|\le C N^{2a+3/2}/R .
\]
因此快截断损失的范数至多 $C N^{2a+3/2}/R$，导数残差至多 $C N^{3a+3/2}/R$。对于截后列 $U$，
\[
 \||z|^2U\|\le C N^{2a+3/2}/R,\qquad
 \||z|\nabla_{b,z}U\|\le C N^{a+3/2}. \tag{4}
\]
后式在平直坐标中直接对 $f$ 和截断求导即可。

精确的缺失动量中含 $[w_A,z]\partial$ 的行，按 $A$ 的平方和开根至多
$C\sqrt N |z|\,|\nabla_{b,z}U|/g$。这是因为 $w_A=-K_e^{-1}n_A$，且 $\operatorname{ad}(z)$ 的 Hilbert–Schmidt 范数至多 $\sqrt{2N}|z|$。与快费米子收缩时若直接逐项求和，会额外付 $N$。这里将系数按每个导数列 $\mu$ 先收缩为一个实 Clifford 线性组合，算符范数是该列长度除以 $\sqrt2$，再用列 Cauchy 不等式，故同一估计保持。含 $\theta^t\operatorname{ad}(w_A)\theta$ 的项对每个 $A$ 为 $O(N^{3/2}/g)$，即使直接求和也只付 $O(N^{7/2}/g)$。结合 (4) 和密度项，得
\[
 \|\mathcal R_\alpha U\|\le C N^{2a+2}/R .
\]
同时，冻结的动量 $\pi$ 是环境梯度的相应切片分量减掉刚估计的缺失动量余项。在这里用上面未收缩的行界即可，故
\[
 \|\pi U\|\le C N^{3/4} R^{1/2}. \tag{5}
\]
相邻隙掩码成本为 $O(N/g)$。到此，$Q^s+E$ 作用的带符号残差至多为 $\delta_2(u)+C N^{3a+3/2}/L$，其中 $E$ 在这里表示快超荷，不是能量。

## 奇偶性在混合项中的第二次应用

跨块色算符记作 $K_i$。由
$\partial_\mu\pi_9=-K_9^{-1}\sum_i(\partial_\mu K_i)\pi_i$
及颜色 Casimir，对一切普通跨块列 $z'$ 有
$\sum_\mu\|(\partial_\mu K_i)z'\|^2\le2N\|z'\|^2$。因此
\[
 \left(\sum_\mu\|(\partial_\mu E_\alpha)U\|^2\right)^{1/2}
 \le C N^{3/2}\big(g^{-1}\|\pi U\|+\||z|U\|\big).
\]
这里 $N^{3/2}$ 中一个 $N$ 允许快 Clifford 行与向量完全纠缠。再对慢 Clifford 系数求和至多付 $CN$，代入 (3)、(5)，得到
\[
 \|\{Q^s_\alpha,E_\alpha\}U\|
 \le C N^{a+13/4}R^{-1/2}.
\]
该混合算符对称且改变快宇称。同一界适用于 $U$ 的快偶部分。以 $F_R^2=\operatorname{av}_\alpha\|E_\alpha U\|^2$ 表示本壳的均方快能量，[选定快线的间隙](slice.md#一个快投影) 给 $\|U_-\|\le C N^{3a/2} R^{-1/2} F_R$。故混合项的期望至多
\[
 C N^{5a/2+13/4} R^{-1} F_R .
\]
另有右乘项不超过 $C q N^{3a/2}R^{-1/2} F_R^2$，见 [slice.md (8)](slice.md#先估计带符号残差再取同一个核列)。在十六行上取均方，并在壳层上使用 $\sum R^{-2}\le C L^{-2}$，可吸收右乘项和前面线性项的一半平方。记 $F^2=\sum F_R^2$，$T_\alpha=Q^s_\alpha-q\mathsf R_\alpha$，则
\[
 \operatorname{av}_\alpha\|T_\alpha U\|^2+\tfrac14F^2
 \le(\delta_2(u)+C N^{3a+3/2}/L)^2+
       C N^{5a+13/2}/L^2. \tag{6}
\]
因此没有把输入残差乘上额外常数。

## 快线微分

沿用 [slice.md (5)](slice.md#一个快投影) 的实系数映射 $L_f$，在每壳以固定 $g$ 作辛缩放，写 $\rho_f=1+R/g$。对单位方向导数有
\[
 \|(\partial L_f)L_f^{-1}\|_{\rm HS}
 \le C\sqrt N\,\rho_f/g . \tag{7}
\]
确实，逆映射对全部缩放坐标及 $\pi_9$ 的算符范数均为 $O(\rho_f)$。微分后，动量系数仅经 $\partial \pi_9$ 出现，其因子为 $K_9^{-1}\partial K_i$，势系数因子为 $\partial K_i/g$。二者的 Hilbert–Schmidt 范数均至多 $C\sqrt N/g$。只有固定个数的空间指标。

对于任何可逆实系数矩阵 $L_f$ 的线性 Dirac 振子，唯一快核投影满足
\[
 \|\partial P\|\le C\|(\partial L_f)L_f^{-1}\|_{\rm HS}. \tag{8}
\]
为验证这条不带条件数的估计，在所选参数点用固定的正交和辛基化到频率 $\omega_j>0$ 的独立振子。此时 $L_f Z$ 为各自乘 $\sqrt{\omega_j}$ 的标准坐标对，$D=(\partial L_f)L_f^{-1}$ 仅作正交共轭。对平方求导。玻色部分为这些坐标的二次式，系数为 $D$ 的对称部分。其作用在真空上的正交分量只有两个量子的激发，模式 $i,j$ 的振幅至多为
$C\sqrt{\omega_i\omega_j}(\|D_{ij}\|_{\rm HS}+\|D_{ji}\|_{\rm HS})$，$D_{ij}$ 表示二阶子块，重复指标的 $\sqrt2$ 因子包括在常数中。费米部分的斜矩阵导数是 $D F_f+F_f D^t$，$F_f=L_f J_{\rm symp}L_f^t$。正交分量也只含两量子，振幅至多为 $C(\omega_i+\omega_j)(\|D_{ij}\|_{\rm HS}+\|D_{ji}\|_{\rm HS})$。由微分本征方程，两种振幅各除以 $\omega_i+\omega_j$。不同无序模式对的激发正交，平方求和即得 (8)。该计算只在单点选基，故不要求频率的光滑排序。

于是 $\|\partial P\|\le C N^{2a+1/2}/R$。用 [slice.md (6)](slice.md#一个快投影) 中的等变平行移动，核列 $J$ 导数的正交部分有同一界，沿线部分是乘以纯虚一形式，其实系数向量的长度至多 $C R\sup\|\partial P\|^2\le C N^{4a+1}/R$。沿线部分与慢超荷收缩是单个 Clifford 乘子，按向量长度计。正交部分即使对所有慢变量直接求和也只需 $C N^{2a+5/2}/R$。故投影对残差增加至多 $C N^{4a+1}/L$。快线自旋均值的梯度仅用正交部分，至多 $C N^{2a+5/2}/R$。由 (6)、快隙、快截断损失及[自旋比较](slice.md#自旋比较)，得到 (1)。

## 普通膨胀的全秩局部图界

在任一秩 $n\ge2$，令 $A=-i(X\cdot\nabla+9d_n/2)$、$Y=\sigma\cdot X$，其中 $Q=-i\sigma\cdot\nabla+M$ 为一个实单位超荷。在支撑 $r\le R$ 的物理向量上，有
\[
 \boxed{\quad \|A u\|\le C\left(R\|Qu\|+n^2\|u\|\right).\quad} \tag{9}
\]
这是[直接剪切估计](shear.md) 对总膨胀的加强，不需要切片。核心上 $Y^2=r^2/2$、$\{Q,Y\}=A$、$i[h,Y]=Q-3M$。设 $X_0=\|QYu\|$、$m_0=\|u\|$、$b=\|Qu\|$。用[自旋形式界](spin.md#直接恒等式) 得
\[
 \begin{aligned}
 X_0^2&=\operatorname{Re}\langle Q(Y^2u),Qu\rangle+
               \operatorname{Re}\langle Yu,[h,Y]u\rangle\\
 &\le C\left(R^2b^2+Rm_0 b+n^2(X_0m_0+Rm_0b)\right).
 \end{aligned}
\]
吸收即得 $X_0\le C(Rb+n^2m_0)$，再用反对易式即可。按紧支撑图核逼近推广到形式域。因而作用在半径 $L$ 的壳截断上的哈密顿交换子满足
\[
 \|[h,\chi_L]u\|\le C\left(L^{-1}\|Qu\|+n^2 L^{-2}\|u\|\right). \tag{10}
\]
先将 $u$ 乘以外扩的壳层函数再用 (9)，其附加超荷残差为 $O(\|u\|/L)$。

## 更窄与更小的两种选择

取 $a=3/2$。这仍足以在每个外项真分裂，因为 $r/(2n^{3/2})\ge R/(4N^{3/2})>2g$。参考轴上的等差标量块的模仍为 $O(R)$。按[单块归约](reduction.md#迭代) 进行至多 $2N-1$ 步，取 $N^s/q\le L<2N^s/q$。式 (1) 给最终 $\delta(v)=O(q N^{8-s})$，自旋总误差 $O(N^{11-s})$，平方质量损失为 $o(1)$。$s=30$ 时恢复原归约的全部精度，且 (10) 在 $x\ge q^2N^{-4}$ 时给出的交换子界为 $o(q^2N^{-8})$，原[有限球论证](reduction.md#有限球实现) 因而适用。这证明 (2)。

以下取 $s=16$，改用 $D=q^2N^{-5}$，同样得到
\[
 \boxed{\quad m\to\infty,\quad 0<x\le q^2\le B/N,\quad
 w=\mathbf1_{\{|h_m-x|\le m^{-2}x\}}w,\quad
 \|\mathbf1_{\{r>C_B x^{-33/2}\}}w\|\le m^{-1},
 \quad \mathfrak c_m[w]\ge(1/3-o(1))x.\quad} \tag{11}
\]
验证如下。最终 $\delta(v)=O(qN^{-8})$，故 $v_0-v$ 的范数为 $O(N^{-3})$，[自旋公式 (4)](spin.md#产品上追踪每块的作用) 的误差为 $O(N^{-1})$，有界块的论证只要求 $N^3D=o(q^2)$。在单块选择时丢弃 $x\le q^2 N^{-3}$ 的纤维，代价至多 $C(q^2N^{-3}+D)\sum_b n_b^2\le C q^2/N$，这里先在每个标号中求和，使用 $\sum_b n_b^2\le N^2$，再按该标号的平方质量相加。留下的相对窗宽至多 $N^{-2}$。所有尾平方范数的积分至多 $C N^{-5}$，丢弃尾范数大于 $N^{-1}$ 的纤维，损失测度 $O(N^{-3})$，带符号的代价至多 $O(q^2/N)$。再作同一比值选择即得 (11)，用 $2L\le4 N^{16}/q\le4 B^{16}x^{-33/2}$。这版未将 $m^{-1}$ 的尾误差直接代入窄 Dirichlet 谱窗结论。

最后，[单轴及九维近簇概率](reduction.md#一轴上的物理位置结论) 可采用 $N^{4a+13}/q\le L<2 N^{4a+13}/q$。这时一次切片的 $\delta(v)\le Cq N^{-12}$，取 $D=q^2N^{-6}$ 足够。[九维近簇](reduction.md#九维联合的版本) 中近对易近似的误差概率至多 $C N^{4a+8}/L^3=o(N^{-2})$。其余条件不变。
