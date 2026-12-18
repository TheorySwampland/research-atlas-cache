# 一盒总磁化在两种长度同时发散时的复压强

取固定题定的三维临界自由态。只在有限盒内施加磁源，盒外仍是原格。使用[同列正场 (1)–(4)][field]在热参数为零时的结论、[任意实场的赔率 (3)][odds]、[严格滑动幂 (1)][pow]与[全格距候选][C]。为分清这里用到的临界输入，下文也给出不经过变温的拼接证明。取 $Q$ 为单位轴距二点的固定端，$1/2<\Delta<3/4$。不假定纯幂振幅。令
$$
 \begin{aligned}
   g_r&=\sqrt{G(r)},\quad T_r=r^3 g_r,\qquad b=3-\Delta,\qquad
                         \alpha=3/b,\\
   \Lambda_L&=\{1,\ldots,L\}^3,\quad S_L=\sum_{x\in\Lambda_L}\sigma_x,\quad
   \Psi_L(z)=\log E\exp(z S_L).
 \end{aligned}
$$
$G$ 用轴向二点。$T_r$ 是指数 $b$ 的正则变化序列，$1<\alpha<2$。下文取整数
$$
                  r\to\infty,\qquad L/r\to\infty,\qquad
                        K=(L/r)^3 .
$$
允许两个极限间有任意大小的间隙。

## 两长度主式

以正实轴取实对数确定右半平面上的分支。有正常数 $P$，对任意紧集 $D\subset\{\Re z>0\}$ 和每一固定整数 $k\ge0$，
$$
  \boxed{\displaystyle
      \sup_{z\in D}\left|
            \frac{\Psi_L^{(k)}(z/T_r)}{K T_r^k}
                 -P\,\alpha(\alpha-1)\cdots(\alpha-k+1) z^{\alpha-k}
                  \right|\longrightarrow0.}                       \tag{1}
$$
$k=0$ 时空积为一。常数 $P$ 可在同一个临界固定端给出，
$$
          P=\lim_{M\to\infty}M^{-3}
                    \log E\exp\{Q(\mathbf1_{[0,M]^3})\}.           \tag{2}
$$
这是临界原格的磁压增量，未扣盒内表面的首项。(1) 给相对精度，若要算罕见事件的乘法常数须在指数内保留真实的 $\Psi_L$。

## 拼接

先看实数 $0\le z\le A$。任何支在全格且强度介于零和 $A/T_r$ 的场下，每站磁化不超过 $C_A g_r$。只需把外部换成距离约 $r$ 的正边界，零场中心磁化有[正臂上盖][arm]，改场时用无场截断二点上盖及半径 $r$ 行和 $C r^3 g_r^2$。后两项亦见[正场稿的小盒估计][field]。因此删去总数 $D$ 的受场站，只使磁压增量改变至多 $C_A D/r^3$。

取固定大整数 $M$，在大盒中划出边长 $(M+2)r$ 的完整胞，每枚只留同心边长 $Mr$ 的内盒。残余站的磁压费用除以 $K$ 为 $O_A(1/M+M r/L)$。每枚内盒同其余全部内盒的联合律相对乘积边际的对数密度绝对值至多 $CM^2$。确实可先给定离内盒距离 $r$ 的外壁，分壁为 $O(M^2)$ 片后用[两端赔率 (5)–(6)][split]，每片接到内盒的零场接线二点由小片到远处的幂界压至 $1/2$ 以下。固定其它壁片时先删去已钉站并保留实场，零场上盖可补回原图。最近邻分隔给所需的联合表估计。对每枚内盒依次与其后内盒拆开，故以 $M$ 固定有
$$
     \left|K^{-1}\Psi_L(z/T_r)
                   -(M+2)^{-3}\Psi_{Mr}(z/T_r)\right|
                        \le C_A(1/M+M r/L).                        \tag{3}
$$
这里把完整胞数的取整误差也用上面的磁化界吸收。全程在零场下比较正的指数读数。

固定 $M$，第二项由临界场收敛、盒窗二次逼近和次高斯界收敛到相应的 $Q$ 读数。由 (3) 先取 $r,L/r\to\infty$ 再送 $M\to\infty$，得到共同实极限 $P(z)$，以及 (2) 中相应的公式。$P(1)>0$，因为只保留 $\lfloor L/r\rfloor^3$ 枚边长 $r$ 的完整子盒，按正关联下盖其指数矩的积。每个子盒的矩母函数在此处至少为 $1+E[S_r^2]/(2T_r^2)$，归一方差有正常下界。$P(1)<\infty$ 来自磁化界。由固定端的伸缩律，$Q(\mathbf1_{[0,M]^3})$ 与 $M^b Q(\mathbf1_{[0,1]^3})$ 同律，(2) 允许任意实 $M$，因为固定正源的指数矩随嵌套盒递增，可用相邻整数挤压。故 $P(z)=P z^\alpha$ 对 $z>0$ 成立。实紧段的一致性也由磁化界得到。

## 复变量及中心区

沿用[首根稿][zero]的有限图 Lee–Yang 无零性质。先在自由有限宿主令盒外场有严格正实部，再令盒外场回到零，最后自由耗尽。固定 $L$ 是有限个系数的指数多项式收敛，Hurwitz 和正实读数保证右半平面没有零点。由
$$
              \Re\Psi_L(z/T_r)\le \Psi_L((\Re z)/T_r)
$$
和正实一点的界，$K^{-1}\Psi_L$ 换元后在右半平面局部一致有界。可在任一给定紧集与实基点的连通有界邻域内，用常数减去实部得正调和函数，作 Harnack 比较后以调和梯度界及基点虚部为零控制虚部。正规族唯一性和 Cauchy 公式给 (1)。

以后 $h>0$ 满足 $h T_r\to s\in(0,\infty)$，$\mathbb P_h$ 表按 $\exp(h S_L-\Psi_L(h))$ 倾斜的概率。记
$$
     \mu=\Psi_L'(h),\quad V=\Psi_L''(h),\quad
          a_L=h\mu,\quad H_L=h\sqrt V .
$$
有
$$
     a_L\sim \alpha P s^\alpha K,\qquad
     H_L^2\sim(\alpha-1)a_L,\qquad
     E_h\exp\!\left(z\,\frac{S_L-\mu}{\sqrt V}\right)
                          \longrightarrow e^{z^2/2}.               \tag{4}
$$
末式在整个复平面的每个固定紧集上一致。事实上只在 $h$ 周围 $O(K^{-1/2})$ 相对半径内取值，三阶 Taylor 余项为 $O(K^{-1/2})$。以下[单个整数与局部记录](local.md)将其升级到步长二的局部极限定理。

[field]: ../../20261212-ising-cft-independent/magnetic.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[pow]: ../../20261215-unique-cft/work/direct-power.md
[C]: ../../20261214-absolute-magnetization/work/result.md
[arm]: ../../20261211-tangent-uniqueness/fk/mixing.md
[split]: ../../20261211-tangent-uniqueness/harnack/transfer.md
[zero]: ../../20261211-ising-c4-09/radius.md
