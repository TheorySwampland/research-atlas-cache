# 实预解的归一速度与两个负方向

ising-03，Lacia。2026-12-12 UTC。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。固定单位轴距二点为一的实际磁切线 $X$，全页用其**同一内菱形增广网**。取 t16w [单磁质量及支撑 (1)–(2)](../20261211-conformal-locality/light/scalar.md)、02 [全空间范数 (1)–(3)](../20261211-ising-c4-02-entropy/front/variance.md)、[回归积分 (1)](../20261211-ising-c4-02-entropy/front/balance.md)、[端点平衡 (6)–(7)](../20261211-ising-c4-02-entropy/balance/return.md)及其候选上游。使用真面解释时另取 05 [实窗 (1)](../20261211-ising-c4-05/energy/resolvent.md)及[真面原点 (1)–(2)](../20261211-ising-c4-05/energy/origin.md)。原格没有要求纯幂归一。

## 只测虚质量参数一处

记 $H=M^2$ 为内部质量平方，$\kappa=\Lambda^2$ 为真实长度平方，$J:L^2(d\rho_X)\to\mathscr K$ 为单磁嵌入。写 $q=s^2>0$，
$$
 \begin{gathered}
    G_q=H+q,\qquad F_j(q)=\int (m^2+q)^{-j}d\rho_X(m),\qquad
    d_j=j(1-qF_{j+1}/F_j),\\
    \Phi=J1,\quad w_q=G_q^{-1}\Phi,\quad
    u_s=\frac{w_{s^2}}{\sqrt{F_2(s^2)}},\qquad
    v_q=G_q^{-1}w_q-\frac{F_3(q)}{F_2(q)}w_q .
 \end{gathered}
$$
$\Phi$ 只作为负图泛函。整数 $j\ge1$ 的 $F_j$ 均有限且严格正。以下三条每条都足以推出完整 Comparator C，均只在**每一枚实际切线的 $s=1$** 要求。
$$
 \boxed{\begin{aligned}
       \|\Lambda u_s\|^2&\ge 2\|\partial_s u_s\|^2 ,\\
       \|\Lambda w_q\|^2&\ge 8q\big(F_4(q)-F_3(q)^2/F_2(q)\big),\\
       \|\Lambda w_q\|^2&\ge 8q\|v_q\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
三式等价。若 C 失败，则在 02 选出的非固定回归测度的一份正测度集合上，(1) 的每个不等号都严格反向。

在 05 的真面表示中，第一行左侧是固定原点高频磁窗的真面梯度平方归一为概率后所见的位置二阶矩极限。右侧是该梯度单位向量对 $s$ 的速度平方的两倍。确实由所引原点稿 (1)，包络在二维 $L^2$ 中取范数一，各 $W(p)$ 等距，故在每个有限频率尺度，归一化的 $s$ 导数范数都等于 $\|\partial_s u_s\|$。对左边取原点稿的二阶矩极限。这个读法无需对极限概率测度求导。

## 回归所消去的一份全导数

直接求导，
$$
      v_q\perp w_q,\quad
      \partial_s u_s=-2s\,v_q/\sqrt{F_2(q)},\quad
      \|v_q\|^2=F_4(q)-F_3(q)^2/F_2(q).
$$
02 范数稿的 $\delta,e$ 分别为 $d_3$ 和
$e=d_3/3-\|\Lambda w_q\|^2/(4F_3)$。写 $\partial=q\,d/dq$，则
$$
 \boxed{\quad
   \frac{\|\Lambda w_q\|^2-8q\|v_q\|^2}{4F_3(q)}
     = d_3-d_2-e
     = \partial\log\frac{qF_3}{F_2}-e .
       \quad}                                                       \tag{2}
$$
这与 05 实窗稿 (2) 相差归一化的全导数。$q=1$ 时 $\log(qF_3/F_2)$ 是切线紧集上的有界连续函数，因固定分母矩的尾部由质量上盖一致控制，有限质量段用二点 Laplace 唯一性和紧性。换长度单位 $\ell$ 时，$qF_3/F_2$ 恰将 $q$ 换成 $q/\ell^2$。所以 $\partial$ 在 $q=1$ 是流导数的 $-1/2$。

反设 C 失败，取 02 回归积分所给的非零不变 Radon 测度 $\mathfrak m$。在 $q=1$ 有 $e\in L^1(\mathfrak m)$ 且 $\int e\,d\mathfrak m>0$。如 (1) 几乎处处成立，$\partial\log(qF_3/F_2)\ge e$，故该导数负部可积。02 的单侧端点平衡使它可积且积分为零，矛盾。这里不需要 $\mathfrak m$ 的总量有限，也没有将 $F_3$ 移出对切线的积分。

## 两个方向的惯性

令 $G=G_q$，$\eta=G^{-1/2}\Phi,\ \xi=G^{-3/2}\Phi$。考虑二次型
$$
             k(z)=\tfrac14\|\Lambda G^{1/2}z\|^2+
                            2\|M G^{-1/2}z\|^2 .
$$
先在 $z\in G^{-1/2}\operatorname{Dom}\Lambda$ 定义，以下用 $\Lambda G^{1/2}$ 的闭包。可闭性及对奇部的核验见[逆平方稿](rellich.md#闭算子)。$\Lambda G^{1/2}\eta=0$ 按闭包读，$\Lambda G^{1/2}\xi=\Lambda w_q$。因此 $k(z)-2\|z\|^2$ 在 $(\eta,\xi)$ 上的矩阵为
$$
 \boxed{\quad
       \begin{pmatrix}
         -2q F_2 & -2q F_3\\
         -2q F_3 & \|\Lambda w_q\|^2/4-2qF_4
       \end{pmatrix}.
    \quad}                                                         \tag{3}
$$
两列线性无关，因单一质量不能满足双向滑动幂。第一项严格负，Schur 补为 (2) 的分子除以四。故 (1) 失败等价于 (3) **负定**。只要能排除这两枚特定试探向量同时张成负定平面，便已足够，不要求整个扇区的负惯性至多一。

用 $K$ 记 $k$ 的非负自伴实现。因首个平方在 $\eta$ 上为零，
$$
      K\eta=2\eta-2q\xi,\qquad
      \langle \eta,(K-d_2)(K-2)\eta\rangle=0 .                     \tag{4}
$$
后式用 $\langle\eta,\xi\rangle=F_2$、$\|\xi\|^2=F_3$ 直接展开，按谱二次矩读。设 (1) 失败，取 $\eta$ 在 $K$ 上的谱测度 $\sigma$。则
$$
       \int(\lambda-d_2)(\lambda-2)^2d\sigma(\lambda)
                     =4q^2 F_3 (d_3-e-d_2)<0 .
$$
这里三阶绝对可积来自 $\xi$ 属于型域。故 $\sigma([0,d_2))>0$，即使只看这一个向量也能检出低端。又 $0<d_2<2$，按 (4) 必有 $\sigma((d_2,2))>0$。若 $K$ 本身有零核向量，由 $k$ 的两个平方知它必在 $\ker M$，因而与 $\eta$ 正交。可将第一段收紧至 $(0,d_2)$。

**状态。** 这是速度比较与两个低谱区间的必要条件。逆平方估计和点源重数仍未解决。没有用真实长度生成元与内部质量的交换性。
