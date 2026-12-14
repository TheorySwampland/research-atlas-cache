# 真长度截断下的应力波守恒与单向耗散

## 同一模型的三个量

沿用[特征线稿](characteristic.md)的全部候选前提和记号。另用 [02 零动量支撑 (1)–(3)][zero]、[03 正弦 Green 式 (3)–(4)][green]、[正弦单点 (1)–(2)][imp]、[正弦比较 (9)][vert]。这里的时间是内部波方程的传播时间。$L_R=\mathbf1_{\Lambda\le R}$，$\Pi_R=1-L_R$。用未经单位化的正弦、余弦变换，$p,R>0$，
$$
 \begin{gathered}
 f_p(t)=p e^{-pt},\qquad
 c_{p,R}(m)+i s_{p,R}(m)=\int_R^\infty f_p(t)e^{imt}\,dt
                              =\frac{p e^{(-p+im)R}}{p-im},\\
 d_R=\tfrac12 J_\ell[\sin(MR)/(MR)],\qquad
 T_p(R)=e^{-pR}d_R,\\
 V^e_p(R)= L_R(J_t c_{p,R}+T_p(R)),\qquad
 V^o_p(R)= L_R J_w s_{p,R}.
 \end{gathered}
$$
$T$ 用标量迹通道。$V^e,V^o$ 分别是横反射偶、奇的波。下文对这些随 $R$ 变化的波，内积或范数用 $\int_0^\infty 2R\,dR$，$V_p=V^e_p\oplus V^o_p$。这三个量都可从单条切线上给定的应力谱、长度投影和这几枚波读出。

**精确守恒与严格相关损失。** 令 $C_X(p)=\|T_p\|^2$，$L_X^o(p)=\|V_p^o\|^2$。有
$$
 \boxed{\begin{aligned}
 \|V^e_p\|^2+L_X^o(p)
       &=C_X(p)=\int_0^\infty\frac{\log(1+m^2/p^2)}{8m^2}
                                                 d\rho_{\ell,X}(m),\\
 \langleV_p,V_q\rangle
       &=C_X((p+q)/2)-\frac{2(p-q)^2}{(p+q)^2}\frac{Q(p,q)}{q^2}.
 \end{aligned}}                                                     \tag{1}
$$
在每条非固定切线上，第二行严格小于 $\langleT_p,T_q\rangle$，只须 $p\ne q$。两波等范数，故这里也比较了归一化的相关。若将纯迹输入按两个参数各取不同的正系数相加，输出范数严格更小。若只将其中一个系数反号，不等号严格反向。任意有限个同号系数同样收缩。

**真实延迟的方向。** $V^o_p$ 只取 $R$ 以后发出的波在真长度 $\le R$ 的部分，不用补偿项。令 $U_p^o=(U_p-U_{-p})/2$，这里 $U_{-p}$ 按有号参数的原换轴式定义，等于横反射作用在 $U_p$。有
$$
 \boxed{\qquad
 -p^3 (L_X^o)'(p)=
         \|U_p^o\|^2+p^{-2}\|M U_p^o\|^2=:j_X(p).
 \qquad}                                                          \tag{2}
$$
对非固定切线，$L_X^o$ 在整个正半轴上严格递减。两动量全波公式 (1) 用到 $J_t,J_\ell,J_w$。单向式 (2) 的左侧只用真实剪切正弦列及真长度，右侧则用换轴和迹。由 (1) 还得到每个端点的总量约束
$$
           \int_p^\infty j_X(u)\,\frac{du}{u^3}\le C_X(p).          \tag{3}
$$

## 1　补上短时间段

给定 $R$，截到 $0<t<R$ 的余弦波在 $\Lambda>R$ 上是 $(1-e^{-pR})Z$，正弦波在此为零。前者由 $J_c=J_t+J_\ell/2$ 的余弦支撑和 $J_\ell$ 的零时间值，亦可由 [02 显式尾 (3)][zero] 直接代入。$\Pi_R d_R=-\Pi_R Z$。于是
$$
 \Pi_R Z_p=\Pi_R(-J_t c_{p,R}-T_p(R)+J_w s_{p,R}).
