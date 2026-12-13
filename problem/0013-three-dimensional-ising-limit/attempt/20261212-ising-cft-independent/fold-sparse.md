# 单奇传递严格强于一次反幂

沿用[两份分区偏置 (1)](fold-bias.md)及全部上游候选，仍是格上的等幅直线。$k(r,l)$ 为[单奇传递](line-site.md#体窗)，两域各奇的传递则由[位移幂 (1)](displacement-power.md)定为 $(r/l)^2$ 的量级。存在 $\eta>0$，
$$
             \boxed{\quad
                  k(r,l)\ge c(r/l)^{1-\eta}\qquad(l\ge r\ge1).
                   \quad}                                                   \tag{1}
$$
有界半径按传递稿的固定起点计。加上同列 E 时，这给[最低奇初级](line-spin.md)的严格改进
$$
                  \boxed{\qquad
                  \Delta_\sigma+\nu\le d_*\le 1-\eta,\qquad
                               \nu,\eta>0 .
                           \qquad}                                          \tag{2}
$$
横向自旋仍为正负二分之一。下文只在最后一步用 E。

## 分开两种磁腿

记 $F=T_r T_l,G=S_r S_l$，用[靠底面稿](fold-bottom.md)的四窗。对任意有限组格站的域标资料 $\mathcal A$，有
$$
         0\le\frac{E[FG]}{EF\,EG}
                    \le E[f_{\mathcal A}g_{\mathcal A}],\qquad
        f_{\mathcal A}=\frac{E[F\mid\mathcal A]}{EF},\quad
        g_{\mathcal A}=\frac{E[G\mid\mathcal A]}{EG}.                        \tag{3}
$$
有限对称自由盒中先给全分区。两色自旋独立，$E[F\mid D]$ 递增，$E[G\mid D]$ 递减，均非负。只固定一部分分区标签后，剩下分区仍有 FKG，得 (3)，然后自由耗尽。若只取空资料则右端为一。另一方面，
$$
         EF=EG\asymp k(r,l),\qquad E[FG]\ge c(r/l)^2 .                       \tag{4}
$$
后式将两端的 $T_r S_r,T_l S_l$ 展开，只留分别位于 $\pi/4,3\pi/4$ 两枚分离小窗的异色项，其余项非负。按[双奇标准消息](displacement-sector.md#核对改色)和[非退化配对 (8)](../20261211-tangent-uniqueness/harnack/ratio.md)得到这项下盖。两端可以先多留固定步数。

## 选择有限多枚很疏的分区盒

对任一固定正整数 $n$，取 $r\ll s_1\ll\cdots\ll s_n\ll l$。相邻比包括两端均至少 $M$，可取 $M$ 依赖 $n$ 任意大。$\mathcal A_j$ 取[偏置稿](fold-bias.md)中的整盒记录，$\mathcal A=\bigvee_j\mathcal A_j$。写 $p_j(a_j)=\Pr(\mathcal A_j=a_j)$，$a=(a_j)$。则
$$
 \begin{aligned}
   \frac{\Pr(\mathcal A=a)}{\prod_j p_j(a_j)}
                       &=1+O_n(M^{-\zeta}),\\
   \frac{E[F{\bf1}_{\mathcal A=a}]}{EF\prod_j p_j(a_j)}
                       &=\prod_j f_{\mathcal A_j}(a_j)+O_n(M^{-\zeta}),
 \end{aligned}                                                              \tag{5}
$$
某个固定 $\zeta>0$，对 $G$ 同样成立。右边的误差对每种图样一致，特别不丢小概率的分母。第一行直接按[图样赔率](signed-film.md)在一个接一个的空隙两侧比较。

为证第二行，在每枚 $s_j$ 旁取内外两个等比层，半径分别在 $s_j/C,Cs_j$ 的固定比例处，离记录盒及其镜像有正比例余量。取 $C$ 足够大。中间一小段的双线性型插入
$$
                         Z_j={\bf1}_{\mathcal A_j=a_j}/p_j(a_j)
$$
或一，得到两种从内面到外面的算子 $B_j(Z_j)$。它们仍在同一 $T$ 奇 $S$ 偶空间中，因为 $d_i$ 是域标。其二次算子范数有共同上界。事实上，两个面的完整记录同时给定时，$E[Z_j\mid\text{两面}]$ 至多固定常数，按[图样赔率 (1)](signed-film.md)对两个小盒先分块，再给任意其它壁图样。故两端任意函数的配对绝对值至多是它们绝对值配对的固定倍。两种算子都可用 $C' k$ 计费，这里 $k$ 是该小段传递大小，有固定正下界。所有小段外的空档都是原来的单奇传递。整体是这些算子与两端磁窗投影按顺序收缩所得，来自最近邻分隔。

将**相邻记录小段之间**每道空档按[半球秩一 (1)](fold-cone.md)换成秩一，范数误差至多 $C M^{-\zeta}$ 乘该段的传递大小。两端磁窗到首、末记录的空档保留真值，其范数也按各自传递大小计。固定 $n$ 逐项展开，由准乘得总误差至多 $C_n M^{-\zeta} k(r,l)$，无论哪些 $Z_j$ 实际取一。所有取一时原值为 $EF\asymp k(r,l)$，所以替换后的此分母非零。换成秩一后，除以这个对应分母的联合比恰为各单独比的乘积，因为相邻两个小段之间只有一个标量指标。各单独比有固定上盖，按同一误差换回，得 (5)。$n=1$ 时无需换秩。若起初各半径没有落在等比层上，所有层只需固定倍率取整，幂次只改变常数。

## 先固定盒数，再选固定倍率

由 (3)–(5) 和[单档损失 (1)](fold-bias.md)，
$$
         \frac{c(r/l)^2}{k(r,l)^2}
          \le \sum_a
                  \frac{E[F{\bf1}_a]}{EF}\frac{E[G{\bf1}_a]}{EG}
                          \frac{1}{\Pr(a)}
          \le (1-\delta)^n+C_n M^{-\zeta}.                                 \tag{6}
$$
先令 $n$ 充分大，再令 $M$ 足够大，可以使 $(r/l)/k(r,l)$ 在全部充分大的比值上一致任意小。确实只需比值能容下固定的 $n$ 个上述空档和末端空档。

写 $B(r,l)=(r/l)/k(r,l)$，准乘给 $B(r,l)\le C_* B(r,s)B(s,l)$。可固定大倍率 $L$ 使 $B(r,Lr)\le1/(2C_*)$。逐 $L$ 倍推进，不足一档用固定倍比较，得到 (1)。取整可直接选等比层的整步数。有界首尺度吸收入常数。这个次序不要求 (5) 的误差与 $n$ 一致，也不依赖对分区盒作任何高斯报告。

## 同列的维数

沿实际磁列先固定 $l/r=e^\tau$，在 $r\to\infty$ 取场极限。由[径向矩阵 (2)–(3)](line-leading.md)，标准磁窗的两端格单位与相应的伸缩单位可比，固定 $\tau$ 取上极限时常数对 $\tau$ 一致。标准窗配对因而同时有 $c e^{-(1-\eta)\tau}$ 下盖和 $C e^{-d_*\tau}$ 上盖。再令 $\tau$ 趋无穷即得 (2) 的上端。严格下端仍由[折叠裂缝损失](line-radial.md#有限重数和下界)给出。特别最低奇缺陷场沿直线的维数严格小于该直线的维数，而所有非恒等翻号偶态按[全偶下界 (6)](fold-even.md)至少为二。
