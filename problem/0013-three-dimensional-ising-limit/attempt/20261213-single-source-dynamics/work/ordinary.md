# 由 GHS 三阶响应得到严格降温正相的普通指数界

沿[移动前沿](front.md)的候选输入、同一实际磁切线原列和[五点式](triangle.md)，使用[跨度稿第 3 节](span.md)的平面前沿传递及[短平台第 1 节](platform.md)的钉正上盖。取 $I\Subset(0,\infty)$，$A<\infty$。存在 $c,K>0$，使充分大 $R$ 后

$$
 \boxed{\quad \sup_{b\in I,\ 0\le s\le A}
  \int \exp(c|z|_\infty)\,(C_R+B_R)(b,s)(dz)\le K .\quad}           \tag{1}
$$

零场取正相。$b$ 是降温参数，微观耦合为 $\beta_c+b\lambda_R/(3R^3)$。全正壁磁化误差也是普通指数，[正支光滑 (2)](smoothcold.md)固定阶多点积分允许普通指数远端权，常数可依阶数。此处的指数率按物理尺度计，未断言 $b\downarrow0$ 时有一致正下界，也未断言临界点唯一性。

**关键步骤。** 在[定厚截面稿](foil.md)开满热层的场形中，随场强 $q$ 改变磁对的横向长度，选 $k(q)\asymp q^{-1/2}$。GHS 允许从三阶响应中只留所选截面，得到 $k^{-2}$ 乘磁二点的下降率。将其按 $q$ 积分后可直接吸收。另一项从磁对移回热键只付一次长度 $k$，对 $q$ 可积。这个证明不需要定厚截面稿的偏差结论，也不需要把无条件的好事件用于被根簇选中的位置。

## 1　前沿和场

以下 $z$ 是格站，写 $dz=R^{-3}$ 乘计数测度，$v(z)=z_1/R$，$r(z)=|z|_\infty/R$。前沿稿第 1 节给出固定小步长 $\delta>0$，$a=b-\delta>0$。对温度在 $[a,b]$ 内的所需剖面及有界非负场表，使用其 (2) 的 $e^{c r^{1/3}}$ 行和，及 $u_R m_i\asymp1$。后者下界用齐次 $a$ 的自发磁化，上界用齐次 $b$ 加有界磁场。所有常数均在略放大的温度紧段上预取。

取 $L\ge H$，$H$ 充分大，最后固定。近邻键按较小的纵坐标分层，$\mathcal S$ 为 $L\le v<L+H$ 的键，$S$ 为同区间的站。$t_\tau$ 在该层取 $\tau\in[a,b]$，左侧 $b$，右侧 $a$。根胞 $B_0$ 固定在原点附近，$M$ 是 $u_R$ 乘根胞平均磁化。记

$$
 D(L)=M^+_{\{v<L\},b}-M(t_a,0).
$$

第一项是外部全钉正的磁化。$D(L)$ 非负非增，令 $B_\tau[\mathcal S;w]$ 为 $t_\tau$ 无场正相中 $\mathcal S$ 上的热磁响应积分，键起点权 $w$，不写权时取一。如[亏损稿 (2)](deficit.md)，

$$
      \int_a^b B_\tau[\mathcal S]\,d\tau
           =M(t_b,0)-M(t_a,0)\le D(L).                            \tag{2}
$$

对 $u\in J=[L+H/3,L+2H/3]$，固定 $T>10$，令

$$
 \bar\alpha(i)=e^{-((|v(i)-u|-T)_+)^{1/4}},\qquad
 E_P=S\cap\{\max(|i_2|,|i_3|)\le PR\},\qquad
 \alpha=\mathbf1_{E_P}\bar\alpha.
$$

$P$ 是可任意增大的横向截断。场取 $h_i=q\alpha(i) u_R/R^3$，$q\in[0,1]$。先固定 $P$，所有场求导均为有限支撑。在此态令 $m_i=\langle\sigma_i\rangle$，

$$
 \begin{split}
 C_q(i)&=u_R^2\operatorname{Av}_{x\in B_0}
                      \operatorname{Cov}_q(\sigma_x,\sigma_i),\\
 F_q(i,j)&=u_R^3\operatorname{Av}_{x\in B_0}
                      \operatorname{Cov}_q(\sigma_x,\sigma_i\sigma_j),\\
 V(q)&=\int_{E_P}\alpha(i) C_q(i)\,di,\qquad
 d_{u,P}(\tau)=\int_0^1 V(q)\,dq=M(t_\tau,\alpha)-M(t_\tau,0).
 \end{split}                                                       \tag{3}
$$

$C_q,F_q\ge0$，$V$ 非增且 $V(0)\le K$。$M$ 的第二个自变量为按磁单位计的场表。

## 2　对每一根磁腿只保留一部分第三点

给定 $0<\eta<q_0\le1$，先在 $q\in[\eta,q_0]$ 工作。令

