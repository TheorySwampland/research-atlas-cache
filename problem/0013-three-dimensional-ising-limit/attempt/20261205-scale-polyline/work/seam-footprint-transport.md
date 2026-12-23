# 深窗的大真空分量怎样进入接面磁损律

取带一张原格接面的镜像自由盒，半盒为 \(J\)，接面端口集为 \(F\)。令 \(P_{\mathbf s}\) 为接面各键有实际强度 \(\mathbf s=(s_z)\) 的父盒，\(P=P_{\boldsymbol\beta}\)。用半盒原单位读取四个窗的镜像和 \(X\)，令 \(v_{\mathbf s}=G_{P_{\mathbf s}}(X,X)\)，\(A=v_{\boldsymbol\beta}-v_0\asymp1\)。半盒普通双真空分量 \(C\) 对应删图 \(P_{\mathbf s}^{-C}\)，删去 \(C\) 及其镜像，删站窗权置零。写 \(x_{\mathbf s}(C)=v_{\mathbf s}-G_{P_{\mathbf s}^{-C}}(X,X)\ge0\)。所问的概率律 \(Q\) 在实际的接面清除强度上再乘 \(x_{\mathbf s}(C)/A\)。[磁损律的定义及四阶下界](seam-sign-temperature.md)

## 对普通半盒的每枚真分量计算实际价格

以归一零场配分和写
\[
 \Phi_C(\mathbf s)=
 \log\frac{Z(P_{\mathbf s})/Z(P_{\mathbf0})}
               {Z(P_{\mathbf s}^{-C})/Z(P_{\mathbf0}^{-C})},\qquad
 B_C(\mathbf s)=\sum_{z\in F\cap C}s_z .
\]
对每条预选的逐坐标非减强度路，任何非负的报告函数 \(f\) 满足精确式
\[
 A E_Q f=E^{00}_J\sum_{C}\int
        f(\mathbf s,C)x_{\mathbf s}(C)
                       e^{-B_C(\mathbf s)-\Phi_C(\mathbf s)}\,dB_C .
                                                                    \tag{1}
\]
右侧的分量来自**原半盒**两份独立无源电流。冻结所选完整根的内部整数和零出边，补图中的成对真空仍自由。整张分划的 \(\prod_D\cosh B_D\) 之中，其它分量的倾斜配分比为 \(e^{-\Phi_C}\)，本分量的 \(\cosh B_C\) 与真实删除率 \(2\,dB_C/(1+e^{2B_C})\) 相乘正好为 \(e^{-B_C}dB_C\)。\(\Phi_C\ge0\) 也可由 GKS 对逐键的两份配分对数微分得到。即使热分划强烈偏爱大表面足迹，一枚给定普通簇在还没乘磁损时的全程强度也至多 \(1-e^{-B_C(\boldsymbol\beta)}\)。原半盒中不碰面的分量不进入此律。

定向开启一段 \(s_z=t w_z\)，\(0\le w_z\le1,\ 0\le t\le t_0\le\beta_c\)，其余原键可在后段补完。定义
\[
 n_w(C)=\sum_{z\in C\cap F}w_z,\qquad
 R_w(C)=\sum_{z\in F}w_z
      \sum_{y\in C\cup\theta C}G_P(z,y)G_P(y,\theta z).
\]
有 \(0\le\Phi_C(t\mathbf w)\le t R_w(C)\)。事实上对 \(s_z\) 作偏导即给父盒关于两站 \(z,\theta z\) 的二点删域损失。用全图有源、删图真空的共有边试验，失败时全图的有源骨架必访问删集。对所访站加独立真空作一访，再由增键单调性将各磁腿上盖于完整 \(P\)。于是这段路径上，给定普通 \(C\) 的积分删除强度至少为
\[
 \int_0^{t_0}e^{-B_C-\Phi_C}\,dB_C
 \ge \frac{n_w(C)}{n_w(C)+R_w(C)}
                 [1-e^{-t_0(n_w(C)+R_w(C))}] .                     \tag{2}
\]
零足迹时取零。它说明其余接面造成的配分变化按原磁腿平方来付；当 \(R_w/n_w\) 大时，保住的这段原强度按其倒数收费。可将 \(w\) 取为分片条带的密度，或只为下一层保留的面端给正强度。在非零起点续一段时，原来已有的 \(e^{-B_C-\Phi_C}\) 须同时带入。

