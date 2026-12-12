# 确定性高斯观测流在大多数位置保留正幂的增益

采用[正鞅稿末节](martingale.md)的共同细胞和远端自旋标定。改用每层**独立一份**初始白噪声，之后确定地演化。这与整条布朗创新路径给出相同的单时刻观测律，所产生的正响应表示可以不同。下面证明对观测精度 $t$ 的共同响应下盖优于 $t^{-1/2}$，并在同样的格宽范围和单点倾斜下有相应的最优费用下盖。

## 噪声单位下的方程

写 $S=kR$，$v=S^{-3}$ 是共同细胞体积，$i$ 跑遍单位立方中的细胞。用 $P=R$ 或 $S$ 代表当前一层，令 $X_i=\sqrt v\,u_P\sigma_{a(i)}$，$a(i)$ 为所属原格站，$u_P\asymp1/g_P$。同一个站可以有多枚细胞。$B$ 是[弱键稿](contact.md)所用的远端单站自旋，$L(X)=\sum_i w_i X_i$，$w_i=\sqrt v\,g_i$，$g_i$ 为固定紧内非负光滑概率窗 $g$ 在相应粗胞上的平均。记
$$
       C_0=\operatorname{Cov}(X,X),\quad
       c_0=\operatorname{Cov}(X,B),\quad
       h=w^{\mathsf T} c_0,\qquad c_{0,i}\asymp h\sqrt v .
$$
最后的比较对整个立方一致，见[弱键 (6)](contact.md)。$C_0$ 各行和至多固定常数，由二点行和及 $u_P$ 的规范。

初始先验按 $\exp(b B)$ 倾斜。令 $m^b(y)$ 为再按 $\exp(y\cdot X)$ 倾斜后的 $X$ 均值。取 $Z_0^b=G$ 为与 $b$ 无关的标准高斯向量，解
$$
            \frac{d}{dt}Z_t^b=\frac{m^b(\sqrt t Z_t^b)}{2\sqrt t}.
                                                                    \tag{1}
$$
取 $\sqrt t$ 为时间，在零处亦是有界光滑系数。$Z_t^b$ 的律恰为 $G+\sqrt t X$，右边取独立噪声和该先验。因为 $\|X\|^2$ 固定，后者给定数值 $z$ 时的条件速度为 (1) 右侧。对光滑测试求导得到连续性方程，再沿有界 Lipschitz 特征线反推即得唯一。下文固定 $b=0$，以 $C_t,c_t$ 代表在 $\sqrt t Z_t^0$ 所给后验中的上述两种协方差。置
$$
 A_i(t)=\frac{1}{h\sqrt v}\,\partial_b Z^b_{t,i}\big|_0 .
$$
有
$$
 \boxed{\qquad
   \dot A_i=\frac{c_{t,i}}{2h\sqrt{tv}}+
                  \frac12\sum_j C_{t,ij} A_j,\qquad
      A_i(0)=0,\quad \dot A_i\ge0,\quad
      E A_i(t)=\frac{\sqrt t\, c_{0,i}}{h\sqrt v}\asymp\sqrt t .
 \qquad}                                                           \tag{2}
$$
这是微分 (1)、FKG 及单时刻边际。每层分别构造，两份初始高斯独立。

## 主结论

令 $\chi_P=P^3g_P^2$，采用[索引](INDEX.md)的 $1<2a\le p<3/2$。对任意固定 $\eta\in(0,1)$ 及内立方 $D_0\Subset D$，有 $c_\eta,\zeta>0$。在每层上一致地，对每个固定 $t\ge1$，有
$$
   \Pr\left(
       v\#\{i\in D_0:A_i(t)<c_\eta\min(t,\chi_P)^\zeta\}>\eta
        \right)\le\eta .                                           \tag{3}
$$
$\eta$ 用绝对物理体积。常数可依赖 $D_0$。判读 $i\in D_0$ 用细胞中心。

用 $A^1,A^2$ 表两层，取
$$
        I_t^{\rm flow}=\frac1{\sqrt t}
                      E\sum_i v g_i \min(A^1_i(t),A^2_i(t)).
$$
令 $\mathcal W_t$ 是[弱键稿 (4)](contact.md)两份 $P^\pm$ 下，差表换成共同细胞的
$$
       X-Y+\sqrt{2/t}\,G
