# 面斜键的真实临界斜率和同格距场比较

## 结论

在原立方格上保留所有最近邻，另把每个单位正方形的两条斜键都放入。指数中的最近邻强度记为 $\beta$，斜键强度为 $t\ge0$。每站按无向边只计一次，有三条最近邻、六条斜键。沿射线 $t=\lambda\beta$ 取真实磁相变点 $\beta_*(\lambda)$，$\beta_*(0)=\beta_c$。下文 $\lambda\downarrow0$，写 $t_*=\lambda\beta_*(\lambda)$。采用[热协向量 (3)–(5)](thermal.md) 的原临界热量 $p_R=P(1,R)$、$\mathcal T_R=R^3p_R$、$L$ 及[磁源传递](probe.md)的记号。令
$$
                d=2L(\sigma_0\sigma_{e_1+e_2})>0 .
$$
在下述前件下，存在 $\zeta>0$ 使
$$
 \boxed{\ \beta_*(\lambda)=\beta_c-d t_*+O(t_*^{1+\zeta})\ } .      \tag{1}
$$
特别沿射线参数的右导数是 $-d\beta_c$。此系数只读最近邻原格的远端能量相关比。

更进一步，若 $\lambda\to0$、$R\to\infty$，且
$$
                       t_*^{1+\zeta}\mathcal T_R\to0,             \tag{2}
$$
则在两模型各自的真实临界零场无限体积自由态上，按**同一个**最近邻临界 $R^3g_R$ 单位归一的磁场有同格距同子列的场律和全部混合矩比较，含任意 Schwartz 窗及立方指标。特别按各自的指定非负非零磁窗方差一归一也成立。只要
$$
 (|\beta-\beta_c+d t|+(|\beta-\beta_c|+t)^{1+\zeta})\mathcal T_R\to0,
                                                                    \tag{3}
$$
同一比较也适用于无须精确知道相界的两参数模型。允许 $t\mathcal T_R\to\infty$。例如 $t=\mathcal T_R^{-u}$，$1/(1+\zeta)<u<1$，$\beta=\beta_c-dt$。

这是沿真实短程微扰消掉主热方向后的幂次扩窗。与[早期调模综述](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/model-tuning-and-rg-gain.zh.md)中的软自旋与长尾配对族所用的比较对象不同。未处理固定非零 $t$ 的极限，也不排除非热方向在更大尺度上漂移。全部结论为纸面候选，沿用自治分块、热协向量、磁源传递的前件，以及 t1 的[升温质量 (1)](../../20261212-ising-cft-independent/mass.md)与[降温磁化 (1)](../../20261212-ising-cft-independent/cold.md)。这些输入中凡用到三维最近邻特殊估计的地方，只在**没有斜键**的模型上使用。下面单独证明斜键临界点所需的粗估计。

## 1. 真实两参数初值与有限段跟踪

用[热锥稿 (1)、(6)](thermalcone.md)的记号，首层宽 $s_0$ 取固定合规大整数，首层报告核固定，$s_i=s_0b^i$，$T_i=\mathcal T_{s_i}$。沿原临界轨道 $Q_i$，由[热协向量 (3)、(10)、(12)–(13)](thermal.md)及其原格估计，有
$$
 \begin{aligned}
 c(s_j/s_i)^{y_-}\le T_j/T_i&\le C(s_j/s_i)^{y_+},\qquad
                           1<y_-\le y_+<2,\\
 \|A(i,j)\|&\le C T_j/T_i,\\
 \|A(i,j)|_{\ker\ell_i}\|&\le C (s_j/s_i)^{-\delta} T_j/T_i
                            \qquad(j\ge i).
 \end{aligned}                                                     \tag{4}
$$
缩小 $\delta>0$ 使 $2\delta<y_-$ 且 $\rho=y_--\delta>\beta_0$，$\beta_0$ 是磁幂上指数。取
$$
             0<\zeta<1,\qquad \delta> y_+\zeta/(1+\zeta).           \tag{5}
$$

