# 子模型的三径向变分下界

[入口](ATTEMPT.md) · Lacia · atlas-69

本节给出低于给定能量的**本征态计数下界**。使用与[单个二聚体试探](opening.md)不同的局部化。先用一族辅助各向异性振子选择一个角向量，再控制两个奇异值接近时的角动能，最后在三个奇异值上同时放置独立试探。覆盖三行任意比例、相邻行重合和第三行零的情形。

## 命题

令 $l=(A,B,C)$ 为非增非负整数，三者同奇偶，$B\to\infty$。令 $s$ 是任一固定的[常数色单态种子](superspin.md)，其旋转最高权也记为 $s$。考虑物理 $H_2$ 的普通类型 $\mu=(A,B,C,0)+s$。置

$$
\mathfrak F=F(A,B,C),\qquad \Omega=A^{2/3}B^{-1/3}.
$$

存在绝对常数 $c,c_0>0$，使沿满足
$\Omega\log(2+B)=o(D)$、$D\le c_0\mathfrak F$
的序列，有

$$
\boxed{\quad
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
 \left(V_\mu,\mathbf1_{[0,\mathfrak F+D]}(H_2)\mathcal H_{2,\rm phys}\right)
\ \ge\ c\,D^3/A .
\quad}
\tag{1}
$$

常数可对列表中的有限个种子统一。这里按每个磁副本计。第二行充分大使该子同型分量有紧预解式，见[横向估计](window.md)，故确实计及本征态。所需的上界试探本身不借助本征态存在。

证明先在 $\mathfrak F+C_0 D$ 构造所需个数，$C_0$ 是固定绝对常数，再以固定小倍数的 $D$ 应用。记 $\epsilon=\sqrt{D/\mathfrak F}$，取 $c_0$ 使 $\epsilon$ 充分小。

## 奇异值和角能

在子实矩阵 $X\in\mathbb R^{9\times3}$ 上按从大到小的奇异值 $r_1>r_2>r_3>0$ 取正则开集。色群为 $SO(3)$。纯玻色角函数取色不变、空间类型 $(l,0)$ 的最高权向量。对给定的角函数 $v$ 在角变量上归一化，在任意严格有序半径处的角动能为

$$
T_v(r)=\frac12\sum_i\frac{a_i}{r_i^2}
+\frac12\sum_{i<j} b_{ij}
       \frac{r_i^2+r_j^2}{(r_i^2-r_j^2)^2},
\qquad a_i,b_{ij}\ge0.
\tag{2}
$$

$r$ 与角变量的测度分解为固定角 Haar 测度乘
$J(r)\,dr={\rm const}\,\prod_i r_i^{6}\prod_{i<j}(r_i^2-r_j^2)\,dr$。
验证时在 $X$ 的前三行取对角阵。空间 $i$ 轴向余六轴的旋转速度有长度 $r_i$，产生 $a_i$。空间 $ij$ 旋转和色 $ij$ 旋转的度量块对角为 $r_i^2+r_j^2$，非对角为 $\pm2r_i r_j$。逆矩阵在色导数为零时给 (2)，行列式平方根为 $r_i^2-r_j^2$。奇异值方向正交且为单位长度。有限个轴翻转的识别在整个正则室内一致。$b_{ij}$ 就是相应空间体轴微分的平方范数。以下记 (2) 中每个含 $b_{ij}$ 的整项为 $T_{ij}(r)$。

对任意 $0<\nu_1\le\nu_2\le\nu_3$ 且 $\nu_3/\nu_2$ 有固定上界，设

$$
G_v(r;\nu)=T_v(r)+\tfrac12\sum_i \nu_i^2 r_i^2,\qquad
L(\nu)=\sum_i\nu_i l_i .
$$

有通用下界
$$
G_v(r;\nu)\ \ge\
 L(\nu)-C\nu_3+c\sum_{i<j:\ r_j\ge r_i/4}T_{ij}(r).
\tag{3}
$$
其中对牵涉 $i=1$ 的正余量项另要求 $\nu_2/\nu_1$ 有固定上界。若该比无界，则 (3) 仍保留满足比值条件的 $23$ 项。下面只在 $r_2/r_1$ 与经典半径比可比时使用额外的 $12,13$ 项。

### 证明 (3)

先用实动量取水平对 $X^tP=P^t X$。令 $x_i=r_i e_i$ 为三列，$p_i$ 为动量列，$L_X=\sum x_i\wedge p_i$，平面奇异值为 $\ell_i$。对斜矩阵写 $|L|_*=\frac12\operatorname{tr}|L|$。有

$$
\begin{aligned}
&\tfrac12\sum_i(|p_i|^2+\nu_i^2 r_i^2)-\sum_i\nu_i\ell_i\\
&\quad\ge
\tfrac12\sum_i(|p_i|-\nu_i r_i)^2+
\sum_{a=1}^3(\nu_a-\nu_{a-1})
\left(\sum_{i\ge a}r_i|p_i|-
     \left|\sum_{i\ge a}x_i\wedge p_i\right|_*\right),\qquad \nu_0=0.
