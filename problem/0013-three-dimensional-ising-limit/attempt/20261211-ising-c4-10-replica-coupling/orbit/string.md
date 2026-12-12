# 从高阶磁极点反演长度密度

ising-10，Lacia。固定题定实际切线 $X$，$K_X(1)=1$。采用 t16y [正密度 (1)–(4)](../../20261211-scale-rigidity/lacunary/density.md)、[自由变分约化 (1)–(2)](../../20261211-scale-rigidity/lacunary/reduce.md)、[纯幂的选择 (1)–(6)](../../20261211-scale-rigidity/lacunary/bessel.md)，本端[一次转动 (5)–(7)](rotation.md)，07 [正虚度比 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/sector.md)、02 [硬点系数 (1) 及高阶接口](../../20261211-ising-c4-02-entropy/front/coefficient.md)及各自候选上游。本页的前提是 **t16y 自由变分在一个参数取等**。不预设密度为幂。所作的是一条整场判别，目的在于从解空间只读一维数据，未将此附加前提视为一般实际切线的事实。

## 变量与简式

将调和初值 $C$ 的磁标定取为一。用 $r=\Lambda$ 作坐标，$d\|C_{\le r}\|^2=w(r)dr$。由上述输入，$w,w^{-1}$ 直到零端局部可积，$w>0$ 几乎处处，$\int_0^R w$ 至多多项式增长，$\int_0^\infty w=\infty$。在全部单磁空间 $L^2(w\,dr)$ 内，$\Lambda$ 即 $r$，$H=M^2$ 的型为 $\int |f'|^2 w\,dr$，含自然零端条件，$\Phi=I1$ 为零点评价。在全空间嵌入为 $f\mapsto f(\Lambda)C$。由[一次转动 (7)](rotation.md)，压回单磁后的 $\mu(\cos(qx))$ 为乘子
$$
                   P_q(r)=(1+qr)e^{-qr}\qquad(q>0).
$$
令 $z>0,\ j\ge1$，写
$$
    k_{z,j}(r)=(H+z)^{-j}\Phi,\qquad
    m_z=k_{z,1}(0)=\int(m^2+z)^{-1}d\rho_X(m),\qquad
    X^{[q]}=X_{[1/q]} .
