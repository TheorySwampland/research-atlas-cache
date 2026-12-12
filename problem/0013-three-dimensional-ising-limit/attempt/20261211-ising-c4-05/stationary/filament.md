# 单层等长线段的远磁荷比例

**候选条件证明，ising-05。** 采用 t13s [连通硬钉外律 (1)–(4)](../../20261211-tangent-uniqueness/field/cube/hausdorff.md)、[有号首项 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[远端泛函 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)，t13v [小段预测 (4)](../../20261211-ising-kac-fold/filament/stack.md)、[全正硬钉比例](../../20261211-ising-kac-fold/extremal/capacity.md)和 10 端[单面远磁荷恢复 (4)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)及其上游。沿用 [10 端固定外点 (2)](../../20261211-ising-c4-10-replica-coupling/hinge/geometry.md)的容斥，改为远端磁荷。t13v 的小段表原稿另已用联合概率的对数容斥识别全律。这里需要的是整组硬钉的**一个远端磁荷除以单段磁荷**。

## 结论

取平面 $z=0$ 上沿第一坐标的有限组等长直段 $D$，段长与中心均有理，各段在两坐标上的投影分别两两正距。格上只钉一层、每段只钉一排站。令 $\mathfrak c_Z(D)$ 是全格零场正硬钉的远端磁荷，
$$
    \mathfrak c_Z(D)=\lim_{R\to Z}
             u_R^{-1}\ell(\mathbf1_{\{D_R\ \mathrm{全正}\}}/
                                  \Pr(D_R\ \mathrm{全正})),
$$
$u_R$ 是原格自旋乘数，按共同高斯探针方差一规范。$\ell$ 是原格远磁化除无场二点的极限。极限由[硬钉外律](../../20261211-tangent-uniqueness/field/cube/hausdorff.md)确定，固定有限组用各段分离后的同时外律或逐一加厚，误差经 GHS 至多为各段单独加厚的磁荷误差之和。取整可在中心、端点各改动有界格数。记单段长为 $s$ 时的荷为 $a_Z(s)$。

若两条切线 $X,Y$ 对每个这种 $D$ 满足
$$
            \frac{\mathfrak c_X(D)}{a_X(s)}
                          =\frac{\mathfrak c_Y(D)}{a_Y(s)},          \tag{1}
$$
则 $X=Y$。只需 $s$ 属于任一预给的趋零有理列。甚至可在该列上先给一组长度上盖 $\omega_s\downarrow0$，要求段的水平中心之间在两个坐标上都相隔至少 $\omega_s$，并要求各段投影仍不交。这里的 $\omega_s$ 约束的是最小间隔。没有使用一维线迹磁窗的存在性。

## 单个远磁荷的容斥

取平面上有理点 $x_1,\ldots,x_n$，在每个坐标上分别互异。取小 $s$，令 $D_I$ 为 $I\subseteq[n]$ 对应的段并，空组荷为零。记 $\mathcal L_Z$ 为[单面远端 (2)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)的泛函，
$$
       L_Z(f)=\mathcal L_Z(e^{Z(f)})/E e^{Z(f)},\qquad
       l_{n,Z}(x_1,\ldots,x_n)=D^nL_Z(0)[\delta_{x_1},\ldots,\delta_{x_n}]
$$
后一式只在互异点上按分离概率窗缩点定义。则
$$
   \boxed{\qquad
   \sum_{I\subseteq[n]}(-1)^{n-|I|}
               \frac{\mathfrak c_Z(D_I)}{a_Z(s)}
         = a_Z(s)^{n-1}
                   [l_{n,Z}(x_1,\ldots,x_n)+O_{\mathbf x}(s^\eta)] .
   \qquad}                                                         \tag{2}
$$
可取 $\eta>0$，常数可依点组。取格上同长同向的段，各段指标除以自身概率，给各中心一枚相同固定物理半径的互离缓冲壳。按[小段预测 (4)](../../20261211-ising-kac-fold/filament/stack.md)的证明，每枚权在外部的预测恰可写成
$$
     1+a_R(s)V_i,\quad V_i=Y_i+O_{\mathbf x}(s^\eta),\quad
     Y_i=u_R E[\sigma_{x_{i,R}}\mid\text{自身壳}],
$$
其中 $a_R(s)$ 是单段归一磁荷，固定 $s$ 取格极限为 $a_Z(s)>0$，在 $s\downarrow0$ 时至多 $C s^\alpha$。$Y_i,V_i$ 都一致有界。给这些壳后内区独立，另放远磁腿时该腿仍在所有壳之外。因此用
$$
           \frac{u_R^{-1}\ell(\prod_i(1+t_iV_i))}
                       {E\prod_i(1+t_iV_i)}
$$
在 $t_i\in\{0,a_R(s)\}$ 处的值，恰得到整组的格磁荷。由[远端 (2)](../../20261211-tangent-uniqueness/transport/charge.md)的局部一次范数上盖，分子在固定小多圆盘上一致有界，分母保持在一附近。容斥只留每个指标至少一次的项，除 $a_R(s)^n$ 后是全部一次的系数加 $O_{\mathbf x}(a_R(s))$。把 $V_i$ 换回 $Y_i$ 的系数误差至多 $C_{\mathbf x}s^\eta$。因每个变量只用一次，所有子积的预测可还原为相应格自旋，分母给分离普通矩，分子给带远腿的分离矩。后者可先在局部组之外加一枚固定厚壳，远腿在壳上有统一有界代表，或先用固定远窗再以有号首项送远。近点分别在自身缓冲预测，误差按该有界预测的一次范数支付。故分离缩点与送格给 $l_{n,Z}$，即 (2)。

## 消掉可能随段长变化的比例

由[单面远磁荷恢复 (4)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)的重合公式，在 $x\ne y$ 时，
$$
      \lim_{x'\to x} l_{3,Z}(x,x',y)=-2K_Z(x-y)<0 ,
$$
其中 $K_Z$ 是磁二点。可直接用同一证明的[分离短磁对 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)，固定远端有界壳代表，令未居中的近对减掉二点，再看分母的另外两项。选择一组有理互异点令两份三阶系数都非零。由 (1)、(2)，在给定趋零列上
$$
       a_X(s)/a_Y(s)\longrightarrow c\in(0,\infty),\qquad
                       l_{n,Y}=c^{n-1} l_{n,X}.                     \tag{3}
$$
后式先在各坐标互异的有理表上，再由分离连续性得到全部互异点。连续性可用固定壳的有界代表及更小的磁点预测，与上述取限相同。这里总是先固定点组再缩短线段。

右边正是 $L_{cX}(f)=c^{-1}L_X(cf)$ 的系数。由[单面稿 (4) 后](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)的逐阶恢复，可从分离点 $l_n$ 取得每枚分离点表上的普通累积量。具体在一点外的若干互异点放形式变量，以各变量只用一次的规则计算该稿的 $s_g(x)$ 和重合两腿的左端。因 $s_0=1$ 可逐阶除出 $m_g(x)$。短对式使两近腿重合时这一操作无需重叠位置的测试。Wick 上盖及平面二点可积排除额外对角质量。于是 $cX$ 和 $Y$ 有同一面律，由[单面重建](../../20261211-tangent-uniqueness/fk/single.md)给同一体律，探针规范迫使 $c=1$。证得 (1) 的单射性。
