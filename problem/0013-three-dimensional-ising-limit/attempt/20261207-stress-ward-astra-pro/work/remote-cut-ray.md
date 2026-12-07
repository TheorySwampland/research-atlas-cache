# 单位切面远区的真实通量与两种取向

沿用[单位切面与原磁窗](flat-flux-calibration.md)。在原切面上，$x=(j,p)$ 是下面一层的两个切向坐标，$j$ 沿平移方向 $q$，$p$ 沿 $e_2$，原点取下窗中心的投影。写 $a_j=\sigma_{x^-},\ c_j=\sigma_{x^+}$（暂略 $p$），$P_j=a_jc_{j+1}-a_{j+1}c_j$。对切面子集 $U$ 定义
$$
 N(U)=\gamma R\sum_{x\in U}\langle P_x F_fF_g\rangle,qquad
 W(U)=N^{\rm pair}(U),\qquad \gamma=\sinh(2\beta_c)/4 .
$$
$B_\pm=\theta_\beta A_\pm-M_\pm$ 是[切口原有的两笔非负亏量](cut-connected-response.md)，$M_\pm$ 为真实两臂联合权，$A_\pm$ 为边缘权之积。取原约定 $W=A_+-A_-,\ N=M_+-M_-$，于是 $B_+-B_-=\theta_\beta W-N$。下面估计同一批实际面元上的这两个读数。记 $\epsilon(u)$ 为两枚相邻根至距根至少 $u$ 的外端的双流避让概率上确界，[采用原仓的近根结论](fixed-root-cancellation.md)时 $\epsilon(u)\downarrow0$。

## 每行直接收回键能

令 $Y=\sigma_y\sigma_z$，两磁端取自原窗。先在同一行只保留 $a\le j\le b$。有逐配置恒等式
$$
 \sum_{j=a}^b P_j
  =\sum_{j=a}^b(a_{j-1}-a_{j+1})c_j
           +a_bc_{b+1}-a_{a-1}c_a .                                \tag{1}
$$
两个斜键在真空有相同均值，以下全用协方差。设 $s\ge C_0R$，$C_0$ 充分大，$a\ge s$，或 $b\le-s$。若 $|p|\le s$，则
$$
 \left|\sum_{j=a}^b\langle P_jY\rangle\right|
      \le C\epsilon(\lfloor c s\rfloor) (\chi_s/s^3)^2 .             \tag{2}
$$
对第一项，在过 $j$ 的 $q$ 格点镜上，两外端均在同一侧。[固定面的单键 GKS 比较](cut-avoidance-bound.md)以 $t^{-1}|\operatorname{Cov}(E_{j-1}-E_j,Y)|$ 上盖每个矩的绝对值，$E_j=a_ja_{j+1}$，$t=\tanh\beta_c$。这些轴键差同号，沿整个射线望远镜，只花起始轴键的协方差。每一个斜端键都是固定有界程偶算符，[局部比较 (3)](fixed-root-cancellation.md)以有界多个最近邻键能协方差的和上盖其绝对值。在涉及的起点或端点，两条跨磁腿都至少长 $cs$，MMS 与滑动红外给单腿 $C\chi_s/s^3$，switching 再给 $\epsilon(\lfloor cs\rfloor)$。这就证明 (2)，允许射线的另一端趋无穷。在固定 $R$ 下，远端有界程插入的协方差趋零。

对 $|p|\ge C_0 R$ 还可以取整行，(2) 的右端改以 $s=|p|$ 计算，先按磁窗求和：
$$
 \left|\gamma R\sum_{j\in\mathbb Z}\langle P_jF_fF_g\rangle\right|
 \le \frac{CR^4}{\chi_R}\epsilon(\lfloor c|p|\rfloor)
                   (\chi_{|p|}/|p|^3)^2 .                            \tag{3}
$$
两条同侧射线各收回一枚起始键；在两个端点之间，对每个 $j$ 先将上窗磁端关于该镜面反射到另一侧，以上盖两种奇腿放置的绝对值。两磁端的纵坐标原来都为 $O(R)$，所以反射后的磁端仍在固定扩大的窗盒内。一对新的磁端可用一条正半射线望远镜，反射换元后的权以窗上界截断。所有起始键离两端的第二坐标距离仍至少 $|p|-CR$。[整行换端与正核补全](cut-avoidance-bound.md) 对原窗和扩大窗，$R A_R^{-2}$ 乘磁端对数均为 $O(R^4/\chi_R)$。此处近根半径可随 $|p|$ 增长，因为距离来自第二坐标。

## 整个远区的带符号上界

