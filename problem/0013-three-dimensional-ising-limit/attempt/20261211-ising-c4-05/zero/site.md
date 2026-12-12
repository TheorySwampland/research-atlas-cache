# 任意支撑的二阶磁荷响应

ising-05 · Lacia。条件证明。按[双标记递推 (1)–(6)](two.md)、[平均三点势 (1)–(2)](mean.md)及[三点能量与首根 (1)][energy]。这里直接取物理虚角的 Taylor 阶，允许两枚标记与所有源重叠。

## 原格

取非负有限角表 $v$，$F(v)$ 为首枚正根倒数。$J_3$ 是 $J$ 在原点的三次项，含通常的 $1/3!$。对任意格站 $i,j$，允许相同或不在角表正支撑内，记
$$
    \Pi_i(v)=\sum_{m\ge0} [g_{2^m}v(Q_{2^m}(i))]^2,\qquad
    B=F(v)^2+\Pi_i(v)+\Pi_j(v).
$$
若 $B$ 足够小，便有
$$
 \boxed{\qquad
    0\le\partial_i\partial_j (J-J_3)(v)
                  \le C B\,\partial_i\partial_j J_3(v).
 \qquad}                                                          \tag{1}
$$
且
$$
            \partial_i\partial_j J_3(v)
                \asymp L_{ij}(v):=\sum_k
                     g_{1\vee\operatorname{diam}_\infty(i,j,k)}^2 v_k .
                                                                    \tag{2}
$$
(2) 为[固定阶树式 (1)](tree.md)的三标签情形。左侧的非负差依[删图正系数][delete]。若写 $J_n$ 为齐次 $n$ 次项，对每个奇数 $n\ge3$ 还有
$$
        \partial_i\partial_j J_n(v)
           \le C (C B)^{(n-3)/2}\partial_i\partial_j J_3(v),          \tag{3}
$$
在 (3) 无需 $B$ 小，由齐次性可先缩放。

## 格点作叶

列出 $v$ 的全部活动站和标记站，每站再补一枚邻站，取并集，新增站放零剂量。于是最近邻距均为一。用[标记切分 (2)](anchor.md)作矩形树，锚点只取 $i,j$。所有 $\tau$ 小盒只含自己的站，不必变形。壁可直接经过源站。标记切分的[距离结论 (3)](anchor.md#整颗划归中心)左侧加一后仍成立，足以在 $s(A,D)$ 大于 $r_D$ 的充分大倍数时使用投影。因为非空盒 $r_D\ge1/3$，其余情形用收缩。叶上的中心站若在壁上，给壁读数直接取该站，没有未确定的内部变量。

各站质量取 $q_k=v_k$。此时[平均势 (1)](mean.md)的 $\mathcal E\le C F(v)^2$，由[三点能量稿][energy]的原格三次项下盖、单腿正分式和任意子窗的首根单调性直接得到。初始角表写成 $a$，给第 $k$ 叶用
$$
                1+\mathrm i\tan(t a_k)\sigma_k .
$$
这是逐站指数除以 $\cos(t a_k)$。故根的磁荷恰为 $J(t a)$。取 $T\ge1$ 满足 $T^2 B$ 足够小，使用[双标记稿](two.md)中的全系数绝对和。由单站项 $v_k^2\lesssim\mathcal E$，$\tan(t a_k)$ 的范数至多 $C T v_k$。叶矩形壁距该点至多一，叶奇部满足所需上盖，磁系数正是 $\tan(t a_k)$。偶偏差为零。含标记叶的 $r_D\asymp1$，一阶导数范数至多 $C T$。当 $i=j$，这枚叶的二阶导数范数至多 $C T^3 v_i\lesssim T^3 g_D L_{ii}$。因此[双标记稿 (5)](two.md#双标记)在叶仍成立。双标记相同时两枚单导数的乘积在 Leibniz 公式中计两次，常数已可吸收。共同链求和 $\sum g_D H_D\lesssim L_{ii}$ 的末尺度只用 $r_D\ge1/3$。

无标记归纳只用[平均势 (2)](mean.md)，单标记与双标记分别用两条锚点链，故[双标记稿 (5)–(6)](two.md#双标记)给
$$
          \left\|\partial_{a_i}\partial_{a_j}J(t a)\right\|
                               \le C T^3 L_{ij}(v).
$$
这里两次微分作用于 $a$，$t$ 的次数保持原齐次阶数。取 $T=c/\sqrt B$，三次以外各项至少五次，得到 (1) 和 (3)。$v=0$ 时直接成立。

## 实际切线及删源

对实际磁切线的任意正倍数取非负有界紧支体窗 $v,f,h$。用该场的 $g$ 定义
$$
  \Pi_x(v)=\sum_{m\in\mathbb Z}
                          [g(2^m)v(Q_{2^m}(x))]^2,\quad
  B=F(v)^2+\mathop{\rm ess\,sup}_{x\ {\rm 按}\ f(x)dx}\Pi_x(v)
                 +\mathop{\rm ess\,sup}_{x\ {\rm 按}\ h(x)dx}\Pi_x(v).
$$
若 $B$ 充分小，则
$$
 \boxed{\qquad
    0\le D^2(J-J_3)(v)[f,h]\le C B\,D^2 J_3(v)[f,h].
 \qquad}                                                          \tag{4}
$$
亦有对应的 (3)。取每胞剂量为格胞积分乘 $U_N$。任一含正 $f$ 质量的格胞可在其中选到满足本质上盖的点，$h$ 同理。固定有界正尺度区间内，$U_N g_{\rm lat}(N r)$ 向 $g(r)$ 一致收敛，格球可收入所选点周围大两档的二幂球，同档重叠有界。大半径尾用总质量及滑动下幂，小半径尾用 $\|v\|_\infty$ 和 $g(r)\lesssim r^{-\beta}$。格距倒数尺度的贡献包含在小半径尾内，合计至多 $C_{v,X}\eta^{6-2\beta}$ 于物理半径 $\le\eta$。故所有有关格站的 $\Pi_i$ 同时至多为所定上盖的常数倍加 $o(1)$。首根倒数由紧开收敛和实零点传递，固定阶及所用导数的磁荷传递按[切线稿](limit.md)。带非负方向求和后得 (4)。

若 $f+h\le v$，取 $\Delta_{f,h}J=J(v)-J(v-f)-J(v-h)+J(v-f-h)$。沿两个独立剂量参数积分，(4) 给
$$
             0\le\Delta_{f,h}(J-J_3)\le C B\,\Delta_{f,h}J_3 .
$$
两窗支撑不必分离。对 $f\le v$ 的单差，在上述 $B$ 的第二标记使用整个 $v$ 时，也可将 (4) 沿径向再积分求得。若只愿检查一枚标记的 $\Pi_x$，可用[平均势 (4)](mean.md)及[一枚标记增量](dilute.md#按叶使用次数取绝对和)的单标记版本，在叶另计 $\partial_{a_i}(\tan(t a_i)-t a_i)$ 的 $C T^3 v_i^2$，即得
$$
        0\le D(J-J_1-J_3)(v)[f]
                    \le C\left(F(v)^2+\mathop{\rm ess\,sup}_{f}\Pi_x(v)\right)
                                                             DJ_3(v)[f].
$$
这里右侧括号须充分小。确实 $DJ_3(v)[\mathbf1_i]\asymp\sum_{j,k}g_{1\vee d_{ijk}}^2 v_jv_k\asymp\Pi_i(v)$，由二幂层及 (2) 得到。上式沿一次削减积分即可给单差。

[energy]: ../../20261211-ising-c4-09/limit.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
