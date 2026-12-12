# 三次损失近取等时的共同二点核

本端 ising-c4-01。候选。处理[反复微观替换 (3)][cascade]所暴露的、各固定阶倒根幂和同时发散的情形。需要**两槽同窗的混合三次序**，只知同窗三次序时还不够。本页不假设最优窗存在，不对形状加任何正则性或方差限制。三维体窗，实际磁切线可乘正常数。

## 结论

记 $K_Z(r)=E Z(0) Z(r e_1)$，$g_Z=\sqrt{K_Z}$，$P_Z(f)=[t^3]J_Z(tf)$，亦即 $-[t^3]Q_Z(tf)$。以 $P_Z(f,g,h)$ 表相应对称三线性型。对一族场对 $(A,B)$，假设 $K_A/K_B$ 有统一正上下界。设
$$
     \mathcal D_{A,B}=P_B-P_A,\qquad
      \mathcal D_{A,B}(f,f,g)\ge0
                       \quad(f,g\ge0\text{ 光滑紧支}).             \tag{1}
$$
允许只取一对。令 $\mathcal T$ 为这族中各对共同移动和任意正倍率缩放后、再同除以第二场轴距一二点根的场对闭包。即取遍
$$
      \left(\frac{A(r\,\cdot)}{g_B(r)},\frac{B(r\,\cdot)}{g_B(r)}\right)
                                \quad(r>0)
$$
的全部极限。每一对的两端使用同一倍率及同一单位。由归一切线紧性、正上下界和[分离核传递][point]，$\mathcal T$ 紧且满足 (1)。

**定理。** 若在上述全族及任意非零非负光滑紧支窗上有
$$
                  \sup_{(A,B),f} P_A(f)/P_B(f)=1 ,
$$
则
$$
             \boxed{\qquad \exists (U,V)\in\mathcal T,\quad
                         K_U(s)=K_V(s)\quad(s>0).\qquad}           \tag{2}
$$
换言之，若任意一对共同缩放的极限都不可能有完全相同的二点核，则在**所有形状和尺度上**有 $P_A(f)\le(1-\delta)P_B(f)$，其中 $\delta>0$ 固定。这里不要求 $K_A/K_B$ 逐点一致远离一。

## 三点核的两项输入

对各个 $Z$，记 $P_Z$ 的三点积分核为 $p_Z(x,y,z)$。在互异点处，$d=\operatorname{diam}(x,y,z)$，$\ell=|x-y|\le d/4$ 时，
$$
 \begin{aligned}
          p_Z(x,y,z)&\asymp K_Z(d),\\
          6p_Z(x,y,z)&=K_Z(|x-z|)+K_Z(|y-z|)
                             +O((\ell/d)^\xi K_Z(d)).
 \end{aligned}                                                     \tag{3}
$$
第一行无需最近一对的条件。两行均直接由 t13s [三标远端系数 (1)][vertex]经[磁泛函传递][charge]得到。核的归一为负四阶连通量除以远端二点后再除以 $3!$。先在三枚分离窗测量，取格极限，再用连续核与[绝对值上盖][first]去掉分离限制。仅用几乎处处版本亦可。常数与缩放及绝对场单位无关。$K_Z$ 在 $(0,\infty)$ 上实解析，由[分离磁矩解析性][analytic]，也可只用单轴正谱。特别有
$$
      3p_Z(x,x,z)=K_Z(|x-z|)\qquad(x\ne z)
$$
按接近两点的极限赋值。由 (1) 取两枚小球可知 $K_A\le K_B$，同样对 $\mathcal T$ 成立。由有界紧支源的逼近，(1) 也允许切开窗的各部分作测试。

在任一套半开二分格上，置
$$
             E_Q=K_B(r_Q)\,\mu(Q)^3,\qquad E=\sum_Q E_Q ,
             \qquad \mu=f\,dx .
$$
和遍及所有尺寸的格立方，$r_Q$ 为边长。依[三点直径与二分格 (2)][dual]，
$$
                           E\asymp P_B(f) .                         \tag{4}
$$
直接地，每个三点组所在共同祖先的权和由实际直径的核上盖。反向按实际直径分层，用相邻有限个同层盒的三质量积至多为立方和即可。各常数统一。

## 依能量选取一枚盒

设 $\Delta(f)=\mathcal D_{A,B}(f)$。由 (1)，
$$
          \Delta(f+g)=\Delta(f)+\Delta(g)
                +3\mathcal D_{A,B}(f,f,g)+3\mathcal D_{A,B}(g,g,f)
                          \ge\Delta(f)+\Delta(g).
$$
对任一 $l\ge1$，将 $Q$ 下方深度 $l$ 的子盒记为 $\mathcal C_l(Q)$，$f_Q=f{\bf1}_Q$。记
$$
          W_l(Q)=\Delta(f_Q)-
                       \sum_{Q'\in\mathcal C_l(Q)}\Delta(f_{Q'}) .
$$
均非负，且按尺度望远镜相消得
$$
        \sum_Q W_l(Q)\le l\,\Delta(f),\qquad
        \sum_Q\sum_{Q'\in\mathcal C_l(Q)} E_{Q'}=E.                 \tag{5}
$$
第一式可先把尺度限制在任意有限段，最上方至多 $l$ 层，每层各片的 $\Delta$ 总和不超过 $\Delta(f)$。第二式因每枚盒恰有一枚距离 $l$ 层的祖先。

