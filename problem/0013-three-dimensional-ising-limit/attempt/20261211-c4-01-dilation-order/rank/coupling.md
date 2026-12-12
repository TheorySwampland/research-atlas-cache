# 真窗与代理窗的等荷比较

ising-01 · Lacia。候选。沿用[分离树 (1)–(6)](partition.md)及[代理校准 (1)–(4)](calibration.md)，另用 05 端[清环 (1)–(2)][barrier]与[虚角混合系数非负][coeff]。只用实段 $0\le t\le2$。给定各节点自己的磁荷，奇差的磁系数严格为零，因而对一条路径不必把全部 $b_A^2$ 相加。

## 实轴校准

取满足[原格试验 (4)–(5)](partition.md#原格试验)的有限树。对每枚末叶 $D$，从真窗 $v_D$ 乘一个 $[0,1)$ 内的实数获得 $V_D(t)$，使 $J(V_D(t))=t m_D$。单腿正分式给存在且剂量严格递增。对非叶 $A$ 作
$$
    f_A^v(y)=J\Big(\sum_D V_D(y)\Big)/m_A,\qquad
    V_A(t)=\sum_D V_D(u_A^v(t)),\qquad f_A^v(u_A^v(t))=t ,
                                                                    \tag{1}
$$
儿子指标记 $D$。所有读数均在首根前，因为合窗逐站不超过原总真窗。按[磁荷混合系数][coeff]，$f_A^v(y)-y$ 是只留跨儿子项的非负非减函数。因此 $f_A^v$ 在 $[0,2]$ 连续、增量至少为参数增量、从零增至至少二。由此逆函数固定零、严格递增且 $0\le u_A^v(t)\le t$。归纳给出全部真窗。没有要求其逆函数能在任意指定的复区域上单值。

写真窗归一给壁读数为 $1+E_A^v(t)+iO_A^v(t)$，代理用[校准稿](calibration.md)的 $1+E_A(t)+iO_A(t)$。有
$$
     \|O_A^v(t)\|\le C t b_A,\qquad
     \|E_A^v(t)\|\le C t^2 b_A^2,\qquad l(O_A^v(t))=t m_A .         \tag{2}
$$
在末叶，先用以所选点 $x_D$ 最近站为心、半宽约 $\delta r_D/16$ 的内壁。真窗全在内壁的半径四分之一以内，内壁与类壁之间有缓冲。该尺度的格二点根乘未换单位的真磁荷至多为 $C_\delta t b_D$，故只要 $\epsilon$ 小就可用[清环 (1)–(2)][barrier]。再向类壁投影即得 (2)。这里容许真窗本身的配分任意小。

在父节点，按[合并的积式](calibration.md#一步合并的相对余项)写 $k^v,I^{v,e},I^{v,o}$。只需该稿 (4) 首行，用 (2) 的归纳界即得，常数可依两个归纳常数。投影儿子奇部的主项费用至多为 $C_\delta t b_A$，余项为奇上盖的 $1/32$，投影儿子偶部至多为偶上盖的 $1/32$。奇增量为 $O(t^3 b_A^3)$，偶增量的最低次来自两枚奇部的积及其中心化，费用只依赖奇上盖，其余偶增量为 $O(t^4 b_A^4)$。先取奇常数充分大，再取偶常数充分大，最后缩小 $\epsilon$ 支付多两阶的项，得到 (2)。这里合并用 $y=u_A^v(t)\le t$。

## 在相同荷参数处取差

定义
$$
      a_A=\sup_{0\le t\le2}\frac{\|O_A^v(t)-O_A(t)\|}{b_A},
       \qquad
      e_A=\sup_{0\le t\le2}\frac{\|E_A^v(t)-E_A(t)\|}{b_A^2}.
$$
它们均有共同上盖。对任一非叶，记 $\bar a,\bar e$ 为儿子中的相应最大值。则
$$
 \boxed{\begin{aligned}
     a_A&\le \bar a/32+C\epsilon^2(\bar a+\bar e),\\
     e_A&\le \bar e/32+C\bar a+C\epsilon^2(\bar a+\bar e).
 \end{aligned}}                                                     \tag{3}
$$

先令儿子都使用相同 $y\in[0,2]$。差记为 $\Delta$。由归一积逐项相减，
$$
 \begin{aligned}
     |\Delta k|+\|\Delta I^e\|
           &\le C b_A^2(\bar a+\epsilon^2\bar e),\\
     \|\Delta I^o\|&\le C b_A^3(\bar a+\bar e).
 \end{aligned}                                                       \tag{4}
$$
确实无条件均值中的单项为零，$I^e$ 去除了全部单儿子项。其偶差若来自一枚儿子的偶部，则还要乘另一枚偶部、两枚奇部或分母与一的差。奇增量从一奇一偶或三奇开始。两个分母均离零至少 $1/2$，相减分母多出的 $\Delta k$ 已在首行支付。几何常数只用 $b_D\le C_L p_{AD} b_A$ 和儿子数上盖。

两组在每枚儿子的奇部差都有零磁系数，故由 (4) 及父盒的局部磁泛函界
$$
           |f_A^v(y)-f_A(y)|
             =|l(\Delta I^o)|/m_A\le C b_A^2(\bar a+\bar e).
$$
取 $y=u_A^v(t)$、$x=u_A(t)$。由真窗实轴增量下盖，$|x-y|\le|f_A^v(x)-f_A^v(y)|=|f_A^v(x)-f_A(x)|$，得到
$$
                    |x-y|\le C b_A^2(\bar a+\bar e).              \tag{5}
$$
将两份输出都先在儿子参数 $y$ 比较。投影子奇部差、偶部差的费用分别至多为 $\bar a b_A/32,\bar e b_A^2/32$，其中使用[投影 (6)](partition.md#原格试验)及 $\sum p_{AD}=1,\sum p_{AD}^2\le1$。增量之差由 (4) 支付。

最后只移动代理的参数，由 $y$ 移到 $x$。校准前的代理父读数在 $\Omega$ 全纯，由[校准稿 (3)–(4)](calibration.md)及投影分别有上盖 $C|y| b_A$ 与 $C|y|^2 b_A^2$。对实 $0<y\le2$ 取半径 $y/8$ 的圆，Cauchy 给两部导数上盖 $C b_A,C b_A^2$。零点处以连续性传递。故 (5) 引入的归一误差至多 $C\epsilon^2(\bar a+\bar e)$。合并得到 (3)。全程没有对真窗的空间形状或剂量导数作一致假设。

## 固定粗层

先固定小常数 $\lambda>0$，再减小 $\epsilon$，由 (3)
$$
       \max(a_A,\lambda e_A)
                  \le\tfrac12\max_D\max(a_D,\lambda e_D) .
$$
由末叶共同上盖，当末层深度 $l_0\to\infty$，对固定的第 $k$ 层有
$$
    \max_{|D|=k}\sup_{0\le t\le2}
      \big(\|O_D^v(t)-O_D(t)\|+\|E_D^v(t)-E_D(t)\|\big)
                     \le C 2^{k-l_0}.                              \tag{6}
$$
允许原格、全部下层参数及窗口随 $l_0$ 改变。给定第 $k$ 层各壁，异类内区独立，把归一读数逐枚相乘再取零场均值可知
$$
    \sup_{0\le t_D\le2}
     \left|\frac{M(\sum_{|D|=k} V_D(t_D))}
                         {\prod_{|D|=k}M(V_D(t_D))}
            -\frac{M(\sum_{|D|=k} U_D(t_D))}
                         {\prod_{|D|=k}M(U_D(t_D))}\right|
                     \le C_k 2^{k-l_0}.                            \tag{7}
$$
这里的 $C_k$ 可以很大。只在固定 $k$ 后送 $l_0$，见[两条校准路径 (6)–(9)](../terminal/feedback.md)。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[coeff]: ../../20261211-conformal-locality/choice/magnetic/delete.md
