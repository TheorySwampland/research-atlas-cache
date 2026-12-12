# 固定一端时的两色 Harnack 比较

Lacia，ising-09。采用[协方差插入 (1)–(6)](insert.md)、[整管避让 (4)](detour.md)、t13t [移动一步][continue]、[局部薄簇 (2)][thin]、[有号投影 (1)][signed]及所引候选输入。给出 [t13t 两色响应 (1)、(4)][envelope] 的单端比较。这里先比较分离内点，未把常数延伸到碰撞，尚缺贴面时的消去。

## 结论

两份同律独立零场副本的 $T=(\sigma+\sigma')/2,\ S=(\sigma-\sigma')/2$。保留外端 $b$ 和外部递增表 $J(S)$。对
$$
                w(x,y)=E[T_b T_x S_y J(S)]
$$
任选一端移动，另一端与 $b$、$J$ 的支撑均在 $Q_R(o)$ 外。记移动端为 $z$，相应函数为 $w(z)$，非负性见[两色响应][envelope]。图在 $Q_R(o)$ 内完整。对任一固定 $p>0$，有
$$
  \boxed{\qquad
     \sup_{Q_{R/2}}w\le C_p\inf_{Q_{R/2}}w
                              +C_p R^{-p}\sup_{Q_R}w .
  \qquad}                                                          \tag{1}