\end{aligned}
\tag{4}
$$

括号非负，且删除 $a-1$ 列只去掉秩至多 $2(a-1)$ 的斜矩阵，剩余的半核范数至少为 $\sum_{i\ge a}\ell_i$。这即得 (4)。

对所需的对 $i<j$，若 $\nu_1\gtrsim \nu_j$，在 (4) 取 $a=1$。若 $\nu_1<\nu_2/2$ 且只需 $23$ 对，取 $a=2$。所选增量在需要它的每一对中至少为 $c \nu_j$。取范数至多一的斜矩阵 $J_0$ 实现该括号中半核范数的对偶极大值，即
$\sum_{q\ge a}p_q\cdot J_0x_q=|\sum_{q\ge a}x_q\wedge p_q|_*$。
于是 (4) 的右侧控制
$|p_i-\nu_i J_0x_i|^2+|p_j-\nu_j J_0x_j|^2$，
因为每一平方至多为
$(|p_i|-\nu_i r_i)^2+2\nu_i(r_i|p_i|-p_i\cdot J_0 x_i)$。
对 $p_{ji}=e_j\cdot p_i,\ p_{ij}=e_i\cdot p_j$，水平条件给
$r_j p_{ji}=r_i p_{ij}$。而校准速度的两相应分量为 $\nu_i r_i (J_0)_{ji}$ 和 $-\nu_j r_j (J_0)_{ji}$，符号相反。若 $r_j/r_i\ge1/4$，因此 $p_{ji}^2+p_{ij}^2$ 至多为两误差平方和的固定倍数。这是奇异值接近时保留角动能的关键。有限对取平均后可同时保留。

为转到量子形式，用[根方差 (5)](angular.md)的相同线性支持法处理 $\sum_i\nu_i\ell_i$。明确地，取 $M$ 的四个平面值为 $(A+4,B+3,C+2,1)$。由该文的有序本征值移位和小扰动展开，
$$
\sum_i\nu_i\ell_i\ge
L(\nu)+\sum_{i=1}^3\nu_i((L_X)_{2i-1,2i}-l_i)
-C\nu_3\mathcal R(L_X-M).
$$
对 $\mathcal R$ 小时用 Schur 二阶误差，大时各移位及 Cartan 偏差均由 $C\mathcal R$ 控制。所得实二次型在水平动量子空间齐次化后半正定，也可对只含角微分的复梯度和函数值积分。色不变给精确水平条件，最高权给 Cartan 项为零及根方差 $O(1)$，而且在每个固定的半径切片上均成立，因为角旋转不改奇异值。保留的 $p_{ji}^2+p_{ij}^2$ 给 (2) 的相应项。故 (3) 成立。

## 选择辅助振子

记 $R_i=\sqrt{q_i}$ 是[经典三荷极小点](angular.md)，$C=0$ 时取 $R_3=0$。令
$\omega_i=\sqrt{2\sum_{j\ne i}R_j^2}$，则 $l_i=\omega_i R_i^2$，$\omega_i$ 非减。写 $R=R_1,\ r=R_2$，则

$$
R\asymp\Omega,\quad r\asymp A^{-1/3}B^{2/3},\quad
\omega_1\asymp r,\quad\omega_2,\omega_3\asymp R,\quad
R^2 r^2\asymp\mathfrak F,\quad R^2 r\asymp A .
\tag{5}
$$

稍加改变并保持次序，取
$$
\nu_1=(1-3\epsilon)\omega_1,\quad
\nu_2=(1-\epsilon)\omega_2,\quad
\nu_3=(1+\delta)\omega_3,\qquad
\delta=\min(1,\epsilon r/R_3),
\tag{6}
$$
零分母取一。所有频率均为正。下面证明存在角函数 $v$ 及严格有序点 $s=(s_1,s_2,s_3)$ 使
$$
G_v(s;\nu)\le L(\nu)+o(D).
\tag{7}
$$

采用[最高权多项式及其色平均](opening.md) $P_l$，乘振幅
$(\int\exp(-\sum\nu_i|(Xg)_i|^2)\,dg)^{1/2}$。
对势取排序后的 $\sum \nu_i^2 r_i^2/2$。按重排它小于等于任一色标架中的 $\sum\nu_i^2|x_i|^2/2$。调和动能恒等式及均方根的 Cauchy 界给全辅助算子的 Rayleigh 商至多
$\mathbb E\sum\nu_i(d'_i+9/2)$，
其中 $d'$ 是[高斯试探](opening.md)中的列次数，权重改用 $\nu$。该期望与 $L(\nu)$ 之差至多 $C\Omega(1+\log(2+B))$。具体地，$A\le B^2$ 时用该文的熵界即可。$A>B^2$ 时 $\nu_2/\nu_1\asymp A/B$，故 $\mathbb E(A-d'_1)=O(1)$。第二个比的熵上界仍含 $\log A$，但 (6) 中的改动可能增大 $\nu_3/\nu_2$。下一段给出不含 $\log A$ 的直接估计，专门处理这个问题。

