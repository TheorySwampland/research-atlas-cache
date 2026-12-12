# 删去精确两位置后的邻域下界

在[两团方差 (1)](capture.md)及[低阶点数消去 (1)–(5)](compact.md)的候选输入下，逐枚实际切线使用。固定非空有界开段 $L\Subset(0,\infty), U\Subset(0,1)$。$m_*(h)$ 与 $m(h)=\sqrt{hK_X(h)}$ 同方差稿。记
$$
                      R(h)=m(h)^4 m_*(h).
$$
$R$ 不是磁质量截断。与[两位置管下界 (1)](../midpoint/tube.md#判据)不同，$m_*$ 仅计算超过两个位置的谱，精确的两位置即使带正质量也全部删去。

## 结论

若该切线的线段内部缺陷不恒为零，则存在 $c>0$ 和 $h_0>0$，对所有 $0<h<h_0$，
$$
 \boxed{\quad
       c\ \le\ m(h)\sum_{j=0}^\infty
                      m(2^{-j}h)\sqrt{m_*(2^{-j}h)} .
 \quad}                                                             \tag{1}
$$
特别
$$
 \boxed{\qquad
       \limsup_{h\downarrow0} R(h)>0,\qquad
       \limsup_{h\downarrow0}R(h)<\infty\
          \Longrightarrow\ \liminf_{h\downarrow0}R(h)>0 .
 \qquad}                                                            \tag{2}
$$
若每条实际切线各有一对 $L,U$，使 $m_*(h)=o((hK_X(h))^{-2})$，则由[线段选择](../light/selection.md)得完整 Comparator C。特别 $m_*(h)=o(h^{4\beta-2})$ 便够，$O(h)$ 亦可。这对精确两位置的谱没有另设上盖。若上极限无穷，本页没有给任意一列上的临界下界。

## 相邻两带

将[方差稿 (1)](capture.md#一组固定的测试)的 $P_{2^{-j}h}\psi$ 记为 $v_j$，普通范数的极限记为 $v_\infty$。由[横窗紧性稿 (5)](compact.md#按真实磁幂计的临界域)，以输入 $b$ 的固定双端为常数，有
$$
       \|v_j-v_{j+1}\|_{\mathcal B}
             \le C m(2^{-j}h)\sqrt{m_*(2^{-j}h)} .
$$
若 (1) 中的和为无穷则已成立。若有限，$v_j$ 在 $\mathcal B$ 中收敛，极限就是 $v_\infty$，因为 $\mathcal B$ 连续嵌在普通空间中。这个极限只见至多两个位置。由[低阶消去 (2)](compact.md#低阶输入)在 $\mathcal B$ 的版本，$T v_\infty$ 在正纵频上为零。因此用方差稿 (1) 及 $T$ 的图上盖，
$$
     c_0\le |\langle \xi_h,T v_0\rangle|
          \le C m(h)\sum_{j\ge0}\|v_j-v_{j+1}\|_{\mathcal B}.
$$
即得 (1)。这里每一份 $v_j$ 仍只含同一份应力质量窗。若只凭普通范数收敛即去掉精确两位置，不能保证 $T v_\infty$ 有定义，故需要上述可和性或允许右端为无穷。

## 保留真实磁幂

令 $r_j=m(2^{-j}h)/m(h)$。对任意 $j\ge k$ 有
$$
   c_1 2^{(j-k)(\alpha-1/2)}
       \le r_j/r_k\le C_1 2^{(j-k)(\beta-1/2)} .
$$
若 $A_h=\sup_{0<t\le h}R(t)<\infty$，则由 $m_*$ 的单调性，(1) 右侧至多
$$
                  \sum_{j\ge0}\min\{r_j\sqrt{R(h)},
                                             r_j^{-1}\sqrt{A_h}\}.
$$
若 $R(h)=0$，整和为零，已矛盾。否则在首次 $r_j\ge(A_h/R(h))^{1/4}$ 处分开，两边按滑动下幂作几何求和，得到
$$
                             c\le C(A_h R(h))^{1/4}.
$$
这给 (2) 两项，亦证明只在一列上试验时需要注意更小尺度的增长。第一式的推论也可直接用 $A_h$ 的平方根及 $\sum r_j^{-1}\le C$。