$$
             k=k(q)=\lceil A_0 q^{-1/2}\rceil,\qquad
             P\ge 20 k(\eta),
$$

其中 $A_0$ 充分大，独立于 $\eta,q_0$。对每个 $i\in E_P$ 取 $U_i$，纵向为 $|v(j)-u|\le1$，第二、三方向各半宽 $k\lfloor R\rfloor$ 格。第二方向中心相对 $i$ 偏移 $\pm 4k\lfloor R\rfloor$，第三方向偏移 $\pm 2k\lfloor R\rfloor$，各符号朝横截面中心，平局任选。于是 $U_i\subset E_P$，其上 $\alpha=1$，$|U_i|R^{-3}\ge c k^2$。令

$$
       Z(q;k)=\int_{E_P}\alpha(i)
                        \operatorname{Av}_{j\in U_i}F_q(i,j)\,di.
$$

特别地 $Z(0;k)$ 在场为零时仍使用指定的 $k$。

对 $C_q(i)$ 沿场表求导。三阶截断矩的展开给出

$$
 -\partial_q C_q(i)=
   \int_{E_P}\alpha(j)
    \left[u_Rm_j C_q(i)+u_Rm_i C_q(j)-F_q(i,j)\right]dj .           \tag{4}
$$

确实对单根，$\partial_{h_j}\operatorname{Cov}(\sigma_x,\sigma_i)$ 正是
$\operatorname{Cov}(\sigma_x,\sigma_i\sigma_j)
 -m_j\operatorname{Cov}(\sigma_x,\sigma_i)
 -m_i\operatorname{Cov}(\sigma_x,\sigma_j)$。
由 GHS，(4) 的方括号**逐点非负**。故只保留 $U_i$ 再舍去第二个正项，得到

$$
        c C_q(i)\le\operatorname{Av}_{j\in U_i}F_q(i,j)
                     +\frac{-\partial_q C_q(i)}{|U_i|R^{-3}} .
$$

乘 $\alpha(i)$ 求和，取 $A_0$ 足够大，得