若另有原半盒删根磁损 \(x_{\mathbf0}(C)\) 的下盖，也可以在同一式中保住它。写 \(M_w=2\sum_z w_z G_P(X,z)G_P(X,\theta z)\)。Lebowitz 给沿这一段的删图磁方差增量至多 \(tM_w\)，父图磁方差则非减。因此
\[
 A Q(C\in\mathcal B)\ \ge\
 c E^{00}_J\sum_{C\in\mathcal B} x_{\mathbf0}(C)n_w(C)
       \min\!\left\{t_0,\frac1{n_w(C)+R_w(C)},
                            \frac{x_{\mathbf0}(C)}{2M_w}\right\}.     \tag{3}
\]
零质量项略去。这个有限图比较允许直接检验同一批碰面候选在深度、已有磁损、面端位置三个方面是否合格。若只开一枚原端口 \(z\)，还可直接核算：唯一碰该端的根 \(C_z\) 的热分划不变，因其 \(\cosh t\) 是与报告无关的数；\(x_t(C_z)=x_0(C_z)+(\tanh t)G_J(Y,z)^2\)，其中 \(X=(Y_1+Y_2)/\sqrt2\)。这是有限体积的精确双副本加单键式。

还可使局部的配分价格在零强度处从平方开始。定义自由半面的实际行和与全父图的平方磁势
\[
 k_w=\sup_{z\in F}\sum_{b\in F}w_b G_J(z,b),\qquad
 \overline R_w(C)=\sum_{z\in F,y\in C}w_z G_P(z,y)^2 .
\]
对位于第一半盒的 \(y\)，跨接面的 Simon–Lieb 估计给
\[
 G_{P_{t\mathbf w}}(\theta z,y)\le
 t\sum_{b\in F}w_b G_J(z,b)G_P(b,y).
\]
在 (2) 证明的两根磁腿中用此界，镜像只给因子二。再给 \(G_P(z,y)G_P(b,y)\) 用两者平方的平均，由 \(z,b\) 对称得到
\[
                 \Phi_C(t\mathbf w)\le t^2 k_w\overline R_w(C).      \tag{3a}
\]
这允许在 (3) 中将 \(1/(n_w+R_w)\) 改为与 \(1/(n_w+\sqrt{k_w\overline R_w})\) 两者取大。若同面易感率有限，统一接面亦有 \(k_w\le C\)，于是后文的 \(L^{-1/2-o(1)}\) 单簇积分强度可改为 \(L^{-1/4-o(1)}\)，相应的深窗 \(Q\) 下盖为 \(L^{-11/4-o(1)}\)。这项改善有额外的半空间假设。面上选稀疏条带也可能降低 \(k_w\)，但 \(n_w(C)\) 必须在同一份报告上重新计算。另一方面，任何一组逐端口开启的条带，该段对 \(A Q\) 的全部贡献至多 \(C h_L\sum_z\Delta s_z\)，这是对 \(v_{\mathbf s}\) 在各键用 Lebowitz 的原窗磁腿上盖。只试 \(O(L)\) 个端口的阶段因此不能单独提供固定份额的第一次磁损。[自由面磁腿与有限表面易感率的条件](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/sparse-surface-seed.md)

## 在真实磁损律中获得一份有深窗体量的报告

以下给 \(3/2\) 自由盒好尺度上的一个无条件幂次下界。深窗 \(W\) 取在其中一枚原半窗的正平台内，且与接面相隔宏观距离。可预选窗口形状和相对位置，宿主的固定边长比取足够大。在一列相互可比的物理尺度 \(L\) 上有
\[
               Q(|C\cap W|\ge a\chi_L)\ \ge\ L^{-3-o(1)}.           \tag{4}
\]
这里 \(a>0\) 固定。允许几何中用固定倍数调整旧二幂尺度后取子列。式 (4) 用统一开启的接面。它不能推出逆对数概率或非高斯子列。

