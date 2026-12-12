# 用径向协方差的逆核检验三次阈值

采用[球面读数](orbit.md)的前提，另用 t13s 的[热首项与单条切线选择](../../20261211-tangent-uniqueness/shell/selection.md)及[固定磁窗判据](../../20261211-tangent-uniqueness/shell/pair.md)。均按候选输入使用。把翻号偶、$O(3)$ 标量的全体正径向能量按重数排为 $e_1,e_2,\ldots$，不足两项时 $e_2=\infty$。热首项 $e_1$ 单纯，$2\Delta<e_1<2\Delta+1$，见[热幂界](../../20261211-tangent-uniqueness/thermal/wedge.md)。能量不超过三且立方不变的翻号偶态必为 $O(3)$ 标量，由[生成元稿末节](../../20261211-conformal-locality/choice/drift/spectrum.md)对 $0<q\le3$ 的相同论证。因此在这一条切线上 $e_2>3$ 就足以推出 Comparator C。

本稿把这个门槛化成**两个一维卷积逆核在远处的单侧比较**。基准来自普通磁二点，实际被比项来自四点削弱后的磁核及任意小量的球面奇读数。比较本身待证。

## 原始核

令 $n$ 是单位向量，$dn$ 是球面的均匀概率，$b$ 是任一固定单位向量，$r=e^{-t}$，先取 $t>0$。简写 $G(x,y)=|x-y|^{-2\Delta}$、$X(\infty)$ 为球反演磁点。记
$$
\begin{aligned}
 g(t)&=r^\Delta\int G(rn,b)\,dn,\\
 k(t)&=r^\Delta\int\left[G(rn,b)+\tfrac12
                 \kappa_4(X(0),X(\infty),X(rn),X(b))\right]dn .
\end{aligned}                                                       \tag{1}
$$
两式均作实轴偶延拓。$k$ 是 t13s [固定磁标对](../../20261211-tangent-uniqueness/rigidity/pair.md)中 $G-B_{ab}$ 的共形径向分量，标记置于零、无穷远且 $G(0,\infty)=1$。这里仅使用式 (1) 的定义。

设 $S=[X(0)]$，$M=\int X(n)\,dn$ 是单位球面的磁迹，$M\in\mathcal H$。它可由薄壳磨光在二次范数中取得，因为角二点的奇性 $|n-n'|^{-2\Delta}$ 可积，任意两层半径均接近一时距离至少为固定常数倍的角距离。$S_t$ 表径向传递。则
$$
 \begin{aligned}
 g(t)&=e^{-\Delta t}+g_*(t),\qquad
 g_*(t)=\sum_{j\ge1} b_j e^{-(\Delta+2j)t},\qquad
 b_j=\frac1{2-2\Delta}\binom{2-2\Delta}{2j+1}>0,                 \\
 k(t)&=\tfrac12\left[g_*(t)+H_M(t)\right],\\
 H_F(t)&=e^{\Delta t}\left\langle (SF)^\circ,S_t(SF)^\circ\right\rangle
     =\sum_{E>0} \|\Pi_E(SF)\|^2 e^{-(E-\Delta)t} .                \tag{2}
 \end{aligned}
$$
$F$ 可为任意实翻号奇的球面标量二次读数，$V^\circ=V-E[V]$，$\Pi_E$ 是标量偶能量 $E$ 的正交投影。$S$ 有界，故各级数在 $t=0$ 也收敛。首式只需积分 $\tfrac12\int_{-1}^1(1-2ru+r^2)^{-\Delta}du$ 并展开二项式。

第二式可再对外面点 $b$ 取均匀角平均。原四点乘 $r^\Delta$ 的径向表达是 $e^{\Delta t}\langle SM,S_t(SM)\rangle$，因为移入的两腿 $X(0),X(rn)$ 各带一个 $r^{-\Delta}$。条件到两张球面后，在这两张面上分别读乘积 $SM$。端点在面上的配对可先用半径磨光，再用 $S$ 的有界性、磁窗的 Wick 上盖和固定间隙传递。内侧磁真空项为 $e^{\Delta t}$，由 $E[SM]=1$ 恰抵消含 $G(0,rn)$ 的配对，另一对 $G(0,b)$ 留下 $-e^{-\Delta t}$，即 (2)。由热首项在两磁点上的非零系数，$\Pi_{e_1}(SM)\ne0$。确实热方向球外响应的两点函数正比于 $|x-y|^{e_1-2\Delta}$，系数严格正，见[热荷 (4)–(5)](../../20261211-tangent-uniqueness/thermal/charge.md)和[固定磁窗稿末节](../../20261211-tangent-uniqueness/shell/pair.md)。中心与单位球面上任意一点的距离都为一。

## 比较命题

对 $h>0$、$a>0$ 定义
$$
              k_{h,a,F}(t)= k(|t|+h)+a H_F(|t|+h).
$$
$F$ 可以只取有限能带奇标量中任意预定的二次稠密族。对任一这里的偶核 $u$，记
$$
        J_u(t)=-\mathcal F^{-1}\!\left[(\widehat u)^{-1}\right](t)
                   \quad(t\ne0),\qquad
        \widehat u(\omega)=\int_\mathbb R e^{i\omega t}u(t)\,dt .
$$
仅在非零时间读值，接触分布无关。