$$
 \boxed{\qquad V(q)\le K Z(q;k(q))+\tfrac14 q[-V'(q)] .\qquad}     \tag{5}
$$

场形不随 $q$ 改变。只在完成求导后才选保留的第三点，所以 (4)–(5) 没有 $k'(q)$ 之类的项。

## 3　横向长度只付一次

记 $w_u(z)=\exp[-c_1|v(z)-u|^{1/4}]$，$c_1>0$ 固定充分小。对给定 $q,k$ 有

$$
 \begin{split}
 Z(0;k)&\le K k\,B_\tau[\mathcal S;w_u],\\
 Z(q;k)&\le K Z(0;k)+K\int_0^q V(p)\,dp .
 \end{split}                                                       \tag{6}
$$

第一式就是[定厚截面 (7)](foil.md)的路径证明，这里逐站取起点。具体地，用[五点伪距 (2)](metriccold.md)的基边 $gx$，先在起点深度沿两横轴，再沿纵轴到 $j$。分成固定正物理长度上下界内的短边，过短端段作有界绕行。由 t1 [热差](../../20261212-ising-cft-independent/response.md)，每个短边按 $u_R^3$ 缩放的根协方差用其附近一枚固定小物理盒的热磁平均支付，边缘时把参考盒移入 $\mathcal S$，只需固定步数。整条路离根足够远。固定偏移类别、横向相对终点和纵向终点。横向部分在每一层都是同一折线平移，每步对起点求积分后局部平均的覆盖有界，权可换为 $K w_u$，共 $O(k)$ 步。对纵向部分，固定起始深度后，每个横向位置的路径在任一给定纵向邻域内只作有界步，横向平移的局部平均覆盖仍有界。经过 $z$ 邻域的起始深度离 $u$ 至少 $|v(z)-u|-K$。以 $R^{-1}$ 为纵向体元求和，这些起始深度的 $\bar\alpha$ 总权至多 $K w_u(z)$。故纵向部分只付固定倍。最后对相对终点平均，得到第一式。

第二式为[亏损稿 (11)](deficit.md)逐站版。沿 $p\in[0,q]$ 固定终点 $i,j$，使用[五点式 (6)](triangle.md)，

$$
 \partial_p\!\left(\frac{\operatorname{Cov}_p(\sigma_x,\sigma_i\sigma_j)}
                               {m_i}\right)
 \le\frac{\operatorname{Cov}_p(\sigma_x,\sigma_i)}{m_i^2}
                    \partial_p\langle\sigma_i\sigma_j\rangle_p .
$$

GKS、GHS 及前沿行和给
$0\le\partial_p\langle\sigma_i\sigma_j\rangle_p
 \le m_i\partial_p m_j+m_j\partial_p m_i\le K u_R^{-2}$。
积分后乘回末端 $m_i$，缩放并在根平均，得
$F_q(i,j)\le K F_0(i,j)+K\int_0^q C_p(i)\,dp$。第二项只有起点，故平均并求和正是 (6)。尤其积分中不把 $k(q)$ 换成 $k(p)$。

## 4　吸收与热导数

分部积分给
$$
 \int_\eta^{q_0} q[-V'(q)]\,dq
   =\int_\eta^{q_0} V(q)\,dq+\eta V(\eta)-q_0V(q_0)
   \le \int_0^{q_0}V(q)\,dq ,
$$
末步用 $V$ 非增。另一方面 $\int_0^{q_0} k(q)\,dq\le q_0+2A_0\sqrt{q_0}$。故 (5)–(6) 给

$$
 \int_0^{q_0}V(q)\,dq
   \le K\eta+K B_\tau[\mathcal S;w_u]
      +(\tfrac14+K q_0)\int_0^{q_0}V(q)\,dq .
$$

此处 $[0,\eta]$ 上只用 $V(0)\le K$。固定 $q_0$ 充分小吸收，按非增性扩大到 $[0,1]$，得

$$
          d_{u,P}(\tau)\le K B_\tau[\mathcal S;w_u]+K\eta .         \tag{7}
$$

再沿同一条加场路径对 $\mathcal S$ 上的热键用[亏损稿 (13)](deficit.md)。写 $B_{q,e}$ 为其缩放热磁值，$i$ 为正向键 $e$ 的起点，$A_e$ 为键自旋乘积。该式给

$$
 (B_{1,e}-B_{0,e})_+
 \le K \int_0^1\left[
     B_{0,e}\,u_R\partial_q m_i+C_q(i)\lambda_R\partial_q
                                       \langle A_e\rangle_q\right]dq .
$$

由前沿稿 (2) 及 $\bar\alpha(j)\le\bar\alpha(i)e^{r(i-j)^{1/4}}$，上面两种带单位导数至多 $K\bar\alpha(i)$。在横向截断内因为整个 $S$ 都开场，第二项的积分由 (7) 支付。横向截断外用 GHS 和前沿稿 (2) 的尾。因此

$$
 [d'_{u,P}(\tau)]_+
     \le K B_\tau[\mathcal S;w_u]+K\eta+K e^{-cP^{1/3}}.          \tag{8}
$$

这里仅需对 $\tau$ 的积分不等式。纵向薄层有无限横向支撑，按[跨度稿第 3 节](span.md)对温度变化作有限截断并耗尽。前沿行和控制尾，温度积分中用统一上盖，局部极限为相应正相。也可以直接用该节传递的磁化增量恒等式，对两项分别取增量再相减。

## 5　固定步长

由[短平台 (2)](platform.md)在 $v=u$ 附近钉正，取 $W=1$，得

$$
       D(L+H)\le K d_{u,P}(b)+K e^{-cP^{1/3}}.                      \tag{9}
$$

具体是在末端剖面 $t_b$ 上加场，再钉正比 $L+H$ 更近的平面。该面内侧耦合全为 $b$，比较给出所需上盖。横向半径 $P/2$ 内的钉正增量按短平台稿逐片由 $K V(1)$ 支付，$V(1)\le d_{u,P}(b)$，外余项由原行和尾支付。

在 (9) 中用
$d_{u,P}(b)\le d_{u,P}(\tau)+\int_a^b[d'_{u,P}(s)]_+ds$。
结合 (7)–(8)，先固定 $\eta$ 令 $P\to\infty$，再令 $\eta\downarrow0$。左边与二者无关，得到对每个 $\tau,u$ 的上盖
$$
 D(L+H)\le K B_\tau[\mathcal S;w_u]+
                          K\int_a^b B_s[\mathcal S;w_u]\,ds .
$$
在 $\tau,u$ 上平均，用 $|J|^{-1}\int_J w_u(z)\,du\le K/H$ 及 (2)，

$$
                 \boxed{\qquad D(L+H)\le (K/H) D(L).\qquad}        \tag{10}
$$

$K$ 与 $L,H$ 无关。固定 $H$ 充分大，用有界首值和单调性得到 $D(L)\le K e^{-cL}$。如[前沿稿 (8) 及末节](front.md)、[跨度稿末节](span.md)，在齐次 $b$ 的远端加一枚固定物理小盒场，其磁化增量由 $D(L)$ 上盖，经局部比较给齐次零场正相磁二点的点态上盖。可取位移绝对值最大的坐标为纵向并翻向。再用 GHS、热磁远端上盖和局部可积性，减小指数率后得 (1)。全正壁与高阶权的转换同前沿稿，所用指数权仍次乘。

这里真正用到三维的地方是 (5) 的截面能容纳 $k^2$ 的质量而 (6) 只付 $k$。若截面只有一维，用同样的吸收要求 $k\gtrsim q^{-1}$，就不能在第 4 节直接积分。本证明始终需要严格降温正相的磁化下界与预先给定的局部和行和控制。
