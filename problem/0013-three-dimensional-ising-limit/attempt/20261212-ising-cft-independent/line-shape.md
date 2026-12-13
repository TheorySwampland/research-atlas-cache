# 有限线段的真实形状导数

沿用[平移 Ward (1)](displacement-ward.md)，$\mathbb D_{R,i}(z)=-aR^2 V_i(\lfloor Rz\rfloor)$。以下允许同时指定两个横向分量，参考是等幅原格直线。所有结果用[宽带比较](rod-width.md)、[共同壁比较](rod-wall.md)及[多段移位](rod-vector.md)的候选输入。

## 格上统一的一阶公式

对长度至多 $n$ 的轴段，取 $K$ 段移距表 $d_j\in\mathbb Z^2$，以 $+x,+y$ 为正，分量取 $2m_0$ 的倍数。记 $|d_j|_\infty\le w$，$t=w/n$。在相邻段间按[横向折路](rod-vector.md)连接，或用同一 $Cw$ 管内的任意横向接路。$W$ 为真实变形后的归一密度，$A$ 为距整段至少 $cn$ 的任意记录。存在固定 $\delta>0,P<\infty$，使
$$
          \boxed{\quad
           \left\|E_0\left[W-1
                      +a\sum_j d_j\cdot V(j)\,\middle|\, A\right]\right\|_\infty
                         \le C_c(1+K)^P t^{1+\delta}.
                \quad}                                                      \tag{1}
$$
要求 $t$ 足够小，另要求任意接路的总修正上盖 $C_c(1+K)t^{1+\epsilon}\le 1$，用标准折路时无需后一要求。外记录可以包含未动的直线。

先取一段 $I$，$|I|\asymp n$，只沿 $-y$ 移 $2h\le w$。在距该段 $c'n$ 的完整棱柱壁 $P_0$ 比较，$0<c'\ll c$。按[中线 (2)](rod-midline.md)和[端点 (1)](rod-end.md)最终的指数，给壁 $x$ 后的边际密度满足
$$
     \log E_0[W\mid x]
       = C_*+
         \log\frac{E_b[W_{\downarrow h}\mid x]}{E_b[W_{\uparrow h}\mid x]}
                         +O_c(t^{1+\delta}),\qquad b=(0,-h).               \tag{2}
$$
此处 $C_*$ 独立于 $x$，可随各参数改变。右边两密度是在**整条**移到 $b$ 的直线下，对 $I$ 再往两侧各移 $h$，共同标架与[共同壁 (1)](rod-wall.md)相同。它们各与一差 $O_c(t)$。差为镜奇部投影的两倍，按[宽带 (3)](rod-width.md)，对数比等于
$$
                  2ah\sum_{j\in I} E_b[V_y^b(j)\mid x]
                                      +O_c(t^{1+\delta}).
$$
用[共同壁 (1)](rod-wall.md)换回未动的 $V_y$ 和未动的壁条件律，误差还可纳入右端，必要时减小 $\delta$。该和乘 $2ah$ 后有上确界 $C_c t$，且对原壁记录均值为零。取指数并用密度归一化，$C_*=O_c(t^{1+\delta})$。由空间 Markov 性向外再平均即得 (1)。反向与另一轴按对称。

一段同时有两分量时，先取已经平移 $d_y$ 的一段，再比较是否另有 $d_x$。用[横向折路 (2)](rod-vector.md)及其证明，将后一个对数比换成在整条已平移 $(0,d_y)$ 的背景下单独移动 $d_x$ 的对数比，仍只差标量及 $O_c(t^{1+\delta})$。用刚证明的单轴式和[共同壁 (1)](rod-wall.md)于这个比值。两项线性系数相加，标量仍由归一化去掉。

若 $|I|=l\ll n$，先在距段固定比例 $l$ 的壁用上述结果，再把误差传到 $A$。误差全局翻号偶且均值零，按[有号偶比较 (2)](signed-even.md)只需
$$
                 C_c(w/l)^{1+\delta}(l/n)^{1+\epsilon}
                                           \le C_c t^{1+\delta},
$$
取 $\delta\le\epsilon$。$l\le C w$ 时对 $W$ 本身用一盒的偶比较，线性项按每枚 $V$ 付 $C_c n^{-2}$。最后依[横向折路 (1)–(2)](rod-vector.md)中的分界误差合并，任意接路按该页末节处理，证 (1)。

## 物理单位

任取原磁列 $X_R\to X$。$f:\mathbb R\to\mathbb R^2$ 为支在固定有界轴段 $I$、至多 $K$ 段、$\|f\|_\infty\le 1$ 的阶梯函数。直线在每段移 $h f$，各断点用 $O(|h|)$ 区域内的横向折线连接。其带线律记 $\langle\cdot\rangle_{h f}$。对距 $I$ 固定正距离的有限磁柱测试 $F$，有
$$
      \boxed{\quad
        \langle F\rangle_{h f}-\langle F\rangle_0
              =h\int_I f(z)\cdot\langle\mathbb D(z)F\rangle_0\,dz
                    +O\left(C(1+K)^P |h|^{1+\delta}
                                                   \langle|F|\rangle_0\right).
            \quad}                                                          \tag{3}
$$
常数取决于支集界、间距及接路半径倍数，$K,h$ 条件如 (1)。用[带线极限](line-limit.md)及[远处闭合](line-map.md#无限直线)读实际弯折场，外标架取相同。先取支离整线的连续有界柱测试及柱多项式。取移距为 $2m_0$ 倍数最接近 $R h f$，断点取最近格层，先固定非零 $h$ 送 $R\to\infty$。式 (1) 的线性项正是
$$
        \frac1R\sum_j(d_j/R)\cdot
                          \langle\mathbb D_R(j/R) F_R\rangle_0 .
$$
用[分离收敛 (1)–(2)](displacement-ward.md)及 $V$ 的统一远投影上盖即得 (3)，格择取不限制极限 $h$。跨未动线的体窗可先截去细管，读数在一次矩中收敛，线性项仍以 $C\langle |F|\rangle_0$ 为上盖。由此线性泛函可延至这些外部磁资料的整个 $L^1$，等价地 (3) 对相应边际的相对密度在 $L^\infty$ 中成立。具体地有界连续柱测试在原、改两律之和的 $L^1$ 稠密，先传相对密度上界，再传余项上界。

这是**单侧真移位也成立**的一阶公式，局部端点无另一个同阶响应。未对相同位置的两次形变求导。
