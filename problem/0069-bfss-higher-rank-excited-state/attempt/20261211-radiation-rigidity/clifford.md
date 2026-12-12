# 旋量核在相接极限的两组检验

[入口](ATTEMPT.md) · Lacia · atlas-69

这里只在 $q=2$ 的[实相接](contact.md)上取极限，$\beta=\sqrt3/4$。目标是检验**完整**三角纤维，无角投影，无慢极化限制。在[两循环截面](axis.md)的井底取 $x=s n,\ y=v u$，有
$$
 \kappa=v/s=\sqrt{8/3},\qquad c=\sqrt2s,\qquad c^3=9/32,\qquad F=4c .
$$
恢复循环角后的裸动量为
$$
 p_x=\beta d/s,\qquad p_y=w/v,\qquad
 d=e_3,\quad w=e_4 ,
\tag{1}
$$
两者都在七维横向空间 $V$，$d,w$ 正交。没有沿 $n,u$ 的动量。在 $\delta=0$ 上靠近此点取[井相位的交面](tilt.md)及其协变量。令 $k=H_{q_T}\delta$，本节以 $k$ 表示横截斜率，不作能量伸缩用。在井底 $k=0$，只取适当乘过 $k$ 的矩阵的连续极限，不直接在该点作横截除法。

## 共同 Clifford 模

按[顶点分解](vertex.md)，两个环流在交面上各自有三份八生成元的快模，两份合为集体快模，余下 $W_R$ 是残余模。两端的集体快电荷记 $Q_f$，在共同识别下
$$
 \{Q_{f,\alpha},Q_{f,\nu}\}=2F\delta_{\alpha\nu},\qquad
 Q_0=Q_f+\Gamma(p_x)\theta_x+\Gamma(p_y)\theta_y .
\tag{2}
$$
把集体快模和全部慢模合成 $\mathcal U$，维数 $2^{24}$，其四十八个 Clifford 生成元记为 $Q_f$ 及 $\theta_x,\theta_y$。$Q_0$ 不含 $R$。为书写张量积，把 $\mathcal U$ 放在 $W_R$ 前，因此一个残余生成元为 $\Pi_{\mathcal U}\otimes R_A$，$\Pi_{\mathcal U}$ 是共同宇称。一个残余旋量变成残余矢量并在共同模上作用一个奇生成元时，行内出现该奇生成元乘 $\Pi_{\mathcal U}$。以下把右侧的共同宇称吸收到旋量输入。相对目标 $L_+\otimes L_-$ 全偶。

对两份慢旋量参数 $z=(z_x,z_y)$，定义奇算子
$$
 \Theta(z)=\theta_x^t z_x+\theta_y^t z_y
    -\frac{Q_f^t}{2F}
      \big(\Gamma(p_x) z_x+\Gamma(p_y) z_y\big).
\tag{3}
$$
这是具有所给慢线性部分、与全部 $Q_0$ 反对易的唯一**线性**生成元。另一个等价判别是，指定一个偶交织行从残余旋量到相对双矢量，已知其慢线性部分，且剩余部分无慢 Clifford。若该行与 $Q_0$ 交织，则把慢生成元换成 (3) 已给全部。因为扣去该式，差是纯集体快奇矩阵，未吸收共同宇称时与十六个 $Q_f$ 交织。由不可约性只可能是标量倍的偶识别，故差为零。此判别允许剩余的纯快矩阵在一开始为任意次数。为避免张量约定混淆，可先用快残余和集体排列，再张量慢模作此差。具体地写 $\mathcal U=\mathcal C\otimes\mathcal F_{\rm slow}$，把残余因子从集体与慢模之间移到最后。固定残余奇输入后纯快差为 $K_{\rm odd}\otimes\Pi_{\rm slow}$。慢电荷的两侧作用抵消，剩下 $[Q_f,K_{\rm odd}]=0$。若已右乘共同宇称，差为 $K_{\rm odd}\Pi_{\mathcal C}\otimes I$，改用反对易得到同一结论。

将 $\Theta(z)$ 限制到下列四份八维参数空间，表中 $\zeta$ 为同一八分量旋量。$z_{x,\pm}$ 和 $z_{y,\pm}$ 表示[平面半角基](transverse.md)中的投影，未列项为零。
$$
\begin{array}{c|cc|cc}
 &z_{x,+}&z_{x,-}&z_{y,+}&z_{y,-}\\ \hline
 B_+(\zeta)&0&\kappa\zeta&\zeta&0\\
 B_-(\zeta)&-\kappa\zeta&0&0&\zeta\\
 A_+(\zeta)&0&-\kappa\zeta/2&\zeta&0\\
 A_-(\zeta)&\kappa\zeta/2&0&0&\zeta
