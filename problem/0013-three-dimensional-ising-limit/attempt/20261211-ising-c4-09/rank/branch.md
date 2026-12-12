# 同时磁荷发散与分离树的三点势

本端 ising-09，Lacia。候选推导。续 01 端[同时发散集](../../20261211-c4-01-dilation-order/terminal/peak.md)与[二点容量 (1)–(2)][polar]。本稿排除一类可以没有二点能量的支撑，要求有分离树以及沿链的三点势尾一致趋零。关键是只在固定粗层读归一配分。以下使用[三点范数](../limit.md)、[全多圆盘](full.md)、[单盒方向和两盒合并](distance.md)、[有号投影][odd]、[偶融合][even]及其原格输入。

查重补记。01 端[确定树](../../20261211-c4-01-dilation-order/rank/forest.md)及[一般三点容量零](../../20261211-c4-01-dilation-order/rank/removal.md)已独立给出更一般的结论。本端另有按不同标签作 Bernoulli 选择的[一般证明](../projection/polar.md)和[固定标签数的碰撞上盖](collision.md)。本页保留带间隙的逐层递推和链上误差乘积 (11)–(12)。

## 结论

令 $Z_n\to Z$ 为题定三维实际磁切线的正倍数，轴向二点根 $g_n(1)=1$，极限的轴向二点根为 $g$。在一固定有界盒中取非空紧集 $E$。假设有非负有界紧支体窗 $v_n$，满足
$$
      F_{Z_n}(v_n)<1,\qquad
      J_{Z_n}(v_n\mathbf1_O)\longrightarrow\infty
            \quad(O\text{ 为任一碰到 }E\text{ 的开集}).
                                                                    \tag{1}
$$
这里 $F$ 是第一正根倒数，$J$ 是虚磁荷，$J'(0)[u]=|u|$。不要求 $\sup |v_n|<\infty$，允许按每个固定开集分别取极限。

取充分大的整数 $L$。令 $\ell_j=L^{-j}$，$j\ge0$。设有以边长一的盒为根、每层将边长缩至 $1/L$ 的子树。每枚节点 $C$ 有一至 $L^3$ 个儿子，均在父盒内，每一层可以只保留某些子盒。每个节点的闭包都与 $E$ 相交。同层不同盒的闭包在最大范数下距离至少为 $4\ell_j$。若可给各节点正质量 $m_C$，父质量恰为子质量之和，且
$$
        \lim_{k\to\infty}
          \sup_{\text{从根出发的链}}
           \sum_{j\ge k}\big[g(\ell_j)m_{C_j}\big]^2=0 ,
                                                                    \tag{2}
$$
则与 (1) 矛盾。初始盒可取任一固定边长，只须将各 $\ell_j$ 同乘它的边长。根位置任意，比较常数在固定根尺度上使用。

一个推论是
$$
      \boxed{\qquad
              \dim_{\rm H}E\le
             \limsup_{r\downarrow0}
                    \frac{\log g(r)}{\log(1/r)}\le\beta<3/4 .
      \qquad}                                                       \tag{3}
$$
特别地，不能只因[二点容量为零][polar]就把正维情形全部留下。证明 (3) 的选树步骤在文末。本式仍允许维数恰为磁指数。

## 固定一张有限树回到原格

将所有 $m_C$ 同乘一枚充分大的常数，使根质量为 $\Lambda$。它在整个证明中固定，(2) 仍成立。选 $x_C\in E\cap\overline C$。对第 $k$ 次试验只取至深度 $k$ 的有限树。每一末盒 $D$ 在 $x_D$ 周围取半宽 $\rho_k\ell_k$ 的小盒，其中 $\rho_k\downarrow0$ 足够慢，使
$$
           \max_{D\text{ 在第 }k\text{ 层}}
                    g(\rho_k\ell_k)m_D\ \longrightarrow0 .
                                                                    \tag{4}
