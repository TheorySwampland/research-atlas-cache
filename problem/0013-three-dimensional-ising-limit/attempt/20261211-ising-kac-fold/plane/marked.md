# 一枚固定锚点的磁损失在小剂量比下的最佳比较

采用[五次导数 (1)](fifth.md)、[损失稿](deficit.md)中的谱表示及下列正场候选输入。不要求两枚切线同律或共同回返。以下结果给出**锚点可以任取，源强和形状可以任取**的跨格距下盖，最佳系数由三次混合项精确决定。所需的另一方向见末节。

## 比较和严格余项

$X,Y$ 为任意两枚题设实际切线的正倍数，要求二点核之比有正的统一上下界。特别允许固定一枚场的两个不同空间倍率。对 $Z=X,Y$ 和有界紧支非负体窗 $h$ 定义
$$
 \begin{aligned}
      b_Z(h,x)&=DQ_Z(h)[\delta_x],&
      \Omega_Z(h,x)&=1-b_Z(h,x),\\
      A_Z(h,x)&=DM_{1,Z}(h)[\delta_x],&
      T_Z(h,x)&=A_Z(h,x)-\Omega_Z(h,x).
 \end{aligned}
$$
$b$ 是给定正场后的锚点与无穷远的截断二点除以零场二点的极限，$Q$ 为远端磁荷，$M_1=-[s^3]Q(s h)$。按[五次稿 (1)](fifth.md)，
$$
                       a=\inf_{x,h\ne0} A_Y(h,x)/A_X(h,x)
$$
为有限正数。下确界中的 $x$ 任意，$h$ 不为零。可仅对不碰 $x$ 的非负光滑紧支窗取该下确界，以共同有界密度逐点逼近即可。存在依赖核比上下界的 $t_0,c>0$，对全部 $0<t\le t_0$，
$$
 \boxed{\quad
       \frac{\Omega_Y(t h,x)}{t^2}
             \ \ge\ a\,\Omega_X(h,x)+c\,\Omega_X(h,x)^2 .
 \quad}                                                            \tag{1}
$$
因此
$$
       \inf_{x,h\ne0}\frac{\Omega_Y(t h,x)}{\Omega_X(h,x)}
                       =t^2a .                                    \tag{2}
$$
反向在固定窗上送幅度到零，再取 $a$。每列趋于该端点的表都必须有 $\Omega_X(h,x)\to0$，尤其不能用锚点已损失固定正量的有限或极大剂量源逼近它。$a$ 中以固定锚点对 $h$ 的两份槽积分，所得系数与[同窗积分稿 (7)](deficit.md)的 $\alpha_1$ 不必预设相同。

## 一枚窗的低强度余项

本节省略场下标，用[五次稿](fifth.md)的 $V,M=\sup V,N_j$。由 09 端[梯度指数变量 (1)–(3)](../../20261211-ising-c4-09/deform/ordered.md)，有概率测度 $\rho$ 使
$$
       b(\sqrt{s}h,x)=\int e^{-sv}\,d\rho(v),\qquad
        \int v^j\,d\rho(v)=j!\,N_j(x)\quad(j=1,2,3).
$$
也可先对 $x$ 用正概率小窗。点磁化和远端磁荷的密度由指数权的点插入传递，分别在正实轴附近和零点附近解析。具体来说，分离磁标先取固定小壳，余下邻近插入由二点行和及 Wick 控制，远端泛函在共同外壳有一致上盖。沿固定强度紧段分母离零，故小窗缩至一点亦可传有限阶导数。另一种做法是先以 09 端[实场变分 (1)](../../20261211-ising-c4-09/polar/contact.md)的非负导数界传到有界紧支密度，再按几乎处处版本用概率窗，最后以 $L^1$ 平移连续性得到逐点值。确实 $|D b(h,x)[u]|\le 2m_h(x)\int |u|$ 对有号 $u$ 成立，$m_h$ 在共同紧支、有界剂量下由零场二点卷积一致上盖。平移场窗等于反向平移 $x$，这也给出 $b$ 在 $x$ 处的连续代表。

记 $A=N_1$。则
$$
 \begin{aligned}
   0\le\Omega\le1,\qquad
   \tfrac12\Omega^2&\le T\le N_2,\qquad
   T\ge \frac{c N_2}{1+M},\qquad
                    \Omega\ge\frac{c A}{1+M}.
 \end{aligned}                                                      \tag{3}
$$
第一组由 $v-1+e^{-v}\ge(1-e^{-v})^2/2$、$v-1+e^{-v}\le v^2/2$ 及 Jensen。又 $v-1+e^{-v}\gtrsim v^2/(1+v)$，Cauchy 给
$$
    T\gtrsim\frac{(\int v^2\,d\rho)^2}{\int(v^2+v^3)\,d\rho}
           \gtrsim \frac{N_2}{1+M}.
