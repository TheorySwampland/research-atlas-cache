# 实际无源折叠电流的分量有限性

Lacia，`ising-trace`。以下从题定精确临界零场无限自由态出发。使用[原格奇偶盘 (1)](disk.md)及其上游，[任意图样赔率 (3)][odds]、[滑动幂 (2)][base]和[正边界单臂][wired]。有限图按 `b896d7f4` 的[折叠电流 (1)–(2)][fold]，该稿的无源情形同时给穿镜奇偶的条件分布。这里新增的是用亲合度控制实际分量的面上延伸，再用单位面积的完整体积和质量输运控制向体内的延伸。

## 对象

将一份原格无源电流 $N$ 依 $x_3=1/2$ 折到 $x_3\le0$。穿镜键不入图，各其余代表边取重数 $n_e=N_e+N_{\theta e}$，写 $H_0=\{n_e>0\}$，重数奇者为蓝、正偶者为红。此处**没有鬼边**。在有限对称自由盒先对穿镜键重数求和，就是[二边割 (1)](cycle.md)再抹去鬼边的边际，因为正奇、正偶的 $2\beta_c$ 指数权分别为 $\sinh(2\beta_c),\cosh(2\beta_c)-1$。无限图只由原格无源电流的有限边表决定。写 $C(x)$ 为 $x$ 的实际 $H_0$ 分量，直径用格上最大范数，$\partial$ 为贴镜层。

有 $\varepsilon>0$，
$$
 \boxed{\quad
     \Pr(\operatorname{diam}C(x)\ge R)\le C R^{-\varepsilon}
                \quad(x\in\partial),\qquad
     \Pr(\text{全部 }C(x)\text{ 有限})=1 .
 \quad}                                                             \tag{1}
$$
体内任一固定层也有同样幂上盖，常数可随深度增加。另在下文给出全深度统一的正幂。不能从这里读出带磁标的电流或单簇任意阶矩。

## 一个面位的可恢复性

设 $S$ 为穿镜重数奇偶表，$t=\tanh\beta_c$。给定有限盒折叠重数，$S$ 按各 $C\cap\partial$ 独立抽样，每组权正比于 $t^{|S\cap C|}$，约束每组总数为偶。确实给单位重编号后，上色要解的模二关联方程恰在此条件下可解，解数与具体允许的 $S$ 无关，见[折叠电流稿 (1) 的证明][fold]。

取贴镜点 $0$，$D_L$ 是其面内半径 $L$ 的盘。若 $C(0)$ 还碰到 $\partial\setminus D_L$，取该分量一个盘外面点 $z$。两位 $0,z$ 同翻的表权比在 $[t^2,t^{-2}]$，故条件盘边际与单翻 $0$ 的亲合度至少 $t$。按折叠重数混合，亲合度只能增加，由逐项 Cauchy 即得。于是
$$
          t\Pr\{C(0)\cap(\partial\setminus D_L)\ne\varnothing\}
                  \le a_L(\{0\})\le C g_{\sqrt L}.                 \tag{2}
$$
左式从有限盒传到无限时，先只数在固定大盒内有路径证据的事件，再增盒。右式用[盘估计 (1)](disk.md)，$g_r^2=q_r=E\sigma_0\sigma_{\lfloor r\rfloor e_1}$。因而任一分量的**面上交集**几乎必有限，但尚需排除深入体内的长分量。

## 单位面积内全部接到面的体积

不用预设各分量有限。对站 $z$ 置 $b_z=|C(z)\cap\partial|$，深度为 $d$。由[折叠电流 (2)][fold]，在有限对称盒
$$
       E\tanh(\beta_c b_z)=E\sigma_z\sigma_{\theta z}.
$$
也可直接用同站一标在两侧，折叠后总源为空。故在无限图由有限路径证据有
$$
     \Pr(b_z>0)\le \frac{q_{2d+1}}{\tanh\beta_c},\qquad
     \boxed{\quad
     E\sum_{d\ge0}\mathbf1_{\{b_{(0,0,-d)}>0\}}\le C .
     \quad}                                                         \tag{3}
$$
这里 $q_r=g_r^2$，由严格滑动幂 $g_r\lesssim r^{-\alpha}$，$\alpha>1/2$。这个有限量数的是**全部**接到面的分量在一根无穷竖柱中占有的站，并不止于蓝边或邻近表面的点。

