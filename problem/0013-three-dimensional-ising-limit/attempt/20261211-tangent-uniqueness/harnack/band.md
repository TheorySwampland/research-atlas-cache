# 任意长宽比柱谱的平方腿比较与薄膜质量原子

取三维临界零场周期柱，横截面 $C_a\times C_b$，$4\le a\le b$，纵向记作 $t$。$G_{a,b}(t,y,z)$ 中 $y$ 是长周期方向、$z$ 是短周期方向。$b=\infty$ 时为周期薄膜，记 $G_a$。$T_{a,b}$ 是对称传递矩阵除以 Perron 根，$m_{a,b}=-\log\lambda_2(T_{a,b})$，$m_{a,\infty}=\kappa_a$ 是[薄膜逆相关长度](film.md)。用[全尺度泡界](../higher/bootstrap.md)、[周期薄膜隙](../entropy/film.md)、[热迹稿](../entropy/spectrum.md)和[正补偿场](../core/barrier.md)。记 $q_a=G_{\mathbb Z^3}(0,ae_1)$。

**结论。** 对所有这样的 $a,b$，令
$$
        L_{a,b}(n)=\frac1{a^2 q_a}
                    \sum_{y\in C_b,\ z\in C_a} G_{a,b}(n,y,z),
$$
无限方向取整数和。则
$$
 \begin{gathered}
       L_{a,b}(n)\asymp e^{-n m_{a,b}}\qquad(n\ge0),\
              0\le m_{a,b}-\kappa_a\le C/b .                       \tag{1}
 \end{gathered}
$$
特别是，零动量自旋在谱底有一致正的质量原子，允许 $b/a\to\infty$。更精确的热迹双侧比较为
$$
       \boxed{\quad
         \log\operatorname{Tr}T_{a,b}^{2n}\asymp
          \frac{b}{a^3 q_a^2}
                  \sum_{y\in C_b,\ z\in C_a}G_{a,b}(n,y,z)^2
                     \qquad(n\ge C_*a) .\quad}                    \tag{2}
$$
常数与长宽比及两规模的增长速度无关。与[通常热迹上盖](../entropy/spectrum.md)相比，(2) 保留了真实传播指数和横向扩展宽度。

## 传播和横向零动量

用 $d_b$ 表沿长周期的短弧距离。由[热迹稿的膜覆盖](../entropy/spectrum.md)及局部完整盒比较，$n+d_b(y,0)\ge a$ 时
$$
         G_{a,b}(n,y,z)\le C q_a e^{-c(n+d_b(y,0))/a}.             \tag{3}
$$
当 $n\ge a$ 时，在任一长轴长 $O(a)$、宽为全短周期的块内，上式左侧的各值两两可比，沿完整小盒用[外图 Harnack](extension.md)。在 $n=a,2a$ 时到原点切向距离 $O(a)$ 的二点与 $q_a$ 可比，先在距原点足够小固定倍 $a$ 处用自由盒下界，再作同样的移动。局部二点上盖及片上行和也给 $L_{a,b}(0)\asymp1$。有界 $a$ 的局部比较可逐边用 GKS。

先设 $b$ 有限。把 $C_b$ 分为 $M=\lfloor b/a\rfloor$ 个区间，长度在 $[a,2a]$，与 $C_a$ 的积为块 $I_j$。在中间层任取非负权 $w$，令 $s_j$ 为其在第 $j$ 块的总量。层内二点矩阵记为 $Q$。由同块任意两点二点至少 $c q_a$ 得
$$
                            w Q w\ge c q_a\sum_j s_j^2 .
$$
在时间 $-n,n$ 两层各用恒一源，套[正补偿场的二次式](../core/barrier.md)。中间任一点对每层的磁腿和都是 $a^2 q_a L_{a,b}(n)$，故逐块优化 $s_j$ 得
$$
       2 ab\cdot a^2 q_a L_{a,b}(2n)
           \le C M (a^2 q_a L_{a,b}(n))^2/q_a ,
       \qquad L_{a,b}(2n)\le C L_{a,b}(n)^2.                       \tag{4}
