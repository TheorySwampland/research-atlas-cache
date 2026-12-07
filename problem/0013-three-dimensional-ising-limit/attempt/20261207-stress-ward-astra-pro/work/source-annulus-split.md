# 立方环内完整四次分裂项的绝对精度

取 \(q=e_1,\ I=\{\pm e_2,\pm e_3\}\)，上磁端 \(y\) 与下磁端 \(z\) 使用[原正磁窗与归一化](source-crossing-drift.md)。令 \(s=y-X\) 为上磁端相对于漂移锚点的位置，取整个三维立方环 \(A=\{s:k<|s|_\infty\le L\}\)，\(1\le k<L=o(R)\)。记 \(S_{A,R}\) 为所有 \(X=y-s\) 上原 Wick 漂移 \(V_X^{(4)}\) 与 \(\sigma_y\sigma_z\) 配对时，**全部** \((3+1)(1+1)\) 分裂的 Ward 读数，两端放置均计入。此环在上半空间且位移权为一。下式在 \(L=o(\sqrt R)\) 以绝对 \(o(1)\) 精度给出 \(S_{A,R}\)。

## 所需的原态读数

遍历四个三元组 \(P\subset I\)，在 \(i\in P\) 的项中以 \(\{j,l\}=P\setminus\{i\}\)。以 \(\sigma_v\) 的格点下标直接标记自旋，取
\[
 \begin{split}
 d&=\sigma_{-q}-\sigma_q,\quad D(v)=G(v+q)-G(v-q),\quad H_i(v)=G(v-i),\\
 U_P(v)&=\kappa_4((\sigma_e)_{e\in P},\sigma_v),\qquad
 K_{jl}(v)=\kappa_4(d,\sigma_j,\sigma_l,\sigma_v).
 \end{split}
\]
\(D\) 在负 \(q\) 侧为正。由过原点的 \(q\) 镜，\(K_{jl}\) 和 \(D\) 在 \(q\) 向为奇，且 \(|K_{jl}(v)|\le G(j-l)|D(v)|\)。\(U_P\) 关于 \(q\) 为偶。定义有限和
\[
 B_A=\sum_{s\in A}U_P(s),\quad H_A=\sum_{s\in A}H_i(s),\quad
 a_A=\sum_{s\in A}s_qD(s),\quad b_{jl,A}=\sum_{s\in A}s_q K_{jl}(s).
\]
\(B_A,H_A\) 各可选择任一 \(P,i\)，由方环的横向对称性其值相同。此外 \(a_A\le0,\ b_{jl,A}\ge0\)。记 \(E_R\) 为[上磁端六键给出的系数 (5)](source-plane-split.md)。在本节它只乘 \(2\mathcal C_R\)，故可直接用原磁端平均的分子定义。只须再取一个远磁窗读数
\[
 \mathcal I_R(U)=\frac{1}{A_R^2}\sum_{X,z}(\partial_q g)(X/R) f(z/R)
                 \sum_{P}U_P(z-X).
\]
则
\[
 \boxed{\quad S_{A,R}=2\mathcal C_R(4B_A-E_R H_A)
       + a_A\,\mathcal I_R(U)
       +\mathcal C_R\sum_{P}\sum_{i\in P}b_{jl,A}
       +O\!\left(\frac{\chi_L}{R}+
                 \frac{(L+1)^2\chi_L}{R^2}\right). \quad}             \tag{1}
\]
所有系数都保留原格点四点或二点函数。即使四个分裂族的大小随 \(L\) 发散，式 (1) 的误差依然在绝对 Ward 单位下计量。\(\chi_L\le C(L+1)^2\) 给出所述半径范围。固定 \(k,L\) 时还可用 \(\mathcal I_R(U)=4(\lambda_3-g_3)\mathcal C_R+o(1)\)，因为单源电流局部极限给出每个 \(U_P(v)/G(v)\to\lambda_3-g_3\)，且两源有宏观缓冲。对增长的 \(L\)，式 (1) 保留实际 \(\mathcal I_R(U)\)，从而无需该极限的收敛率。[局部三点与单磁腿的极限](magnetic-source-neighborhood.md)

## 对两种磁端放置分别求一阶矩

以 \(v=z-X\)。给定 \(X,y,z,P\)，全部分裂的精确值为
\[
 D(v)U_P(s)+\sum_i H_i(s)K_{jl}(v)
       +D(s)U_P(v)+\sum_i K_{jl}(s)H_i(v).                           \tag{2}
\]
前两项是远端接含 \(d\) 的块，后两项是近端接该块。未取任何绝对值时，它们共同乘原权 \(R g((X+s)/R) f(z/R)/A_R^2\)。在涉及的远磁窗上 \(D(v)\ge0,\ K_{jl}(v)=-D(v)\eta_{jl}(X,z)\)。

