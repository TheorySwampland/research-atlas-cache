# 小磁荷的大剂量组及其二次主项

本页在[三边伸长](stretch.md)的原格上使用 [05 端中转 (1)、(4)–(5)][relay]、[单组振幅 (1)][ampl]、[实斜率 (3)](../slope.md)、[单层磁化上盖](../annulus.md)与[有号图样投影][signed]。所列为候选输入。本页不要求场强、原质量、方差或首根倒数有上界。

## 磁荷分配

$h\ge0$ 支撑有限。写 $W_h=e^{\sigma(h)}/E e^{\sigma(h)}$，$Q(h)=\ell(W_h)$，$b_i=\partial_i Q$，按下式把磁荷分到各站，
$$
                       \mu_h(i)=h_i\int_0^1 b_i(th)\,dt .
$$
则 $|\mu_h|=Q(h)$，$|\cdot|$ 在站点权上表示绝对值之和。允许硬钉时把无穷项先同时截为同一个实数再取极限。非硬钉项由逐点极限和有界收敛得到，硬钉项换元为共同硬钉强度 $u$，由 GHS 上盖被积函数为 $b_i(u\delta_i)=\operatorname{sech}^2u$。因此各权均有极限。对支持集删减 $h'=h\mathbf1_A$，有
$$
 \begin{gathered}
       \mu_{h'}\ge\mathbf1_A\mu_h,\qquad
       0\le Q(h)-Q(h')\le\mu_h(A^c),\\
                     |\mu_{h'}-\mu_h|\le 2\mu_h(A^c).
 \end{gathered}                                                     \tag{1}
$$
第一条是 GHS，随后用总质量恒等式。这样可按原磁荷权随机选切口，不需要事先知道各小块的容量。

## 结论

固定 $C_0>1$，$h$ 支在 $r\le |i|_\infty\le C_0r$，$r\ge1$。用 $g_r^2=q_r=G(0,\lfloor r\rfloor e_1)$，$\theta=g_r Q(h)$。当 $\theta\downarrow0$ 时原格上一致地有
$$
 \boxed{\qquad
          -\log b_0(h)=R(\mu_h)+o(\theta^2),\qquad
   R(\mu)=\tfrac12\sum_{i,j}\rho(0,i,j)\mu(i)\mu(j).
       \qquad}                                                      \tag{2}
$$
$R(\mu_h)\asymp_{C_0}\theta^2$ 由[全几何四点 (2)](../growth.md)。例如每组是一整块强场或硬钉，组径与组间距均可发散，且各组内部可无任何稀疏性。只要求全环的磁荷相对 $1/g_r$ 小。此式恢复了不同小组的交叉项。若 $r$ 有界，$Q(h)\to0$ 迫使各剂量趋零，有限多站的 Taylor 展开直接给出 (2)。以下可假定 $r\to\infty$。

## 任意分离记录上的线性项

暂只要求 $h$ 支于 $B_{C_0r}$。设图样区 $P\subset B_{C_1r}$ 与其支撑相距至少 $c_1 r$，常数固定。令 $\pi$ 为零场条件到 $P$。同一小量极限下有
$$
       \left\|\pi W_h-1-\sum_i\mu_h(i)\pi\sigma_i\right\|_\infty
                           =o(\theta).                             \tag{3}
$$

先证去掉部分源的估计。对 $0\le u\le h$ 及 $i\in\operatorname{supp}h$，
$$
       \|\partial_i\pi W_u\|_\infty\le C g_r b_i(u).                \tag{4}
$$
对有限场，左边逐图样 $v$ 的绝对值是
$$
       \frac{P_u(v)}{P_0(v)}\,
                    |E_u[\sigma_i\mid v]-E_u\sigma_i| .
$$
第一因子有常数上盖，由[实背景两区密度][odds]在零背景下对支撑和 $P$ 作固定数目小片分割。对第二因子，取包住 $P$ 的固定比例邻域的边界作分隔记录 $J$，距 $P$ 及场支撑均至少 $c_1 r/4$，例如取距 $P$ 为 $\lfloor c_1 r/2\rfloor$ 的层。它可被固定数目小盒覆盖，各有完整无场大倍缓冲。按[中转稿 (4)–(5)][relay]，条件均值差至多
$$
                   C \sum_x \Gamma_u(\sigma_i,\sigma_x)/g_r
$$
其中 $x$ 取这些小盒的中心。这里只需逐盒的命中估计，不需要各盒由清洁路径相连。任一 $x$ 有
$$
         b_x(u)\ge1-E_u\sigma_x\, Q(u)\ge1-C\theta^2
$$
由 GKS 及[单层磁化](../annulus.md)，支撑到 $x$ 的距离可比 $r$。在 $x$ 的清洁盒中用[中转 (1)][relay]，另取一枚无穷远站，得
$$
       \Gamma_u(\sigma_i,\sigma_x)b_x(u)\le C q_r b_i(u).
$$
这就证明 (4)。沿正方向积分得
$$
        \|\pi W_h-\pi W_{h'}\|_\infty
             \le C g_r(Q(h)-Q(h'))\qquad(0\le h'\le h).            \tag{5}
$$
特别地 $\|\pi W_h-1\|_\infty\le C\theta$。有无穷项可先同步截断。

为证 (3)，固定 $0<\eta,\delta\ll1$，取边长 $\delta r$ 的随机平移立方网格，删去距网格面不超过 $\eta\delta r$ 的全部站。按 (1) 可选平移，使删去站的 $\mu_h$ 质量不超过 $6\eta Q(h)$。由 (5)、(1) 和 $\|\pi\sigma_i\|_\infty\le C g_r$，将 (3) 换成删后版本至多花 $C\eta\theta$，常数独立于 $\delta,\eta$。以下仍写 $h$ 表示删后场，$\theta$ 可保留原上盖。

写各胞所余为 $h^a$。令 $Z_a$ 为 $W_{h^a}-1$ 条件到该胞内包住支撑的界面，取向外扩 $\eta\delta r/3$ 的小邻域边界。各邻域互不接触，均避 $P$。由 (5) 得
$$
       EZ_a=0,\quad \ell(Z_a)=Q(h^a),\quad
          \|Z_a\|_\infty\le C_{\eta,\delta} \theta .
$$
常数可依固定几何，但胞数有固定上界。将 $\prod_a(1+Z_a)$ 除以其均值，对 $P$ 投影后恰得 $\pi W_h$。因此
$$
 \begin{aligned}
    \pi W_h &= 1+\sum_a\pi Z_a+O_\infty(C_{\eta,\delta}\theta^2),\\
    Q(h)&=\sum_a Q(h^a)+O(C_{\eta,\delta}\theta^2/g_r).
 \end{aligned}                                                     \tag{6}
$$
第二式按原格 $\ell$ 在 $B_{C r}$ 的一次范数上盖。再由 (1)，$\sum_a\mu_{h^a}-\mu_h$ 非负，质量正是第二式的差额。

对一枚胞 $a$ 和其中任一支撑站 $i$，有
$$
           \|\pi Z_a-Q(h^a)\pi\sigma_i\|_\infty
                           \le C \delta^\gamma g_r Q(h^a).
$$
这里要避免让右端常数依赖 $\eta,\delta$。因在单项中其余额外胞已不存在，可从 $W_{h^a}-1$ 重新投到大固定倍 $\delta r$ 的界面。用[小区振幅 (3)][ampl]得一次上盖 $C g_{\delta r} Q(h^a)$，再用[有号图样 (1)][signed]传到 $P$，中心就取 $i$。按各胞磁荷在站点上的分配平均、求和，用 (6) 即得 (3) 误差除以原 $\theta$ 的上极限至多 $C(\eta+\delta^\gamma)$。令二者趋零。

## 两胞交叉项

回到 (2) 的环带。先假定全部场已分成有限个相距至少 $c r$、直径至多 $\delta r$ 的胞，$c,\delta$ 先固定。按上节投到各自不相交的界面，得到 $Z_a$。原点自旋也在固定小比例 $r$ 的界面上换为 $M$，$\|M\|_\infty\le C g_r$。所有这些界面及其内部在格上互不接触。令
$$
      m_a=E M Z_a,\qquad Q_a=\ell(Z_a),\qquad b_a=b_0(h^a).
$$
配分均值从 $1+\sum_{a<b} E Z_a Z_b$ 起步，余项 $O_c(\theta^3)$。将
$$
       b_0(h)=\ell(M W_h)-E(M W_h)Q(h)
$$
中每项改用上述乘积与归一，注意 $\ell(M)=1$ 及 $\ell(M Z_a)=b_a-1+m_a Q_a$，得到
$$
 \begin{aligned}
  1-b_0(h)=\sum_a(1-b_a)+\sum_{a<b}
     \big[m_a Q_b+m_b Q_a+E Z_a Z_b-\ell(M Z_a Z_b)\big]
                                    +O_c(\theta^3).                 \tag{7}
 \end{aligned}
$$
这里 $Q(h)=O(\theta/g_r)$，$EM W_h=O(g_r\theta)$，而 $1-b_a\le m_a Q_a=O(\theta^2)$。这些估计也直接核对了分母展开中的阶数。

对每一对不同胞，用 (3) 把 $Z_a,Z_b$ 换成相应的 $\sum_i\mu_{h^a}(i)\sigma_i$ 在该界面上的投影。每项误差 $o_c(\theta^2)$，因 $\ell$ 的代价只有 $C/g_r$。随后用分隔性去掉投影。故方括号等于
$$
             \sum_{i,j}\mu_{h^a}(i)\mu_{h^b}(j)\rho(0,i,j)
                                      +o_c(\theta^2).
$$
对单胞项，[振幅 (1)][ampl]给 $1-b_a=G(0,i_a)Q_a^2+O(\delta^\gamma q_r Q_a^2)$，$i_a$ 为胞内一站。按[碰撞估计](stretch.md)及二点相对连续性，$\rho(0,i,j)=2G(0,i_a)+O(\delta^\gamma q_r)$ 对同胞的 $i,j$ 一致成立。二点相对连续性也由[单点奇块 (3)][odd]取盒心为 $i_a$ 得到。用 (6) 将 $\sum_a\mu_{h^a}$ 换回 $\mu_h$，于是
$$
             1-b_0(h)=R(\mu_h)+O(\delta^\gamma\theta^2)
                                  +o_c(\theta^2).                 \tag{8}
$$
第一种误差的常数独立于分胞，因为 $\sum Q_a^2\le (\sum Q_a)^2$，而 (6) 使后者对充分小 $\theta$ 至多 $4Q(h)^2$。

## 消去分胞假设

同样选随机平移网格，丢掉 $\mu_h$ 质量至多 $6\eta Q(h)$ 的边带，得 $h'$。按 (1) 二次主项改变量至多 $C\eta\theta^2$，这里 $\rho$ 在当前环带至多 $C q_r$。由[实斜率 (3)](../slope.md)的格上同一积分证明，
$$
    |\sqrt{1-b_0(h)}-\sqrt{1-b_0(h')}|
       \le\sqrt{(Q(h)-Q(h'))(E_h\sigma_0-E_{h'}\sigma_0)}
       \le C\sqrt\eta\,\theta .
$$
确实沿线段逐站使用该稿 (1) 第二项，再用两次 Cauchy。两端 $1-b_0$ 均由 GKS 和磁化上盖控制为 $C\theta^2$。因此 (8) 传回原场，除以 $\theta^2$ 后上极限至多 $C(\delta^\gamma+\sqrt\eta)$。先送 $\theta$，再令 $\delta,\eta$ 趋零。最后 $-\log b_0=1-b_0+O(\theta^4)$，得 (2)。

[relay]: ../../20261211-ising-c4-05/relay.md
[ampl]: ../../20261211-ising-kac-fold/amplitude.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[odd]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