$$
这是由 (2) 及[滑动幂][power] $g(\rho_k\ell_k)/g(\ell_k)\lesssim\rho_k^{-\beta}$ 得到。缩小开盒半径一半，按 (1) 取一枚足够晚的 $n=n(k)$，令每份相应限制的虚磁荷都大于 $2m_D$。固定 $k$ 后只有有限枚窗，$g_n$ 在所需的有限长度上都可要求与 $g$ 可比。

沿实现这枚 $Z_n$ 的原格列取充分细的一张格，长度单位为 $N$ 个格距，磁格胞单位为 $U$。对每枚限制以上述体窗的格胞权乘 $U$，得到原格角 $u_D$。由[有限站表到体窗][limit]所用的磁荷与配分传递，可要求
$$
       F_{\rm lat}\Big(\sum_D u_D\Big)<1,\qquad
                   J_{\rm lat}(u_D)/U>m_D
$$
并且各站都在相应半宽 $\rho_k\ell_k$ 的小盒内。以后只在这张原格上计算。按格尺度写
$$
         g_C=U g_{\rm lat}(N\ell_j),\quad b_C=g_C m_C,\quad
         l=\ell_{\rm lat}/U,\qquad q(u)=J_{\rm lat}(u)/U .
$$
$\ell_{\rm lat}$ 是远端泛函。格距可取到使 $g_C\asymp g(\ell_j)$ 对本试验全部已用尺度成立，包括 (4) 的长度。$g_C$ 记号在同层相同。每层比值的比较和下文的隐常数不依赖 $k,n,N$。因为所有格上尺度可取远大于一，取整不影响这些常数。

对每份末盒有两类原格源，记实参数 $0\le t\le1$。

* 实际源 $u_D(t)=s_D(t)u_D$，按 $q(u_D(t))=t m_D$ 选取 $s_D(t)\in[0,1)$。单腿正分式使其连续严格递增，且从零出发。相应合窗每个时刻仍在首根前。
* 比较源 $u_D^*(t)=t f_D$，其中 $f_D\ge0$ 在同一小盒内均匀铺开，原格总质量 $U m_D$。还会取复数 $|t|\le2$。由原格三点范数或二点方差，$F_{\rm lat}(f_D)\lesssim U g_{\rm lat}(N\rho_k\ell_k)m_D=o(1)$ 一致。故 $q(t f_D)=t m_D+o(m_D)$ 在该复盘一致，依据是[单腿正分式][leg]在谱顶趋零时的几何级数上盖。

将每一类源在节点 $C$ 内求和，写成 $u_C(t)$，比较类的上标在共用公式中略去。$C$ 的格壁 $S_C$ 取心为 $x_C$ 的最近站，半宽 $\lfloor 3N\ell_j/2\rfloor$。同层壁的闭内盒互不相交，儿子壁位于父壁内，距父壁至少为 $c N\ell_j$。因为 $x_{\rm child},x_C$ 在父闭盒内，而 $L$ 足够大。取
$$
       1+e_C+i o_C
          =\frac{E[e^{i\sigma(u_C(t))}\mid\sigma_{S_C}]}{M(u_C(t))}.
$$
$e_C,o_C$ 按图样翻号分别取偶、奇部分，复 $t$ 时可为复值。均为零均值。给定各壁的期望算子记 $\mathcal P_C$。

## 末盒的先验与比较

定义
$$
        X_C=\frac{|l(o_C)|}{m_C},\qquad
        Y_C=\frac{\|o_C\|_\infty}{b_C},\qquad
        Z_C^{\rm ev}=\frac{\|e_C\|_\infty}{b_C^2}.
$$
为避免混用，$Z_C^{\rm ev}$ 仅指这个比值，不指场。两类数据在末盒均满足
$$
     X_D+Y_D+Z_D^{\rm ev}\le C_0 .
                                                                    \tag{5}
