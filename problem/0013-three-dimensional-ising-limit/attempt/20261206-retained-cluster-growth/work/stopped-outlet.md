# 三步停时后，哪些真实质量能用两点函数付清

沿用[三步选根](frontier-return.md)。64 枚种簇都在同一份原 FK 图上查询，停时 \(\mathcal A\) 包含全部已查缝束及叶内报告。只数获胜起点的三步球给 \(b\)，收缩全部已见开边后，已知根质量为 \(m_0\)。删去这个根，余图 \(P\) 的物理顶点质量为 \(m_y\)，其零场两点为 \(G\)。根向一组顶点 \(T\) 仍有未查的入射，目标耦合 \(j_z'>0\)，记 \(t_z=\tanh j_z'\)、\(D_z=t_z^{-2}-1\)。令 \(f_z=\sum_y G(z,y)m_y\)，并以
\[
       R^2=f^\mathsf T(G_{TT}+D)^{-1}f
\]
表示上一轮式 (3) 的根号内量，空集时取零。本节所有有限图估计均对这同一份停时报告单独成立。

## 可以逐项加入长程两点下界

设 \(K_{zy}\le G(z,y)\) 为任何对称的非负逐项下界。把 \(T\) 上的 \(v\) 在 \(P\setminus T\) 延为零，有
\[
 R^2\ge
 \sup_{0\le v_z\le 2m_z}
 \left\{\sum_{z\in T,y\in P}v_z(2m_y-v_y)K_{zy}
                      -\sum_{z\in T}D_zv_z^2\right\}.                  \tag{1}
\]
在真实 \(G\) 上，把非奇异二次型配方得 \(R^2=\max_v[2v^\mathsf T f-v^\mathsf T(G_{TT}+D)v]\)。在写明的盒约束内，每个被替换的两点系数为非负，故只沿真实下方路径估 \(K\) 即可。此证明避开了把逐对铁磁单调性直接用于逆矩阵的问题。取 \(K_{zy}=\mathbf1_{z=y}\) 和 \(v_z=m_z t_z^2\)，即得
\[
                    R\ge\sqrt{\sum_{z\in T}m_z^2t_z^2}.                \tag{2}
\]
若另有互异端点或远侧质量的两点下盖，在同一 \(v\) 上给 (2) 的平方增加
\[
 2\sum_{\{z,w\}\subset T}m_zm_w(t_z^2+t_w^2-t_z^2t_w^2)K_{zw}
       +2\sum_{z\in T,y\notin T}m_z t_z^2m_y K_{zy}.
\]
也可以先向出口分配远侧质量。给每个 \(y\notin T\) 取非负份额 \(\pi_{wy}\)，使 \(\sum_{w\in T}\pi_{wy}\le1\)。令 \(a_w=m_w+\sum_{y\notin T}\pi_{wy}m_y K_{wy}\)。在 \(P\) 的自由 FK 图，事件 \(z\leftrightarrow w\) 与 \(w\leftrightarrow y\) 正关联，所以 \(G(z,y)\ge G(z,w)G(w,y)\)。因此 \(f\ge G_{TT}a\) 逐项成立，在 (1) 中用 \(T\times T\) 的和、以 \(a\) 代 \(m_T\) 仍得下界，尤其有 \(R^2\ge\sum_w a_w^2t_w^2\)。每个 \(y\) 的总分配份额受一限制。不同目标可以通过同一条实路，路径长度可以任意。以上给出了用下方图分别估算停时投影的办法。

## 直接星、单个投影及真实回接的区别

将 \(P\) 中所有余边暂关，条件回收质量已有下界 \(m_0+\sum_z m_z t_z\)。若 \(P\) 是 \(n\) 个孤立、等质量的顶点，各有同强度入射 \(t\)，则 (2) 取等号，增加的投影为 \(tm\sqrt n\)，真实回接增加 \(tmn\)。这个模型在任意 \(n\) 都是普通零场 FK 星。因此仅有对真实回接均值的下估，无法给单个投影一个与几何无关的相同比例。对非负质量可把 \(m=\sum_\alpha m^{(\alpha)}\) 分开，对每份分别用上一轮式 (3) 后取和。因为实际回接对质量线性，这仍是同一枚根能收到的质量下界。在星例中分到各点即得真实值。归档中把两项另行计算。[实际停时质量的比较](../probe/frontier-stopped-result.md)

