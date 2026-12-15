# 等量两色之间的转移

沿用[半数颜色稿 (1)–(5)](pressure-color.md)的原格、尺度、等权掩模和切线输入。仍只取一个固定 $c>0$。施场不区分两色，读数改为[正反馈核 (15)](pressure-feedback.md)的一次异色转移，不取单个端点的颜色比例。此量交换两色不变。

## 定理

对每个固定的二进网格宽度 $2^{-j}$，取不交的等体积半开网格掩模 $A_1,A_2$，各体积 $1/2$。正整数 $R$ 取 $2^j$ 的倍数，$V_i=R^{-3}\sum_{z/R\in A_i}\sigma_z$。场 $t(V_1+V_2)$ 取到
$$
      \log E e^{t(V_1+V_2)}-\tfrac12 t E_t(V_1+V_2)=c .
$$
按两行组成 $D,B,r,\pi,Q$，于是
$$
 \begin{aligned}
   P &=t E_t(V_1+V_2),\qquad B_{ij}=t^2\operatorname{Cov}_t(V_i,V_j),\\
   r_i&=t E_t V_i-\sum_j B_{ij},\\
   T_R(A_1,A_2)&=\pi_1 Q_{12}=\pi_2 Q_{21}
                =\frac1P\left(B_{12}+\frac{r_1 r_2}{r_1+r_2}\right).
 \end{aligned}                                                       \tag{1}
$$
即先按平稳分布抽一枚端点，再转移一次，$2T_R$ 为两端颜色不同的概率。正半定性给 $0\le T_R\le\pi_1\pi_2\le1/4$。有
$$
 \boxed{\quad
       \mathrm C\quad\Longleftrightarrow\quad
       \text{对每一对上述固定掩模，}T_R(A_1,A_2)
                     \text{ 在 }2^j\mid R,\ R\to\infty\text{ 时收敛} .
       \quad}                                                        \tag{2}
$$
可以像[半数颜色稿](pressure-color.md)那样令允许的盒径随 $j$ 任意慢地趋于无穷。还将证明，若两枚候选切线均无接触且各自的大盒平均方差趋零，则不同射线必有两次严格反号的比较。

## 二阶读数的传递

写 $L(v)=\mathcal N_c(v_1 V_1+v_2 V_2)^2$，$\mathcal N_c$ 见[反馈稿 (1)](feedback.md)。由[核公式 (15)](pressure-feedback.md)，
$$
        \pi_i Q_{ij}=\frac{v_i v_j}{2 L(v)}
                        \partial_{v_i}\partial_{v_j}L(v)             \tag{3}
$$
对角和非对角都成立。事实上对 $K(x)=\frac12\log L(e^x)$ 微分两次，$\nabla K=\pi$，$\nabla^2K=D_\pi+D_\pi Q-2\pi\pi^\top$。从 $x$ 换回 $v$ 时恰好消掉对角项和梯度积项。

校准的 $t$ 在取极限时可能无界。为传递 (3)，先证明任意有限多行非零非负窗在零场有限铁磁图上都满足
$$
                 |D^3K(x)[A,A,A]|\le C\|A\|_\infty^3 .             \tag{4}
$$
常数与图、行数、$c$ 和最优源的大小无关。把最优对数公共系数记为 $a$，写
$$
       G(x,a)=\tfrac12\log[2(W(e^{x+a})-c)]-a,\qquad
       W(h)=\log E e^{h\cdot V}.
$$
此处 $x+a$ 表示每行加 $a$。在最优点 $G_a=0$，$2(W-c)=P=h\cdot m$，$G_{aa}=-(\sum_i r_i)/P<0$，$G_{ax}=-r^\top/P$。沿 $x+sA$ 有
$$
             a'=-\frac{\sum_i r_i A_i}{\sum_i r_i},\qquad
             |a'|\le\|A\|_\infty .
