# 固定薄支撑的三次梯度极限

ising-01 · Lacia。候选。接[正测度延拓](trace.md)，引用 t13w [三次容量 (1)][cap]、t16x [三标核 (2)][rho]、[相对切胞 (1)–(2)][cut]和 09 端[相对传递 (2)][rel]的候选输入。取任一实际磁切线 $X$，$g(r)=\sqrt{K_X(r)}$，$g(1)=1$，滑动幂端点 $1/2<\alpha\le\beta<3/4$。场单位的固定正倍数可吸收到剂量中。用最大范数球，三标核 $\rho$ 自身保留欧氏旋转对称。$b=b_X$ 为磁荷 $Q=Q_X$ 的梯度密度。

存在固定紧集 $E\subset[0,1]^3$ 上的奇异概率 $\mu$，满足[延拓稿 (1)](trace.md)，并有常数 $0<C_*<\infty$ 及严格正连续函数 $B_*:E\to(0,\infty)$。对任意严格正的 $v\in C(E)$，当 $t\downarrow0$ 时，
$$
 \boxed{\quad
 \begin{aligned}
     t^{-3} b(v\mu/t;x)&\longrightarrow B_*(x)v(x)^{-3}
                                        &&\text{在 }E\text{ 上一致},\\
     Q(v\mu/t)&=C_*-\tfrac12 t^2\int_E B_* v^{-2}\,d\mu+o(t^2).
 \end{aligned}
 \quad}                                                            \tag{1}
$$
这里的饱和值是沿 $\mu$ 正倍射线的上确界。未将它认作任意覆盖 $E$ 的外容量，也未把对 $\mu$ 的线性场当成有限方差读数。下文先给出光滑源上与层数无关的估计。[代价稿](cost.md)将其用于检验 09 端[三次能量尾][tail]的独立缺口。

## 支撑和权重

固定充分大的整数 $J$，令 $r_J=1$。以下 $j\ge J$，取
$$
 \begin{aligned}
 B_j&=2^{\lceil\sqrt{\log(j+2)}\rceil},\qquad r_{j+1}=r_j/B_j,\qquad
 g_j=g(r_j),\\
 N_j&=2^{\lfloor\log_2(g_j\sqrt{j\log^2j/(J\log^2J)})\rfloor},
         \qquad n_j=N_{j+1}/N_j,\\
 v_j&=g_j^2/N_j^2\asymp J\log^2J/(j\log^2j),\quad
 T_j=\sum_{l\ge j}v_l\asymp J\log^2J/\log j,\quad
 d_j=\sqrt{v_j/T_j}\asymp(j\log j)^{-1/2}.
 \end{aligned}                                                    \tag{2}
$$
$N_J=1$，$cB_j^\alpha\le n_j\le C B_j^\beta$，故 $n_j$ 为整数并可始终取 $4\le n_j\le B_j/100$。

从单位立方开始。每枚边长 $r_j$ 的保留胞中，先在以胞心为圆心、平行于前两轴的半径 $r_j/4$ 圆上取正 $n_j$ 边形的顶点。再将各点移至边长 $r_{j+1}$ 的二进子胞中心，以这些子胞为下一层。允许每点移动 $O((1+\log j) r_{j+1})$，每枚同层父胞须用同一平移图案。故兄弟间距至少 $c r_j/n_j\gg r_{j+1}$，下一层在父胞内部。各代闭胞并之交为 $E$。体积由 $N_j r_j^3\to0$ 趋零。每枚第 $j$ 代胞得质量 $1/N_j$，决定唯一概率 $\mu$。将树截至 $n$ 代，在各末胞中心的内三分之一填同一缩放光滑概率窗，质量为 $1/N_n$，得 $\mu_n$，弱收敛于 $\mu$。

可预先给任意可数套轴平行平移二进网格。第 $j$ 代安放子胞时，使它们与前 $\lfloor\log(j+2)\rfloor$ 套各自宽 $r_j$ 的界面相距至少 $2r_{j+1}$。各轴在候选邻域中每套至多禁去常数枚中心，故所许移动足够。各父胞原点相差 $r_j$ 的整倍数，因而仍可用同一图案。此附加选择只为[盒梯度](cost.md)使用。

## 每一代的实际磁荷

以下 $n$ 充分大，$T_n\le t^2\le1$，$h=\mu_n/t$。对第 $j$ 代任一保留胞 $C$，$J\le j\le n$，写 $Q_j=Q(h|_C)$，由平移与构造不依胞，$q_j=g_jQ_j$。有
$$
       Q_j\asymp \frac{1}{N_j\sqrt{t^2+T_j}},\qquad
       q_j\asymp\sqrt{\frac{v_j}{t^2+T_j}}\le C d_j.                \tag{3}
$$
常数在 $J$ 充分大后可统一。

