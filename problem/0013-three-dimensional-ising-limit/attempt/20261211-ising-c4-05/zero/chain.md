# 共同祖先链上的真实剂量与二阶余项

ising-05 · Lacia。条件证明。续[双标记归一递推 (3)–(6)](hessian.md)，本页在实剂量直接计算。另用[任意壁 (1)、(10)](wall.md)、09 [鬼点系数 (2)][wire]及[标记切分 (2)–(4)](anchor.md)。只检查一枚中心，从两标间距开始向外。全窗首根前，允许内层已经有很大的磁荷导数。

## 假设和记号

无限原格，两格站 $i,j$ 距离 $d=|i-j|_\infty\ge1$。$v$ 非负、有限支撑，$F(v)<1$。设
$$
           \eta=d^{-1}+\sup_{r\ge d} g_r J(v\mathbf1_{Q_r(i)})
                              \le c_0 .
$$
所有 $s_k(u)=\partial_k J(u)$。取根立方在中心半盒内包住全表和两枚标记。以[标记切分 (2)](anchor.md)的方法在最长方向切，要求避开当前节点内的两枚标记，直到最长边 $\le1/2$。不作格站移动，$S_D$ 为矩形 $D$ 的格内壁。使用实坐标切面，避开所有格站。令
$$
   q_D=J(v_D),\qquad v_D=v\mathbf1_D,\qquad
   H_D=\sum_{z\in D}g_{d_D(z)}
               (r_D/d_D(z))^a\mu_{v_D}(z).
$$
$r_D$ 是最长边，$d_D(z)$ 是到矩形壁的距离，$g_D=g_{r_D}$，小于一的尺度用[标记切分](anchor.md)的延伸。每次选面时用当前 $\mu_{v_D}$ 及其总量 $q_D$。这可以逐步作出，因 $D$ 已经确定。由正系数及超可加，$B\preceq D$ 时 $\mu_{v_B}\le\mu_{v_D}|_B$，不交子表的荷之和至多为母荷。

以下 $D$ 沿含 $i,j$ 的共同链，底端即第一次把两枚标记分到不同儿子的节点。$D_i,D_j$ 为相应儿子。记 $D^+$ 为向上至多固定 $m_0$ 代的祖先，到根即停。文中可按需要先选足够大的固定 $m_0$。对共同链有
$$
    H_D\lesssim g_D q_{D^+}\lesssim\eta,\qquad
    H_{D_i}+H_{D_j}\lesssim H_D,\qquad
    0\le q_D-\sum_{B\ {\rm 儿子}}q_B\lesssim H_D^3/g_D .              \tag{1}
$$
前两式因每一继承面沿锚点链来自固定代数以内，见[锚点链 (6)](anchor.md)。用到 $r_D\ge d$，$D\subset Q_{r_D}(i)$。第三式按[合并增量 (2)](two.md)取远端泛函，奇增量需要三份小量。确实任意所涉盒的给壁消息 $A_D=1+E_D+\mathrm iO_D$ 有 $\|O_D\|_\infty\lesssim H_D$、$\|E_D\|_\infty\lesssim H_D^2$，因为 $1\vee d(z,S_D)\gtrsim d_D(z)$，可用[任意壁](wall.md)。

## 归一导数