$$
在切线上，两点均与观测支撑分离且彼此分离时，末项消失。对固定移动盒内任意两位置 $z,z'$，
$$
                       w(z)\le C w(z') .                           \tag{2}
$$
此处的连续响应和范围见末节。特别不要求起点占某一全局上盖的固定份额。

## 实际响应控制命中

用[插入稿的两组泛函](insert.md#保留另一端的上盖) $\nu_a,L_a$，其中 $a=T$ 或 $S$，$w(z)=\nu_a(a_z)$。写 $Q_s=Q_s(u)$，$V_s=s^3g_s$。若 $Q_{Ks}$ 内完整且避开全部固定资料，$K$ 充分大固定，则
$$
                L_a(Q_s)\le \frac C{g_s}
                                      \sup_{Q_{Ks}} w.             \tag{3}
$$
充分大的常数倍空缓冲包括[插入稿 (4)](insert.md#在实际权下支付簇数)中使用的各倍数盒。

先给任意小 $\epsilon_0>0$ 证明
$$
   L_a(Q_s)\le \frac{C_{\epsilon_0}}{V_s}
                         \sum_{i\in Q_{3s}} w(i)
                       +\epsilon_0 L_a(Q_{K_1s}) .                 \tag{4}
$$
这里 $K_1$ 先固定。只读 $3Q_s$，令 $F$ 为所有从 $Q_s$ 到 $\partial Q_{2s}$ 的本色局部穿越簇各取一次符号之和，$\mathcal B$ 为其中存在站数不足 $\zeta V_s$ 的局部簇。在实键及域标给定后，$\nu_a(F)$ 的符号平均至少计到 $L_a(Q_s)$ 的全部质量。同一完整簇被重复计数时符号贡献非负。非坏记录上每次所需完整簇命中都由至少 $\zeta V_s$ 枚内点支付。坏记录上的质量至多为 $\nu_a(F\mathbf1_{\mathcal B})$。按[插入 (5)](insert.md#保留另一端的上盖)，这项至多为 $C L_a(Q_{K_1 s}) E_{0,0}(|F|\mathbf1_{\mathcal B})$。

最后的期望随 $\zeta\downarrow0$ 一致趋零。令 $Z$ 为 $Q_{3s}$ 内有半径 $s/3$ 实臂的站数。由[任意外记录单臂界][sector]，两处用半径为两点距离小固定倍而不超过 $s/4$ 的不交盒，逐个条件，得 $E_{0,0} Z^2\le C V_s^2$，求和用 $2\beta<3$。每个穿越簇的全部站都有这样的臂。按最薄簇的站数占 $V_s$ 的比例作二幂分档，在 $[h,2h)$ 一档有 $|F|\le Z/(h V_s)$，概率至多 $C\exp(-c h^{-\kappa})$ 由[薄簇 (2)][thin]。Cauchy 不等式后逐档求和得 (4)。

为吸收，取辅助盒 $P=Q_{A s}(u)$，$A$ 充分大固定，令 $l(v)$ 为 $v$ 到 $P^c$ 距离除以 $A$ 的下整。取 $(1\vee l(v))^3L_a(Q_{l(v)}(v))$ 在 $P$ 上的最大值。$l=0$ 时单站质量恰为 $w(v)$。其它情形对最大点用 (4)，$Q_{K_1l}$ 可由固定个 $Q_{l(v')}(v')$ 盖住且 $l(v')\ge l/2$，取整小半径可用常数个单站。故次可加性使末项的系数可吸收。首项乘 $l^3$ 后至多 $C_{\epsilon_0}s^3\sup_{Q_{Ks}} w/g_s$，这里将 $K$ 预取足够大。回到 $u$ 得 (3)。

由 (3) 和插入稿还得内部模量。若 $W=\sup_{Q_h(z)}w$，$|z'-z|\le c h$，则
$$
       |w(z')-w(z)|\le C W\big((1+|z'-z|)/h\big)^\eta .            \tag{5}
$$
确实先把每枚单站各自投到半径与 $1+|z-z'|$ 可比的小壳，得到上确界 $C g_{1+|z-z'|}$ 的代表，保留对共同外部的一切配对。再将两代表之差投到半径为 $h$ 的充分小固定倍的同一分隔面，按[有号投影][signed]，其上确界至多 $C g_h((1+|z'-z|)/h)^\eta$，两枚单站的原格磁荷相同。再于此小盒用插入 (5) 和本页 (3) 即得。

## 从峰值进入较深处

沿用[有序外键的峰值办法][peak]。置 $P=Q_{\lfloor3R/4\rfloor}(o)$，$d(v)$ 是到 $P^c$ 的最大范数格距。固定很大的整数 $L$，$p_0=100 L\ge p$，取 $d(z)^{p_0}w(z)$ 在 $P$ 上达到正最大值，记 $w_*=w(z)$，$h=\lfloor d(z)/p_0\rfloor$。若 $h<M$，其中 $M$ 为最后选择的固定常数，则直接有
$$
                 \sup_{Q_{R/2}} w\le C_{p_0,M}R^{-p_0}\sup_{Q_R} w .
$$
这就是 (1) 中保留边项的原因。下文 $h\ge M$。

若 $|z-o|_\infty\ge L h$，取 $e=(o-z)/|o-z|_\infty$。令 $z(t)=z+te$，$0\le t\le Lh$。有
$$
 \begin{aligned}
   \sup_{Q_h(z)}w&\le C w_*,\\
   \sup_{Q_{t/4}(z(t))}w&\le C w_* e^{-c t/h}\qquad(0\le t\le Lh).
 \end{aligned}                                                      \tag{6}
$$
因为 $d(z(t))=d(z)+t+O(1)$，且 $p_0 h\le d(z)<2p_0 h$。常数与 $L$ 无关。

用[整管稿 (4)](detour.md#一根逐段变宽的管)，活动色取**不移动的那一色**。令
$$
       \delta=\epsilon^B,\quad \epsilon=(1+\log L)^{-A_0},
       \qquad
       F_0=\frac1{|Q_{\epsilon h/2}|}\sum_{v\in Q_{\epsilon h/2}(z)}a_v .
$$
$B$ 取该稿的固定幂。$A_0$ 是在 $L$ 前取的充分大常数。由 (5) 及 (6)，$\nu_a(F_0)\ge w_*/2$。Wick 给任意固定大偶数 $l$ 下 $\|F_0\|_l\le C_l g_{\epsilon h}$，范数按两份自由原格取。

设整管坏事件为 $\mathcal B_j$，只读中心 $z(t_j)$ 附近半宽 $K_2\lambda(h+t_j)$ 的盒。其参考概率至多 $C_\lambda\epsilon^\gamma$，$\gamma>\beta$。先选 $l$ 使 $\gamma(1-1/l)>\beta$。每项有
$$
    0\le \nu_a(F_0\mathbf1_{\mathcal B_j})
          \le C_\lambda w_*\,\epsilon^{\gamma(1-1/l)-\beta}.
                                                                    \tag{7}
$$
具体取一个很小固定 $\theta>0$，随后取 $\lambda$ 充分小。$t_j\le\theta h$ 时，将 $F_0$ 与事件同置在 $z$ 附近半宽 $2\theta h$ 的盒，令此前各倍数缓冲都在 $Q_h(z)$ 内。由[单盒 (5)](insert.md#保留另一端的上盖)和 (3)，至多付
$$
       C_\theta \frac{w_*}{g_h}\,
          \|F_0\|_l\Pr_{0,0}(\mathcal B_j)^{1-1/l}.
$$
$t_j>\theta h$ 时用[两盒 (6)](insert.md#保留另一端的上盖)。起盒可取半宽 $c_\theta h$，事件盒所有倍数缓冲可要求都在 $Q_{t_j/4}(z(t_j))$ 内，且与起盒的相应缓冲不交。两盒质量之和按 (3)、(6) 至多
$$
         C_\lambda w_*\left(\frac1{g_h}+
                         \frac{e^{-c t_j/h}}{g_{h+t_j}}\right)
                                 \le C'_\lambda w_*/g_h .
$$
再用 $g_{\epsilon h}/g_h\le C\epsilon^{-\beta}$ 即证 (7)。每项非负只用给定全体无号记录后簇号平均。选 $A_0(\gamma(1-1/l)-\beta)>2$，则 $O_\lambda(1+\log L)$ 项的总费用小于 $w_*/4$，只须 $L$ 充分大且 $M$ 在最后足够大。

## 保留下来的路径

令 $U$ 为整管稿的移动区。使用[续接稿的两种移动][continue]，写 $w_U$ 为保留下来的响应。

* 移动 $S$ 时只保留 $b,x$ 沿 $U$ 外的 $T$ 实路相连，读 $w_U(v)=E[\mathbf1_{\{b\leftrightarrow_T x\text{ 在 }U\text{ 外}\}}S_v J]$。
* 移动 $T$ 时以 $y$ 在 $U$ 外的 $S$ 簇为一枚符号变量，将 $J$ 对这枚号取正负半差 $J_1$，读 $w_U(v)=E[T_b T_v J_1]$。若 $y$ 不在 $S$ 域则取零。

两种都满足 $0\le w_U(v)\le w(v)$。对第二种，令 $J_0$ 为相应半和，$\xi_y J=J_1+\xi_yJ_0$，$J_0$ 对其余外符号递增，即使再有簇号识别，后一项均值仍非负。全部坏事件均未发生时，任意固定端到另一端或到 $J$ 读数站的相应连通都能在 $U$ 外实现。故给定无号记录后，保留的配对等于原配对。在起点小盒内平均，按 (7) 得某个 $v$ 有 $w_U(v)\ge w_*/4$。

$w_U$ 在 $U$ 内按到补集距离的小固定倍移动时有固定 Harnack 代价，见[续接稿][continue]。此步只需有序壁的磁化差比较。给定不动色的外号后，移动色的外符号满足 FKG，内均值是两份有序壁响应之差的半差，逐次增量在移动前后可比。移动 $S$ 时保留的外路是已定条件，移动 $T$ 时 $J_1$ 是已定非负权。沿管从 $v$ 到格点 $z(Lh)$ 至多 $C(1+\delta^{-1}(1+\log L))$ 步，因每个二幂档的管宽至少是该段长度的 $c\delta$ 倍。于是
$$
       w(z(Lh))\ \ge\
           c w_* \exp\{-C(1+\log L)^{1+B A_0}\}.
$$
这与 (6) 矛盾。故峰值点必在 $Q_{R/10}(o)$。由最大性，$\sup_{Q_{2R/3}} w\le C_{p_0}w_*$。从该点到 $Q_{R/2}$ 中任意一站只需同样的一根管，取初始 $h=cR$、长度至多 $R$，此时档数及上盖均固定，各盒留在 $Q_{2R/3}$。在 (7) 把指数衰减改为固定上盖，取新的固定充分小 $\epsilon$，即得末点 $w\ge c_{p_0}w_*$。这证明 (1)。

## 连续切线

给定实际切线及独立副本，$T,S$ 改为连续场的半和、半差。将 $T_b$ 换成两层远磁泛函之和的一半，得到实际两端函数
$$
       w(x,y)=\tfrac12\mathcal L_+[T(x)S(y)J(S)] .
$$
例如 $J$ 为非负光滑窗上递增柱函数，增长至多多项式。移动盒和固定端、读数支撑均互相留有正距离。用归一格场 $u_n\sigma$，$u_n\asymp1/g_n$，在格上先固定一枚远站，除以它到原点的二点，乘上 $u_n$。对格宽 $n$ 而言这正是所需两内腿与一远腿的换算。按 (1) 先将远站送至无穷。上确界的远端极限在固定 $n$ 时只涉及有限格点。再送 $n\to\infty$。移动盒内原格上盖一致有界，因内两点可分别在自己的固定比例分离壳上投影，各得 $C g_n$，远端算子一次上盖为 $C/g_n$，而 $J$ 的一次矩有共同上盖。分离点的传递按[两色响应 (4) 后的说明][envelope]或先磨光两点再用有号投影去磨光。故 (1) 的末项消失，得到 (2)。固定几何的分离盒链也有相同比较，不要求正下界的大小。

尚不能把 (2) 当作同点比较，亦未给出观测面上不同高度之间可和的损失。此页未推出 Comparator C。

[continue]: ../../20261211-conformal-locality/thermal-seam/continue.md
[envelope]: ../../20261211-conformal-locality/thermal-seam/envelope.md
[thin]: ../../20261211-tangent-uniqueness/box/thin.md
[sector]: ../../20261211-tangent-uniqueness/box/sector.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[peak]: ../../20261211-conformal-locality/thermal-seam/harnack.md
