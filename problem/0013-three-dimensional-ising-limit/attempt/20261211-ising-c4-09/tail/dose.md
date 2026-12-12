# 每层一枚放大剂量与活跃点的势尾

本端 Lacia，ising-09。沿用[极限变分 (1)–(8)](../diffuse/station.md)、[联合选权](../diffuse/joint.md)、[局部微替换 (2)–(5)](../polar/tail.md)及[点梯度传递 (1)–(3)](../entropy/trace.md)所列的候选输入。以下只用 $Y$ 自身的分胞磁荷在普通剂量和一枚大剂量下的差。代价的普通一阶导数有共同上盖，微替换导数对大剂量没有预设可和上盖。

## 结论和顺序

设固定 $X$、$Y=X(k\,\cdot)$、同一分离探针 $f$ 和源域 $D$ 给出[正硬端测试](../polar/variation.md)。取一个**事先给定**的非增正数列 $a_j\downarrow0$。在 [联合变分](../diffuse/joint.md)中可另加一笔非负奖励，其值至多为原质量的任意小固定倍数。仍可使硬端上确界严格正、取近极大列并得到非零极限控制 $\mu$。对每一枚这样取得的极限，$r_l=2^{-l}$、$k_l^2=K_Y(r_l)$，有
$$
  \boxed{\quad
       V_j(z)=\sum_{l\ge j} k_l^2\mu(B_{r_l}(z))^2,\qquad
       V_j\longrightarrow0\quad\text{于 }L^1(\mu)
                                       \text{ 和 }\mu\text{ 几乎处处},
       \qquad
       \operatorname*{ess\,inf}_{z\sim\mu}
                      \frac{V_j(z)}{a_j}\longrightarrow\infty .
    \quad}                                                        \tag{1}
$$
球用最大范数。此处作用于每个活跃位置的原质量平方势，区别于[任意固定子测度的积分下盖](../entropy/support.md)。选取 $a$ 后才定奖励，所得 $\mu$ 允许依赖 $a$。故 (1) 的两条尾结论并无矛盾。

## 读数和常数

采用[极限变分](../diffuse/station.md)的记号。为简化，普通平方奖励可取零。令 $y$ 为非负有界紧支体密度，$h=y/t$。$R_j(y)$ 取 $r_j$ 立方网格的分胞磁荷和，对平移作平均。取相同平移以保证嵌套。写成
$$
 \begin{aligned}
    A(h)&=b_X(h)[f]-\epsilon\{Q_X(h)+m_X(h)[f]\}-\Lambda(h),\\
    L_0(y)&=-b_Y(y)[f]+\sum_i v_iR_i(y),\\
    P(y)&=\delta_0|y|+\zeta_0 S(y),\\
    U(y)&=\sum_{n\ge1}\alpha_n
              \left[R_{J_n}(y)-\gamma_n^{-1}R_{J_n}(\gamma_n y)\right],\\
    J_t(y)&=A(y/t)+L_0(y)+U(y)-P(y).
 \end{aligned}                                                      \tag{2}
$$
$\delta_0>0$ 是含线性质量费在内的固定常数，$\Lambda$ 和 $S$ 用联合稿允许的非负代价，$\sum v_i\le\delta_0/8$。另取 $\alpha_n>0$，$\sum\alpha_n\le\delta_0/8$，$\gamma_n>1$，$J_n$ 为严格递增非负整数。放大剂量可任意大，各层至多一枚。记 $r_i(y;z)=D R_i(y;z)$ 为一阶密度，以下用分号与边长区分。由磁荷非负方向凹性及 GHS，
$$
 \begin{aligned}
  0\le U(y)&\le |y|\sum_n\alpha_n,\qquad
  0\le D U(y;z)=\sum_n\alpha_n
         [r_{J_n}(y;z)-r_{J_n}(\gamma_n y;z)]
                               \le\sum_n\alpha_n .
 \end{aligned}                                                      \tag{3}
$$
故这些奖励不会降低原见证的值。给定 $0\le u\le y$，沿 $y+s u$，$|s|\le1/4$，任意一项的一、二阶导数绝对值由 $C\alpha_n|y|$ 支付。用[正实部和 Harnack](../polar/contact.md)直接对 $\gamma_n y$ 作相同相对方向估计，再除以 $\gamma_n$。因此 $U$ 连续传至每个共同有界密度上的弱星极限。对有三点尾紧性的弱收敛列，按[固定剂量传递 (6)](../diffuse/station.md)在每个固定层和几乎每个平移上取极限，再由 (3) 的质量上盖去尾即可。

记
$$
       H=-DA(h),\qquad L=D(L_0+U)(y),\qquad D_0=DP(y).
$$
这里字母均表源位置上的密度。$0\le L\le C_0$，$C_0$ 可在选择 $J_n,\gamma_n$ 以前统一取定，由 (3) 和[分离导数 (1)](../polar/contact.md)即可。先固定 $\delta_0,\epsilon$ 等参数及 $\alpha_n$ 总上盖，再定 $C_0$ 即可。

## 微替换的放大系数

取固定共同短距模板，$c=A_V/A_U>0$。固定 $t>0$ 且 $ct^2\le1/2$。对任一近极大列，给定任一有限数 $N$，有下式，误差按 $L^1(y\,dz)$ 趋零，
$$
 \begin{split}
    L-H/t&=D_0+o(1),\\
    H/t&\le c t^2
       \left(L-\sum_{n\le N}\alpha_n(\gamma_n^2-1)r_{J_n}(\gamma_n y;\cdot)
                         +\sum_{n>N}\alpha_n\right)+o(1).
 \end{split}                                                       \tag{4}
$$
首式由前节普通导数和[逐位置接触 (4)](../polar/contact.md)给出。次式核对如下。

