# 分离记录的多项式常数

Lacia，ising-09。本页在原格量化[磁荷分配 (2)–(5)](../cosine/packet.md)。保留该稿、[05 中转 (1)、(4)–(5)][relay]、[小区振幅 (1)–(3)][ampl]、[全尺度滑动幂][power]和[全尺度泡界][bubble]的候选输入。核心是负钉跌幅可通过接线图上的一个二点数，用正钉增幅控制。这样只须给一枚小盒使用固定几何的密度界。

## 记号与结论

取三维最近邻临界零场无限自由格，场 $h\ge0$ 有限支撑。距离用最大范数。记 $m_x(h)=E_h\sigma_x$，$W_h=e^{\sigma(h)}/E e^{\sigma(h)}$，$Q(h)=\ell(W_h)$，$\ell(F)=\lim_{z\to\infty} E[F\sigma_z]/G(0,z)$，$b_x(h)=\partial_{h_x}Q(h)$，$\mu_h(x)=h_x\int_0^1 b_x(sh)\,ds$，$g(r)^2=G(0,\lfloor r\rfloor e_1)$。用到 $1\le s\le r$ 时
$$
          c(s/r)^\beta\le g(r)/g(s)\le C(s/r)^\alpha,
          \qquad 0<\alpha\le\beta<1 .
$$
以下 $C,N,c>0$ 均为模型常数，可逐行改变，$N$ 始终有限，$c$ 始终为正。几何参数的幂不依赖场强与点数。

设 $r\ge1$，$B\ge2$，$0<a\le1$，$\theta=g(r)Q(h)$，$\pi$ 是零场下对图样区 $P$ 的条件期望。若 $\operatorname{supp}h,P\subset B_{Br}$ 且两者相距至少 $ar$，则
$$
   \left\|\pi W_h-1-\sum_x\mu_h(x)\pi\sigma_x\right\|_\infty
              \le C(B/a)^N\theta^{1+c}
           \quad\text{当 } C(B/a)^N\theta\le1 .                    \tag{1}
$$
若 $h$ 支于 $r\le|x|\le Br$，则
$$
 \left|1-b_0(h)-\tfrac12\sum_{x,y}\rho(0,x,y)\mu_h(x)\mu_h(y)\right|
                     \le CB^N\theta^{2+c}.                         \tag{2}
$$
这里 $\rho$ 是[三标核](../cosine/stretch.md)；(2) 无小量条件，$C\theta^2\ll1$ 时还可将 $1-b_0$ 换成 $-\log b_0$。两式允许硬钉，先同步截断，再按[磁荷分配 (1)](../cosine/packet.md)取极限。尤其 (2) 无格距余项。

## 正钉和负钉

先在一般有限铁磁图上取非负场 $u$，写 $m_i=m_i(u)$。固定不含 $i$ 的非空图样集 $P$，以 $m_{i,\pm}$ 表将 $P$ 全钉成 $\pm$ 的均值。把 $u$ 用一枚自由鬼点 $b$ 及键 $u_j$ 实现，再把 $P$ 接成自由点 $v$。记接线后零场图上的二点为
$$
                 A=G'(i,b),\qquad F=G'(i,v),\qquad D=G'(b,v).
$$
若 $D<1$，则
$$
       0\le m_i-m_{i,-}\le
            \frac{1+D}{1-D}(m_{i,+}-m_i).                          \tag{3}
$$
事实上 GKS 给 $A\ge m_i$，而按 $\sigma_b=+1,\sigma_v=\pm1$ 条件化给 $m_{i,\pm}=(A\pm F)/(1\pm D)$。故 $(1+D)m_{i,+}+(1-D)m_{i,-}=2A\ge2m_i$。FKG 给两端增幅非负并夹住每个有号图样的条件均值。等式和不等式均可对固定有限场、有限 $P$ 自由耗尽。估计 $D$ 时只须在接线前的加鬼图上将 $P$ 全钉正，读 $b$ 的均值。