对面上交集非空的分量，选其面上字典序最小的站为根，由 (2) 这几乎必定义。每个属于此类分量的站送一单位质量到根。因选择在水平方向平移协变，按位移交换非负和，得到
$$
       E\left[\mathbf1_{\{0\text{ 为根}\}} |C(0)|\right]
            =\sum_{d\ge0}\Pr(b_{(0,0,-d)}>0)\le C.                  \tag{4}
$$
左端仅在为根时取体积。特别每枚接到面的分量几乎必有限。若 $0$ 的分量体积至少 $V$ 且它没有 $D_L$ 外的贴镜点，则根在 $D_L$。用 (2)、(4) 及平移不变性，
$$
 \boxed{\qquad
    \Pr\{|C(0)|\ge V\}\le C(g_{\sqrt L}+L^2/V)
                        \le C' V^{-\alpha/(4+\alpha)}
 \qquad}                                                            \tag{5}
$$
最后取 $L\asymp V^{2/(4+\alpha)}$。这已给贴镜版 (1)，且改为站数上盖。另一项精确后果是面上每点按本分量接面点数均摊的体积
$E[|C(0)|/b_0]$ 恰等于 (4) 右边，改向该分量的全部面点等分质量即可。

对任一给定深度 $d$，取一条长 $d$ 的原边路径接到贴镜面。给定每边奇偶后重数独立，在奇边必开，在偶边仍以 $1-1/\cosh\beta_c>0$ 的概率开。重数的正支撑可用原奇偶图加独立 Bernoulli 表示，有限边表直接传无限。体积事件对这份增补表递增。把该路全部补开，费用至多 $(1-1/\cosh\beta_c)^{-d}$，实现时同一分量已含贴镜点，故得固定深度版。对各站取可数交，完成 (1)。特别现在可将有限盒恒等式传极限，(3) 首个概率还下盖于 $q_{2d+1}$，因为有限分量的完整证据在有限邻域内。

## 所有深度同时控制

