# 外部零面磁窗与法向两侧的共同作用

本页采用[磁点共轭 (1)–(5)](point.md)、[有侧法向式 (1)–(7)](normal.md)及[伴随稿](adjoint.md)的单切线候选输入。仍用 $E=1+a+b$，$B=1+b$，$\mathcal E_s=\operatorname{Dom}E^s$，$\mathcal D=\operatorname{Dom}(E^{1/2}B^{1/2})$。还记
$$
          \mathcal X=\operatorname{Dom}(E^{1/2}B^2),\qquad
          \delta_+=\beta-1/2 .
$$
均取所示正算子的图范数，负指数或星号表示对应的反对偶。

## 结论

令 $C$ 为一枚实零面磁窗
$$
              C=\iint l(v,y)\phi(0,v,y)\,dv\,dy ,
              \qquad l\in C_c^\infty(\mathbb R^2).
$$
其横向支撑与[法向稿](normal.md)内窗 $f$ 支撑有正距。$C$ 先取 $\mathcal D$ 上的型，后面用到的 $C\Omega$ 是 $\mathcal E_{-s}$ 中的向量，指数选为
$$
                    \delta_+/2<s<(1-\beta)/2 .
$$
开区间非空等价于 $\beta<3/4$。用 $A^\sigma_\epsilon$ 表该稿的有侧涂抹，则有
$$
 \boxed{\begin{aligned}
    &\big|\langle A_\epsilon^{\sigma *}\xi,C\Omega\rangle
                    -\langle C\xi,A_\epsilon^\sigma\Omega\rangle\big|
                            \le C_0 \epsilon^2\|\xi\|_{\mathcal X},\\
    &\|(A_\epsilon^+-A_\epsilon^-) C\Omega\|_{\mathcal X^*}
                                                    \le 2 C_0\epsilon^2 ,
         \qquad 0<\epsilon\le1.
 \end{aligned}}                                                       \tag{1}
$$
常数可依赖固定测试。特别地，两方向在有外部磁窗的向量上仍有同一主项，且右侧不需要 $C$ 的真空向量为普通 Hilbert 向量。证明的关键是两类图的指数有交，可以先固定 $\epsilon$ 再把外磁点贴到零平面。这里的 $A_\epsilon^{\sigma *}\xi$ 在 $\mathcal E_s$，$C\xi$ 用下文的 $\mathcal D^*,\mathcal D$ 配对。本页没有把 $C$ 定义成 $\mathcal X$ 中稠密域上的 Hilbert 空间算子。

## 一枚普通时空窗的图界

设时空测试 $F(u,v,y)$ 及其 $\partial_u,\partial_v,\partial_u\partial_v$ 导数均为有限测度，记四个全变差范数之和为 $N(F)$。则
$$
           \boxed{\quad
           \|\phi(F)\|_{\mathcal X\to\mathcal E_s}
                       \le C_s N(F),\qquad 0\le s<(1-\beta)/2 .
           \quad}                                                   \tag{2}
$$
这里 $\phi(F)$ 由磁点型积分。取两端的 $1+a,1+b$ 二幂段，输出段分别标 $A_1,B_1$，输入标 $A_2,B_2$，$A_i,B_i\ge1$。由[点型上盖 (3)](point.md)，块范数至多
$$
       C N(F)\,A_*^{\beta/2} B_*^{\beta/2}
                            \,d(A_1,A_2)d(B_1,B_2),\quad
          A_*=\max(A_1,A_2),\quad B_*=\max(B_1,B_2),
$$
其中 $d(c,d')=1$ 在两者比介于 $1/4$ 和 $4$ 时，余处取 $1/\max(c,d')$。确实当 $a$ 段有隙时，用一次关于 $u$ 的平移分部，把块夹于 $a_\text{out}T-Ta_\text{in}$ 上。谱隙 $\Delta>0$ 且输出在上方时，写
$$
       T=\int_0^\infty e^{-t a_\text{out}}
                       (a_\text{out}T-Ta_\text{in}) e^{t a_\text{in}}dt .
$$
代价至多 $\Delta^{-1}$，反向交换两端。$b$ 段同理，同时有隙时用混合导数。对有限测度可先按紧能带上的光滑矩阵元验证，积分分部用远截断即可。

在输出乘 $E^s$ 的费用至多 $C A_1^s B_1^s$，在输入图上可除 $A_2^{1/2}B_2^2$。$A_1,A_2$ 可比时得 $C A_*^{s+\beta/2-1/2}$，二幂可和。不相近时新增 $A_*^{-1}$，即使将 $A_2^{-1/2}$ 舍去、用 $O(1+\log A_*)$ 个较小段也可和。两份 $B$ 因子相同或更好。各块的范数和即给 (2)。该证明亦给两性质。

