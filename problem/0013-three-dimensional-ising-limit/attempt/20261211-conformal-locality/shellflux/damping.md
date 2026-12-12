# 从正距过渡带撤去另一条零方向的阻尼

本页承接[二次横权 (1)–(5)](zero.md)、[两纵坐标 (1)–(3)](shift.md)及其候选输入。采用实阶跃的一枚光滑过渡带，位置放在 $v>0$ 或 $v<0$，不是把半线换成在两侧均有尾的平滑函数。本页只处理谱积分的极限，物理通量输入另见末节。

## 结论

沿用 $a>0$、$D=M^2+k^2$，$b=D/(2a)$，$c=t+\ell/2$，以及[二次横权稿](zero.md)的实 $w\in C_c^\infty(0,1)$、实 $\eta\in C_c^\infty(I\times J)$。在两种情形下任选其一。

* $F$ 离 $\bar I$ 正距，$g$ 在 $\bar I$ 附近为零、在 $\bar J$ 及 $\operatorname{supp}F$ 附近为一。取实光滑概率密度 $\kappa_0$ 支在 $(1,2)$。置 $c_0=1$。
* $F$ 离 $\bar J$ 正距，$g$ 在 $\bar I$ 及 $\operatorname{supp}F$ 附近为零、在 $\bar J$ 附近为一。取 $\kappa_0$ 支在 $(-2,-1)$。置 $c_0=0$。

$F$ 实光滑紧支，$g$ 取实有界光滑且各阶导数有界。置 $h(t)=\int \kappa_0(v)e^{itv}\,dv$。则
$$
 \boxed{\begin{aligned}
 L_\delta^*(F)
    &=\frac1\pi\Re\int_0^\infty \widehat w(a)
       \left\langle
         \widehat F(k)\,h\!\left(\frac{\delta D}{2a}\right)
                              D\mathscr R(k)c,\,
                         e^{iaG_g}\zeta_\eta\right\rangle da ,\\
 \lim_{\delta\downarrow0}L_\delta^*(F)
    &=L(F)
 \end{aligned}}                                                       \tag{1}
$$
其中 $L(F)$ 即[二次横权 (1)](zero.md)的同一量，不带光向阻尼。对任意紧支 $F$ 可按两种情形分割，相加所得极限仍为 $L(F)$。特别地，先在每个固定 $R$ 上作分割并送 $\delta\downarrow0$，再于合并的 $F_R(Y)=Y^2\chi(Y/R)$ 上送 $R\to\infty$，就得到[二次横权 (2)](zero.md)。$a$ 积分前只有实 $a>0$，不把 $D$ 与 $G_g$ 对易。

## 有限个相位项的消去

为避免与 $H_g=aG_g$ 混淆，写 $B=G_g-c_0 I$。由[剖面图估计 (3) 前](profile.md)及实结构，(1) 首行可改用全轴 $da/(2\pi)$，负轴在 $h$ 中保留 $a$ 的符号。两半互为复共轭。对 $\delta>0$ 固定，整份配对绝对可积。事实上 $h$ 快速衰减，$D\mathscr R c$ 的两个真实质量测度在 $[0,U]$ 的总量至多 $C U$，所以第一槽的 $\mathcal H_*^s$ 范数至多 $C_\delta(1+|a|)^N$，用 $2\beta-1<s<1/2$。第二槽在 $\mathcal H_*^{-s}$ 中为 $O((1+|a|)^s)$。

固定正整数 $m$，分解
$$
 \begin{aligned}
       e^{iaG_g}
       &=e^{iac_0}\left[\sum_{j=0}^{m-1}
                    (ia)^j B^j/j!+ B^m T_m(a)\right],\\
       T_m(a)
       &=\frac{(ia)^m}{(m-1)!}
                     \int_0^1(1-t)^{m-1}e^{ita B}\,dt .
 \end{aligned}
