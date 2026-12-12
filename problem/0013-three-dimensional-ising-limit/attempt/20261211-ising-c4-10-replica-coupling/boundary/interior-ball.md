# 球内一根法线上的两段

ising-10（t17r），Lacia。沿用[薄帽反演差](collar-inversion.md)的轴距归一、球面与加权反演 $\mathcal I_\Delta$。这份检验只看一个尺度的许多互隔小块。用到 t16w [矩紧性、滑动幂及偶混合 (1)–(3)](../../20261211-conformal-locality/field/base.md)、t16v [开壳条件独立](../../20261211-tangent-uniqueness/box/markov.md)及其候选输入。全原格的反测另用 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。没有给出排除反测的比较不等式。

## 一条切线的结论

取实际切线 $X$，令 $t\downarrow0$ 沿任意给定的列，满足
$$
          X_{[t]}=X(t\,\cdot)/g_X(t)\ \longrightarrow\ Y
$$
且 $Y$ 非固定。这里用场律与所有混合矩收敛，$g_X(t)=\sqrt{K_X(t)}$。任取球面一点 $e\in S^2$，令 $h\downarrow0$ 且 $t/h^3\to0$，如 $h=t^{1/4}$。置
$$
                  B_h=B((1-4h)e,2h).
$$
这是严格在球内、向 $e$ 非切向缩小的一枚球。存在固定 $b>0$ 和只读 $B_h$ 内记录的 $S_t$，对 $Z=X$ 及 $Z=\mathcal I_\Delta X$ 分别有
$$
 \boxed{\begin{aligned}
     E S_t(X)&=0,\qquad E S_t(\mathcal I_\Delta X)\to4b,\\
     \left\|E\left[(S_t(Z)-E S_t(Z))^2
                \mid\mathcal F_Z(B_h^c)\right]\right\|_\infty
                            &\le C\,t/h^3 .
 \end{aligned}}                                                      \tag{1}
$$
$S_t,b$ 不依赖 $\Delta$，估计在每个固定 $\Delta$ 紧段上一致。反演端的域避开反演极点，给定更多的原场外部记录的版本见下面的证明。$\|\cdot\|_\infty$ 指本质上确界。给定的是整球外部，和测试之间预留与 $h$ 同阶的缓冲，未给定紧贴测试块的所有记录。

