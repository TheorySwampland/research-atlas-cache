# 等距空间上的微分与反射

本端 ising-c4-08。采用[位置误差](position.md)及 07 的[同一总动量反演 (1)–(2)](../20261211-ising-c4-07-radial-comparison/commutator/reciprocity.md)，仍为伸缩不变概率下的候选推导。记
$$
 \begin{gathered}
   B_v=\iota^* e^{ivX} U,\qquad
   S_v=e^{ivX}U e^{ivy},\qquad C_v=\iota^*S_v=B_v e^{ivy},\\
   L=3+y\partial_y,\qquad
   J_v f(y)=e^{ivy}f(-y),\qquad
   R_v=\mathscr R(v).
 \end{gathered}
$$
这里 $B_v,C_v$ 是从位置轴到内部 Hilbert 空间的收缩，$S_v$ 是到膨胀空间的等距映射，$J_v,R_v$ 均为酉对合。下标 $v$ 为实数。$B_v$ 不与 06 的波 $B_g$ 混用。

## 微分恒等式

对每个 Schwartz 测试 $f$，
$$
             \boxed{\qquad B_v L f=-R_v B_v L J_v f .\qquad}          \tag{1}
$$
证明令 $w_p=e^{-ipX}\iota Z_p-\iota Z$。在反演 (2) 的首行乘 $p r$，其中 $r=v-p$，得到
$$
  \iota^*e^{ivX}\{p^2(w_p-w_v)\}
    -R_v\iota^*e^{ivX}\{r^2(w_r-w_v)\}=pr\,v v'_v .
$$
先取 $v\ne0$，上述各项关于 $p$ 连续且至多多项式增长。对 $p$ 作三次分布导数。由[位置误差稿 (5) 前的式子](position.md#回到位置)，
$$
       (p^2w_p)'''=i\sqrt c\,U\big((3+ipy)e^{ipy}\big),
$$
故 $r$ 项因三次求导变为加号。乘 $f$ 的 Fourier 系数积分即得 (1)。$v=0$ 用无零质量及强连续性得到。这个变形保留全部输出方向和相位。

取 $h\in C_c^\infty(\mathbb R^\times)$，在 (1) 代 $f(y)=h(-y)/(-y)$，则
$$
             i v C_v h=-R_v B_v (Lf)-C_v L(h/y).
$$
各项的符号也可由 $L(e^{ivy}g)=e^{ivy}(Lg+ivy g)$ 检查。因此对每个整数 $n\ge1$，设 $h_0=h,\ h_{k+1}=L(h_k/y)$，$f_k(y)=h_k(-y)/(-y)$，有
$$
       C_v h=\sum_{k=0}^{n-1}\frac{(-1)^{k+1}}{(iv)^{k+1}}
                R_v B_v L f_k + \frac{(-1)^n}{(iv)^n} C_v h_n
                                                       \quad(v\ne0). \tag{2}
$$
余项范数至多 $|v|^{-n}\|h_n\|$。取 $n=1$ 还得
$$
          \|C_v h\|\le \frac{2}{|v|}\|h'+2h/y\| .
$$
因 $\|h'+2h/y\|^2=\|h'\|^2+6\|h/y\|^2$，这也适用于一次 Sobolev 域中在零点迹为零的函数，由半轴 Hardy 不等式或在零处截断。若 $v$ 很大，$C_v$ 在该域比直接的收缩界多一阶。

## 位置和自旋

[位置误差 (2)](position.md) 给
$$
             \|\partial_v S_v h\|
                   =\|(XU+Uy)e^{ivy}h\|=O_{\epsilon,h}(|v|^{-1+\epsilon})
                                  \qquad(|v|\ge1).                  \tag{3}
$$
故 $S_{v+s}h-S_v h\to0$ 在 $|s|\le |v|^{1-\delta}$ 一致，$\delta>0$ 任意。求导由强连续性和位置图界合法。这是膨胀空间内的结论，(2) 仅在投影到常截面以后成立。

另置 $T_v=2jM/(v^2+M^2)$，$j$ 的方向按 $R_v$ 上的换轴因子正幂。对 $v\ne0$，
$$
 \begin{split}
    T_v B_v L f
     &=\iota^*e^{ivX}XU L f\\
     &\quad+R_v\left(\iota^*e^{ivX}(XU+Uy)L J_v f+
                                         B_v y J_v f\right) .        \tag{4}
 \end{split}
$$
确实先在有限自旋、正质量紧带上对 (1) 求导，用 $R'_v=i T_vR_v$ 以及 $Ly=yL+y$。右侧有底空间范数，故去截断得到真正的算子域结论。右侧对 $v\to0$ 强连续，故 (4) 在 $v=0$ 也成立，左边此时为 $2j M^{-1}B_0 L f$。用 (1) 的位置上盖还有
$$
             \|j M^{-1} B_0 g\|\le C\|y g\|
                             \qquad(g\in\operatorname{Dom}y).
                                                                    \tag{5}
$$
第一步对 $g=Lf$ 用 (4)，其中 $\|yf\|\le (2/3)\|yLf\|$，由分部积分即得。再对图稠密性，若 $g$ 在 $\operatorname{Dom}y$ 的图内正交所有 $Lf$，则每半轴上 $(1+y^2)g$ 为常数乘 $y^2$，图可积性迫使它为零。最后用闭图。

**范围。** (5) 控制总动量零时的一类读数。$N_p$ 单向量并未在该式中取得自旋半阶界，因直接的平面波原函数在无穷处约为 $1/y$。本页尚未处理这个端点。