$$
右端括号内三份真实自旋标签两两正交。其 $L_R$ 投影在横反射下分成 $-V_p^e,V_p^o$。对 $p,q$ 作实内积，按 $2R\,dR$ 分层得
$$
       K(p,q)=S(p,q)+
        \langleT_p,T_q\rangle
                  -\langleV_p,V_q\rangle.
$$
确实余弦和正弦两个未投影的乘积之和是
$pq e^{-(p+q)R}(m^2+pq)/((p^2+m^2)(q^2+m^2))$。
而 $\int_0^\infty e^{-2pR}\sin^2(mR)\,dR/R=\log(1+m^2/p^2)/4$，可对 $m$ 微分。两个对角积分均由谱累计线性上盖收敛，故亦可极化。现在用[特征线 (1)](characteristic.md) 即得 (1)。

这个证明允许把 $d_R$ 换成任何同一标量迹通道中的短时间补偿，只须外投影仍等于 $-\Pi_R Z$ 且所用范数有限。选取均匀短段使右端显式。

## 2　反号动量解出奇波

对同号和反号分别写
$$
 \begin{aligned}
 K_\pm(p,q)&=\langle\Lambda Z_p,\Lambda Z_{\pm q}\rangle,\\
 S_\pm(p,q)&=\int_0^\infty 2R\,dR
       \int (c_{p,R}c_{q,R}\pm s_{p,R}s_{q,R})\,dD_X,\quad
 F_\pm=K_\pm-S_\pm .
 \end{aligned}
$$
$S_+=S$。短段补偿在反号时不变。故
$$
             F_-(p,q)-F_+(p,q)
                      =2\langleV_p^o,V_q^o\rangle.
                                                                    \tag{4}
$$
下文用 $x=p+q,\ y=p-q,\ w=(p^2-q^2)^2/(pq)$，$0<y<x$。反号输入的有理特解 $S(p,-q)$ 指将[特征线稿](characteristic.md)的有理式形式代入负的第二变量，**不能**直接当作 $S_-$。以下是恢复正确边界的关键：
$$
                  w(S_--S(p,-q))=4x^2 a'(x/2),\qquad
        a(u)=\tfrac12\int \frac{u}{u^2+m^2}\,dD_X(m).               \tag{5}
$$
撇号为普通导数。$S_-$ 的被积系数为
$$
 \frac{pq}2\Re\frac{1}{(p-im)(q-im)(x/2-im)^2}.
$$
乘 $w$ 后拆为 $2x^2\Re(((p-im)(q-im))^{-1}-(x/2-im)^{-2})$，第一项给 $wS(p,-q)$，第二项给 (5) 右侧。这样 $y=0$ 处无需延拓奇异的单项。

特征线稿 (4) 的能量展开也适用于第二槽改成 $-q$。其中 $q\partial_q,q^2\partial_q^2$ 不变，$R_{-q}$ 的偏振变为共轭，$\mathcal L S(p,-q)$ 正好抵消新的有理质量项。由 (5) 乘 $w$ 后特解的改动不影响混合导数。因而
$$
 \begin{aligned}
 -\partial_x\partial_y(w F_\pm)
  =\frac{p^2-q^2}{p^3q^3}\big[
   c\|U_p-U_{\pm q}\|^2
    +pq\|h_p-MU_{\pm q}/q\|^2
    +\tfrac12(p-q)^2(\|h_p\|^2+\|h_q\|^2)\big],
 \quad c=(p^2+q^2)/2 .
 \end{aligned}                                                     \tag{6}
$$
这里两个分母均用正数，$B_{-q}=B_q$。两边的 $wF_\pm$ 均在 $y=0$ 为零，且在 $y$ 固定、$x\to\infty$ 时为零，未投影项用 Cauchy 即可。因此 (7) 的正积分表示对反号也成立。特别有更强的矩阵约束
$$
 \left[C_X((p_i+p_j)/2)-\tfrac12(F_++F_-)(p_i,p_j)\right]_{ij}
                          \succeq0,                                \tag{7}
$$
因为这正是 $V^e$ 的 Gram 表。与已知的 $F_--F_+$ 平均正性不同，(7) 同时用了迹谱的固定总量和两符号之和。

