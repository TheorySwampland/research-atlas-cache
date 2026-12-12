# 不含谱截断的二次超荷形式界

这里将[固定正幂](power.md) 中的 $q^{5/4}$ 提高至 $q^2$，并得到整个算符域上的齐次界。证明以[一阶切片的精细版本](linear.md)、[截断的二阶图估计](jet.md)、[全正谱 Hardy 及旋量型 Rellich 估计](singlet.md) 为输入。特别地，不对乘子取绝对值。

## 结论

有绝对常数 $C$ 使得对原物理算符域的任意 $u,v$ 有
\[
 \boxed{\quad
 |\mathfrak m_\alpha[u,v]|\le
  A_N(\|h_N u\|\|v\|+\|u\|\|h_N v\|),\qquad
 A_N=(C N)^{C N}.
 \quad} \tag{1}
\]
因此在 $\Pi_q=\mathbf1_{[0,q^2]}(h_N)$ 上，其中 $q>0$，
\[
 \|\Pi_q\mathfrak m_\alpha\Pi_q\|\le 2A_N q^2,\qquad
 \|\Pi_q\mathfrak c_N\Pi_q\|\le 2A_N q^3 .
 \tag{2}
\]
对固定秩，(2) 是一个随超荷能量线性变小的相对上界。与[弱维里式](shear.md#本征空间上的弱维里式) 比较，任一正点能量 $E$ 都有 $E\ge(6 A_N)^{-2}$。随秩的阶仍为 $\exp(-C N\log N)$。本节还未得到质量窗排除。

## 局部递推

设每个 $m<N$ 已得 (1)，系数至多为 $A$，其中 $A\ge1$。秩一的二次项为零。真分拆上各块算符域包含总算符域，按旁观因子展开并用 Cauchy 不等式，得
\[
 |\mathfrak m_\alpha^s[z,z']|
 \le A\sum_j\left(\|h_j z\|\|z'\|+\|z\|\|h_j z'\|\right)
 \le \sqrt N A\left(\|h_s z\|\|z'\|+\|z\|\|h_s z'\|\right).
\]
这里明确地使用 $\sum_j h_j^2\le h_s^2$，由联合谱非负性成立。旁观宇称只改变基的酉识别。

对[有序胞](cell.md#结论) 内任意两列，用[精细转移 (2)](linear.md#结论) 比较原始及真分拆形式，$G$ 为该处带有输出投影的映射。$G$ 是压缩，且
\[
 \|h_s G u\|\le P_N(\|h_N u\|
       +R^{-1}\|h_N^{1/2}u\|+R^{-2}\|u\|).
\]
下文 $P_N=C N^C$ 是可增大的绝对多项式，和 $A$ 无关。因此
\[
 |\mathfrak m_\alpha[u,v]|
  \le P_N A\left[
  (\|h_N u\|+R^{-1}\|h_N^{1/2}u\|+R^{-2}\|u\|)\|v\|
              +\|u\|(\|h_Nv\|+R^{-1}\|h_N^{1/2}v\|+R^{-2}\|v\|)\right].
 \tag{3}
\]

## 壳层和权重

先取不带谱限制的两列 $f,g\in D(h_N)$。在[光滑分区](power.md#光滑分区) 上将二次项按平方分割相加。$R_0=(CN)^C$ 是切片起始半径。记 $a_R(f)=\|\mathbf1_{\rm wide} f\|$，对其它列同理，放宽壳的重叠数有绝对上界。对一个外壳按 $\xi$ 使用 (3)，再由 Cauchy 及[向量值截断图界](jet.md#结论) 得
\[
 \begin{split}
 &\sum_\xi|\mathfrak m_\alpha[\phi_{R,\xi} f,\phi_{R,\xi}g]|\\
 &\quad\le P_N A\left[
 \big(a_R(h_N f)+R^{-1}a_R(Q_1 f)+R^{-2}a_R(f)\big)a_R(g)
  +a_R(f)\big(a_R(h_Ng)+R^{-1}a_R(Q_1 g)+R^{-2}a_R(g)\big)\right].
 \end{split} \tag{4}
\]
$Q_1$ 是任一固定实单位超荷。内球同样满足 (4)，取 $R=R_0$，由[粗自旋界](spin.md) 及超荷乘积公式即可，因为 $R_0$ 自身为秩多项式。所有分区可按原形式域延拓，见[固定正幂证明](power.md#封闭递推)。

含 $h_N f$ 的项直接按有限重叠求和，含 $Q_1 f$ 的项由
\[
 \sum_R R^{-2} a_R(Q_1 f)^2
   \le C\|r^{-1}Q_1 f\|^2\le C\|h_N f\|^2
\]
控制。第二个不等式使用[全正谱 Hardy](singlet.md)，$Q_1 f$ 必与零模正交，无需 $f$ 与零模正交。对 $g$ 亦然。最后需要控制的只有
\[
 \sum_R R^{-2}a_R(f)a_R(g) . \tag{5}
\]
若 $f,g$ 均与零模正交，(5) 至多 $C\|r^{-1}f\|\|r^{-1}g\|$，即至多
\[
 C\|h_N^{1/2}f\|\|h_N^{1/2}g\|
 \le C\left(\|h_N f\|\|g\|+\|f\|\|h_N g\|\right).
\]

## 恰有一侧为零模

所有零模都是旋转单态，由[非平凡型 Hardy 界](hardy.md) 立即成立。若 $f$ 是零模，则可在**作分区之前**将 $g$ 换成其十六维旋量等型投影。理由是 $\mathfrak m_\alpha$ 作为十六个带符号形式随旋转按旋量变换，在核心上显然，由[形式延拓](spin.md#直接恒等式) 在物理形式域保留。因此 $g\mapsto(\mathfrak m_\alpha[f,g])_\alpha$ 只检测这个等型。投影与 $h_N$ 对易，不放大右侧范数。此时由[旋量型 Rellich 界 (10)](singlet.md#旋量型的二次逆矩)，(5) 至多
\[
 C\|f\|\|r^{-2}g\|\le C\|f\|\|h_N g\|.
\]
不需要对零模的正矩或逆矩作任何先验估计。另一侧为零模时交换角色。两侧同时在核上时，形式为零。将任意两列按核及其正交补展开至多三项，得到归纳系数为 $P_N A$ 的 (1)。从秩一开始连乘，按 $A_N=(CN)^{CN}$ 即可。式 (2) 的第二项再用窗压缩后的反对易式完成。