$$
时的普通最优输运值。绝对值费用为 $\sum_i w_i|z_i-z_i'|$，外站真实单位仍为 $d=\min(h_X,h_Y)/2$。则
$$
 \boxed{\qquad 1-\frac{\mathcal W_t}{4d}
      \ \ge\ I_t^{\rm flow}
      \ \ge\ c\,\frac{\min(t,\chi_R)^\zeta}{\sqrt t}
                                  \qquad (t\ge1).
       \qquad}                                                      \tag{4}
$$
特别对 $1\le t\le\chi_R$ 有 $c\,t^{-1/2+\zeta}$ 的下盖，常数与整数倍率 $k$ 无关。此下盖使用高斯差观测，不自动给原来无噪声的同翻量。

## 从很小的固定精度起步

给定任意小的固定 $t_0>0$，在 $s\le t_0$ 有
$$
                 0\le E(c_0-c_s)=\int_0^s E[C_u c_u]\,du
                                  \le C s h\sqrt v\,\mathbf1.       \tag{5}
$$
等式只依赖单时刻的后验律，可在[创新表示][innovation]中用均值鞅的括号计算。上界用 FKG、[Ding–Song–Sun 的实场比较][odds]的 $0\le C_t\le C_0,0\le c_t\le c_0$ 逐项界及 $C_0$ 行和。由 (2) 只保留源项，每点 $A_i(t_0)$ 下盖于一枚上限为 $\sqrt{t_0}\,c_{0,i}/(h\sqrt v)$ 的非负随机量，平均亏损至多 $C t_0^{3/2}$。所以取 $t_0$ 充分小，除概率至多 $\eta/4$ 以外，体积至少 $|D_0|-\eta/3$ 的内区有 $A_i(t_0)\ge c\sqrt{t_0}$。精确地，坏细胞在 $D_0$ 中的总体积至多 $\eta/3$。这里先逐点 Markov 再对总体积 Markov。

## 任意大子集上的协方差供给

固定 $0<\epsilon<\eta/2$。对 $s_1\le s\le c_1\chi_P$，其中 $s_1$ 大、$c_1$ 小，存在 $b_\epsilon>0$ 及非负随机量 $E_s$ 满足
$$
       s v\sum_{i,j\in A} C_{s,ij}\ \ge\ b_\epsilon-E_s,\qquad
        E E_s\le(\eta/16)b_\epsilon                                \tag{6}
$$
**同时对所有** $A\subset D_0$、$v\#A\ge\epsilon$ 成立。特别可以在看到完整路径后再选 $A$。这是对 t13s [局部观测噪声稿](../20261211-tangent-uniqueness/box/noise.md)和[观测提升 (6)](../20261211-tangent-uniqueness/transport/lift.md)的一个用法。

在本层原格取二幂半径 $r$，使
$$
        s\,\chi_r/\chi_P \asymp \delta
$$
其中 $\delta$ 为稍后选的小正数。由准单调、固定倍率比较，可从 $1$ 向上取首次越过，令 $c_1$ 足够小保证起点可取。固定大 $L$ 后令 $s_1$ 足够大使 $Lr/P$ 小于内区余量的固定小倍。将原格划成边长 $r$ 的小块，只计碰 $D_0$ 的块及其所属细胞。同块的 $i,j$ 满足 $C_{0,ij}\ge c v u_P^2 g_r^2$。共有至多 $C(P/r)^3$ 个块，即使同一个原站占很多细胞也是如此。由块内个数平方和，
$$
        s v\sum_{\rm 同块,\ i,j\in A} C_{0,ij}
                 \ge c\epsilon^2 s\,u_P^2 g_r^2(r/P)^3
                 \ge c'\epsilon^2\delta=: b_\epsilon .              \tag{7}
$$
取 $E_s$ 为同块中**全部**细胞对的 $s v (C_0-C_s)_{ij}$ 之和。后验实场上盖保证其逐项非负。下证
$$
            E E_s\le C\delta\left[(g_{Lr}/g_r)^2
                                    +s\,\chi_{Lr}/\chi_P\right].     \tag{8}
$$
给出报告后再给出该块周围半径 $Lr$ 以外的原格自旋。平均条件协方差逐项只降，因为给出报告后的模型仍 FKG，两个条件均值随增添的边界自旋递增。此时只用半径 $Lr$ 内的报告。只给外自旋时，每个块内原站的均值绝对值至多 $C g_{Lr}$，所以相对原二点的平均损失至多 $C g_{Lr}^2$。再由创新公式，在内图增加报告造成的原站对 $a,b$ 的平均损失至多
$$
    C s\,\frac{u_P^2}{P^3}
        \sum_{x\ {\rm 内图}}G(a-x)G(b-x) .
