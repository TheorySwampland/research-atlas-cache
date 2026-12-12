# 孤立原子的权重绝对连续

采用[静止自旋的乘子公式 (1)](algebra.md)及其全部候选前提。以下仍取伸缩不变概率上的内部偶扇区。与 08 端[稀疏权重 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/selection/angular/atom.md)及[剪切版](../../20261211-ising-c4-08-even-spectrum/selection/angular/shear.md)相比，本页允许任意固定 Lebesgue 零集，且对位置测度的公共谱而非只对特定标签作结论。用到 02 端[反向旋转的加权图域 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md)。

## 结论

在公共交换谱的一个有限控制测度下记位置概率为 $p$。对任意固定的 Lebesgue 零集 $E\subset(0,1)$，
$$
   \boxed{\quad
       p\text{ 几乎必然没有权重在 }E\text{ 内的孤立原子。}
          \quad}                                                    \tag{1}
$$
这里孤立指原子的某个开邻域内没有该点之外的其它位置质量。若 $p$ 几乎处处为有限支撑且没有权重一事件，那么按 $p(dx)$ 取样所得原子权重律绝对连续。不要求支点个数或最小原子间距有统一界。

## 一维零集

记 $F=G(f)$，$L=G(g)$，$f,g$ 为实光滑紧支，$B=B(f,g)$ 如[乘子公式](algebra.md)。有
$$
                  \mathbf1_{\{F\in E\}} B=0                     \tag{2}
$$
对任意固定实轴零集 $E$ 成立。先取 Borel 零集，最后用零测 Borel 上盖。对实光滑函数 $h$ 和 $x,u\in\mathcal T$，由 (1) 用于 $h(F)$ 和 $Lh(F)$，以 $\mathcal D$ 上的对称性移一槽，得到
$$
    \langle x,h'(F)Bu\rangle
        =\langle h(F)x,[J,L]u\rangle
                              +\langle[J,L]x,h(F)u\rangle .          \tag{3}
$$
这是 $[h(F),[J,L]]=h'(F)B$ 的型式，右侧按 $\mathcal V,\mathcal V^*$ 读。例如减去 $J(Lh(F)u)$ 时，$h''$ 的两份项相消，混合导数项留下右符号的 $h' B$。不需要 $h(F)u$ 仍在 $\mathcal T$。

令 $h_n$ 为实光滑原函数，$\|h_n\|_\infty\to0$ 且 $0\le h'_n\le1$，使 $h'_n\to\mathbf1_E$ 在 $F$ 的有限谱控制测度下几乎处处成立。可先将 $E$ 限在包含 $F$ 谱的有界区间内，用正则性取紧内集和开外集，外集的 Lebesgue 长度趋零，内外集差的谱控制测度可和。取光滑夹逼函数积分即可。

对每个 $u\in\mathcal T$，$h_n(F)u$ 在 $\mathcal V$ 有界，且在底空间趋零。事实上由 [06 质量型 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md) 及乘法法则，
$$
  \|M h_n(F)u\|^2
    =\Re\langle M u,M h_n(F)^2u\rangle
        +\langle u,h'_n(F)^2\{G(f'^2)-G(f')^2\}u\rangle .
$$
若 $u\in\operatorname{Dom}M^2$，首项用 $M^2u$ 配 $h_n(F)^2 u$，得所需上盖。这里可把 $\mathcal T$ 取自同一平滑测试且在 $\operatorname{Dom}M^2$ 内，因测试的平移导数在全物理空间二次可积，固定 $(b,Y)$ 的满测集可同时要求这一点。因此 $h_n(F)u\rightharpoonup0$ 于 $\mathcal V$，同理对 $x$。在 (3) 的右边两份固定的对偶向量上取极限，左侧按有界支配收敛，得 (2)。只用 $\mathcal T$ 在底空间稠密。

## 读出权重

取有理端点的开区间 $I\Subset I'$，固定实 $f$ 紧支在 $I'$ 且在 $I$ 上恒一，令 $g(x)=x f(x)$。若 $p$ 在 $I'$ 内只有位于 $I$ 中的一枚原子，记其权重为 $w$，则
$$
      F=w,\qquad G(f')=0,\quad G(g')=w,
                \qquad B(f,g)=-w+w^2 .
$$
故 $0<w<1$ 时 (2) 排除 $w\in E$。穷尽可数区间对即得 (1)。权重一时 $B=0$，质心只允许位置为零。 (1) 不要求排除这一事件。

**核验边界**　在本页条件下可对有限个光滑剖面的任意光滑实函数 $F$ 作相同的一维零集检验，$B$ 换成由一阶链式法则给出的导数。仅以缩窗逼近非孤立原子的权重时，原函数复合后的质量型范数没有上述一致上盖。尚未由 (1) 排除有连续权重分布的模型。