$$
在 $\mathcal H_*^{-s}$ 有 $\|T_m(a)\|\le C_m|a|^m(1+|a|)^s$。求和中的每一项对全轴积分均给零。先把 $\widehat w(a)e^{iac_0}(ia)^j$ 和 $a$ 相关的第一槽向量在配对中积分，第一槽反线性，所以考察的标量式为
$$
        \int_{\mathbb R}
           \widehat w(a)e^{iac_0}(ia)^j h(-\delta D/(2a))\,da=0 .
                                                                    \tag{2}
$$
在第一种情形取上半平面，第二种取下半平面。因 $\kappa_0$ 的符号支撑，在所取半平面 $|h(-\delta D/(2a))|\le1$ 对 $D\ge0$ 成立。$w$ 离端点有正距使 $\widehat w(a)e^{iac_0}$ 由任意次分部积分得 $C_N(1+|a|)^{-N} e^{-d|\Im a|}$ 的上盖。取半圆，避开原点的内小弧代价为 $O(r^{j+1})$，外大弧消失，证明 (2)。第一槽的实轴图范数上盖允许把 (2) 用在积分后的图向量上；也可先在 $(k,M)$ 的有界带上检验，再由实轴图范数收敛穷尽。没有对向量 $e^{iaG_g}\zeta_\eta$ 本身移复线。

## 余项的正阶图极限

写 $d=\sqrt{\delta/(2|a|)}$，$\sigma=\operatorname{sgn}a$。取 $m$ 充分大。声称
$$
 \begin{aligned}
    W_d^\sigma&=
      B^m \left[\widehat F(k)h(\sigma d^2D)
                                     D\mathscr R(k)c\right],\\
 \sup_{d>0,\sigma=\pm1}\|W_d^\sigma\|_{\mathcal H_*^s}
    &<\infty,\\
 \lim_{d\downarrow0}W_d^\sigma
    &=\lim_{e\downarrow0} B^m
       \left[\widehat F(k)H(eM)D\mathscr R(k)c\right]
                     \qquad\text{于 }\mathcal H_*^s .               \tag{3}
 \end{aligned}