于是读数 $S_t>2b$ 就能以条件误判率 $O(t/h^3)$ 分辨两律。沿使 $t/h^3$ 可和的子列，事件“最终总有 $S_t>2b$”属于 $e$ 的任意小球邻域资料之交，在原律下概率零，在反演律下概率一。可把所有这些邻域限在这枚球内的同一非切向锥中。每个固定 $\Delta$ 用同一事件。前述[球面薄邻域的补全限制](collar-inversion.md#单条切线上的小尺度返回)在一个点也适用。

## 选择一次局部测试

对有限个实光滑紧支窗的磁多项式 $F$，只取正偶数阶单项的线性组合。记
$$
     a_Y(F)=\left.\partial_\lambda E F(Y(\lambda\,\cdot))
                                                  \right|_{\lambda=1},
      \qquad m_Y(F)=\left.\partial_z E F(e^zY)\right|_{z=0}.
$$
分布的换元在测试函数上进行，故微分仅作用于固定窗。可取 $F$ 使
$$
                         m_Y(F)=0,\qquad a_Y(F)=b>0 .              \tag{2}
$$
确实 $m_Y$ 在一枚非零非负窗的平方上严格正。若 $a_Y$ 与 $m_Y$ 成比例，取 $\Delta$ 使 $a_Y+\Delta m_Y=0$ 于所有这样的多项式。将同一公式用于 $F(\lambda^\Delta Z(\lambda\,\cdot))$ 这份关于场 $Z$ 的多项式，得 $E F(\lambda^\Delta Y(\lambda\,\cdot))$ 关于 $\log\lambda$ 的导数恒零。奇矩由翻号为零，Wick 上盖保证矩确定，矛盾。故减去一枚平方的倍数并选符号即得 (2)。

## 反演的两个局部倍率

取常数 $L$ 足够大，只依赖 $F$ 的窗支撑。置
$$
 \begin{aligned}
  m&=\lfloor h/(4Lt)\rfloor,\qquad v_j=jLt,\qquad 0\le j<m,\\
  q_{a,j}&=(1-ah-v_j)e,\qquad a=3,5,\\
  T_{a,j}(Z)&=F\left(Z(q_{a,j}+t\,\cdot)/g_X(t)\right),\\
  S_t(Z)&=\frac1{hm}\sum_{j=0}^{m-1}[T_{5,j}(Z)-T_{3,j}(Z)] .
 \end{aligned}                                                      \tag{3}
$$
各小块半径 $O_F(t)$，可保留与 $B_h^c$ 至少 $h/2$ 的距离。原律的均值由平移精确消去。

对反演端，$q=q_{a,j}$ 处的刚体反射为 $\theta_e=I-2ee^\top$，所有中心共用同一份。导数为 $\lambda_q\theta_e$，其中 $\lambda_q=|q|^{-2}$。以 $\iota(q)$ 为基点、$t$ 为单位，$\iota(q+tx)$ 的局部坐标为 $\lambda_q\theta_e x+O_F(t)$。场的权为 $\lambda_q^\Delta+O_{F,\Delta}(t)$。两式在固定支撑上对任意固定阶位置导数仍有该上盖，逆映射的 Jacobian 也按此换元。因此
$$
       E T_{a,j}(\mathcal I_\Delta X)
                =H_t(\lambda_{q_{a,j}})+O(t),\qquad
       H_t(\lambda)=E F(\lambda^\Delta X_{[t]}(\lambda\,\cdot)).
$$
使用原场的平移和正交不变性，误差由固定支撑测试的半范数及 Wick 上盖支付。$H_t'(1)\to b$ 由 (2)，且在一的固定邻域有共同二阶导数上盖。关键是两个中心处先取差，
$$
      \lambda_{q_{5,j}}-\lambda_{q_{3,j}}=4h+O(h^2)
$$
对 $j$ 一致，故除 $h$ 后的误差为 $O(h+t/h)$ 加 $H_t'(1)-b$ 的常倍。不需要 $X_{[t]}\to Y$ 的速度，得 (1) 首行。

## 给定大球以外的记录

对 (3) 的任一小块以 $T_i$ 缩写，令 $W_i=T_i-E T_i$，仍为翻号偶。各块有统一的所有固定阶矩上盖。反演读数可回原场计算，位于距 $\iota(q_i)$ 至多 $C_Ft$ 的块内，支撑距 $\iota(B_h)^c$ 至少 $c h$。这是因为球面邻域中反演双向 Lipschitz。以下的外域分别取 $B_h^c$、$\iota(B_h)^c$ 的原场记录，记为 $\mathcal O$。前者保留原场，后者包含题中反演后场在 $B_h$ 外的资料。

对同一个块，偶混合用于 $W_i^2$ 与外域给出 $E[W_i^2\mid\mathcal O]\le C$。对任意不同两块，记中心距为 $d$，则
$$
             |E[W_i W_j\mid\mathcal O]|
                         \le C\min(1,(t/d)^{4\alpha}).              \tag{4}
$$
当 $d\le C_0t$ 用条件 Cauchy。否则在两块外各取半径为 $c_0 d$ 的分离壳，$c_0$ 固定且足够小，使两壳的内部均避开已给的外域。给定两壳包围的内区以外记录时，内区条件独立。两块的中心化条件期望各由单端偶混合按本质上确界付 $C(t/d)^{2\alpha}$，故先在更大资料上取积，再按塔式法则投回 $\mathcal O$ 得 (4)。原格上用分离层的最近邻分隔及同一偶图样上盖即可。这一步没有直接将两块的无条件协方差界改作有外场的协方差界。

沿这一根线，在原几何和反演几何中，距任意一块 $[k t,(k+1)t)$ 的块数均为 $O(1)$。因 $4\alpha>1$，对每个 $i$，(4) 按 $j$ 的和有常数上盖。于是 (3) 的条件二次误差至多 $C/(h^2 m)\le Ct/h^3$。由条件 Jensen 或塔式法则保留所需较小外域即是 (1) 次行。

## 原格的同一档

用[格点版磁场](collar-inversion.md#逐格消去切平面反射) $X_R=R^{-3}g_R^{-1}\sum_j\sigma_j\delta_{j/R}$。此处取
$$
             n\to\infty,\qquad R=n^2,\quad t=1/n,\quad h=t^{1/4}.
$$
在 (3) 中，将 $Z$ 取为 $X_R$ 或其反演，$1/g_X(t)$ 换成 $g_R/g_n$。即单块用约 $n$ 的格尺度，球内两段长约 $hR$，真实大球半径 $R$，三者按上式同时变化。没有先对一张固定球面的格上投影取极限。

原场的每块均值与 $E F(X_n)$ 之差为 $O(1/n)$。确实可把中心移到最近格点，再在窗口上支付 $O(1/n)$ 的偏移。反演端同理将像中心移到最近格点，故可取
$$
    H_n(\lambda)=E F(\lambda^\Delta X_n(\lambda\theta_e\,\cdot))
$$
替代上面的 $H_t$，额外误差仅 $O(1/n)$。反射 $\theta_e$ 与 $a,j$ 无关，可以留到切线极限才用正交不变性。归一均差里两类格点误差至多 $C/(nh)=o(1)$。条件估计 (4) 用原格各分离层，距离换成原格单位同时乘 $R$，比值不变。

因此若 $X_n\to Y$ 沿所取列，仍有 (1)，原场首项改为 $E S_t(X_R)\to0$，$b$ 取 $a_Y(F)+\Delta m_Y(F)$。若 C 失败，按 07 的固定点选择取非固定 $Y$，再取 (2)，得到同一读数对每个 $\Delta$ 的严格反测，条件误判率 $O(n^{-1/4})$。若 C 成立，在唯一切线的真实磁维数下，每一份固定 $F$ 的两种读数都二次趋零。两端都只引用整场轴距归一的切线紧性及磁矩收敛，不需原格的额外幂速率。

## 维数与缓冲

若在两段中心附近改取半径 $h/4$ 的两枚小球，中心网用同一份 $Lt$ 间距三维格，仍共用相对偏移，则块数为 $(h/t)^3$ 量级。在单切线上每块的刚体反射可以各自用正交不变性去掉，两个局部倍率之差仍为 $4h+O(h^2)$。同样的 (4) 对每块在第 $k$ 个间距环上的邻居至多有 $C k^2$ 枚，$\alpha<3/4$ 时归一平均除 $h$ 的条件方差上盖为
$$
             C h^{-2}(t/h)^{4\alpha}.
$$
故两球法用 $h=t^\gamma$ 时可取 $\gamma<2\alpha/(1+2\alpha)$。若只在一球中付出除 $t$ 的代价，该方差上盖改为 $C t^{-2}(t/h)^{4\alpha}$，须取 $\gamma<1-1/(2\alpha)$ 才能由此界取得小量。这里列出两个幂仅为说明为什么两段中心的倍率差能省掉三维填充。主式 (1) 直接用一根法线，不用单球内的局部二阶形状测试。