$$

$L_{a,b}$ 是层总磁化的正谱矩。它的最慢指数就是 $m_{a,b}$。具体地，正时间 Markov 矩阵保持递增性，递增函数张成全空间，把一枚有非零第二本征投影的中心化递增函数迭代到极限即得第二能级的递增本征函数。非恒定递增函数与层总磁化的协方差严格正，逐站由 FKG 非负，对至少一站给定其它自旋后有严格增加，条件均值的协方差仍由 FKG 非负。这里也可用[主磁能级](gap.md)，只取有限截面的结论，不使用其随长宽比变化的常数。正谱矩给 $L(n)\le L(0)e^{-n m}$。将 (4) 迭代到 $2^k n$ 再取 $2^k$ 次根，得 $L(n)\ge C^{-1}e^{-nm}$。于是 $e^{nm}L(n)$ 非增且有统一正下界，极限正是底能投影的质量。

固定 $a$ 送 $b\to\infty$。薄膜二点按 (3) 可和，周期柱局部趋于自由膜。一个验证办法是固定原点附近，再于半宽 $l$ 处给定外壁，膜中内点磁化的极端边界差由 GHS 及单站条件钉正的和上盖，按 (3) 对固定 $a$ 随 $l\to\infty$ 消失，给出唯一性。为比较 $L$，也可用[周期覆盖](film.md)的
$$
               G_{a,b}(n,y,z)\le\sum_{k\in\mathbb Z}
                                         G_a(n,y+kb,z).
$$
故 $L_{a,b}(n)\to L_{a,\infty}(n)$，(4) 保持。极限仍为正谱矩，由紧区间 $[0,1]$ 上的测度弱紧性可见。其慢指数为 $\kappa_a$。确实，第一项 $G_a(n,0,0)$ 给一个方向。各点由纵向反射 Cauchy 上盖到 $G_a(n,0,0)$，只在长方向 $|y|\le K n$ 如此使用，余部按 (3) 处理。取固定 $K$ 大到尾指数超过 $\kappa_a\le C/a$ 即可。于是 (1) 首式也适用于薄膜，覆盖上界给 $m_{a,b}\ge\kappa_a$。

## 膜和长柱的比较

对 $n\le b/10$，若 $b/a$ 充分大，有
$$
             |L_{a,b}(n)-L_{a,\infty}(n)|\le C e^{-c b/a}.          \tag{5}
$$
给出细节以保证常数不带 $a$ 的幂。先只看 $|y|\le b/8$。以短周期全长、长坐标及时间半宽均约 $b/3$ 的盒截断，柱和膜内部完全相同。读两端附近两枚半宽 $c_1a$ 的小盒，为处理 $n,y$ 同时很小必要时并为一枚。给定截断壁自旋时，该局部自旋记录的任意两份条件密度比在 $\exp(\pm C e^{-c b/a})$ 内。按[热迹稿的小片赔率](../entropy/spectrum.md)，把外壁切成 $O(b/a)$ 枚宽 $O(a)$ 的块，每块再分成固定枚半径 $\theta a$ 的小片。内盒同样细分。每一对小片的接线二点由两次[单盒去接线](extension.md)及 (3) 上盖为 $C e^{-c b/a}$，求和并减小 $c$。比较时可用完整柱作宿主，给定截断壁后内部核共同。特别在比较两种截断壁分布时不需要它们本身接近。

若 $n\ge a$，用两枚分离小盒各自的条件均值替代两枚自旋。它们乘积绝对值至多 $C q_a$，所以上述条件密度比较给出二点差至多 $C q_a e^{-c b/a}$。$n<a$ 且两点距小于 $a$ 时，改用对两自旋同一盒内的条件矩。对完整邻域，任意两份边界图样的二点绝对值至多 $C q_{1\vee |(n,y,z)|}$，可在各点取与间距成比例的分离小盒，近邻时直接用一。因此同样的差上盖只须把 $q_a$ 换成该局部二点上盖。两种情形下对 $y,z$ 相加，使用局部行和并将 $O(b/a)$ 吸收到指数。$|y|>b/8$ 的尾直接用 (3)。这就证明 (5)。