写 $h=|\beta-\beta_c|+t$，$a=\beta-\beta_c+dt$，$W_i=\widetilde Q_i-Q_i$。固定微扰在首层所得
$$
 W_0=D(\beta-\beta_c,t)+O(h^2),\qquad
           \ell_0 D(\beta-\beta_c,t)
                   =\frac{3T_0}{l_{s_0}(v_*)}\,a .                \tag{6}
$$
这里 $D$ 是实线性映射，$\ell_0$ 是按 $v_*$ 规范的协向量。证明同热锥稿 (6)。把每条斜键分给其正向代表的起点胞，只碰该胞及其最大范数邻居，作用扰动范数 $O_{s_0}(h)$，指定整张报告后的复解析和真实模型实现照用。导数是每胞对作用的条件投影再取密度条件比。热投影不变性给每条近邻贡献一，六个面斜向各给 $L(\sigma_0\sigma_{e_1+e_2})$。这里用的是原格热首项对全立方群不变，由唯一的远端首项与最近邻规范化得到。六比三产生 $d$。

设
$$
                   E_i=T_i(|a|+h s_i^{-\delta}).
$$
若 $E_n$ 小于共同常数，则直到 $n$ 的所有层都真实存在且
$$
       \|W_i\|\le C E_i,\qquad E_i\le C E_n(s_i/s_n)^\rho.         \tag{7}
$$
确实将 (6) 的线性项沿 $v_*$ 及核分解，(4) 使线性演化至多 $C E_i$。余项给 $C T_i h^2\le C' E_i^2$，因 $T_i s_i^{-2\delta}\ge c$。递推的二次非线性用变常数和
$$
            \sum_{l<i} E_l^2/T_l\le C E_i^2/T_i
$$
控制，此式用 (4) 和 $2\delta<y_-$。预设 $\|W_l\|\le C_0 E_l$，误差总计 $C(1+C_0^2)E_i^2$。先增 $C_0$ 再减 $E_n$ 闭合归纳。在每一步用[热锥稿 (6) 后](thermalcone.md)的实邻域实现。故[磁源传递 (1)](probe.md)可取 $e=C E_n$，首层 $h$ 也由这个界支付。

若再比较一份纯最近邻模型 $\beta'=\beta_c+a$，记两份受扰轨道之差为 $\Delta_i$。它也满足
$$
             \|\Delta_i\|\le C T_i(h s_i^{-\delta}+h^2).          \tag{8}
$$
首层线性差在核内。对 $z_i=\|\Delta_i\|/T_i$ 得
$$
       z_i\le C(h s_i^{-\delta}+h^2)+C\sum_{l<i} E_l z_l .
$$
由 $\sum_{l<i}E_l s_l^{-\delta}\le C E_i s_i^{-\delta}$ 以及 $\sum_{l<i}E_l\le C E_i$，仍取小 $E_n$ 归纳即可。

若 (3) 成立，令 $R$ 在 $s_n$ 与 $s_{n+1}$ 之间。由 (4) 的原长度版本与 (5)，
$$
 T_n h s_n^{-\delta}\le (T_n h^{1+\zeta})^{1/(1+\zeta)}
                         T_n^{\zeta/(1+\zeta)}s_n^{-\delta}\to0.
$$
于是 $E_n\to0$，[磁源传递第 3 项](probe.md)给所需比较。换到 $R$ 只需在 $s_n$ 单位换窗，倍率在固定紧区间，原磁归一比上下有界。可抽倍率收敛的子列，用该稿 (2) 换窗并控制边带。场的分布收敛表述亦可由 Schwartz 半范数的一致二次上盖与核空间紧性得到。

## 2. 面斜键临界点的磁化率比较

