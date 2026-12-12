# 球内相对熵减去半份球面相对熵

沿用[低维势](gibbs.md)、[局部密度矩](boundary.md)、[熵密度](entropy.md)及[球面传递](../../radial/space.md)的候选输入。取实际切线 $X$，其短距归一极限为有尺度律的 $Q$，磁维数 $\Delta$。设 $w(u)=O(u^{3-d})$，$0<d<3/2$。以 $P=P_0$ 表 $X/A$ 的律，$P_s$ 表 $e^{s\Delta}(X/A)(e^s\,\cdot)$ 的律，故比较时两律使用同一份短距单位。

## 结论

取 $B_R$ 为原点球，$\mathcal G_R$ 表球面的全部任意薄壳交资料。用
$$
 \begin{aligned}
    D_{\rm in}(R)&=\mathrm{Ent}(P|_{B_R}\mid Q|_{B_R}),\\
    D_{\rm bd}(R)&=\mathrm{Ent}(P|_{\mathcal G_R}\mid Q|_{\mathcal G_R}),\\
    s_*&=\lim_{L\to\infty} L^{-3}
                     \mathrm{Ent}(P|_{(0,L)^3}\mid Q|_{(0,L)^3}).
 \end{aligned}
$$
局部等价保证两种完备资料一致，全部量有限。定义
$$
       \boxed{\qquad
          \Phi(R)=D_{\rm in}(R)-\tfrac12 D_{\rm bd}(R)-s_*|B_R| .
       \qquad}                                                     \tag{1}
$$
则 $\Phi(R)\to0$ 当 $R\downarrow0$，且 $\Phi$ 不减。若 $P\ne Q$，对任何 $0<R_1<R_2<\infty$ 有**严格**的 $\Phi(R_2)>\Phi(R_1)$。

这里的 $s_*$ 是从 $P$ 到 $Q$ 的熵密度，与[无条件压强](pressure.md)所用反方向熵密度一般不同。式 (1) 比较一条流和自己的短距固定点。尚未给出长距离上 $\Phi(R)$ 的有限极限，亦未据此在不同固定点间排序。

## 球面两侧的因子

设 $v$、$c_v$、$\alpha_v=3-E_v$ 同[点迹表示](potential.md)，这次把 $v=\mathbf1$ 的项也放入
$$
        L_s(D)=\sum_v\frac{c_v}{\alpha_v}e^{\alpha_v s}
                                            O_v(\mathbf1_D) .
$$
于是 $\partial_s L_s(D)=\Theta_s(\mathbf1_D)$，且
$$
               E_P L_0(B_R)=s_*|B_R|                               \tag{2}
$$
由[熵密度 (1)](entropy.md)取 $s=0,t=-\infty$。令 $\sigma=Q|_{\mathcal G_1}$。按 $Q$ 的单位伸缩把 $\mathcal G_{e^s}$ 同一化到 $\mathcal G_1$，记这份记录为 $\xi_s$。在 $Q$ 下它是平稳、可逆的 Markov 过程，转移 $S_t=e^{-tD}$，只需有限维联合律。设
$$
    n_s=\frac{d\mathcal L_P(\xi_s)}{d\sigma},\qquad
    h_s= E_Q[\exp L_s(B_1)\mid\mathcal G_1],\qquad
    g_s=n_s/h_s.
$$
$Q$ 的球面分隔和[条件律 (2)](gibbs.md)给
$$
 \frac{dP|_{B_{e^s}}}{dQ|_{B_{e^s}}}
                     = e^{L_0(B_{e^s})} g_s(\xi_s).                \tag{3}
$$
确实，在一个更大的立方上，密度由内部指数和依赖立方边界的因子组成。$L_0$ 在球面上没有残项，可将球内及球外的两部分分别从自己的开区域逼近。给定 $\mathcal G_{e^s}$ 后，立方边界和球外因子都在另一侧，故内侧密度条件化后由指数本身归一即可。球面资料在 $Q$ 下属于两侧，[体场局部等价](volume.md)将这些版本传到 $P$。再用 $n_s$ 即得 (3)。

由 (2)–(3)，
$$
               2\Phi(e^s)=\int n_s\log(g_s/h_s)\,d\sigma .           \tag{4}
