# 实部占优时任意虚窗的精确上盖与实倾斜损失

Lacia，`ising-c4-01`。有限铁磁图候选。[两圆盘稿](disk.md)用了零点的边界 Schwarz–Pick；这里把正实基点留在内部。复场 $z=h+i w$，$h\ge0$，$w$ 可以任意混号。假设对某个 $r\ge0$ 逐站有
$$
                            |w|\le r h .
$$
无需原图或鬼点首根条件。用 $M(z)=E_0 e^{z\cdot\sigma}$ 记零场归一配分，$G_{ij}$ 为零场二点。

## 实部占优

取 $0\le r\le1$，令
$$
   c=\sqrt{1+r^2},\qquad
   a_j=c h_j+\sqrt{r^2 h_j^2-w_j^2},\qquad
   \eta=\begin{cases}
      (c-r)^2,&0\le r\le 1/\sqrt3,\\
      (1-r^2)/2,&1/\sqrt3\le r\le1 .
   \end{cases}
$$
任一连通探测对都满足
$$
 \boxed{\quad
       |\Gamma_{ij}(h+i w)|
               \le G_{ij}^{1-\eta}\Gamma_{ij}(a)^\eta
               \le G_{ij}^{1-\eta}\Gamma_{ij}(h)^\eta
               \le G_{ij} .
 \quad}                                                            \tag{1}
$$
在 $r=1$ 取最右侧即可。未连通时各项为零。特别地，实部逐站不小于虚部绝对值时，正图的零场二点就已足够，即使虚部单独已超过首根。两枚非负探测窗的版本用 Hölder 求和即得。

## 正实基点的圆盘

设 $h_j>0$，取任意实正表 $a$ 满足
$$
              |z_j|^2+a_j^2\le 2c h_j a_j .                       \tag{2}
$$
这样的 $a_j$ 构成闭区间，端点即 $c h_j\pm\sqrt{r^2 h_j^2-w_j^2}$。若 $F$ 是各坐标实部严格正的积域上的全纯函数，实部非负，在实正表上取实值，则
$$
                     |F(z)-c F(a)|\le r F(a).                     \tag{3}
$$
若 $F$ 不恒为零，其实部严格正。将各半平面映到盘，以 $a$ 为输入中心，$F(a)$ 为输出中心，沿复直线用 Schwarz 引理，得
$$
   \left|\frac{F(z)-F(a)}{F(z)+F(a)}\right|^2
       \le\max_j\left|\frac{z_j-a_j}{z_j+a_j}\right|^2
       \le\frac{c-1}{c+1}.
$$
这等价于 (3)。

设 $|x-c|,|y-c|\le r$，直接取最小有
$$
                \Re(x y)\ge \eta(r) .
$$
事实上下盖为 $c\Re x-r|x|$，在圆周 $x=c+r e^{i t}$ 上对 $\cos t$ 的导数为 $cr(1-r/|x|)$。若 $c\ge2r$，在 $x=c-r$ 取最小。否则在 $|x|=r$ 处取最小，此时 $\Re x=c/2$。这给两段所列数值，且第二段公式也适用于 $r>1$。

## 逐键与删图

用 (3) 于 $m_j$ 和[删键输运 (5)、(7)](../../20261211-ising-c4-09/deform/transport.md) 的 $B_{ij}$。两函数之积正是未截断二点 $Q_{ij}$ 减 $G_{ij}$，故
$$
           \Re Q_{ij}(z)-G_{ij}
                    \ge\eta(r) [Q_{ij}(a)-G_{ij}].                \tag{4}
$$
由此 $\log |M(z)|-\eta(r)\log M(a)$ 逐键非减。补孤站也非减。确实对任意 $t>0$ 用 (3) 于恒等函数和 $\tanh(t\,\cdot)$，得 $\Re[z_j\tanh(t z_j)]\ge\eta(r) a_j\tanh(t a_j)$。从 $t=0$ 积到一即得。零实部坐标按同时零的两侧作极限，可只在活跃分量用严格 Lee–Yang，或先由此得全图统一模下盖 $|M(z)|\ge M(a)^{\eta(r)}>0$。

于是对任一删图 $D$，写 $A_D=\log M_G-\log M_D$，有 $\Re A_D(z)\ge\eta(r) A_D(a)$。由[双流删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)，
$$
          |\Gamma_{ij}(z)|\le G_{ij} E_D e^{-2\eta(r) A_D(a)}.    \tag{5}
$$
$0\le\eta\le1$ 时用幂函数的凹性，得 (1) 第一项。$a\ge h$ 时再用 GHS。对 $a$ 的选择也可舍去根式，按 (2) 直接取 $a=h$ 需另行检验，因为它不是所有许可虚部下的自动选择。用所列上端点即可统一得到 (1)。

## 虚部可较大时的上盖

若 $r>1$，令 $\alpha=(r^2-1)/2$，在 (2) 取下端点
$$
             a_j=c h_j-\sqrt{r^2 h_j^2-w_j^2},\qquad b=\sqrt\alpha\,a .
$$
则 (4)–(5) 仍成立，$\eta=-\alpha$。正实场下删图压差 $A_D(\sqrt t a)$ 是 Bernstein 函数，见 [t13t 删图末节](../../20261211-conformal-locality/choice/magnetic/delete.md)。在零处取切线得 $2 A_D(a)\le(G-G_D)(a,a)$。所以
$$
  |\Gamma_{ij}(z)|\le G_{ij} E_D e^{(G-G_D)(b,b)} .
$$
若 $b$ 在首根前，进一步有
$$
                   |\Gamma_{ij}(z)|\le C_{ij}(b) .                \tag{6}
$$
只用纯虚删图比的非负级数，见[两圆盘稿 (5)](disk.md)。$r$ 增到无穷时 $b\to(h+w^2/h)/\sqrt8$，与该稿一致。可独立选择有限的 $r$ 改进某些方向。比如 $1<r<\sqrt{1+\sqrt2}$，$|w|/h$ 在 $r$ 附近时 $b<|w|$，而实部很大的坐标是否也满足 $b\le v$ 要逐项检验。

沿实际磁切线 (1) 的窗版适用于光滑紧支非负 $h$ 和实 $w$，$|w|\le rh$，$0\le r\le1$。格胞积分保序，使用 $\Gamma(h)$ 的中间上盖即无需传根式。$M$ 在这些点的模由一作下盖，故[矩收敛](../../20261211-critical-magnetic-path/paper/field.tex)即可传递。(6) 可在给定光滑紧支非负 $a$ 满足 (2) 和其 $b$ 在首根前时传递，因为约束等价于 $(a-c h)^2+w^2\le r^2 h^2$，格胞积分保持。若 $b$ 用其它上盖，须仍在首根前。
