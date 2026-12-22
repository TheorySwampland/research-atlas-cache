# 同一路径上的秩一二点检验与方差代价

Camia、Jiang、Newman 在自由盒总磁化上研究过临界 Curie–Weiss 扰动，精确权重为 \(\exp[X^2/(2\operatorname{Var}_0X)]\)。他们给出 \(d\ge4,\ \beta\le\beta_c\) 的标准化修改端子列密度，在任意维的充分高温下得到四次指数密度。以下在任意有限零场铁磁 Ising 图上工作，使用正权磁量 \(X\)，并在同一条改键路径上求有限剂量的比较及首次达标位置。[临界扰动原文](https://arxiv.org/abs/2111.05146)

## 一个二点测量给原四阶双边界

令 \(Y=X/\sqrt{\operatorname{Var}_0X}\)，原方差非零。沿 \(\mu_t\propto e^{tY^2}\mu_0\) 定义 \(v=E_tY^2,\ K=-\kappa_{4,t}(Y),\ d=K/v^2\)。在任意固定 \(0<\alpha<1\)，只测一次 \(v_\alpha^*=E_{\alpha/2}Y^2\)，定义 \(D_\alpha=1/v_\alpha^*-(1-\alpha)\)。则
\[
 \frac{1-(1-\alpha)^3}{6}\,d_0
 \le D_\alpha\le
 \frac{(1-\alpha)^{-3}-1}{6}\,d_0 .                         \tag{1}
\]
尤其在权重 \(e^{Y^2/4}\) 处，
\[
 \frac67(1/v^*_{1/2}-1/2)\le d_0
 \le\frac{48}7(1/v^*_{1/2}-1/2).                              \tag{2}
\]

**证明。** \(F_t(z)=\log E_t e^{zY}\) 满足 \(\partial_t F_t=\partial_z^2F_t+(\partial_zF_t)^2-v\)。在零场求二、四次导数得
\[
 v'=(2-d)v^2,\qquad K'=8vK-\kappa_{6,t}.
\]
铁磁性贯穿正平方路径。四阶负核随各边增大而非减，故 \(K_t\ge K_0\)。六阶符号给 \(K_t'\le8v_tK_t\)。又 \(v'=\operatorname{Var}_t(Y^2)\ge0\) 且 \(v'\le2v^2\)，故对 \(t<1/2\) 有 \(1\le v_t\le(1-2t)^{-1}\) 和 \(K_t\le K_0(1-2t)^{-4}\)。于是 \((1-2t)^2d_0\le d_t\le(1-2t)^{-4}d_0\)。积分恒等式 \(D_\alpha=\int_0^{\alpha/2}d_t\,dt\) 即得 (1)。取 \(\alpha=1/2\)，左右积分分别是 \(7/48,7/6\)，倒置即得 (2)。[Ursell 增键单调性](https://arxiv.org/abs/2207.12247) · [证明勘误](https://arxiv.org/abs/2611.09151)

取固定的非负光滑体窗，或四个分离窗的和。在原自由盒与无限格方差可比的同一列好尺度上，若修改端 \(v_{1/2}^*\le2-\epsilon\)，(2) 给 \(d_0\ge3\epsilon/[7(2-\epsilon)]\)。按自由盒单位若同一窗在无限格的方差不超过 \(A\)，四阶增域比较给 \(d_{\infty}\ge d_0/A^2\)。按无限格自身方差归一后，Lee–Yang 偶矩界保证四阶矩沿弱收敛子列也收敛；该线性组合的高斯极限四阶累积量应为零。故得到非高斯子列。指定四种不同标签的混合四阶须另控。已有 \(c/\log L\) 输入只保证 (1) 的二点差至少是同阶。当前没有该二点差的尺度一致正下界。

## 第一次放大的位置及其代价

取 \(\delta=1/100,\quad 0<d_0<\delta\)，记 \(t_\delta=\inf\{t:d_t=\delta\}\) 及 \(v_\delta=v(t_\delta)\)。在所有这样的有限图上一致有
\[
 v_\delta\asymp_\delta d_0^{-1/2},\qquad
 1-2t_\delta\asymp_\delta\sqrt{d_0}>0.                          \tag{3}
\]
未归一的 \(e^{tX^2}\) 路径上，第二式左端为 \(1-2t_\delta\operatorname{Var}_0X\)，第一式左端是方差倍率。因而将趋零的种子仅凭一个正平方放大到固定的小四阶，需要相应的方差增长。

**证明。** 有限磁量的 Lee–Yang 乘积在零点附近可写成 \(\prod_j(1+a_jz^2)\)，其中 \(a_j>0\) 是成对虚零点模长的逆平方。故 \(K=12\sum a_j^2,\ \kappa_6=240\sum a_j^3\)，从而
\[
 0\le\eta:=\kappa_6/v^3\le (10/\sqrt3)d^{3/2}.
\]
两个微分恒等式给 \(d'=v(4d+2d^2-\eta)\)。在 \(0<d\le\delta\) 上，
\[
 g=\frac{d\log d}{d\log v}=\frac{4+2d-\eta/d}{2-d},\qquad
 |g-2|\le4\sqrt d,\qquad g\ge3/2.
\]
若永不达标，\(v'\ge(2-\delta)v^2\) 与有限图磁量有界矛盾。至首次达标时 \(d\) 严格上升，积分 \(|d\log(d/v^2)/d\log d|\le3\sqrt d\) 给
\[
 e^{-6\sqrt{\delta}}\le\frac{d/d_0}{v^2}\le e^{6\sqrt{\delta}}.
\]
又由 \(g\ge3/2\)，对 \(1\le v\le v_\delta\) 有 \(d(v)\le\delta(v/v_\delta)^{3/2}\)。换元积分得
\(\int_0^{t_\delta}d_t\,dt\le2\delta/[(2-\delta)v_\delta]\)。代入 \((1/v)'=d-2\)，即得
\[
 \frac{1-2\delta/(2-\delta)}{v_\delta}\le1-2t_\delta\le\frac1{v_\delta}.
\]
这证明 (3)。它量的是秩一模型自身标准化四阶的首次达标，四条外部磁腿及多模式改键仍要分别处理。

## 有限个改变模式的二点条件

设变更后的**整条路径终点**相对于原图 \(P_L\) 的密度，恰为 \(Z_L^{-1}\exp(X_L^\top A_L X_L/2)\)。其中 \(X_L\) 由固定个数 \(m\) 的原磁量组成，均用原单位计，\(A_L\) 为确定的有号对称矩阵，\(\sup_L\|A_L\|<\infty\)。另记四个原窗 \(M_L=(M_{1,L},\ldots,M_{4,L})\)，在原模型全高斯反设下，沿所考察子列 \((X_L,M_L)\) **联合**趋于中心高斯向量。系数矩阵和原协方差均可再取收敛子列，极限协方差允许退化。

若同一终点的真实二点满足 \(E_{Q_L}|X_L|^2\le C\)，则 \(Q_L\) 下四窗的每个子列极限均高斯。若终点仍是零场铁磁 Ising 且各窗非负，四窗矩也收敛至对应高斯矩。于是同一终点的固定正混合四阶直接反证原模型全高斯。这里反证推出原场有非高斯子列，不能仅凭此推定原图上同一四标签累积量的符号或大小。

**证明。** 终点二阶界给 \(X_L\) 在终点律下紧。取 \(R\) 使 \(Q_L(|X_L|\le R)\ge1/2\)，有 \(Z_L\le2e^{\|A_L\|R^2/2}\)。原律下 \(X_L\) 紧亦给 \(Z_L\) 一致正下界。取 \(A_L\to A,\ Z_L\to Z\)，对任意有界连续的联合测试函数，用只截断 \(|X_L|\) 的连续截断传递分子。再由终点紧性移去截断，得到 \(Z=E_G e^{X^\top A X/2}<\infty\)，联合极限是这个二次权下的中心高斯律，可在原联合协方差的支撑上配方。对每个非负窗，终点铁磁四阶不等式给 \(E_QM_i^4\le3(E_QM_i^2)^2\)，Paley–Zygmund 与刚得的终点紧性推出 \(E_QM_i^2\) 一致有界。Lee–Yang 矩界于是给六阶一致有界，从而四阶及所有四窗混合积一致可积。若补偿使某些实际总键变为反铁磁，分布结论仍成立；要传递四窗累积量，须另证终点四阶一致可积，例如每窗统一的 \(4+\varepsilon\) 阶矩界。

对固定块形、固定个数的非负块平均，若每个改变模式的格点权由同一宽窗 \(U_L\) 的常数倍上盖，则在铁磁终点 \(E_QX_i^2\le C_i^2E_QU_L^2\)。同一个宽窗方差有界就足够。模式数随尺度无界、系数无界或相对原图还含改变过的物理接缝时，需分别控制尾部模式、参数或额外密度因子。已有两层正耦合的固定四窗下界与中央模式的方差放大发生在同一个修改端；上面的回传条件要求该端所有改变模式的方差和有界。[两层修改端](https://github.com/TheorySwampland/research-atlas-cache/blob/2586a7960ddeb5f989a16a0364097eb75f8e5614/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-two-layer.md) · [原格实际剂量响应](https://github.com/TheorySwampland/research-atlas-cache/blob/2586a7960ddeb5f989a16a0364097eb75f8e5614/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-dose-response.md)
