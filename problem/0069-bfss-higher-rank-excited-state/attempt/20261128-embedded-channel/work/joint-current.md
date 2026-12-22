# 共同 Cartan current 的有符号正估计

续于 cache `9e7875b36ec15fe050f4003d8a39dce2a9269605`。目标仍是 SU(3) 无界正点谱的判定。本节处理 [逃逸框架](escape-framework.md) 中共同半径的具体障碍：凸 Hessian 本身不能支付有符号的 bi-Laplacian，孤立 binary 估计也不能吸收任意分区误差。

**新结论：** 在同一个十八维 Cartan 空间构造一个 Weyl 不变二次齐次半径。它在三个深 binary 区精确等于各自的中心二次半径，在 regular 区等于共同总半径；其完整自由 current 保留一份 Hessian 动能和严格的 Hardy 余量。一个明确的慢对数分区的全部 kinetic IMS 也由该余量支付。

这是完整 scalar current 的正估计。实际 BFSS 的连续 child、快补空间及前次非等距运输的共同测试尚须连接；本节不把这个 scalar 结论登记为实际共同核单射或全扇区谱上界。

## 1. 一个共同空间

使用 mass-normalized Jacobi 坐标
\[
z=(C_a,b_a)\in\mathbb R^9\oplus\mathbb R^9,
\qquad r_a=|C_a|,\quad s_a=|b_a|,\quad
\rho^2=r_a^2+s_a^2.
\tag{1}
\]
三个标号是同一物理 Cartan 空间的不同坐标。任意两个坐标组由系数 \(1/2,\sqrt3/2\) 的正交 Jacobi 变换联系。若 \(t_a=s_a/r_a\le\delta\) 且 \(\delta\) 足够小，其余两组的 \(r_j,s_j\) 都与 \(r_a\) 可比。因此三个这样的窄管不相交。

主仓 [convex normal radius floor](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/convex-normal-radius-floor.md) (5)–(14) 给出可用的慢 normal-radius profile；其原文讨论五次齐次 current。本节重新计算二次齐次情形，不引用其正号作为二次情形的结论。[switching obstruction](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/graf-current-switching-obstruction.md) 也要求保留完整量子项，不能只检查两个端点。

## 2. 慢 profile 与精确端点

固定平滑单调下降的 \(\chi\)，在 \(( -\infty,0]\) 上为一，在 \([1,\infty)\) 上为零。先取一个充分大的有限 \(L\)，再选 \(0<\delta\le1/8\)，置 \(a_0=\delta e^{-L}\)。对 \(0<t\le\delta\) 定义
\[
\begin{aligned}
m(t)&=1+3\chi\!\left(\frac{\log(t/a_0)}L\right),\\
B(t)&=\delta\exp\left[-\int_t^\delta m(v)\frac{dv}{v}\right],\\
H(t)&=\frac{\delta^2}{2}-\int_t^\delta B(v)\,dv.
\end{aligned}
\tag{2}
\]
在 \(t\ge\delta\) 处延拓为 \(B=t,H=t^2/2\)。令 \(D=t\partial_t\)。选择 \(L\) 使
\[
1\le m\le4,\qquad Dm\le0,\qquad |Dm|,|D^2m|\le1.
\tag{3}
\]
于是 \(0<B\le t\)、\(H\ge t^2/2\)，且在 \(t\le a_0\) 有 \(B=\beta t^4\)，其中 \(\beta>0\) 在 \(L,\delta\) 后固定。