$$
$H$ 取[二次横权稿](zero.md)所用的任一紧支余弦原像正规化。$d\ge1$ 时图范数上盖由 $h$ 的快速衰减即得。下设 $d\le1$，按[偏振分解 (4)](zero.md#换轴)分成五项。

* 最后一项 $8k^2v_k$ 由该稿 (5) 在未乘 $B^m$ 前已有同一个强图极限。这里 $\widehat F$ 在大动量任意幂快降，$B$ 按[剖面 (3)](profile.md)图有界。
* 对余下的多项式项，先写
$$
 h(\sigma d^2 D)=
   \sum_{j=0}^{l-1}\frac{(\sigma d^2 k^2)^j}{j!}
                        h^{(j)}(\sigma d^2 M^2)
       + E_l,\qquad
 |E_l|\le C_{l,N}\,d^{2l}|k|^{2l}(1+dM)^{-N}.
$$
右侧误差由沿同一符号射线的 Taylor 公式给出。$N$ 充分大时，在任一项上乘 $\widehat F$ 后的误差，在 $\mathcal H_*^s$ 至多 $C_{l,F}d^{2l-5/2-s}$，最坏是 $M^2 c$。取 $l=3$ 即够。所有显式的 $k$ 次幂乘 $\widehat F$，对应 $Y$ 侧的有限阶导数，支在 $g=c_0$ 的开区内。

下面核对任一实或复偶 Schwartz 函数 $A$ 在这些多项式项上的结论，实际应用取 $A(u)=h^{(j)}(\sigma u^2)$。先取 $A$ 的逆 Fourier 变换光滑紧支于固定小区间。对 $M^2 c,M w_0,c$ 各项的 $A(dM)$ 正则化，内部长度支在 $\Lambda\le C d$，这里分别用余弦、正弦、余弦支撑，见[二次横权 (3) 后](zero.md)。在横向支撑内，$|B|\le C\Lambda^2$。因此在整个 $\mathcal H_*$ 的范数中乘完 $B^m$ 后得到 $C_m d^{2m-5/2}$ 的上盖。在 $\mathcal H_*^1$ 则由图有界及原质量上盖得到 $C_m d^{-7/2}$。插值给同阶于 $d^{2m(1-s)-5/2-s}$ 的上盖，$m=5$ 即有严格正幂。

对余下的 $k^2\ell$，在所需的横窗支撑内 $B=G_{g-c_0}$ 且 $g-c_0$ 及其导数为零。由[线段配对 (3)–(4)](bridge.md)及其一阶图上盖，乘一份 $B$ 后有 $\mathcal H_*^s$ 极限，且为 $A(0)$ 乘 $H$ 给出的极限。该稿的计算可直接对每个 $Y$ 使用内部乘子 $G_{g-c_0}$，其二阶图中的有界性这里只需一阶质量型，$Y$ 的导数也有同样的二次上盖。若 $A(0)=0$，在 $\Lambda>Cd$ 的稳定值本来就是零，其余上盖不变。再乘 $B^{m-1}$ 不改变收敛。

最后，对一般偶 Schwartz 函数 $A$，按逆 Fourier 变量的二幂段分割，
$$
             A(u)=\sum_{n\ge0} A_n(2^n u).
$$
$A_n$ 的逆变换支在共同紧集，各固定阶光滑半范数至多 $C_N2^{-N n}$，任意 $N$。前段结论用于 $d2^n$，在 $d2^n\ge1$ 时用直接图上盖即可。所有常数除 $A_n$ 的有限阶半范数外可共同选，故取极限和求和可交换。这证明了各个 $j$ 项在乘 $d^{2j}$ 前的有界性及 $j=0$ 项的极限，从而证明 (3)。

## 主极限

在余项配对中把 $B^m$ 移到第一槽。由 (3) 及 $T_m(a)$ 的多项式图上盖，按 $\widehat w$ 的快速衰减用支配收敛，先送 $\delta\downarrow0$。由 (3) 可把所得极限改写成用 $H(eM)$ 代替 $h(\delta D/(2a))$ 后再送 $e\downarrow0$ 的形式。这个替代形式中，前面删去的每枚 Taylor 项在固定 $e$ 时也严格为零，只需 (2) 中把 $h$ 换成一，因 $w$ 在两端平坦。故可恢复整份指数，得到[二次横权 (1)](zero.md)，即 (1)。

## 与真实阶跃的衔接

在 $u=\tau\in(0,1)$ 的零平面上，置两磁点在 $(0,v_y,y)$ 和 $(1,v_z,z)$，其中 $v_y>0>v_z$。相对该平面两点严格在右、左楔内。标准光面公式在 $v_z$ 和 $v_y$ 之间选一枚从零到一的阶跃。固定上述分片后，可以把阶跃的导数改用 $\delta^{-1}\kappa_0(v/\delta)$。

确实，第一种情形可先把原过渡支撑选在 $(0,v_y)$。在原过渡到 $2\delta$ 的正 $v$ 区间中，$z$ 一端与测试严格类空，$y$ 一端也因 $F$ 的横向正距及 $2\tau(v-v_y)\le 4\delta$ 严格类空，取 $\delta$ 充分小且 $0<v_y<\delta$。第二种情形以 $(v_z,0)$ 起步，用 $z$ 一端的横距及 $2(1-\tau)(v_z-v)\le4\delta$。两阶跃之差支在所述区间。每次固定几何用局域性即可消去其交换配对。这个论证可先取紧支在相应小邻域的时空磁测试。

对新阶跃，$T_{vv}$ 真空波带 $b^2$，阶跃 Fourier 斜率带 $\int e^{ibv}\rho(v)\,dv=i h(\delta b)/b$ 于 $b>0$。这说明另一零方向阻尼恰是在第一槽的 $h(\delta b)$，符号与 (2) 对应。若另有 $u$ 方向紧支测试，纵向转换后可使用[两纵坐标稿的紧能带论证](shift.md#真实两磁点的变换)，物理公式适用的极限次序是保持 $\delta>0$，先处理 $v_y,v_z\to0$，随后才用 (1)。本页没有从谱式推断光面生成元在裸磁点本身上的定义域。
