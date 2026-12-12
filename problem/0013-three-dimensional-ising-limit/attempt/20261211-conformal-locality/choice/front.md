# 平底单键与整层位移的同一标定

这里求一个直接针对 Comparator C 的原格公式。$H=\{x_3\ge0\}$，底面 $P=\{x_3=0\}$。在自由半空间令 $\varepsilon_i=\sigma_i\sigma_{i+e_1}$，$i\in P$。令 $A$ 支在底面以上、离底面至少 $R$ 的有限区域 $V$。在 (1) 中先要求 $\operatorname{diam}V\le C_0 R$，一般版本见 (7)。设 $E_*$ 是在任意删去若干底面站后的图上 $E|A|$ 的一个共同上盖，包括完整半空间。记 $d_i=\operatorname{dist}_\infty(i,V)$，$H_1=\{x_3\ge1\}$。有两个只依赖原模型的常数 $0<c_\partial<\infty,\ \eta>0$，使
$$
 \boxed{\quad E_H A-E_{H_1}A
     = c_\partial\sum_{i\in P}\operatorname{Cov}_H(\varepsilon_i,A)
            +O\left(E_*\sum_{i\in P} d_i^{-3-\eta}\right) .\quad}   \tag{1}
$$
若 $V$ 的直径为 $O(R)$，误差即 $O(E_* R^{-1-\eta})$。各项是**同一完整自由半空间**的协方差。对任意给定的 $A$，以上仅需取 $R$ 充分大。下界的符号用一次正磁窗校准。

## 自由壁上的热方向

用[三次上界](../surface/third.md)、[三次下界](../surface/lower.md)、[半环带正锥](../../20261211-tangent-uniqueness/harnack/half.md)及其[比值稿 (6)–(8)](../../20261211-tangent-uniqueness/harnack/ratio.md)。对固定底面中心零点，存在单层局部函数的线性泛函 $\ell$，满足
$$
 \begin{aligned}
  &\ell(\varepsilon_0)=1,\quad \ell(1)=0,\quad
       |\ell(F)|\le C s^3 E_H|F|,\\
  &|\operatorname{Cov}_H(F,A)
         -\ell(F)\operatorname{Cov}_H(\varepsilon_0,A)|
          \le C(s/d)^{3+\zeta} E_H|F| E_H|A| .                     \tag{2}
 \end{aligned}
$$
后式中 $F$ 翻号偶，仅读 $B_s(0)$，$A$ 在 $B_d(0)$ 外，$d\gg s\ge1$。$\zeta>0$ 固定。移到其它底面中心时使用相同模板和同向边。

说明 (2) 的归约。把单层偶函数按 $(F(\sigma)-F(\tau))/\sqrt2$ 嵌入双副本。取固定公比的半盒面，近端、远端以[半环带稿](../../20261211-tangent-uniqueness/harnack/half.md)的两枚分开体窗构成标准正消息。这些消息可以取为单层两磁窗乘积的差。各长段的标准配对由该稿的 (1) 和比值稿 (8) 可比于实际奇奇算子范数，故可比于半径比的三次。单键 $\varepsilon_0$ 的正消息也可用。传到第一枚固定大半盒后它有界，继续一步仍非零。只须在固定有限盒中使两域各沿一条互不接触的路走到该面外的指定点，双域四点式给严格正配对。于是对半径 $b$ 的标准远端 $A_b$，
$$
            \operatorname{Cov}_H(\varepsilon_0,A_b)\asymp b^{-3},
                       \qquad E_H|A_b|\le C .                       \tag{3}
$$
归一化的传递方向取与远端标准消息的配对，精确同该稿的取法。由[奇奇收缩 (1)](../../20261211-tangent-uniqueness/thermal/contraction.md)给**消去该方向后的全部向量**一个额外严格幂。这里不是只使用反对称部分。比值稿末节已验证该收缩定理对半环带成立，且不要求不同半径处的形状恰好相同。

具体以 $b\gg d$，令 $\ell_b(F)=\operatorname{Cov}(F,A_b)/\operatorname{Cov}(\varepsilon_0,A_b)$。由三次上界及 (3) 有 $|\ell_b(F)|\le C s^3 E_H|F|$。将 $F-\ell_b(F)\varepsilon_0$ 先传到固定倍数 $s$ 的面，其中心化条件均值的二阶范数为 $O(E_H|F|)$，因为单键传出已衰减 $O(s^{-3})$。它被归一化方向消去，故传到半径可比于 $d$ 的面得 (2) 右端，远端也留一次缓冲以使用一阶绝对矩。用 $A_d$ 测此差并除以 (3)，即得 $\ell_b(F)$ 的 Cauchy 性，令 $b\to\infty$ 可得 (2)。

