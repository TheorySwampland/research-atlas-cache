# 两张真面的单孔、双孔互信息

**ising-05，条件证明。** 固定实际切线，采用本端[平板响应 (1)–(4)](../information/strip.md)、[板厚变化 (1)](../information/gap.md)、[单孔标定 (1)–(4)](hole.md)、[同面双孔 (3)–(5)](pair.md)的原格输入与 03 端[板内指数屏蔽 (1)](../../20261211-ising-c4-03-even-channel/trace/slab.md)。两篇平板稿的直接推导核对见[复核](review.md#平板)。

## 结论

两张记录 $\xi,\eta$ 分别在高度 $0,T$，$T>0$。记 $a$ 为底面半宽 $s$、中心 $x$ 的方孔，$b$ 为顶面半宽 $r$、中心 $y$ 的方孔，$o_0,o_T$ 为各自面上孔外的记录。以下字母也指孔内记录。取[单孔稿](hole.md)的单位 $a_s,a_r$，两个互信息记作
$$
    \mathsf I_s(T)=I(a:\eta\mid o_0),\qquad
    \mathsf I_{s,r}(T,y-x)=I(a:b\mid o_0,o_T).
$$
互信息用自然对数，已对所给记录平均。取平板稿的 $D_X,K_X$，则
$$
 \boxed{\begin{aligned}
     \lim_{s\downarrow0} a_s\,\mathsf I_s(T)&=\tfrac12 D_X(T),\\
     a_s a_r\,\mathsf I_{s,r}(T,z)\,d^2z
                       &\ \rightharpoonup\ \tfrac12 K_X(T,z)\,d^2z
                         \qquad(s,r\downarrow0).
 \end{aligned}}                                                     \tag{1}
$$
孔径可独立缩小，第二式可用任意多项式增长的连续测试。这里 $\xi,\eta$ 是同一份样本的两面，允许 $z=0$。与[同面双孔 (1)](pair.md)的 $2j_X^\circ$ 相比，板内只有一份连接两孔的配分函数，其混合对数差的系数是一；两面外部的配分各只读一孔。

特别，对 $0<T_0<T_1$ 有
$$
 \boxed{\quad
  \lim_{s\downarrow0}a_s[\mathsf I_s(T_0)-\mathsf I_s(T_1)]
   =2\lim_{s,r\downarrow0}a_s a_r
          \int_{T_0}^{T_1}\!\!\int_{\mathbb R^2}
                     \mathsf I_{s,r}(T,z)\,d^2z\,dT .
 \quad}                                                            \tag{2}
$$
这需要[板厚变化 (1)](../information/gap.md)。不是将整顶面信息直接按每个小孔相加。

## 一面的小孔似然

先在原格做，各正长度按同一格距取整。只考虑 $T$ 在正紧区间内，位置先限于紧集。按平板稿用 $A=A_{16s}^x$、$B=B_{16r}^y$ 分别在底面上侧、顶面下侧取磁窗，$H,H'$ 为固定正磁参考窗。$H$ 在底面上侧，$H'$ 在顶面下侧，不要求落在板内。写
$$
 \begin{aligned}
   w&=\Gamma_\xi(A,H),\qquad v=\Gamma_\eta(B,H'),\\
   \alpha_s&=(E[A\mid\xi,\eta]-u_0 A)/w,\qquad
   k_{s,r}=\Gamma_{0,T}(A,B)/(wv).
 \end{aligned}
$$
$\Gamma_\xi,\Gamma_\eta$ 只给出对应单面，$\Gamma_{0,T}$ 同时给出两面。$\alpha_s,k_{s,r}$ 为平板稿中下标用 $16s,16r$ 的量。记
$$
     d_a=(1-E[\cdot\mid o_0])u_0 H,\qquad
     d_b=(1-E[\cdot\mid o_T])u_T H' .
$$
这里 $u_T$ 只给出顶面。

只改变 $a$ 为 $a'$，对底面上侧的半宽 $C_*s$ 侧顶壁取[同面双孔 (3)](pair.md)的似然 $K_a$，按只给出 $\xi$ 时的均值一归一。$C_*$ 是固定大数。令 $\Delta_a$ 表此改动造成的变化。记 $U$ 为从底孔到固定小倍板厚的短段振幅，$V$ 为顶端对应量。由[真实短段振幅 (4)–(6)](../../20261211-ising-c4-03-even-channel/plane/refined.md)的单面部分及清洁 Harnack，可取
$$
 \begin{gathered}
 U\asymp w,\quad V\asymp v,\quad U\le C s^p,\quad V\le C r^p,\\
 E U^2\le C s^3,\quad E V^2\le C r^3,\quad E U^2V^2\le C s^3 r^3 .
 \end{gathered}                                                     \tag{3}
$$
$U,V$ 仅读各自面上固定小片内、各自孔以外记录。末式用两面间隔和原格相对表。$U,V$ 的定义及矩上盖不需将水平坐标限在紧集，只是同固定 $H,H'$ 作比较时会用这一限制。

对只读底端固定正距外上侧的任意可积 $G$，
$$
   \left|\Gamma_\xi(K_a,G)
       -\frac{\Delta_a u_0 H}{w}\Gamma_\xi(A,G)\right|
          \le C s^\delta U E[|G|\mid\xi].                          \tag{4}
$$
证明与[同面双孔 (5)](pair.md)的行列式相同。此处在[有号秩一 (4)–(5)](../../20261211-ising-c4-03-even-channel/annealed.md)中保留[逐表 (3)](../oscillation.md)的条件一次范数。具体地，给小壁后 $G$ 与 $H$ 的预测差减去某系数的倍数，振荡至多 $C s^\delta U E_\xi|G|$。分别配 $K_a$ 与 $A$ 的清洁壳替身，再消去系数即可。$\Gamma_\xi(K_a,H)=\Delta_a u_0 H$，因为给壁后 $H$ 在外。

令 $\ell_a=E[K_a\mid\xi,\eta]$。这是给底面后，换孔时顶面记录的律对原律的密度。将 (4) 用于 $G=\mathbf1_E$ 和 $\mathbf1_E G_0$，$E$ 跑遍顶面事件，按条件密度比较有
$$
 \begin{aligned}
   \ell_a-1&=(\Delta_a u_0 H)\alpha_s+O(s^\delta U),\\
   \Gamma_{0,T}(K_a,G_0)
      &=\frac{\Delta_a u_0 H}{w}\Gamma_{0,T}(A,G_0)
                               +O(s^\delta U\|G_0\|_\infty).
 \end{aligned}                                                     \tag{5}
$$
次式的 $G_0$ 为有界远读数，允许读顶面。先对有限远壁的各事件传条件密度，给出顶面后即为同时对该壁任意函数的界，因可用有限维总变差。顶侧对应式同理。

## 单孔

设 $R_a=d\pi(d\eta\mid a,o_0)/d\pi(d\eta\mid o_0)$。由 $\ell_a$ 的定义，$R_a^{-1}=\int\ell_a\,\pi(da'\mid o_0)$。因 $|\Delta_a u_0 H|\lesssim U$，$\alpha_s$ 一致有界，由 (5)
$$
          1-R_a^{-1}=d_a\alpha_s+O(s^\delta U).
$$
左边在真实律下均值零。用 $-\log(1-z)=z+z^2/2+O(|z|^3)$ 和 (3)，得
$$
          \mathsf I_s(T)=\tfrac12 E[d_a^2\alpha_s^2]+o(s^3).       \tag{6}
$$
亦有 $R_a^{\pm1}=1+O(U)$。由 Bayes，给出顶面任一子资料后，底孔条件律对只给 $o_0$ 时的密度比也是 $1+O(U)$。$U$ 不读底孔，这一步允许再按顶面子资料作条件平均。

## 双孔

令 $R$ 为给定 $o=(o_0,o_T)$ 后两孔联合律对其条件边际积的密度。取顶侧的 $K_b,\ell_b$ 与改动 $\Delta_b$。格上只改一孔时，相应的板内近壁似然需除以 $\ell_a$ 或 $\ell_b$。同时给出两壁后，改变可分开计算，故
$$
           \Delta_a\Delta_b\log R
                 =\log\left(1+
                  \frac{\Gamma_{0,T}(K_a,K_b)}{\ell_a\ell_b}
                       \right).
                                                                    \tag{7}
$$
确实上下外部的单孔项在四表比中消去。底侧 $K_a$ 在壁上作为函数的形状由内半盒决定，按单面律归一时所用常数在 (7) 中也消去。

给出 $\xi,\eta$，把 $K_b-1$ 投到顶侧半宽为板厚固定小倍的外壁，所得函数上盖 $C V$，因原均值一是只给顶面时取的，振荡由[逐表影响 (1)](../oscillation.md)与 (3) 给出。内区的预测函数只用顶面和该外壁。将 (5) 次式用于此函数，再对顶端重复，第二次把 $A-u_0 A$ 投到对应底侧外壁并用 $C U$ 上盖，得
$$
       \Gamma_{0,T}(K_a,K_b)=
           k_{s,r}(\Delta_a u_0 H)(\Delta_b u_T H')
                           +O((s^\delta+r^\delta)UV).
                                                                    \tag{8}
$$
对远的水平间距，不用固定的参考窗。两处外壁上的中心化预测分别以上述 $C U,C V$ 控制；给定两面后按[板内指数屏蔽 (1)](../../20261211-ising-c4-03-even-channel/trace/slab.md)控制两壁间的协方差。因此对所有水平距离均有
$$
   |\Gamma_{0,T}(K_a,K_b)|\le C U V \exp(-c|x-y|/T).
$$
$\ell_a,\ell_b$ 均一致有正下盖。将 (7) 的四表比先乘对应两孔的交叉概率再对换入图样求和，得到
$$
           |R-1|\le C U V e^{-c|x-y|/T}.                           \tag{9}
$$
由此 $\mathsf I_{s,r}(T,y-x)\le C s^3 r^3 e^{-c|x-y|/T}$，用 $E U^2 V^2$ 及一阶项消失。

在紧集内把 (7) 左边换成 $\Delta_a\Delta_b(R-1)$，误差 $O(U^2V^2)$。对换入的两孔各依给定 $o$ 后单孔边际独立平均，左边即 $R-1$。右边的 $k_{s,r}$ 在原配置上，和两个换入值无关。由 (6) 后的单孔条件密度界，
$$
 \int \Delta_a u_0 H\,\pi(da'\mid o)=-d_a+O(U^2),
 \qquad
 \int \Delta_b u_T H'\,\pi(db'\mid o)=-d_b+O(V^2).
$$
故 $R-1=k_{s,r}d_a d_b+o(UV)$。用 (9) 展开熵，一阶项消失，得到
$$
        \mathsf I_{s,r}(T,y-x)
            =\tfrac12 E[k_{s,r}^2 d_a^2 d_b^2]+o(s^3 r^3).         \tag{10}
$$

## 从格到场

固定 $s,r,T$。两面有缺口时的联合预测强收敛，按[平板稿末节](../../20261211-ising-c4-03-even-channel/trace/slab.md#从格到场)先分片、退边，再把边条加回，孔边也只是有限直线段。给出无界区域时，目标先取有界柱函数，远处补充记录按任意共同实场相对表一致消失。

对 $R_a,R$ 还需条件密度强收敛。均写成两份底孔条件律之比，先把所给两面记录截至水平大方框。给定截断内的记录，框外与底孔的条件概率密度比一致为 $1+O_{s,T}(L^{-\alpha})$，$L$ 是框的半宽，中心取在底孔。对分子分母各用一次，故截断误差在原格一致消失。对固定大框，在底面上选截圈使底孔在内，截圈半宽小于 $T/2$。顶面整组在立方外。按[四核式 (3)–(4)](../../20261211-tangent-uniqueness/fk/projection.md)，截去底面圈边的窄带，四核的外组允许同时有两面片，联合投影强收敛已如上说明。补回窄带时按[片迹 (3)](../../20261211-tangent-uniqueness/fk/subplane.md)的逐格实场界，给定顶片只多共同场。得到固定框的强收敛。极限的大框截断可以用相同的比值界，也可把各框密度在共同时空场中先取一次极限，按有限柱测试确定条件密度。因所有密度有一致两边界，熵随之收敛。

因此 (6)、(9) 的熵上盖及 (10) 均能传到切线，右侧只涉及真实一面与两面预测。用固定 $H=A_1^0$、$H'$ 取相应顶面反射，若其高度与 $T$ 有特殊关系也无妨，因为 $w,v,d_a,d_b$ 都按各自单面计算。对 (6) 将 $x$ 以紧支概率权 $\chi$ 积分。对 (10) 将 $x,y$ 以 $\chi(x)\varphi(y-x)$ 积分，$\varphi$ 先取紧支连续。按[单孔 (1)](hole.md)，$a_s d_a^2 d^2x$、$a_r d_b^2 d^2y$ 的极限分别为 $M_0^H,M_T^{H'}$，两份质量在共同样本下有一致高矩。[平板稿 (3) 及两端极限](../information/strip.md)使随机系数可由有限格分片逼近再取极限。于是两式右侧分别给 $D_X(T)/2$ 和 $\int K_X(T,z)\varphi(z)d^2z/2$。由 (9) 的熵上盖，允许多项式增长权，也可在 $T$ 的正紧区间上积分。联同[板厚变化 (1)](../information/gap.md)即得 (2)。
