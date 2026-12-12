# 慢调制与一枚样本函数的交换

本端 ising-c4-07，Lacia。采用[慢快分离 (1)](separation.md)、[多次乘积 (1)](power.md)、[多次取样 (1)–(3)](../wave/multiple.md)、[02 角相位分部 (3)–(4)](../../20261211-ising-c4-02-entropy/audit/moment.md)及其上游候选条件。取伸缩不变概率。$E=\mathbb R^\times$，$\eta_v=v^2\rho|_E$，$\rho$ 是条件位置律，$v>0$ 为调和频率。沿用
$$
 D_s=(1+M^2/s^2)^{1/2},\qquad L_v=2J/(v^2+M^2),\qquad
 U_p(g)=W_{p,v}(g)=\eta_v(e^{ipx}g) Z_v,\quad g\in C_c^\infty(E).
$$
$L_v$ 与 02 所引角稿中的符号相反。本页只用 $|p|$ 大而 $|p|\le v^{1/10}$。不要求 $|p|$ 有固定幂下界。

## 结论

任取 $g,h$ 两枚固定紧支光滑离零窗，支撑不相交。设 $|p|,|q|\in[cP,CP]$，$P\to\infty$，$CP\le v^{1/10}$。对 $F$ 为固定有限个实光滑紧支离零位置读数 $\eta_v(k_i)$ 的光滑函数，至多多项式增长，
$$
        \boxed{\qquad
         \langle U_p(g),F(\eta_v)U_q(h)\rangle\longrightarrow0 .
             \qquad}                                                 \tag{1}
$$
同号情形用本端[同号零点](../chart/same.md)；两份调制相对 $v$ 均为负时用 06 异号零点即可。与无 $F$ 的[分离稿](separation.md)相比，此处允许任意固定的样本权。

## 去相位后的三阶估计

对一枚窗先证
$$
   \boxed{\quad
      \|D_{vP}( L_v U_p(g)-U_p(xg))\|
                    \le C_g P^{-1/6}
                 \quad(cP\le |p|\le CP).
         \quad}                                                      \tag{2}