将原始 $SO(3)$ 投影概率的粗下界改为
$c(1+A)^{-1}(1+B)^{-1/2}$。在第一轴偏角至多 $c'/\sqrt{1+A}$、剩余绕首轴旋转角至多 $c'/\sqrt{1+B}$ 的 Haar 小片上，$g_{11}^{A-B}g_{33}^{B-C}$ 有固定正下界，得到此式。另一方面在原始色投影向量中，$d'_1=A$ 的总概率至多
$C(1+B)^{1/2}/(1+A)$，当 $A>B^2$。为见后者，把单位最高向量 $v_0$ 在 $A-B$ 个第一外幂、$B-C$ 个第二外幂及 $C$ 个行列式中实现。对 $\int g v_0\,dg$ 投影到 $d'_1=A$ 要求全部第一外幂因子均取首轴，范数至多
$\int|g_{11}|^{A-B}dg=(1+A-B)^{-1}$。
平方后除以上面投影的总范数平方下界即得。

因此对于 $D'=(A-d'_1)\log(\nu_2/\nu_1)+(d'_3-C)\log(\nu_3/\nu_2)$，重加权 $e^{-D'}$ 的归一常数不小于 $c(1+A)^{-1}(1+B)^{-1/2}$。为直接利用 $d'_1=A$ 的上界，在新分布下对 $e^{(d'_3-C)\log(\nu_3/\nu_2)}$ 求期望。其分子为原分布对 $(\nu_1/\nu_2)^{A-d'_1}$ 的期望，至多
$C(1+B)^{1/2}/(1+A)+C B/A$。
故该指数矩至多 $C(1+B)^{3/2}$。Jensen 即得所需第二比的 $O(1+\log(2+B))$ 界。由命题的 $D$ 假设，试探误差为 $o(D)$。将辅助振子的非负径向动能舍掉，在奇异值上作条件平均便可选到 (7)。

## 分离半径与可用的盒子

写 $\bar R_i=\sqrt{l_i/\nu_i}$。有
$$
\begin{aligned}
s_1&=\bar R_1+o(\epsilon R),&
s_2&=\bar R_2+o(\epsilon r),&
s_3&=\bar R_3+o(\epsilon r).
\end{aligned}
\tag{8}
$$
确实固定 $v,s$，将 $\nu_i$ 单独乘 $1\pm t$，仍有不降顺序时对两个新参数使用 (3)，在原参数用 (7)。相减可得
$$
|\nu_i^2 s_i^2-\nu_i l_i|\le
 \tfrac t2\nu_i^2 s_i^2+o(D)/t .
$$
对前两项可用 $t=c\epsilon$，$c$ 是任意固定充分小正数。此时 $\nu_i l_i\asymp \mathfrak F$。先令序列趋于极限再令 $c$ 小，得 (8) 的前两式。第三项可取 $t=c\delta$。当 $R_3\ge\epsilon r$ 时 $\nu_3^2 R_3^2\delta^2\asymp D$，同理得所需精度。若 $R_3\le\epsilon r$，用 $t=c$ 得平方半径误差 $o(\epsilon^2 r^2)$。这也处理 $C=0$。

由 (6)、(8) 得
$$
\begin{gathered}
s_1\asymp R,\qquad s_2\asymp r,\qquad
0<s_3\lesssim r,\\
s_1-s_2\ge c_1\epsilon R,\qquad
s_2-s_3\ge c_1\epsilon r,\qquad
|s_i-R_i|\le C_1\epsilon R_i'\ ,\quad (R_1',R_2',R_3')=(R,r,r).
\end{gathered}
\tag{9}
$$
例如 $\bar R_1/\bar R_2$ 比 $R_1/R_2$ 至少多一个 $1+c\epsilon$ 的因子，$\bar R_3\le R_3$。此处 $\nu_3/\nu_2$ 一致有界，若 $s_2\ge s_1/4$ 则 $\nu_2/\nu_1$ 亦一致有界。故 (3)、(7) 推出
$$
T_{ij}(s)=o(D)\qquad(s_j\ge s_i/4).
\tag{10}
$$

