# 首根内的虚场二点增强与四点核

本端 ising-c4-09。使用 [首根上盖的逐阶估计 (7)](radius.md)、[t13s 固定四点](../20261211-tangent-uniqueness/paper/pointwise.tex)、[全尺度平方泡](../20261211-tangent-uniqueness/higher/bootstrap.md)、[滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md) 与 [t13w 三次能量](../20261211-scale-rigidity/capacity/dual.md)。以下是针对原格与实际切线的条件推导。

## 结论

令 $G$ 为原格二点，$C^v_{xy}=-\partial_x\partial_y\log M(v)$ 为纯虚外场 $\mathrm i v$ 的截断二点。$v$ 为非负有限支撑场，$F(v)$ 为首根倒数。写
$$
       R_{xy}(v)=\frac{-\kappa_4(\sigma_x,\sigma_y,\sigma(v),\sigma(v))}
                                      {2G(x,y)} .
$$
则
$$
 \boxed{\begin{array}{ll}
       \log(C^v_{xy}/G(x,y))\ge R_{xy}(v) & (F(v)<1),\\
       \log(C^v_{xy}/G(x,y))\le C R_{xy}(v) & (F(v)\le\epsilon_0).
 \end{array}}                                                       \tag{1}
$$
$C,\epsilon_0>0$ 是模型常数。下界其实适用于任意有限铁磁图中连通的两站。上盖需要几何与非高斯输入。该式保留 $R$ 很小和任意大的情形，且无独立的加法常数。

## 下界

[双流删图 (2)](../20261211-conformal-locality/choice/magnetic/delete.md) 将 $C^v_{xy}/G(x,y)$ 表为 $\exp(2b_D(v))$ 的平均，$b_D(v)=-\log M(v)+\log M_D(v)$ 的系数非负。由 Jensen，左边对数至少为 $2E b_D(v)$，后者至少为二次项，而该项即 $R_{xy}(v)$。有限图上任一首根前固定窗可用，原格由局部整函数和导数收敛传递。

## 四点的全几何估计

[t13s 重叠稿 (3)](../20261211-tangent-uniqueness/quadratic/overlap.md) 已给出如下全几何比较，这里记录最近一对的另一证明。对任意四标有
$$
  -\kappa_4(x,y,z,w)\asymp
   \min\{G(x,y)G(z,w),G(x,z)G(y,w),G(x,w)G(y,z)\}.                 \tag{2}
$$
上盖为标准换源。下盖在 [局部变分稿 (5)](envelope.md) 只需三点同环带，这里说明非对称情形。任两点重合时用自旋平方及 GKS 即可。否则取最近的一对标 $a,b$，距离为 $d\ge1$，另两点 $i,j$ 到 $a$ 的距离分别记为 $s\le t$。取以 $a$ 为中心、内半径 $3d$ 外半径 $4d$ 的环，去掉距 $i,j$ 小于 $d/10$ 的两盒，仍有 $\gtrsim d^3$ 个站。其上四腿分量依次与 $q(d),q(d),q(s),q(t)$ 可比，$q(u)=G(\lfloor u\rfloor e_1)$。用[固定四点稿](../20261211-tangent-uniqueness/paper/pointwise.tex) 的 pointvisit 及其后二访式，记四腿乘积量级为 $L$，得
$$
                  d^3 L\lesssim
           \sqrt{-\kappa_4}\sqrt{d^3 L B_{8d}} .
$$
平方泡 $B_{8d}\lesssim d^3 q(d)^2$ 给下界 $c q(s)q(t)$，而取 $ai,bj$ 配对可见最小积至多 $C q(s)q(t)$。这证得 (2)，没有要求一枚点真的在无穷远。

## 两端附近与共同远区

沿用 [有限图稿 (1)、(4)–(6)](radius.md) 的 $d(x,y),n=n(x,y),q_j=q(2^j),H_j(x)=v(B(x,2^{j+7})),P_x(n),E_x(n)$。式中球均按最大范数。写
$$
 \begin{aligned}
   U_x&=\sum_{j\le n} q_j H_j(x)^2,\\
   W_x&=\sum_{j>n} q_j H_j(x),
 \end{aligned}
