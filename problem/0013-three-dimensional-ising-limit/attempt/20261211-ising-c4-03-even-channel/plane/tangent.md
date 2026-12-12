# 切向真空项对原始磁窗的接触

承接 [正高度预测的二次偏极化](pure.md)、[近面伸缩接触差](exchange.md) 及 [混合分部积分](../boundary.md) 的记号与候选输入。设 $u_i=u_{F_i}$ 是正高度有界紧支预测，$m_j=\xi(\phi_j)$ 是光滑紧支原始面窗，$\Psi=\Psi(u,m)\in C_b^3$。本页的 $\Psi_{u_i},\Psi_{m_j}$ 分别指两组变量的一阶偏导。写 $R(v)=\sum_a\mathcal R_a(v_a)$，$v$ 为光滑紧支平面速度，$\mathcal T_t(v)=\sum_a\int v_a(y)T_{3a}(y,t)\,d^2y$。则
$$
 \boxed{\begin{aligned}
   2 E[\mathcal T_t(v)\Psi]
      ={}&-E\sum_i\Psi_{u_i} R(v)u_i\\
        &+E\sum_j\Psi_{m_j}\,
             \xi\left(\operatorname{div}(v\phi_j)
                 -\tfrac12 q_X(t)(\operatorname{div}v)\phi_j\right)
             +o(1).
 \end{aligned}}                                                     \tag{1}
$$
$q_X(t)$ 取 [径向积分 (2)](exchange.md)，不假设该量有极限。这是对真空预测乘法项的公式，尚须与双点核在对角的贡献合并。

## 至多两枚近处磁腿

以下在平面上以任一点为局部原点，给定小半径 $r$。设 $v$ 支在半径 $r$ 的盘内，$\|v\|_\infty+r\|\nabla v\|_\infty\le1$。$H$ 为镜偶读数，支在半径 $Kr$ 的三维球外，$K$ 为足够大的固定数。令 $P=\prod_{j=1}^k \xi(\psi_j)$，$0\le k\le2$，各窗支在半径 $C_0 r$ 的盘内且 $\|\psi_j\|_\infty+r\|\nabla\psi_j\|_\infty\le1$，$K$ 充分大于 $C_0$。取 $0<t<c r$。有
$$
 \begin{split}
 |2E[\mathcal T_t(v)H P]|
      &\le C \|H\|_1 r^{-1}\big(r^2 g(r)\big)^k,\\
 2E[\mathcal T_t(v)H P]
      &=E\left[H\sum_{j=1}^k
          \xi\left(\operatorname{div}(v\psi_j)
                -\tfrac12 q_X(t)(\operatorname{div}v)\psi_j\right)
              \prod_{l\ne j}\xi(\psi_l)\right]+o(1).
 \end{split}                                                       \tag{2}
$$
第二式固定 $r,H$ 再送 $t\downarrow0$。$H$ 可为任意可积远读数，先作有界逼近；涉及近端有限个固定壳代表时与远端的相对密度有固定上盖，故可传到一次空间。下文给出所有用于积分的对偶上界。

对分离点组 $x_i$，采用 [接触差 (5)–(7)](exchange.md) 的局部计算。把所有磁点固定在面上，移动的是应力到高度 $t$。$H$ 远离整段运动，允许与其它远磁腿一起作测试。因 $H$ 镜偶，平面外环部分在 $t=0$ 仍为零。局部刚体 Ward 用的是在高度 $t$ **以下**恒定、穿越该层降到零的速度，故常速部分给负的磁点导数；线性部分用 $M_{3a}(y,t)$ 而非 $M_{3a}(y,-t)$，亦与该稿的计算反号。得到
$$
 \begin{split}
  2E[\mathcal T_t(v)H\prod X(x_i)]
    =-\sum_i\left(v(x_i)\cdot\nabla_i
                 +\tfrac12 q_X(t)\operatorname{div}v(x_i)\right)
                     S^H(\mathbf x)+o(1),
       \quad S^H(\mathbf x)=E[H\prod X(x_i)] .                     \tag{3}
 \end{split}
$$
求坐标导数时 $H$ 固定。所有分离处的移动先以远离 $H$ 的局部光滑速度作平移，再用 [分离壳代表](../../20261211-conformal-locality/local/point.md)。有界局部柱函数逼近、相对表及一次范数连续性给一般 $H$。$k=0$ 时直接由镜奇及应力位置导数得 $O(\|H\|_1 t r^{-2})$。

## 两磁窗可相交

核对 (3) 的一致可积性。为第一式把长度化为 $r=1$，应力积分带 $r^{-1}$，每个面窗带 $r^2 g(r)$。下面在这个单位取 $\|H\|_1\le1$。当 $k=2$ 记 $d=|x_1-x_2|\wedge1$，当 $k=1$ 置 $d=1$。则
$$
            |E[\mathcal T_t(v)H\prod X(x_i)]|\le C g(d)^2           \tag{4}
$$
对 $d>0$ 一致。最重要的是常向量不得在小于 $d$ 的尺度分别作绝对值求和。