**条件等价。** $e_2>3$ 当且仅当存在 $h>0$ 使每枚上述 $F$ 都有某个 $a>0$ 及有限常数 $C_F$ 满足
$$
                  J_{k_{h,a,F}}(t)\le C_F J_g(t)
                        \qquad(t\ge1).                              \tag{3}
$$
要求所有足够小的 $a>0$ 也等价，允许常数依赖 $a$。若 $e_2\le3$，则有同一枚固定 $F$ 对每个 $h,a>0$ 都使比值按 $e^{ct}$ 发散，其中 $c=c(h,a,F)>0$。若只检验 $J_k$ 本身，所得充分条件只排除了两磁点有非零投影的次低偶标量。$aH_F$ 的作用是把两磁点乘积的正交补也纳入检验。

## 一维卷积逆核

取 $u(t)=\sum_{j\ge1}c_j e^{-\lambda_j |t|}$，$0<\lambda_1<\lambda_2<\cdots\to\infty$，$c_j>0$ 可和。置
$$
                 L(s)=\sum_j \frac{2c_j\lambda_j}{s+\lambda_j^2}.
$$
$\widehat u(\omega)=L(\omega^2)$。$L(s)$ 在相邻两极点之间严格递减，且两端分别为正、负无穷，故在每段有唯一单零点 $-\beta_j^2$，$\lambda_j<\beta_j<\lambda_{j+1}$。有
$$
                         J_u(t)\asymp_u e^{-\beta_1 |t|}
                                     \qquad (|t|\ge1).              \tag{4}
$$

为证，先截到前 $N$ 项。部分分式直接给
$$
   \frac1{L_N(s)}=A_N+B_Ns+
        \sum_{j<N}m_{Nj}\frac{s}{s+\beta_{Nj}^2},
   \qquad m_{Nj}=-\frac1{\beta_{Nj}^2 L'_N(-\beta_{Nj}^2)}>0 .
$$
$A_N=1/L_N(0)$，$B_N=(2\sum_{j\le N}c_j\lambda_j)^{-1}>0$。在一处代入 $s=1$ 得 $\sum m_{Nj}/(1+\beta_{Nj}^2)\le1/L_1(1)$。逐个 $j$ 时根、导数、权重均收敛，由避开极点的局部一致收敛及零点单纯。傅里叶逆变换后取负，离开零点便是
$$
                 \sum_{j<N}\frac{m_{Nj}\beta_{Nj}}{2}
                                         e^{-\beta_{Nj}|t|}.
$$
上述加权和上盖及 $\beta_{Nj}\ge\lambda_j$ 使其在 $|t|\ge\delta>0$ 一致收敛到逐项取限的和。另一方面 $0<1/L_N(\omega^2)\le1/L_1(\omega^2)$，故分布极限确为所需逆变换。第一项严格正，给 (4)。

## 普通磁参照的首零点

对 $g$，首零点恰为
$$
                              \beta_1=\tau=3-\Delta .               \tag{5}
$$
它位于 $\Delta$ 和 $\Delta+2$ 之间，后一个严格不等式用到 $2\Delta>1$。检验 $L_g(-\tau^2)=0$ 可完全在位置空间进行。由球壳积分及 $r\mapsto1/r$，
$$
 \frac1{4\pi}\int_{|x|<R}|x-b|^{-2\Delta}dx
       -\frac{R^{3-2\Delta}}{3-2\Delta}
    \longrightarrow
      \sum_{j\ge0} b_j\left(\frac1{3+2j}
                             +\frac1{2\Delta+2j-3}\right)
    = L_g(-\tau^2) ,
$$
其中 $b_0=1$。把积分球平移 $-b$ 后，在球坐标中半径变成 $R-n\cdot b+O(R^{-1})$，一次项角平均为零，其余差 $O(R^{1-2\Delta})$。所以左端趋零，证毕。

## 检验全部低能方向

(2) 中 $k$ 的首率 $\lambda_1=e_1-\Delta<\tau$。若 $e_2\le3$，按[球面乘法 (3)](orbit.md)，有一个固定 $F$ 使 $\Pi_{e_2}(SF)\ne0$。故 $k_{h,a,F}$ 的第二个不同指数至多 $e_2-\Delta\le\tau$，所有系数均非负。由 (4)–(5)，其逆核首率严格小于 $\tau$，不可能满足 (3)。这包含恰为三的边界。

反之若 $e_2>3$，则 $k$ 和每个 $H_F$ 除 $\lambda_1$ 之外的所有指数都严格大于 $\tau$，且有取决于该切线的统一正隙。增大 $h$，$L_{k(\,|\cdot|+h)}(-\tau^2)$ 首项为严格负常数乘 $e^{-\lambda_1 h}$，其它正项之和为 $o(e^{-\lambda_1h})$，故可固定 $h$ 使总和严格负。给定 $F$ 后取任意足够小的 $a>0$，总和仍严格负。此时 $-\tau^2$ 落在首两极点之间，$L$ 在该点为负说明 $\beta_1>\tau$。由 (4)–(5) 得 (3)。

证明只使用 $h$ 为固定有限量。把 $h$ 直接送到无穷大再比较会丢掉检测次低能量的正系数。已有的二次型支配 $0\le k\le g$ 或普通逆算子的二次型次序，本身均不给 (3) 所需的离对角单侧控制。