$$
从 $j=0$ 起算。则
$$
             U_x+U_y+(W_x^2+W_y^2)/q_n\le C R_{xy}(v).             \tag{3}
$$

先看 $U_x$，对每对输入 $z,w$，共同包含它们的首个层号为 $j_*$。到 $n$ 的权和至多 $C q_{j_*}$。若 $j_*\le n$，$x,z,w$ 互距皆至多 $C 2^{j_*}$，而 $y$ 到三者的距离至多 $C2^n$。于是 (2) 中任一积至少为 $c q_n q_{j_*}$，除以 $G(x,y)\asymp q_n$ 即得。$U_y$ 同理。

对 $W_x$，两点各自进入 $j>n$ 盒的首层为 $j_1,j_2$。权积和至多 $C q_{j_1}q_{j_2}$。到 $x,y$ 的两枚交叉配对都至少有此量级。另一个积至少为 $c q_n q_{\max(j_1,j_2)}$，也足够。再用 (2)。同时由 [有限图稿 (4)](radius.md) 及 [对偶比较](limit.md) 的原格版本，
$$
               \frac{W_x+W_y}{\sqrt{q_n}}\le C F(v).               \tag{4}
$$

## 上盖

取 $F(v)$ 充分小，使[有限图稿 (7)](radius.md) 可用，因 $D(v)\lesssim F(v)$。先在充分大的自由盒上算，零场和核包络可统一用原格 $G$，最后耗尽。由 (7) 立得
$$
       C^v_{xy}\le C G(x,y)\exp(C(U_x+U_y)).                        \tag{5}
$$
在 $R_{xy}\ge1$ 时已足够。以下允许 $R_{xy}\le1$。

和有限图稿一样，按 $j=\min(n(x,z),n(y,z))$ 递减逐站加入 $v_z$。在已加场 $u\le v$ 处，如 $z$ 归到较近端 $x$，
$$
          0\le\partial_z C^u_{xy}\le 2 C^u_{zy} m_x^{\mathrm I}(u),
                     \qquad m_x^{\mathrm I}(u)=-\partial_x\log M(u).
$$
现在可直接用首根上盖及单站正实部表示，将 (8) 的损失去掉。由[正实部稿 (2)](../20261211-conformal-locality/choice/magnetic/odd.md) 的单站版本，谱支在 $[0,F(u)^2]$，故
$$
       m_x^{\mathrm I}(u)\le
           \frac{\sum_w G(x,w)u_w}{1-F(u)^2}
               \le C\sum_{l\ge j} q_l H_l(x).                     \tag{6}
$$
末步用尚未加近场。有限自由盒的 $F(u)$ 不超过原格的 $F(v)$。

对 $j\le n$，(3) 保证 $P_x(n)+P_y(n)$ 一致有界。由 [有限图稿 (5)、(7)](radius.md) 得 $C^u_{zy}\le C q_n E_z(j;v)$。再用其 (6) 局部指数矩，合计近层贡献除以 $q_n$ 后至多
$$
 C\sum_{j\le n} H_j(x)\sum_{l\ge j} q_l H_l(x)
              \le C\big(U_x+\sqrt{U_x/q_n}\,W_x\big)
              \le C R_{xy}.
$$
其中 $j\le l\le n$ 由 $\sqrt{q_l/q_j}$ 在 $l-j$ 上几何可和及二次均值不等式，另一部分用 $\sum_{j\le n}1/q_j\le C/q_n$。

若 $j>n$，则 $C^u_{zy}\le C q_j E_z(j;v)$，其中 $y$ 端的势只留固定数目的非空层。乘 (6) 后对 $z$ 积分，远层贡献除以 $q_n$ 后至多
$$
        C q_n^{-1}\sum_{j>n} q_j H_j(x)
                                      \sum_{l\ge j} q_l H_l(x)
                     \le C W_x^2/q_n .
$$
交换两端亦然，由 (3) 即 $C^v_{xy}-G(x,y)\le C G(x,y)R_{xy}$，完成 (1)。

