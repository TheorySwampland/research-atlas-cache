# 自位移齐次的非固定轨道有统一磁窗缺额

**ising-05，Lacia，候选条件证明。** 本页采用[变动片空间 (1)–(6)](limit.md)、[竖条传递 (2)–(4)](reference.md)、[楔提升 (R)](linear.md)、[高度识别](coordinate.md)和[参照单射 (1)](reference.md)及其所列前提。无需先给全切线族统一的位移核，只在指定的成对比较中使用位移普通矩等式。

## 成对序列的结论

设实际磁切线 $X_j\to X$，$Y_j\to Y$，且**每个 $j$** 的两份位移全阶分离普通矩相同，允许普通矩本身随 $j$ 变化。用 $P_{i,j}$ 表 $i=X,Y$ 一侧的单份位移空间投影。假定按[变动片稿](limit.md)的强收敛记号有
$$
                         P_{X,j}\to I,\qquad P_{Y,j}\to I .        \tag{1}
$$
则
$$
                                 \boxed{X=Y.}                     \tag{2}
$$
前件 (1) 各自只需[同稿 (5)](limit.md)所列的一枚高度磁窗缺额趋零，两份磁窗完全无须匹配。这里不把 (1) 当成极限场自身的位移空间已全。

## 两份间的映射

由同一正时间位移表的对应，令 $U_j:\mathcal V_{X,j}\to\mathcal V_{Y,j}$ 为酉，$J_j=U_jP_{X,j}$ 为整份片空间间的收缩。对每个水平楔，两份都有[水平稿](horizontal.md)的物理楔 $\mathcal A_{i,j}(W)$、位移子代数 $\mathcal B_{i,j}(W)$ 与保态期望 $\mathbb E_{i,j,W}$。在 $\mathcal B_{i,j}(W)$ 上将算子限制至 $\mathcal V_{i,j}$ 的表示 $\rho_i$ 正规且忠实，因该空间约化子代数，包含物理楔的分离真空。$U_j$ 交织两个限制后的位移楔，按[最少反支稿](minimum.md)中从热夹持、能量块、图投影与推进构造的同表交织，该步始终在两份位移空间上进行。故每楔有保态幺完全正映射
$$
      \Phi_{j,W}(A)=
          \rho_Y^{-1}\big(U_j\rho_X(\mathbb E_{X,j,W}(A))U_j^*\big),
                   \qquad \Phi_{j,W}(A)\Omega_{Y,j}
                                  =J_j A\Omega_{X,j}.              \tag{3}
$$
反向 $\Psi_{j,W}$ 的真空公式用 $J_j^*$。若同一源算子 $A$ 属于两个楔，则两枚 $\Phi_{j,W}(A)$ 在 $\mathcal V_{Y,j}$ 上相同，因限制后的源期望都是 $P_{X,j} A|_{\mathcal V_{X,j}}$。此处尚未声称二者在完整目标空间上相同。

取共同子列使 $J_j$ 弱收敛至 $J$，其伴随弱收敛至 $J^*$。由[变动片稿 (1)–(2)](limit.md)有两个方向每楔的保态幺完全正实现 $\Phi_W,\Psi_W$。$J$ 是实收缩，交织真空、热转移与水平平移，且
$$
                          J d_{X,s}=d_{Y,s},\qquad
                        J^*d_{Y,s}=d_{X,s}\qquad(s>0),             \tag{4}
$$
其中 $d_{i,s}$ 表单个位移根在正时间 $s$ 的预测。这些向量在变化的片空间中强收敛。

对 $X$ 中一枚中心化内部紧支磁窗的有界实截断 $A$，其水平支撑紧含 $(a,b)$。在 $X_j$ 取同一截断 $A_j$，两者都在相应的右楔 $x>a+|t|$ 和左楔 $x<b-|t|$，且强星收敛。两枚 (3) 的差 $B_j$ 满足
$$
               B_j=B_j(I-P_{Y,j}),\qquad \|B_j\|\le2\|A\|_{\rm cut},
$$
$\|A\|_{\rm cut}$ 表统一截断阈值。故 (1) 使 $B_j$ 强趋零。于是 $\Phi_W(A)$ 在左右两个楔内为同一算子，其真空像为 $J A\Omega_X$，范数至多为截断阈值。反向同理。这个步骤只需目标侧的投影强趋恒等。它允许两份极限提升在共同紧支窗上相同，即使每个有限 $j$ 上的算子并不相同。

## 高度算子和锚

现在可逐步应用[双向竖条稿 (2)–(4)](reference.md)到实收缩 $J,J^*$。该段证明只需要刚得到的共同提升、热转移及水平平移交织和 (4)，不需要收缩已是等距。具体地，按水平小区间分片并截断，极限的左右楔共同算子与条外乘法及片更新对易，故 $J,J^*$ 在磁窗上保持经典竖条可测性。由[竖条预测 (3)、(8)](strip.md)，先用 (4) 排除 $g_X(h)/g_Y(h)$ 在近零时无界或趋零的子列，再对水平概率窗缩点并移回，得到两个方向的有界实高度算子 $A,B$，使
$$
 \begin{aligned}
       J M_X(\alpha,f)\Omega_X&=M_Y(\alpha,Af)\Omega_Y,\\
     J^* M_Y(\alpha,g)\Omega_Y&=M_X(\alpha,Bg)\Omega_X .
 \end{aligned}                                                      \tag{5}
