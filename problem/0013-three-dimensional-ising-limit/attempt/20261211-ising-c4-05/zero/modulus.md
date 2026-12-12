# 正实背景任意大时的复协方差

ising-05 · Lacia。有限图候选证明。直接回答 01 [消角稿 (1)][reduction]中正键、实场同号的部分。用该端[两层展开 (4)][ghost]和[随机删图 (1)–(2)][deletion]，以及 t13t [虚角系数序 (2)–(3)][coeff]。不要求给实场接自由鬼后仍在首根前。这里先取复协方差各项的模，再交换两个不交站集的求和。

## 结论

取有限零场二体铁磁 Ising 图 $G$，所有键非负。用公平先验的未归一配分
$$
            Z_D(z)=2^{-|D|}\sum_{\sigma_D}
                       \exp\{\sum_{ab\in E(D)}J_{ab}\sigma_a\sigma_b
                                                +z\cdot\sigma_D\}.
$$
$D$ 为诱导子图，场按保留站限制。缺站处的导数补零。令 $\Gamma_{ij}^D=\partial_i\partial_j\log Z_D$，$C^D_{ij}(w)=\Gamma^D_{ij}(\mathrm i w)$，$q_i^D(w)=-\mathrm i\partial_i\log Z_D(\mathrm i w)$。$h\ge0$，$w$ 实且逐站 $|w|\le v$，要求 $Z_G(\mathrm i t v)>0$ 对 $0\le t\le1$ 全成立。允许实场整体反号。则对任意两站，含 $i=j$，
$$
 \boxed{\qquad
       |\Gamma_{ij}^G(h+\mathrm i w)|
              \le E_{\pi_{h,w}} C^D_{ij}(w)
              \le C^G_{ij}(v).
       \qquad}                                                     \tag{1}
$$
$\pi_{h,w}$ 为下述概率，$D$ 随之抽取，与 $i,j$ 无关。还得到
$$
 \boxed{\quad
  \operatorname{Cov}_{\pi_{h,w}}(q_i^D(w),q_j^D(w))\ge0,\qquad
  |\Im\Gamma^G_{ij}|^2
    \le4\,V_{ij}(E_\pi C^D_{ij}(w)-V_{ij}),
 \quad}                                                             \tag{2}
$$
$V_{ij}$ 是首项协方差，$\Gamma^G$ 在 $h+\mathrm i w$ 读取。这里 (2) 的第一项是逐项序。即使 $w$ 有两种符号也成立。无虚部时 (1) 首个不等号取等。

## 两类分量的内部权

在同图的两份自旋上置 $S=(\sigma+\tau)/2$、$T=(\sigma-\tau)/2$。站上公平先验先以各半概率选 $S$ 或 $T$ 非零，再给非零者公平符号。键的总指数为 $2J_{ab}(S_a S_b+T_aT_b)$。对任意非负整数多标 $A$，以 $L$ 表有非零 $T$ 且由 $T$ 整数边接到至少一枚标的站集，零边的孤立标也留在 $L$ 中。定义
$$
 c(A,L)=2^{-|L|}
   \sum_n\prod_{ab\subset L}\frac{(2J_{ab})^{n_{ab}}}{n_{ab}!}.
$$
求和限于 $\operatorname{supp}A\subseteq L$、每站边整数和与 $A$ 同奇偶、$L$ 中每个正整数边分量含标的情形，含孤立站。$A=0$ 只有 $L=\varnothing$，费用一。权只读内部键，出边在这份展开中必须取整数零，余图仍是两份完整自旋。重要的是 $c$ **不含**任何归一配分。若用 [01 的 (4)][ghost]，须先把该处的零场配分比并回外因子。

写 $z=h+\mathrm i w$。两份场取 $h+\mathrm i w,-h+\mathrm i w$，展开 $e^{2h\cdot T}$，给
$$
 |Z_G(z)|^2
       = \sum_{A,L}\frac{(2h)^A}{A!}\,c(A,L) Z_{G-L}(\mathrm i w)^2 .
                                                                    \tag{3}
$$
除以左边得 $\pi_{h,w}$，$D=G-L$。左边至少为 $Z_G(\mathrm i w)^2>0$，纯虚场非零用绝对级数或 [09 有号域 (1)][signed]。这只要求 $h$ 同号。若 $h\le0$，每份留下的 $|A|$ 都为偶数。