$$
令 $A(p)=e^{-ipL_v}U_p(g)$，暂在稍大的同侧倍率段上工作。由 [06 图界](../../20261211-c4-06-exterior-response/packet/band.md#图范数)，其 $D_{vP}$ 图范数一致有界。具体普通项用非负大窗，质量项用 $\|M U_p(g)\|\le C_g v(1+|p|)$。将证
$$
                         \|D_{vP}A'''(p)\|\le C_g P^{-1/2}.         \tag{3}
$$
这只需三次微分，恰好消去换轴后的二次项。由中心差商，控制 $A'$ 的图范数只付 $C/d+Cd^2P^{-1/2}$，取 $d=P^{1/6}$ 即得 (2)，因 $U_p'=iU_p(xg)$。

写 $g(x)=\int\varphi(t)e^{itx}dt$，按[完整换轴 (1)–(2)](../global/vector.md)有
$$
 U_p(g)=-\int \varphi(q-p)
       \left\{\mathscr R(v+q)\,B_v(q)+q^2v^2\mathcal E(q,v)\right\}dq ,
           \qquad B_v(q)=q^2(N_v-\nu(v)v_q).
$$
先看第一项，设 $c_v(q)=(M^2+(v+q)^2)/(M^2+v^2)$。在 $\mathscr R(v+q)$ 的积分下施以 $\partial_p-iL_v$，相当于对被乘的波施以
$$
            \partial_p+\partial_q(c_v(q)\,\cdot\,) .
$$
由 $\partial_q\mathscr R(v+q)=iL_{v+q}\mathscr R(v+q)$，按 02 角稿 (4) 先限质量、自旋再去带。重复三次，若将 $c_v$ 全换成一，$\varphi(q-p)$ 的导数全部相消，仅余 $\varphi(q-p)B_v'''(q)$，其中 $q^2 N_v$ 已经消失。用 02 角稿 (3)，
$$
 \begin{aligned}
   \|D_v B_v'''(q)\|&\le C|q|^{-1/2}(1+|q|/v),\\
   \|D_v \partial_q^j B_v(q)\|&\le C_j\big(
             \sqrt v\,|q|^{2-j}+|q|^{5/2-j}(1+|q|/v)\big)
                                             &&(0\le j\le2).
 \end{aligned}
$$
高频区间是 $P\le v^{1/10}$。$q=0$ 处 $q^2\nu(v)v_q$ 的前两阶导数趋零，故第三阶按通常局部可积函数读。乘迅降核后首项付 $O(P^{-1/2})$。对含至少一次 $c_v-1$ 或其导数的项，用
$$
    |\partial_q^j(c_v-1)|\le C_j (1+|q|)^2/v
$$
及上述三阶界。三次操作产生的乘子系数至多为 $C (1+|q|)^6/v$，但使用这一总幂时需防止乘 $\sqrt v$ 的损失。具体在 $|q|\le v$，未标记的 $c_v$ 及导数有一致界，标记的差至多 $C(1+|q|)/v$，故总费用至多
$$
        C\big(v^{-1/2}(1+P)^3+v^{-1}(1+P)^{7/2}\big)
                                     \le C'P^{-1/2}.
$$
在 $|q|>v$ 用迅降核吸收所有多项式。整个推导可先在有限质量与自旋带验证分布导数，再借上盖去带。$D_{vP}\le D_v$。

接触项仅含 $|j|=2$，$L_v$ 在其上模至多 $2/v$。正行令 $z=iM$，除去固定系数后为
$$
        q^2\frac{v^2}{(v+q+z)^2}
                        \left(\frac q{q-z}-\frac v{v+z}\right),
$$
负行反号。先乘 $\chi(q/v)$，其中 $\chi=1$ 于 $|q/v|\le1/4$，支在 $|q/v|\le1/2$。余段将 $p$ 微分留给 $\varphi$，用完整式两边的 $D_v$ 多项式界和迅降消去。该界在原侧也可直接用 $\|D_v v^2\nu(q)Z_v\|\le Cq^2\sqrt v$，见 [06 频段式 (4) 后](../../20261211-c4-06-exterior-response/packet/band.md#图范数)。内段把 $p$ 微分移回 $q$。含 $v/(v+z)$ 的项第 $j$ 阶导数在 $D_v$ 图中至多 $C_j v^{5/2-j}$。对含 $q/(q-z)$ 的项，用 $D_v v^2/(v+q+z)^2$ 及其第 $k$ 阶导数的 $C_k v^{-k}$ 上盖，$q^3/(q-z)$ 的质量二次范数在第 $j$ 阶导数处至多 $C_j |q|^{5/2-j}$。前两阶在零处连续，第三阶局部可积。角微分和普通微分合计三次，乘 $\varphi$ 积分后至多 $C(v^{-1/2}+P^{-1/2})$。这证明 (3)。

## 慢乘子的代价

固定一枚非负 $k_0\in C_c^\infty(E)$，在 $g,h$ 和所有 $k_i$ 及其导数的支撑上为一，且 $|k_0'|^2\le C k_0$。可先将 $F$ 乘一个关于 $\eta_v(k_0)$ 的固定紧截断。去掉该截断的普通内积误差随截断半径增大一致消失，由多次稿的全部紧集矩和 $|\eta_v(e^{ipx}g)|\le C\eta_v(k_0)$。以下考虑已截断的 $F$，常数可依赖截断及各窗。对 $D_{vP}$ 的图与对偶图，$F$ 是一致有界的乘子，且
$$
 \begin{aligned}
    \|D_{vP}^{-1}[M^2,F] U_q(h)\|&\le C v^2 P,\\
    \|D_{vP}^{-1}[J,F] U_q(h)\|&\le C v^2 P .                         \tag{4}
 \end{aligned}
$$
第一式由质量速度 $\Gamma_F\le C v^2$ 得到。确实每个 $\eta_v(k_i)$ 的速度平方受 $C v^2\eta_v(k_0)$ 控制，导数系数仅在 $\eta_v(k_0)$ 有界处非零。由[02 质量型 (2)](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面) 的对角估计极化，$[M^2,F]$ 从 $D_{vP}$ 图到对偶图的范数至多 $C v^2P$。同一输入或[幂稿末节](power.md#迭代与光滑函数)给乘子界。对复函数分成实虚。

对第二式令 $Q=\eta_v(e^{iqx}h)$，以 $T_i=\eta_v(k_i)$ 记含 $i=0$ 的慢读数。由[幂稿 (1)](power.md#结论) 的乘积与链式法则，
$$
    [J,F]QZ_v
       =\sum_i QF_i(J T_i Z_v-2iv T_i Z_v)
          -\frac12\sum_{i,j} QF_{ij} B(T_i,T_j) Z_v
          -\sum_i F_i B(T_i,Q) Z_v .                               \tag{5}
$$
这里 $B$ 是幂稿的双对易子，含两个输入各自的 $v^2$ 因子。$F$ 的常数值在 (5) 相消。$QF_i$ 普通有界，质量速度平方至多 $C v^2P^2$，所以在 $D_{vP}$ 对偶图中一致有界。固定 $k_i$ 时
$$
                       \|D_v^{-1}J T_i Z_v\|\le C_i v^2 ,
$$
由[二次矩 (1)](../wave/second.md)或[02 角矩 (1)](../../20261211-ising-c4-02-entropy/audit/moment.md)；用 $D_{vP}^{-1}\le P D_v^{-1}$ 即得第一组项的所需界。其余各项在普通范数就足够。$B(T_i,Q)$ 的单次读数至多 $C v^2 P\,\eta_v(k_0)$，乘积项至多 $C P\,\eta_v(k_0)^2$，因 $Q$ 的剖面只求一次导数。$B(T_i,T_j)$ 同理，其中含 $k_0'$ 的乘积项可用 $|k_0'|^2\le C k_0$，或用另一枚固定的大紧窗控制全部。用多次稿的有限阶矩及 $QF_{ij}$ 有界即得 (4)。

## 两个位置的分离

置
$$
             a=\frac{vP}{\log^2 P},\qquad R_a=(M^2+a^2)^{-1}.
$$
由[慢快分离 (1)](separation.md)，
$$
       \|((M^2+v^2)R_a-1)U_p(g)\|=o(1)                              \tag{6}
$$
且可换成 $q,h$ 及乘任意固定剖面。因在 $M\ge c vP/\log P$ 的部分，所用乘子至多 $C/\log^2P$，余下部分用该稿的普通范数上盖。

将 (2) 用于两端，并用 $D_{vP}^2R_a\le C\log^4P/(vP)^2$，有
$$
 \begin{aligned}
    2J R_a U_p(g)&=(M^2+v^2)R_a U_p(xg)+o(1),\\
    2J U_q(h)&=(M^2+v^2) U_q(xh)+O((vP)^2 P^{-1/6})
                      \quad\text{在 }D_{vP}\text{ 对偶图}.
 \end{aligned}
$$
这里 $(M^2+v^2)D_{vP}^{-2}\le(vP)^2$。第一式与 $FU_q(h)$ 配对，第二式与 $F^*R_a U_p(g)$ 配对。$J$ 从第一式移到第二端时，(4) 的误差至多 $C\log^4 P/P$，第二式误差至多 $C\log^4 P/P^{1/6}$。移回 $M^2+v^2$ 使其与 $R_a$ 相邻时再用 (4) 首行，仍为 $o(1)$。移动 $J$ 可用 $D_{vP}$ 图及对偶图配对，因为 (5) 中的乘积均在幂稿的 $\mathcal D$，$R_a$ 保持共同谱。结合 (6) 得
$$
          \langle U_p(xg),F U_q(h)\rangle-
                       \langle U_p(g),F U_q(xh)\rangle=o(1).
$$
在支撑分离的矩形上，将 $\bar g(x)h(y)/(x-y)$ 一致逼近为有限和光滑紧张量，各自仍支在分离的稍大区间内；若支撑交错，先作有限分割。误差受 $F$ 与二次位置测度的局部一致质量界控制。即得 (1)。

**限制。** 本页仅用两枚快相位配任意固定的慢读数。更多相位都慢于每个固定幂时，尚不能把它们逐一作为 (1) 中的 $F$。