取 $L\gg R$，记 $V_L=\{|x|_\infty\ge .69 L\}$。两条纵射线用 (2)，$|p|\ge .69L$ 的整行用 (3)。按二倍壳求和，$\chi_l/l^2\le C\chi_L/L^2$ 对 $l\ge L$ 成立，故
$$
 |N(V_L)|\le C\epsilon(\lfloor c L\rfloor)
          \frac{R^4\chi_L^2}{\chi_R L^5} .                            \tag{4}
$$
同样的总界适用于 $[.70L,.75L]\times[-\eta L,\eta L]$，也适用于将这块矩形在正 $q$ 向补到无穷的条带。切面耗尽先取每行，再取横宽，固定 $R$ 时[原面元的可和两臂上界](translation-current-estimate.md)允许这种次序。若只保留 $|p|\le w\le\eta L$、$j\ge .70L$，右侧还须乘 $(2w+1)/L$。这一行估计利用了原通量中的相邻两种对角线。

在一列非零接触的 $R$ 和有轴向落差的二进 $L$ 上可以同时做到
$$
 L/R\longrightarrow\infty,\qquad L\le R^{1+1/28},\qquad
           (L/R)\epsilon(\lfloor c L\rfloor)\longrightarrow0.         \tag{5}
$$
[两尺度选取](translation-current-estimate.md)证明满足 $G(ke_1)-G(2ke_1)\ge c_1\chi_k/k^3$ 的好二进尺度的下标集合有正下密度。取 $d\to\infty$，将下标分成长度 $B=\lceil C d\rceil$ 的块，$C$ 足够大，则任意远处仍有一块含至少 $d+1$ 个好下标。取块内首末 $i,j$，间隔在 $[d,B]$。选块足够远可使 $2^B\epsilon(\lfloor c(2^i+2)\rfloor)\le1/d$ 且 $2^B\le (2^i+2)^{1/28}$。置 $R=2^i+2,L=2^j$ 即可；这些 $R$ 的原窗接触有同一个正下界。

写 $b_{R,L}=R^5\chi_L^2/(\chi_R L^6)$。由[逐面元磁腿落差与远尾 (1)–(6)](translation-current-estimate.md)，在 (5) 的尺度，
$$
 B_+(V_L),B_-(V_L)\asymp b_{R,L}\gtrsim R^{1/6},\qquad
 |W(V_L)|\le CR^2\chi_R/L^4=o(1).
$$
下界只需 $V_L$ 内上述固定比例矩形，上界在整个无穷外区求和。由 (4) 得到
$$
 \frac{B_+(V_L)}{B_-(V_L)}\longrightarrow1,\qquad
 |N(V_L)|=o(b_{R,L}).                                                  \tag{6}
$$
这个比值比较的是原两份真实联合权所定义的亏量。整片 $V_L$ 的绝对 $o(1)$ 仍需要比 (4) 更强的估计。

## 绝对误差可消去的一片无穷条带

在同一列尺度，令 $U_w=\{j\ge .70 L,\ |p|\le w\}$，$v_{R,L}=b_{R,L}/L$。上一节的每行上界和好尺度矩形的逐面元下界给出
$$
 B_\pm(U_w)\asymp (2w+1)v_{R,L},\qquad
 |N(U_w)|\le C(2w+1)v_{R,L}\,(L/R)\epsilon(\lfloor c L\rfloor),
 \quad 0\le w\le\eta L .                                             \tag{7}
$$
对第一式的上界，每行将[远尾两条磁腿 (4)](translation-current-estimate.md)的乘积上界从 $j=.70L$ 积到无穷；滑动红外给 $C v_{R,L}$。下界按行只留 $j\in[.70L,.75L]$。另外 $v_{R,L}\le C R\chi_R/L^3=o(1)$。选 $h_R\to\infty$ 足够慢，使 $h_R=o(b_{R,L})$ 且 $h_R(L/R)\epsilon(\lfloor cL\rfloor)\to0$。取 $w=\lceil h_R/v_{R,L}\rceil$。于是 $w\to\infty,\ w/L\to0$，两笔 $B_\pm(U_w)$ 都为 $\Theta(h_R)$，而
$$
 N(U_w)=o(1),\qquad W(U_w)=o(1),\qquad B_+(U_w)-B_-(U_w)=o(1).        \tag{8}
$$
第二式可直接用对任意远区子集的已知配对界。因而在精确等式 $\mathcal D_R=\mathcal C_R-rN(\Gamma)$ 中，可删去 $U_w$ 内真实通量至绝对 $o(1)$。原半空间四、六次合计的余项仍须由其余面元满足 $rN(\Gamma\setminus U_w)=\mathcal C_R+o(1)$ 来确定。
