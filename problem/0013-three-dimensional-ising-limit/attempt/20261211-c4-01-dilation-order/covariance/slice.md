# 穿源切面上的虚磁化与首根法向

ising-01 · Lacia。候选。将[删根前两矩 (0)–(10)][current]传到实际磁切线。沿用 t13s [磁荷 (2)–(3)][charge]、[滑动幂 (2)][power]，t13t [单腿正分式][odd]，09 端[首根凸性][convex]及本端[有界密度单根][simple]。本稿只把实现切线的格站观测传到连续空间，不需要连续场上条件自旋或全正壁的定义。

## 点读数的传递

固定一枚实际磁切线 $X$ 及任意正单位，二点核写 $G$，$g(R)^2=G(0,R e_1)$。$u,w\ge0$ 为有界紧支体密度，$F(u)<1$，$M(u)=E e^{\mathrm i X(u)}$，$J(u)$ 如[磁荷稿][charge]。点号表示沿 $w$ 的右导数。存在连续密度 $q_u(x)$ 和 $\dot q_u(x)$，对有界紧支体密度 $h$ 满足
$$
      \int h q_u=-D_h\log M(u),\qquad
      \int h\dot q_u=-D_hD_w\log M(u).
$$
写 $U$ 为格胞磁单位，$u_i=U\int_{\text{胞 }i}u$，$w$ 同样。沿实现列，原格的 $U q_i$、$U\dot q_i$ 按胞常数延伸，两者都在任意紧集一致收敛到对应连续密度，另有 $J_{\rm lat}/U\to J$ 及 $\dot J_{\rm lat}/U\to\dot J$。

说明点读数。固定 $s_*>0$ 充分小，使 $u+s_*w$ 保持严格余量。磁窗的格近似在二次范数及固定复紧集的整函数意义下收敛，先对光滑窗使用，再由滑动幂的近对角一致可积性、Wick 上盖与有界逼近推至所给密度。故充分晚的格各有统一余量，用[单腿正分式][odd]及非负系数，得
$$
           U q_i(u+s w)\le C U^2\sum_j G^{\rm lat}_{ij}
                       \int_{\text{胞 }j}(u+s_* w)\le C_{u,w}
                    \quad(0\le s\le s_*).
$$
常数可以依赖该固定试验。这里及以下同一套写法把 $u+s w$ 代入格读数前均按胞取磁单位。对任一整数格平移 $\tau$，$u$ 与 $\tau u$ 的线性插值由[首根凸性][convex]保持同一余量。沿插值用 $0\le\Gamma_{ij}\le G_{ij}^{\rm lat}+q_i q_j$ 得
$$
    U|q_i(u)-q_i(\tau u)|
       \le C\sum_j(1+U^2G^{\rm lat}_{ij})
                         \int_{\text{胞 }j}|u-\tau u| .
$$
物理平移趋零时右侧一致趋零，因近对角代价由固定密度上盖与 $2\beta<3$ 做小，余项用一次范数平移连续性。故按胞常数的扩展渐近等度连续。紧集上一致极限由光滑体窗配对唯一确定。对 $u+s w$ 同理。原格上关于 $s$ 在零点有非负系数，收敛到 $s_*$，所以上述一致有界性使右差商对导数的误差有共同 $O(s)$ 上盖。先取固定差商再送步长趋零即给第二份密度。最后两份磁荷传递用[磁荷 (3)][charge]，因格源固定物理支撑且各阶矩一致有界，沿 $w$ 的一阶导数也适用。

## 体盒与坐标面

令 $P$ 为 $Q_R$ 或其一张坐标面，$d=3$ 或 $2$，记 $\lambda$ 为其归一体积或面积。取任意可测 $S\subseteq P$，$f=\lambda(S)$，$\theta=1-2\beta/d>0$。则
$$
 \boxed{\qquad
       \int_S\dot q_u\,d\lambda
           \le C\left(g(R)^2 f^\theta
                       +\int_S q_u^2\,d\lambda\right)\dot J .
 \qquad}                                                           \tag{1}
$$
若 $q_u J\le K$ 在 $S$ 上几乎处处成立，$K$ 为任意固定有限常数，则
$$
 \boxed{\qquad
       \int_S\dot q_u\,d\lambda\le C_K g(R)^2 f^\theta\dot J,\qquad
       \int_S q_u\,d\lambda\le C_K g(R)^2 f^\theta J.
 \qquad}                                                           \tag{2}