先估计球质量。若 $r_{l+1}\le s\le r_l$、$J\le l<n$，一球只遇有界枚第 $l$ 代父胞，在每胞至多遇 $C(1+n_l s/r_l)$ 枚子胞，由圆周计数和容许移动远小于顶点间距。于是
$$
 \sup_x g(s)\mu_n(B_s(x))\le
 C\big[(r_{l+1}/s)^\alpha\sqrt{v_{l+1}}
                   +(s/r_l)^{1-\beta}\sqrt{v_l}\big].              \tag{4}
$$
在 $s\le r_n$ 用 $C(s/r_n)^{3-\beta}\sqrt{v_n}$，在 $s\ge1$ 用 $Cs^{-\alpha}$。对 $\mu_n|_C$ 在 $s\ge r_j$ 用 $C(r_j/s)^\alpha\sqrt{v_j}$。各段按二幂求平方和，各端均几何可和，故全表满足[延拓稿 (1)](trace.md)，且 $\mu_n|_C$ 的全尺度平方和至多 $CT_j$。这给 $\mu_n|_C$ 归一成概率后的三次直径能量上盖 $C N_j^2 T_j$，因以第一点为中心对其余两点分层即可。

反向，胞 $C$ 内任一支在末胞并上的概率 $\nu$ 满足
$$
 \mathcal E_X(\nu)\ge c\sum_{l=j}^n g_l^2
       \sum_{D\subseteq C,\ D\text{ 第 }l\text{ 代}}\nu(D)^3
 \ge c N_j^2\sum_{l=j}^n v_l .
$$
第一步逐三点使用共同祖先的 $g_l^2$ 之和至多为直径核的常数倍，第二步用 Jensen。由[容量 (1)][cap]还要与可用质量 $1/(tN_j)$ 取小。因 $T_n\le t^2$，得 (3)。

令 $q(s,x)=g(s)Q(h|_{B_s(x)})$。用 GHS 次可加，按球相遇的子胞给出 (4) 的同一上盖，将 $\sqrt{v_{l+1}},\sqrt{v_l}$ 换为 $q_{l+1},q_l$。细于末端用 $C(s/r_n)^{3-\beta}d_n$，粗于根用 $Cs^{-\alpha}q_J$。因而
$$
         \sup_{x,s>0}g(s)Q(h|_{C\cap B_s(x)})\le C d_j             \tag{5}
$$
对每枚第 $j$ 代胞成立，大于本胞的球按本胞荷上盖。

## 逐站三次幂的可和误差

对第 $j<n$ 代胞 $C$、子胞 $D$、$x\in D\cap\operatorname{supp}\mu_n$，记
$$
   S_j=n_j Q_{j+1},\qquad
   I(x)=\log\frac{b(h|_D;x)}{b(h|_C;x)} .
$$
存在常数 $c_1,c_2>0$，使
$$
          |I(x)-3\log(S_j/Q_j)|
             \le C(d_j^{2+c_1}+d_j^2 B_j^{-c_2})=:\epsilon_j,
            \qquad \sum_{j\ge J}\epsilon_j<\infty .               \tag{6}
$$

为核实系数，对 $u\in[0,1]$ 写 $I_u$ 为乘 $u$ 后的同一差，$\nu_u=\int_0^u b(sh|_C;\cdot)\,ds\, h|_C$，总质量 $Q(uh|_C)$。在[相对切胞][cut]中取 $R=2r_j$，删去的支持距 $x$ 至少 $c r_j/n_j$。由 (5) 其 $a,e$ 均至多 $C d_j$，且 $n_j=j^{o(1)}$，故空距条件对充分大的 $J$ 成立。由该稿 (1) 和沿剂量积分有
$$
       0\le I_u(x)\le C d_j^2 \log B_j,\qquad
       0\le Q(uh|_D)-\nu_u(D)\le C d_j^2\log B_j\, Q_{j+1}.
$$
特别 $1\le S_j/Q_j\le1+C d_j^2\log B_j$。故该稿 (2) 的 $E_D$ 至多 $C n_j^{2\beta} d_j^4\log B_j$。适当缩小 $c_1>0$ 后，
$$
 I_u(x)=\tfrac12\iint_{(y,z)\notin D^2}\rho(x,y,z)\,d\nu_u(y)d\nu_u(z)
                                    +O(d_j^{2+c_1}).
$$
再把 $\exp(I_u(x))-1$ 对 $d(\partial_u\nu_u)(x)\,du$ 积分。左边是 $S_j-Q_j$，右边由三槽对称是
$$
  S_j-Q_j=\tfrac16\iiint_{\text{不全在同一子胞}}
           \rho(x,y,z)\,d\nu_1(x)d\nu_1(y)d\nu_1(z)
                          +O(d_j^{2+c_1} Q_j).                    \tag{7}
$$
这里 $\partial_u\nu_u=b(uh|_C;\cdot)h|_C$，二次余项 $O(d_j^4\log^2 B_j)$ 已吸收。跨胞核与对角有正距，允许两槽在同胞碰合。

