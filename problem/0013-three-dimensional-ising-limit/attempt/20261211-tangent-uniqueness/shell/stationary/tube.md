# 通过两孔的窄条不能生成非零的条件二阶响应

沿用[稀疏孔稿](sparse.md)的候选输入，特别是主端的[片迹比较与删缝 (3)][patch]和[重采样密度][resample]、c4-03 的[点标记 (5)、(9)][mark]和[两端振幅 (4)–(6)][refined]、c4-05 的[双孔标定 (1)、(3)–(4)][pair]。此处不再用稀疏格点同时取许多孔。固定一条实际磁切线，滑动幂下端 $1/2<\alpha$。$F$ 是固定有界正高度紧支读数，$u=E[F\mid\xi]$。

## 任意方向

定义 $\mathcal L_\delta$ 为真面二次空间中下述读数的有限线性组合的闭包。每项可读任意一条宽 $\delta$ 的开直条带上的全部真面磁迹，允许任意位置、方向及带内非线性函数。带长没有限制，不同项之间只允许相加。置
$$
                \mathcal L_*=\bigcap_{\delta>0}\mathcal L_\delta .
$$
则有
$$
  \boxed{\quad
     u\in\mathcal L_*
       \quad\Longrightarrow\quad
       E[C_{33}(f,g)u]=0
       \quad(\operatorname{dist}(\operatorname{supp} f,\operatorname{supp}g)>0).
       \quad}                                                       \tag{1}
$$
$f,g$ 任意实光滑紧支面权。特别，按[伸缩通量 (4)、(6)][charge]和[迹判据][trace]，对 $F=\Theta(0,1)$ 的小壳代表，
$$
 \boxed{\quad
  X\text{ 有尺度律}
   \quad\Longleftrightarrow\quad
             E[\Theta(0,1)\mid\xi]\in\mathcal L_* .\quad}           \tag{2}
$$
非尺度情形必有一份 $\delta_X>0$ 及一份严格正距离下界，**同时适用任意数目的条带和任意多方向**。这加强了[有限方向稿 (1)](width.md)。反向的逻辑用尺度律下迹二点为零，故正高度的迹预测本身为零。若 C 失败，按[有限方向稿末段](width.md)同样的可数选取，存在 $c>0$ 使 $\int\operatorname{dist}(u_X(0,1),\mathcal L_c)\,d\mu(X)\ge c$。这一步用 $\mathcal L_\delta$ 是任意有限方向之和的闭包，故距离是 $\inf_m d_X(m,\delta)$。

## 一对固定小孔的两种混合投影

在真面 $P$ 取两点 $x,y$，距离在固定正紧区间，位置在固定紧集。令 $A,B$ 是以两点为心、半宽 $h$ 的开方孔，孔内变量为 $a,b$，其余真面记录为 $o$。取
$$
                 h\ll r\ll 1 .
$$
$r$ 还小于两点间距和 $F$ 的高度余量的充分小固定倍。写 $E_r$ 为两端各自半宽 $r$ 的方片之并。令 $e$ 为 $E_r$ 中除两孔以外的记录，$\mathcal E_r$ 则包括两孔在内。边线均无额外资料，见[片迹稿][patch]。令 $p_o$ 为给出 $o$ 后 $(a,b)$ 的条件联合律，$p_o^A,p_o^B$ 为其边际。另以 $q_e^A,q_e^B$ 表仅给出 $e$ 后的两个条件边际。考虑在同一组面记录上只改变最后两项的三种律，
$$
        \pi(do)p_o,\qquad
        \bar\pi=\pi(do)p_o^A p_o^B,\qquad
        \widetilde\pi=\pi(do)q_e^A q_e^B .
$$
首项即真实律，$\pi(do)$ 记其余面的边际。三律间的密度及倒数有统一常数上盖。确实，给出 $o$ 后，两孔相隔正距，用[片迹条件比较][patch]。另给出 $e$ 后，每孔与 $E_r$ 外部的记录相距至少 $r-h$，故 $p_o^A/q_e^A$ 和 $p_o^B/q_e^B$ 亦有固定上盖和下盖。

在后两种乘积条件律中分别记
$$
  \bar M u=(1-\bar P_A)(1-\bar P_B)u,\qquad
  \widetilde M u=(1-\widetilde P_A)(1-\widetilde P_B)u ,
$$
$P_A$ 指把 $a$ 平均，其它记录固定。它们是各自二次空间的正交投影，消去所有只读 $(a,o)$ 或只读 $(b,o)$ 的项。特别
$$
                      \widetilde M u=\widetilde M\bar M u .         \tag{3}
$$
对 $u\in\mathcal L_*$，$\widetilde M u$ 只读 $\mathcal E_r$ 以及通过两孔的一条细管。确切说，取过 $x,y$ 的直线 $\ell$，令
$$
            T_h=\{z\in P:\operatorname{dist}(z,\ell)
                                      < C h (1+|z-x|)\}.