先以覆盖两磁点和 $v$ 支撑的固定大球速度减去共同常数 $v(x_1)$，大球在 $H$ 支撑以内留出固定余量。这个部分按切面以下的刚体 Ward，控制在两个磁点**共同**平移的导数及外环应力配对之和。它们都至多 $C g(d)^2$。确实两磁点各取半径 $d/8$ 的小壳，范数至多 $Cg(d)$，共同平移可用离两点固定距离的应变壳代表。大球截断水平权在高度 $t$ 取值，可选成于小高度范围内不依赖高度。余下平面权 $w$ 在 $x_1$ 消失，Lipschitz 常数有统一上盖。

在水平距最近磁点为 $a\ge c_1 d$ 的区域，应力与两枚小磁壳给配对上盖 $C(a+t)^{-3}g(d)^2$；若 $a\ge t$，因镜像在零高度为零，还乘 $C t/a$。乘 $|w|\le C a$ 后按二幂环求和，得 $C g(d)^2$。若 $t\gtrsim d$，余下两小盘 $a<c_1d$ 也直接用高度分离、$|w|\le C d$ 和面积即可。

设 $t\ll d$。在 $x_2$ 处另扣去 $w(x_2)$ 乘半径 $c_2 d$ 的固定形状光滑截断，$c_1\ll c_2\ll1$。此项再次使用局部刚体 Ward。单点导数和环上项上盖为 $C d^{-1} g(d)^2$，而 $|w(x_2)|\lesssim d$。只在 $k=2$ 时需要此步。于是剩余权在两小盘均至多 $C a$。当 $a+t\ll d$ 时，应力和最近磁点的联合壳代表为翻号奇，先给上盖 $C(a+t)^{-3} g(a+t)$，再用磁混合到距离 $c d$，另一个磁点及远处 $H$ 给出的一次上界至多 $C g(d)$。故总上盖为 $C(a+t)^{-3}g(d)^2$。在 $a\ge t$ 时同样对高度导数应用此估计，多得 $t/a$。二幂求和正如前段。这就证明 (4)，且同一证明只需 $k=1$ 时保留一枚磁点。

$g(d)^2$ 在平面局部可积，故可对 (3) 积分。分部积分时先删近碰撞带；导数落在该带截断时两点速度之差至多 $C d$，与截断导数的 $O(1/d)$ 抵消，带积分趋零。因此没有额外的碰撞项，得 (2)。采用一般面窗时，积分本身也可先从分离小格近似，两磁窗乘积在二次空间的近碰撞带贡献按 Wick 界趋零，$H$ 取有界截断后先作此步。

## 一片上的二次多项式

记 $\mathcal J_t(v;\Psi)$ 为 (1) 左端加上
$$
                E\sum_i\Psi_{u_i}\Gamma_\xi(\mathcal T_t(v),F_i).
$$
这是 [预测函数稿 (3)](pure.md) 的积分版本。对只在 $u,m$ 中求导的函数，另记
$$
 \mathcal K_t(v;\Psi)
       = E\sum_j \Psi_{m_j}
           \,\xi\left(\operatorname{div}(v\phi_j)
                    -\tfrac12 q_X(t)(\operatorname{div}v)\phi_j\right).
$$
取一枚上述大小的面片，在其半宽大固定倍 $Kr$ 的同心盒外给出面资料。若 $P(u,m)$ 为二次以内的多项式，系数为仅依赖此外资料且有任意有限矩的随机数，则
$$
        \mathcal J_t(v;P)-\mathcal K_t(v;P)\longrightarrow0          \tag{5}
$$
于 $r$ 固定且所有 $F_i$ 离面高度大于 $10 K r$ 时成立。这里两边对 $P$ 线性，不对随机系数求导。

确实，按 [偏极化恒等式 (4)](pure.md)，将 $P$ 在 $u$ 坐标中作双侧偏极化，$m$ 保留原值。所得 $P^{\rm pol}(F,\theta F;m)$ 镜偶，故
$$
    \mathcal J_t(v;P)=2 E[\mathcal T_t(v)P^{\rm pol}(F,\theta F;m)].
$$
用 (2) 处理其中至多两枚磁腿。为清楚说明远腿的归属，若两枚面窗都覆盖全片，以截断 $\eta$ 保留半宽 $2r$ 内，在 $3r$ 外为零。先分出两腿都在 $1-\eta$ 的项，它们都可并入 $H$，因为离开速度支撑有正比例距离。其余每项至少有一腿在 $\eta$ 上，把另一腿以更大一个固定倍的截断 $\eta'$ 分开。若落在 $1-\eta'$，它与第一腿有大固定倍间距，可并入 $H$；若落在 $\eta'$，两腿都在给定外部系数以内，取 $K$ 充分大即可。$k=0$ 的上盖只要求远端与应力支持有正比例间距。截断在速度支撑邻域都恒定，故各腿接触项相加后得原来的窗。最后给出整面，$F,\theta F$ 在偏极化中的配对恢复 $u$，证得 (5)。

## 从一片到整面