* 当 $N(F)$ 有共同上盖且 $F$ 以固定紧支近似单位作卷积再取回原窗，(2) 的算子在所列图范数下收敛。因为每个紧能带块上磁点型对位置具有一致的平移 Lipschitz 界，其余用上述共同可和上盖。
* $V_g$ 和 $V_g^*$ 在输入输出的图中都有界，由[点稿的保图证明](point.md#剖面保持的域)，其中任意 $B$ 幂可额外乘入。因此 (2) 也可共轭。只对真空，$\phi(F)\Omega$ 及 $V_g\phi(F)\Omega$ 还在 $\mathcal D$。此处用到的 $F$ 实际在 $v$ 方向有任意阶测度导数。用 $N_2(F)$ 表 $0\le j\le 2,\ 0\le i\le1$ 时所有 $\partial_u^i\partial_v^j F$ 的全变差之和。$A_2=B_2=1$ 时在输出乘 $E^{1/2}B^{1/2}$ 的费用至多 $C A_1^{1/2}B_1$，而足够高的两类段分别有 $A_1^{-1},B_1^{-2}$，故可和。这里仅需 $\beta<1$。得到范数上盖 $C N_2(F)$ 和同样的图收敛。

## 外磁点的真空腿

$C\Omega$ 由外部波 $\widehat l(b,k)J_X1$ 给出，$\widehat l(b,k)=\iint e^{ibv-iky}l(v,y)\,dv\,dy$。它属于 $\mathcal E_{-s}$，$s>\delta_+/2$。事实上
$$
  \int_0^\infty
       \left(1+\frac{M^2+k^2}{2b}\right)^{-2s} d\rho_X(M)
               \le C_s\left(b^{\delta_-}+b^{\delta_+}\right)
$$
由[磁质量上盖 (1)](../light/scalar.md)于 $\sqrt b$ 两侧按二幂求和。对 $\widehat l$ 用 $db\,dk/b$，在零端由 $\delta_->0$ 支付，大端任意快降。若 $C_\lambda$ 用 $\lambda^{-1}\chi(u/\lambda)$ 同时在 $u$ 上涂抹，$\chi$ 光滑紧支、积分一，则 $C_\lambda\Omega\to C\Omega$ 于 $\mathcal E_{-s}$，只须在上界中多用一个趋于一的有界乘子。

还可用 $C_g=V_g^* C V_g$，由[点共轭式 (1)](point.md)它正是把 $l(v,y)$ 换成 $l(v+g(y),y)$ 的零面磁窗。因此 $C_g\Omega=V_g^* C\Omega$ 也作为 $\mathcal E_{-s}$ 向量相等，因为两边先在 $\mathcal D^*$ 相等，且 $\mathcal D$ 在 $\mathcal E_s$ 稠密。外窗与内窗的横距没有改变。

## 法向近处

先证明一个普通局域公式。若上述 $F$ 紧支，$N_2(F)<\infty$，且其支撑与外磁窗的零面支撑有严格类空余量，则
$$
        \langle \phi(\bar F)\xi,C\Omega\rangle
                       =\langle C\xi,\phi(F)\Omega\rangle ,
                               \qquad \xi\in\mathcal X.             \tag{3}
$$
先把 $\xi$ 取为能量光滑向量，以小时间窗把 $C$ 换成 $C_\lambda$，$F$ 也小幅光滑。此时是通常实时间局域性，复化即可。保持外窗涂抹，先让内窗的近似单位收缩，(2) 和第二个图上盖处理两端。再令 $\lambda\downarrow0$，左侧用 $\mathcal E_s,\mathcal E_{-s}$ 配对。右侧把 $C_\lambda$ 当作型，两槽 $\xi$ 和 $\phi(F)\Omega$ 在 $\mathcal D$，按点型的弱连续性取极限。最后由各自图上盖延至 $\mathcal X$。同一式对 $C_g$ 成立。在 (3) 以 $C_g,V_g^*\xi$ 取代 $C,\xi$，即可将 $\phi(F)$ 换成 $V_g\phi(F)V_g^*$，此时要求的是内窗与移位后的外窗有严格类空间隔。

现在取 $\chi_0$ 在 $u=0$ 附近为一的实光滑紧支窗，支撑足够小，使 $L_g(u)$ 的两个内窗分别同移位后的外窗和原外窗严格类空。具体所有 $v$ 差有公共上盖，固定横距正下界，取 $2|u||\Delta v|<|\Delta y|^2$ 即可。对 $A_\epsilon^\sigma$ 在 $u$ 上乘 $\chi_0$ 的近处部分，其关于 $u$ 的密度是
$$
           -6\sigma\epsilon^2\,\mathbf1_{\sigma u>0}
                                \,\chi_0(u)(u+i\epsilon)^{-4} .
$$
固定 $\epsilon>0$ 时 $N_2$ 有限，允许原点跳跃。由 (3) 及其共轭式得 (1) 首行在这部分的精确等式，误差为零。

## 法向远处与符号

在用 $1-\chi_0$ 的部分，对上式绝对积分以及一次 $u$ 导数的积分均为 $O(\epsilon^2)$，横向和纵向的固定窗费用有界。故 (2) 与真空腿的 $\mathcal D$ 上盖、$C$ 的两个上盖即给 (1) 首行。减去正负两式后，由[法向稿 (1)](normal.md)在 $\mathcal D^*$ 有相同的真空向量，且两者本身均在 $\mathcal D$，于是得 (1) 次行。

等价地，保留整个 $u$ 轴时
$$
        A_\epsilon^+-A_\epsilon^-
                  =-6\epsilon^2\int_{\mathbb R}
                                   \frac{L_g(u)}{(u+i\epsilon)^4}\,du .
$$
对真空严格为零，对 (1) 的外磁窗向量是 $O(\epsilon^2)$。这一步没有得到一般 $\xi,\eta\in\mathcal X$ 之间同阶的矩阵元上盖。