$$
宽 $h$ 的直条带若碰两孔，则完全包含于 $T_h$。因为其法向上两孔心的投影差为 $O(h)$，与 $\ell$ 的夹角因此为 $O(h)$。若只碰至多一个孔，它的读数被 $\widetilde M$ 消去；若碰两个孔，平均仅另读 $e$。对带内柱函数先按支撑分片，再作二次逼近，切分的面片边界可略去。由三律的比较及闭性得
$$
         \widetilde M u
               \ \text{可测于}\quad\mathcal E_r\vee\sigma(\xi_{T_h}).
                                                                    \tag{4}
$$
用近片边际积而非整份 $o$ 的条件边际积，正是为了保留 (4)。

## 内外振幅

对上述固定几何存在非负有界变量 $U_{x,h,r},U_{y,h,r}$ 和 $V_{x,r},V_{y,r}$，使
$$
 \begin{aligned}
   |\bar M u|&\le C_F U_{x,h,r}U_{y,h,r}V_{x,r}V_{y,r},\\
   E[U_{x,h,r}^2U_{y,h,r}^2]&\le C (h/r)^6,\qquad
                E[V_{x,r}V_{y,r}]\le C r^{2+2\alpha}.              \tag{5}
 \end{aligned}
$$
$U$ 只读 $e$ 中对应的一片，$V$ 只读该端半宽 $2r$ 以外、半宽 $D$ 以内的固定环，$D$ 选为严格小于两孔心间距及正高度余量的固定数。$V_{x,r},V_{y,r}$ 在 $r$ 固定时不依赖 $h$。系数一致于上述紧几何，允许依赖 $F$。特别四份振幅都不读孔内变量。由 (3) 及 (5)，
$$
           |\widetilde M u|\le 4 C_F U_{x,h,r}U_{y,h,r}V_{x,r}V_{y,r}
                                                                    \tag{6}
$$
在真实律下亦成立。

核对 (5) 的实现。先在原格，于固定原记录上分别换入两孔的任意图样。按[双孔稿 (3)–(4)][pair]，四份 $u$ 的混合差上盖为 $C_F b_x(Kh,S)b_y(Kh,S)$，$b$ 是[点标记稿][mark]在给定底面后两高度正磁窗的归一条件协方差。$K$ 为固定大常数，$S$ 取比 $D$ 小的固定数，也可用固定倍清洁 Harnack 改变。对两份独立换入的条件边际作平均即得 $\bar M u$ 的同一上盖。各端按[点标记 (5)][mark]分成 $b_i(Kh,r)$ 和 $b_i(r,S)$，$i=x,y$，各自只差固定倍。

为保证两段在连续场中同时有指定支撑，使用下述固定倍率选取。第一段的内端由[真实两端振幅 (4)–(6)][refined]可去掉 $h$ 孔，外端只需半宽 $r$ 内记录，故可用 $b_i(Kh,r)$ 对该环作条件期望代替。第二段的内端由[点标记 (5)][mark]可去掉半宽 $2r$ 内记录，外端按同一固定倍率局部化去掉 $D$ 以外记录，故可用 $b_i(r,S)$ 对相应环的条件期望代替。需要时先将中间高度 $r$ 改为一个固定倍，以在两个环之间留空带。具体做法是让第一段终于 $r$ 的小固定倍，第二段始于 $r$ 的大固定倍，中间遗漏的一段由[点标记 (6)][mark]的固定倍率上下盖支付。这些条件化与原量在每一端各自双向常数可比，因为先改动内端以外的一份无关记录、再改动外端以外的一份无关记录，幅度分别由两次逐表比较控制。于是可以直接取上述两个环上的投影作 $U,V$。按[点标记 (9)][mark]及相似换元，每份 $U$ 的二阶矩至多 $C(h/r)^3$，每份 $V$ 的一次矩至多 $C r^{1+\alpha}$，两端分离再用相对密度上盖得 (5)。

说明从原格传递第一行。固定 $h,r$ 及有限几何，记 $r_{AB}=dp_o/d(p_o^A p_o^B)$。有
$$
  \bar M u=u-E_\pi[u/r_{AB}\mid a,o]
             -E_\pi[u/r_{AB}\mid b,o]+E_\pi[u/r_{AB}\mid o].
$$
由[重采样密度 (3)–(4)][resample]及[双孔稿末段][pair]，比值和倒数有界且强收敛。整面、单孔、双孔和上述固定矩形环的预测按[片迹强收敛 (2)][patch]传递。两高度磁窗可用高矩截断，因而 $U,V$ 的条件期望也有强极限。由此仅以最后的真实律不等式传递 (5)。对一般 $F$ 按有界柱函数逼近，可保持上确界和正高度余量。没有要求四份换入记录在不同格距之间逐一耦合。

## 细管不再提供远端记录

记 $V=V_{x,r}V_{y,r}$。固定 $r$，则
$$
 \boxed{\displaystyle
 \lim_{h\downarrow0}
 \left\|E_\pi\!\left[
    \left|E_\pi[V\mid\mathcal E_r,\xi_{T_h}]
                        -E_\pi[V\mid\mathcal E_r]\right|^2
                         \,\middle|\,\mathcal E_r\right]\right\|_\infty=0 .}
                                                                    \tag{7}
