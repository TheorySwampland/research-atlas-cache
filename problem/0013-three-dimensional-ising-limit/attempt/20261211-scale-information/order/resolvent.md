# 反对称通道的逆矩阵序与重叠压强下界

ising-04，Lacia。取 [同格双层](jump.md) 的原格与候选输入，允许任意固定正单位。用 [有限图鬼点投影 (1)](../riccati.md#有限图的单侧矩阵序) 所引的 Ding、Song、Sun 比较以及 [异层谱 (1)–(6)](../linear.md) 的前提。本页所有二点都**不乘剂量**。单个先验 $X$ 的二点算子为 $K$，同一实际切线的两份独立副本加正同位作用后，令 $D$ 表 $(X_1-X_2)/\sqrt2$ 的协方差算子。

## 有限图

在两份相同的有限零场铁磁图上，$K$ 是单份自旋的二点矩阵。加任意对角非负竖键 $\Lambda$，指数增量为 $\sigma_1^{\top}\Lambda\sigma_2$，以 $D_\Lambda$ 表反对称通道。记 $V_i=\sigma_{i,1}\sigma_{i,2}$，$Z(\Lambda)$ 为相对配分。若 $M$ 也是对角非负，则
$$
 \boxed{\begin{aligned}
   D_{\Lambda+M}
     &\preceq (D_\Lambda^{-1}+M)^{-1},\\
   E_{\Lambda+M}V_i-E_\Lambda V_i
     &\ge \big[D_\Lambda M^{1/2}
                (\mathbf1+M^{1/2}D_\Lambda M^{1/2})^{-1}
                         M^{1/2}D_\Lambda\big]_{ii}.
 \end{aligned}}                                                     \tag{1}
$$
第一行是实二次型序，第二行是每个站的数值下界。进而
$$
 \boxed{\begin{aligned}
     \operatorname{Cov}_\Lambda(V_i,V_j)&\ge D_\Lambda(i,j)^2,\\
     \log\frac{Z(\Lambda+M)}{Z(\Lambda)}
           -\sum_i M_{ii}E_\Lambda V_i
                      &\ge \operatorname{Tr}\big[A-\log(\mathbf1+A)\big],
              \qquad A=M^{1/2}D_\Lambda M^{1/2}.
 \end{aligned}}                                                     \tag{2}
$$

确实，沿 $\Lambda+rM$ 设 $D(r)=D_{\Lambda+rM}$。全图协方差与层交换对易，故反对称子空间不变。全图的加键矩阵在子空间上是 $-M$，由 [矩阵比较](../riccati.md) 有
$$
                     D'(r)\preceq-D(r) M D(r).
$$
对逆矩阵积分即得 (1) 第一行。有限参数下磁自旋协方差正定。又有精确的格上对角式
$$
                      D(r)_{ii}=1-E_{\Lambda+rM}V_i.
$$
把第一行右端用逆矩阵恒等式展开，取对角即得第二行。只在 $j$ 增加一枚竖键并令增量趋零，得 (2) 第一行。将 $M$ 换成 $rM$ 后乘 $M_{ii}$ 求和，再从零至一积分，右侧成为
$$
                 \int_0^1\operatorname{Tr}
                     [r A^2(\mathbf1+rA)^{-1}]\,dr,
$$
即 (2) 第二行。不需在连续场上另定义同层磁场的对角乘积。

## 过网格和局部增量

设 $U$ 为有界立方。对任意支在 $U$ 的有界非负可测 $w$，以 $V(w)=\int w X_1 X_2$，$M_w$ 表乘法。背景允许取下列三种之一。

* 两份独立场。
* 在任意固定有限域加有界非负同位剂量后的双层律。
* 在整个空间加齐次剂量 $s>0$ 的双层自由耗尽 $\pi_s$，也可取其正向选择。

记 $D_U$ 为相应反对称协方差在 $U$ 上的压缩，加 $e^{V(w)}$ 归一改权后记为 $D_{U,w}$。则
$$
 \boxed{\begin{aligned}
  D_{U,w}
      &\preceq D_U-D_U M_{\sqrt w}
                         (\mathbf1+A)^{-1}M_{\sqrt w}D_U,\\
  \log E e^{V(w)-EV(w)}
      &\ge\operatorname{Tr}[A-\log(\mathbf1+A)],\qquad
           A=M_{\sqrt w}D_U M_{\sqrt w}.
 \end{aligned}}                                                     \tag{3}
$$
$D_U$ 为 Hilbert–Schmidt 核，右端迹按非负特征值的函数和读取。另对两个非负有界紧支测试 $f,g$，
$$
          \operatorname{Cov}(V(f),V(g))
                \ge\iint f(x)g(y)D(x,y)^2\,dx\,dy .                \tag{4}
$$

说明取限。格宽倒数为 $n$，磁单位 $1/g_n$，同位剂量的键矩阵元为 $w$ 的格胞平均除以 $n^3g_n^2$。因此有限图公式中的 $A$ 恰为用归一格胞指标基读出的连续算子近似，允许先取整到一枚稍大立方。非负格胞平均乘子在 $L^2$ 上一致有界且强趋于所需乘子。对固定的两层独立场，格胞二点核在固定盒积二次收敛，分离处用原格二点极限，近对角用 $4\beta<3$。对有限作用域和整个空间的背景，以下只需二点核在测试下的弱收敛。

具体地，这些背景的 $D_U$ 近似均有一致算子范数界，由局部二点包络和 Schur 估计。强收敛的测试因而也可传递。第一行右端在实测试 $f$ 上等于
$$
       \inf_{v\in L^2(U)}
          \big\{\langle f-M_{\sqrt w}v,
                        D_U(f-M_{\sqrt w}v)\rangle+\|v\|_2^2\big\}.
                                                                    \tag{5}
$$
先固定 $v$ 传不等式，再取下确界即可。对第二行，非负紧算子的有限秩正交压缩的各个有序特征值至多为原来的，且 $a-\log(1+a)$ 在 $a\ge0$ 非减。故可先固定有限秩压缩传下界，再取压缩上确界。(4) 同理用 $M_{\sqrt f}D_U M_{\sqrt g}$ 的 Hilbert–Schmidt 范数平方的下半连续性。左边的磁窗和竖键局部矩及指数矩可由 [有界域和自由耗尽](../relative/continuity.md#有界域和自由耗尽) 传递。正向选择与对称态在这些偶读数上相同，反对称磁标均值在两态中都为零。

特别从独立层开始，(3) 第二行给
$$
          \log E_{\rm ind} e^{V(w)}
               \ge \operatorname{Tr}
               \big[A_0-\log(\mathbf1+A_0)\big],
             \quad A_0=M_{\sqrt w}K_U M_{\sqrt w}.
$$
这里独立层的 $E_{\rm ind}V(w)=0$。这是正剂量重叠配分的正规化行列式下界。

## 局部迹的精确值

允许在上述任意背景外再叠加有界紧支非负剖面，记此时的反对称截断为 $D_U^0$，同层先验仍为 $K_U$。有
$$
     K_U-D_U^0\succeq0,\qquad
     \boxed{\quad
       \operatorname{Tr}\big[M_{\sqrt f}(K_U-D_U^0)M_{\sqrt f}\big]
                                       =E V(f)
     \quad}                                                         \tag{6}
$$
对一切 $0\le f\in L^\infty(U)$ 成立。半正定性先在有界作用域用 (3)，后自由耗尽。迹是普通迹，不能拆成两个迹。

给出核对。在 $U$ 上取二幂立方等分，先用 $f=\mathbf1_U$。两核之差在正交分片基上的对角和等于
$$
   E\langle P X_1,P X_2\rangle_U
           -\sum_{J\text{ 为片}}\frac1{|J|}
                    \iint_{J^2}\big[G^0(x,y)-K(x,y)\big]\,dx\,dy ,
$$
其中 $P$ 为片平均，$G^0$ 是当前同层未截断二点。第一项趋于 $E V_U$，由 [分片极限](../bilayer.md#错位的双线性读数) 及固定紧支改权的矩界。对第二项，当前剂量处处在零和某一个有限 $T>0$ 之间。由 GKS，方括号非负且至多为齐次 $T$ 的同层未截断二点减去 $K$。后者在 $|x-y|\le1$ 至多 $C_T |x-y|^\eta$，见 [同层短磁对 (5) 后](../variance.md#真实条件方差)，已除去该稿的剂量因子。故第二项趋零。有限秩压缩迹递增，得到差核迹类及全盒等式。同样对每枚子立方成立。正迹类算子 $B$ 给出的 $f\mapsto\operatorname{Tr}(M_f B)$ 是有限绝对连续测度的积分，由特征分解即知。右端也是这样的积分，故 (6) 得证。这里只处理保持两物理层互换的剖面，正向态所用的磁偶矩仍按翻号对称态计算。

## 两个剂量方向的同一余项

沿任意给定 $w\ge0$，从上述背景出发加 $r w$，$r\ge0$。记
$$
       p(r)=\log E e^{r V(w)},\qquad
       A_r=M_{\sqrt w}D_{U,rw}M_{\sqrt w}.
$$
则 $A_r$ 对 $r$ 非增，各增量是迹类。在任意有限区间上，其迹类增量绝对连续，几乎处处有
$$
       B_r=-A'_r-A_r^2\succeq0,\qquad
       \operatorname{Tr}B_r=p''(r)-\operatorname{Tr}A_r^2 .          \tag{7}
$$
$B_r$ 在本节只表示算子余项。对任意 $s,r\ge0$，**允许 $r<s$**，有
$$
 \boxed{\begin{aligned}
   &p(r)-p(s)-(r-s)p'(s)\\
   &\quad=\operatorname{Tr}\big[(r-s)A_s-
                          \log(\mathbf1+(r-s)A_s)\big]\\
   &\qquad\quad+\int_s^r(r-u)\operatorname{Tr}
        \big[(\mathbf1+(r-u)A_u)^{-1}B_u\big]\,du .
 \end{aligned}}                                                     \tag{8}
$$
最末项两种次序下都非负。特别，前向下界 (3) 与撤去同一剖面的逆向下界都得到精确差额。这里不要求 $A_u$ 在不同参数下交换。

确实，由 (3) 和 (6)，$v>u$ 时
$$
    A_v\preceq A_u(\mathbf1+(v-u)A_u)^{-1},\qquad
    \operatorname{Tr}(A_u-A_v)=p'(v)-p'(u).                         \tag{9}
$$
函数 $p$ 局部有界各阶导数，由固定域重权的指数矩。故 $A_v-A_u$ 的迹范数为 $O(|v-u|)$。说明导数的使用。固定一组可数正交基，在共同满测集上对所有有限前缀的矩阵元求导。由 (9)，所得 $-A'_u$ 的每个有限压缩正半定，迹至多为 $p''(u)$，故给出正迹类算子 $H_u$。有限压缩在迹范数趋向 $H_u$，所以该算子可测且局部可积。逐矩阵元积分给 $A_u-A_v=\int_u^v H_q\,dq$。取迹得到 $\operatorname{Tr}H_u=p''(u)$ 几乎处处，且 (9) 第一式作右差商给 $H_u\succeq A_u^2$。这给 (7)。

由 (9)，$\|A_u\|\le\|A_0\|/(1+u\|A_0\|)$。固定 $s,r$ 时，$u$ 在二者之间，$\mathbf1+(r-u)A_u$ 始终有同一个严格正下界。设 $z=r-u$，考察
$$
           p(u)+z p'(u)
                   +\operatorname{Tr}\big[z A_u-
                                   \log(\mathbf1+z A_u)\big].
$$
对 $u$ 微分，得到
$$
       z p''(u)-z\operatorname{Tr}
               [(\mathbf1+z A_u)^{-1}A_u^2]
                +z^2\operatorname{Tr}
                    [(\mathbf1+z A_u)^{-1}A_u A'_u].
$$
可先将 $A_u$ 改为有限压缩，使用矩阵对数行列式导数，再对 $u$ 积分。压缩在 Hilbert–Schmidt 范数趋向原算子，导数压缩在迹范数几乎处处收敛，逆矩阵有共同上盖。函数 $x-\log(1+x)$ 在相应紧区间上为 $x^2$ 乘连续函数，故迹和积分均可传递。代入 (7) 化简即为 $z\operatorname{Tr}[(\mathbf1+z A_u)^{-1}B_u]$。从 $s$ 积分到 $r$ 得 (8)。

## 余项的剖面导数与整体平移

固定背景，再令 $w$ 遍历 $U$ 内的有界非负剖面，置
$$
 \begin{aligned}
        R_w&=D_U^{1/2}
             (\mathbf1+D_U^{1/2}M_w D_U^{1/2})^{-1}D_U^{1/2},\\
        \mathcal R(w)&=\log E e^{V(w)-E V(w)}
                      -\operatorname{Tr}[A-\log(\mathbf1+A)],
                    \qquad A=M_{\sqrt w}D_U M_{\sqrt w}.
 \end{aligned}
$$
$R_w$ 等于 (3) 第一行的右端。$R_w-D_{U,w}$ 是正半定迹类。事实上 $0\preceq R_w-D_{U,w}\preceq D_U-D_{U,w}$，后者按 (6) 为迹类。对任意实有界方向 $f$，有
$$
       \boxed{\quad
        \mathcal R'(w)[f]=\operatorname{Tr}
                                [M_f(R_w-D_{U,w})] .
          \quad}                                                    \tag{10}
$$
因而整个余项对非负剖面按逐点序非减。式 (10) 即使对两侧不都保正的测试方向也可读作函数在该点的导数，先把 $A$ 换成有相同非零谱的 $D_U^{1/2}M_wD_U^{1/2}$，即给出一份在 $L^\infty$ 小邻域中的延拓。微分对数配分用 (6) 给
$$
                 E_w V(f)-E V(f)
                     =\operatorname{Tr}[M_f(D_U-D_{U,w})].
$$
行列式部分的导数为 $\operatorname{Tr}[M_f(D_U-R_w)]$，由有限压缩、迹的循环性及 Hilbert–Schmidt 收敛得到。两式相减即得 (10)。

若背景为独立层或齐次 $\pi_s$，取非负 $w\in C_c^\infty(U)$，同时平移整个剖面。$\mathcal R$ 沿此路径不变。确实，(3) 的行列式只读两端都在剖面支撑中的压缩，支撑未碰壁时具有同样的平移不变性。固定单位向量 $e$，记 $w_j=\partial_e^j w$。则有
$$
 \boxed{\begin{aligned}
     \operatorname{Tr}[M_{w_1}(R_w-D_{U,w})]&=0,\\
     \operatorname{Var}_w V(w_1)
       -\operatorname{Tr}(M_{w_1}R_w M_{w_1}R_w)
          &=-\operatorname{Tr}[M_{w_2}(R_w-D_{U,w})] .
 \end{aligned}}                                                     \tag{11}
$$
第一式直接用 (10)。第二式取平移的二次导数，行列式二阶项用 $R'_w[f]=-R_w M_f R_w$。特别，第二行左端被
$$
       \|w_2\|_\infty\operatorname{Tr}(R_w-D_{U,w})
$$
按绝对值上盖。若 $w_2$ 只在小区域出现，仍可保留 (11) 右端中该区域的迹。

**边界。** 齐次全空间的逐频逆谱和严格压强结论见 [逆谱稿](../inverse.md)。这里的反向是撤去一份已经存在的非负剖面。两层相对平移或伸缩并不保持同位加键的次序，不能将 (8) 直接用于该方向。
