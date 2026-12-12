# 未截谱的二阶提取与快补

本节在[有序胞](cell.md) 内用二阶超荷图输入，支付较弱的衰减率，得到**未经谱截断**的控制。它适于传递绝对能量规模上的乘子。这里的误差不能独自用于 $q\ll 1/R$ 时的相对二阶图估计。

## 结论

仅用有序二分。任一秩 $n\le N$，$R\ge(CN)^C$，壳与隙条件按[有序胞 (1)](cell.md#结论)，允许隙改为 $R/(C N)^C$。对支撑在该胞的物理算符域列 $u$，令
\[
 A_u=\|u\|+\|h u\|,\quad
 W=F u=J^*U,\quad P=JJ^*,\quad w=(1-P)U .
\]
$U$ 是平直切片，$J$ 为选定标签的快核。$y,z$ 是原长度慢快变量，$Z=\sqrt R z$，$\Delta_y$ 为慢矩阵对易子的总长度。则
\[
 \boxed{\begin{aligned}
 &W\in D(h_s),\qquad
       \|h_s W-F h u\|\le P_N R^{-1/2} A_u,\\
 &\|w\|+\||Z| w\|+\|\nabla_Z w\|
                  \le P_N R^{-1} A_u,\\
 &\|\nabla_y w\|+\|\Delta_y w\|\le P_N R^{-1/2} A_u .
 \end{aligned}} \tag{1}
\]
这里 $P_N=C N^C$，可以依赖隙条件的固定幂次。尤其第一行的主项是压缩映射作用在 $h u$ 上，系数为一。

## 环境中的二阶能量

下文将 $A_u=1$。保留[曲率第二个矩](cell.md#曲率的第二个矩) 分部积分中的动能平方和梯度项。令 $K=-\Delta_x/2$，则
\[
 \|(K+V_B)u\|^2
 =\|K u\|^2+\|V_B u\|^2+\int V_B|\nabla_x u|^2
                   -\tfrac12\int(\Delta_x V_B)|u|^2.
\]
左边至多 $P_N R^2$，末项绝对值有同一界。故 $\|\nabla_x^2 u\|+\|V_B u\|+\|\sqrt{V_B}\nabla_x u\|\le P_N R$。同时 $\|\nabla_x u\|+\|\sqrt{V_B}u\|\le P_N\sqrt R$。沿切片的每个慢方向都是原空间的直线，规范旋转后的导数范数可按环境中对应的全部张量范数估计，半密度的前两阶相对导数至多 $P_N R^{-j}$。有
\[
 |z|\le P_N R^{-1}\sqrt{V_B},\qquad
 \Delta_y\le C(\sqrt{V_B}+|z|^2)\le P_N\sqrt{V_B}
\]
在输入支撑上成立，末步用 $|z|\le C R$。因此
\[
 \begin{gathered}
  \|\nabla_y^2 U\|+\|\Delta_y\nabla_y U\|
                              \le P_N R,\qquad
  \|\nabla_y U\|+\|\Delta_y U\|\le P_N\sqrt R,\\
  \||z|\nabla_y U\|+R\||z|^2 U\|\le P_N .
 \end{gathered} \tag{2}
\]
在平直变量中，(2) 及 $\nabla_y J,\nabla_y^2 J$ 的界已经给出 $W$ 在慢球中具有平方可积的二阶导数。

## 直接作用慢超荷

取快核本身的标签 $*$，令 $D_*=Q_*^s F-F Q_*$。由于 $J^*E_*=0$，由[精确式 (5)](cell.md#不截去任何快坐标) 和[反射分解](reflection.md#右端只有正类主项)，可将其写成
\[
 D_* u=R^{-1}A(X) U+
             R^{-3/2}\sum_j A_j(X)p_{y_j} U .
\]
$A,A_j$ 为快空间上的行，有时也含慢费米子，$X=y/R$，在 $Z$ 变量中其范数及一阶参数导数都至多 $P_N$。$\|Q_*^s D_* u\|$ 由慢导数和 $\Delta_y$ 分别估计，按 (2) 代价至多
$P_N(R^{-1}\sqrt R+R^{-3/2} R)$。又由[线性误差 (1)](linear.md#结论)，$\|D_* Q_* u\|\le P_N R^{-3/2}$。因此
\[
 h_s F u-F h u=Q_*^s D_*u+D_* Q_*u
\]
成立且有 (1) 的第一行界。在这里利用选定标签，避免对其它快超荷乘 $J$ 后的非零行作一次慢导数。

## 快补方程

现在 $E_\beta$ 表示带原尺度 $\sqrt R$ 的快超荷。精确余项 $\mathcal R_\beta$ 在 (2) 下满足 $\|\mathcal R_\beta U\|\le P_N/R$，使用了二分时不存在 $z p_z$ 项。与快投影换序，得
\[
 (Q_\beta^s+E_\beta)w
   =(1-P)(Q_\beta u)^{\rm flat}
      -(1-P)\mathcal R_\beta U
      -[Q_\beta^s,P]U-[E_\beta,P]U . \tag{3}
\]
此处慢超荷在积空间按分次作用。首项由[快补界 (2)](cell.md#结论) 至多 $P_N/\sqrt R$，第三项至多 $P_N/R$。最后一项在选定标签为零，对其余标签用
$\|E_\beta J\|\le P_N R^{-3/2}\Delta_y$，见[线性误差 (4)](linear.md#用于选定线) 的证明。$E_\beta$ 逐慢变量自伴，故同样控制伴随行。由 (2) 这项也至多 $P_N/R$。所以 (3) 的左边至多 $P_N/\sqrt R$。

以下变量 $X_*$ 不是慢参数，记 $X_*=\|E_* w\|$。选定快隙和振子的二次型比较给
\[
 \|w\|+\|\nabla_Z w\|+\||Z|w\|\le P_N X_*/\sqrt R .
\]
具体地，$E_*^2/R$ 的玻色二次型矩阵下界为 $P_N^{-1}$ 倍恒等，费米零阶项范数至多 $P_N$，$\|w\|$ 再由谱隙控制。对任意 $\beta$，混合反对易子只有一个慢导数作用于快算符系数，故
\[
 \|\{Q_\beta^s,E_\beta\}w\|
   \le P_N R^{-1/2}\big(\|\nabla_Z w\|+\||Z|w\|\big)
   \le P_N R^{-1} X_* .
\]
展开 (3) 的平方范数，混合项绝对值至多 $P_N R^{-3/2}X_*^2$。先取选定标签吸收，再对全部标签使用，得到
\[
 X_*+\max_\beta\|Q_\beta^s w\|\le P_N/\sqrt R .
\]
由此得 (1) 第二行。最后对十六个慢超荷平方取平均，负势的代价至多 $P_N R\|w\|^2\le P_N/R$，得第三行。使用平均避免了把 $w$ 当成慢规范单态。上述计算对紧支撑物理核可先截去快尾后再送极限，对一般算符域输入由稍宽胞上的局部图逼近成立，见[有序胞的域说明](cell.md#合成)。