$$
这里 $A,B$ 在高度 $L^2(0,\infty)$ 上有界，$\alpha$ 为共同实光滑紧支水平窗。按正时间热转移后水平缩点，(5) 对 $L_{X,t},L_{Y,t}$ 同样成立。

令 $Q_X=J^*J$，$Q_Y=JJ^*$。它们分别有 $\Psi_W\Phi_W$ 与 $\Phi_W\Psi_W$ 的实现，故皆符合[变动片稿 (4)](limit.md)的前提。它们在磁窗上对应于 $C_X=B A$ 和 $C_Y=A B$。由自伴性、热交织和 (5)，
$$
                    C_i^* K_{i,2t}= K_{i,2t} C_i .
$$
按[高度核近似单位 (4)](linear.md)除以同一份的行单位并送 $t\downarrow0$，即 $C_i^*=C_i$。再用 $Q_i d_{i,s}=d_{i,s}$，
$$
       \langle C_i f,b_{i,t+s}\rangle
        =\langle Q_i L_{i,t} f,d_{i,s}\rangle
        =\langle f,b_{i,t+s}\rangle .
$$
故 $C_i$ 固定本份全部正锚。由[高度窗 (2)](window.md)这些锚非零且属 $\mathcal C$。现在 (5) 使 $Q_i L_{i,t} b_{i,t+s}=L_{i,t} b_{i,t+s}$，按[固定空间判据 (4)](limit.md)得到 $Q_i=I$。

于是 $J$ 是整个片空间间的实酉。它还交织左右物理楔代数。确实 $\Psi_W\Phi_W$ 和 $\Phi_W\Psi_W$ 在真空上的作用均为恒等，真空分离使两者为恒等映射。互逆幺完全正映射的 Schwarz 不等式沿两个方向均取等，故为星同构。按[变动片稿 (2)](limit.md)在源楔的真空轨道上计算，得到 $\Phi_W(A)=J A J^*$。按[最少反支稿的交换投影](minimum.md#用单份循环性构造两侧相同的投影)，用 $J$ 在两份独立积上取交换对称投影。该步只须实酉交织平移和楔，并有 (4)。由[高度识别](coordinate.md)得 $X=Y$，证明 (2)。

## 自位移齐次时的统一性

写 $\mathcal K$ 为所有满足下列前提的实际切线，$X$ 与其自身二倍、三倍重标各有全阶分离位移连通核按同一正比例对应。按[参照稿 (6) 后](reference.md)，这等价于 $X$ 的全阶分离位移普通矩对**每个自倍率**不变。分离矩连续，故 $\mathcal K$ 紧且伸缩不变。令 $\mathcal F$ 为其中全部有尺度律的切线，允许空。则任一与 $\mathcal F$ 不交的非空闭子集 $K\subset\mathcal K$，均有
$$
                  \boxed{\ \inf_{X\in K}e_X(1,1)>0 .\ }           \tag{6}
$$
$e_X$ 是[高度窗稿 (5)](window.md)中用一枚壁锚给出的投影缺额比例。

反证，取 $X_j\in K$ 有 $e_{X_j}(1,1)\to0$，且取子列 $X_j\to X\in K$。由壁锚的高度二次收敛和[变动片稿 (5)–(6)](limit.md)，有 $P_{X,j}\to I$。取 $q=2$ 或 $3$，$Y_j=\sigma_q X_j$，$Y=\sigma_q X$。由[缺额换算 (6)](window.md)，有 $e_{Y_j}(1/q,1/q)\to0$，故 $P_{Y,j}\to I$。每个 $j$ 已有普通位移矩相同，按 (2) 得 $X=\sigma_q X$。两个倍率都可用，故 $X$ 有尺度律，矛盾。

(6) 的更一般版本是，对任意固定 $t>0$ 及高度 $L^2$ 中的紧集 $\mathcal C_0\subset\mathcal C\setminus\{0\}$，
$$
        \inf_{X\in K,\ f\in\mathcal C_0}
                \|(I-P_X)L_{X,t} f\|>0 .                            \tag{7}
$$
同样取子列 $f_j\to f\in\mathcal C_0$，则 (1) 的第一项成立。将第 $j$ 份磁点换成 $Y_j$ 坐标后，$L_{X_j,t} f_j$ 对应于 $q g_{X_j}(q)L_{Y_j,t/q}\big(f_j(q\,\cdot)\big)$。高度权仍趋于非零的 $\mathcal C$ 元，故 (1) 的第二项亦成立，其余不变。这也允许对任一固定有限组线性无关的测试及它们的单位系数球面作统一比较。

特别地，若 $X\in\mathcal K$ 没有尺度律，其整个轨道闭包与 $\mathcal F$ 不交，按[参照单射](reference.md)已证。故 (6) 与伸缩换算给出
$$
                         \inf_{r>0}e_X(r,r)>0 .                   \tag{8}
$$
这将[高度窗稿 (7)](window.md)的有界间隔内出现下盖加强为**每个倍率**有同一正下盖，不要求先取极小集。反过来有尺度律者，按[单份位移循环性](recovery.md)，每个比例缺额为零。

所以，如能在原格给出每条实际切线的自位移齐次，且对每条切线只给 $\inf_{r>0}e_X(r,r)=0$，也可按 07 [有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得到 Comparator C。此处只需逐条选择任意稀疏的好倍率，尚未证明这两项原格前件。