\end{array}
\tag{4}
$$
下文 $A_\pm,B_\pm$ 直接记表中参数对应的 $\Theta$。其线性扩张定义在 $\zeta\otimes f$ 上时，指 $A_\pm(\zeta)f$ 等，允许一般纠缠输入。$\mathcal S_8$ 记残余旋量的八维参数空间。

## 从二次检验取行

在[位置延拓](scalar.md)中令三阶块为 $C_0$，四阶为 $C_1$，一级带内块为 $A,D$。取[二次检验 (2)](division.md)中投向 $V\otimes V$ 的行 $\mathcal J$。在整个小片，$C_0$ 及其位置导数的像都含至少一条相对 $u$ 线。$D$ 只靠第二轴的横向速度 $w_2$ 能使这条线转入 $V$。$w_2$ 在井底为 $w/v^2$，附近以双线性归一记其方向为 $w'$。以下用两类行。

1. 两个相对方向都在 $(w')^\perp$ 时，$\mathcal J$ 正好是 $C_1|_{\ker C_0}$ 在这些行的投影。
2. 至少有一个方向沿 $w'$ 时，使用 $ik\mathcal J$。它在井底仍有解析延拓值。确实所有带 $\ddot C_0,\dot C_0$ 且最后没有 $D$ 的项均由双矢量投影杀掉，包含原来有 $k^{-2}$ 的项。$D\dot C_0$ 作用在残余旋量核上，在井底也没有双矢量贡献。可取实际三根集体快电荷的正交补作残余标架，沿交面整片 $C_0$ 杀掉其旋量列，故该列在邻域中含 $\delta$ 因子，导数在交面有 $k$ 因子。在井底 $k C_1$ 同样消失。故第二类极限在旋量输入上为 $D C_0 A$。

所有计算以未作角投影的等变列为准，角引入的额外项同[两循环说明](tangent.md)。在对齐井心实际非 Cartan 角荷为零，额外角项不混合残余手性，也不转出相对线。主符号的第二类极限在裸实位置和动量 (1) 计算。

说明趋于井底时的有界性。共轭用的出侧相位 $\phi$ 在交面上与井相位 $S$ 有相同一阶射流，但二阶差可有 $1/k$ 极点。两对角主式均为标量，该极点只进入一级对角的标量项。可先在检验中完全删去 $A,D$ 的标量部分，因 $\pi C_0=\pi\dot C_0=0,\ C_0K=0$，这里 $K$ 为核。一级非标量及 $C_1$ 只代入一阶射流，因 $C_0$ 是位置乘子，故在交面上有连续极限。若用实际集体电荷的补线作残余标架，它和按新旧短根组合的代数标架在交面上相同，延拓差为 $O(\delta)$，一级导数沿 $H_{q_T}$ 的差在交面是 $O(k)$，不影响上述极限。

## 第一类行的超荷

对 $C_1$ 第一类行和三阶核中的任一残余旋量，取真实 $[Q,H]$ 的四阶项。由[位置延拓 (2)](soft.md)，三阶 $Q_{3,PT}$ 的像至少有一条 $u$ 线，交面以外也成立。$Q_{1,P}C_0$ 在核上为零，$C_0 Q_{1,T}$ 无双矢量。$D Q_{3,PT}$ 纵使转出一条线，仍会有一个方向是 $w'$。$Q_3 A$ 本身无双矢量，$Q_4$ 的普通项带 $\delta$。取共动标架，$C_0$ 和 $Q_{3,PT}$ 的慢导数像仍有一条 $u$ 线。零阶超荷的协变量导数仅是慢 Clifford，不改变相对线；零阶 Hamiltonian 的协变量导数为标量。因而只余与 (2) 的超荷交织式。这一步先在普通未约化 Cartesian 动量上作，允许使用随位置移动的振子标架。裸四阶块在共轭或角提升时不因三阶位置乘子产生额外导数项。

[两种慢中心公式 (1)](transverse.md)已求出全部慢线性系数，其他项不含慢 Clifford。由 (3) 的唯一性，全部**第一类旋量行**只需以 $A_\pm$ 替代慢组合。相对归一须与第二类行一致，下一节给出具体选取。

## 第二类行的一级输运

取三角上的残余生成元在整片为实际集体电荷的正交补，使用[三根标架 (CT.3)–(CT.7)](../20261128-embedded-channel/work/dark-clifford-transport.md)。带内 $Q_{0,T}$ 在所有位置不含残余因子。$Q_0$ 对慢变量的一次导数也如此。在 $[Q,H]_{TT}$ 的一级式中，$H_0$ 在该层是标量，$[Q_1,H_0]$ 的普通项为零。一次慢合成只含 $Q_0$ 与 $H_0$ 的导数，不能把残余旋量变为残余矢量。因此 $A$ 的这部分与 $Q_0$ 交织。此处用的是**移动基中的一级块**，包含基导数。

$A$ 的混合项在二次 Clifford 旋转与[一级 Yukawa (D.7)](../20261128-embedded-channel/work/dark-transport-source.md)中只能各取一次残余生成元，故其余为一个集体或慢生成元。频率和密度项没有这种混合。按 (3)，只须计算慢系数，再补全与 $Q_0$ 反对易的集体部分。按[三根系数 (6)](spinor.md)，在正环流取
$$
 \begin{gathered}
  s_a=(\sqrt{2/3},1/\sqrt3),\quad
  s_b=(\sqrt{2/3},-1/\sqrt3),\quad s_c=(0,1),\\
  \alpha_a=(1/\sqrt2,\sqrt{3/2}),\quad
  \alpha_b=(1/\sqrt2,-\sqrt{3/2}),\quad
  \alpha_c=(-\sqrt2,0),\\
 N=(1/2,-1/2,-1/\sqrt2).
 \end{gathered}
$$
于是
$$
 \sum_{r=a,b,c}\frac{N_r\,s_r^t(\alpha_r\cdot\theta)}{\sqrt{2r}}
   =\frac1{\sqrt{3c}}(\theta_{y,+}+\kappa\theta_{x,-})
\tag{5}
$$
这里左边指先作色根收缩，再取半角分量。显式的 $x,-$ 系数为 $1/\sqrt{18c}+1/\sqrt{2c}$，其余未列分量为零。这给 (4) 的 $B_+$。

## 核对两类行之间的号

为使反向环流的相对相位不成为未知量，两个方向都定义残余生成元为
$$
 R=(q_{\rm new}-q_{\rm old})/\sqrt2 ,
$$
其中 $q_{\rm new}$ 是由长腿超荷识别得到的**新**同向短根生成元，$q_{\rm old}$ 是三角中原有的短根生成元，皆用目标 $S_\pm$ 的标准化。对正环流 $q_{\rm new}=(q_a-q_b)/\sqrt2$，恰使 $R$ 的三根系数为 $N$。对负环流取三个半角向量共同左乘 $J_2=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$。此时 $q_{\rm new}=-(q_a-q_b)/\sqrt2$，$q_{\rm old}=-q_c$，故 $R$ 的系数为 $-N$。一级 Yukawa 的整体色根号也反转，所以负环流的 (5) 是相同常数乘 $\theta_{y,-}-\kappa\theta_{x,+}$。这给 $B_-$，两者在一级项有共同系数 $-i/\sqrt{3c}$。

取残余标量对应的相对方向为 $u$，用 $R_A$ 作用标量定义残余旋量的基。则 $R_A$ 从旋量 $\zeta$ 至第 $l$ 个矢量分量的行是 $\lambda_\pm (g_l\zeta)_A$，常数非零。可由 $\mathbf8\otimes\mathbf8$ 中矢量的重数一及 Clifford 关系得到。两常数不必相等。它们同时出现在下列两处。

* $D C_0 A$ 的 $A$ 在残余上作一次 $R_A$，然后 $C_0$ 在矢量上插入另一条相对 $u$，乘 $\sqrt2 d_\pm$ 及集体识别，$D$ 把这条 $u$ 转入共同方向 $w$。这里 $D$ 的转动系数对两个相对空间相同，二者皆为标准矢量。因而按 (5)，两环流的常数比恰为 $d_+\lambda_+:d_-\lambda_-$。
* $C_1$ 的慢线性项来自[奇解 (4)](soft.md)中 $q_{\rm new}$ 的相对部分 $R/\sqrt2$。乘旁观的系数为 $\sqrt2$，相对投影再给同一个 $\lambda_\pm$。新腿分别取 $S_-^t\Gamma_j$ 与 $S_+^t\Gamma_l$，前者为 $+g_j$ 取上半，后者为 $-g_l$ 取下半。$d_\pm$ 是同一插入列的系数，其余归一和 $\theta$ 左置顺序相同。于是两环流的常数比是 $d_+\lambda_+:(-d_-\lambda_-)$。

在以上比较中，Clifford 生成元始终按慢生成元左置、残余生成元右置的次序。集体模的偶交织及 $u$ 的插入均不改变这个分次号。两份目标中 $L_+,L_-$ 都为纯偶，交换次序无号。可将 $d_\pm\lambda_\pm$ 以及共同宇称吸收到两份输入中，仍以 $\zeta_\pm\in\mathcal S_8\otimes\mathcal U$ 记。得第一类行和第二类行的旋量极限，分别去掉各自一个非零公共系数，
$$
\begin{split}
  &A_+(g_j^t g_l\zeta_+)-A_-(g_l^t g_j\zeta_-),
                      && j,l\perp w ,\\
  &w_j B_+(g_l\zeta_+)+w_l B_-(g_j\zeta_-),
                      && j\text{ 或 }l\text{ 沿 }w .
\end{split}
\tag{6}
$$
这里 $g_j$ 表示对应任一测试矢量的 Clifford 乘法，$w_j$ 表示与该测试矢量的双线性内积。未用任何一条超荷的物理核条件，输入可以是任意向量。

## 留给相干标量的方向

[标量检验](coherence.md)将证明，第一类行完全无相干标量贡献，第二类只需去掉 $w\wedge d$ 一个方向就同样如此。于是 (6) 在旋量上的零条件化为下面的确切系统。置 $U_5=\{d,w\}^\perp\subset V$，$g_{jl}=[g_j,g_l]/2$。
$$
 \boxed{\begin{array}{ll}
 B_+(g_j\zeta_+)+B_-(g_j\zeta_-)=0,&j\in V,\\
 B_+(g_j\zeta_+)-B_-(g_j\zeta_-)=0,&j\in U_5,\\
 A_+(g_{jl}\zeta_+)+A_-(g_{jl}\zeta_-)=0,&j,l\in w^\perp,\\
 A_+(\zeta_+)-A_-(\zeta_-)=0.&
 \end{array}}
\tag{7}
$$
第一行在 $j=w$ 来自 $w\otimes w$，在 $j=d$ 来自对称组合。最后两行分别为第一类的反对称部分及迹。证明单射的有限域证书见[中心权检验](certificate.md)。

## 一级补项的直接核验

另可不依赖超荷唯一性，直接核对第二类行中 (3) 的快生成元。按[单根旋转式 (R.2)、(R.5)](../20261128-embedded-channel/work/rotating-orbit-transport.md)及本文的 $\Gamma_j$，压缩的主动旋转为
$$
 K_r=\tfrac12\big(\sin\theta_r\, g(w_1)-\cos\theta_r\,g(w_2)\big).
$$
取 $q=Q_f/\sqrt F$，其两个半角方向的系数为
$$
 D_{\rm coll}=
 \begin{pmatrix}
 1/\sqrt2&1/\sqrt2&0\\
 1/2&-1/2&1/\sqrt2
 \end{pmatrix}.
$$
将实际单根旋转在集体与残余上分块，交叉项为 $-i q^t M R/2$。这里
$$
 M=\sum_r(D_{\rm coll})_{\cdot r} N_r K_r
   =\tfrac13\binom{g(w_1)}{-g(w_2)}.
$$
可用 $\cos\theta_a=\cos\theta_b=1/3,\ \sin\theta_a=-\sin\theta_b=2\sqrt2/3$ 及 $\cos\theta_c=-1$ 逐项代入。$p_x=sw_1,p_y=vw_2$，对 $B_+$ 行的参数有
$$
 M\zeta= -(\Gamma(p_x)z_x+\Gamma(p_y)z_y)/\sqrt{3cF} .
$$
故交叉项恰为 $-i\Theta(z)/\sqrt{3c}$ 中补的快部分，与 (5) 一致。反向 $D'_{\rm coll}=J_2D_{\rm coll},\ N'=-N,\ K'_r=-K_r$，故 $M'=J_2 M$。横向 $\Gamma$ 矩阵与 $J_2$ 对易，复现 $B_-$ 行的同一补项。