取 $0\le u\le y$，只对 $u$ 作[反复代换 (2)](../polar/tail.md)，以 $s=2 A_U L_{\rm micro}$ 为长度参数。在两张表和 $Y$ 的各个放大剂量处，有效输入分别是
$$
 \begin{split}
       &(y-u)/t+u/\sqrt{t^2+s},\qquad y-u+u/\sqrt{1+c s},\\
       &\gamma_n(y-u)+\gamma_n u/\sqrt{1+c\gamma_n^2 s}.
 \end{split}
$$
每个给定有限组的固定层和固定放大剂量均可用同一微替换。实际上各个 $\gamma_n$ 都可按可数对角及可和的质量上盖同时取值极限；本页不要求在无穷和中直接沿 $s$ 求导。对放大读数前的负号，$s$ 增大使该读数所占的目标非减，故可在 $n>N$ 上只保留普通读数的损失。普通读数的导数按 $\alpha_n$ 可和，删去负号项的导数后比 $L$ 多至多 $\sum_{n>N}\alpha_n$。对 $n\le N$ 则有放大系数 $\gamma_n^2$。余下的 $A,P$ 依原稿代换上盖，其中 $P$ 仍按原质量计。先在固定 $s$ 得到试验不等式，再用固定 $N,t$ 的二阶上盖，依次先送近极值列、再送 $s\downarrow0$，即得 (4)。

只用 $N=0$ 的版本，已可沿用[变分值的积分](../polar/variation.md)与[联合紧化](../diffuse/joint.md)的证明。特别 $0\le M_t-M_{0+}\le Ct^2$，$M_t=\sup_y J_t(y)$，常数不依 $\gamma_n$、$J_n$ 或待选的 $v,\gamma$ 层权。这里最后的 $\gamma$ 指联合稿的慢增价乘子。增量选权时将 (2) 的 $U$ 固定不动，选取其它奖励和代价，得到全部相应联合近极值列的三点能量尾紧性。在每个固定 $t$ 的密度截断极大点向下删源，仍有 $b_Y(y)\ge\zeta>0$ 于源上，因为 (3) 额外只占 $\delta_0/8$。若用联合稿的 $(t,y)$ 选权，先在固定 $t$ 的极大点列中走到 (4) 对前 $N$ 项的误差和截断余量均足够小，再沿 $t\downarrow0$ 取 $N\uparrow\infty$。所有微替换取极限时只需一套原有慢增价，增加的有限组剂量是额外读数，不改变其费用估计。

由 (4)、$H\ge0$，对每个固定 $m$，上式 $N\ge m$ 时可先去掉 $m<n\le N$ 的非负项，后令 $N\to\infty$。对极限控制 $\mu$ 有
$$
     \boxed{\quad
       \sum_{n\ge1}\alpha_n(\gamma_n^2-1)
                   r_{J_n}(\gamma_n\mu;z)\le C_0
                                  \qquad\mu\text{ 几乎处处}.
       \quad}                                                      \tag{5}
$$
传递时先对每个固定 $m$ 用有界非负连续乘子测试。按[点梯度 (2)](../entropy/trace.md)传递 $y$ 和同一乘子下的方向，逐固定 $\gamma_n$ 及几乎每个网格平移，胞壁为极限零测集。再用各密度至多一的上盖取平均。由连续乘子稠密及非负部分和单调性得 (5)。这一步不使用 $\sum\alpha_n\gamma_n^2<\infty$。

## 由梯度读回势尾

由[移场误差 (1)](../polar/shell.md)，对几乎每个 $J$ 层平移、每枚胞 $C$，
$$
   1-b_Y(\gamma\mu|_C;z)
       \le C\gamma^2
             \iint_{C^2} K_Y(\operatorname{diam}(z,z',z''))\,d\mu(z')d\mu(z'')
       \le C'\gamma^2 V_J(z)
                                    \qquad(\mu|_C\text{ 几乎处处}).
$$
第一步可先在共同磨光的密度上作正向积分，再对任意子测度测试。三标奇性按三点能量尾统一可去，方向导数用[点梯度 (2)](../entropy/trace.md)。次步按另外两标到 $z$ 的最大距离分层，胞内直径至多 $r_J$。对同层网格平均得 $1-r_J(\gamma\mu;z)\le C'\gamma^2 V_J(z)$。

给定 $a_j\downarrow0$，自 $n$ 充分大起取 $\alpha_n=\kappa 2^{-n/2}$，$\kappa>0$ 足够小，选 $J_n$ 严格递增且 $a_{J_n}\le2^{-n}$，并置
$$
               \gamma_n^2=1+ 2(C_0+1)/\alpha_n .
$$
由 (5) 每枚 $r_{J_n}(\gamma_n\mu;z)\le1/2$，因此 $V_{J_n}\ge c_1\alpha_n$ 在同一满测集上同时成立。对 $J_n\le j<J_{n+1}$，
$$
                 V_j(z)/a_j\ge c_1\alpha_{n+1}2^n\to\infty .
$$
由三点尾紧性 $V_j\to0$ 于 $L^1(\mu)$，单调性也给几乎处处结论。这证明 (1)。

## 限制

(5) 同样可在 t16x [替代目标](../../20261211-ising-kac-fold/charge/escape.md)中只将 $B_X$ 换成 $1-\epsilon Q_X$、不加入该文的对数积分费用后使用。因而强制预设的任意慢尾不提供比较两份真实探针的额外序。要得到与尾紧性矛盾的固定正下盖，仍需使选择的 $a_j$ 能依赖已经取得的同一极限控制，或者给出不依放大剂量表的上界。不能在 (1) 的极限取得后反选一份更慢的价格。