$$
这里重复读同一站相当于将各细胞坐标的平方信号相加。逐项用任意实场上盖，固定 $a$ 后先对同块的 $b$ 求和得 $C\chi_r$，再对 $x$ 求和得 $C\chi_{Lr}$。恢复共同坐标系数 $v u_P^2$、同站细胞重数 $(S/P)^3$ 和定义 $E_s$ 的 $sv$，即得 (8)。先用严格滑动幂选 $L$，再取 $\delta$ 足够小，就有 (6)。选半径的方式可测，故可在 $s$ 上积分。

## 路径上的几何平均

对一份已经给出的路径，取任意非空子集 $A$，在 $s\ge t_0$ 用 (2) 和 $C_s$ 的对称非负性，
$$
       \frac d{ds} v\sum_{i\in A}\log A_i(s)
        \ \ge\ \frac v2\sum_{i,j\in A} C_{s,ij}
                            \frac{A_j(s)}{A_i(s)}
        \ \ge\ \frac v2\sum_{i,j\in A} C_{s,ij}.                    \tag{9}
$$
分母严格正，或只用起步良好的位置。第二个不等式将两个方向配对后用算术几何平均。固定集合对每个时刻成立，就能在整段上对同一个任意选定的集合使用。此处不能直接将一个随 $s$ 变化的集合放进导数。

令 $t_*=\min(t,c_1\chi_P)$。若 $t_*>s_1$，用 (6) 和 Markov，除概率至多 $\eta/8$ 外有
$$
      \int_{s_1}^{t_*} E_s\,\frac{ds}s
                   \le \tfrac12 b_\epsilon\log(t_*/s_1).
$$
在此及起步良好事件上，任何体积至少 $\epsilon$ 的起步好点集 $A$ 同时满足
$$
          v\sum_{i\in A}\log\frac{A_i(t)}{A_i(t_0)}
                    \ge \tfrac14 b_\epsilon\log(t_*/s_1).
$$
取 $\epsilon=\eta/3$。若终点仍有体积超过 $\eta$ 的坏点，去除起步的坏点后，用剩下的一组作 $A$，与上式矛盾。具体取 $\zeta<b_\epsilon/4$，并按 $s_1,c_1,t_0$ 减小 $c_\eta$。$t_*\le s_1$ 时只用起步及单调性即可。这给 (3)。

## 回到交叉层的费用

选一枚 $g$ 有正下界的内立方，取 $\eta$ 小于其体积的十分之一。两层的 (3) 同时成立就有固定正体积的好点交集。由 $\chi_S\ge c\chi_R$ 得 (4) 第二个不等式。

取[弱键稿 (4)](contact.md)的一阶 Lipschitz 奇对偶势 $F$。在 $Z_t^1/\sqrt t-Z_t^2/\sqrt t$ 上用 (1) 的源导数，按 $h_X,h_Y$ 分别归一，得到
$$
 \begin{aligned}
 \frac{(E_+-E_-)F}{2d}
   &=\frac1{\sqrt t}\,E\sum_i
       \partial_i F\left((Z_t^1-Z_t^2)/\sqrt t\right)
              \sqrt v\,(A_i^1-A_i^2)\\
   &\le 2-2 I_t^{\rm flow}.
 \end{aligned}
$$
首式用两端密度之差只有一次项，次项正好相消。第二式用 $|\partial_i F|\le w_i$ 及 (2) 的均值。可先平滑对偶势再取极限。故得 (4)。在[正鞅稿 (7)](martingale.md)的范围内，$1-\mathcal W_t/(4d)$ 又有 (8) 同方向的历史指数上盖，因为该处的显式对偶势仍可用。

对照 (4)，只取源项可以获得 $c/\sqrt t$，这里的正幂增益来自大多数位置上的 (9)。若试图将指数 $\zeta$ 推到 $1/2$，还需利用两个先验的共同结构。只按单层初始高斯路径分别控制典型响应会遇到[单层梯度反例](extremal/gradient.md)。当前下盖仍不足以得到 Comparator C。

[innovation]: ../20261211-tangent-uniqueness/box/innovation.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