$$
最后一步用 $N_3\le C M N_2$。同理用 $1-e^{-v}\gtrsim v/(1+v)$ 和 $N_2\le C M A$ 得末式。各分母为零时取显然的零值结论。

## 添加一环源的代价

以下在单条切线 $X$ 上工作，$K=K_X$。取锚点 $x$，以 $B_j=\{2^j\le |y-x|<2^{j+1}\}$ 分环，$j\in\mathbb Z$。$v\ge0$ 受上述场窗条件，$w\ge0$ 支在 $B_j$，记 $v_l=v\mathbf1_{B_l}$。有
$$
  \boxed{\quad
    0\le \Omega_X(v+w,x)-\Omega_X(v,x)
       \le C Q_X(w)\sum_{l\in\mathbb Z}
              K(2^{\max(j,l)})\,Q_X((v+w)\mathbf1_{B_l}).
  \quad}                                                            \tag{4}
$$
重点是内环按 $K(2^j)$ 计费，并且只让新加入的一环支付一次其自身磁荷。

先写 $v=u+z$，$u$ 取半径小于 $2^{j-1}$ 的内侧部分。沿用[环带稿 (4)–(5)](../series.md)，保留压差中一个被减项。在任意双流根分量 $C_0$ 上记 $D=P_G-P_{G\setminus C_0}$，$P$ 为以零场归一的对数配分。由 GKS，$D$ 在非负场下非减，并有
$$
 D(v+w)-D(v)\le D(z+w)-D(z)+I(u,w),\quad
       I(u,w)=P_G(u+w)-P_G(u)-P_G(w).
$$
确实整图的混合增量由 GHS 撤去 $z$ 上盖，删图的相同混合增量非负。对 $e^{-2D(v)}(1-e^{-2(D(v+w)-D(v))})$ 用此式和 $D(v)\ge D(z)$，得
$$
      \Omega_X(v+w,x)-\Omega_X(v,x)
          \le \Omega_X(z+w,x)-\Omega_X(z,x)+2I(u,w).
$$
这一步先在有限自由图取外标，再过无限格、远端和磁切线。按环带稿 (4) 的分盒证法，把 $u,w$ 各分成固定数目的小盒，因相距至少 $2^{j-1}$，
$$
                    I(u,w)\le C K(2^j) Q_X(u) Q_X(w).
$$
子盒分别用自身磁荷，每个不超过整体磁荷。由次可加性 $Q_X(u)\le\sum_{l<j-1} Q_X(v_l)$。

余项对 $w$ 积分。[09 端变分 (1)](../../20261211-ising-c4-09/polar/contact.md)的双流导数界交换两标给出
$$
 \begin{aligned}
  \Omega_X(z+w,x)-\Omega_X(z,x)
     &\le 2m_{z+w}(x)\int_0^1 b_X(z+s w)[w]\,ds\\
     &\le 2m_{z+w}(x)Q_X(w).
 \end{aligned}
$$
$m_{z+w}$ 是正场磁化。按[环带磁化 (1)](../../20261211-ising-c4-09/annulus.md)上盖或原格环带稿 (3) 逐环求和，它至多为 $C\sum_{l\ge j-1} K(2^l) Q_X((v+w)\mathbf1_{B_l})$。这证明 (4)。固定正半径时格上分环可按实际格胞截断，取整误差用有界密度逼近。多至可数环时先在 $x$ 周围挖空小球，再用 $L^1$ 连续性及正项求和即可。

## 总势截断与弃部的真实磁荷

给定 $M\ge1$，在以下几节 $M$ 是预选截断值。令 $g$ 最大化
$$
      \int g-\frac{E(g)}{3M}\quad(0\le g\le h),\qquad
      E(g)=\iiint k(y,z,u)g(y)g(z)g(u)\,dy\,dz\,du=\int g V_g ,
$$
$k$ 和 $V$ 取 $X$ 的二点。存在性可用 $L^\infty$ 弱星紧性，核在公共紧集的三次笛卡尔积上可积，有限个张量乘积的 $L^1$ 逼近给连续性。写 $w=h-g$。单向变分给
$$
      V_g\le M\quad g\text{ 几乎处处},\qquad
      V_g\ge M\quad w\text{ 几乎处处}.
$$
首项也给 $\sup V_g\le C M$。这是因为支撑内有连续性，别处取最近支撑点，所有含外位置的三标直径至多改变一个固定倍数。

以下先设 $V_g(x)\le\eta_0 M$，$\eta_0$ 为固定充分小的常数。记 $g_* = g\mathbf1_{\{V_g>\eta_1 M\}}$，$\eta_1>0$ 也固定充分小。对 $y\in B_j$ 的 $w$ 几乎处处有
$$
        V_{g_*\mathbf1_{B_{j-1}\cup B_j\cup B_{j+1}}}(y)\ge c M .
                                                                    \tag{5}