## 在同一停时直接估长路的正场响应

有一条容许不同出口分别付费的两点下界。它估计的对象是完整回接 \(E[Z\mid\mathcal A]-m_0\)。保留 \(P\) 的全部热边，所有出口取目标场 \(j'\)。由原被动边际对弱场边际的随机支配，完整回接至少为 \(\langle S\rangle_{P,j'}\)，其中 \(S=\sum_y m_y\sigma_y\)。对任意薄化后的 \(0\le t'_z\le t_z\)，有
\[
 \langle S\rangle_{P,j'}\ge
    \exp\!\left(-\sum_{u<v} t'_ut'_vG(u,v)\right)\sum_z t'_z f_z.      \tag{3}
\]
证明是先将场减到 \(\operatorname{atanh}t'_z\)，在普通零场中展开 \(\prod_z(1+t'_z\sigma_z)\)。带 \(S\) 分子各项非负，单源项恰为最后的和。分母仅有偶项。用零场 Ising 的 Wick 上盖将每项展开为不同源站的匹配，再把所有匹配之和放大到右侧指数的倒数。每个出口只出现一次。分散而互不作用的出口没有相互抵扣。[已有单层匹配估计](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/magnetic-boundary-current.md)

较强的局部估计可使远处一对相邻出口免付它们的短距两点全价。任定出口次序、\(0<\lambda\le1\)，允许只给其中一部分付费。以 \(\lambda t_z\) 为新增的实际场强，余下场先取零。略去 \(f_z=0\) 的项，置
\[
 \begin{split}
 L_z={}&\sum_{u<z} t_u^2\,\frac{f_u}{f_z}G(z,u)\\
 &+2\sum_{u<v<z}t_ut_v
      \min\left\{G(u,v),\frac{f_u}{f_z}G(z,v),\frac{f_v}{f_z}G(z,u)\right\}.
 \end{split}
\]
则对同一份停时报告有
\[
 \boxed{\quad E[Z\mid\mathcal A]\ \ge\
       m_0+c\lambda\sum_z t_z f_z \exp(-\lambda^2L_z),\qquad
       c=\tfrac12\tanh 1.\quad}                                        \tag{4}
\]
只用先前已经加上的出口给本次出口收费。即使 \(u,v\) 挨着，在二者远离 \(z\) 时仍可取包含长腿的上盖。

为证，设前场为 \(h\ge0\)。增加站 \(z\) 的场 \(k\)，可用 \(e^{k\sigma_z}=\cosh k(1+\sigma_z\tanh k)\) 得到 \(S\) 的增量
\[
       \frac{\tanh k}{1+\tanh k\,\langle\sigma_z\rangle_h}
                    \operatorname{Cov}_h(S,\sigma_z).
\]
对 \(k=\lambda t_z\le1\) 前因子至少为 \(c\lambda t_z\)。用概率 \(m_yG(z,y)/f_z\) 取原余站 \(y\)，再抽一份 \(zy\) 源电流和独立真空电流，令 \(K\) 为两色并图中含端点的整簇。将 \(D_K(u,v)=G_P(u,v)-G_{P-K}(u,v)\)，删点坐标置零。真实磁场的换源恒等式及非负场的配分比较给
\[
  \operatorname{Cov}_h(S,\sigma_z)
       =f_z E e^{-2W_h(K)}
       \ge f_z\exp\left[-\sum_{u,v}h_uh_v E D_K(u,v)\right],
\]
其中 \(W_h(K)=\log E_{P,0}e^{h\cdot\sigma}-\log E_{P-K,0}e^{h\cdot\sigma}\)。用到了 \(2W_h(K)\le\sum_{u,v}h_uh_v D_K(u,v)\) 以及 Jensen。[磁场中的源分量与删域磁功，式 (2a)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/field-current-sampling.md)

删去完整 \(zy\) 磁根的恒等式给 \(f_z E D_K(u,v)=-\kappa_4(\sigma_z,S,\sigma_u,\sigma_v)/2\)。把四个槽作三种配对，每种换源概率至多一，故对 \(u\ne v\) 得上述三项的最小值。对 \(u=v\)，同点自旋平方为一，右端精确等于 \(f_uG(z,u)\)。各次增量求和、恢复其它更强原臂，得 (4)。该证明用的是已知收缩后的普通铁磁图，适用于随机选择的根和出口。[完整原根的删域恒等式](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/magnetic-component-deletion.md)
