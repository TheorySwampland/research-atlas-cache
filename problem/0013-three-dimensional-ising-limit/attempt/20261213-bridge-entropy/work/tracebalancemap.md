# 整份磁位形的换坐标判别与反演极点

采用[精确局部作用](entropyjumpaction.md)、[重建 (1)–(2)](tracebalancegibbs.md)、[两向熵体积公式](entropyjumpvolume.md)、[固定端径向表示与共形提升](radialnull.md)及其候选输入。保持实际非固定、有限局部伸缩信息的分支，记号同重建稿。以下为纸面候选。

## 1　局部等价精确识别共形坐标

令 $U$ 为连通开集，$\phi:U\to\mathbb R^3$ 为 $C^3$ 微分同胚到其像，$a$ 为正连续函数。记
$$
                  K\xi(y)=a(y)\,\xi(\phi y).
$$
按换元后的测试积分定义，连续紧支窗用二点局部可积逼近。对任意 $r,s\ge0$，有如下二分。

* 若 $D\phi(y)=\lambda(y)R(y)$，$R(y)$ 正交，$a(y)=\lambda(y)^d$，则 $\phi$ 为一枚 Möbius 变换的限制。此时 $K\mu_r$ 在每个紧含于 $U$ 的有界开子域与 $\mu_s$ 等价，双向似然均有任意有限阶矩。对闭包在 $U$ 内的开球 $\Omega$，它的球内给定球面律正是 $Q$ 的相同条件律以
$$
             \boxed{\quad
                     \exp\sum_j \mathcal O_j\big(
                 \mathbf1_\Omega\, g_j(r\lambda(\cdot))\big)
                    \quad}                                         \tag{1}
$$
  倾斜并归一化。这也给出了给定 $U$ 内全部球外后的核。
* 否则在某个紧含于 $U$ 的开球上两律互相奇异。这里及下文“紧含于 $U$ 的”指闭包紧且包含于 $U$。

先证后一项。若有一点与一单位向量 $n$ 满足
$$
                 a(y)^2 |D\phi(y)n|^{-2d}\ne1 ,
$$
在该点附近取两枚小窗，局部坐标分别邻近零和 $n$，总质量各一。用长度 $\delta$ 将双窗移到 $y$ 并各乘 $\delta^d$，即读数为 $\delta^d\int f(z)\xi(y+\delta z)\,dz$。在 $\mu_s$ 下这对读数趋于 $Q$ 的双窗，在 $K\mu_r$ 下趋于 $a(y)$ 乘以 $Q$ 经线性图 $D\phi(y)$ 拉回的双窗。紧区上一致，由短端收敛、平移不变性、换元后的窗在统一紧集上一致逼近及二点上盖。$r=0$ 或 $s=0$ 直接用固定性。由 $Q$ 二点为正常数乘 $|z|^{-2d}$，可选两窗和一个小立方，使两份极限交叉二阶矩在整个立方有同向严格间隔。再由统一四阶矩，可将乘积换为有界连续截断，仍留正间隔。

在该立方的 $\delta$ 网格取上述有界读数的算术平均。两律下方差均为 $O(\delta^\alpha)$，由[原格赔率](fielddisk.md)第 2 节传入切线及局部双 Lipschitz，近邻直接用有界性。均值趋于各自局部期望的体平均。在二幂 $\delta\downarrow0$ 上平均几乎必然分到两个不同的极限，给出整份资料的奇异性。该证明实际上对任何紧含于 $U$ 且包含失配点的开球成立。

反之，所有 $y,n$ 匹配即得首项的微分条件。为说明坐标分类，写 $w=\log\lambda$，对 $\partial_i\phi\cdot\partial_j\phi=e^{2w}\delta_{ij}$ 微分给
$$
      \partial_{ij}\phi=w_i\partial_j\phi+w_j\partial_i\phi
                          -\delta_{ij}\sum_l w_l\partial_l\phi .
$$
两次微分次序交换后在基 $\partial_i\phi$ 展开并缩并，得
$w_{ij}-w_iw_j+(\Delta w+|\nabla w|^2)\delta_{ij}=0$。取迹并换成 $u=e^{-w}$，得 $u_{ij}=\delta_{ij}|\nabla u|^2/(2u)$。公共对角在分布意义的各导数均为零，由异指标混合偏导为零。因此 $u$ 为正常数或 $A|y-b|^2$，$A>0$，由 $2u u_{11}=|\nabla u|^2$ 配方。前者 $\phi$ 为相似，后者与以 $b$ 为极点的反演复合后也为相似。

## 2　初级态在同一磁概率空间中的换元

对首项图，$KQ=Q$ 取局部意义，由固定端共形性。在共同磁坐标上
$$
      \mathcal O_j[K\xi](f)
        =\mathcal O_j[\xi]\left(
          (f\,\lambda^{k_j-3})\circ\phi^{-1}\right).               \tag{2}
$$
先在 $Q$ 下说明。点态与分离球外测试的配对按初级标量变换。其局部理由是把点与像点平移至零，去掉旋转、镜射及正伸缩后只余
$$
              z\mapsto(z-b|z|^2)/(1-2b\cdot z+|b|^2|z|^2).