## 一次投影

回到 (1) 的几何。写 $H=B/a$，$s=1\vee ar$。对 $0\le u\le h$、$i\in\operatorname{supp}h$ 及任意 $x$ 距支撑至少固定倍 $s$，有
$$
       m_x(u)\le C g(s)^2 Q(u),\qquad
       b_x(u)\ge1-m_x(u)Q(u)\ge1-Cg(s)^2Q(u)^2 .
$$
首式把[单环磁化](../annulus.md)上盖从 $s$ 的固定倍起按层求和，次式用 GKS。因 $g(s)\le Ca^{-\beta}g(r)$，当 $CH^N\theta\le1$ 时可使 $b_x(u)\ge1/2$。

用至多 $CH^3$ 枚边长为 $s$ 的充分小固定倍的小盒覆盖 $P$，小盒有大固定倍的清洁缓冲，避开场支撑。按[小区振幅 (2) 的证明][ampl]，在加鬼图上全正钉一枚小盒使 $b$ 的均值至多 $C m_x(u)/g(s)$，$x$ 取盒心。GHS 对各小盒求和，得 $D\le CH^3g(s)Q(u)\le1/2$。原图背景 $u$ 下全正钉 $P$ 对 $i$ 的均值增量也可用 GHS 按相同小盒求和。对每盒取一张固定倍缓冲界面，按[中转 (4)–(5)][relay]的单盒估计，该增量至多
$$
          C\sum_x\Gamma_u(i,x)/g(s)
$$
其中 $x$ 是界面上固定个数清洁小盒的中心。由[中转 (1)][relay]对 $i$ 和一枚无穷远站应用，$\Gamma_u(i,x)b_x(u)\le C g(s)^2 b_i(u)$。故单盒增量至多 $C g(s)b_i(u)$。若 $s$ 小到无法作上述整数分割，改用单站覆盖，仍至多 $CH^3$ 站。加鬼图单站钉正使 $b$ 的均值为 $m_x(u)$，原图单站增量为 $\Gamma_u(i,x)/(1+m_x(u))$。给定 $\sigma_x$ 用 FKG 即有 $\Gamma_u(i,x)b_x(u)\le b_i(u)$，此时 $g(s)\asymp1$，估计不变。

由 (3) 与 FKG，逐图样有
$$
 \big|\partial_{u_i}\log\pi W_u\big|
     =\big|E_u[\sigma_i\mid\sigma_P]-m_i(u)\big|
     \le CH^N g(r)b_i(u).