$$
这里用的是给出 $\mathcal E_r$ 后的**一致**二次误差。只在整面平均后趋零还不足以乘上 $U_{x,h,r}^2 U_{y,h,r}^2$。

先在支撑 $V$ 的两个固定环中用有界函数 $V_l$ 作二次逼近，$V_l$ 只读有限紧片，至直线 $\ell$ 有正间距。确实从任何一枚面测试中删掉 $\ell$ 的趋零邻带，按面二点的局部可积性在二次中不改变极限。再用稠密柱函数和截断即可。由于两环与 $E_r$ 相距至少 $r$，固定几何下的相对密度比较给
$$
             E_\pi[|V-V_l|^2\mid\mathcal E_r]
                          \le C_r E_\pi|V-V_l|^2 .
$$
故只需对每个固定 $V_l$ 证明 (7)，其余用两次条件收缩。

取 $R$ 远大于两固定环的直径。在半宽 $R$ 的方框内，细管可由 $O_R(h^{-1})$ 枚直径 $O_R(h)$ 的小矩形盖住，它们到 $V_l$ 的支撑有固定正间距。先给出 $\mathcal E_r$，再逐个给出这些矩形。给定任何已有的矩形组合后，当前小片与目标的条件联合密度比在 $[\exp(-C_{R,l}h^\alpha),\exp(C_{R,l}h^\alpha)]$ 中，由[片迹稿的两个条件比较][patch]。因此每一步对 $V_l$ 的条件预测变化有逐记录上盖 $C_{R,l}\|V_l\|_\infty h^\alpha$，遇重叠先去掉已给区域。再给出大框以外整面，用同一比较在目标一端得到至多 $C_l\|V_l\|_\infty R^{-\alpha}$。条件在 $\mathcal E_r$ 下的鞅差两两正交，故平方后总费用至多
$$
               C_{R,l}h^{2\alpha-1}+C_l R^{-2\alpha}.
$$
给出真实细管比给出整个覆盖的资料少，其条件均方改进亦不大于上式。先送 $h$ 到零，再送 $R$ 到无穷，即得 (7)。此处用两孔心固定即可，不要求极限关于角度或位置一致。

## 两次缩小

若 $u\in\mathcal L_*$，(4) 与 (6) 允许在右侧对 $\mathcal E_r,\xi_{T_h}$ 取条件期望。按[两组比较][patch]及 (5)，
$$
                 E_\pi[V\mid \mathcal E_r]\le C E_\pi V
                                     \le C r^{2+2\alpha} .
$$
这里比较时将小的两块 $E_r$ 分别与远环比较，另一块可在第二次比较时先给出，故常数与 $r$ 无关。用 (7) 和 $U$ 的可测性，
$$
 \begin{aligned}
     \|\widetilde M u\|_{L^2(\pi)}^2
        &\le C_F E[U_{x,h,r}^2U_{y,h,r}^2]\,
                                 \big(C r^{4+4\alpha}+o_r(1)\big)\\
        &\le C_F(h/r)^6 \big(C r^{4+4\alpha}+o_r(1)\big)
                                    \qquad(h\downarrow0).
 \end{aligned}
$$
因此 $\limsup_{h\downarrow0}h^{-6}\|\widetilde M u\|_2^2\le C_F r^{4\alpha-2}$。左端的投影依赖 $r$。由 $\bar M\widetilde M u=\bar M u$、$\bar\pi$ 下的收缩和三律的统一比较，$\|\bar M u\|_{L^2(\pi)}\le C\|\widetilde M u\|_{L^2(\pi)}$。对不含 $r$ 的 $\bar M$ 用同一上盖再送 $r\downarrow0$，故 $h^{-6}\|\bar M u\|_2^2\to0$。

最后 $W_{AB}=1-1/r_{AB}$ 与任一只读 $(a,o)$ 或只读 $(b,o)$ 的量在真实律下正交，故 $E_\pi W_{AB}u=E_\pi W_{AB}\bar M u$。由[双孔稿 (4)][pair]有 $\|W_{AB}\|_2\le C h^3$，得
$$
                 h^{-6} |E_\pi[W_{AB}u]|\longrightarrow0 .
$$
对固定分离紧片其上盖统一有界，可直接用 (5) 在一个固定 $r$ 及 $V$ 的有界性。乘 $a_h^2 h^6\asymp1$，按[双孔定标 (2)][pair]的弱极限及支配收敛，得 (1)。

这条推导将障碍放在二次空间中由任意方向条带张成的闭子空间。没有证明实际迹预测落在该子空间。即使所有面柱测试都能用多条窄带联合读取，也不能据此在这里用条带读数之和逼近。

[patch]: ../../fk/subplane.md
[resample]: ../../fk/projection.md
[mark]: ../../../20261211-ising-c4-03-even-channel/mark.md
[refined]: ../../../20261211-ising-c4-03-even-channel/plane/refined.md
[pair]: ../../../20261211-ising-c4-05/action/pair.md
[charge]: ../../../20261211-ising-c4-05/energy/trace.md
[trace]: ../../../20261211-conformal-locality/stress/trace.md