$$
在任意紧时间段内，三份正因子及其倒数在每个有限 $L^p(\sigma)$ 中一致有界。确实 $n_s$ 是给出球面资料后某个更大固定立方密度的条件均值，用[局部密度矩](boundary.md#用于-gibbs-密度)及 Jensen。$h_s$ 及其倒数由本征场指数矩及 Jensen 即够。各上盖对 $s\le0$ 亦一致，给定任意有界上端同理。$P_s$ 在固定盒内按总变差趋于 $Q$，故 $n_s\to1$ 于 $L^1(\sigma)$，$h_s\to1$ 亦成立。于是 (4) 给出零端极限。

## 各因子的导数

在任一紧段，$n_s,h_s$ 分别关于 $s$ 在全部有限阶 $L^p(\sigma)$ 中局部绝对连续。对 $n_s$ 用[体场导数 (5)](volume.md)，先在较大立方上取对数导数。近项按 $P_s$ 有任意固定阶一致矩，由有限本征场表示及局部密度矩。远项有共同上确界。故密度本身的导数在 $Q$ 的任意固定阶 $L^p$ 中有共同上盖，用条件均值即传至 $n_s$。对 $h_s$ 直接微分指数，仍用指数矩。于是 $\log h_s,\log g_s$ 也在这些空间中局部绝对连续。可先取严格正的密度路径版本，见[路径 (1)](path.md)，或先对正因子加 $\epsilon$ 再取极限，导数用逆矩与 Hölder 控制。

因 (3) 和点迹中心化，
$$
   \int n_s\,\partial_s\log h_s\,d\sigma
       =E_{P_s}\Theta_s(\mathbf1_{B_1})=0 .
$$
$\int \partial_s n_s\,d\sigma=0$ 给 $g_s$ 的相同结论。因此
$$
       2\frac{d}{ds}\Phi(e^s)
                         =\int (\partial_s n_s)\log(g_s/h_s)\,d\sigma
                            \qquad\text{几乎处处}.                 \tag{5}
$$

## 薄球环对反演的相对熵

对 $a<b$，取开球环 $e^a<|x|<e^b$ 的体场及两个端面的全部球面记录。记 $P_{[a,b]}$ 为该限制，$\mathcal J$ 为半径 $\exp((a+b)/2)$ 的球反演，连同磁维数 $\Delta$ 的权。$Q$ 在环上保持，$\mathcal J$ 将同一化后的两端记录互换，因为[径向空间 (2)](../../radial/space.md)前的球反射在球面资料上恒等。写
$$
               E(a,b)=\mathrm{Ent}(P_{[a,b]}\mid
                                          \mathcal J_*P_{[a,b]}) .
$$
由 (3) 先用大球，再将小球内部积掉，环密度正是
$$
             h_a(\xi_a)\,g_b(\xi_b)\,
                      \exp L_0(B_{e^b}\setminus B_{e^a}).
$$
因此在固定紧时间段内，
$$
     E(a,b)= \int(n_b-n_a)(\log g_b-\log h_a)\,d\sigma
                            +O((b-a)^2).                            \tag{6}
$$
最后一项是两份环势之差在 $P$ 下的均值。令 $m_v=E_P O_v(\mathbf1_{(0,1)^3})$，则由[标量场的样本换元](sphere.md#圆球上的样本换元)及局部等价，恰为
$$
       4\pi\sum_v\frac{c_v m_v}{\alpha_v}
           \int_a^b e^{3t}\left(1-e^{\alpha_v(a+b-2t)}\right)dt .
$$
常数场亦适用。对每项用区间长度与括号的上盖即得所用余量。没有先把 $P$ 当成球反射正律。

取任意分割 $a=t_0<\cdots<t_N=b$，网格宽度趋零。由前节的二次空间连续性、导数的可积性与 (5)，(6) 给出
$$
   \boxed{\quad
        \lim\sum_{i=0}^{N-1} E(t_i,t_{i+1})
                     =2[\Phi(e^b)-\Phi(e^a)]\ \ge0 .
   \quad}                                                            \tag{7}
$$

## 等号迫使球面记录不动

取实有界球面读数 $F=S_\epsilon G$，$G\in L^2(\sigma)$、$\epsilon>0$。此类读数张成稠密集。$DF$ 亦有界，因可先在半个时间 $\epsilon/2$ 上用谱定理，再用剩余半段的有界转移核。对任意上述分割，写 $\Delta_i F=F(\xi_{t_{i+1}})-F(\xi_{t_i})$。有
$$
                       \sum_i E_P(\Delta_i F)^2\le C_{a,b,F}.       \tag{8}
$$
先在 $Q$ 下，平稳性与半群给 $\sum_i E_Q(\Delta_i F)^2\le 2(b-a)\langle F,DF\rangle$。给出截至 $t_i$ 的球内资料，$\Delta_i F$ 的条件均值为 $S_{t_{i+1}-t_i}F-F$，上确界至多 $\|DF\|_\infty(t_{i+1}-t_i)$。于是 $\sum_i F(\xi_{t_i})\Delta_i F$ 的可预测部分一致有界，鞅差部分的二次范数一致有界，由鞅差正交和上面的二次增量和即得。利用
$$
       \sum_i(\Delta_i F)^2
             =F(\xi_b)^2-F(\xi_a)^2-2\sum_i F(\xi_{t_i})\Delta_i F
$$
得其左侧在 $L^2(Q)$ 中一致有界。整个分割的记录都在同一稍大球内，由局部密度的二次矩和 Cauchy 即得 (8)。无需预设样本路径连续。

若 (7) 为零，在各段对两个反演方向用平方根密度差和 Cauchy。两份概率下的 $\Delta_i F$ 期望相反，二阶矩相同，且 Hellinger 距离平方不超过相对熵。故
$$
 |E_P F(\xi_b)-E_P F(\xi_a)|
       \le \left(\sum_i E_P(\Delta_i F)^2\right)^{1/2}
                       \left(\sum_i E(t_i,t_{i+1})\right)^{1/2}
        \ \longrightarrow\ 0 .
$$
对任意子段也有等号，故 $\xi_s$ 的律在整个 $[a,b]$ 上相同。

最后，任意有限组单位球面分离磁点的矩在缩放 $e^s$ 后乘磁权，其值对 $s$ 实解析，由[分离核界](../../stress/kernel.md)。这些矩由球面记录决定，因为线性面磁迹属于球面资料。后一句在圆球面可由两点核的局部可积性直接证明，先取两侧的法向近似单位，同一固定面片上每对层的 $|x-y|^{-2\beta}$ 上盖可积，故在二次空间有共同极限。分离面窗按 Wick 上盖传递全部矩，再以小窗趋点即可。因此上述矩在所有实 $s$ 上相同，短距极限给出与 $Q$ 一致。将大半径圆球的一片平移到固定平面附近，令半径趋于无穷，得到任意共面分离磁点的矩均与 $Q$ 相同。再由 Wick 上盖和[单面恢复](../../../20261211-tangent-uniqueness/fk/single.md)，整场 $P=Q$。这证明严格性。

**核验边界**　本页只用球面传递的有限次联合律与两种局部概率的密度。没有把一般状态的熵差视为有限，也没有证长距离处的曲率项能被完全消去。