$$
沿非负方向积分，先从零到 $h$，再比较 $0\le h'\le h$，得
$$
     \|\pi W_h-\pi W_{h'}\|_\infty
           \le CH^N g(r)\big[Q(h)-Q(h')\big]
             \quad\text{当 }CH^N\theta\le1.                       \tag{4}
$$
此处先控对数，指数还原时仅需乘常数。没有对 $O(H^3)$ 个条件图样逐次乘一个固定大常数。另有 $\|\pi\sigma_x\|_\infty\le C g(s)$ 对任一支撑点成立，由全正边界臂或令单站场趋零得到。

## 分胞展开

为兼顾极小半径，以下给一个共同约定。取 $0<\delta<1/100$，使用边长 $\delta r$ 的均匀随机平移网格，删去距任一网面不超过 $\delta^2r$ 的站。可令所删的 $\mu_h$ 质量至多 $6\delta Q(h)$。保留场为 $h'$，其各胞场为 $h_j$，写 $Q_j=Q(h_j)$。记 $J$ 为非空胞数，则 $J\le C(B/\delta)^3$。对每胞按其支撑向外扩 $\delta^2r/3$，在所得小邻域的外缘作条件投影 $\pi_j$，记 $Z_j=\pi_j(W_{h_j}-1)$。取整时只须在 $\delta^2r$ 大于固定大常数时构造这些界面，各自包含的内区不相邻，且在 (1) 中要求 $\delta\le c a$，故界面避开 $P$。若 $\delta^2r$ 低于该固定常数，直接令 $\pi_j$ 为支撑自身上的投影。这时 $(1/g(r))\le C\delta^{-2\beta}$，每一胞有至多 $C\delta^{-3}$ 站。因 $\tanh (h_j)_i\le Q_j$，在下述小量条件下 $Q_j$ 足够小，$\sum_i(h_j)_i\le C\delta^{-3}Q_j$，直接对 $W_{h_j}$ 作同样上盖。相邻站之间的乘积无需分隔，因为这一情形中根本没有换掉站权。

具体地，令 $M=B/\delta$，在 $CM^N\theta\le1$ 下，由 (4) 或上述直接上盖，有
$$
       E Z_j=0,\quad \ell(Z_j)=Q_j,\quad
       \sum_j\|Z_j\|_\infty\le CM^N\theta .
$$
这里先用 $Q_j\le Q(h)$，对几何幂统一放大。乘积 $\prod_j(1+Z_j)$ 的 $k$ 次及以上项的上确界之和至多 $C_k(\sum_j\|Z_j\|_\infty)^k$，$k=2,3$。这由初等对称式的阶乘上盖得到。按最近邻分隔性，测 $P$ 或远站时可用此乘积归一化来代替 $W_{h'}$。在 $B_{CBr}$ 上 $\ell$ 的一次范数代价至多 $C/g(Br)\le CB^\beta/g(r)$，见[有号投影][signed]。从而
$$
 \begin{split}
    \pi W_{h'}&=1+\sum_j \pi Z_j+O_\infty(CM^N\theta^2),\\
    0\le\sum_j Q_j-Q(h')&\le CM^N\theta^2/g(r),\qquad
    \sum_j Q_j\le2 Q(h).                                           \tag{5}
 \end{split}
$$
$\sum_j\mu_{h_j}-\mu_{h'}$ 非负且总质量恰为该差，源自[分配 (1)](../cosine/packet.md)。

## 线性余项

删带使 (1) 的左侧改变至多 $CH^N\delta\theta$，由 (4) 与分配式。对任一胞及支撑站 $x$，在单项 $\pi Z_j$ 中仅此胞有场，可另用以 $x$ 为心、半径 $C_1\delta r$ 的界面，$C_1$ 充分大固定。若 $\delta r<1$，该胞单站，$W_{h_j}=1+Q_j\sigma_x$ 精确成立。其余情形，由[小区振幅 (3)][ampl]先把 $W_{h_j}-1$ 投到新界面，上确界至多 $Cg(\delta r)Q_j$。再由[有号投影 (1)][signed]传至 $P$，当 $\delta\le c a$ 时
$$
  \|\pi Z_j-Q_j\pi\sigma_x\|_\infty
         \le C(\delta/a)^\gamma g(ar)Q_j
         \le CH^N\delta^\gamma g(r)Q_j .
$$
按 $\mu_{h_j}$ 在站上平均并合用 (5)，原误差有上盖
$$
          CH^N\delta^{\min(1,\gamma)}\theta+
                    C(H/\delta)^N\theta^2 .
$$
此处及下文，统一放大有限个 $N$ 后令 $\delta=\theta^\lambda$，$\lambda>0$ 足够小使 $\lambda N<1/2$。增大 (1) 的小量条件中的几何幂即可同时保证 $\delta\le c a$ 及所需全部小量条件。得 (1)。

## 二次余项

对 (2) 的环带，先记 $L(h)=1-b_0(h)$。由单环上盖求和及 GKS，$m_0(h)\le Cg(r)^2 Q(h)$，$0\le L(h)\le m_0(h)Q(h)\le C\theta^2$；三标二次式由[全几何上盖](../growth.md)也至多 $C\theta^2$。因此下文可先要求 $CB^N\theta\le1$，其余情形增大 (2) 的 $N,C$ 后直接由粗界覆盖。

对 (2) 独立再作一次上述分胞。删带使二次式改变至多 $C\delta\theta^2$。由[实斜率 (3)](../slope.md)，
$$
       |\sqrt{L(h)}-\sqrt{L(h')}|
             \le\sqrt{\big(Q(h)-Q(h')\big)
                          \big(m_0(h)-m_0(h')\big)}
             \le C\sqrt\delta\,\theta .
$$
故删带的 $L$ 代价至多 $C\sqrt\delta\,\theta^2$。按[小组 (7)](../cosine/packet.md)展开保留场。为明确常数，令 $M_0$ 为 $\sigma_0$ 在半径 $r/4$ 界面上的预测，$\|M_0\|_\infty\le Cg(r)$，小半径直接取 $\sigma_0$。令 $m_j=E[M_0 Z_j]$。则
$$
 \begin{split}
   L(h')={}&\sum_j L(h_j)+
       \sum_{j<k}\big[m_jQ_k+m_kQ_j+E Z_j Z_k-\ell(M_0 Z_j Z_k)\big]\\
       &+O(CM^N\theta^3).                                         \tag{6}
 \end{split}
$$
确实归一分母的一次项为零，二次项为 $\sum_{j<k}E Z_j Z_k$。在 $\ell(M_0\prod(1+Z_j))$ 中常数项为一，一次项为 $\sum_j(-L(h_j)+m_j Q_j)=O(\theta^2)$。余下用 (5) 前的乘积估计与 $\ell$ 上盖。在 $E[M_0 W_{h'}]Q(h')$ 中只需分别保留一次项，误差由同一乘积估计控制。

在 (6) 的不同胞交叉项里，将 $Z_j$ 换为 $\pi_j\sum_x\mu_{h_j}(x)\sigma_x$。有界面时用 (1)，参数 $a$ 可取 $c\delta^2$，每项误差至多 $CM^N\theta^{1+c}$。直接取原支撑时也满足此式。确实此时 $\sum_i(h_j)_i\le CM^N\theta$，把 $W_{h_j}$ 线性展开并用 $0\le(h_j)_i-\mu_{h_j}(i)$，总差等于 $\sum_i(h_j)_i-Q_j$。由 $\ell$ 读出同一线性展开，此差至多 $CM^N\theta^2/g(r)\le CM^{N'}\theta^2$。换后的线性投影仍有上盖 $CM^N\theta$。所以 (6) 交叉项的总误差至多 $CM^N\theta^{2+c}$，包括胞对数、$\ell$、$g(r)$ 的因子；其中 $m_j Q_k$ 一类须保留 $M_0$ 的 $Cg(r)$ 和 $Q_k$ 的 $\theta/g(r)$。去掉分隔投影，方括号的线性代换值正为 $\sum_{x,y}\mu_{h_j}(x)\mu_{h_k}(y)\rho(0,x,y)$。

每一胞自身项由[小区振幅 (1)][ampl]和[三标幂模](kernel.md)与该胞的二次式相差至多 $C\delta^\gamma g(r)^2 Q_j^2$，单站直接取等。(5) 给 $\sum Q_j^2\le4Q(h)^2$。再用 (5) 将各胞分配之和换回 $\mu_{h'}$，总误差至多
$$
       C\delta^{\min(1/2,\gamma)}\theta^2+CM^N\theta^{2+c}.
$$
减小 $\lambda>0$ 使 $\lambda N<c/2$ 后取 $\delta=\theta^\lambda$，必要时再增大初始小量条件的几何幂，得到 (2)。最后 $-\log b_0=L+O(\theta^4)$ 给对数版本。

[relay]: ../../20261211-ising-c4-05/relay.md
[ampl]: ../../20261211-ising-kac-fold/amplitude.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
