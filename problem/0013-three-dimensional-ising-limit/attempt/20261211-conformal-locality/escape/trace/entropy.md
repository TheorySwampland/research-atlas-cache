# 两个倍率间的体相对熵密度

采用[有限势](potential.md)、[严格正路径](path.md)、[条件律](gibbs.md)与[一格比较](cube.md)的候选输入。仍取实际切线 $X$，假定 $w(u)\le C u^{3-d}$、$0<d<3/2$，短距归一极限 $Q$ 有尺度律，维数为 $\Delta$。令 $P_s$ 为 $e^{s\Delta}X(e^s\,\cdot)/A$ 的体场律，$P_{-\infty}=Q$。使用相同的短距磁单位，不在每个 $s$ 另定二点。记 $D_L=(0,L)^3$，$\pi_s^L$ 为 $P_s$ 在该立方的限制。对有限本征场表示的每个下标，记
$$
   \alpha_v=3-E_v,\qquad
   m_v=E_{P_0} O_v(\mathbf1_{D_1}),\qquad m_{\mathbf1}=1 .
$$
$c_{\mathbf1}$ 是 $\Theta_X$ 在 $Q$ 读数上的常数项。各期望有限，由[局部密度矩](boundary.md#用于-gibbs-密度)与本征场的指数矩即可。平移不变性、[换元 (6)](potential.md)给
$E_{P_s}O_v(f)=e^{E_v s}m_v\int f$。这里 $E_v=0$ 的乘子永远取一，包括 $s=-\infty$。

## 结论

写 $\mathrm{Ent}(\mu\mid\nu)=\int\log(d\mu/d\nu)\,d\mu$。对任一固定 $s,t\in[-\infty,\infty)$，有
$$
 \boxed{\quad
     \lim_{L\to\infty}\frac{\mathrm{Ent}(\pi_s^L\mid\pi_t^L)}{L^3}
        =\sum_{v:E_v\le d}
          \frac{c_v m_v}{\alpha_v}\,
                e^{E_vs}\big(e^{\alpha_v s}-e^{\alpha_v t}\big) .
 \quad}                                                             \tag{1}
$$
若 $P_s\ne P_t$，右侧严格正。对 $P_0\ne Q$，特别有
$$
        c_{\mathbf1}=-\sum_{0<E_v\le d}c_v m_v<0,\qquad
                   \sum_{0<E_v\le d}
                       \frac{E_v}{3-E_v} c_v m_v>0 .                \tag{2}
$$
仅在 $X$ 上中心化点迹，不能将第一项按参考律也置零。常数项还满足
$$
       -\frac{c_{\mathbf1}}3=
        \lim_{L\to\infty}|D_L|^{-1}
             E_Q\log E_Q[e^{V_0(D_L)}\mid \mathcal C_L] ,             \tag{3}
$$
其中 $V_0$ 不含常数场，$\mathcal C_L$ 是立方边界迹。

## 体项与外部余项

先令 $L\ge 2$ 为整数，$s,t\le0$。对任一 $u\le0$，将[体场稿 (5)](volume.md)的局部对数密度导数写成
$$
    H_u^{D_L}=
      \sum_v c_v e^{\alpha_v u} O_v(\mathbf1_{D_L})+F_{u,L} .
$$
此处 $F_{u,L}$ 是 $D_L$ 外点迹积分给出 $D_L$ 资料后的条件均值，先对各有界外带作体积分，远端求和。第一项用到了[点迹表示 (2)](potential.md)在 $P_u$ 与 $Q$ 局部的共同实现。要证
$$
       \sup_{s\le0}\int_{-\infty}^0
                        E_{P_s}|F_{u,L}|\,du\le C L^2 ,             \tag{4}
$$
包括 $s=-\infty$ 的参照律。各有界域的函数均在共同满测集上使用，不要求整个外部的两份概率等价。

先取距 $D_L$ 至多 $C_0L$ 的外部整格立方 $U$，以单位长度计，$C_0$ 取大常数。按[一格比较 (1)](cube.md)，对 $D_L$ 的共同记录有从 $P_s$ 到 $P_u$ 的 $U$ 条件密度二次上盖。于是
$$
    E_{P_s}\left|E_{P_u}
       [\Theta_u(\mathbf1_U)\mid\phi|_{D_L}]\right|
           \le C\,\|\Theta_u(\mathbf1_U)\|_{L^2(P_s)}
           \le C' e^{(3-d)u}.                                      \tag{5}
$$
后一式由相同的有限本征场表示，固定单位格上的 $O_v$ 在 $P_s$ 下任意固定阶矩一致，见[边界涨落 (4)](boundary.md)。若 $U$ 离 $D_L$ 的距离为 $n\ge1$，也可将其中每个点迹投到半径 $n/4$ 的壳，对条件读数取上确界，得 $C n^{-3}$。此上盖原先在 $P_u$ 的局部律下，按局部等价可传至 $P_s$。二次插入和有界壳替换的相容性由体场稿的构造即得，因为这时插入和所给记录分离。故按距离分层，每层至多 $C L^2$ 个立方，在 $u$ 上的总费用至多
$$
       C L^2\left(1+\sum_{n\ge1}
                       \int_{-\infty}^0\min(e^{(3-d)u},n^{-3})\,du\right)
          \le C' L^2 .
$$

更远的外带以长度 $R=2^j C_1 L$ 分组，边界处的整格取整可并入首个带。由普通偶混合及点迹一次范数，条件均值上确界至多
$$
                      C (L/R)^{2\alpha}w(c e^u R).
$$
该式用实际尺度 $e^u R$ 的点迹，$\alpha>1/2$ 为磁滑动幂下界指数。$w$ 有界且在零端有正幂，故对 $u$ 积分至多 $C(L/R)^{2\alpha}(1+\log R)$，带和为 $O(1+\log L)$。合起来得 (4)。

## 熵的计算

按[密度路径](path.md)，从 $t$ 到 $s$ 对 $H_u^{D_L}$ 积分，便有
$$
     \log\frac{d\pi_s^L}{d\pi_t^L}
       =\sum_v\frac{c_v}{\alpha_v}
                       (e^{\alpha_v s}-e^{\alpha_v t})O_v(\mathbf1_{D_L})
                            +R_{s,t,L},\qquad
     E_{P_a}|R_{s,t,L}|\le C L^2\quad(a\le0).                       \tag{6}
$$
$\alpha_v>0$，故在 $-\infty$ 指数因子为零。对 $P_s$ 取平均并除以 $L^3$ 即得 (1)。一般 $L$ 由相对熵对限制的单调性在相邻整数间夹逼。正的有限参数可先平移共同对数长度，使两参数均不大于零，$L$ 亦按同一长度换元，再用 $E_v+\alpha_v=3$，得到同一公式。

若 $P_s\ne P_t$，存在一个固定有界立方上的事件，两概率相差 $\epsilon>0$。在 $D_L$ 内取固定大间距网格的平移副本，个数至少 $c L^3$。依次读出事件指示，给定此前读数后各自条件概率与原边际相差至多 $\epsilon/4$。这是由[远端图样比较](../../field/base.md)一次比较当前小块与其余全部远区，间距只需依赖 $\epsilon$ 与块的大小。故每一步二值条件概率至少相差 $\epsilon/2$，由 Pinsker 及熵链式法则得严格正的密度下界。

$\Theta_X$ 中心化给出 (2) 第一式的等号。将 (1) 分别用于 $s=-\infty,t=0$ 与反向即得两不等式。最后，由[条件律 (2)](gibbs.md)及熵链式法则，
$$
 \mathrm{Ent}(\pi_{-\infty}^L\mid\pi_0^L)
    =\mathrm{Ent}(Q|_{\mathcal C_L}\mid P_0|_{\mathcal C_L})
                  + E_Q\log E_Q[e^{V_0(D_L)}\mid\mathcal C_L] .
$$
这里 $E_Q V_0=0$。整数 $L$ 时，边界迹可从 $O(L^2)$ 个单位整格的内侧体场读出。由一格比较的矩界和链式法则，右边第一项是 $O(L^2)$。非整数 $L$ 时，取所有碰到边界及其一个单位宽度邻域的整格即可。按局部指数矩，各个固定 $L$ 的对数条件归一化可积，负部用 Jensen 下界。故有 (3)。

**范围**　(1) 是两份局部律的体相对熵密度。式 (3) 在给定边界后先取对数再平均，尚未把它换成无条件配分函数的压强。严格正性没有直接排除非零系数。
