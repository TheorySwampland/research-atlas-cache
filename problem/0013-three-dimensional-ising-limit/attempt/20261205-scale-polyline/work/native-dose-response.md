# 原键恢复后，四个原窗对新增耦合的响应

在剩余的 \(p_*=3/2\) 分支，固定四个原窗。\(F_L\) 为原临界自由立方体，\(V_F\) 和 \(V_T\) 分别为原自由盒与原周期格中四个单窗方差的平均。\(K_P=-\kappa_P(M_1,M_2,M_3,M_4)\)。以下 \(\mathcal G\) 表示原无限格在原窗标准差的磁化归一化下所有标度子列极限均高斯。

令 \(J^{(T)}\) 为放大模型实际加过的全部铁磁二体键，母块目标方差最终配到 \(V_T\)。在同一族同一列 \(L\) 上，
\[
 \mathcal G\quad\Longrightarrow\quad
 \frac{K_{F_L+J^{(T)}}-K_{F_L}}{V_F^2}\longrightarrow+\infty .
 \tag{1}
\]
左侧是装回自由盒原键、再一次撤尽新增键时的实际四窗损失。[周期方差配准的原构造](native-block-amplification.md)

还可把同一逐层规则的最终方差配到 \(V_F\)，记所得的另一组键为 \(J^{(F)}\)。重新选层数时在原构造的 \(E_b\) 中换入 \(V_F\) 即可，因 \(V_F\asymp\chi_L/L^3=L^{-3/2+o(1)}\)。这条路径同样有 \(k\to\infty,\ \rho\in[1/3,2/5]\) 及统一的 \(3/10\le a\le C\)。它满足更强的结论。对每个**固定** \(0<u\le1\)，
\[
 \mathcal G\quad\Longrightarrow\quad
 \frac{K_{F_L+uJ^{(F)}}}{V_F^2}\longrightarrow+\infty .
 \tag{2}
\]
两式中的物理宿主都是 \(F_L\)。变动的只有新增耦合的整组参数。[方差比较及高斯反设在自由盒的传递](scale-allocation.md)

## 一层实耦合就能使局部磁化方差放大

把用于配准的方差记为 \(V_\star\)。先设 \(1\le V_\star/V_F\le D\)，其中 \(D\) 固定，\(V_\star\) 可以为 \(V_F\) 或 \(V_T\)。在四个窗的正平台各取一枚边长 \(\theta L,\ \theta=2^{-h}\) 的完整二幂小盒，再在另一顶层子块取第五枚同形盒作中心。\(h\ge1\) 固定且取足够大，使四窗在对应小盒上各站权重都至少为 \(c_f/L^3\)。对其中任一盒 \(B\)，写 \(m_B\) 为块平均磁化，起点为它自己的原临界自由态。自由盒方差比较和固定倍径比较给
\[
 c_h V_F\le s_B^2:=E_Bm_B^2\le C_hV_F .
\]
在 \(\mathcal G\) 下，\(m_B/s_B\) 依分布趋于标准高斯。具体地，包住 \(B\) 的光滑正窗在原无限格有归一化负四阶趋零，利用四阶逐站正性、增域单调性及上述方差下界，同样得到 \(m_B/s_B\) 的负四阶趋零。由铁磁磁化的 Lee–Yang 乘积和单位方差可得标准高斯极限。整个 \(F_L\) 的均值磁化以及四个原窗也有相同的四阶趋零结论。[自由盒到无限格的比较](interior-transfer.md) · [磁化的 Lee–Yang 乘积](terminal-response.md)

取固定 \(j\ge1\)，将 \(B\) 划分为 \(N=8^j\) 枚边长 \(\ell=2^{-j}\theta L\) 的母块 \(P\)。\(L\) 足够大时，这一层在原构造内。在 \(B\) 的全部原键上只加这一层的母块平方项
\[
 Q=\frac{u a}{v_\ell}\sum_Pm_P^2,\qquad
 v_\ell=V_\star\rho^{-(h+j)},\qquad
 Q\ge u a(8\rho)^j\rho^h\,m_B^2/V_\star .
\]
此不等式逐构形成立。因 \(8\rho\ge 8/3\)，可在 \(u,h,D\) 固定后取 \(j\)，使右侧至少为 \(c(m_B/s_B)^2\)，\(c>1/2\) 固定。先把指数函数截在有限高度，使用上面的高斯分布极限，再去截断，得到**真实自由盒**的 \(Z_B=E_B e^Q\to\infty\)。在加了 \(Q\) 的态中，\(\Pr_Q(Q\le A)\le e^A/Z_B\)，故 \(E_Q Q\to\infty\)。各 \(m_P\) 的两点非负，于是
\[
 \frac{E_Qm_B^2}{V_F}\ \ge\
 \frac{v_\ell}{ua N^2 V_F}E_Q Q\longrightarrow\infty .
\]
这里 \(N\) 与 \(L\) 无关，且 \(a\) 有统一上界。此论证只取每个母块中已经存在的正键，平方的对角项属于无关的常数。

