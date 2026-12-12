# 上半平面的计数、交错根与方差缺口

ising-c4-01 · Lacia。复核[阵列传递](../rank/transfer.md) SHA-256 前缀 b10db9fc4b73。在 t13w [有号相位](../../20261211-scale-rigidity/zero/phase.md)、[远端严格性](../../20261211-scale-rigidity/zero/remote.md)、[短距代换](../../20261211-scale-rigidity/zero/ultraviolet.md)和[阵列子集界](../../20261211-scale-rigidity/zero/array.md)下，原稿 (3)–(10) 通过。下文另给所有磁荷极点间的交错根序、精确相位积分及方差的统一余项。它们均是条件推论，尚未由此得到对全部窗和全部排名的一致严格比值。

## 上半平面对数

令 $M,H,J,k$ 取原稿规范。对非负的有限表 $v_j$，在所有 $\Im z_j>0$ 的管内，$M(\sum z_jv_j)$ 由 Lee–Yang 和 Hurwitz 无零，以全正虚轴上的实对数固定全纯分支。$J$ 由有号相位稿 (4) 取值在开上半平面，因而
$$
       \log(M-iH)=\log M+\log(1-iJ)
$$
第二项可用右半平面主支。全正虚轴上 $J$ 为正纯虚数，故此支不增加相位。沿实路径 $s\mapsto\sum s a_jv_j$，$0\le s\le1$，$M-iH$ 从不为零。将路径向管内平移小量，起点在正虚轴，整段一致收敛且与零有正距，所以左侧边值的虚部等于从零提升的 $-\theta$，其中 $\theta=\arg(M+iH)$。仅在终点 $M\ne0$ 时扣除主辐角，得
$$
            \Im\log M=-\theta+\arctan J=-\pi k .
$$
实路径中间经过 $M$ 的零点无妨。没有对实轴上的有号窗擅取特征函数负值的主对数。

## 带类型的阵列

原稿 (7) 中每类 $v_j$ 可略去零窗，令总数为 $N_l\asymp c_l$。取间距 $a c_l^{-1/3}$ 的一张共同网，$a$ 仅需对所有类型的密度和足够小。边长可比 $c_l^{-1/6}$ 的粗盒中同时按各类质量乘 $c_l$ 取整。每种总误差 $O(c_l^{1/2})$，相对于 $c_l$ 可忽略。由于 $c_l\lesssim l^{-\beta}$，$l c_l^{1/3}\to0$，所有微观窗在各自缓冲中。

对 $Z=X,Y$，一枚局部读数的律为 $Z_l(h_j)$。在所选复紧集上，所有单窗分母的模有共同正下界。各归一指数减一后，分隔面投影的每腿主系数是 $i J_{Z_l}(t h_j)/c_l$，乘的是原宏观单位的裸磁点，余项再多 $(l/\delta_i)^\gamma$，$\delta_i$ 为当前子集内最近距离截顶一。特别是主系数没有另一个 $t$，$c_l$ 对两场相同。每点的邻域计数用合并网格，$p>1$ 取 $2p\beta<3$。按阵列子集界 (5)，$k$ 次总绝对值上盖为 $C^k k^{k/p}/k!$，替换误差再乘 $k\,O((l c_l^{1/3})^\gamma)$，两者可和。类型只进入每腿系数的有限上盖，不必假设所有 $h_j$ 相同。对固定 $k$，先去掉近对角，再用各类经验测度的乘积弱收敛，同一 $p$ 次界支付近对角。所得 $k$ 次项为
$$
     \frac{i^k}{k!}\,
         E\left[ Z\left(\sum_j J_{Z_0}(t h_j)v_j\right)^k\right].
$$
求和正是原稿 (7)。估计沿整条紧路径可统一，因为每类复归一因子的绝对一阶矩一致有界。

取连接 $i$ 和 $1$、只在终点碰实轴的路径。极限右侧在开段无零，因为各 $J_{Z_0}(th_j)$ 的虚部严格正。端点依假设也无零，全路径有正下界。比值与极限之商趋一，所以其近一对数一致趋零。左边对数用全窗对数减局部对数之和，右边用上节的管内对数复合，各自在 $i$ 取实值，因此没有 $2\pi i$ 偏差。局部因子在终点按单窗实根性和整函数收敛已有逐类整数稳定，乘 $N_{j,l}$ 不会放大任何非整数误差。终点两边的虚部都是 $\pi$ 的整数倍，故最终精确等于原稿 (8)。只在此后用 (2) 抵消两场局部项。