两份场都取 $z$，插入 $2T_iT_j$。令 $e_i$ 为单位多标，$d_{ij}(K)=2c(e_i+e_j,K)$。两枚标位于同一分量，因为每个分量必须有偶数枚标。两标同站也按总次数二处理。于是
$$
          Z_G(z)^2\Gamma^G_{ij}(z)
                   =\sum_K d_{ij}(K) Z_{G-K}(z)^2 .               \tag{4}
$$
这是同一套内部权下的[删根恒等式][coeff]。所有诱导子图上有完全相同的 (3)、(4)，只限制可取的站集。

## 换序

按 (4) 逐项取模。用 (3) 展开每一份余图上的模平方，再先求和 $K$，得到
$$
 \begin{aligned}
 |Z_G(z)|^2|\Gamma^G_{ij}(z)|
  &\le \sum_K d_{ij}(K)|Z_{G-K}(z)|^2\\
  &=\sum_{A,L}\frac{(2h)^A}{A!} c(A,L)
           \sum_{K\subset G-L} d_{ij}(K)
                     Z_{G-L-K}(\mathrm i w)^2\\
  &=\sum_{A,L}\frac{(2h)^A}{A!} c(A,L)
                   Z_{G-L}(\mathrm i w)^2 C^{G-L}_{ij}(w).
 \end{aligned}                                                       \tag{5}
$$
外层标记不得留在 $K$ 中，这已由 $\operatorname{supp} A\subseteq L$ 和 $K\cap L=\varnothing$ 表示。若 $L$ 含 $i$ 或 $j$，内和为零。内层最后一次用的是纯虚角的 (4)。换序用各项非负。按 (4) 有 $C^D_{ij}(w)\ge0$，再由[虚角系数序][coeff]有 $C^D_{ij}(w)\le C^D_{ij}(v)\le C^G_{ij}(v)$。这证明 (1)。

按 [01 随机删图 (2)][deletion]或直接对 (3) 取两次 $w$ 导数，
$$
               \Re\Gamma^G_{ij}(z)
                     = E_\pi C^D_{ij}(w)-2 V_{ij}.
$$
该求导只用实角邻域非零。故 (1) 蕴涵 (2)。更明确地，令 $\gamma_D=\arg Z_D(z)$，从零虚部提升或任意选支。则
$$
 V_{ij}=\frac{\sum_K d_{ij}(K)|Z_{G-K}(z)|^2
                         \sin^2(\gamma_{G-K}-\gamma_G)}
                      {|Z_G(z)|^2}.                               \tag{6}
$$
这是 (4) 与 (5) 的差。它允许不同删根相位差跨越半圈。

## 逐方向与限制

(1) 给 $|a^{\mathsf T}\Gamma^G(z)b|\le |a|^{\mathsf T} C^G(v)|b|$，对实或复测试都可用。实场整组非负时，复场磁化沿实或虚方向的变化可在同一上盖域内按线段积分。有限图先扩到无限自由原格的固定有限窗，再传到实际磁切线的固定紧支有界体窗，使用磁矩收敛、Wick 指数上盖及各分母在极限不为零。后一项按 [09 有号域 (1)][signed]用 $Z_G(h)Z_G(\mathrm i v)/Z_G(0)$ 的相应归一值下盖。切线条件是正上盖窗 $v$ 严格在首根前，两测试可先取非负再分解。不声称 $\pi$ 本身有无需选择的连续极限。

[09 小角比较 (4)][mixture]还有 $\Gamma_{ij}(h)+C_{ij}(v)-G_{ij}$ 型上盖。本页的 (5) 给的是另一个中间量。若要从它获得前述加强，尚需比较 $E_{\pi_{h,v}} G^{G-L}_{ij}$ 与 $E_{\pi_{h,0}} G^{G-L}_{ij}$，或保留其它损失。混号实场下 (3) 的标记权可以变号，不能据此断言相同上盖。没有推导删图前后的模比对每一份 $K$ 都单调。

[reduction]: ../../20261211-c4-01-dilation-order/covariance/reduction.md
[ghost]: ../../20261211-c4-01-dilation-order/covariance/ghost.md
[deletion]: ../../20261211-c4-01-dilation-order/covariance/deletion.md
[coeff]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[mixture]: ../../20261211-ising-c4-09/mixture.md
[signed]: ../../20261211-ising-c4-09/signed.md