令 $p>1$ 充分小，使 $p<\min(2-\beta,4/3)$。以网格尺度 $r$ 的有界重数光滑分割 $\chi_j^r$ 覆盖速度支撑，$j$ 表片中心。取更大固定倍的方片 $D_j^r$，以其外部资料作
$$
   u^{r,j}=E[F\mid \xi_{P\setminus D_j^r}],\qquad
   m_i^{r,j}=\xi(\phi_i{\bf1}_{P\setminus D_j^r}).
$$
在 $(u^{r,j},m^{r,j})$ 作 $\Psi$ 的二次 Taylor 多项式 $P_j^r$。系数有任意有限矩。由 [混合单端稿 (3)](../boundary.md)，
$$
   |u-u^{r,j}|\le C r^p,\qquad
          \|m-m^{r,j}\|_{L^b}\le C_b r^2 g(r)\le C'_b r^p
                                 \quad (1\le b<\infty).            \tag{6}
$$

记 $\mathcal S_t^r=\sum_j(\mathcal J_t-\mathcal K_t)(\chi_j^r v;P_j^r)$。只用 $r$ 小于固定门槛且 $t\le c r$。若 $r\asymp t$，则
$$
    |(\mathcal J_t-\mathcal K_t)(v;\Psi)-\mathcal S_t^r|
                                     \le C r^{3p-3}.               \tag{7}
$$
事实上 $\mathcal J_t$ 的第一项用应力的 $C t^{-3}$ 上盖和 Taylor 余项的 $O_{L^1}(r^{3p})$，全体片总面积有界。各一阶项的余量为 $O_{L^1}(r^{2p})$，条件协方差再由固定底面贴壁臂付 $C t^{-3}r^p$。$\mathcal K_t$ 中每片对磁腿的作用二次范数至多 $C r g(r)\le C r^{p-1}$，因速度梯度至多 $C/r$；一阶余量的二次上界为 $C r^{2p}$，片数 $O(r^{-2})$。

对于 $t\le c r$ 还需一致估计
$$
                |\mathcal S_t^r-\mathcal S_t^{2r}|
                                           \le C r^{3p-3}.         \tag{8}
$$
用两层分割的乘积分解速度，只保留相交的片对。单片对速度的上界及 $r$ 倍梯度上界均为常数。在相交片对附近选共同的半宽 $K' r$ 方片 $D_*$，$K'$ 仍充分大但 $D_*$ 包含于两枚 $D_j^r,D_k^{2r}$。取同样的外部预测 $u^*,m^*$。相邻 Taylor 多项式的差在此参考点展开成次数 $a+b\le2$ 的项，
$$
        c_{\nu\mu}(\xi)\,(u-u^*)^\nu(m-m^*)^\mu,\qquad
                         a=|\nu|,\quad b=|\mu|.
$$
系数仅读 $D_*$ 外面记录，且对任意固定有限 $l$，
$$
               \|c_{\nu\mu}\|_l\le C_l r^{(3-a-b)p}.               \tag{9}
$$
这由 (6) 及二次 Taylor 余项对函数值、梯度、Hessian 的上界得到。两枚 Taylor 多项式均先与在 $(u^*,m^*)$ 作的同次展开比较。

在 $\mathcal J_t$ 中先作偏极化。给出整面和 $D_*$ 对应的完整立方壁，将所有 $F_i,\theta F_i$ 分别用上、下侧预测替换。它们只读该壁及 $D_*$ 外面资料，且与 $u_i^*$ 相差至多 $C r^p$，因为任意侧顶面记录的预测相差至多 $C r^p$。给定这些资料时应力在更小的内区用壳代表，偏极化的两侧因子各至多一次，因此替换精确。两侧可能相乘，仍按条件独立处理。这样与 (9) 合并后，面磁腿之外的系数在任一固定有限次范数至多 $C r^{(3-b)p}$，整体镜偶。将 $m-m^*$ 中的至多两枚磁窗按 (5) 的近远分割处理，远部每枚在每个固定有限次范数至多 $C r^p$，近部用 (2) 第一行。外截断的面窗可有指示边缘，因为这些部分只在 $H$ 中作为远处读数。故每片对在 $\mathcal J_t$ 中的费用至多 $C r^{3p-1}$。在 $\mathcal K_t$ 中则由 (6)、(9) 直接得到同一上盖。片对为 $O(r^{-2})$ 枚，得到 (8)。

固定小 $s$，由 (5) 知 $\mathcal S_t^s\to0$。在 $s$ 的二幂细分中取 $r\asymp t$ 使 $t\le c r$，由 (7)–(8) 得
$$
          \limsup_{t\downarrow0}
             |(\mathcal J_t-\mathcal K_t)(v;\Psi)|
                                    \le C s^{3p-3}.
$$
令 $s\downarrow0$，最后对各 $F_i$ 的条件协方差用 [边界通量强收敛](../../20261211-conformal-locality/choice/comparison/flux.md)，证得 (1)。

这里将近处的二次 Taylor 多项式放在两个物理半空间后再作 Ward，不能先把两枚互相贴近的磁腿当作两个固定分离的插入。式 (2) 的共同位移估计和 (8) 的整片代价都是为此保留的。
