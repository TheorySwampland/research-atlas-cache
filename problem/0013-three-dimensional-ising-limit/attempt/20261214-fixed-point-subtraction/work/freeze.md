# 真实圆盘邻域内有限角宽的度量变化

把[整圈 (5)](rim.md)的长度因子真正改变一个有限比例。采用[局部费用](guard.md)、[连通展开](polymer.md)、[多层有限权](layer.md)、[整圈应力波](rim.md)及各自候选前提。这里的参考态一直是实际切线的平坦真空。只在盘侧正欧氏时间的一段角区内改变度量。

## 1　变化和真空波

仍取单位盘。在[整圈稿 (5)](rim.md)的环坐标中取 $l_0$ 充分大，$0\le\chi\le1$ 用固定光滑截止剖面。记
$$
   f=\chi(l,\theta)\log\frac{\cosh l+\cos\theta}{\cosh l+1},
         \qquad g_s=e^{2s f}I .
$$
在 $l\ge l_0+1,\ 0<\theta<\pi/4$，$s=1$ 时对数长度的角变化已完全消去。$\tau\le0$ 保持平坦。先只在 $\tau>0$ 把 $g_s-I$ 分成局部度量窗。取下节的固定分割，$g_{s,\epsilon}$ 只保留高度档 $d\ge\epsilon$ 的项。对零面读数 $F$，用[初始权](guard.md)给
$$
       \langle \bar F,w_{s,\epsilon}\rangle
          =\lim_{p\downarrow0}
             \frac{E[F W_p(g_{s,\epsilon}-I)]}
                  {E W_p(g_{s,\epsilon}-I)} .                      \tag{1}
$$
这里先把 $F$ 看作有界乘法真空向量，内积右线性。$w_{s,\epsilon}$ 是整张零面 Hilbert 空间中的向量。一般不以它的范数为一，固定与真空配对为一。$\epsilon$ 与 $p$ 两列的次序不可互换。

在任何给定的 $|s|\le s_0<\infty$ 上先将 $l_0$ 取充分大。有极限 $w_s$，且以[多层稿](layer.md)的 $\mathfrak e(u)=\sqrt{E_M(u)}+\|u\|$ 计
$$
 \boxed{\begin{aligned}
      \mathfrak e(w_s-w_{s,\epsilon})
           &\le C |s|\sqrt\epsilon\log^{3/2}(e/\epsilon),\\
      \mathfrak e(w_s-\Omega-s v)&\le C s^2,\qquad
                             v=\Pi\Theta(f),\\
      E_M(w_s)&\le C s^2 .
 \end{aligned}}                                                     \tag{2}
$$
$C$ 可依赖 $s_0,l_0$ 与固定分割，对实际切线一致。特别对真实角区的这份有限配分变化，
$$
     \liminf_{s\to0}\frac{E_M(w_s)}{s^2}={\cal J}(X) ,               \tag{3}
$$
恰在伸缩固定时为零。按 $w_s$ 的自身范数归一，(3) 不变。这里只取到固定点的二阶结论，未使用任意度量背景中的 Weyl 不变性。

## 2　分割和局部量级

在 $0<\theta\le\pi/3$ 和所用大 $l$ 上，
$$
    u=1-|z|\asymp e^{-l},\qquad
    0<\tau\le C u,\qquad
    \tau^j|\nabla^j f|\le C_j\tau^2/u .
$$
检查最后一式可将 $\tau,z$ 的法向距离都除以 $e^{-l}$。在此单位下环坐标的逆图有一致的光滑界，角原点长度差及一阶角导数为零，且长度对数差的每个固定阶导数都为 $O(e^{-l})$。沿圆周切向可用局部极角坐标，转换回欧氏坐标的各固定阶系数有界。

按 $\tau\asymp d,\ u\asymp h,\ d\le h\le1$ 取二幂档，$u$ 与 $d$ 可比的有限档合并。在每档取半径 $r_i=c_*d$ 的小球的光滑单位分割 $\chi_i$，使 $20B_i$ 都留在 $\tau>0,\ |z|<1$。可先在高度和径距用一维分割，再以固定小比例的立方格分割，取支撑球稍大于所用立方。小于 $d$ 的有限常数倍仍可能有不同的 $h$，只改变统一常数。每个相邻球组的 $d,h$ 分别可比，邻接度有统一上盖。每个空间圆片的计数如[多层稿第 1 节](layer.md)，只多依赖 $c_*$ 的常数。各项为
$$
       h_i(s)=\chi_i (g_s-I),\qquad
       \gamma_i=C |s|d^2/h .
