# 柱图读数的一致伸缩模与有号盒的分离

**条件证明，ising-05。** 用[相对幂模 (1)](relative.md)、[任意压力和闭柱 (2)–(5)](weak.md)、[有号盒统一分离 (1)–(4)](oscillate.md)及其上游。本文的伸缩参数 $t$ 是格半径乘 $e^t$，$T_tX$ 在伸缩后仍将高斯探针方差归一为一。全体实际切线 $\mathcal K$ 取弱拓扑。

## 在同一档测量

令 $\mathcal G_1$ 含下列两类关于 $X$ 的实函数，周期固定为一。

* $X\mapsto\mathcal C_X(u)$，$u$ 是最高值为零的任意上半连续壁，允许取 $-\infty$。
* $X\mapsto\mathcal C_X^*(\mu)$，$\mu$ 是任意质量 $c_0$ 的环面非负测度。

则 $\mathcal G_1$ 在 $C(\mathcal K)$ 中紧，且
$$
       \sup_{G\in\mathcal G_1}|G(T_tX)-G(X)|
                        \le C\min(1,|t|^\beta).                    \tag{1}
$$
紧性是联合连续性的结果。固定 $u$ 或 $\mu$ 时，若 $X_j\to X$，从实现 $X_j$ 的格距列逐个取足够晚的一项，同时逼近 $X_j$ 及该读数。用[闭柱稿 (2)、(4)](weak.md)在对角列上得连续性。参数变化时，压力用该稿 (1) 的统一模。柱集在固定截深下用该稿 (4) 证明中的 Hausdorff 幂模，截深尾一致消失。参数空间都紧，故映入 $C(\mathcal K)$ 仍紧。

为证 (1)，取 $R_j\to X$。令 $P_j\to\infty$ 且 $P_j=o(R_j)$，$a_j,b_j$ 分别为 $R_j/P_j,e^t R_j/P_j$ 的最近整数。取同一份闭柱图的逐胞最高逼近 $f_j\le0$，有 $\max f_j=0$。由[周期相对幂模](relative.md)，
$$
 \left|P_j^{-3} b_{P_j,a_j}(-f_j)-P_j^{-3} b_{P_j,b_j}(-f_j)\right|
                  \le C\min(1,|\log(a_j/b_j)|^\beta).
$$
确实两份归一值都至多为固定常数，因周期内接半宽至多 $P_j$。全零图直接用零。送极限用[格距连续性](../../20261211-tangent-uniqueness/transport/mesh.md)和[闭柱稿 (4)](weak.md)即可。对压力用[共轭 (5)](weak.md)取同一个测试集的上确界，线性项不随切线改变，得到 (1) 的另一半。

## 允许任意参考尺度

令 $\mathcal G$ 在 $\mathcal G_1$ 之外，再加入以下读数及它们沿 $T_s$ 的任意实平移。

* 对任意非零紧支非负 Lipschitz 高度图，取有限支撑负洞或正柱的对数容量。
* 对任意非平的有限值连续周期壁，取最高值移至零后的负洞对数容量，或最低值移至零后的正柱对数容量。

可任意减常数，每个读数在 $\mathcal K$ 上的振幅有统一上盖，由[柱并 (2)](../hull.md)和[负洞 (5)](../cavity.md)对同一粗格图的各倍率先作比较。读数族 $\mathcal G$ 仍满足 (1) 的伸缩模，直接用[相对幂模](relative.md)和上段的共同粗格逼近。对于周期正柱读数，从最低值平移到最高值的换算只需[周期稿 (2)](period.md)，得到的极限非零可直接用正柱的体积下盖。这里不主张放开参考尺度后仍关于 $X$ 的弱拓扑等度连续。

## 有号读数的代价

令 $A_P$ 为[有号悬浮稿](oscillate.md)的对数配对。对任意非定常 $X$，取该稿 (4) 的 $0<l\le\min(1,l_0)$。每个正整数 $m$ 有一份 $P$，使下述结论成立。若存在 $G_i\in\mathcal G$、有限实系数 $w_i$ 及常数 $b$，满足
$$
       \sup_{0\le u\le1}
          \left|A_P(T_{lu}X)-b-\sum_i w_i G_i(T_{lu}X)\right|
                         \le c_*/(2\pi),
$$
则
$$
                \boxed{\qquad\sum_i|w_i|\ge c(m/l)^\beta.\qquad}    \tag{2}
$$
把 $[0,1]$ 剖分成 $m$ 等份，逐份减去 $G_i$ 在左端的值，用 (1) 得
$$
       \left|\int_0^1 G_i(T_{lu}X)\cos(2\pi m u)\,du\right|
                           \le C(l/m)^\beta .
$$
选 $P$ 使有号读数的同一积分至少为 $3c_*/(2\pi)$，由[统一分离 (4)](oscillate.md)可行。三角不等式即得 (2)。同样的证明用于两枚相距 $l$ 的反号读数，可只算两点的有限差。固定模板容许任意增长的系数时，(2) 并未排除逐份反演。

最后，对固定周期的 $\mathcal G_1$，甚至不用先得到非定常轨道。设 $\mathcal H\subset C(\mathcal K)$ 是任意等度连续族。若 C 失败，则
$$
       \boxed{\quad \sup_P\inf_{F\in\mathcal H}
                         \|A_P-F\|_\infty\ge c_* .\quad}             \tag{3}
$$
确实全实格半径的方差一格胞律随半径连续，尾部相对紧。$\mathcal K$ 是嵌套紧连通集的交，故连通。由[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)和 C 失败，$\mathcal K$ 不止一点，所以任意接近的不同点都存在。对这样的两点取[统一分离 (1)](oscillate.md)的模板，$A_P$ 两值差至少 $2c_*$，而 $\mathcal H$ 的两值差一致趋零，得 (3)。

因此在所引用候选前提下，C 等价于存在固定有限 $M$，使 (3) 左边对
$$
             \mathcal H=\{b+\sum_i w_i G_i:
                   G_i\in\mathcal G_1,\ \sum_i|w_i|\le M\}
$$
严格小于 $c_*$。C 成立时常数已足够，反向用紧性和 (3)。在非定常分支上，(2) 量化了即使允许所有尺度模板仍要付的费用。这里没有构造所需的一致低费用逼近。
