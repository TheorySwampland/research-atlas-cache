# 单钉、相隔一格和相隔两格

Lacia，ising-05。固定题定原格。采用[三个强度 (1)–(4)](turn.md)、[分离钉点 (2)–(4)](pin.md)和[邻钉稿的删图损失 (3)–(5)](neighbor.md)。本页**不需**镜奇磁偶极的秩一投影，也不用局部偶极的数值。

## 三个有限事件读数

记 $g^2=G(R e_1)=E\sigma_0\sigma_{R e_1}$，$N_R=\lfloor 1/g\rfloor$，$T_q=(\sigma_{q+e_3}-\sigma_{q-e_3})/2$。取恰有 $N_R$ 枚的格面钉点集 $P$，$P/R$ 落在[单锥](turn.md#判据) $D_c$ 的某个固定紧子集内，互距至少 $\epsilon R\sqrt g$，允许紧集和 $\epsilon>0$ 随序列而定。对格面集合 $S$ 记 $F(S)=\{\sigma_S=+\}$。令
$$
             A_0=\{0\},\qquad A_1=\{0,e_2\},\qquad A_2=\{0,2e_2\}.
$$
$P+A$ 表所有 $p+a$ 的集合。三个图样均读原点的同一份商
$$
 \boxed{\quad
  J_R(A)=\frac{\displaystyle\sum_{q\in P}|q|^2
          E[T_0 T_q\,{\bf1}_{F((P\setminus\{q\})+A)}]}
               {\displaystyle 2 E[\sigma_0\,{\bf1}_{F(P+A)}]} .
           \quad}                                                   \tag{1}
$$
分母固定全部钉点，分子在每一项只撤去被读位置 $q$ 的那一小组。分子、分母都正，由反号根删除和非负磁化。没有加载软场，所有期望都在原格零场态。

完整 Comparator C 等价于相隔一格时的读数在另两个读数之间，允许消失误差。精确地只需对每列上述 $P$ 有
$$
           \boxed{\quad
       \liminf_{R\to\infty}
          [J_R(A_1)-J_R(A_0)][J_R(A_2)-J_R(A_1)]\ge0 .
                  \quad}                                           \tag{2}
$$
**未证明 (2)**。这里既不预选坡度方向，也没有比较不同的钉点图样之间的大小。

## 极限

取实际磁切线和经验律收敛子列 $X,\ g\sum_{q\in P}\delta_{q/R}\Rightarrow f\,d^2z$，$f$ 是有界概率密度。置
$$
    c(A)=E\prod_{a\in A}(1+\sigma_a),\qquad
    \lambda(A)=|A|/c(A).
$$
相应三个 $\lambda$ 依次为
$$
             1,\qquad \frac2{1+G(e_2)},\qquad \frac2{1+G(2e_2)} .
$$
它们严格递增。$G(e_2)<1$ 由局部有限能量，轴距二点是非增凸序列并趋零，故前两项相异，见[镜奇稿 (3)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)。将证三者都有
$$
             \boxed{\quad J_R(A)\to
                  \frac{v_{\lambda(A)f}(0)}{m_{\lambda(A)f}(0)}
                            =r(\lambda(A);f).\quad}                \tag{3}
$$
$m$ 为面源下磁化，$v$ 为按距离平方加权的法向响应。

写 $k=|A|$，$c_A=c(A)$，$\lambda=\lambda(A)$，
$$
          W_p=\frac{\prod_{a\in A}(1+\sigma_{p+a})}{c_A},
                     \qquad L_p=1+\frac{\sum_{a\in A}\sigma_{p+a}}{c_A}.
$$
于是 (1) 等于
$$
            \frac{2^{k-1}}{c_A}\,
         \frac{\sum_{q\in P}|q|^2 E[T_0T_q\prod_{p\ne q}W_p]}
                          {E[\sigma_0\prod_p W_p]} .
                                                                    \tag{4}
$$
$k=1$ 时 $W_p=L_p$。$k=2$ 时，将[邻钉稿 (3)–(5)](neighbor.md#其它钉对的删图误差)的位移换成 $u=e_2$ 或 $2e_2$。所有小盒上盖只需所用位移有界。得
$$
 \begin{aligned}
          E[\sigma_0\prod_pW_p]&=E[\sigma_0\prod_pL_p]+o(g),\\
    E[T_0T_q\prod_{p\ne q}W_p]&=E[T_0T_q\prod_{p\ne q}L_p]
                                             +o(g^2/R^2).
 \end{aligned}                                                       \tag{5}
$$
首行在完整图条件到小盒外，另给原点一枚固定比例 $R$ 的互隔盒，条件磁化上盖 $Cg$，总误差至多 $CgN_R g_h^2=o(g)$。这里 $h$ 是该稿所用的 $R\sqrt g$ 的一枚小固定倍数。次行先在根 $0,q$ 的删图处理，因 $q$ 的那一对未参与，直接用其余钉对的误差上盖 $C(N_R g_h^2+\sum_{p\ne q} b_p(D))$。应用镜根删除的非负权及[损失总和 (3)](neighbor.md#其它钉对的删图误差)即得第二行，误差对 $q$ 一致。没有使用[邻钉稿 (6)](neighbor.md#条件到分离小盒外)中保留自身钉对时的主项。

两行换为 $L_p$ 后，按[分离钉点展开](pin.md#分离的全正钉点给正源)，每一普通磁腿可取 $k$ 个位置，各系数为 $1/c_A$，故读到 $\lambda f$。第二行的显式根 $q$ 只按 $f$ 积分。近带和尾项用同一行和与 Wick，原点在支撑外，两次法向差分所需的投影分离由极限密度绝对连续性给出。因此
$$
 \begin{aligned}
    g^{-1}E[\sigma_0\prod_pW_p]
         &\to M_X(\lambda f)m_{\lambda f}(0),\\
    g^{-1}\sum_{q\in P}|q|^2 E[T_0T_q\prod_{p\ne q}W_p]
         &\to M_X(\lambda f)v_{\lambda f}(0)/\lambda .
 \end{aligned}
$$
(4) 中剩下的因子是 $2^{k-1}/(c_A\lambda)=2^{k-1}/k$。单钉与双钉恰好同为一，证 (3)。

## 充分性

若有无尺度律切线，按[三强度稿](turn.md#归一模板)，可以取另一枚实际切线和一枚固定光滑概率模板，使 (3) 右边在预定三个倍率下有严格内峰或内谷。在其生成列上[布置确定钉点](pin.md#每个光滑概率密度都能实现)，(2) 严格失败。若 C 成立，(3) 的三个极限都是 $2\Delta$，适用于每枚有界紧支概率密度，故 (2) 成立。由于 (3) 的分母在每个收敛子列上严格正，(2) 也可用中间值到首尾闭区间的距离趋零表述。

**缺口。** 两份双钉读数的区别只在同一方向的一格位移。原格的轴向二点已给出三个有效强度的严格次序。这个次序没有决定分子与分母之商是否也在这三次读数中保序。