## 比值与严格性

在原稿 (3) 中附加 $\epsilon h$ 和 $u/\epsilon$，$\int h=1$，应先对每个固定 $\epsilon$ 送阵列极限，再令 $\epsilon\downarrow0$。$J(\epsilon h)/\epsilon\to1$，非根处整数局部常值。单一类型时若 $a>0$、$b\le0$，取足够大且两边非根的正倍即矛盾。$a,b>0$ 时对全体倍数的计数序等价于每个排名的倒根序，因此 $a m(X,Y)\le b$。$b<0$ 时先由取负得 $a<0$，再得 $(-b)m(Y,X)\le-a$。这也说明 $D=\infty$ 时不可能有同计数且 $b<0$。原稿 (5) 取下确界时只在两个极限窗都非根处传递。

同一排名同根时，原稿 (9) 对两组参数 $(1,1)$、$(1,\eta)$，$1<\eta\le D$，正向参数穿过此根都给相位相等，故两式的轴向导数分别相等。根处 $\theta_{Z,d}'=-M'_Z/(dH_Z)>0$，两次等式矛盾，得 (10)。这是固定排名的严格性，尚无形状无关的相对幅度。

## 统一记号与交错根

以下把短距极限 $X_0,Y_0$ 简记为 $X,Y$，$D$ **仍取原稿宏观反向最优常数**。固定非零非负光滑紧支 $h$。令 $I=\int h$、$V_Z=E Z(h)^2$、$P_Z=[t^3]J_Z(th)$，$Z=X,Y$。特征根记 $a_{n,Z}$，倒根 $\lambda_{n,Z}=1/a_{n,Z}$。由[远端相位 (4)–(5)](../../20261211-scale-rigidity/zero/phase.md#正方向的上半平面)及[实极点表示](../../20261211-scale-rigidity/zero/orthogonal.md#非紧支窗及极点质量)，
$$
     S_Z(w)=\frac{J_Z(\sqrt w h)}{\sqrt w}
        = c_\infty+\sum_{n\ge1}\frac{2p_{n,Z}}{a_{n,Z}^2-w},
       \qquad p_{n,Z}>0,\qquad S_Z(0)=I,\quad S'_Z(0)=P_Z .
$$
此处 $c_\infty=0$，仅用 $c_\infty\ge0$ 也够。特别地 $P_Z>0$。取任意 $b\ge0$，定义偶整函数
$$
           T_{Z,b}(t)=H_Z(th)/t+b M_Z(th)
                     =M_Z(th)\,[S_Z(t^2)+b].
$$
原点取连续值 $I+b$。$S_Z$ 在上半平面有正虚部，在第一枚平方极点前为正，在每对相邻极点间严格递增且从负无穷到正无穷。故 $T_{Z,b}$ 的正根在 $a_{n,Z},a_{n+1,Z}$ 间恰有一枚，全部简单，没有非实根。原来的极点处 $H_Z\ne0$。记此枚正根为 $b_{n,Z}(b)$，非根处的计数为
$$
              k_{Z,b}(t)=k_Z(th)-\mathbf1_{\{S_Z(t^2)<-b\}},
                 \qquad t>0.                                      \tag{1}
$$
对任意固定 $1\le E\le D$，只取有限 $E$。由原稿 (4) 得
$$
  \boxed{\qquad
       k_{X,E b}(t)\le k_{Y,b}(t),\qquad
       b_{n,X}(E b)\ge b_{n,Y}(b)\quad (b\ge0,\ n\ge1).
  \qquad}                                                           \tag{2}
$$
确实若两份 $k$ 不同，差至少一，足以支付任意一侧的指标。若相同且右侧指标为一，则 $J_X(th)\le E J_Y(th)<-Ebt$，左侧指标也为一。先避开各自根，整条实轴上的排名由单侧极限得到。取 $b=0$ 即得 $H_Z(th)/t$ 的所有正根同序。

## 方差缺口与全阶矩

对于任意 $b\ge0$，$\log(S_Z(w)+b)$ 在开上半平面取虚部在 $(0,\pi)$ 的分支。在负轴上取实值，正轴上虚部边值为 $\pi\mathbf1_{\{S_Z<-b\}}$，至多去掉离散点。由有界虚部的 Poisson 公式及原点值，
$$
    \log\frac{S_Z(w)+b}{I+b}
       =\int_{\{x>0:S_Z(x)<-b\}}
                       \left(\frac1{x-w}-\frac1x\right)dx .         \tag{3}
$$
右边在原点附近解析，虚部恰有相同的 Poisson 表示，差只能是实常数。于是对每个 $m\ge1$，
$$
 \begin{aligned}
   m[w^m]\log\frac{S_Z(w)+b}{I+b}
      &=\sum_{n\ge1}\left(\lambda_{n,Z}^{2m}-b_{n,Z}(b)^{-2m}\right),\\
   \frac{P_Z}{I+b}
      &=\sum_{n\ge1}\left(\lambda_{n,Z}^{2}-b_{n,Z}(b)^{-2}\right).
 \end{aligned}                                                       \tag{4}
$$
此处不需给 $H_Z$ 另证整函数增长阶。由 (2)，
$$
  \sum_n(\lambda_{n,Y}^{2m}-\lambda_{n,X}^{2m})
       \ge m[w^m]\log\frac{S_Y(w)+b}{S_X(w)+E b}.                      \tag{5}
$$
对 $m=1$ 用 $\sum_n\lambda_{n,Z}^2=V_Z/2$，后式由 Lee–Yang 乘积与[严格次二次增长 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md)。故
$$
             \frac{V_Y-V_X}{2}\ge
                 \frac{P_Y}{I+b}-\frac{P_X}{I+E b}.                 \tag{6}
$$
由原稿 (4) 在微小 $t$ 取首个非平凡系数，得 $P_X\le P_Y$。取 $b=I/\sqrt E$，令 $E\uparrow D$，得到
$$
        \boxed{\qquad
          \frac{V_Y-V_X}{2}\ge
              \frac{\sqrt D-1}{\sqrt D+1}\frac{P_Y}{I}.
        \qquad}                                                     \tag{7}
$$
$D=\infty$ 时系数为一。以 $p_Z=P_Z/I$ 记，(6) 对 $b\ge0$ 的最佳下盖在 $D>1$ 时为
$$
      \begin{cases}
          p_Y-p_X,&D p_X\le p_Y,\\
          (\sqrt{D p_Y}-\sqrt{p_X})^2/(D-1),&D p_X>p_Y ,
      \end{cases}
$$
无穷时取极限。该式由一元微分直接得出。特别地 $D>1$ 时，只要一类窗满足 $P_Y/I\gtrsim V_Y$，方差在该族便有统一相对缺口。所有固定非负非零光滑形状的任意倍率、平移、正振幅符合此条件，因滑动幂和[三次能量比较](../../20261211-ising-c4-09/limit.md#反向与比值)。对任意形状不能丢掉 $P_Y/I$。例如固定 $N$ 枚等幅同形窗，先把它们互相送远，则 $P_Y/I$ 有界，$V_Y$ 随 $N$ 线性增长。

## 连续相位的积分

原稿的 $\theta_{Z,d}(th)$ 在非根处是 $\pi k_Z(th)+\arctan(d J_Z(th))$。对任意 $d>0$ 有精确恒等式
$$
     \boxed{\qquad
        \int_0^\infty
          \frac{\theta_{Y,d}(th)-\theta_{X,d}(th)}{t^3}\,dt
                          =\frac\pi4(V_Y-V_X).
     \qquad}                                                        \tag{8}
$$
计数部分由逐根积分得到。为核对反正切，取 $L_Z(z)=\log(1-i d J_Z(zh))$，用右半平面主支。它虚部有界，实轴边值虚部为 $-\arctan(d J_Z(th))$，关于 $t$ 奇。由 Schwarz 积分减去原点常数，或与 (3) 同理用 Poisson 虚部比较，有
$$
   L_Z(i s)=\frac{2s^2}{\pi}\int_0^\infty
                \frac{\arctan(d J_Z(th))}{t(t^2+s^2)}\,dt,\qquad s>0 .
$$
右边减去 $d I s$ 恰是分子减去 $d I t$。由于 $J_Z(th)=I t+P_Z t^3+O(t^5)$，余项在原点为 $O(t^3)$，无穷端为 $O(1+t)$。同除以 $s^2$ 送零，左边二次项由 $\log(1+d I s+O(s^3))$ 给出，得到
$$
       \int_0^\infty
         \frac{\arctan(d J_Z(th))-d I t}{t^3}\,dt
                         =-\frac\pi4 d^2 I^2 .
$$
两场的这一项相消即得 (8)。式 (7) 给 (8) 一个非负的统一余项，但没有假设 $D>1$ 在全部归一化场对上远离一。