$$
先用 $P$ 内部的有限矩形并，取格距趋零的对应站集。用[删根前两矩 (9)–(10)][current]，$q_i J_{\rm lat}$ 收敛到 $q_u J$，平方和乘 $U^2$，$\dot q_i$ 乘 $U$，$\dot J_{\rm lat}$ 除以 $U$。由上一节得 (1)。若 $S$ 全部包含在开集 $q_u J<K+1$，以略大的上盖得 (2)。一般 $S$ 用测度正则性先取紧子集，再在上述开集中以有限小矩形并逼近。(1) 同样用逼近，容许 $P$ 被虚窗穿过。

特别地 $\epsilon=g(R)J$，若 $0<\epsilon\le1$，在 $P$ 上有
$$
   \boxed{\quad
      \left\|\min\left\{\frac{q_u}{g(R)},\,\frac1\epsilon\right\}
                              \right\|_{L^p(\lambda)}
                         \le C_p\epsilon,\qquad 1\le p<d/(2\beta).
   \quad}                                                           \tag{3}
$$
事实上由[删根前两矩 (8)][current]取格上水平集的均匀概率，照 (1) 的最近站估算，水平集比例 $f_\tau$ 满足
$$
   f_\tau=\lambda\{q_u>\tau g(R)\}
       \le C\big[(\epsilon/\tau)^{d/(2\beta)}
                                      +\epsilon^{d/\beta}\big].
$$
若格上二点能量 $I$ 的平方根至少为门槛，使用 (8) 左侧的门槛，另一个情形用 $\sqrt I$。传递时可先取严格超水平集的紧子集。在 $[\epsilon,1/\epsilon]$ 内第二项由第一项支付，积分得 (3)。

## 首根法向留在高读数的一侧

取 $F(v)=1$ 的有界紧支非负体密度，$t\in[1/2,1)$，$u=tv$。记 $\alpha_v(h)=D_h F(v)$，与[分区法向][normal]相同。$P$ 为体盒。对任意 $K<\infty$，
$$
 \boxed{\quad
    \alpha_v\!\left(\frac{\mathbf1_S}{|P|}\right)
       \le C_K (1-t)g(R)^2 f^\theta J(tv),
         \qquad S\subseteq P\cap\{q_{tv}J(tv)\le K\}.
 \quad}                                                             \tag{4}
$$
因为 $-D_h\log M(tv)$ 的[单腿正分式][odd]中，首根一项正是 $2t\,\alpha_v(h)/(1-t^2)$。用 (2) 即得。

例如对非负扰动 $h$，若 $|P|\|h\|_\infty\le A/g(R)$ 且支在 $P$，有
$$
    \alpha_v(h\mathbf1_{\{q_{tv}J(tv)\le K\}})
                    \le C_K A (1-t)g(R)J(tv).
$$
因此凡在所考察支撑单位下有 $(1-t)g(R)J(tv)\to0$ 的试验列，宏观有界扰动中保留的法向只能在 $q_{tv}J(tv)$ 发散的一侧。该陈述允许 $K$ 固定后再增大。对固定单窗，$J(tv)$ 一般有首根极点，不能默认左述小量条件。

## 低总磁荷时补回高读数

仍取 $F(v)=1$、$u=tv$，$P$ 为体盒，$h$ 如上，令 $b=g(R)|v|$、$\epsilon=g(R)J(tv)$。有
$$
 \boxed{\qquad
       \alpha_v(h)\ \le\
          C A\left((1-t)\epsilon+b\epsilon^{3/\beta-2}\right).
 \qquad}                                                            \tag{5}
$$
事实上令 $S_+=P\cap\{q_{tv}J(tv)>1\}$，由 (3) 前的水平集估计，
$$
        f_+=\lambda(S_+)\le C\epsilon^{3/\beta}.
$$
用[单腿正分式][odd]的总质量上盖首根质量，有 $2\alpha_v(h\mathbf1_{S_+})\le G(v,h\mathbf1_{S_+})$。对任意 $x$，二点核对 $S_+$ 按最近位置求和，给
$$
      G(v,h\mathbf1_{S_+})\le C A b f_+^{1-2\beta/3}.
$$
低读数用 (4) 即得 (5)。另一条可用的高读数上盖为 $\alpha_v(h\mathbf1_{S_+})\le F(h\mathbf1_{S_+})\le C A f_+^{1-\beta/3}$，依次用首根凸性及方差上盖。

若 $b\to0$，且有一列 $t\uparrow1$ 使 $(1-t)J(tv)/|v|\to0$ 与 $\epsilon\to0$，则 $\alpha_v(h)=o(A b)$。例如在总质量谱端消失时可以选 $1-t=\sqrt b$，因为 $J(tv)\le |v|/(1-t^2)$。本结论只对满足两项小量条件的序列使用，不把 $F(v)=1$ 的单枚正窗当成这样的列。

[current]: incidence.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[convex]: ../../20261211-ising-c4-09/angle.md
[simple]: ../terminal/measure.md
[normal]: ../rank/local.md