$$
比较源用整个 $|t|\le2$，实际源只用实段。并且把分子逐一换成两类读数之差的模或范数，以 $\Delta X_D,\Delta Y_D,\Delta Z_D^{\rm ev}$ 记相应数值，则
$$
        \sup_{D,\,0\le t\le1}
           (\Delta X_D+\Delta Y_D+\Delta Z_D^{\rm ev})=o(1).
                                                                    \tag{6}
$$
事实上末盒源半宽相对壁半宽趋零，两类磁荷乘 $g_D$ 都一致趋零。用[分离壁稿 (3)](distance.md#先取图样上确界)在中间半宽
$$
              s_D'=\left\lceil C N\ell_k
                           \big(\rho_k+\sup_D b_D\big)\right\rceil
$$
与 $S_D$ 之间投影。中间壁距源有足够缓冲，$g_{\rm lat}(s_D')J_{\rm lat}$ 至多为 $C'(\sup_D b_D)^{1-\beta}$。比较源用 $2f_D$ 作包络。外壁奇部主项均为 $q(u_D(t))$ 乘 $U$ 倍的中心站预测，后者范数至多 $C g_D$，余项为 $o(b_D)$。偶部均为 $o(b_D^2)$。对复 $t$ 用系数绝对和，实际源则逐实 $t$ 用同一上盖。远端 $l(o_D)=q(u_D(t))$，由 Markov 性。于是 (5)、(6) 得证。

## 细层归一消息的稳定性

以下固定 $L$ 充分大，固定起始层 $j_0$ 充分深，使
$$
          \sup_{\rm 链}\sum_{j_0\le j\le k} b_{C_j}^2\le\eta
                                                                    \tag{7}
$$
其中 $\eta$ 稍后按 $L$ 选定。所有树均取 $k>j_0$。给定节点 $C$ 的儿子集 $\mathcal C$，令
$$
          P_C=\prod_{D\in\mathcal C}(1+e_D+i o_D),\qquad
          R_C=E P_C .
$$
给定子壁后独立，故
$$
     M(u_C(t))=\Big(\prod_{D\in\mathcal C}M(u_D(t))\Big)R_C,\qquad
        1+e_C+i o_C=\mathcal P_C P_C/R_C
                                                                    \tag{8}
$$
第二式在 $R_C\ne0$ 时成立。这里从下向上证明比较源在 $j\ge j_0$ 各节点整盘无零，同时给出两类的范数界。

对任一零均值奇函数 $V$ 仅读一枚子壁 $S_D$，以及仅读该壁的零均值偶函数 $U'$，由[有号投影][odd]和[偶融合][even]有
$$
 \begin{aligned}
     \|\mathcal P_C V\|_\infty
          &\le C_1 g_C |l(V)|
                       +\theta(g_C/g_D)\|V\|_\infty,\\
     \|\mathcal P_C U'\|_\infty
          &\le \theta(g_C/g_D)^2\|U'\|_\infty ,
        \qquad \theta=C_1 L^{-\gamma}.
 \end{aligned}                                                      \tag{9}
$$
$C_1,\gamma>0$ 与 $L$ 无关，取 $L$ 使 $\theta<1/8$。对任何父盒内的复读数 $W$ 还有 $|l(\mathcal P_C W)|=|l(W)|\le C_1\|W\|_\infty/g_C$，由有号投影的局部上盖及 Markov 性。对复读数分成实虚两部分只改固定常数。

以下 $X,Y,Z'$ 分别为子盒三个比值的最大值。若三者同受固定 $K$ 上盖，则有
$$
 \begin{aligned}
    X_C&\le X+C_{L,K} b_C^2,\\
    Y_C&\le C_1 X+\theta Y+C_{L,K} b_C^2,\\
    Z_C^{\rm ev}&\le\theta Z'+C_L Y^2+C_{L,K} b_C^2 .
 \end{aligned}                                                      \tag{10}
$$
详核。$g_D/g_C\le C L^\beta$，$\sum_D m_D=m_C$，故 $\sum_D\|o_D\|\le C_L Y b_C$、$\sum_D\|e_D\|\le C_L Z'b_C^2$。把每一奇因子计一次、每一偶偏差计两次，$P_C$ 的常数项以外，各个次数 $l$ 的范数至多 $C_{L,K} b_C^l$。儿子数有固定上盖。奇项均值零，故 $|R_C-1|\le C_{L,K} b_C^2$，取 $\eta$ 小使 $|R_C|\ge1/2$。奇部线性项为 $\sum_D\mathcal P_C o_D$，其它项连同除法误差至多 $C_{L,K}b_C^3$。线性项的磁荷按 $m_D$ 加权给 $X$，范数用 (9)。偶偏差的二次项是
$$
       \sum_D \mathcal P_C e_D
                 -(\mathcal P_C-E)\sum_{D<D'} o_D o_{D'} ,
$$
其中顺序任取。首项由 (9) 和 $\sum m_D^2\le m_C^2$ 给 $\theta Z'$，次项至多 $C_L Y^2 b_C^2$，余项连同除法误差至多 $C_{L,K}b_C^4$。这就证明 (10)。

先选 $X$ 的门槛 $C_0+1$，再使 $Y$ 的门槛大于 $C_0$ 及 $2C_1(C_0+1)+2$，最后使偶项门槛大于 $C_0$ 及 $2C_L$ 乘 $Y$ 门槛的平方再加二。$K$ 取三个门槛的最大值。再选 $\eta$ 足够小，使 $C_{L,K}\eta$ 小于根本估计所需的固定余量。第一行沿每步选取最大子盒的链求和，全部误差至多 $C_{L,K}\eta$，其余两行直接反向归纳。由 (5) 出发，(8) 的全部分母在相应区域非零，且 (10) 的门槛保持。

对两类源作差，仍只在 $0\le t\le1$ 上取。以 $X',Y',Z''$ 表各子盒的差比值的最大值，$A'=X'+Y'+Z''$。相同的有限乘积展开，逐因子相减，并用
$$
        |R_C^{-1}-(R_C^*)^{-1}|\le 4 |R_C-R_C^*|
                                     \le C_{L,K} b_C^2 A'
$$
得到
$$
 \begin{aligned}
       \Delta X_C&\le X'+C_{L,K} b_C^2 A',\\
       \Delta Y_C&\le C_1 X'+\theta Y'+C_{L,K} b_C^2 A',\\
       \Delta Z_C^{\rm ev}&\le\theta Z''+C_{L,K}Y'+C_{L,K} b_C^2 A'.
 \end{aligned}                                                      \tag{11}
$$
各项的次数与 (10) 相同，只有偶部二次乘积改成一份有界奇因子乘一份奇差。先取固定小 $\lambda>0$，再取固定小 $\zeta>0$，定义
$$
       A_C=\max\{\Delta X_C,\lambda\Delta Y_C,\zeta\Delta Z_C^{\rm ev}\}.
$$
使 $\lambda C_1+\theta\le1$、$\theta+\zeta C_{L,K}/\lambda\le1$。于是
$$
                  A_C\le(1+C'_{L,K}b_C^2)\max_D A_D .
$$
沿链用 (7) 和末盒的 (6)，得到
$$
         \max_{C\text{ 在第 }j_0\text{ 层}}
                  \sup_{0\le t\le1} A_C=o(1).                       \tag{12}
$$
这里最大比值的第一项没有丢掉系数一，它来自线性奇项的磁荷可加。

## 固定粗层给出矛盾

仅在 $j_0$ 层的所有保留盒上取积，写
$$
       B_k(t)=
          \frac{M(\sum_D u_D(t))}
                       {\prod_{C\text{ 在第 }j_0\text{ 层}}M(u_C(t))}
            = E \prod_{C\text{ 在第 }j_0\text{ 层}}
                                      (1+e_C+i o_C),
$$
分子中 $D$ 遍历第 $k$ 层末盒。比较源写作 $B_k^*(t)$。粗层盒数与 $k$ 无关。由 (10) 和 (12)，
$$
       \sup_{|t|\le2}|B_k^*(t)|\le C_{j_0},\qquad
       \sup_{0\le t\le1}|B_k^*(t)-B_k(t)|\longrightarrow0 .
$$
$B_k^*$ 在该盘解析，因为粗层各比较源的配分均无零。$B_k(t)$ 则在实段上为正且非增。确实合窗始终在首根前，配分商的负对数只留下跨不同粗盒的非负虚角系数，各站剂量随 $t$ 非减，见[二点容量稿的最后一节][polar]。

比较源总原格质量为 $U\Lambda$，支在有界固定物理盒内。故 $F_{\rm lat}(\sum_D f_D)\ge c\Lambda$，由[三点范数反向](../limit.md#反向与比值)中的原格三次项下盖及单腿正分式。这里所有三点直径的核至少为 $c U^{-2}$，因为 $g_n(1)=1$ 且格选取有余量。事先选 $\Lambda$ 使 $c\Lambda>2$，再取 $j_0$ 满足 (7)。于是 $B_k^*$ 在 $(0,1/2)$ 必有零点。

取子列使 $B_k^*$ 在 $|t|<2$ 局部一致趋于解析函数 $B$，同时上述零点趋于 $t_*\in[0,1/2]$。由 $B(0)=1$ 知 $t_*>0$，$B(t_*)=0$。又 $B$ 在 $[0,1]$ 非负且非增，因此在 $[t_*,1]$ 恒零，矛盾。这证明 (1) 排除 (2)。特别没有把二点压强从末层一路相乘到根，允许那一乘积趋零。

## 选出分离树

若 (3) 失败，可在 $E$ 的某个固定盒内取一枚非零有限测度 $\nu$ 满足 $\nu(Q_r(x))\le C r^p$，其中
$$
     \limsup_{r\downarrow0}\frac{\log g(r)}{\log(1/r)}<p'<p
                                          <\dim_{\rm H}E .
$$
为说明这一标准选取，可在固定根内用二分盒的 $p$ 次边长为上盖。从第 $k$ 层向上取每盒上盖与各子盒上盖之和的较小者，空盒给零。根的剩余上盖不趋零，否则有覆盖该紧集的二分盒族，$p$ 次边长总和趋零，最大直径也趋零，与维数矛盾。按这些上盖从根向下分配固定正质量，在各含质量末盒与紧集的交点放点，取弱极限。每个与固定小球相交的同层可比边长盒只有固定多枚，故对开球传上盖，再取略大开球，即得所需的 $\nu$。若 $E$ 跨多个初始单位盒，取与其中某个闭盒的交，维数仍严格大于 $p$。

每一步在保留的父盒上用 $L^3$ 个半开子盒分割，端面给相应边盒，按每个坐标的编号模六分成至多 $6^3$ 类。保留原 $\nu$ 质量最大的一类，略去其空盒。以各保留儿子的原 $\nu$ 质量比例重新分配父盒的树质量。故第 $j$ 层有
$$
           m_C\le (6^3)^j\nu(C)\le C(6^3)^j\ell_j^p .
$$
同类儿子闭包相隔至少 $5\ell_j$，不同父盒的分离更大。取 $L$ 充分大还使 $6^3 L^{p'-p}<1$。因 $g(\ell_j)\le C\ell_j^{-p'}$，(2) 成立，矛盾。

(2) 允许按树直接指定质量，不要求与发散列的原质量或磁荷比例相同。这里没有证明临界维数的全部集合都含这样的树，也未得到 01 端[强分枝 (1)](../../20261211-c4-01-dilation-order/terminal/repulsion.md#尚需的上盖)的无条件形式。

[polar]: ../../20261211-c4-01-dilation-order/rank/polar.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
[limit]: ../../20261211-ising-c4-05/zero/limit.md
[leg]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