取 (6) 负号行，固定 $x$，记 $u=x/2$。由 (4) 和 $F_+(u,u)=0$，左侧括号内的原函数 $wF_-=8y^2 L_X^o(u)+O_x(y^4)$。右边方括号趋于 $4u^2 j_X(u)$，前因子为 $2y/u^5+O_x(y^3)$。比较一次项给 $-8(L_X^o)'(u)=8j_X(u)/u^3$，即 (2)。所有微分仅在正紧参数段，$S_-$ 直接用 (5) 前的正段积分或其显式系数。

由 (1) 有 $L_X^o(p)\le C/p$，故积分给 (3)。若在某一真区间未严格递减，$U_p^o$ 在该开段为零，按换轴后实解析性在全正轴为零。由 [03 Green (4)][green]，$J_w[M/(M^2+p^2)]=e^{-p\Lambda} W$，其中 $W$ 为零参数局部波。按 [03 正弦单点][imp] 及[逐条等价][center] 即得固定，矛盾。

## 3　累计的奇波能量不会漏掉稀疏的迹

置 $\ell(X)=L_X^o(1)$，$j(X)=j_X(1)$。沿任何实际轨道有
$$
 \begin{aligned}
 (\partial_t+1)\ell(\sigma_t X)&=j(\sigma_t X),\\
 \int_I b(\sigma_t X)\,dt&\le C\int_I j(\sigma_t X)\,dt+C,\\
 \int_I j(\sigma_t X)\,dt&\le C\int_I b(\sigma_t X)\,dt+C .
 \end{aligned}                                                     \tag{8}
$$
$I$ 是任意有限对数区间，$b$ 为单位距离迹二点。第一式直接由 $L_X^o(p)=\ell(\sigma_{-\log p}X)/p$、$j_X(p)=p\,j(\sigma_{-\log p}X)$ 得出。最后一式用特征线 (5) 及 [03 相对比较][rel] 的 $B_1\lesssim P(X)^2$，按[负指数第 4 节](index.md)处理区间端点。下面证中式。

记 $v_u=U_u^o$。单位尺度上 $j$ 是它在质量一次图中的平方范数。写 $j_u=j(\sigma_{-\log u}X)$，有
$$
 \|v_u\|\le\sqrt{u j_u},\qquad
 \|M v_u\|\le u^{3/2}\sqrt{j_u},\qquad
 \|L_l v_u\|\le C\sqrt{u j_u}\min(1,(ul)^{1/2+\eta}).
$$
最后一式用 [03 Green (3)][green] 的同一证明，横反射负消去全偶首项，也见[负指数 (4)](index.md)。令
$$
 g_u(r)=\tfrac12\int_{|1-u|}^{1+u}e^{-rt}dt .
$$
由 [03 Green (4)][green] 和[正弦差 (1)][imp]，
$$
 \sqrt{\Delta_X^-(1)}
     =\left\|2\int_0^\infty g_u(\Lambda) v_u\,\frac{du}{u^3}
                                       \right\|_{\operatorname{Dom}M}
     \le C\int_0^\infty \min(u^\eta,u^{-1/2})\sqrt{j_u}\,\frac{du}{u}.
                                                                    \tag{9}
$$
为核验右边，在 $u\le1/2$ 时，$|g_u|+|g'_u|\le C u e^{-r/2}$，短长度界给普通范数和导数乘子的范数至多 $C u^{2+\eta}\sqrt{j_u}$。质量型再付 $C u\|M v_u\|$。这里用[负指数 (5) 前](index.md)的正弦分拆，导数只乘向量本身。在 $u\ge2$ 时 $\|g_u\|_\infty\le1,\ \|g'_u\|_\infty\le C u$，图范数至多 $C u^{3/2}\sqrt{j_u}$。中段一致有界乘 $\sqrt{j_u}$。故在一次图内绝对收敛。

将 (9) 右侧平方并按可积的对数卷积权作 Cauchy。在 $I$ 上积分，平移 $\log u$ 的端点损失至多 $2|\log u|\sup j$，对权可积。再用 [03 正弦比较 (9)][vert] 在好点 $P\le K\sqrt b$ 上吸收 $b$，坏点由 $b<P^2/K^2$ 吸收，和特征线 (10) 同。由此得 (8)。用 $\ell$ 代替两个积分中的 $j$ 也成立，费用只多两端常数。对任意伸缩不变测度 $m$ 满足 $0<\int b\,dm<\infty$，不需总质量有限，直接对 (9) 及好坏点积分，由 (2) 的正积分表示和 Tonelli 得
$$
                   \int b\,dm\asymp\int j\,dm=\int\ell\,dm .
