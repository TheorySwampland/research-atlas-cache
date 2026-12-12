# 从任意短的长度带生成质量波

Lacia，ising-max-02。任一实际磁切线及正质量，用 12 [有限自旋稠密 (1)–(7)][finite]（Git blob bb8b5d8b90b8）、[短带系数 (1)][sieve]（1f35f94c4d38）所用的增广网及候选前提。重点复用前一稿中同轴虚拟长度的证明。另在最后一节用 t16w [单轴标量 (1)–(4)][scalar]。

## 原长度带

写 $L_r=\mathbf1_{\Lambda\le r}\mathcal K$，$\Lambda$ 是内部真长度，$\mathcal K$ 不含真空。则对任何 $\epsilon>0,\ r>0$，
$$
 \boxed{\qquad
      L_r=\overline{\operatorname{span}}\{
          \cos(tM)u:\ u\in L_a,\quad
              0<a<\epsilon,\quad |t|+a<r\}.
       \qquad}                                                       \tag{1}
$$
所以对 $0<a<r$ 也可固定初始带 $L_a$、取所有 $|t|<r$ 再与 $L_r$ 取交，只作稠密检测。这个后说法不保证逐枚测试支在 $L_r$。$M$ 表真实内部质量。没有将 $e^{itM}$ 作为传播波。

为核对所需的改动，把 (1) 右边记为 $D_r$，取右连续化
$\widetilde D_r=\bigcap_{s>r}D_s$。有 $D_r\subset\widetilde D_r\subset L_r$，且 $r<\epsilon$ 时 $D_r=L_r$，用真长度在正轴无原子。由余弦积化和差，
$$
      \cos(tM)\widetilde D_r\subset\widetilde D_{r+|t|}.
$$
楔内部共轭保持这些空间。全并的闭包约化质量。

按 12 有限自旋稿的「长度的另一个谱族」段，全并的闭包仍为 $\mathcal K$。这里逐条说明为何可用。任意共同有限谱波的一枚普通角行在光轴坐标上展成
$$
        \sum_{\nu=0,1;\ p,q} k^\nu (2b)^{-p} E^q w_{\nu,p,q}.
$$
每个内部系数 $w$ 乘 $\chi_h(M)$ 后属于 $L_h$，其中 $\chi_h$ 是频宽 $h$ 的偶 Gevrey 窗，按 12 短带系数稿 (1)。只用 $h<\epsilon$，这些波已经在 $D_h$。在正紧质量段撤窗，因全并闭包约化质量，故原系数在每个这样的段都属于它。在与质量同时截紧的正能壳上按 12 原稿或 t16x [全角图 (4)–(6)][whole]的绝对和恢复外波。去截断、对普通角求和，最后用共同有限谱波稠密即得断言。

因此 $\widetilde D_r$ 给一枚虚拟长度 $\Lambda_*$。逐一对照 12 的虚拟图论证。

* 它有原稿 (2) 的余弦传播、反酉实性和 $\mathbf1_{\Lambda_*\le r}\le\mathbf1_{\Lambda\le r}$。
* 在原稿 (4) 的每个单项，以 $w_h=\chi_h(M)w$ 入半圈，所用的是 $\Lambda_*\le h$。在此只需先令 $h<\epsilon$。与横向半径 $h$ 合用，起始半径仍是 $\sqrt2h$。原稿 (5) 及其前一步 $J_0$ 平均只用余弦传播。
* 原稿 (3) 的图在实轴端点用全角图的实壳绝对和，先 $h\downarrow0$ 后撤去负幂正则化。其余量不含 $\epsilon$。反向波、时间窗与原来完全相同。故其 (6) 仍给 $Q_*=b(Y^2+\Lambda_*^2)$ 的真谱上端不超过反向波的平方根指数率之平方。
* 同轴推进不动内部空间，故原稿 (7) 仍给 $q_v^*(n)\le q_v(n)$，这里右侧为真实单轴谱上端。对所有共同有限谱 $v$ 使用，再用 12 [单轴锐带 (1)][sharp]，得 $Q_*=Q$ 及 $\Lambda_*=\Lambda$。

故 $L_s=\widetilde D_s\subset D_r$ 对 $s<r$。再以正轴无原子撤去余量得 (1)。不需要在长度轴预设偏微分方程的唯一延拓。

## 系数全零的版本

(1) 在翻号奇内部逆权直积分上也成立，先逐切线，再以有理时间及有理门槛取可数闭张成即可。按[锥读数 (1)–(3)](trace.md)，$B<\infty$ 时设 $N_r=L_r\ominus\mathbb C z_r$，否则 $N_r=L_r$。有
$$
 \boxed{\begin{aligned}
      N_r=\overline{\operatorname{span}}\{&
          \cos(tM)u,\quad (\cos(tM)-1)v:\\[-2pt]
          &u\in N_a,\quad v\in L_a,\quad
              0<a<\epsilon,\quad |t|+a<r\}.
 \end{aligned}}                                                      \tag{2}
$$
若 $B=\infty$，直接用 (1)。否则相容泛函 $c$ 由 $z_a$ 给出，且 $c(\cos(tM)v)=c(v)$，由标量纤维稿 (3) 前的余弦等式。故右边在 $N_r$ 内。取 $t=0$ 已有全部小带的核。模掉右边，(1) 中所有生成元均可换成其初值。这些小带的并模掉系数核后至多一维，因为带嵌套且同一个 $c$ 在各带非零。由 (1) 的稠密性即得等式。两式均只用定性稠密，未给初值的控制代价。

[finite]: ../../20261212-ising-12-scale-flow/finite.md
[sieve]: ../../20261212-ising-12-scale-flow/casimir.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[whole]: ../../20261211-ising-kac-fold/mellin/whole.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