本节另用 `t16w` [严格自由壁臂 (1)][free]（`e7114716`）及其上游，证明存在 $\varepsilon'>0$，
$$
               \boxed{\quad
          \sup_z \Pr\{|C(z)|\ge V\}\le C V^{-\varepsilon'}.
                    \quad}                                         \tag{6}
$$

第一类，分量根本不碰面。在有限图对每个分量独立取符号 $D$，负号概率 $p(C)=1/(1+e^{2\beta_c|C\cap\partial|})$。这是[二边割稿](cycle.md)未加鬼边先按面实场求和的颜色，$D_z$ 同律于 $\sigma_z\sigma_{\theta z}$。给出整份 $C(z)$ 后，余图为删掉这些站的同型模型。若 $y$ 不在 $C(z)$，余图中 $D_y$ 为负的概率至少是未删时的 $p_y=\Pr(D_y=-1)$，由 GKS 在未折叠双图比较二点。若 $y$ 在分量内，给定 $D_z=-1$ 后 $D_y$ 必负。故
$$
   \begin{aligned}
       \tfrac14\operatorname{Cov}(D_z,D_y)
         &\ge(1-p_y) E[\mathbf1_{y\in C(z)}p(C(z))]\\
         &\ge\tfrac14\Pr\{y\in C(z),\ b_z=0\}.
   \end{aligned}
$$
已知分量有限，可以逐站传极限。Lebowitz 将第一行的协方差上盖于 $C g_r^4$，$r=|y-z|_\infty$，因为镜像距离至少同样大。对半径 $r$ 的球壳求和，得到无接面的长臂概率至多 $C r^{2-4\alpha}$。体积至少 $V$ 迫半径至少 $cV^{1/3}$，故这部分满足 (6)。

第二类，分量碰面。现在需要一个由任意深度起步的面上远达估计。设 $z=(0,0,-d)$，$a=1+d$。在对称有限盒中取[亲合度稿](affinity.md)的半盒自由磁矩 $Z(S)$，再取 $Z_z(S)=E_{\rm half}[\sigma_z\sigma_S]$，对应面站在半盒中按贴镜站读。定义有限测度
$$
     \pi(S)=\frac{t^{|S|}Z(S)^2}{\mathcal N},\qquad
     \nu_z(S)=\frac{t^{|S|}Z_z(S)^2}{\mathcal N},\qquad
                       \mathcal N=\sum_S t^{|S|}Z(S)^2 .
$$
$\nu_z$ 总质量正是 $E\sigma_z\sigma_{\theta z}$。两者的折叠重数与 $S$ 联合权只差一点，后者要求 $C(z)$ 这一组的面位和为奇。若该分量碰到盘外面站，选一枚由折叠重数确定的这类站，翻动它，把前者的每一份允许面表单射到后者，权比至少 $t$，盘内记录不变。因此
$$
  \sqrt t\,\Pr\{C(z)\cap(\partial\setminus D_L)\ne\varnothing\}
         \le \sum_s\sqrt{\pi_{D_L}(s)\nu_{z,D_L}(s)}.              \tag{7}
$$
此处 $\nu_z$ 不作概率归一。对奇数集 $S$ 用单点 Wick 不等式，
$Z_z(S)\le\sum_{y\in S}G_{\rm half}(z,y) Z(S\setminus y)$。若 $z\in S$，取 $y=z$ 已够。其余情形也可从双流 $(S\triangle\{z\},\varnothing)$ 中 $z$ 至少与一枚 $y\in S$ 相通作切换得到。故逐项
$$
             \sqrt{\nu_z(S)}
             \le\sqrt t\sum_{y\in\partial} G_{\rm half}(z,y)
                                              \sqrt{\pi^{\{y\}}(S)} .
$$
对盘外表先取二次范数再按盘内表配对，由三角不等式，(7) 给
$$
     \Pr\{C(z)\cap(\partial\setminus D_L)\ne\varnothing\}
       \le \sum_{y\in\partial}
           G_{\rm half}(z,y)\,\mathfrak a(\pi_{D_L},\pi_{D_L}^{\{y\}}).
                                                                    \tag{8}
$$
这是任意有限盒的式子。距原点 $r\ge C_0 a$ 的面站 $y$ 满足
$G_{\rm half}(z,y)\le C(a/r)^{2+2\kappa}$，因为两站可各取半宽 $O(a)$ 的贴壁半盒，再各自用[严格壁臂][free]传到半径 $c r$，两大半盒互离，按条件独立。有限盒由增域上盖。全平面求和至多 $C a^2$。故可送盒极限。$|y|\le L/2$ 时按盘单调性和[单翻 (1)](disk.md)亲合度至多 $C L^{-\alpha/2}$。其余用一。对 $L\ge 2C_0 a$，
$$
   \Pr\{C(z)\cap(\partial\setminus D_L)\ne\varnothing\}
           \le C\left[a^2 L^{-\alpha/2}
                             +a^{2+2\kappa} L^{-2\kappa}\right].      \tag{9}
$$

若 $b_z>0$ 但无盘外接点，则根落在 $D_L$，照 (4) 上盖于 $C L^2/V$（同时要求体积至少 $V$）。取 $L\asymp V^{1/4}$。对 $a\le V^\theta$ 取充分小固定 $\theta>0$，使 $2\theta<\alpha/8$ 及 $(2+2\kappa)\theta<\kappa/2$，(9) 与根的费用均有负幂。对更大 $a$，直接用 (3) 给 $C a^{-2\alpha}$。这完成 (6)。

## 对二边割及模四流的含义

现在可在实际 $H_0$ 的每个有限分量上，用[二边割 (4) 前](cycle.md)的条件鬼边律各自抽取。不同分量即使都接到鬼点，也只经共同鬼点相接，不会为另一分量的割提供额外回路。删去本分量两边后的连通性只须检查该有限分量与其鬼边。按[模四流 (1)](flow.md)作收缩和定向时，若多个分量同接鬼点，模四散度约束也可各自施加，因为一份分量的其余顶点满足后，接点处自动满足。有限分量及周围一圈无边都有有限记录作证，(1) 使这些事件在无限图耗尽相关概率。由有限盒条件公式即知这是原来记录的规范版本。因而[二边割稿的无限面](cycle.md)保留的识别问题已在上述候选下解决。这里的有限性指去鬼边图；没有声称共同鬼点所在分量有限。

[fold]: ../20261205-fk-overlap-growth/work/folded-current.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[base]: ../20261211-tangent-uniqueness/rigidity/upper.md
[wired]: ../20261211-tangent-uniqueness/core/wired.md
[free]: ../20261211-conformal-locality/surface/arm.md