$$

## 4　加上时间相位会怎样

(1) 的等范数沿正实轴成立。在复化的 Hilbert 空间中，取 $z=a+ib$，$a>0$，将 $f_p$ 改成 $z e^{-zt}$，余弦与正弦系数各自作复线性延拓。$T_z,V_z$ 用同一公式。则在每条非固定切线上
$
 \boxed{\qquad
        \|V_{a+ib}\|_{\rm int}^2>C_X(a)=\|T_{a+ib}\|_{\rm int}^2
                      \qquad(0<|b|\le a).
 \qquad}                                                           \tag{10}
$
下标 $\rm int$ 仍用 $2R\,dR$。因此直接猜测截断输出在加相位时仍不超过纯迹输入，正好遇到严格的反向效应。

在 $|\Im z|<\Re z$ 将[特征线稿](characteristic.md)的型恒等式双线性延拓。为明确实结构，可在内部空间底层实 Hilbert 空间上先取实内积，然后复化，实、虚部均指这份复化。$Z_z=Z-v_z$ 的正长度指数尾用 [02 零动量 (3)][zero] 将正参数换成 $z$，短端用 $v_z$ 的普通界。$\Lambda^2 Z_z$ 的一次图全纯性由 [07 换轴导数 (3) 后][speed] 的复调和估计给出，在任一局部闭子扇区使用 $\Re(z^2)>0$。$U_z$ 用 $Y_z+R_z$ 定义，不把非实动量代入无界的高自旋旋转。$T_z,V_z$ 的普通积分范数在整个开右半平面局部有界且全纯，直接用 $\int_R^\infty z e^{-zt}e^{\pm imt}dt$ 的两式，质量高端有 $O(1/m)$，$R$ 有指数尾。

写 $\widetilde G(x,y)=G(x,iy)$，$G$ 是特征线稿 (6) 的左侧原函数，$x=2a,\ y=2b$，只需 $0<b<a$。代 $p=z,q=\bar z$，由双线性差平方
$
 \mathcal D(z,\bar z)=-4\left[
     (a^2-b^2)\|\Im U_z\|^2+a^2\|\Im h_z\|^2+b^2\|\Re h_z\|^2
                      \right].
$
于是
$
 -\partial_x\partial_y\widetilde G(x,y)
        =-4ab\,\mathcal D(z,\bar z)/|z|^6\ge0.
$
这次 $w=-16a^2b^2/|z|^2$ 为负。按 (1) 的内积计算，$\widetilde G=|w|(\|V_z\|_{\rm int}^2-C_X(a))$。在固定 $y$ 下 $x\to\infty$ 时趋零，由显式尾的尺度换算，$|b|/a\le1/2$ 时 $K,S$ 各为 $O(1/a)$。在 $y=0$ 也为零。故同样作特征矩形积分；源在任一此类矩形中有严格正开集，因为正实轴上 $h_a\ne0$。这给 (10) 的内点以及 $|w|$ 乘上该差对 $b>0$ 的严格递增。送 $b\uparrow a$，用固定小矩形和积分向量连续性得边界严格性。无须在边界预设 $MU_z$ 的范数。

**未决。** $L_X^o$ 的单向性只用真实剪切波，耗散控制了整份迹，量纲损失已从特征线 (9) 的三降为一。仍不能把 $\int \ell$ 当端点项扔掉。[偏振稿](polarization.md)用完整的两参数表限制耗散的频率分布。

[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[green]: ../../20261211-ising-c4-03-even-channel/ray/green.md
[imp]: ../../20261211-ising-c4-03-even-channel/ray/impedance.md
[vert]: ../../20261211-ising-c4-03-even-channel/ray/vertical.md
[center]: ../../20261211-ising-c4-03-even-channel/ray/center.md
[rel]: ../../20261211-ising-c4-03-even-channel/ray/relative.md

[speed]: ../../20261211-ising-c4-07-radial-comparison/wave/speed.md