## 从一个删站扩到无限的先前记录

将底面格点按平移不变的字典序排列。对各 $i\in P$，想象先删掉所有排在它之前的底面站，再删 $i$。令后一操作给 $A$ 的期望减量为 $D_i(A)$。这可先在有限正方形内依次操作，再送正方形到整面。由粗糙底层上的[三次上盖](../surface/third.md)，
$$
                         |D_i(A)|\le C E_* d_i^{-3} .                \tag{4}
$$
因为删一站的归一似然为局部偶函数，非负、均值一，故有此界。无限先前记录的局部极限由全格单臂及删键单调性保证。按 (4) 求和可交换极限，于是左边的整层变化恰为 $\sum_i D_i(A)$。

只保留离 $i$ 至多 $K$ 的先前记录，得到 $D_i^K(A)$。在完整半空间中，它等于 $\operatorname{Cov}_H(B_{K,i},A)$，其中 $B_{K,i}$ 为删 $i$ 前后的两份有限归一密度之差，均值为零，绝对一阶矩至多二，支撑在 $B_{K+2}(i)$。先设 $\operatorname{diam}V\le C R$ 且 $d_i\asymp R$，则对 $1\ll K\le c d_i$ 有
$$
               |D_i(A)-D_i^K(A)|\le C E_* d_i^{-3}/K .              \tag{5}
$$
确实，距离 $b$ 在 $[K,c d_i]$ 的其它删站按[下界稿 (2)](../surface/lower.md)的双差分式，单项费用 $C E_* b^{-6}(b/d_i)^3$，每个二幂层 $O(b^2)$ 个点。对 $b> c d_i$，任一底面站至 $A$ 的距离若仍有 $c' d_i$，按该稿 (3) 的分开缓冲估计求和即有 $C E_* d_i^{-4}$。

这里须说明一般 $V$ 离 $i$ 很远时的几何。若 $V$ 水平直径远大于它距底面高度，或 $i$ 远离 $V$ 的水平投影，则不能把其它删站到 $V$ 的距离一律下盖为 $c' d_i$。对 $b>c d_i$，直接取两个缓冲半径分别为 $c'' d_i$ 与 $c''\min(b,d_j)$，$j$ 为另一删站。故上述尾部一般为
$$
   C E_* d_i^{-3}\left(d_i^{-1}
                      +\sum_{j\in P} d_j^{-3}\right).               \tag{6}
$$
下文只用求和形式，单点 (5) 取在 $\operatorname{diam}V\le C R$ 且 $d_i\asymp R$ 的场合。对一般 $i$ 需将 (6) 另加在 (5) 右边。

## 系数的收敛与外部形状

令 $c_K=\ell(B_{K,0})$。用 (2) 得
$$
 \big|D_i^K(A)-c_K\operatorname{Cov}_H(\varepsilon_i,A)\big|
                       \le C E_* (K/d_i)^{3+\zeta}.
$$
为比较 $K\le K'$，在零点用 (3) 的标准远端 $A_b$，先固定 $K,K'$，再令 $b$ 趋于无穷。它与底面的距离和直径均可比于 $b$，$E_*$ 由 Wick 一致控制。按 (5) 得 $|c_K-c_{K'}|\le C/K$。因此 $c_\partial=\lim_K c_K$ 有限，且误差 $O(1/K)$。取 $K_i=\lfloor d_i^\eta\rfloor$，$0<\eta<\zeta/(4+\zeta)$，相加后得到
$$
 \left|E_H A-E_{H_1}A-
          c_\partial\sum_{i\in P}\operatorname{Cov}_H(\varepsilon_i,A)\right|
 \le C E_*\left(\sum_{i\in P} d_i^{-3-\eta}
                           +\left(\sum_{i\in P}d_i^{-3}\right)^2\right). \tag{7}
$$
式 (7) 是不限制水平直径时的版本。若直径 $\le C R$，第二项 $O(R^{-2})$ 可吸收，得到 (1) 在此几何的结论。

最后取[下界稿](../surface/lower.md)中两磁窗的那一段整壁移动。对段中每一步，窗离平底与横向直径均为固定比例的 $R$。总变化有固定正下界。单键协方差逐项非负，(1) 的误差在 $O(R)$ 步上总计趋零。由此 $c_\partial>0$。
