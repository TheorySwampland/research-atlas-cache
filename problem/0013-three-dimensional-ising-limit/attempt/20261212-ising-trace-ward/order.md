# 有限面片的 FKG 格条件能保持到多大的强度

Lacia，`ising-trace`。取[整面翻转 (1)–(6)](flip.md)、[矩形分解 (1)–(5)](rectangle.md)及其上游候选。以下说 FKG 格条件均指对数超模。只要求正关联要弱一些，故另给一份用正关联的等价说法。

## 平面改权

取平面中边长 $L+1$ 的格方片 $B$，给定外部 $\omega$，用真面条件概率表 $\mu_B^\omega$。因[熵率 (2) 前](rate.md)的连续核，所有外部图样均可用且表严格正。$\zeta$ 是与 $\omega$ 相容的任意参考图样。令
$$
       \nu_{B,\lambda}^\omega(\xi_B)=
       \frac{e^{\lambda \mathcal F(\xi_B\omega,\zeta)}
                                  \mu_B^\omega(\xi_B)}
         {\sum_{\eta_B} e^{\lambda\mathcal F(\eta_B\omega,\zeta)}
                                  \mu_B^\omega(\eta_B)} .
$$
换参考不变。$\mathcal F$ 仅用固定原格真空中的
$f=\sum_{t\ge2}t E[D(0,t)\mid\xi]$。不在 $\nu$ 下重新计算 $f$。置
$$
       \lambda_L=\sup\{a\ge0:
              \text{每个 }\omega\text{ 及 }|\lambda|\le a,\quad
               \nu_{B,\lambda}^\omega\text{ 满足 FKG 格条件}\}.
$$
允许 $+\infty$。那么
$$
 \boxed{\begin{aligned}
       \lambda_L^{-1}
        &=\sup_{0<|i-j|_\infty\le L,\ \xi}
                  |A_{ij}(\xi)|/J_{ij}(\xi)\le C L,\\
       L\lambda_L\to+\infty
        &\quad\Longleftrightarrow\quad
                     n^6 C_{\rm tr}(n,0)\to0 .
 \end{aligned}}                                                       \tag{1}
$$
所以给任意固定常数 $a>0$，要看从某个 $L(a)$ 起，$\pm a/L$ 两份表是否都满足格条件，所有外部图样一致。只须在二幂 $L$ 上检验。另加[速度稿第 3 项](speed.md)的选择候选后，亦等价于完整 C。若 $\lambda_L\gtrsim L^{-1+\epsilon}$ 对某个 $\epsilon>0$ 成立，则给纯幂及 #13。

在给定除 $i,j$ 以外的全部面值后，四项对数交叉比的四分之一精确为
$$
                           J_{ij}+\lambda A_{ij}.
$$
这些量非负等价于格条件。确实按两组不交站的有序翻转，从逐格小方形望远镜即得任意两表的交叉不等式。用两种符号，立得首行。对数超模推出任意附加实单站场后仍正关联。反向只须在每次加场后要求两枚站的普通截断二点非负；令其余站场按所需符号趋无穷，即回到逐格条件。因此这条**允许任意实场**的二点正关联版本可完全替代格条件。

若 (1) 首行的上确界为 $o(L)$，以 $L=|i-j|_\infty$ 即得[矩形 (1)](rectangle.md)的 $d_L\to0$；反向对固定距离以下取有限个已有上盖，对余下距离用 $d_L$ 定义中的小量。上确界非减，所以二幂足够。若有上述幂增益，$d_L$ 有负幂，按[矩形 (2)–(5)](rectangle.md)得速度推论。

## 与真正改键的区别

在半空间仅取有限个位置，记 $Y=\sum_{(x,t)} tD(x,t)$。若用 $\lambda Y$ 真改键，面内图样的对数新增项为
$$
      \log E[e^{\lambda Y}\mid\xi],
$$
其一阶项才是 $\lambda E[Y\mid\xi]$。前者只要原格各键仍为正，就保持面边际及给定其它面站后的 FKG 格条件。后者有无同样性质需要另证。即使 $\lambda=a/L\to0$，在深度正比于 $L$ 的地方各键的实际改动可为常数量级；不允许先以固定有限高度作 Taylor 再宣称对所有尺度保留正性。

这里有同模型内的反测。将 $D$ 换为 $P_1-P_2$，其余完全相同，记阈值为 $\lambda_L^{\rm hor}$。则
$$
                     c/L\le\lambda_L^{\rm hor}\le C/L               \tag{2}
$$
对所有充分大的 $L$ 成立，且**每个方向分别**不能把固定下盖常数增到无穷大。下盖由[翻转 (3)](flip.md)。证上盖时若沿 $L_i\to\infty$ 有 $L_i\lambda_{L_i}^{\rm hor}\to\infty$，先取任意大固定 $K$，令 $n_i=\lfloor L_i/K\rfloor$。在[矩形 (3)](rectangle.md)中 $4l\le L_i$ 的全部档 $l$，可用
$$
                      b_l\le C\min(1,(\lambda_{L_i}^{\rm hor}l)^{-1})
$$
上盖，因为实际使用的三条并集直径至多 $4l$，并可照格条件证明逐格求和。这里 $b_l$ 只取那几种矩形。其余档仍用常数。代入该稿 (4)，对固定 $K$ 先送 $i$，逐固定比例的中段都趋零，早段按几何级数一致小，当 $j=1,2,3$ 时得
$$
         \limsup_i j n_i [P^{j n_i}f_{\rm hor}]\le C/K .
$$
在该稿 (5) 中另取周期比 $M$，而后令 $K$ 任意大再令 $M$ 趋无穷，违反[水平剪切 $S_{\rm hor}(6n)\asymp n^{-4}$](ratio.md)。这是 (2) 的上盖。交换第一、二水平轴保持正关联检验而翻转改权方向，因此单侧两门槛相同。整个证明仅用水平剪切也具有三次壳上盖与正反射平方，未使用它的散度能写成真迹梯度。
