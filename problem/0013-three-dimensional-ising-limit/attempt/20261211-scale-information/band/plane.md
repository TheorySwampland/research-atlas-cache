# 一对固定时间频率平面上的白化磁矩决定全律

ising-04，Lacia。题定模型的两条实际切线 $X,Y$，以同一个非负探针方差一归一。题定模型为三维最近邻单位耦合、精确临界、零场、无限体积自由态。采用 [动量稿](../intertwine/momentum.md)、[横向磁荷](residue.md)、[三腿相加](merge.md)、[射线插值](ray.md) 所列候选前提。这里的平面在**动量空间**，和 [位置面迹](../../20261211-tangent-uniqueness/fk/single.md) 的判据不同。不要求任一场有尺度律，也不用先将两场同时换单位后再比较。

## 结论

约定 $p_i=(q_i,s_i)$，$q_i\in\mathbb R^2$ 横向，$s_i$ 为时间频率，总和为零。令
$$
   H_Z^{(n)}(p)=
            S_Z^{(n)}(p)\bigg/\prod_{i=1}^n \sqrt{k_Z(p_i)}
$$
为 [白化磁矩密度](four.md)。取任意固定 $h>0$ 及任意非空开圆盘 $U\subset\mathbb R^2$。对每个偶数 $n\ge4$，只取
$$
 \begin{gathered}
        s_i=\sigma_i h,\quad
        \sigma_1=\cdots=\sigma_{n/2}=1,\quad
        \sigma_{n/2+1}=\cdots=\sigma_n=-1,\\
        q_i\in \sigma_i U,\qquad
        \sum_i q_i=0,\qquad
        \sum_{i\in I}q_i\ne0\quad
                           \text{对每个非空真子组 }I.               \tag{1}
 \end{gathered}
$$
则有
$$
 \boxed{\quad
    H_X^{(n)}=H_Y^{(n)}
       \ \text{在每阶 (1) 的某个正测子集上}
             \quad\Longrightarrow\quad
                 \operatorname{Law}(X)=\operatorname{Law}(Y).
       \quad}                                                       \tag{2}
$$
正测指各阶自己的横向体积 $dq_1\cdots dq_{n-1}$，可随阶数取不同子集。只比较 (1) 中**无导数**的值。即使只在全部充分大的偶数阶和四阶比较，也有 (2)。四阶假设本身已给 $k_X=k_Y$。还未从单对任意固定 $h$ 的四阶假设单独推出四点全同。

## 横向解析延拓

固定 $\mathbf s$ 的总和为零。除去真子组横向和为零的子空间，横向总和超平面的余集 $\mathcal V_n$ 连通，因各子空间余维二。该余集上的 $H$ 实解析，由 [动量稿 (2)、(6)](../intertwine/momentum.md) 及正谱。对 (1)，在每个 $q_i$ 靠近 $\sigma_i q_*$，$q_*\in U$ 时，有总和为零的开集，再去掉例外即可使 (1) 非空。正测相等延拓为在整个 $\mathcal V_n$ 相等。由对称性可用任意平衡的符号排列。

令 $w(q,s)=\sqrt{k_X(q,s)/k_Y(q,s)}$，$W_s$ 是相应的二维 Fourier 乘子。于是由 [时间截面 (1)](merge.md)，每组分离窗有
$$
          \mathcal P_X(\mathbf s;\mathbf f)
                 =\mathcal P_Y(\mathbf s;(W_{s_i}f_i)_i)
                                  \qquad (s_i\in\{h,-h\}).          \tag{3}