## 用根层实际的键把发散传入四窗

在五个独立小盒上完成上一步，记 \(U_i=m_{B_i}/\sqrt{V_F}\)，中央编号为零，\(v_i=EU_i^2\to\infty\)。根层已有对数权 \(ua_{\rm root}m_\Lambda^2/V_\star\)。只从中留中央自耦合 \(qU_0^2\) 和分别接四个外块的耦合，各项可用系数均有固定正下界。事实上每枚小盒占总体积 \(\theta^3\)，平方的可用系数为 \(u a_{\rm root}\theta^6 V_F/V_\star\)，交叉项为其两倍。

在中央加 \(zU_0^2\)，\(0\le z\le q\)，其中 \(q>0\) 固定在上述可用系数以内。记 \(v(z)=E_zU_0^2,\ d(z)=-\kappa_{4,z}(U_0)/v(z)^2\)。由 \(v'(z)=\operatorname{Var}_z(U_0^2)\)，
\[
 \int_0^q[2-d(z)]\,dz=1/v(0)-1/v(q)\le1/v(0).
\]
被积函数非负。故大尺度上可取某个 \(z_L\le q\) 使 \(d(z_L)\ge1\)，且 \(v(z_L)\ge v_0\to\infty\)。在四条交叉项中只取
\(t(U_0/\sqrt{v(z_L)})\sum_{i=1}^4 U_i/\sqrt{v_i}\)，其中 \(t=1/50\)。四个实际系数都趋零，足够大时均在根层的可用系数以内。物理磁腿引理给这张子图的外块四阶下界
\[
 -\kappa(U_1,U_2,U_3,U_4)
 \ \ge\ (1-4t^2)t^4\,d(z_L)\prod_{i=1}^4\sqrt{v_i}
 \ \longrightarrow\infty .
\]
用四个正平台和逐站负四阶非负把小盒平均换回原窗，再用铁磁四阶增键定理装回其余边，即得 \(K_{F_L+uJ}/V_F^2\to\infty\)。这张子图只用一个固定深度的母块平方层和根层。[物理磁腿引理](magnetic-leg-transfer.md) · [铁磁增键单调性的修正证明](https://arxiv.org/abs/2611.09151)

令 \(V_\star=V_F\) 即证 (2)。对原来的 \(J^{(T)}\) 取 \(u=1\)。任一子列可再取一列使 \(V_T/V_F\) 有界或趋于无穷。前一种情形已证。后一种情形，原放大定理与装回自由盒原键已给 \(K_{F_L+J^{(T)}}\ge cV_T^2\)。在两种情形中，\(\mathcal G\) 都给 \(K_{F_L}/V_F^2\to0\)，故有 (1)。

## 小剂量能严格回传到哪里

对任一配准，令 \(J\) 为实际的非负零对角键矩阵，\(G_F\) 为原自由盒二点矩阵，\(\|\cdot\|_\infty\) 为最大绝对行和。写 \(r=u\|J\|_\infty\|G_F\|_\infty\)。在 \(r<1\) 内，由四阶正耦合输运，每条原窗的站权 \(f_i\) 可传回成 \(g_i=(I-uJG_F)^{-1}f_i\)，得到
\[
 K_{F_L+uJ}(M_1,\ldots,M_4)
 \le -\kappa_{4,F_L}(g_1,g_2,g_3,g_4)
 \le \frac{C_f}{(1-r)^4}[-\kappa_{4,F_L}(m_\Lambda)] .
 \tag{3}
\]
第二步用 \(0\le g_i\le C/[(1-r)L^3]\) 和逐站四阶的符号。输运来自耦合导数中四条二点腿及一个非正的六阶扣项。[有限图的正耦合输运 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/positive-coupling-transport.md) · [Sylvester 的六阶符号](https://link.springer.com/article/10.1007/BF01608973)

原自由盒满足 \(\|G_F\|_\infty\le C\chi_L\le C'L^3 V_F\)，同族的新增键满足 \(\|J\|_\infty\le C/(b^3v_b^{\rm f})\)。取充分小的固定 \(c_0>0\)，则 \(u\le c_0 b^3v_b^{\rm f}/(L^3V_F)\) 保证 \(r\le1/2\)。此段任一模型在原单位有四窗固定下界，都将由 (3) 给原格整盒固定四阶。另一方面，在 \(\mathcal G\) 下，按 \(V_F\) 配准的一族从 \(K_{F_L}/V_F^2=o(1)\) 出发，由 (2) 在每个固定正剂量都发散。连续性及增键单调性给首次达到 \(K_{F_L+u_*J^{(F)}}/V_F^2=1\) 的 \(u_*(L)\)，满足
\[
 c_0\,\frac{b^3v_b^{\rm f}}{L^3 V_F}\ <\ u_*(L)=o(1).
\]
自由配准时左边的尺度因子为 \((8\rho)^{-k}\)。对首次达标的证明仍只在可回传区间以外给出。式 (1) 的发散也表明，只恢复原键并在整段使用绝对费用，会把修改端积累的大尺度涨落一同扣掉。