选 $n=\lfloor\theta b\rfloor$，$\theta>0$ 固定足够小。(1) 首式给 $L_{a,\infty}(n)\gtrsim e^{-C n/a}$，故由 (5) 两份 $L(n)$ 有固定正的比值下界。由 (1) 首式的另两边，$n(m_{a,b}-\kappa_a)\le C$。有界长宽比直接用 $m_{a,b}\le C/a$。这证明 (1)。

## 热迹的下界

记 $X,Y$ 为间隔 $n$ 的整层记录，边际为 $\pi$，$R(X,Y)$ 为联合律对独立边际的密度。对 $I_i$ 逐块取
$$
         M_i=\frac1{|I_i|\sqrt{q_a}}\sum_{x\in I_i}\sigma_x,
      \qquad K_{ij}=E[M_i(X)M_j(Y)] .
$$
记 $J$ 为单层 $M$ 的二点矩阵。(3) 和局部行和给 $J$ 算子范数至多 $C$。由跨层 Cauchy，$\|K\|\le C$。由 Wick 和非负性，任意实向量 $v$ 有
$$
              E e^{v\cdot M}\le \exp( |v|^\top J|v|/2 )
                                      \le e^{C\|v\|^2/2}.
$$
记 $F=M(X)^\top K M(Y)$，联合律下 $EF=\sum K_{ij}^2$。独立边际下对充分小固定 $s$，
$$
             E_\otimes e^{s F}\le E_\pi e^{Cs^2\|K M\|^2/2}
                          \le e^{C' s^2\sum K_{ij}^2}.
$$
第二步引入独立标准高斯向量线性化指数，再用一次次高斯上界和 $\|K\|\le C$。由相对熵变分式、Jensen 及[传递矩阵恒等式 (8)](transfer.md)，
$$
      c\sum K_{ij}^2\le I(X;Y)\le\log E_\otimes R^2
                                           =\log\operatorname{Tr}T_{a,b}^{2n}.
                                                                    \tag{6}
$$

## 热迹的上界

令 $N=n/a\ge C_*$。由内点 Harnack，任一块对的各点二点可比于 $q_a K_{ij}$。在任意其它格站已固定时，$X_i,Y_j$ 两块的对数交叉比上盖为 $C K_{ij}$。这是用小片赔率两次去接线再作同一 Harnack 比较。对 $N$ 足够大，所有小片对接线二点都小于 $1/2$。另有
$$
            K_{ij}\le C e^{-c(N+d(i,j))},\qquad K_{ii}\ge c e^{-C N},
                                                                    \tag{7}
$$
$d$ 为块圆周距离。下界对 $G_{a,b}(n,0,0)$ 用 $n=a,2a$ 的二点下盖、上盖及正谱矩的对数凸性，再用 Harnack。

依次读 $Y_j$。固定过去图样 $w=Y_{<j}$，固定当前图样 $z$，置
$$
          r(X)=\frac{p(Y_j=z\mid X,w)}{p(Y_j=z\mid w)},\qquad
          R_{<j}(X,w)=\frac{p(w\mid X)}{p(w)}.
$$
给定 $w$ 的真实条件律记为 $P_w$，则 $E_{P_w}r=1$。在 $P_w$ 下再逐块给出部分 $X$，相应的 $r$ 鞅为同一个分数，只是分子里只给已读的 $X$。每加入 $X_i$，由条件赔率，对数的振荡至多 $C K_{ij}$。因此每份这样的分数都在 $\exp(\pm C e^{-cN})$ 内，单步改变至多 $C K_{ij}$。任意条件先给出，后续的鞅方差至多剩余 $C\sum_i K_{ij}^2$。

现在把 $P_w$ 再按 $R_{<j}(X,w)$ 倾斜并归一，得到概率 $Q_w$。需证明
$$
                 E_{Q_w}(r-1)^2\le C\sum_i K_{ij}^2                 \tag{8}
$$
且常数不随 $w,z$ 改变。固定大数 $B$，先给出所有 $d(i,j)>BN$ 的远块。按 (7)，在 $P_w$ 下给出远块后的 $r$ 均值距一至多 $C e^{-cBN}$，取 $B$ 足够大使该项不超过 $C K_{jj}$。剩余近块不超过 $2 BN+1$ 个。改变其中任意一块，$\log R_{<j}$ 的振荡至多 $C\sum_{l<j} K_{il}\le C e^{-cN}$，因为可逐个把过去各块加入 $w$，每项只用同一对块的条件交叉比。因此在任何相同远块条件下，整个倾斜密度的最大最小比至多 $\exp(C(1+BN)e^{-cN})\le C'$。先用 $P_w$ 下的条件均值和条件鞅方差，再换到 $Q_w$，之后任意混合远块，即证 (8)。

置 $Z_j=E_{\pi\otimes\pi_{\le j}}R_{\le j}^2$。固定 $w$ 后，被 $R_{<j}^2$ 加权的独立边际第一层正好按 $Q_w$ 分布。又对每个 $X$，按 $p(z\mid w)$ 平均 $r-1$ 恰为零。由 (8) 得
$$
               Z_j\le Z_{j-1}(1+C\sum_i K_{ij}^2).
$$
迭代后 $\log E_\otimes R^2\le C\sum_{ij}K_{ij}^2$，没有整层密度上确界的指数损失。结合 (6) 和各块内 Harnack 比较，
$$
       \sum_{i,j}K_{ij}^2\asymp
                \frac{b}{a^3 q_a^2}\sum_{y,z}G_{a,b}(n,y,z)^2 ,
$$
即得 (2)。

## 不同截面的真空压差

记 $\Lambda_{a,c}$ 为未归一传递矩阵的 Perron 根，
$$
        F(a,c)=\log\Lambda_{a,c}-ac p_\infty,\qquad
        g(a)=\lim_{b\to\infty}F(a,b)/b
$$
此处 $g(a)$ 是[薄膜压](../entropy/torus.md)，区别于 $g_a=\sqrt{q_a}$。由周期配分交换方向，固定 $a,n$，将 (2) 除以 $b$ 后送 $b\to\infty$，得
$$
       F(a,2n)-2n g(a)
                \asymp \frac1{a^3 q_a^2}\sum_{y\in\mathbb Z,z\in C_a}
                                                G_a(n,y,z)^2.       \tag{9}
$$
这里用 (3) 支配极限。对平方和取对数并除以 $2n$，由 (1)、$G_a(n,0,0)$ 的慢指数及非负性，右边的指数衰减率恰好是 $\kappa_a$。更精确地，按长度 $a$ 分块，块上归一二点值为 $u_j$，由块内 Harnack 有 $\sum u_j\asymp L_{a,\infty}(n)$。由 (3) 可在 $|j|\le C n/a$ 留下至少一半的和，故
$$
   \frac{c}{1+n/a}e^{-2n\kappa_a}
      \le a\,[F(a,2n)-2n g(a)]\le C e^{-2n\kappa_a}.                \tag{10}
$$
因此沿任一共同磁切线，只要知道全部矩形截面的真空项，便能识别同列 $a\kappa_a$ 的极限。具体对每个固定大整数 $s$ 取 $n=sa$，$aF(a,2sa)$ 由[周期图表](flat.md)和拉长剩余方向得到，$a^2g(a)$ 可用[薄膜误差 (5)](../entropy/torus.md)从两条长边再取极限。于是 $a\kappa_a$ 在该列的振幅至多 $C\log(1+s)/s$。让 $s$ 趋于无穷即可。