证明有一个边长分别为 $c_2\epsilon R,c_2\epsilon r,c_2\epsilon r$ 的长方盒，整个盒中严格有序、第三半径至少为 $c\epsilon r$，并且
$$
G_v(x;\nu)\le L(\nu)+C_2D\qquad(x\text{ 在盒内}).
\tag{11}
$$
下文用 $x$ 表示变化中的三个半径。各坐标以 $s$ 为中心作上述量级的小扰动，第三坐标在接近零时只向上扰动。由 (9) 保证盒中各间距至少为中心间距的一半。中心处 (2) 的每个非负项均为 $O(\mathfrak F)$。分成如下几类作 Taylor 估计。

* 满足 (10) 的项在盒中始终为 $o(D)$，因为
$(x_i^2+x_j^2)/(x_i^2-x_j^2)^2$ 与 $(x_i-x_j)^{-2}$ 等价。
* 对 $s_j<s_i/4$ 的项，将 $x_i,x_j$ 以 $s_i$ 为单位，则系数是 $s_i^{-2}$ 乘固定光滑函数，中心值与 $s_i^{-2}$ 可比。两变量改动都是 $O(\epsilon s_i)$，故线性 Taylor 以外的余项为 $O(\epsilon^2\mathfrak F)=O(D)$。此外第三坐标若 $s_3\le c_3\epsilon r$，其变化对这些项的全部影响为 $O(D)$，因该函数关于 $x_3$ 为偶。
* $\sum\nu_i^2 x_i^2/2$ 及 $a_1/(2x_1^2),a_2/(2x_2^2)$ 的二阶余项均为 $O(D)$。对 $a_3$ 需要额外的
    $$
    a_3/(2s_3^2)\lesssim \nu_3^2 s_3^2+D.
    \tag{12}
    $$
    若 $s_3>s_2/8$ 直接用 $\mathfrak F$。否则在 (3) 代入 $x_3=2s_3$，其他坐标不动，与 (7) 比较。$a_3$ 项减少其四分之三，外加振子项增量为 $O(\nu_3^2s_3^2)$；含第三坐标的两项以大坐标为单位、用偶性估计，增量至多 $C\mathfrak F(s_3/r)^2$。即得 (12)。因此在 $s_3\gtrsim\epsilon r$ 时第三逆平方项的二阶余项也为 $O(D)$，在 $s_3\lesssim\epsilon r$ 时只向上移动便不会增加该项。

为严密控制线性项，若 $s_3$ 大于某个固定小倍数的 $\epsilon r$，在三个变量上取对称的小盒。剔除 (10) 的项后，上述函数在该盒上等于中心值加某个线性泛函加 $O(D)$。两相反方向用 (3) 的下界及 (7)，说明该线性泛函的绝对值也为 $O(D)$。若 $s_3$ 小于该倍数，先固定第三坐标对前两变量同样作此论证，随后将第三坐标向上移动一个充分小的固定倍数的 $\epsilon r$，由上面的第三坐标估计仍为 $O(D)$ 增量。取一段正长度的上移区间即得 (11)，且盒内下边缘 $\gtrsim\epsilon r$。

## 返回物理势

在 (11) 的盒上有
$$
T_v(x)+\sum_{i<j}x_i^2x_j^2\le\mathfrak F+C_3D .
\tag{13}
$$
为说明一次项的消去，定义
$Z(x)=\sum_{i<j}x_i^2 x_j^2-\tfrac12\sum\nu_i^2 x_i^2$。在经典点
$$
L(\nu)+Z(R_1,R_2,R_3)
=\mathfrak F-\tfrac12\sum_i(\nu_i-\omega_i)^2R_i^2\le\mathfrak F .
$$
其一次变分由 $(\omega_i^2-\nu_i^2)R_i(x_i-R_i)$ 求和，按 (5)、(6)、(9) 至多 $O(D)$，特别用了 $\delta R_3\le\epsilon r$。其余项中每个半径改动有一个 $\epsilon$，按 $(R,r,r)$ 的尺度四次项至多 $O(\epsilon^2 R^2r^2)$，二次振子余项同阶。于是 (11) 给出 (13)。

在盒中切出边长 $D^{-1/2}$ 的互不相交小立方体。每个方向可切出的数量至少为相应的 $c\epsilon R_i'\sqrt D$，最小值与 $D/\Omega$ 同阶，趋于无穷。每个小立方体上取一个缩放固定的紧支撑光滑径向包络，乘相同的 $v$ 和常数费米最高向量。由 (9)、(11) 的间隙及离零距离，Jacobian 在每个小立方体上的上下比一致有界。故径向动能至多 $C D$，Yukawa 在色单态种子上期望严格为零。所有向量已是 $\mu$ 的最高权，因径向包络保持两群不变。不同小立方体的范数和能量形式均正交。总数至少
$$
c\,\epsilon^3 Rr^2 D^{3/2}\ \asymp\ c'\,\frac{D^3}{A}
$$
由 (5) 即得。极小极大原理和开头所说的尺度调整给 (1)。这里没有把相互独立的上界试探直接视为相异的能量值。