$$
在[径向表示](radialnull.md)中，它对中心的作用由降算子 $K_i=P_i^*$ 生成，初级态满足 $K_i v_j=0$。具体可将包点球缩至使中间各图无极点，沿 $tb$ 微分对外测试的配对，反演的外坐标中是平移微分，移至内态即降算子，故恒定。测试可先取分离磁多项式，避开极点和无穷远，继按球面预测连续性延拓。旋转反演偶给标量，相似因子给 $\lambda^{k_j}$。这一步只在固定端使用初级态变换。

从点配对到随机变量等式还需排除只活在接触处的差。把 $f$ 分成边长 $l$ 的片，在图与逆图导数有界的紧区，每片 (2) 两端的二次范数皆至多 $C l^{3-k_j}$。差在该片稍大像球内局部可测，与该球外测试的配对为零，由上面的点配对和积分定义。外测试避开图中遗漏的单点足够，由磁二点可积可删点。固定有限色使同色球分离，则同色差两两正交。总差二次范数至多 $C l^{3/2-k_j}\to0$。用体积逼近即可测试有界可测窗。这样 (2) 为局部磁资料间的等式，故按局部等价也在 $\mu_r$ 下成立。

取紧子域，其像有界，由 $KQ=Q$ 和[局部似然](entropyjumpdensity.md)得所述两向矩。对开球用像球上的[重建稿第 1 节](tracebalancegibbs.md)与 (2) 换元，得 (1)。球面迹在平滑变换下由两侧恢复或曲面积分逼近认同。对包含在一枚这样的开球内且边界零体积的相对紧开集也有同一局部条件式，以重建稿的包球版本解释。

## 3　整份反演变形，极点处的精确代价

专取 $I(y)=y/|y|^2$，$K_I\xi(y)=|y|^{-2d}\xi(Iy)$。以 $\widehat\mu_r=K_I\mu_r$ 表穿孔空间上的律。在 $Q$ 上令
$$
 H_{r,\epsilon}=\sum_j g_j(r)\,
         \mathcal O_j\big(\mathbf1_{|y|>\epsilon}|y|^{-2p_j}\big),
 \qquad d\widehat\nu_{r,\epsilon}
       =\frac{e^{H_{r,\epsilon}}}{E_Q e^{H_{r,\epsilon}}}\,dQ .
$$
这不是形式的无穷体积势。半径 $T$ 的二幂外环贡献次高斯尺度至多 $C_r T^{-p_j}$，故固定 $\epsilon>0$ 时指数可积。按 (2) 先截双端再取极限，$\widehat\nu_{r,\epsilon}$ 就是[重建稿 (1)](tracebalancegibbs.md)中 $L=1/\epsilon,W=1$ 时的反演。故在整个 $|y|>\eta$ 上，
$$
       \left\|\log \frac{d\widehat\nu_{r,\epsilon}}
                                {d\widehat\mu_r}\right\|_\infty
                \le C(\epsilon/\eta)^\alpha,\qquad 2\epsilon\le\eta .
                                                                    \tag{3}
$$
由此得到穿孔空间上的整份制备。相应唯一性使用外域 $|y|>\eta$ 给定其球面的核，即球内核的反演及球面边际绝对连续。仅靠所有避极点小球的条件律，未在此声称无须无穷远条件的唯一性。

对任意固定 $\eta>0$，记 $E_{\epsilon,\eta}=\{\epsilon<|y|<\eta\}$。由[两向熵 (1)](entropyjumpvolume.md)，
$$
 \boxed{\qquad {\rm KL}_{E_{\epsilon,\eta}}
              (\widehat\mu_q\Vert\widehat\mu_r)
             =\frac{4\pi}{3}\epsilon^{-3}D(q,r)
                       +O_{q,r,\eta}(\epsilon^{-2}).\qquad}          \tag{4}
$$
实际上反演后只从 $B_{1/\epsilon}$ 删去固定内球 $B_{1/\eta}$。链式法则损失为该内球给定球面后的条件熵平均，与外半径无关，有限性由稍大固定球的局部等价及似然矩。单点的删补不影响任一有界球上磁资料，由二点可积。$D(q,r)>0$ 当 $q\ne r$。

在每个穿孔邻域上 $\widehat\mu_q,\widehat\mu_r$ 还互相奇异，$q\ne r$。确实原坐标中两律不同，存在有界局部磁柱分开期望。将其在 $B_T\setminus B_{2/\eta}$ 的单位网格平移平均，略去碰边框者，由赔率方差 $O(T^{-\alpha})$，在二幂 $T\to\infty$ 上几乎必然分离。反演即得。因 $\widehat\mu_0=Q$，局部等价还给出任意 $r>0$ 的 $\widehat\mu_r$ 在穿孔邻域同所有常系数 $\mu_s$ 奇异。这里奇异性用了实空间混合，仅有熵发散不够。由此区分了两种失配，共形变换只会把无穷体积的区别送到极点，非共形变化在任意带微分失配的开片已能由短距统计识别。