$$
同样用于 [双侧择一分离](merge.md#高频腿约束相对时间) 的扩展窗组。这里 $s_i\ne0$，乘子没有原点的定义问题。

## 四阶固定高度消去白化

以两槽的低频窗 $(f_1,f_2)$ 和 $(s_1,s_2)=(h,-h)$ 开始，将第一槽按 $(h,h,-h)$ 拆成三枚高横频窗。取任意固定的分离三窗 $\mathbf h$。记
$$
      r_\delta=\frac{g_X(\delta)}{g_Y(\delta)},\qquad
      \widehat h_{i,\delta}'(q)
          =\frac{w(q/\delta,s_i')}{r_\delta}\widehat h_i(q),
          \quad (s_1',s_2',s_3')=(h,h,-h).
$$
三枚新窗仍是同一固定分离支撑上的 Schwartz 有界族。由 [磁谱比较](../pressure.md#输入) 在支撑上 $w(q/\delta,s_i')\asymp r_\delta$，各阶导数界由动量稿 (6) 给出。以 $f_1(y)$ 积分这三枚高频窗的共同中心。对 (3) 使用 [三腿相加 (2)](merge.md)，得
$$
 \begin{aligned}
       a_\delta \mathcal P_X((h,-h);f_1,f_2)+o(1)
             &=r_\delta\Big(
                   b_\delta \mathcal P_Y((h,-h);f_1,W_{-h}f_2)
                         +o(1)\Big),\\
       a_\delta=B_{X^{[\delta]}}(\mathbf h),\qquad
       b_\delta&=B_{Y^{[\delta]}}(\mathbf h_\delta').
 \end{aligned}                                                       \tag{4}
$$
括号外的因子为 $r_\delta^3 g_Y(\delta)^2/g_X(\delta)^2$。$a_\delta,b_\delta$ 一致有界。取 $f_1$ 为非零且 Fourier 紧支避开零的窗，$f_2=\overline{f_1}$，左侧 $\mathcal P_X$ 严格正。对 [横向响应 (2)](residue.md) 的有限三窗表分别使用 (4)，必有一份 $|a_\delta|$ 统一离零。故 $r_\delta$ 有正下界。交换两场，重新从原三窗表出发，得上界。

取子列与同一组三窗使 $a_\delta\to a_*\ne0$，$r_\delta b_\delta\to b_*$。对每一组固定的分离 $f_1,f_2$，(4) 给同一极限公式，故
$$
             a_* k_X(q,h)=b_* w(q,h) k_Y(q,h)
                                            \qquad(q\ne0).
$$
用了同时反演偶性。于是 $w(q,h)$ 为正常数，旋转不变性使它在 $|p|>h$ 为同一值，实解析性延至所有 $p\ne0$。探针方差一迫使常数为一，二点核也相同。此时 $r_\delta=1$，$W$ 恒等，重新对任一固定分离三窗用 (4)，得到
$$
              B_{X^{[\delta]}}(\mathbf h)
                          -B_{Y^{[\delta]}}(\mathbf h)\to0 .          \tag{5}
$$

## 从一对高度到奇整数高度

把性质 $\mathcal E(\mathbf s)$ 定为 $S_X^{(m)}=S_Y^{(m)}$ 在指定时间频率 $\mathbf s$ 和全部横向 $\mathcal V_m$ 上成立。由 (1)–(3) 与上一步，给定的各阶平衡符号向量乘 $h$ 具有此性质。

若 $\mathcal E(\mathbf s')$ 成立，把任意三个槽的时间频率相加，保留其余槽，得 $\mathbf s$，则 $\mathcal E(\mathbf s)$ 也成立。事实上对任一低频分离窗组，在求和槽用三腿相加 (2) 的扩展窗组。由双侧择一分离，$\mathcal E(\mathbf s')$ 使两边高频积分完全相同，且归一因子也相同。用 (5) 有
$$
        B_{X^{[\delta]}}(\mathbf h)
           \big[\mathcal P_X(\mathbf s;\mathbf f)
                   -\mathcal P_Y(\mathbf s;\mathbf f)\big]=o(1)
$$
对有限三窗表的每一组都成立。最大系数的下界给方括号为零。取横向各槽小窗集中到 $\mathcal V_m$ 中给定构形，或在小盒内以乘积测试，便得相应密度相等。这一步也说明三枚槽不要求同号。

令 $m$ 为偶数，$l_i$ 为正或负的奇整数，$\sum_{i=1}^m l_i=0$。把每个 $l_i$ 拆成 $|l_i|$ 份相同符号的单位，合起来是平衡符号向量。必要时在任一组额外添若干对 $1,-1$ 使总槽数充分大。各组均有奇数个槽，可反复并三为一。因而
$$
                         \mathcal E(h\mathbf l)
                              \quad\text{对所有这样的 }\mathbf l.   \tag{6}
$$

## 射线取样与全律

固定 $\mathbf l$ 和横向分离窗 $\mathbf f$。由 (6) 用于 $(2j+1)\mathbf l$，[半平面插值 (2)](ray.md) 表明两层 $\mathcal P_Z(z\mathbf l;\mathbf f)$ 对一切 $z>0$ 相等。所有这样的射线在总和为零的时间频率空间内稠密。给定一个向量，取 $z\downarrow0$，前 $m-1$ 槽分别把 $s_i/z$ 就近取为奇整数，末槽取其负和，因 $m$ 为偶数，末槽也为奇整数。用时间积分的绝对可积性，得所有实向量的截面相等。于是全动量的正则区上密度相等，先在横向 $\mathcal V_m$ 上再用稠密性。

奇阶由翻号对称为零。按 [动量稿的消去例外分布](../intertwine/momentum.md#消去例外动量上的分布) 用聚类逐阶恢复全部 Schwartz 混合矩。次高斯给矩确定性，即 (2)。若只想验证全体切线是否相同，而且 (1) 的比较对每对实际切线都成立，也可以先把两场同时换单位得到任意正 $h$ 的比较。这种用法从 (6) 直接得到全部射线，无需半平面插值。对单个固定场对，(2) 保留了插值所给的加强。

## 仍需的输入

(2) 单独只是一条识别定理。在 (1) 的平面上无条件得到任意两条实际切线的白化矩相等，尤其压低四阶的格距间差，仍待解决。没有用三维正测度的相等代替二维横向的条件，也没有把横向全开集的相等当作已知事实。