为取得真正平坦的 binary 端点，再选 \(0<2\eta<a_0\)。固定平滑单调上升的 \(\theta\)，在 \(z\le1\) 为零，在 \(z\ge2\) 为一；取 \(H_5'=z^4\theta(z)\)，且 \(H_5=z^5/5\) 于 \(z\ge2\)。仅在 \(t<2\eta\) 将 profile 改为
\[
H(t)=H(0)+\beta\eta^5 H_5(t/\eta).
\tag{4}
\]
这里右侧 \(H(0)\) 是修改前的值。所有导数在 \(2\eta\) 匹配。记修改后的常值为 \(H_{\rm flat}\)，并令
\[
q=\frac{H'}t,\qquad X=Dq,\qquad
A=1+2H-tH',\qquad c_\Phi=(1+2H_{\rm flat})^{-1}.
\tag{5}
\]
这些量满足 \(0\le q\le1\)、\(X\ge0\)、\(A\ge1\)。在平坦区 \(q=X=0\)。\(c_\Phi\) 有固定正下界。

在第 \(a\) 个窄管中置
\[
\Phi(z)=c_\Phi r_a^2\left(\frac12+H(t_a)\right),
\tag{6}
\]
在所有窄管之外置 \(\Phi=c_\Phi\rho^2/2\)。外端点的各阶导数精确一致；三个窄管不相交，故这是一个光滑、Weyl 和 Spin(9) 不变的共同函数，定义于 \(z\ne0\)。其深 binary 值精确为 \(r_a^2/2\)，而非一个未与模型中心 current 匹配的常数倍。

在单个管中，径向单位向量记为 \(e_r,e_s\)，直接微分给
\[
\boxed{
G:=\operatorname{Hess}\Phi
=c_\Phi\left[
A I_C\oplus qI_b
+X(te_r-e_s)\otimes(te_r-e_s)
\right]\ge0.
}
\tag{7}
\]
因此全局 \(\Phi\) 凸。平坦区的 Hessian 在 child 方向确实退化；后面的估计不除以这个退化特征值。

## 3. 保留量子项的 Hardy 恒等式

令 \(K_0=-\Delta_{18}/2\)、\(\mathscr A_\Phi=(\nabla\Phi\cdot p+p\cdot\nabla\Phi)/2\)。其完整自由 current 为
\[
\mathcal Q_\Phi[u]
=\langle u,i[K_0,\mathscr A_\Phi]u\rangle
=\int \nabla u^*G\nabla u
-\frac14\int\Delta^2\Phi\,|u|^2.
\tag{8}
\]
所有式子先用于避开原点和 Jacobi 碰撞集的光滑紧测试，且可逐 Clifford 分量相加。

对任意正权 \(w\)，完整 ground-state 恒等式是
\[
\mathcal Q_\Phi[u]
=\int w^2\nabla(u/w)^*G\nabla(u/w)
+\int\mathcal R_w[\Phi]|u|^2,
\qquad
\mathcal R_w[\Phi]
=-\frac{\operatorname{div}(G\nabla w)}w-\frac14\Delta^2\Phi.
\tag{9}
\]
在第 \(a\) 个管中先取 \(p_*=7/2\)、\(w_a=r_a^{-p_*}s_a^{-p_*}\)。直接计算得到本次关键公式
\[
\boxed{
\mathcal R_{w_a}[\Phi]
=\frac{c_\Phi}{r_a^2}
\left[
\frac{49}{4}\left(A+\frac q{t_a^2}\right)
-\frac{(1+t_a^2)^2}{4t_a^2}\bigl(D^2X+2DX\bigr)
\right].
}
\tag{10}
\]

可用下面两行独立检查全部混合导数。写 \(F=9(A+q)+(1+t^2)X\)，则
\[
\Delta\Phi=c_\Phi F(t),\qquad
\Delta^2\Phi=\frac{c_\Phi}{r^2t^2}
\bigl[(1+t^2)D^2F+7(1-t^2)DF\bigr].
\tag{11}
\]
将 \(DA=-t^2X\)、\(Dq=X\) 代入 (9)，全部未微分的 \(X\) 项取消，剩下 (10)。因此 (10) 已包含有符号的 bi-Laplacian，未把它按凸性丢掉。

## 4. 过渡区的严格正号

在未经 flat-start 修改的部分，\(Dq=(m-1)q\)，所以
\[
D^2X+2DX
=q\left[(m-1)^2(m+1)+(3m-1)Dm+D^2m\right]
\le46q.
\tag{12}
\]
在 \(t\le1/8\)，(10) 因而给
\[
\mathcal R_{w_a}[\Phi]
\ge\frac{c_\Phi}{r^2}
\left[\frac{49}{4}A+\frac{3177}{8192}\frac q{t^2}\right]
\ge\frac{c_\Phi}{r^2}
\left[\frac{49}{4}A+\frac38\frac q{t^2}\right].
\tag{13}
\]
这是贯穿整个慢 ramp 的估计。

在 flat start，令 \(z=t/\eta\)，精确式为
\[
D^2X+2DX
=\beta t^3\left[
45\theta+51z\theta'+14z^2\theta''+z^3\theta'''
\right].
\tag{14}
\]
其可能的负贡献至多为 \(C_\theta\beta\eta/r^2\)，而 \(q/t^2\le C\beta\eta\)。在 \(L,\delta,\beta\) 之后把 \(\eta\) 取得足够小，(13) 的固定正余量仍留下一个固定比例。平坦区则直接为 \(49/(4r^2)\)。

现在使用真正共同的权
\[
w=w_1+w_2+w_3.
\tag{15}
\]
在第 \(a\) 个管中，\(w_j/w_a\le C t_a^{7/2}\) 对 \(j\ne a\) 成立，其余两权的前两阶对数导数均为 \(O(r_a^{-1}),O(r_a^{-2})\)。由 (7)、(11) 和固定 profile 的导数界，
\[
\mathcal R_{w_j}[\Phi]
\ge-\frac C{r_a^2}\left(1+\frac q{t_a^2}\right),
\qquad j\ne a,
\tag{16}
\]
flat-start 的额外 \(C_\theta\beta\eta/r_a^2\) 也已支付。由于余量在除以权之前是线性的，
\[
\mathcal R_w[\Phi]=\sum_j\frac{w_j}{w}\mathcal R_{w_j}[\Phi].
\tag{17}
\]
故选择充分窄的固定 \(\delta\) 后，不相容权的全部负贡献被 (13) 吸收。在 regular 区 \(G=c_\Phi I\)、\(\Delta^2\Phi=0\)，每个权的余量为 \((49c_\Phi/4)(r_j^{-2}+s_j^{-2})\)，本来就是正的。

定义共同正权
\[
\mathcal W(z)=\rho^{-2}
+\sum_{a:t_a<\delta}\frac{q(t_a)}{s_a^2}.
\tag{18}
\]
至多一个和项非零，且 flat 区的 \(q/s_a^2\) 按零延拓。存在固定 \(\kappa>0\) 使
\[
\boxed{\mathcal R_w[\Phi]\ge\kappa\mathcal W.}
\tag{19}
\]
参数顺序可以明确为：先选 \(L\) 支付 (3) 和下节的慢分区费用，再选 \(\delta\) 支付几何分离与 (16)，最后选 \(\eta\) 支付 (14)。每一步均为有限解析选择。

这个次序使用统一常数，而非事后依赖 \(L\) 的 profile 范数：在 \(\delta\le\delta_0\le1/8\)、(3) 成立及 \(C_\theta\beta\eta\le\varepsilon_0\) 时，ramp 上 \(|D^kX|\le Cq\)（\(k\le2\)），flat start 由 \(\beta\eta\) 支付，且 \(c_\Phi\ge64/65\)。因此 (16)、下节 (22) 和 \(|\Delta^2\Phi|\le C\mathcal W\) 的常数以及可选正余量均对容许的 \(L,\delta,\eta\) 统一；可以先把 \(L\) 选大而不形成循环。

## 5. 保留动能与支付 signed IMS

同一计算给 \(|\Delta^2\Phi|\le C\mathcal W\)。将 (9)、(19) 与 (8) 作固定比例凸组合，可保留一份原 Hessian 动能：存在固定 \(\tau,\kappa_1>0\)，
\[
\boxed{
\mathcal Q_\Phi[u]
\ge\tau\int\nabla u^*G\nabla u
+\kappa_1\int\mathcal W|u|^2.
}
\tag{20}
\]
例如先取 \(\tau\) 使 \((1-\tau)\kappa-\tau C/4\ge\kappa/2\)。这里没有把 Hessian 退化方向换成全梯度范数。

若使用局部图，选一个明确的 squared partition。在每个不相交的管的 \(a_0<t<\delta\) 上，以固定光滑角函数 \(\Upsilon\) 从零变到 \(\pi/2\)，置
\[
\vartheta_a=\cos\Upsilon\!\left(\frac{\log(t/a_0)}L\right),
\qquad
\vartheta_0=\sin\Upsilon\!\left(\frac{\log(t/a_0)}L\right),
\qquad \sum_{j=0}^3\vartheta_j^2=1.
\tag{21}
\]
端点作其精确常值延拓。由 \(|D\Upsilon|\le C/L\)、\(X\le3q\) 和 (7)，全部 kinetic IMS 满足
\[
\mathcal E_{\rm IMS}
:=\sum_j\nabla\vartheta_j\cdot G\nabla\vartheta_j
\le\frac C{L^2}\mathcal W.
\tag{22}
\]
精确有符号恒等式是
\[
\mathcal Q_\Phi[u]
=\sum_j\mathcal Q_\Phi[\vartheta_j u]
-\int\mathcal E_{\rm IMS}|u|^2.
\tag{23}
\]
所以该分区的负项由 (20) 中预留的一部分 \(\kappa_1\mathcal W\) 支付。不是任意角分区都满足这个小量估计。若直接使用未分区的共同 current，则根本不另加 (22)；不能重复扣账。

旧的 total-dilation neck 证明还有一个不能照搬的步骤。现在
\[
\nabla\Phi\cdot\nabla t=c_\Phi t(q-A),\qquad
[\mathscr A_\Phi,\vartheta(t)]
=-i c_\Phi(q-A)D\vartheta,
\tag{24}
\]
一般不为零。式 (23) 已保留完整 Hamiltonian product；只使用旧 charge 层的对易取消会漏掉 (24)。

所有 Jacobi 碰撞集的 codimension 为九。Hardy 恒等式可先避开它们，再用缩小 cutoff 延拓到通常光滑紧测试；在被压平的 child 碰撞附近，相应 Hessian cutoff 费用为零，在其余部分用高 codimension 的一阶图密度。原点仍由实际内截断隔开。

## 6. 对实际源的精确帮助与剩余

二次齐次性给 \(\nabla\Phi=Gz\)、\(z\cdot Gz=2\Phi\le C\rho^2\)。因此即使在 rank-nine plateau，仍有
\[
|\nabla\Phi\cdot\nabla f|^2
\le C\rho^2\nabla f^*G\nabla f.
\tag{25}
\]
又因 \(\Delta\Phi\) 有界，在半径 \(R\) 的环域上，
\[
\|\mathscr A_\Phi f_R\|
\le C\left(R\mathcal I_R[f]^{1/2}+\|f_R\|\right),
\quad \mathcal I_R[f]=\int_{\mathcal A_R}\nabla f^*G\nabla f.
\tag{26}
\]

在一个固定能窗 \(\mathcal I\Subset(0,\infty)\) 内，主仓 [coupled escape](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-coupled-escape.md) (3)–(7) 的实际 charge residual 为 \(O_{\mathcal I}(R^{-5/2})n_R\)。对其确实具有该源结构的 bulk 部分，(26) 和 Young 给
\[
\begin{aligned}
|\mathfrak E_{{\rm bulk},R}|
\le{}&\varepsilon\left[
\mathcal I_R[f]+\mathcal I_R[h]
+R^{-2}(\|f_R\|^2+\|h_R\|^2)\right]\\
&+C_{\varepsilon,\mathcal I} R^{-3}n_R^2.
\end{aligned}
\tag{27}
\]
这把直接 current 范数估计中的 \(R^{-3/2}n_R^2\) 改善为保留动能后的 \(R^{-3}n_R^2\)，没有除以退化的 child 曲率。

然而，既有 \(\sum_Rn_R^2<\infty\) 只是图与源的总预算，不能把 \(\sum_RR^{-3}n_R^2\) 自动换成同一个场的任意小 Hardy 质量。还须证明实际加权图／源回返估计，并跟踪目标所需的高能量常数；本节的 scalar 定理不提供这些实际常数的全能量预算。

此外，[实际正常形运输](actual-frame-transfer.md) 中源配对的物理测试是
\[
v_E=\mathcal D_E^*\mathcal C_E^{-*}\mathscr A f,
\tag{28}
\]
含旧完整补空间返回。它不自动等于一个局部 scalar current 的物理提升。主仓 [complete child signed partition current](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/complete-child-signed-partition-current.md) (33)–(34) 的共同响应恒等式明确保留这一差额；此处只使用该代数要求，不调用其其他 rank 的分析结论。实际联合证明还须匹配这个测试、处理完整 \(aP\mathcal M Q_{\rm ac}\) 相干源，并保留 (24) 及内层 fast 重建。式 (20)–(23) 支付的是此前确实未支付的 scalar 量子项和指定分区项；它没有替代这些物理步骤。

本节没有使用散射完备性、resolvent 虚部边界值或数值验证，也没有改变原候选的实际出射振幅或匹配方程。