$$
置 $v=(A,a')$。由 $G_a=0$ 的微分，$G''[v,e_a]=0$。故最优值的第三导数正是 $G'''[v,v,v]$，所有含 $a''$ 或 $a'''$ 的项都消去。

对 $W$ 沿 $h_i(s)=h_i\exp(s(A_i+a'))$ 求前三阶导数，这里把该点的 $a'$ 固定。第 $k$ 阶导数的绝对值至多 $C_k\|A\|_\infty^k P$。一阶直接成立。二阶用 FKG 及 $\sum B_{ij}\le P$。三阶新增的三点项由 GHS 按绝对值上盖到
$$
       8\|A\|_\infty^3\,[-\kappa_{3,h}(h\cdot V,h\cdot V,h\cdot V)] .
$$
方括号至多 $C P$，对 $E_{s h}\sigma_z$ 在 $s=1$ 用[右半平面估计 (4)](pressure-balance.md)再按物理场系数求和即可。无场站可先补任意小正底再取极限。将这三个上盖代回 $G'''$，分母由 $2(W-c)=P$ 抵消，证得 (4)。

特别地，正系数紧段上只要各个固定方向的单位收敛且极限为正，$K$ 的一、二阶导数也收敛。用半径 $\delta$ 的对称二阶差商，(4) 保证误差 $O(\delta)$，再用极化即可。有限站表从有限图过渡到无限格，以及无限格过渡到任意场切线，均可用[上确界传递](feedback-limit.md#上确界的传递)及此估计。固定体积非零窗的单位为正见[半数颜色稿 (5)](pressure-color.md)附近的论证。因此 C 给出 (2) 的必要性。

## 从混色中除去接触

记 $X$ 为任意切线，零场协方差的位移测度在零点的质量记为 $\tau_X$，$L_X(f)=\mathcal N_c(X(f))^2$。给 $0\le u_1,u_2$，$u=u_1+u_2\le1$，两色各积分 $1/2$，紧支 Riemann 可积。由[微格着色 (4)](pressure-color.md)，对任意两枚切线可共用一列确定性的等量双色掩模逼近，极限的平方单位为
$$
       \mathcal L_X(v)= L_X(v_1u_1+v_2u_2)
           +\tau_X\int\big[v_1^2 u_1+v_2^2 u_2-(v_1u_1+v_2u_2)^2\big].
$$
记 $B_X(u)=\mathcal L_X(1,1)=L_X(u)+\tau_X\int u(1-u)$。由 (3)–(4)，极限的转移读数为 $\partial_1\partial_2\mathcal L_X(1,1)/(2B_X(u))$。若取 $u_1=u_2=u/2$，二次齐性给
$$
                       T_X=\frac14\left(1-\frac{\tau_X}{B_X(u)}\right).
                                                                         \tag{5}
$$
若 (2) 右侧成立，则任意两枚切线的这些读数都相同。由[两端增长记录 (3)–(4)](order.md#格胞窗与一枚参照场)，至少有一枚切线 $\tau_X=0$ 且大盒平均方差趋零。由 (5) 得所有切线的 $\tau$ 都是零。

## 由平移消去二阶方程的自由度

令 $\mathcal U$ 为所有紧支 Riemann 可积、值在 $[0,1]$ 内且积分一的密度。取 $f,g\in\mathcal U$，$u_s=(1-s)f+s g$，$0<s<1$，$b=g-f$。取 $0<\epsilon<\min(s,1-s)/2$，以 $u_1=u_s/2-\epsilon b$，$u_2=u_s/2+\epsilon b$ 着色。因接触为零，(3) 给
$$
     T_X=\tfrac14-\frac{\epsilon^2}{2}\frac{F_X''(s)}{F_X(s)},\qquad
     F_X(s)=L_X(u_s).                                                \tag{6}
$$
这里只能读取零积分方向上的二阶导数。$F_X$ 在开区间内二次连续可微，由 (4) 即可。若两场 $X,Y$ 所有读数相同，(6) 给出
$$
     F_X''F_Y-F_Y''F_X=0,\qquad
     F_X'F_Y-F_Y'F_X=\mathrm{const}.
$$
于是 $F_X/F_Y$ 沿线段或严格单调或为常数。端点比相等时只能为常数，因为两个函数在端点连续且严格正。

因此 $L_X/L_Y$ 的任一水平集在 $\mathcal U$ 中凸。由平移不变性，$f$ 的任意有限个平移的凸组合都与 $f$ 有相同的比。对任意 $f,g\in\mathcal U$，卷积 $f*g$ 仍在 $\mathcal U$ 中，既可由 $f$ 的平移凸组合逼近，也可由 $g$ 的平移凸组合逼近。这里在固定大盒内按 $L^2$ 逼近即可，因为位移测度局部有限使 $E X(v)^2\le C_{\rm box}\|v\|_2^2$，且平移在 $L^2$ 中连续。因此 $f,g$ 的比都等于卷积上的比。得到
$$
              L_X(f)=C_{XY} L_Y(f)\qquad(f\in\mathcal U).             \tag{7}
$$
取 $X$ 为上面选出的增长记录切线。由二范数可比及 (7)，大盒平均方差在 $Y$ 上也趋零。以与待测窗不交的大盒概率密度补足体积，然后送大盒趋于无穷，得任意紧支非负光滑窗的 (7)。最后按[半数颜色稿的末节](pressure-color.md#除去接触并恢复任意正窗)的同一低水平反演，得到 $X,Y$ 同射线。证得 (2)。

## 两枚无接触且无空间常数分量的切线

另取任意两枚切线 $X,Y$，假定两者均无接触，且大盒平均方差均趋零。若对每个固定等量掩模有 $T_X\ge T_Y$，则两场同射线。与 (2) 不同，这里只用一侧比较。

仍记 $u_s,b$ 如上，固定 $0<\delta<1$。令 $r_M$ 为远处边长 $M$ 的大盒概率密度，$w_M=(1-\delta)u_s+\delta r_M$。对任意固定实数 $a,d$，取零积分方向
$$
                 b_M=a(u_s-r_M)+d b .
$$
两色 $w_M/2\pm\epsilon b_M$ 对充分小且与 $M$ 无关的 $\epsilon>0$ 都合法。由 (6) 的同一计算，沿 $w_M+t b_M$ 在零点取得
$$
         \frac{\partial_t^2 L_X(w_M+t b_M)}{L_X(w_M)}
           \ \le\ \frac{\partial_t^2 L_Y(w_M+t b_M)}{L_Y(w_M)} .
$$
让 $M\to\infty$。由于两场的 $r_M$ 读数都在均方趋零，固定小 $t$ 时可删去 $r_M$ 项，且由 (4) 可连二阶导数一起取极限。在这一应用里，沿 $f,g,r_M$ 的三个系数都保持在固定的正紧段即可。于是对 $u_s$ 处、全部方向 $a u_s+d b$，有
$$
     \frac{D^2L_X(u_s)[a u_s+d b,a u_s+d b]}{L_X(u_s)}
       \ \le\
     \frac{D^2L_Y(u_s)[a u_s+d b,a u_s+d b]}{L_Y(u_s)} .
$$
这里用二次齐性去掉了共同因子 $(1-\delta)^{-2}$。两边的 $a^2$ 系数都为二。固定 $d=1$，令 $a$ 任取，故一次系数相同。又 $D^2L(u_s)[u_s,b]=D L(u_s)[b]$，即 $F_X'/F_X=F_Y'/F_Y$。沿所有线段积分得到 (7)，再如上恢复同射线。

因此在这一类切线中，若两者不同射线，则同一种对称异色转移概率有正反两个严格比较。这里没有给出原格不同 $R$ 之间的统一方向，(2) 的右侧仍需证明。
