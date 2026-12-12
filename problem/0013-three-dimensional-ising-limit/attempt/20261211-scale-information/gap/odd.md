# 奇投影的非线性误差按实际磁荷损失计

ising-04，Lacia。固定题定三维最近邻、单位耦合、临界零场无限自由格。采用[三标稿 (1)](triple.md)、[有号振幅 (2)–(3)][ampl]、[单站弱损失 (3)][weak]的原格计算及其候选前提。这里是实场证明。09 端另提用[复剂量和逐站排序的方法](../../20261211-ising-c4-09/projection/odd.md)，两法都从实际损失中支付高势站。

## 结论

有限实场 $u$ 支在 $B_r(o)$，$h=|u|$，$a=\sum h_i$，$r\ge1$。写
$$
    W_u=e^{\sigma(u)}/E_0 e^{\sigma(u)},\quad
    Q(u)=\lim_{|y|\to\infty}\frac{E_0[W_u\sigma_y]}{G(o,y)},\quad
    D(h)=a-Q(h).
$$
远荷按[有号图样 (1)–(2)][signed]读取。令 $\pi$ 为零场下给定 $P=\partial B_{Mr}(o)$ 的条件期望，$M$ 充分大固定。上标 $\mathrm o$ 表全部自旋翻号的奇部。有
$$
 \boxed{\quad
    \|\pi(\sigma(u)-W_u^{\mathrm o})\|_\infty
                     \le C g_r D(h),\qquad
    D(h)\ge c q_r Q(h)^2 a .
 \quad}                                                              \tag{1}
$$
实际带符号的荷差满足 $|\sum u_i-Q(u)|\le C D(h)$。在 $u=h\ge0$ 时该差恰为 $D(h)$。上盖无强度、密度、支撑点数限制。不将无限剂量用作线性项。

## 截取低势站

沿用[换壳稿](parity.md)的 $V_i,\mathcal T(h)=\sum_i h_i V_i$，令 $H=\sup_i V_i$，$b_i(h)=\partial_{h_i}Q(h)$。由 GHS，$b_i$ 在正锥非增且 $0\le b_i\le1$。另有
$$
 \begin{aligned}
   &\tfrac13\sum_i h_i(1-b_i(h))\le D(h)\le\sum_i h_i(1-b_i(h)),\\
   & c V_i\le 1-b_i(h)\le C V_i \quad(H\le \epsilon_0).
 \end{aligned}                                                       \tag{2}
$$
首行因 $1-b_i(\sqrt t h)$ 在 $t\ge0$ 为零点取零的凹函数，见[删图的完全单调性][del]，有限图上先除远腿二点再过两次极限，接着沿 $s h$ 积分。次行按[单站弱损失 (3)][weak]，说明其原格版本。$[t]\,(1-b_i(\sqrt t h))$ 由[一外腿四点 (1)][four]等价于 $V_i$，重复标记用自旋平方。三点直径的二点核与从该直径起的二幂和可比。完全单调性使一阶余项的大小至多零处二阶系数，由[一外腿六点 (2)][six]至多 $C V_i H$。若最小三标含 $i$，其余两标与 $i$ 付第二个三标核，得 $C V_i^2$。否则先积分最小三标中的两枚标记，留下的标记与 $i$、另一标付第二个核，得 $C H V_i$。导数极限只对固定有限表使用，所有系数来自零处的有限维解析商。

取小固定 $\epsilon>0$，只保留 $1-b_i(h)\le\epsilon$ 的站，得 $h'$。其余质量至多 $3D(h)/\epsilon$。声称
$$
               H(h')\le\epsilon_0,\qquad \mathcal T(h')\le C D(h).
                                                                     \tag{3}
$$
对任一有限表，势的全格上确界至多支撑站上确界的固定倍。取离目标最近的一枚支撑站，每个非空球放大二倍即可。若 $H(h')>\epsilon_0$，同乘 $\lambda\in(0,1)$ 使 $H(\lambda h')=\epsilon_0$。在支撑中取势至少 $c\epsilon_0$ 的站。由 (2) 及 GHS，该站原损失至少 $c'\epsilon_0$，与 $\epsilon$ 先取得充分小矛盾。再用 (2) 及 $D$ 逐站递增得 (3)。同时 $\mathcal T(h')\ge c q_r(\sum h'_i)^3$。若 $\sum h'_i\ge a/2$，就给出 (1) 的下盖。否则 $D(h)\ge c a$，用[有号图样][signed]的 $g_r Q(h)\le C$ 即可。

令 $u'$ 为 $u$ 的相应限制。沿任何 $|v|\le h$ 的逐站改场路径有
$$
      \partial_{v_i}\pi W_v=(\pi W_v)(E_v[\sigma_i\mid P]-E_v\sigma_i),
                  \qquad\|\partial_{v_i}\pi W_v\|_\infty\le Cg_r .
                                                                     \tag{4}
$$
用[任意实场相对密度][odds]，第一因子一致有界，第二因子用站与外壳的赔率比较。另有 $\|\pi\sigma_i\|_\infty\le Cg_r$。故去掉上述站的全部代价已至多 $Cg_r D(h)$，任意符号皆可。

## 对数奇部

以下只计算 $u'$，暂省撇号，有 $H\le\epsilon_0\le1$。记
$$
    L_\eta(s)=\log E_0[e^{s\sigma(u)}\mid \eta],\qquad
    R_\eta(s)=(L_\eta(s)-L_{-\eta}(s))/2 .
$$
$R_\eta$ 是实奇函数。$R_\eta'(0)=(\pi\sigma(u))(\eta)$。沿 $0\le s\le1$，由[三标 (1)](triple.md) 用场 $su$、包络 $h$，
$$
   |R_\eta'''(s)|\le Cg_r\mathcal T(h),\qquad
   |R_\eta(1)-R_\eta'(0)|\le Cg_r\mathcal T(h).                     \tag{5}
$$
这里的三阶是两份给定外壁的累积量之差，归一化已在对数内一起处理。令 $d_\eta=(\pi W_u^{\rm ev})(\eta)$，$p_\eta=\tanh R_\eta(1)$，则
$$
         (\pi W_u^{\rm o})(\eta)=d_\eta p_\eta,\qquad
         |d_\eta-1|\le Cq_r a^2,\quad
         |p_\eta|\le C g_r a,\quad |p_\eta|\le1/4.
$$
用[有号振幅 (2)–(3)][ampl]，或以 $M$ 足够大按任意实场赔率控制两边的边际密度之比。于是
$$
            |d_\eta p_\eta-R_\eta(1)|
                    \le C(g_r a)^3\le Cg_r\mathcal T(h).
$$
合并 (3)–(5) 并恢复被去掉的站，得到 (1)。在任意更远磁站配对时可先投影到 $P$，故[有号图样][signed]的荷上盖立即给出带符号的荷差结论。

[ampl]: ../../20261211-ising-kac-fold/amplitude.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比
[weak]: ../../20261211-ising-c4-09/polar/shell.md#一站弱损失
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性
[four]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[six]: ../../20261211-tangent-uniqueness/field/wedge/six.md