$$
确实在 $\{V_g\le\eta_1 M\}$ 的限制全空间势至多 $C\eta_1 M$，由上述支撑点论证。两份势之和上盖总势到固定倍数，因
$V_f(y)\asymp\sum_l K(2^l)(\int_{|z-y|\le 2^l}f(z)\,dz)^2$。剩下的 $g_*$ 在计算 $V$ 时，若任一积分变量在这三环之外，则三标直径至少 $2^{j-1}$，把 $y$ 换为 $x$ 只损失固定倍数。所以这些项至多 $C V_g(x)$，得 (5)。

于是
$$
      Q_X(w\mathbf1_{B_j})
          \le \frac{C}{\sqrt M}\!
                   \int_{B_{j-1}\cup B_j\cup B_{j+1}} g_*(y)\,dy .  \tag{6}
$$
为此用[三次能量容量 (4)](../../20261211-tangent-uniqueness/defect/order.md)，上盖只须处理任意 $0\le u\le w\mathbf1_{B_j}$ 且 $E(u)\le m(u)$ 的 $m(u)$。以 $v$ 记 (5) 下标中的窗，按[三次能量的 Hölder 式](../../20261211-tangent-uniqueness/field/cube/loss.md)，
$$
      c M m(u)\le\int u V_v
            \le C E(u)^{1/3} E(v)^{2/3}
            \le C m(u)^{1/3}(M m(v))^{2/3}.
$$
取 $3/2$ 次幂即得 (6)。该 Hölder 式对体窗也直接由二幂盒证明。在每层把三标配到相邻的有限个格盒，求和用离散 Hölder，单份的 $\sum_{l,Q} K(2^l)(\int_Q u)^3$ 由 $E(u)$ 上盖，同一三标的所有共同祖先的权按滑动幂求和即可。

## 丢掉高势部分的误差由保留部分支付

有常数与 $M,h,x$ 无关，使
$$
       0\le \Omega_X(h,x)-\Omega_X(g,x)
                  \le C M^{-1/2} T_X(g,x).                        \tag{7}
$$
先在 (5) 所设情形逐环加入 $w$。代入 (4)，右侧所有旧背景都可用 $g+w$ 上盖。由 (6)、次可加和 $Q_X(g_l)\le m(g_l)$，总和至多
$$
   \frac C{\sqrt M}\sum_{j,l}
           K(2^{\max(j,l)})\,m((g_*)_j)m(g_l)
      \le\frac C{M^{3/2}}
               \iint k(x,y,z)g(y)g(z)V_g(y)\,dy\,dz .
$$
移动一个环号只损失固定常数，且 $M\ge1$。最后一步用 $g_*$ 的定义。该积分不超过 $C N_{2,X}(g,x)$，这正是[五次稿 (1)](fifth.md)中新增的第二项。按 (3) 和 $\sup V_g\le C M$ 得 (7)。

若 $V_g(x)>\eta_0 M$，直接有 $N_{2,X}(g,x)\ge c V_g(x)^2\ge c' M^2$，故 $T_X(g,x)\ge c'' M$。左侧至多一，同样得 (7)。这样选择的 $g$ 与 $x$ 无关。

## 比较

由 (3)、[五次稿 (1)](fifth.md)的两场比较和 $\sup V_g\le CM$，
$$
 \begin{aligned}
  \frac{\Omega_Y(t h,x)}{t^2}
     &\ge \frac{\Omega_Y(tg,x)}{t^2}
       \ge A_Y(g,x)-t^2 N_{2,Y}(g,x)\\
     &\ge a\,\Omega_X(g,x)+\big[a-Ct^2(1+M)\big]T_X(g,x).
 \end{aligned}
$$
先取固定 $M$ 足够大，使 (7) 中的系数至多 $1/4$，再选 $t_0$ 使 $Ct_0^2(1+M)\le a/4$。代回 (7) 后仍多出 $(a/2) T_X(g,x)$。由 (3)、(7) 和两损失均不超过一，有 $\Omega_X(h,x)^2\le C T_X(g,x)$，证明 (1)。

## 方向与未证项

此处实得对每枚非负窗、每枚锚点的损失**下盖**，无弱源限制。等价地，
$$
       b_Y(t h,x)\le 1-t^2a\,(1-b_X(h,x))-ct^2(1-b_X(h,x))^2 .
$$
09 端[硬钉序 (1)](../../20261211-ising-c4-09/polar/order.md)所需的是同一硬钉图样下 $b_X(\infty D,\cdot)\le b_Y(\infty D,\cdot)$ 或反向的全体次序。这里左侧随 $t$ 降小而增大，但硬钉饱和值并不因 $t$ 改小而改变。不能直接把本页上盖用成硬钉次序。