取[单点稿 (5)](response.md#按本层导数归一)的 $s_i(D)=s_i(v_D)$、$B_D^i=\partial_i A_D/s_i(D)$。共同节点及两标分别所在的儿子均有
$$
  \|(B_D^i)^o\|_\infty\lesssim g_D,\qquad
  \|(B_D^i)^e\|_\infty\lesssim g_D H_D,\qquad
   1\le s_i(D)/s_i(D_i)\le1+C H_D^2.                                \tag{2}
$$
前两式由锚点距壁至少 $c r_D$、[任意壁方向式](wall.md)和[鬼点系数 (2)][wire]给出。末式只用于共同节点，用[归一合并 (2)](two.md)的有理积微分，或直接用[单点稿 (5)](response.md)的 $|e_D^i|\lesssim H_D^2$。下盖用正系数。标记 $j$ 相同。没有使用任一小于 $d$ 尺度的导数上盖。

记 $W_D=s_j(D_j)$，$S=\sum_D W_D g_D^2 q_D$，和遍历共同节点。令
$$
       C_D=\frac{\partial_j B_D^i}{s_j(D)},\qquad
       a_D=\|C_D^o\|_\infty/g_D,\qquad
       b_D=\|C_D^e\|_\infty/g_D .
$$
$C_D$ 的奇部磁系数为零，偶部居中。存在固定 $K$ 使
$$
 \boxed{\qquad
   \sum_D W_D a_D\lesssim S,\qquad
   \sum_D W_D(b_D-Kg_D)_+\lesssim\eta S .
 \qquad}                                                          \tag{3}
$$
确实[二阶稿 (3)–(6)](hessian.md#绝对和与实轴权重)在每层均为代数恒等式、零磁投影及绝对范数上盖。改为实终点上确界，$X_D=H_D$，把 (2) 作为其单标记输入。相邻层 $W$ 的增长率至多 $1+C\eta^2$，任意祖先投影的几何衰减仍可求和。该稿 (5) 证明中的 $A_*+B_*$ 至多为 $C\sum W_D g_D H_D\lesssim S$，最后一步用 (1) 和固定代移位。对该稿 (6) 次行，扣去主上盖 $K g_D$ 后再乘 $W_D$ 求和，余部至多为
$$
           C\sum_D W_D(H_D a_-+H_D^2 b_-)
                          \lesssim \eta(A_*+B_*).
$$
其中 $a_-,b_-$ 属于下一共同子节点，两标已分开时取零。即得 (3)。

## 共同节点内的短程切分

固定 $0<\tau\ll1$，要求 $\tau d\gg1$ 及 $\tau^{-\beta}\eta$ 充分小。在 $D$ 中取首次 $r_A\le\tau r_D$ 的节点为小格胞 $A$，故 $r_A\asymp\tau r_D$。记 $h=\tau r_D$、$b=\sum_A H_A$，则
$$
    b\lesssim g_h q_{D^+}\lesssim \tau^{-\beta}\eta,\qquad
    0\le q_D-\sum_A q_A\lesssim b^3/g_D .                            \tag{4}
$$
对 $D$ 继承下来的面，所费总和至多 $C\tau^a H_D$。对产生于 $B\preceq D$ 的新面，所有继承到末胞的费用至多 $C(h/r_B)^a g_B q_B$。每个二幂档的产生盒重叠数有界，故 $\sum q_B\lesssim q_D$ 于每档成立。按尺度求和得首式。次式由[整盒展开 (4)–(5)](wide.md#乘积与两枚导数)的无标记部分，所有末胞壁仍然分隔。对 $D$ 的任一儿子及其所含的同一批末胞也有 $C b^3/g_D$ 的余项。标记格胞的归一导数仍有 (2) 前两式，因锚点距壁至少 $c h$ 且 $H_A\le b$。

## 真实的径向分配

按距 $i$ 的最大范数距离从小到大加源。等半径的格站同步线性加入，取
$$
   \nu_i(k)=v_k\int_0^1s_k\!\left(
            v\mathbf1_{\{r<r_k\}}+t\,v\mathbf1_{\{r=r_k\}}\right)\,dt ,
           \qquad r_k=|k-i|_\infty .
$$
每个子表 $B$ 都有 $\nu_i(B)\ge q_B$，因为只对 $B$ 内各站作同一顺序的加入时总增量为 $q_B$，各次增量不会更大。定义 $P_D=D\setminus D_i$ 当 $D_i=D_j$，在底端则 $P_D=D$。这是一组不交分块，$k\in P_D$ 时 $d_{ijk}=\operatorname{diam}(i,j,k)\asymp r_D$，由切面避开锚点得到。于是
$$
 \begin{aligned}
   0\le \nu_i(P_D)-\sum_{A\subseteq P_D}q_A
             &\lesssim b^3/g_D+\eta^2 q_{D^+},\\
   S\ \le\sum_D W_D g_D^2\nu_i(D)
             &\lesssim\sum_D W_D g_D^2\nu_i(P_D).
 \end{aligned}                                                       \tag{5}
$$
首行中 $A$ 是 (4) 的小格胞。先取上方固定代数的节点 $B$，使它包含 $Q_{r_D}(i)$ 内一切源。因为锚点离各面有固定比例距离，或已到根，这总可实现。给 $P_D$ 的每个位置加入剂量时，所有先到源均在 $B$ 中，故
$$
                  \nu_i(P_D)\le q_B-q_{B\setminus P_D}.
$$
从 $B$ 沿链切到 $P_D$，由 (1) 的末式和各旁支荷的超可加，右侧至多为 $q_{P_D}+C\eta^2 q_{D^+}$。这里 $D^+$ 取在 $B$ 各所需的固定代祖先以上。再用 (4) 即得。次行对 $k\in P_D$ 只需将 $W_B g_B^2$ 按 $D$ 的祖先求和。由 (2)，$W$ 的逐层小幅增长可由 $g^2$ 的严格幂吸收。

[wire]: ../../20261211-ising-c4-09/rank/wire.md
