# 固定标签数的近碰撞尾

本端 ising-09，Lacia。候选推导。供按标签是否入选的 Bernoulli 多项式使用。每次只给已经选中的 $k$ 个中心单独建一棵树，壁可与极限支撑相交。与[分离树](branch.md)不同，此处不要求所有中心共用一棵有正间隙的树。主要输入是 05 端[清环估计][barrier]或[单盒投影](distance.md#先取图样上确界)、[有号投影][odd]与[偶图样混合][even]。本稿只证固定 $k$，不主张常数关于 $k$ 有可求和的增长率。

## 原格版本

使用题定三维临界最近邻无限自由原格，长度按每行的 $N$ 个格距记，取实数磁单位 $U>0$，写
$$
            g(r)=U g_{\rm lat}(N r),\qquad
            q(u)=J_{\rm lat}(u)/U .
$$
约定 $N r<1$ 时 $g(r)=U g_{\rm lat}(1)$。各行可有不同 $N,U$，要求 $g(1)$ 处于固定正紧集。全部距离按最大范数。取固定有界物理盒内的有限许多互异格心 $x_i$，一个非空有限记录 $P$，记
$$
    d_i=d(x_i,P),\qquad
    l_i=\min\left(1,d_i,\min_{j\ne i}|x_i-x_j|_\infty\right),
       \qquad \mu=\sum_i m_i\delta_{x_i},\quad m_i>0 .
$$
所用记录在共同有界盒内。设 $N\min_i l_i\to\infty$。每个 $v_i\ge0$ 是在首根前的角，支在 $Q_{\rho_i}(x_i)$ 中，满足
$$
       q(v_i)\le C m_i,\qquad
       \max_i\rho_i/l_i\to0,\qquad
       \max_i g(l_i)m_i\to0 .
                                                                    \tag{1}
$$
取整误差允许吸收到 $\rho_i$。实剂量下，假定下文使用的合窗均未到首根。事实上固定 $k$ 时，对至多 $k$ 枚的合窗，这在充分晚的行可由下文分母控制推出。

记 $B_r(x)$ 为最大范数闭球。假设总质量有界，且
$$
  \begin{aligned}
      &\sup_{\rm 行}\sum_i g(d_i)m_i<\infty,\qquad
       \lim_{\epsilon\downarrow0}\limsup_{\rm 行}
                     \sum_{d_i\le\epsilon}g(d_i)m_i=0,\\
      &\lim_{\epsilon\downarrow0}\limsup_{\rm 行}
         \sup_i
         \sum_{\substack{r\in 2^{\mathbb Z}\\l_i\le r\le\epsilon}}
                            [g(r)\mu(B_r(x_i))]^2=0 .
  \end{aligned}                                                     \tag{2}
$$
第二行可把球半径放大任意固定倍，并将求和的下端改成 $c l_i$，$c>0$ 固定。把尺度改到放大后半径的上邻二幂即可，末端少数项也可用 (1)。反之，若 $P$ 远离支撑，第一行只需总质量有界。

对标签集合 $I$ 定义
$$
       A_S=\frac{E[e^{i\sigma(\sum_{i\in S}v_i)}
                              \mid\sigma_P]}{M(\sum_{i\in S}v_i)},\qquad
       a_I=\sum_{S\subseteq I}(-1)^{|I|-|S|}A_S .
$$
取 $A_\varnothing=1$。对任一固定整数 $k\ge1$，有
$$
  \boxed{\begin{aligned}
     &\limsup_{\rm 行}\ \sum_{|I|=k}\|a_I\|_\infty<\infty,\\
     &\lim_{\epsilon\downarrow0}\limsup_{\rm 行}
         \sum_{\substack{|I|=k\\ \min_{i\in I}d_i\le\epsilon
                        \text{ 或 }\min_{i\ne j\in I}|x_i-x_j|_\infty\le\epsilon}}
                         \|a_I\|_\infty=0 .
  \end{aligned}}                                                    \tag{3}
$$
空的点对最小值取无穷。这里不把每份 $A_S$ 单独上盖后一律相加，二点压强允许发散。

## 只在已选标签上建树

固定 $I$，$|I|=k$。先对全部 $I$ 建一棵距离树。节点 $D$ 是非空子集，直径 $r_D$。若有至少两点，取 $h_D$ 使
$$
    c_k r_D\le h_D\le r_D,\qquad
       |x_i-x_j|_\infty\notin [h_D/L,h_D)
                                \quad(i\ne j\text{ 在 }D).
$$
$L$ 为充分大的固定常数。确实在 $h_D=r_D L^{-j}$ 中取 $\binom{k}{2}+1$ 个候选，其区间互不交。以距离小于 $h_D/L$ 为一类，三角不等式与间隙保证传递性。各类为儿子，至少两个，子直径小于 $h_D/L$，不同儿子间距至少 $h_D$。重复到单站。

现在自顶而下，遇到 $d(D,P):=\min_{i\in D}d_i\ge L r_D$ 时停下。单站一定可停。把各停点及其**整棵**下方树保留为森林，未停的祖先丢弃。对每个保留节点置
$$
       R_D=\begin{cases}
                    d(D,P),&D\text{ 是森林的一枚根},\\
                    r_{\rm parent},&\text{其余情形}.
             \end{cases}
$$
若 $D$ 是根，$d_i\asymp R_D$ 对 $i\in D$ 成立。若该根有被丢弃的父节点 $C$，则 $R_D\le (L+1)r_C$。所有非叶均有 $R_D\ge Lr_D$。

以 $D$ 中按固定顺序第一枚中心为心取完整格壁 $S_D$。其物理半宽取为 $h_C/10$，$C$ 为原距离树中的父节点。若 $D$ 是森林的根，另与 $d(D,P)/4$ 取较小值。若根本无父节点，只用后一数。各壁半宽均与 $R_D$ 按 $k$ 可比，且至少为 $L r_D/10$。诸根盒彼此分离且避开 $P$，子盒彼此分离且到父壁有固定倍父盒半宽的间隔。具体地，两个分支的最近共同祖先处两组各自的壁半宽至多为该祖先的 $h_C/10$。同一支上父盒直径尺度至多父壁半宽的 $10/L$，而子壁至多为该直径尺度的十分之一。各单站所取壁半宽至少为 $c_k l_i$，由 (1) 可忽略格取整，所有真实小团都在其中的中心小盒。

## 归一化与次数

每枚叶 $i$ 取单胞给壁消息 $1+i O_i+E_i$，按图样反号分奇部和偶偏差。两者均零均值。由[清环][barrier]及 (1)，
$$
           \|O_i\|_\infty\le C_k g(R_i)m_i,\qquad
           \|E_i\|_\infty\le C_k [g(R_i)m_i]^2 .
                                                                    \tag{4}
$$
以 $R_i$ 简记单叶的 $R_D$。引入只作记账的变量 $z_i$，令
$$
       B_i=1+i z_i O_i+z_i^2 E_i,\qquad
       B_D=\frac{\mathcal P_{S_D}\prod_{C\text{ 为儿子}} B_C}
                         {E\prod_{C\text{ 为儿子}}B_C},
       \qquad
       B_*=\frac{\mathcal P_P\prod_{D\text{ 为根}} B_D}
                         {E\prod_{D\text{ 为根}} B_D}.
                                                                    \tag{5}
$$
$\mathcal P$ 表无场条件期望。每个分母的形式常数项为一。每个非常数系数均零均值，按图样的奇偶性与总次数相同。由 Markov 性，在每个 $z_i\in\{0,1\}$ 时最末的 $B_*$ 等于对应 $A_S$，只要分母非零。这里递归只使用各子盒分开和当前给定集在子开盒外，不需要 $P$ 自身为封闭壁。每个标签仅出现于一枚叶，$a_I$ 正是 $B_*$ 中每个标签次数都正的系数之和。

## 每一项的代价

固定多重次数 $\mathbf n=(n_i)_{i\in I}$。令
$$
       p_D=\begin{cases}
              0,&\sum_{i\in D} n_i=0,\\
              1,&\sum_{i\in D} n_i\text{ 为奇数},\\
              2,&\sum_{i\in D} n_i\text{ 为正偶数}.
            \end{cases}
$$
对节点 $D$ 上的次数定义
$$
 \begin{aligned}
     W_D(\mathbf n)
       &=g(R_D)^{p_D}
           \prod_{i\in D}m_i^{n_i}g(R_i)^{n_i-p_i}
           \prod_{\substack{A\text{ 非叶}\\A\subseteq D}}
                   g(r_A)^{\sum_{C\text{ 为 } A\text{ 儿子}}p_C-p_A},
           \qquad W_D(0)=1 .
 \end{aligned}                                                      \tag{6}
$$
$p_i$ 指单叶。内部每个 $g(r_A)$ 的指数均为非负偶数。另记 $W_*(\mathbf n)$ 为各根 $W_D$ 的积。则有
$$
   \|[z^{\mathbf n}] B_D\|_\infty\le C_k^{|\mathbf n|}W_D(\mathbf n),
       \qquad
   \|[z^{\mathbf n}] B_*\|_\infty\le C_k^{|\mathbf n|}W_*(\mathbf n).
                                                                    \tag{7}
$$

先核对同一节点内的卷积。若 $\mathbf n=\sum_a\mathbf n^{(a)}$，记 $\Delta_A=\sum_a p_A(\mathbf n^{(a)})-p_A(\mathbf n)\ge0$。代入 (6) 后，
$$
         \frac{\prod_a W_D(\mathbf n^{(a)})}{W_D(\mathbf n)}
            =\prod_{\substack{A\text{ 非叶}\\A\subseteq D}}
                         \left(\frac{g(R_A)}{g(r_A)}\right)^{\Delta_A}
                \le C_k^{|\mathbf n|}.
                                                                    \tag{8}
$$
单叶的 $\Delta_i$ 由 $n_i-p_i$ 项消去。只用了尺度比较，偶节点没有另加正幂损失。若两份奇项在分母展开中相乘，合成偶节点时 $\Delta_A$ 可以为零，故不能无条件向 (8) 添入一个偶融合的小量。

从 (4) 对 (5) 归纳。把子乘积记成 $1+F$，则 $B_D-1=(\mathcal P_{S_D}-E)F\sum_{h\ge0}(-E F)^h$。总次数非零时，分母展开的各非零系数必为偶次数。对分子的系数先用[有号投影][odd]及[偶图样混合][even]，把半宽 $O(r_D)$ 内的奇系数或居中偶系数投至 $S_D$，在上确界范数下分别多得因子
$$
                       C_k(g(R_D)/g(r_D))^{p_D}.
$$
确实分子的奇偶与合成后的奇偶相同，且分子次数为正。若 $F$ 只有常数部分，它已被减去。其余各项用上确界范数和乘积展开。将同一子盒多次出现的次数按 (8) 合并，再用
$$
      W_D(\mathbf n)
         =\left(\frac{g(R_D)}{g(r_D)}\right)^{p_D}
                                \prod_{C\text{ 为儿子}}W_C(\mathbf n|_C)
$$
即得所需权。最后到 $P$ 不再用投影小量。每次几何级数在总次数 $n$ 上最多有 $n$ 份非恒定因子，分配 $k$ 个坐标的次数至多有 $C_k^n$ 种，因每个坐标都是一次弱分拆。树深至多 $k$，故可合为 (7) 的常数。

由 (4) 及固定 $k$，叶消息在两倍闭多圆盘上统一趋于一，(5) 仅有限次运算，各实际分母也一致趋一。故这些展开在布尔顶点绝对收敛。对 $a_I$ 只用 $n_i\ge1$，保留 $e_i\in\{1,2\}$ 与 $n_i$ 同奇偶。把 $n_i$ 减到 $e_i$ 不改变任何 $p_D$。由 (6)–(7) 及 $\max_i g(R_i)m_i\to0$，余下的偶次重复可逐站按几何级数求和。由此得到
$$
          \boxed{\qquad
                \|a_I\|_\infty\le C_k
                       \sum_{\mathbf e\in\{1,2\}^I} W_*(\mathbf e) .
          \qquad}                                                  \tag{9}
$$

## 固定一腿后向上求和

只须对固定森林形状、固定 $\mathbf e$ 求和，其数目只依赖 $k$。把每个 $r_D$ 归到上邻二幂 $r$，固定整棵树时只改常数。若 $D$ 有至少两个儿子，任意两个不同儿子的任意两枚标签距离都在 $[c_k r,r]$ 内。对内部节点只在 $R_D$ 给定上盖时计算。可固定一枚标签的位置 $x_i$，称为锚点，令
$$
                         W'_D=W_D/g(R_D)^{p_D}.
$$
内部权不再含父尺度。若 $\operatorname{diam} D\le R$，则对其余标签求和得到
$$
  \sum W'_D(\mathbf e)
             \le C_k m_i\,\mu(B_{C_kR}(x_i))^{p_D-1}.               \tag{10}
$$
求和时叶之间仍要求标签互异。彼此独立的正上盖相乘时可以放松互异限制。所有 $R$ 只需取至某固定共同上盖，常数可依赖 (2) 和总质量上盖。为看清递归，还可将 (10) 限制到某个内部非叶直径至多 $\epsilon$ 的项。在每个固定 $R>0$ 时，这部分之和为 $o(1)m_i$，其中 $o(1)$ 先取行上极限再令 $\epsilon\downarrow0$，对 $i$ 一致。

单叶时为 $m_i^{e_i}$，故 (10) 成立。设内部节点的各儿子已满足 (10)，记 $h=\sum_{\rm 儿子}p_C$。原锚点所在儿子用该锚点，其余儿子各任选一枚标签为新锚点。给定本节点直径档 $r$，各新锚点都在 $B_r(x_i)$，且远离原锚点至少 $c_k r$。把各儿子在 (10) 中的 $R$ 取为 $r$，先对非锚点再对各新锚点求和。本档上盖为
$$
      C_k m_i \big[g(r)\mu(B_{C_k r}(x_i))\big]^{h-p_D}
                         \mu(B_{C_k r}(x_i))^{p_D-1}.              \tag{11}
$$
其中常数可以沿固定有限树逐次放大。$h-p_D$ 若为正则至少是二，且 $r\ge l_i$，按 (2) 第二行求和即得 (10)。这样 $r$ 小于任意小阈值时的部分也一致趋零。

若 $h-p_D=0$，只能是两个奇儿子合并成偶节点。此时 (11) 可保留为
$$
          C_k m_i\,\mu\{y:c_k r\le |y-x_i|_\infty\le r\}.
$$
各二幂壳有界重叠，故和至多 $C_k m_i\mu(B_{2R}(x_i))$。只取 $r\le\rho$ 时的壳质量一致趋零。事实上 (2) 的小层上盖给所有 $l_i\le 2\rho$ 时的 $\mu(B_\rho(x_i))$ 一致趋零，有其它标签落入该壳必有 $l_i\le\rho$。因此在上述两种情形中都可以先去掉 $r\le\rho$ 的部分。余下只有固定多个 $r$，若碰撞发生在某个儿子内，用该儿子的 $o(1)m_j$ 上盖，其余仍用 (10)，此时 $g(r)$ 与总质量都有固定上盖。先送行极限和 $\epsilon\downarrow0$ 再令 $\rho\downarrow0$，完成 (10) 所附的碰撞结论。

对森林根 $D$，有 $R_D\asymp d_i$。用 (10) 后乘回 $g(R_D)^{p_D}$，得到以 $i$ 为锚的总上盖 $C_k m_i g(d_i)$。这里 $p_D=2$ 时还用了 $g(d_i)\mu(B_{C_k d_i}(x_i))\lesssim1$，因为 $d_i\ge l_i$，小尺度取 (2)，其余用总质量。对根锚点求和后，(2) 第一行给共同上盖。若根内有站距 $P$ 至多 $\epsilon$，则 $d_i\lesssim\epsilon$，该部分一致趋零。若不同根中有两站相距至多 $\epsilon$，其在原距离树中的最近共同祖先 $C$ 满足 $r_C\le C_k\epsilon$，且当时尚未停止，故 $d(C,P)<Lr_C$。于是该祖先内全部站都距 $P$ 至多 $C_k'\epsilon$，仍可按第一行去掉。对于余下的根内碰撞，先固定去掉距 $P$ 小于 $\rho$ 的所有根，在其余根上 $g(R_D)$ 有固定上盖，直接用 (10) 的碰撞结论，再送 $\rho\downarrow0$。根数最多 $k$，各根上盖可乘。由 (9) 得 (3)。

## 碰撞以外

当全部相互距离及距 $P$ 的距离至少为某固定 $\epsilon>0$ 时，可以在各中心的固定比例小盒取壁。若 $q(v_i)=m_i$，由[分离壁稿 (3)](distance.md#先取图样上确界)，叶消息等于 $1+i m_i B_i$ 加误差，其中 $B_i$ 是中心站预测乘格单位 $U$，奇余项为 $o_\epsilon(m_i)$，偶余项为 $O_\epsilon(m_i^2)$。这里 $\max_i m_i\to0$ 由 (1) 给出。每行也可用同一中心、同一预测，换成另一族支撑满足 (1) 且 $q(v_i')=m_i+o(m_i)$ 的源。在这部分标签上，两种 $a_I$ 之差为
$$
                             o_\epsilon(1)\prod_{i\in I}m_i .
$$
确实取同一批外壁，直接对叶乘积用 (5) 最后一式。对每枚叶的 $z_i$ 做缩放 $z_i=\zeta_i/m_i$，在 $|\zeta_i|\le c_{\epsilon,k}$ 的固定多圆盘中，分母距一小，两种乘积的奇项与偶项差都要逐项趋零。偶项的 $o_\epsilon(m_i^2)$ 用[分离壁稿 (3)](distance.md#先取图样上确界)中偶融合的额外正幂，不能只用 $O_\epsilon(m_i^2)$。于是商之差一致趋零，用 Cauchy 对含每个变量至少一次的项求和即得所述误差。各站总质量有界，配合 (3)，两种读数在固定阶 $k$ 的布尔系数差的上确界范数之和趋零。

本稿不要求 $P$ 与极限支撑分离。若在某固定粗盒的中间半盒内布置小团，$P$ 为该粗盒壁，则可直接用整棵距离树，或用上述森林且省掉贴壁尾。无论哪种情形，直接将 $a_I$ 的固定阶结论相加到无限多阶，仍需额外的一致上盖或正规族论证。

## 标签内的每枚多重指标

还可在 (3)、(9) 中将 $\|a_I\|_\infty$ 全部加强为
$$
     c_I=\sum_{\operatorname{supp}\nu=I}
          \left\|[\tau^\nu]
             \frac{E[e^{i\sigma(\sum_j\tau_j v_j)}\mid\sigma_P]}
                  {M(\sum_j\tau_j v_j)}\right\|_\infty .           \tag{12}
$$
若 $\mu$ 弱收敛到 $\sigma$，用 $c_I$ 为质量，把 $I$ 的各个标签位置按全部顺序均分得到的 $k$ 坐标对称测度，其弱聚点每一坐标边际绝对连续于 $\sigma$。这里仅用固定 $k$ 项各自的近域分离条件，不依赖主端[共同切分树 (2)–(8)](../projection/label.md)。该稿另有全标签上盖和任意固定深度结论。

将 (4) 的 $O_i,E_i$ 改成对 $\tau_i v_i$ 的单叶消息，按 $\tau$ 的各 Taylor 系数先取图样上确界范数再求和。由[鬼点稿 (1)](wire.md#命题)和[清环][barrier]，(4) 原样成立。此范数对乘法次可乘，均值和条件期望逐项施行。(5)–(9) 的 $z$ 系数估计都可用这一范数。其中奇偶性仍由 $z$ 总次数决定。每一叶的 $O_i,E_i$ 在 $\tau_i=0$ 处都为零，故展开中每一项关于 $z$ 与关于 $\tau$ 的指标支撑完全相同。在 $z_i=1$ 取值，先对各同支撑 $z$ 项的 $\tau$ 系数各自按绝对值求和，得到 (9) 右边也上盖 $c_I$。

任意指定坐标都可先作为其所在根的锚，故相应边际质量在 $x_i$ 上至多是 $C_k m_i g(d_i)$。只留 $d_i\ge\rho$ 时逐项受 $C_{k,\rho}\mu$ 支配，余下部分总质量在先送行极限再令 $\rho\downarrow0$ 时趋零。因此每个弱极限边际绝对连续于 $\sigma$。碰撞尾给弱极限对角质量零，可在开邻域使用弱收敛的下极限不等式。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/even.md