取趋于上确界一的场对及窗列，记为 $(A_j,B_j), f_j$。每项以 $E_Q/E$ 为概率选盒，空盒跳过。由 (4)–(5)，
$$
 \begin{aligned}
        E_{\rm box}\sum_{l\ge1}2^{-l}W_l(Q)/E_Q&=o(1),\\
        E_{\rm box}\sum_{l\ge1} l^{-2}
                    \sum_{Q'\in\mathcal C_l(Q)} E_{Q'}/E_Q
                                                  &\le \pi^2/6 .
 \end{aligned}
$$
故每项能选一枚 $Q_j$ 使第一行被积式趋零、第二行被积式有共同上盖。这样每个固定 $l$ 有 $W_l(Q_j)/E_{Q_j}\to0$，同时由[滑动幂][power]对**全部** $l$ 有
$$
          \max_{Q'\in\mathcal C_l(Q_j)}
              \frac{\mu_j(Q')}{\mu_j(Q_j)}
                    \le C l^{2/3}\,2^{-2\alpha l/3}.               \tag{6}
$$
这里不对 $\mu_j(Q_j)$ 预设正下界。

## 每两个支撑点都给一个取等距离

将 $Q_j$ 平移缩到单位立方，把 $\mu_j|_{Q_j}$ 除以它的质量后推前成概率 $\nu_j$。同时以 $r_{Q_j}$ 及 $g_{B_j}(r_{Q_j})$ 换两场，记为 $U_j,V_j$。沿子列有 $(U_j,V_j)\to(U,V)\in\mathcal T$，$\nu_j\to\nu$ 在闭单位立方上弱收敛。由 (6)，半径 $2^{-l}$ 的球只碰有界多个同级子盒，故 $\nu$ 没有原子。新坐标下 $W_l/E_Q$ 正是归一概率的三次差减各子盒的三次差之和，因为 $P$ 在场单位是二次、在窗质量是三次。

取任意两个不同的 $x,y\in\operatorname{supp}\nu$。若 $K_U(|x-y|)<K_V(|x-y|)$，由 (3)、二点连续性与分离一致收敛，可先选固定小半径 $\epsilon>0$，使两球分离，并对充分大 $j$ 有
$$
      p_{V_j}(z,z',w)-p_{U_j}(z,z',w)\ge c>0
                  \qquad(z,z'\in B_{2\epsilon}(x),\
                                     w\in B_{2\epsilon}(y))        \tag{7}
$$
按几乎处处理解。选固定 $l$ 使子盒直径小于 $\epsilon$。把所有碰 $B_\epsilon(x)$ 的子盒并为一组、所有碰 $B_\epsilon(y)$ 的并为另一组，分别记这两部分归一源为 $u_j,v_j$。按弱收敛与支撑定义，两组质量有共同正下界。

现在先合并这两组内部，再合并两组，最后加入其它子盒。每步三次差的合并增量都非负。仅取中间合并的一项，(7) 便给
$$
        W_l(Q_j)/E_{Q_j}\ge3\mathcal D_{U_j,V_j}(u_j,u_j,v_j)
                                      \ge 3 c |u_j|^2 |v_j| ,
$$
与其趋零矛盾。此步要求对两组及其余子盒可以按任意顺序合并，没有对三种不同窗的混合差作符号断言。因此支撑中任意两点的正距离都使两核取等。

若两核不恒等，其差在正半轴实解析，正零集至多可数。支撑的仿射包维数记为 $d\le3$，在支撑中选 $d+1$ 枚仿射独立点。仿射包内一个点到它们的距离表唯一确定该点，直接取平方距离差可见。所有距离只在可数集加零中取值，则支撑至多可数，与无原子概率矛盾。故有 (2)。

## 与全排名和临界角的配合

给定宏观场对 $(X,Y)$ 满足[全排名短距稿 (1)](transfer.md)，反向常数 $D>1$，两边二点双向可比。取它们所有共同短距极限组成的族，使用同一单位。该族在任意共同缩放并重新取单位后闭合。若此族还满足 (1)，则
$$
         \boxed{\quad
          \sup_{(A,B),f} P_A(f)/P_B(f)<1 .
          \quad}                                                    \tag{8}
$$
因为[逐根严格性 (10)](transfer.md)或[方差余项 (7)](../audit/transfer.md)排除任一极限对的二点相同。若对宏观场对记
$$
        r=\sup_{f,g\ge0}\sqrt{\frac{P_X(f,f,g)}{P_Y(f,f,g)}} ,
$$
非零窗作比，(3) 给分母正及 $r<\infty$。由共同缩放传递，$r\le1$ 足以给出 (8)。所以在全排名最佳比单位下，若[反复微观替换 (3)][cascade]的三次机制能任意逼近一，则**必有** $r>1$，有一组非负 $f,g$ 使两槽同窗的混合三次读数次序严格相反。另一充分条件是宏观场对有 t13s 的[临界角比较 (1)–(2)][sector]，它在同一单位下给 (1)。

该推论只排除了所述三次机制，没有证明每次逼近全排名最优比都由这种机制产生。尤其不能直接从同窗的全排名有序断言 (1)。

[cascade]: ../../20261211-ising-c4-09/cascade.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[vertex]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[first]: ../../20261211-ising-c4-09/limit.md
[analytic]: ../../20261211-conformal-locality/stress/kernel.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[dual]: ../../20261211-scale-rigidity/capacity/dual.md
[sector]: ../../20261211-tangent-uniqueness/field/sector/tangent.md