## 虚强度的精确比较

沿给出实际切线 $X$ 的格列，固定非负光滑紧支窗 $v$。在分离点 $x,y$ 以 $K_X(x,y)$、$C_X^v(x,y)$ 读零场及 $\mathrm i v$ 的截断磁二点，后者也可只作核的几乎处处等价类。以同样的 $R^X$ 记四阶比。则 (1) 保持。以下给出无需逐点虚场收敛的传递办法。

对互异点的紧集，$R$ 的分子在换单位后由分离四点核收敛和 (2) 的上界收敛。在对两输入积分时可用固定的一组交叉配对上盖，两个二点因子各自只含一枚输入，故近对角误差一致趋零，见 [局部变分稿](envelope.md) 末节。这里使用 [t13s 分离点传递](../20261211-tangent-uniqueness/field/point-zero.md) 所列输入。对于任意相隔正距离的非负光滑探测窗，将 (1) 指数化，乘零场二点后先在两站上积分。左右界按刚述收敛，中项按固定窗的复指数矩传递。在 $\epsilon_0<F(v)<1$ 时另用双流删图上盖 $C^v_{xy}\le G(x,y)/M(v)^2$，因每张删图上 $|M_D(v)|\le1$。于是整个首根前均有局部可积的密度上盖与几乎处处界。对角部分直接用光滑分割控制。将两个测试窗限制在边长 $\delta$ 的同一格盒或相邻盒的各片。对每一对片的二点用 Cauchy–Schwarz 及指数模一上盖为片的零场二次范数之积除以 $M(v)>0$，均值乘积同样处理。每片范数至多 $C_{X,v}\delta^{3-b}$，故全部近邻对的和为 $O(\delta^{3-2b})$。可用光滑分割代替指示。$\epsilon_0$ 可预先缩小常数倍以处理上盖的传递。

设两个场仅满足**单侧**有限假设 $k=\sup_{r>0} K_X(r)/K_Y(r)<\infty$。则存在模型常数 $\delta_0>0$ 使
$$
 \boxed{\quad C_X^{t v}(x,y)\le k C_Y^v(x,y)
    \quad (F_Y(v)<1,\quad 0<t\le\delta_0/\sqrt{k}).\quad}           \tag{7}
$$
这是逐核的序，因而也适用于两个任意非负窗的配对。对非零、非负 $v$，可取 $C_X^{t v}$ 的实部定义，因为零场翻号对称使这个量本身为实。

为证明 (7)，已知 $F_X(tv)\le C t\sqrt{k} F_Y(v)$，可用上盖。若 $K_X(x,y)\ge \lambda k K_Y(x,y)$，$\lambda>0$ 为待选小常数，用 (2) 的最小配对积上下界立得 $R^X_{xy}(tv)\le C t^2 k R^Y_{xy}(v)/\lambda$，故由 (1) 在 $t$ 足够小时得到 (7)。若 $K_X(x,y)<\lambda k K_Y(x,y)$，用 (5) 去掉共同远区。连续版 $U_x$ 用不超过 $C|x-y|$ 的二幂尺度及核定义，各项由 $t^2 k$ 倍的 $Y$ 侧上盖。为免格胞层起点不同，原格上先把 $U_x$ 上盖为
$$
 C \iint_{\max(|z-x|,|w-x|)\le C|x-y|}
                  K_X(\max(|z-x|,|w-x|))\,v(z)v(w)\,dz\,dw
$$
的相应格胞版本，取极限时用稍大的光滑截断。连续式按 (3) 的同一证明在 $Y$ 侧至多 $C R^Y_{xy}(v)$。故 (5) 给 $C_X^{t v}\le C_2 K_X \exp(C_3 t^2 k R^Y)$，先取 $\lambda C_2\le1$，再取 $\delta_0$ 足够小即得。此论证仅逐点使用分开的两种情况，无须核的比值在所有位置避开阈值。

令 $v$ 趋零并使两枚概率探测窗收缩到两点，即知 (7) 中 $k$ 不可减小。四点及首根输入使这里有精确系数，仍未把剂量比提高到每个场单位下的临界值。
