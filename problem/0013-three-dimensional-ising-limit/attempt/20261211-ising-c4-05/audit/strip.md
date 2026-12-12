# 竖条预测的首项

**ising-05，Lacia，候选条件证明。** 任意场版的短距估计使用 09 [三阶界 (1)–(3)](../../20261211-ising-c4-09/third.md)、t13s [赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[一盒与两盒接线](../../20261211-tangent-uniqueness/fk/mixing.md)和[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)。最后从格到场另用[有号首项 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、本端[正壁 (1)](../positive.md)与[内部等价性](trace.md)的局部部分。写 $g_r^2=G(\lfloor r\rfloor e_1)$，使用
$$
    c(s/r)^b\le g_r/g_s\le C(s/r)^a,\qquad
          1/2<a\le b<3/4,\quad 1\le s\le r .
$$
下文不要求尺度律。先作两项格上估计。

## 三块的混差

在原格任一有限删图上，允许任意共同实场和任意已经固定的站。取两块 $I,J$，直径至多 $s$，距离至少 $r$。目标组 $K$ 距两者至少 $d$，直径不限。假定 $r\le d$ 且 $s\le c r$，$c$ 充分小。写
$$
                 u=g_r/g_s,\qquad v=g_d/g_s.
$$
记 $\Delta_I,\Delta_J$ 为改变两份完整条件记录的差。任一只读 $K$ 的有界 $F$ 满足
$$
     \left|\Delta_I\Delta_J E[F\mid I,J]\right|
                         \le C u v\|F\|_\infty .                   \tag{1}
$$
单次变化至多 $C v\|F\|_\infty$。两块自身在给定任何共同记录后仍有 $O(u^2)$ 的相对密度误差。后两项由任意场赔率及一盒、两盒接线立即得到。

先估计三份图样联合概率的对数三次差分。每处可先比较有序的两份图样，任意两份由逐点最小图样桥接。三块中各自不变的站固定。把 $J$ 和 $K$ 中各自改变的站分别收缩成两枚自旋 $B,C$。空变动时无事可证。固定 $I$ 的两种取值，在余图得到两个有序场 $H^-\le H^+$，给 $B,C$ 各加同一组辅助实场，使下场的二元表为
$$
                P^-(B=x,C=y)=(1+\rho xy)/4 .
$$
这只需删去表的对数中两项线性系数，不改变待估的对数三次差。零场把 $J,K$ 接线后的二点至多 $C'v$，故 $|\rho|\le C'v$。固定 $C$ 后两种 $I$ 所给的 $B$ 条件均值之差至多 $C'u^2$，固定 $B$ 后 $C$ 的差至多 $C'v$。这是在固定另一端之后对原有序两图样作二次对数差，由相同的赔率上盖控制，辅助场不改变对数差。相应的上场均值满足
$$
         |m_B^+-\rho m_C^+|\le C'u^2,\qquad
         |m_C^+-\rho m_B^+|\le C'v .
$$
故两个均值改变分别至多 $C'u^2,C'v$，用到 $v\le C'u$。由 09 [三阶界积分式 (3)](../../20261211-ising-c4-09/third.md)，
$$
     |\Gamma^+_{BC}-\Gamma^-_{BC}|
          \le 2\sqrt{G^{\mathrm{wire}}_{BC}}\,
                    \sqrt{(m_B^+-m_B^-)(m_C^+-m_C^-)}
          \le C'uv .
$$
两份二元表的全部坐标均一致离零。对数交叉比是均值对和协方差的光滑函数，协方差为零时恒零，故对两个均值的导数为 $O(v)$，对协方差的导数为 $O(1)$。所得交叉比变化为 $O(uv)$。这就是所需三次差。这里没有在第三组也接成一点的图上直接套用原格两盒上盖。

因此 $\Delta_I\Delta_J\log P(K=w\mid I,J)$ 随 $w$ 的振荡为 $O(uv)$。以两块都在原图样时的 $K$ 律为基准，单独变动其一的密度比 $f,g$ 各为 $1+O(v)$，均值一，同时变动的密度比为 $e^{c_1+O(uv)}fg$。因 $E[fg]=1+O(v^2)$，归一性给 $|c_1|\le Cuv$。三密度比的二次差逐点为 $O(uv)$，得 (1)。

## 远历史的影响

给定一份待揭示的宽 $s$ 记录 $I$，目标 $F$ 距它及其余全部历史块至少 $d$。每块直径至多 $s$。先给任意近历史 $\mathcal H_0$，之后依次再读远历史 $J_1,\ldots,J_m$，记累积资料为 $\mathcal H_j$。设 $r_j=\min(d,\operatorname{dist}(J_j,I))\gg s$。记
$$
  D_j=E[F\mid\mathcal H_j,I]-E[F\mid\mathcal H_j],
  \qquad A=\sum_{j=1}^m(g_{r_j}/g_s)^2 .
$$
则
$$
     \boxed{\quad
       \|D_m-D_0\|_2\le C\|F\|_\infty(g_d/g_s)(\sqrt A+A).
     \quad}                                                       \tag{2}
$$

确实，给定 $\mathcal H_{j-1}$，写 $f(i,w)=E[F\mid I=i,J_j=w]$，暂略该共同条件。$D_j-D_{j-1}$ 是
$$
   f(i,w)-\int f(i',w)\,dP(i'\mid w)
    -\int f(i,w')\,dP(w'\mid i)+\int f(i',w')\,dP(i',w').
$$
以 $P(i'),P(w')$ 代替前两个条件律，最后以乘积律代替原联合律，费用至多 $C\|F\|_\infty v u_j^2$，其中 $u_j=g_{r_j}/g_s$。这里先减去 $f$ 的一个固定值，余下振幅至多 $C v\|F\|_\infty$。由 (1) 余项至多 $C v u_j\|F\|_\infty$。相对于 $\mathcal H_{j-1}\vee\sigma(I)$ 的漂移另有 $C v u_j^2\|F\|_\infty$ 上盖，因为 $E[F\mid\mathcal H_j,I]$ 自身是鞅，另一项的增量以 $P(w)$ 平均为零且振幅至多 $Cv\|F\|_\infty$，改用 $P(w\mid i)$ 只再乘 $O(u_j^2)$。漂移直接相加，其余的鞅差作二次和即得 (2)。

在一维等距排列、长度不超过固定倍数 $d$ 的历史中，只保留距 $I$ 最多 $M$ 格块的近历史，余下 $A\le C\sum_{j>M}j^{-2a}\le C' M^{1-2a}$。因而该条历史即使有 $O(d/s)$ 份记录，去尾费用相对单次振幅上盖仍有严格幂增益。

## 竖条上的经典条件期望

取一条实际磁切线 $X$，用 $g_R$ 为磁单位，$g_X(h)=\lim_R g_{\lfloor h R\rfloor}/g_R$。在全正壁下取零时片 $(x,z)$，$z>0$ 为离壁高度，$x$ 是沿壁空间坐标。记 $\mathcal T_h$ 为 $|x|<h$ 的整根竖条的片迹资料。令 $F$ 为有界连续的体场或片迹柱函数，支撑紧含于正壁内部，且距直线 $\{x=\tau=0\}$ 正距，$\tau$ 为欧氏时间。写
$$
   b_F(z)=\operatorname{Cov}_+\left(X^+(0,0,z),F\right),\qquad z>0 .
$$
此处点插入只指远测配对，按小概率窗缩点取得。则
$$
     \boxed{\quad
     \limsup_{h\downarrow0}\sqrt h\,g_X(h)\,
            \|E[F\mid\mathcal T_h]-EF\|_2
                     \le C\|b_F\|_{L^2(0,\infty)} .
     \quad}                                                       \tag{3}
$$
$C$ 与 $F$、其支撑和指定切线无关。$b_F=0$ 时给出严格的小量。无壁全格的整线版本相同，只须将高度集改成 $\mathbb R$。也允许 $F$ 中同时有有限多份独立场，且只对其中一份的条带作预测，其他份先平均。

先解释缩点。固定 $0<\delta<L<\infty$，对 $z\in[\delta,L]$ 选固定比例 $R$ 的清洁盒避开壁和目标。用[有号首项](../../20261211-tangent-uniqueness/higher/signed.md)于任一小窗中两枚点自旋各自的清洁小盒预测，两磁荷都为一，一次范数至多 $C g_{\lfloor u R\rfloor}$，其中 $u$ 为小窗宽度。也可先给清洁大盒的壁，再将小盒的预测对内点积分。得到缩点差 $O_{\delta,L,F}(u^\gamma)$，可用于正壁和任意有界远测。故 $b_F$ 连续，格上对应的
$$
       b_{F,R}(z)=\operatorname{Cov}_+(\sigma_{(0,0,\lfloor Rz\rfloor)},F_R)/g_R
$$
在该紧集一致收敛，所用测试极限是[内部迹与体场](trace.md)的局部联合收敛。近零或无穷端还可用给定 $F_R$ 所在外区后该点的条件均值振荡，或直接对点与远端接线使用任意场赔率。距目标 $D R$ 时，$|b_{F,R}(z)|\le C\|F_R\|_\infty g_{\lfloor DR\rfloor}/g_R$，故 $b_F$ 有界且 $z\to\infty$ 时为 $O_F(z^{-a})$，平方可积。

### 离壁、离无穷的有限段

固定 $h>0$ 后先作格上预测。取 $z_j=(j+1/2)h$，逐个读取条内 $jh\le z<(j+1)h$ 的整张格片，从 $j=0$ 开始。格上的 $z$ 按连续坐标计。写 $\Delta_j F_R$ 为第 $j$ 步鞅差，$\Delta_j^{M}F_R$ 指此前只给最近 $M$ 片时的同一步鞅差。若 $\delta\le z_j\le L$，令 $d_0>0$ 小于 $\delta$、一、目标距轴距离的固定小倍。用 $s=\lceil4hR\rceil,d=\lfloor d_0R\rfloor$ 及 (2)，得
$$
  \|\Delta_j F_R-\Delta_j^M F_R\|_2
           \le C_{\delta,L,F} M^{1/2-a}/g_{X,R}(h),\qquad
                      g_{X,R}(h)=g_{\lfloor hR\rfloor}/g_R .        \tag{4}
$$
这里 $M$ 大于固定常数，$h$ 充分小，$R$ 充分大。距离超过 $d$ 的片数至多 $O(L/h)$，其平方和上盖为 $C_{d_0,L}h^{2a-1}$，当 $Mh\le d_0$ 可吸入 (4)。

在水平距离 $\lambda_j=\min(z_j,1)/4$、高度 $z_j$ 处取一枚自旋，按所在半宽 $\lambda_j R/10$ 清洁盒的壁作预测，再除 $g_{\lfloor\lambda_j R\rfloor}$，记 $T_j$。其上确界有统一常数上盖，且
$$
      b_{T_j,R}(z_j)\asymp g_{\lfloor\lambda_j R\rfloor}/g_R,
       \qquad
      \left\|\Delta_j T_j/b_{T_j,R}(z_j)\right\|_2
                            \le C/g_{X,R}(h).                       \tag{5}
$$
第一项来自[正壁 (1)](../positive.md)，第二项用任意场的一盒赔率。两处常数都与 $\delta,L$ 无关，允许 $h$ 上限依 $\delta,L$ 改动。$T_j$ 与条带的距离是一致正数，故也有 (4) 的估计，常数允许依 $\delta,L$。

现令 $U$ 为这 $M+1$ 片的并，处在中心 $z_j$ 的半宽 $C M h R$ 盒中。壁和两种外测试都可放在半宽 $c d_0R$ 的更大盒外。对全格的[有号首项 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)，将全正壁的指定事件同外测试一起处理，先固定有限壁再穷尽。对任一 $U$ 图样 $u$，同一函数 $Q_j(u)$ 使 $V=F_R,T_j$ 均满足
$$
 E_+[V\mid U=u]-E_+ V
      = Q_j(u)b_{V,R}(z_j)
            +O_{\delta,L,F,M}(h^\gamma/g_{X,R}(h)).                 \tag{6}
$$
具体地，以 $L_0(u)$ 为全格磁荷，$m$ 为该中心站的壁下均值。分母 $P_+(U=u)/P_0(U=u)=1+L_0(u)m+O_{\delta,M}(h^\gamma/g_{X,R}(h))$，一致趋一。取 $Q_j(u)$ 为 $g_R L_0(u)$ 除该分母，分子中减均值后只余中心站协方差。取固定 $M$ 时 $g_{\lfloor CMhR\rfloor}$ 与 $g_{\lfloor hR\rfloor}$ 可比，足够支付余项。在 (6) 减去对旧 $M$ 片的条件期望，沿 $T_j$ 消去 $Q_j$，再用 (4)。令
$$
        \psi_j=\Delta_j T_j/b_{T_j,R}(z_j).
$$
于是
$$
 \|\Delta_j F_R-b_{F,R}(z_j)\psi_j\|_2
    \le \frac{C_{\delta,L,F}M^{1/2-a}
                        +C_{\delta,L,F,M}h^\gamma}{g_{X,R}(h)} .     \tag{7}
$$
这里先删历史尾，再作小盒磁投影，最后把用于定比的 $T_j$ 恢复成完整历史。因而左边的差本身属于完整历史的第 $j$ 个鞅差空间。若直接以小历史的投影跨片求和，则不能使用该正交性。

### 尾和极限

$z_j<\delta$ 时每片的 $\|\Delta_j F_R\|_2$ 由一盒赔率上盖为 $C_F/g_{X,R}(h)$，$z_j>L$ 且 $L$ 大于目标直径与位置的充分大倍数时上盖为 $C_F z_j^{-a}/g_{X,R}(h)$。故两尾全部鞅差之和的范数乘 $\sqrt h g_{X,R}(h)$ 后至多为
$$
          C_F\big(\sqrt{\delta+h}+L^{1/2-a}\big).
$$
固定 $h,M,\delta,L$ 时，所有前缀允许先取任意有限长度，因正交性所得估计同时覆盖无穷前缀。内段使用 (7) 的二次和和 (5)，乘同一因子后的上盖为
$$
      C\left(\sum_{\delta\le z_j\le L} h |b_{F,R}(z_j)|^2\right)^{1/2}
                    +C'_{\delta,L,F}M^{1/2-a}
                    +C'_{\delta,L,F,M}h^\gamma .
$$
传到实际切线只须用任意有界连续的紧支条内片迹柱函数与中心化 $F$ 配对，先在格上用上述上盖乘这枚测试的二范数，继而送格极限。再由稠密性取得条件期望范数。这里没有要求格上条件期望本身收敛。依次送 $h\downarrow0,M\uparrow\infty$，再去两尾，得 (3)。无壁版本先取任意有限竖段从一端读取，以横向距离一作锚，两尾均用大距离的界，再穷尽竖段即可。

## 一个线性表示

若 $Y_h$ 只读这条竖条的片迹，中心化且
$$
          \limsup_{h\downarrow0}\frac{\|Y_h\|_2}{\sqrt h\,g_X(h)}
                                 \le K,
$$
则 $E[Y_h F]$ 的任一同步聚值泛函一定有
$$
      \Lambda(F)=\int_0^\infty u(z)b_F(z)\,dz,\qquad
                                \|u\|_2\le CK .                     \tag{8}
$$
这里同步聚值可按任一子列或网理解，在所有已选测试的线性张成上要求共同收敛。由 (3) 该泛函只依赖 $b_F$ 且受其二范数控制，在这些函数的闭张成上用 Riesz 表示即可。特别地，结论不依赖每份小窗预测模式是否已有唯一单点系数。

对独立两份场的版本，取相同的 $h$，把各自的 $b_{i,F}$ 用对应场读数与 $F$ 的协方差定义。对乘积测试 $F=F_1 F_2$，条件期望就是两份条件期望之积。扣去常数和两份线性项，余项的二范数至多 $C_F/ (h g_{X_1}(h)g_{X_2}(h))$，由 (3) 和独立性。故当 $\|Y_h\|_2\le K\sqrt h\min_i g_{X_i}(h)$，因 $\sqrt h\,g_{X_i}(h)\to\infty$，全部余项消失。对乘积的有限和，按各份先取边际平均再用 (3)，得 (8) 的直和版本。若沿子列 $\min_i g_{X_i}(h)/g_{X_j}(h)\to0$，则第 $j$ 份系数可取零。

(8) 是经典片迹的结论。若只知 $Y_h=B_h\Omega$，且 $B_h$ 属于一个半平面的局域代数，则此处的支撑前提尚未满足。