在前两项中，在 \(X/R\) 展开 \(g\) 至一次。四组三元组的 \(\sum_P U_P(s)\) 反演为偶，一次矩为零。每个 \(H_i\) 在立方环上的一次矩至多为 \(C\chi_L\)。对内外两个立方体分别换元，位移一格的边面费用为 \(O(\chi_L)\)，因为沿 \(i\) 的单调性给 \(r\sum_{p\perp i,\,|p|\le r}G(ri+p)\le C\chi_r\)。垂直于 \(i\) 的两个一次矩分量由反射为零。又有 \(|U_P(s)|+H_i(s)\le C G(s)\)。二阶误差上界因此为 \(C(L+1)^2\chi_L/R^2\)，一次误差为 \(C\chi_L/R\)。这里 \(R D(v)\) 与固定紧支包络及 \(f\) 按 \(A_R^{-2}\) 配对一致有界，可把格差移到光滑窗上；所有包络的 \(q\) 支撑仍在原下窗右侧。常数项正给 (1) 的第一项。

在后两项中，近端 \(D(s),K_{jl}(s)\) 都在 \(q\) 向为奇。先将 \(s\) 与只反转 \(s_q\) 的 \(\theta s\) 配对。有
\[
 \frac R2\big[g((X+s)/R)-g((X+\theta s)/R)\big]
  =s_q\,\partial_qg(X/R)+\frac{s_q}{R}
    \sum_{e=2,3}s_e\,\partial_{qe}g(X/R)
        +O\big(|s_q|(L+1)^2/R^2\big)
\]
乘相应的紧支导数包络。逐条 \(q\) 向格线分部求和给
\(\sum_{s\in A}|s_qD(s)|\le C\chi_L\)。确切地说右半格线的 \(G(s-q)-G(s+q)\) 非负，先扩大为完整立方体，再把 \(s_q\) 的差分移到常数，外端的非正项可丢弃。\(K_{jl}\) 有同一绝对矩界。所有剩余的远磁腿均按 \(A_R^{-2}\) 与光滑包络有 \(O(1)\) 界，因 \(H_i(v)\) 及 \(|U_P(v)|\) 各至多为有界步平移后二点核的常数倍。

近端为 \(D\) 时，混合二阶项由横向反演消失。近端为 \(K_{jl}\) 时，把 \((P,i,j,l)\) 与 \((-P,-i,-j,-l)\) 配对。横向反演使其混合矩反号，两个远腿给 \(H_i(v)-H_{-i}(v)\)。将这两个有界步平移移到光滑的 \(f\)，其与 \(\partial_{qe} g\) 的磁读数为 \(O(R^{-1})\)。因 \(\sum |s_q s_e K_{jl}(s)|\le CL\chi_L\)，混合项只花 \(O(L\chi_L/R^2)\)。最后，远单腿 \(A_R^{-2}\sum(\partial_q g) f H_i\) 等于 \(\mathcal C_R+O(R^{-1})\)，由同一平移及中心差分截断得到。用 \(\sum_{P,i}|b_{jl,A}|\le C\chi_L\) 支付误差，正得 (1) 的余下两项。这个推导保留靠近磁端的一整立方环；对仅有 \(s_q=0\) 的一层，后两项逐锚为零。[整层的符号及重合六点项](source-plane-split.md)

## 代回六点全连通项

令 \(C_{6,A,R}\) 为同一环内原六点全连通项，以 \(\mathcal V_{\mathrm{out},R}^+\) 表示半空间中环外的完整 Wick 四次漂移，含上磁端本身。记 (1) 右端前三项为 \(P_{A,R}\)。按[完整四次、六次的穿源恒等式 (8)](source-crossing-drift.md)，在 \(L=o(\sqrt R)\) 上，平面匹配等价于
\[
 C_{6,A,R}+\mathcal V_{\mathrm{out},R}^+
 =-P_{A,R}-\frac{4}{r\gamma k_0}
                   (\alpha\mathcal C_R-r\mathcal H_R)+o(1),
 \qquad k_0=1-\operatorname{sech}(4\beta_c).
\]
同一环内的两类分裂均已在 \(P_{A,R}\) 中算到小量精度。六点项和环外真实漂移的合计仍缺这一数值估计。若取紧支位移，环内公式原样成立，环外项按原权计算，并须加回穿源式 (7) 的侧面与纵向响应。