先在旧尺度 \(R\) 的全格普通双真空内选两枚不交小立方 \(W_1,W_2\)，第二枚位于第一枚的正 \(x\) 方向，间距 \(cR\)，各边长是 \(R\) 的充分小固定比例。旧的两窗足迹定理在原分划中给正常数概率出现一枚在两窗都含 \(a_0\chi_R\) 站的分量。可以另外要求这枚分量整个留在固定的大 \(Q_{KR}\) 中：对所有在第一窗有 \(a_0\chi_R\) 站且伸出该盒的分量，用第一窗锚计数，其期望个数至多 \(C R^3 q(c KR)/(a_0\chi_R)\le C'/(a_0 K)\)。这里用了普通双真空根抵远面的反射界及滑动红外的固定倍径比较，故取固定大 \(K\) 即可。[普通分量的双窗体量，式 (2)–(4)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/vacuum-erasure-separated-window.md#在两窗中都留有大足迹的原簇确会存活) · [坐标面逃逸上盖](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/ordinary-mass-magnetic-damage.md#大根有一批可单独减弱的真正出边)

这些普通报告还可要求每张 \(x=\text{常数}\) 的格片至多含 \(R^{1/2+o(1)}\) 枚该簇的站。对 \(Q_{KR}\) 中任意锚 \(z\) 及任一这样的有限片 \(F'\)，把普通 \(C_z\) 看作带 \(zz\) 标记的源加真空。原逐标访问链给出每个固定 \(m\) 的上盖
\[
 E|C_z\cap F'|^m
 \le C_m\|G_\infty(z,\cdot)|_{F'}\|_2^2
                        \|G_\infty|_{F'\times F'}\|_{2\to2}^{m-1}
 \le C_m R^{(m-1)/2+o(1)} .
\]
头尾的片上平方和一致有界，因为 \(p_*>1\)；片内的单腿行和至多 \(R^{1/2+o(1)}\)，来自 \(p_*=3/2\) 的轴向上盖。对任意固定 \(\epsilon>0\) 选 \(m\) 充分大，再对 \(O_K(R^4)\) 个锚片作并界，违反 \(R^{1/2+\epsilon}\) 的概率趋零。可最后作慢对角。此处的切片上盖是对普通初图积分，**先**与大簇事件合取，再选择接面。[逐固定标记的真实访问链，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/conditional-arc-scale.md#每组带固定标签的访问)

对该批候选按其最高 \(x\) 坐标 \(t\) 分组。有 \(O_K(R)\) 个可能，故可选确定层 \(t\)，使这一层候选的期望数至少 \(c/R\)。以 \(x=t\) 作半盒最外层，取其下方覆盖候选范围的自由长方盒 \(J_t\)。同一完整根在这个半盒中仍是合法报告，并且按原 \(00\) 取样的**未偏置质量只增**。确实，内部的两色整数不变，所有跨出该簇的边本来为零；在给定簇 \(C\) 后，无源外配分比 \(Z_{J_t-C}/Z_{J_t}\) 至少为原大图的同一配分比。对恢复外部原键插值，GKS 给所需方向；两色分别适用。先在足够大的自由宿主比较，再耗尽即可。这样取得的是在 \(J_t\) 中确实碰到原接面的分量。

平移后将接面固定在零。第一窗中心到该面的距离 \(\Delta\) 介于 \(cR\) 与 \(C_KR\) 之间。若要求四个物理窗相对于接面有预先指定的比例，可将新物理尺度 \(L\) 取 \(\Delta\) 除以该正平台中心的指定深度比，且作格点取整。横向平移将第一窗放入该平台；最初的第一窗边长可取得足够小。母盒可预选充分大的边长比以容纳候选全部站。镜窗及同一侧的另一枚分离磁窗按原几何放置。\(L\asymp R\)，因此 \(\chi_L\asymp\chi_R,\ h_L\asymp h_R\)，固定倍数的自由盒磁腿及磁损单位保持可比；可提取无界子列。这里没有声称每一个平移截面都有 \(c/R\) 的候选强度。

末步将磁损放回 (1)。任一上述候选均有 \(1\le n_F(C)\le L^{1/2+o(1)}\)。距接面 \(k\) 层的一个站对 \(R_{\boldsymbol 1}\) 的贡献至多 \(C_\epsilon(1+k)^{-1+2\epsilon}\)：在面上按距离求和 \(G_\infty^2\)，两像邻站的距离相差至多一。用每片的站数上盖合计整个有界盒，得 \(R_{\boldsymbol 1}(C)\le L^{1/2+o(1)}\)。因此 (2) 给这枚候选至少 \(L^{-1/2-o(1)}\) 的真实积分强度。并且对整段任意 \(s\)，从 \(X\) 中直接删掉落在 \(C\cap W_1\) 的端点，就已经损失至少 \(c|C\cap W_1|/L^3\ge c h_L\)：在正平台上原单位站权至少 \(c/(L^3\sqrt h_L)\)，到该窗的实际 \(P_s\) 磁腿至少 \(c\sqrt h_L\)，由半盒自由内腿及加键单调性得到。其余删图效应非负。候选总强度 \(c/L\)、局部重权、原窗磁损三者相乘，由 (1) 得 (4)。

这份下盖中的磁损只收了落到窗内的实际端点，深窗体量及触面属于同一份原报告。若要把结果提升到逆对数或固定概率，须改善这份候选触面的供应，或在保持端点和接面剂量的条件下保住大得多的 \(x_{\mathbf s}\)。对完整无限格的正对数两点分支，已有普通大簇对两枚完整远窗造成逆对数幂损失的定理，但它的锚在体内，且热响应在全格测量。该结论没有给上面最高层截断后的实际自由半盒收费。[普通大根的远窗磁损](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/ordinary-mass-magnetic-damage.md)