$$
局部有限阶范数满足 $\|h_i(s)\|_{m,r_i}\le\gamma_i$ 和
$\|h_i(s)-2s\chi_i f I\|_{m,r_i}\le C\gamma_i^2$。故增加 $l_0$ 即使 $\max_i\gamma_i$ 充分小，包括预定的 $s=1$。

## 3　按最细高度分配误差

对任一有限截断用[连通展开 (1)–(3)](polymer.md)。分给最细高度 $d$ 的簇，其支持全部在 $\tau\ge c d,\ |z|\le1$。从每项减掉期望，这些确定量在 (1) 的分子分母相消。单点项的中心化后记为 $Z_{dhi}$，有
$$
       \|Z_{dhi}\|_\infty\le C\gamma_i,\qquad
       Z_{dhi}=s Z(\chi_i f I)+O_\infty(\gamma_i^2) .
$$
这里 $Z(\chi_i f I)$ 是单次物理应力的中心化壳代表。所有其它项及这份二次误差，按 $d$ 相加给一个中心化实读数 $C_d$，满足
$$
        \|C_d\|_\infty
               \le C s^2 \sum_{h\ge d}(h/d^2)(d^2/h)^2
               \le C' s^2 d,\qquad
        \operatorname{supp} C_d\subset\{\tau\ge cd,\ |z|\le1\}.    \tag{4}
$$
相同的 $d$ 在所有更细截断中使用完全相同的读数。确实连通项只依赖自己用的球，若没有删掉分账的最细高度，簇内其余各球均在。按整档截断正可保证这一点。记
$$
       S_d=\sum_{h,i} s Z(\chi_i f I),\quad
       L_\epsilon=\sum_{d\ge\epsilon}(S_d+C_d).
$$
则 (1) 为 $\Pi e^{L_\epsilon}/E e^{L_\epsilon}$。本式只对零面及分隔的外端读数使用。不能将它解释成原欧氏场在全部三维资料上的绝对连续。

## 4　费用的合并

将[多层稿 (5)](layer.md)中 $W_d$ 改成 $\sum_{D>d}(S_D+C_D)$，同层余量改成 $e^{S_d+C_d}-1-S_d$，双层因子改成 $(e^{S_D+C_D}-1)e^{W_D}$。由 (4)，同层余量乘 $e^{W_d}$ 的四次范数仍至多 $C s^2d$，双层因子的八次范数仍至多 $C |s|\sqrt D$。两者都保留了该稿使用的整层支持。故该稿 (1) 原样适用于 $e^{L_\epsilon}$，二次余项只需减去 $\Pi\sum_{d\ge\epsilon} S_d$。后者在极限中恰为 $s\Pi\Theta(f)$。由零均值和余项的二次范数估计，$1\le E e^{L_\epsilon}\le1+C s^2$，极限与截断值之差受第一行同阶上盖。用[纯化 (1)](root.md)与范数三角不等式可将这些确定分母放回，得到 (2)。再从同一纯化不等式得
$$
   \Big|\sqrt{E_M(w_s)}-\sqrt{E_M(\Omega+s v)}\Big|\le C s^2 .
$$
应用[整圈稿 (6)](rim.md)得 (3)。

同一套报告和真空减项下，在第 2 节规定的正则分割中，极限不依赖分割。确实对另一份分割产生的有限截断，按第一份分割再分一次。两份的网格常数可先取共同上界，第二份截断在高度 $C\epsilon$ 以上等于未截的度量，在每个局部单位下的导数界也保留。按第一份重新分配时，只有 $d\le C'\epsilon$ 的小球会改变。每份有限度量的 (1) 不涉及如何将它拆成和。分别以 (2) 的尾估计比较到共同的粗层，差趋零。此处不比较任意非正则调节。尚未将此角区扩成可绕满一周的静态参考，也未把相对熵二阶式求和为真空的跨尺度势差。