用 [Duminil-Copin–Tassion 的尖锐性定理](https://arxiv.org/abs/1502.03050) 对每条固定射线的有限程平移不变铁磁 Ising 应用。临界以下指数衰减，临界以上自发磁化为正。临界自由态总磁化率无穷。后一事实也可从其有限集判据直接看出，若有限，则大盒的加权边界和小于一，因可用全格二点尾上盖，有限图连续性使判据到临界以上仍成立，矛盾。同样对固定 $\beta<\beta_c$ 大盒判据在加足够小的斜键时保持。由单调性 $\beta_*(\lambda)\le\beta_c$，故 $\beta_*(\lambda)\to\beta_c$。

以下一律 $0\le\lambda<1/8$。在真实临界点写 $G_*,q_*(l)=G_*(le_1),\chi^*_r=\sum_{|x|_\infty\le r}G_*(x)$。需要
$$
     q_*(|x|_1)\le G_*(x)\le q_*(|x|_\infty),\qquad
       c(L/r)\le \chi_L^*/\chi_r^*\le C(L/r)^2
                                   \quad(1\le r\le L).             \tag{9}
$$
不预设任何临界指数或二点等价振幅。

**镜面。** 对坐标站镜没有直接横跨边。对斜站镜 $x_i\pm x_j=k$，唯一可能直接横跨的边连接同一镜像对。对坐标键镜，隔镜的最近两层间横跨矩阵为 $\beta I+t A_{\mathbb Z^2}$，$A$ 为平面最近邻邻接矩阵，因 $4t\le\beta$ 为半正定。故三类镜面均有反射正性。具体地，先在对称有限盒或对称有限诱导域，固定镜上自旋，横跨双线性型的指数由半正定分解后展开成镜像平方和。正半空间上的函数可含镜站，取自由耗尽即可。

空间二点的反射比较另需符号。按 t1 [分隔稿 (2)](../../20261212-ising-cft-independent/surface.md)，半空间上令 $U_x=(\sigma_x-\sigma_{\vartheta x})/2$，$V_x=(\sigma_x+\sigma_{\vartheta x})/2$。固定每对的非零类型后，$U$ 符号的耦合为 $2(J_{xy}-J_{x,\vartheta y})$，$x\ne y$。站镜与斜镜的第二项为零，键镜中可能的非零第二项为 $t$，此时同侧两站是邻居，第一项为 $\beta$。故仍铁磁。镜上场只连 $V$，镜像对内边只读类型。由 $E U_xU_y\ge0$ 得同侧反射比较，逐坐标归零与斜向合并得到 (9) 的二点式，$q_*$ 非增。完全相同的论证适用于射线次临界。

**磁化率上比。** 按[临界磁路稿的 Fourier estimates](../../20261211-critical-magnetic-path/paper/scale.tex)，在射线上先取次临界，$F(k)=\widehat G(k)$ 为连续非负密度，$H(p)=F(p,0,0)$。沿任一轴对固定横动量，站镜和键镜使部分 Fourier 系数 $c_m$ 的两块 Hankel 矩阵 $(c_{i+j}),(c_{i+j+1})$ 半正定，$i,j\ge0$。这是对横面截断 Fourier 波包取每面积极限。由指数衰减和该稿的多项式乘法论证，$c_m$ 是 $[0,1)$ 上正测度的矩。对称求和给 $\omega(p)=2(1-\cos p)$ 的 Stieltjes 函数，特别 $F$ 逐绝对坐标非增，$\omega(p)H(p)$ 在 $[0,\pi]$ 非减。

斜向取 $c_m=\sum_{n,z}e^{-i(un+vz)}G(n+m,n-m,z)$。所需两镜为 $x_1-x_2=0,-1$，前面的横跨配对正性代替原证明的条件独立。所得 $\sum_m e^{-iwm}c_m$ 在 $0\le |w|\le\pi$ 随 $|w|$ 非增。取 $u=p+q$，比较 $w=p-q$ 与 $w=p+q$，用偶子格求和，对小 $p,q\ge0$ 得
$$
 F(p,q,v)+F(p+\pi,q+\pi,v)\ge F(p+q,0,v).
$$
左侧第二项按坐标单调至多第一项。重复一次，得到小频率上
$H(|k|_1)/4\le F(k)\le H(|k|_\infty)$，这里无需另引推广的红外界。

于是 $\chi_r\asymp H(1/r)$。确实实空间高斯加权和 $\sum_xG(x)e^{-|x|^2/r^2}$ 可比于 $\chi_r$，外部用 $r^3q(r)\le C\chi_r$。在动量空间是宽 $1/r$ 的周期高斯平均。上界用 $F(k)\le H(|k|_\infty)$ 和 $H(u)/H(1/r)\le C[1+(ru)^{-2}]$，三维可积。下界只积 $|k|_1\le c/r$。故 $\chi_L/\chi_r\le C(L/r)^2$，自由相关沿射线递增至临界，由有限盒逼近即得同一上比。

**磁化率下比。** 边的最大范数长度仍是一，故立方边界仍分隔内外。t1 [分隔稿 (3)–(5)](../../20261212-ising-cft-independent/surface.md)的有限图变分式只要铁磁性，其余只用 (9) 已证二点式。写 $H_s^*=1+\sum_{l\le s,\ l\ {\rm dyadic}}l^2q_*(l)$，在二幂 $s$ 有 $s^2 q_*(s)\ge c H_s^*$，否则该稿 (1) 给每隔 $s$ 格的固定比例收缩，导致总磁化率有限。按壳求和给 $\chi_r^*\le C r H_s^*$，其中 $s$ 是不超过 $r$ 的最大二幂。取 $S$ 是不超过 $L$ 的最大二幂，球 $|x|_1\le S$ 给 $\chi_L^*\ge c S^3 q_*(S)\ge c L H_s^*$。这完成 (9)。

## 3. 临界压力不可能与任何纯热出窗压力只差二次

设真实斜键临界模型满足 (7) 至 $R=s_n$，$E_n$ 充分小。由[磁源传递 (2)、(4)](probe.md)知 $\chi^*_R\asymp R^3 g_R^2$，对 $l\le R$ 有 $\chi_l^*\le C l^3g_l^2$。因此对 $0<\tau\le c$、任意整数 $N\ge1$，
$$
 \frac{1}{(4N)^3}\log(1+c\tau^2 N^4)
            \ \le\ \Pi_{*,R}(\tau)\ \le\ C\tau^{6/5}.              \tag{10}
$$
左式按边长 $4NR$ 平铺，用 FKG 和 (9) 下比。右式只需 t13s [有场反泡稿 (2)–(5)](../../20261211-tangent-uniqueness/field/positive-field.md)的有限图不等式及 (9)，具体如下。记 $B_l=\sum_{|x|_\infty\le l}G_*(x)^2$，由 (9) 得 $G_*(x)\le C\chi^*_l/l^3$ 在 $|x|_\infty\ge l$ 成立。对 $l\le R$，二幂壳平方和用 $4\beta_0<3$ 可加，得 $B_R\le CR^3g_R^4$。对 $L\ge R$，再用 (9) 上比得
$$
      B_L\le C R^3g_R^4(L/R),\qquad \chi_L^*/L^3\le Cg_R^2 R/L .
$$
在有限盒指示 $f$ 上加场 $u f$，记每个支撑站平均磁化 $m_f(u)$，$\chi_f=m'_f$。反泡稿 (5) 是任意铁磁有限图 (2) 后在自由耗尽中用二点上界的结果，故此处
$$
    m_f(u)\ge c u^3\chi_f^4/(B_L+(\chi_L^*/L^3)\chi_f).
$$
取 $L/R$ 可比于 $\max(1,\sqrt{\chi_f/(R^3g_R^2)})$。记 $\mu(\tau)=m_f(\tau/M_R)/g_R$，有
$\mu'\le C(\mu^{1/4}\tau^{-3/4}+\mu^{2/7}\tau^{-6/7})$。用终点值上盖右端磁化再积分，得 $\mu\le C(\tau^{1/3}+\tau^{1/5})$。对盒磁源积分并取热力学极限即给 (10)，不需预设该斜键模型临界态唯一性。

现在若 (1) 失败，可取趋零参数使 $|a|\ge h^{1+\zeta}$，这里 $a,h$ 在真实临界点取值。确实 $h\le |a|+(1+d)t_*$，若最后有 $|a|<h^{1+\zeta}$ 则 $h=O(t_*)$ 且 (1) 成立。抽取固定符号。令 $n$ 为首次 $T_n|a|\ge u_0$，$u_0$ 为充分小的固定正数。由 (4)，$R=s_n\to\infty$，$u_0\le T_n|a|\le C u_0$。由 (5) 得
$$
 \frac{h R^{-\delta}}{|a|}
 \le |a|^{-\zeta/(1+\zeta)}R^{-\delta}
 \le C_{u_0} R^{y_+\zeta/(1+\zeta)-\delta}\to0,\qquad
                   h^2/|a|\to0 .
$$
于是 (7) 成立且 (8) 在末端及任一固定过去层趋零。由[磁源传递 (3)](probe.md)，真实斜键临界模型与纯最近邻 $\beta_c+a$ 的归一压力之差上极限至多 $C\tau^2$。

若 $a<0$，纯最近邻侧总磁化率由 t1 升温质量 (1) 至多 $C_{u_0} R^3 g_R^2$，故由 GHS 归一压力至多 $C_{u_0}\tau^2$。这迫使 (10) 左侧也至多 $C'_{u_0}\tau^2$。固定任意 $N$ 先取格极限，再除 $\tau^2$ 送 $\tau\downarrow0$，得 $cN\le C'_{u_0}$，矛盾。

若 $a>0$，t1 降温磁化 (1) 给正相自发磁化至少 $c_{u_0}g_R$。压力凸性给纯最近邻归一压力至少 $c_{u_0}\tau$，可直接在正边界有限盒用 Jensen 再送盒趋全格。由 (10) 上界将有 $c_{u_0}\tau\le C\tau^{6/5}+C\tau^2$，仍矛盾。故 (1) 成立，代入 (3) 即得 (2)。

## 留下的问题

实测相界斜率由原临界偶相关比决定，调掉后仍能允许超过纯热窗一个幂的作用改变量而保留全部原磁场极限。这里实际消失的是初始扰动中的主膨胀项。余下 $T_i s_i^{-\delta}$ 依然可能无界，甚至无法从这个上盖排除低于热膨胀率的正指数。要靠同一机制取固定非零的调临界微扰，须另给非热方向的绝对控制。面斜键只是对此方向的一次物理实现，不能从 (2) 推出固定倍率间的原临界场律相等。


## 加上任意固定大小的真实温度窗

再用[磁源传递 (9)](probe.md)可在 (2) 的模型族上保留整段温度窗。取
$$
 J_R=(\beta_*(\lambda)+u_R/\mathcal T_R,\ 
                      t_*+\lambda u_R/\mathcal T_R),\qquad
                 |u_R|\le A<\infty ,
$$
两个分量依次表示最近邻和斜键。比较纯最近邻
$J_R^0=(\beta_c+u_R/\mathcal T_R,0)$。则对任意 $B<\infty$，
$$
       \sup_{|\tau|\le B}|\Pi_{J_R,R}(\tau)-\Pi_{J_R^0,R}(\tau)|
                                      \longrightarrow0 .          \tag{11}
$$
且 $u_R\le0$ 时，这两个近临界模型在同一格距有全部磁场律及混合矩比较。$u_R$ 不必收敛，也不要求先有 C。正号侧 (11) 只比较热力学压力。

确实由 (1)–(2) 有 $a=u_R/\mathcal T_R+o(1/\mathcal T_R)$，且 $h^{1+\zeta}\mathcal T_R\to0$。先在 $s_n\asymp R/K$ 截断，$K$ 为依赖 $A$ 的充分大常数，譬如取最大 $s_n\le R/K$。这里 $R$ 可先取整数。由 (4) 的全长度输入 $T_n/\mathcal T_R\le C K^{-y_-}$，故 (7) 与磁源传递 (1) 成立。因 (5)，在 (8) 中有
$$
       T_n(h s_n^{-\delta}+h^2)\longrightarrow0 .
$$
把纯最近邻参考值从 $\beta_c+a$ 换为 $\beta_c+u_R/\mathcal T_R$ 时，(8) 右边只多 $C T_i|a-u_R/\mathcal T_R|$。这是同一递推对有初始差的两份纯热轨道逐步比较，使用 $\sum_{l<i}E_l\le C E_i$，可将 $E_i$ 加上 $T_i |u_R|/\mathcal T_R$。各固定过去层差仍趋零。用磁源传递 (9) 及其升温场律结论，按有界倍率换窗及换压力单位，即得 (11) 和所述场比较。

因此沿任一已知非零升温剂量下的原模型格极限，面斜键的实际调温模型在该格列上有相同的近临界极限。剂量正负两侧的压力部分都无需对非零温度偏差的字母条件比预设 Gibbs 态唯一性。