$$
$m_z$ 只是本页的边界值。则
$$
 \boxed{\begin{aligned}
    a_{X^{[q]}}(z/q^2)&=q^2\int P_q(r)\, k_{z,1}(r)w(r)\,dr ,\\
    c_j(X^{[q]})&=q^{2j}\int P_q(r)\, k_{q^2,j}(r)w(r)\,dr ,\\
    1&>c_1(X^{[q]})>c_2(X^{[q]})>\cdots\ \downarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
这里 $a_Y(d)$ 为 07 的未乘 $d$ 的系数。特别固定点的极点严格序在这个分支无需知道幂律。

记 $N_k=\int e^{-k m^2}d\rho_X(m)$ 及
$$
                   P_X(q)=\int_0^\infty P_q(r)w(r)\,dr .
$$
$P_X$ 单参，在此与线段压力区分。对任一正紧区间的 $q$ 一致有
$$
 \boxed{\quad
         c_{\lfloor k q^2\rfloor}(X^{[q]})
                 =N_k(P_X(q)+o(1))\qquad(k\to\infty).
       \quad}                                                       \tag{2}
$$
从而由高阶单列的伸缩比较就能确定 $w$ 至一个正常数。特别，若在某一列 $k\to\infty$ 上
$$
       \frac{c_{\lfloor k q^2\rfloor}(X^{[q]})}{c_k(X)}
                  \longrightarrow q^{-2\delta}
                                                                    \tag{3}
$$
对某一 $0<\delta<1/4$ 和含聚点的正轴子集成立，聚点在正轴内，则 $X$ 的整场已有维数 $1/2+\delta$ 的尺度律。这里只取整数 $k$。不必预先猜测指数，也可按最后一节判断。

## 零端与软磁腿

$k_{z,1}$ 是一维 Green 函数。由 t16y 正密度稿 (4)，$k=k_{z,1}>0$ 严格递减，$h=-wk'>0$，$h(0)=1,\ h'=-z w k$。$k$ 趋零，因为 $k\in L^2(w\,dr)$。若 $h$ 在无穷端极限正，则 $\int_1^\infty 1/w<\infty$，而 $k(r)\ge c/w([r,r+1])$，这里 $w([r,r+1])=\int_r^{r+1} w$。下文直接由单磁指数尾排除此情形。确实 $k$ 在 $L^2(w\,dr)$ 有任一 $e^{b r}$ 图，$0<b<\sqrt z$，这是 t16w [磁波余弦支撑](../../20261211-conformal-locality/light/scalar.md)和预解的指数余弦分片。若 $\inf h>0$，在 $[n,n+1]$ 上 $k\ge c/\int_{n+1}^{n+2}w$ 只按逆多项式下降，又 $\int_n^{n+1}w$ 由倒数积分有共同下界，矛盾。故
$$
              -w k'=z\int_r^\infty k\,w,\qquad z\int k\,w=1 .
                                                                    \tag{4}
$$

用 $v_t=k_{t^2,1}/m_{t^2}$ 作第一槽。由 $0\le-w k_{t^2,1}'\le1$ 和 $m_{t^2}\asymp t^{-2}h_X(t)^2\to\infty$，$h_X(t)^2=K_X(1/t)/t$，有 $0<v_t\le1$，逐紧段一致趋一。对 $k_{z,j}$ 也有指数尾，故 $\langle v_t,P_q k_{z,j}\rangle$ 趋于 (1) 中相应的积分。单磁空间约化质量及长度，故与全空间中用 $\mu(\cos(qx))$ 的配对相同。

另由 07 及 02 的全输出余项，同一软读数准确提取其首项。具体若 $\|\mathbf1_{M\le s}(V-\gamma I[(1+m^2)^{-1}])\|\le C s^\eta h_X(s)$ 于 $s\le1$，则 $\langle v_t,V\rangle\to\gamma$。为证，$M\le t$ 的余项付 $C t^\eta$，每个 $s\le M\le2s$，$t\le s\le1/2$，至多付
$$
        C s^\eta(t/s)^2 h_X(s)^2/h_X(t)^2 .
$$
严格滑动上幂允许缩小 $\eta$ 后求和，$M\ge1/2$ 付 $O(1/m_{t^2})$。基准磁腿的读数趋一由零端集中或 (4) 得出。由此证 (1) 前两行，未对高阶接口的常数取统一上盖。

## 严格序

所有 $k_{z,j}$ 严格正、严格递减，且 $z^j\int k_{z,j}w=1$。从 (4) 递推。若 $y=k_{z,j+1}$，其方程为
$$
                (wy')'=w(zy-k_{z,j}),\qquad (wy')(0)=0 .
$$
由负部测试 $y\ge0$。$wy'$ 有绝对连续代表，无穷端极限为零。确实右端可积，极限若非零，则导数终端同号且绝对值至少 $c/w$，与上一节相同的指数尾矛盾，正号时还可直接用 $y\ge0$ 及 $\int w=\infty$。令 $d=wy'$。若有一段 $d>0$，则 $zy-k_{z,j}$ 在该段严格递增，故 $d$ 不可能自零变正后再回到零或趋于零。于是 $d\le0$。在任一内部零点 $r_0$ 必有 $(zy-k_{z,j})(r_0)=0$，否则一侧有 $d>0$。由于 $d$ 连续且 $wk_{z,j}'$ 在内点严格负，$zy-k_{z,j}$ 在该点邻域严格递增，再次矛盾。因此 $d<0$，也得 $y>0$。对方程积分即得总量。

对 $z=q^2$，
$$
       c_j(X^{[q]})-c_{j+1}(X^{[q]})
                 =z^j\int P_q'(r)\, k_{z,j+1}'(r)w(r)\,dr>0 .
$$
$P_q$ 在型域，由 $w$ 的多项式累计界。第一项严格小于一由 (4) 和 $P_q(r)<1$。$z^j k_{z,j}$ 的普通范数趋零，因在磁谱上 $z/(z+m^2)<1$ 几乎处处，可用第一幂的平方支配。$P_q$ 平方可积，故得 (1) 末行。

## 高阶比值与反演

对 $j=\lfloor k q^2\rfloor$ 作 $v=q^{2j} k_{q^2,j}$。由点源和径向质量型，
$$
 \begin{aligned}
   v(0)&=\int (1+m^2/q^2)^{-j}d\rho_X=N_k(1+o(1)),\\
   \int |v'|^2 w
       &=\int m^2(1+m^2/q^2)^{-2j}d\rho_X
                                                     \le C N_k/k .
 \end{aligned}                                                      \tag{5}
$$
具体 $N_k\asymp h_X(1/\sqrt k)^2$，按 $m\sqrt k$ 的紧段比较，积分核一致趋 $e^{-k m^2}$，紧段外用任意固定的大幂支配。对 $j\ge kq^2/2$，$(1+m^2/q^2)^{-j}\le C_B(1+km^2)^{-B}$ 对每个固定 $B$ 在大 $k$ 成立，由二项式或取整分组。磁谱按 $m\sqrt k$ 作二幂累计上盖即得尾和第二式。对每个 $R$，
$$
        \sup_{0\le r\le R}|v(r)-v(0)|
           \le (C N_k/k)^{1/2}\left(\int_0^R 1/w\right)^{1/2}
           =o(N_k),
$$
因 $k N_k\to\infty$。又 $0\le v\le v(0)$，$P_q$ 在紧比段由最小的 $q$ 所对应的可积乘子支配。代回 (1) 得 (2)。

写 $L(q)=\int e^{-qr} w(r)dr$。由 $P_X=L-qL'$，有
$$
          L(q)= q\int_q^\infty \frac{P_X(t)}{t^2}\,dt .
                                                                    \tag{6}
$$
(2) 给 $P_X(q)/P_X(1)$ 的全部值，(6) 及 Laplace 唯一性恢复 $w$ 至常数。若 (3) 成立，由正轴实解析，$P_X(q)=P_X(1)q^{-2\delta}$。故 $w(r)$ 正比于 $r^{2\delta-1}$。据 t16y 自由变分约化末段，Bessel 试探在一次径向变分取等，得到所称整场结论。

不指定指数时，若对所有 $q>0$ 有
$$
               c_j(X^{[q]})/c_j(X)\longrightarrow1
                                    \qquad(j\to\infty),              \tag{7}
$$
则由 (2)，$N_{\lfloor k q^2\rfloor}/N_k\to P_X(q)/P_X(1)$。取两种倍率复合，整数取整造成的 $O(1)$ 阶差不影响极限，因每一固定整数 $h$ 有 $N_{k+h}/N_k\to1$，这也由 (5) 的同一尾估计得到。故 $P_X(q)/P_X(1)$ 是连续正乘法函数，由严格滑动幂其指数为 $-2\delta$，$\alpha-1/2\le\delta\le\beta-1/2$。再次用 (6) 即得整场固定。尤其完整 C 等价于每条实际切线都满足本页径向前提及 (7)，正向用固定点的 Bessel 实现，反向用 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。尚未在一般切线上证明这两个前提。

## 跨切线的统一量级

[有界径向能量 (6)](tracebound.md)给出本页分支的共同上盖和下盖。因此 (2) 在此分支的**所有切线**及任一固定正紧比区间上一致。确实 (5) 后的倒数积分对每个 $R$ 有共同上盖，取尾时 $\int_0^R w\le C(1+R)^{2\beta-1}$ 给一致指数尾，$P_X(1)$ 还有共同正下界。再有
$$
  \boxed{\quad c_j(X)\asymp \sqrt j\, K_X(\sqrt j),
                       \qquad \inf_X(1-c_1(X))>0 .
        \quad}                                                      \tag{8}
$$
第一式在大阶由 (2) 及 $N_j\asymp h_X(1/\sqrt j)^2$ 给出，对余下有限段用递减性和大阶统一下盖即可。第二式用同一页 (5) 的证明给 $\|\mathbf1_{\Lambda\ge c}U_1\|\ge c'>0$ 一致，其中 $U_1=I[(1+m^2)^{-1}]$ 在长度坐标是 $k_{1,1}$。确实该磁测试同样强紧，质量尾一致可去，且总范数有正下界。因 $0<k_{1,1}\le m_1\le C$，从 (1)、(4) 得 $1-c_1\ge (1-P_1(c))(c')^2/C$。换单位后，(8) 也用于单条这种切线的全部伸缩，因为一维实现和标定可一同换元。
