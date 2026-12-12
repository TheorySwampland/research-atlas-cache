# 在许多实场片上按剩余对数模计大磁化

Lacia，ising-max-09。候选。用[两色居中 (1)–(4)](blue.md)、04 [正倒根前缀 (2)](../../20261211-scale-information/potential/merge.md)（07e36a2a）、01 [位移 (1)–(2)](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）、t13s [等温线 (1)](../../20261211-tangent-uniqueness/field/positive-field.md)及[全尺度幂与正臂](../../20261211-tangent-uniqueness/higher/bootstrap.md)（176765b9）。不是以格上一站的磁化作有界量。下文每个小盒都在自己的磁单位读数。

## 单方向二阶费用

令 $G$ 为有限零场二体铁磁图，$v\ge0$ 首根前，$a,b\ge0$ 任意。$Z$ 为已按零场配分归一的 Laplace 配分。沿用居中稿的 $B=\phi_G(b)$。当只取 $w=b$ 时，该稿 (2) 中 $V$ 可以换为 $\log Z(4b)$。特别地
$$
 \boxed{\qquad
   |\Gamma_{bb}^G(a+b+i v)|
                      \le C[B+\log Z(4b)].
 \qquad}                                                          \tag{1}
$$
在该稿实段 $|d|\le1/2$ 上，令 $t=1+d$。由 GHS、补图及凸性，任一诱导余图上
$$
    \Gamma^D_{bb}(t b)\le m_b^D(t b)/t
                  \le m_b^G(t b)/t\le C\log Z(4b).
$$
代入居中稿 (4)，方差项符号使实上盖只需一次 $B$。沿实段积分，再作同样的垂直移动及圆盘实部估计即得 (1)。后文对原格逐表先自由耗尽。

## 许多小盒

取题定三维最近邻单位耦合、精确临界、零场、无限体积自由原格。取非负有限角表 $v$ 在首根前，非负实表 $h$。给有限个站心 $x_j$ 和单位半宽 $s\ge1$，测试表 $f_j$ 非负且
$$
 \begin{gathered}
       \operatorname{supp} f_j\subset Q_s(x_j),\qquad
       0\le f_j(i)\le C_0/(s^3 g_s),\qquad
       \Phi_{\operatorname{supp} f_j}(v)\le B_0,\\
       \sum_j f_j\le h,\qquad
       h(i)\le C_0/(s^3g_s)
                     \quad\big(i\in\textstyle\bigcup_j Q_{2s}(x_j)\big).
 \end{gathered}                                                    \tag{2}
$$
无需限制 $h$ 在这些二倍盒以外的强度。令 $P$ 包含全部 $f_j$ 的支撑，记
$$
     X_j=\Re m_{f_j}(h+i v),\qquad
     A=\log\frac{|E_h[e^{i\sigma(v)}\mid P+]|}
                        {|E_h e^{i\sigma(v)}|}\ge0 .
$$
$A$ 是给定已有实背景之后的剩余对数模增量。设 $\beta<3/4$ 是二点根的滑动上幂。则有仅依赖模型、$B_0,C_0$ 的常数 $C_*$，使
$$
 \boxed{\quad
    \#\{j:X_j>\lambda\}\le C_* A\,\lambda^{-3/\beta}
                        \qquad(\lambda\ge C_*).
 \quad}                                                            \tag{3}
$$
故对任一 $4\le p<3/\beta$，有 $\sum_j(X_j-C_*)_+^p\le C_p A$。截掉的是固定常数以下的部分。各 $f_j$ 可以交叠，甚至各测不同子集，条件 (2) 中按**和**比较。

## 用实压强约束合窗

任取非空指标子集 $I$，$n=|I|$，$b=\sum_{j\in I} f_j$，$\delta=\beta/(3-\beta)<1/3$。有
$$
 \begin{aligned}
       \log Z(t b)&\le C n\begin{cases}
                              t^{6/5}&0<t\le1,\\
                              t^{1+\delta}&t\ge1,
                           \end{cases}\\
       m_b(h+(t-1)b)&\le C n t^\delta\qquad (t\ge1).
 \end{aligned}                                                     \tag{4}
$$
第一行用 GKS 将场上盖为全格常数 $C_0t/(s^3 g_s)$，再乘 $|b|\le C n/g_s$ 并积分。小 $t$ 时等温线 (1) 给齐次磁化至多 $C g_s t^{1/5}$。大 $t$ 时取 $l\asymp s t^{-1/(3-\beta)}$，若该量至少一，常数场乘 $l^3 g_l$ 一致有界，故齐次磁化至多 $C g_l\le C g_s t^\delta$。若小于一，用 $1\le C g_s t^\delta$。第二行逐盒给定二倍盒外全正，正臂给零场值至多 $C g_s$，由 GHS，盒内增量至多去掉该外正场时的增量，再用齐次估计即可。

需要一个不按 $G_{bb}$ 计价的相位估计。分离多盒时这个方差可能远大于 $n$。有
$$
               \phi_G(b)\le C n,\qquad
               \phi_G(t b)\le C n(1+\log t)\quad(t\ge1) .          \tag{5}
$$
确实令 $e_i$ 为 $M(z b)$ 的正倒根，$c_i(b)$ 为 $M(v+z b)$ 的正倒根。由 (4) 首行和成对根乘积，$\#\{i:e_i>u\}\le C n u^{-6/5}$ 于 $u\ge1$，故
$$
              \sum_{i\le k} e_i\le k+C n .
$$
对每枚 $f_j$，其方差有界且单独相位至多 $B_0$。按 01 位移 (2) 用强度一，取同一固定 $k_0$ 得 $q_{f_j}-\sum_{i\le k_0}c_i(f_j)\le C$。由 04 正倒根前缀 (2)，取 $k=n k_0$ 得 $q_b-\sum_{i\le k} c_i(b)\le C n$。在 01 位移 (1) 的正测度中，前 $k$ 枚正根每枚付至多 $\pi/2$，其余质量至多 $q_b-\sum_{i\le k} c_i(b)+\sum_{i\le k} e_i$，得首式。后式用[分色 (4)](color.md)（d9dba34c）。

## 一次项的积分

沿 $h+(t-1)b$，$t\ge1$，写 $X(t)=\Re m_b(h+(t-1)b+i v)$。在 (1) 中取红色 $h-b$、蓝色 $t b$，用 (4)–(5) 得
$$
            |X'(t)|\le C n t^{\delta-1}.
$$
该式只对所选合窗 $b$ 的加总使用。故对 $T\ge2$，
$$
 \begin{aligned}
      A&\ge \log
         \frac{|E_{h+(T-1)b} e^{i\sigma(v)}|}{|E_h e^{i\sigma(v)}|}\\
       &=\int_1^T[X(t)-m_b(h+(t-1)b)]\,dt\\
       &\ge (T-1)\sum_{j\in I} X_j-C_1 n T^{1+\delta}.
 \end{aligned}
$$
首式用实部最小的模单调，最终全正钉住 $P$。若 $I$ 正是 $X_j>\lambda$ 的指标，取 $T=(\lambda/(4C_1))^{1/\delta}$，充分大 $\lambda$ 时 $T\ge2$，遂有 $A\ge c n \lambda^{1+1/\delta}$。这就是 (3)。没有对不同小盒逐个重置已有实背景。

## 半圈列上的同一分母

在[全空间放大 (1)–(3)](entire.md) 中取 $h$ 支在 $Q_{Ls}$，$P=Q_{Ls}$，各测试取在半宽至多 $s/2$ 的小盒内，满足 (2)。若 $h$ 至少在一个这样的盒上支配一份质量 $\gtrsim1/g_s$ 的常规体窗 $f$，则
$$
        A\le C L^2\log^2(2L),\qquad
       \sum_j (X_j-C_*)_+^p\le C_p L^2\log^2(2L)
                          \quad(4\le p<3/\beta).                   \tag{6}
$$
确实 $1+q_f\ge c L^{-C}U$，$U=1+q_0/g_s$。由实场模平方的非负展开，$|Z(f+i u)/M(u)|^2\ge1+\Gamma_{ff}(i u)$，因为二阶系数恰为 $\Gamma_{ff}$。$Z(f)\le C$。当 $U$ 大于 $L$ 的足够大固定幂时，$H_{ff}\le C L^C U$ 与上述下盖使 $\Gamma_{ff}\ge q_f^2/2$。其余情形用归一模至少一。合并得 $|E_h e^{i\sigma(u)}|/M(u)\ge c L^{-C}U$。给定 $P+$ 后实强度消去，再用全空间放大 (2) 即得 (6)。若测试铺满大盒，截顶后的 $p$ 次费用在体积平均下趋零。本页仍未消去 (2) 中对目标测试已有实场的要求。