对 $I_1$ 及 (7) 的主项，同时将各点换成所属子胞的理想多边形顶点，各份 $\nu_1(D)$ 换成 $Q_{j+1}$。固定一槽的顶点后，其余两槽取独立均匀顶点，排除三槽全同，则直径核的未归一排除平均至多 $C g_j^2$。事实上半径比例 $a\ge c/n_j$ 内顶点占比至多 $Ca$，两槽同时在内的比例至多 $Ca^2$，小于最小间隔无贡献，故按 $2-2\beta>0$ 求和。相对位移至多 $C n_j(1+\log j)/B_j$，用[三标 Hölder 模 (2)][rho]及上面的质量误差，改动 $I_1$ 与 $(S_j-Q_j)/Q_j$ 均至多 $C d_j^2(B_j^{-c_2}+d_j^2\log B_j)$。顶点表的二次主项与首槽标签无关，由循环旋转及三标旋转对称。它恰为顶点表三次主项的 $3/S_j$ 倍。将 $(S_j-Q_j)/S_j$ 换成 $\log(S_j/Q_j)$ 仅损失 $O(d_j^4\log^2 B_j)$。这证明 (6)，其可和性用 (2) 及 $B_j\ge\exp(c\sqrt{\log j})$。

## 从截尾传至固定支撑

末胞 $C_n$ 上由[移场误差][shell]和 (4) 的末段，
$$
               b(h|_{C_n};x)=1+O(d_n^2),\qquad
              tN_n Q_n=1+O(d_n^2).
$$
沿 $x$ 的祖先望远镜相乘，得对任一第 $j$ 代胞 $C_j(x)$，
$$
 \boxed{\quad b(h|_{C_j(x)};x)
       =(t N_j Q_j)^3\exp\!\left(O\left(d_n^2+\sum_{l\ge j}\epsilon_l\right)\right)
       \asymp\frac{t^3}{(t^2+T_j)^{3/2}} .\quad}                   \tag{8}
$$
固定 $t$ 可送 $n\to\infty$，用[延拓稿 (2)](trace.md)传递 (3)、(8) 到 $h=\mu/t$。对 $x\in E$ 可用同一末胞的支撑点趋近。以下 $Q_j(t)=Q((\mu/t)|_{C_j})$，其 $t\downarrow0$ 极限 $C_j^*$ 存在，由单调性及 (3) 有 $C_j^*\asymp 1/(N_j\sqrt{T_j})$，取 $C_*=C_J^*$。

最后说明极限系数存在。固定 $k>J$，$x\in E$。将 $v\mu/t$ 分为 $C_k(x)$ 内的 $H$ 及外面的 $W$，由[相对传递 (2)][rel]，
$$
  b(H+W;x)=b(H;x)b(W;x)
                \left(1+O\left((n_{k-1}/B_{k-1})^\gamma\right)\right).          \tag{9}
$$
先对截尾窗使用，在固定 $k,t$ 以[延拓稿](trace.md)传递，连续 $v$ 可在每枚末胞取路径值。对 $v=1$，固定 $k$ 的外项随 $t\downarrow0$ 非增，在 $E$ 上一致收敛到一连续函数 $A_k$。确实，外项在各胞上有共同位置模，按[空球传递 (1)][path]取空内场，距离下盖只依 $k$。由 (8) 和 (9) 得 $A_k$ 严格正。对于任意严格正连续 $v$，外项夹在两份常数剂量之间，极限仍为 $A_k$。

记 $\delta_k=\sum_{l\ge k}\epsilon_l+(n_{k-1}/B_{k-1})^\gamma\to0$。先取 $v=1$。固定 $k$ 后，$t^{-3}b(\mu/t;x)$ 与 $A_k(x)(N_k C_k^*)^3$ 之比在 $t\downarrow0$ 时一致落入 $\exp([-C\delta_k,C\delta_k]+o(1))$。因此其对数在一致范数下满足 Cauchy 条件，极限指数记为 $B_*$，由 (8) 在根处有正下盖和有限上盖。一般 $v$ 的内项用本胞 $\max v,\min v$ 的常数场夹出，相比 $v(x)^{-3}$ 的额外对数误差至多 $3\operatorname{osc}_{C_k(x)\cap E}\log v$，一致趋零。得 (1) 首式。由[延拓稿 (3)](trace.md)沿 $s v\mu$ 从 $s=1/t$ 积到无穷，饱和值用常数剂量夹出，得次式。

[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
[rho]: ../../20261211-ising-kac-fold/response/packet.md
[cut]: ../../20261211-ising-kac-fold/response/cut.md
[rel]: ../../20261211-ising-c4-09/cosine/relative.md
[shell]: ../../20261211-ising-c4-09/polar/shell.md
[path]: ../../20261211-ising-c4-09/polar/path.md
[tail]: ../../20261211-ising-c4-09/polar/tail.md
