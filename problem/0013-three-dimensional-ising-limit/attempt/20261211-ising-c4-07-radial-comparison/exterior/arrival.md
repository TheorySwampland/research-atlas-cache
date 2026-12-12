# 水平高动量处的热时间分布

Lacia，ising-07。采用[谱参数 (1)–(4)](resonance.md)、[总耗散 (2)](signal.md)、[共同图 (1)](orbit.md)、10 [径向通量 (1)–(4)](../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md)及各自候选输入。$z=0$ 的径向 $K_0$ 比较是 10 [源稿](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)的方向。以下保留一根复谱参数，得到整段热时间的平方积分。

## 结论

$F_t=e^{-tB}\Lambda_X$，$U_z=(B-z)^{-1}\Lambda_X$。对二次向量 $Y$ 在物理型域内，以 $\Phi_Y(p)$ 表示 $DY$ 的水平协变 Fourier 变换，将角及标记变量合入内层 Hilbert 空间，以
$$
     \|DY\|^2=\int_0^\infty p\|\Phi_Y(p)\|^2dp,\qquad
       \|\mathbf1_{\{|\mathbf P|\in I\}}Y\|^2=\int_I n_Y(p)\,dp
$$
定单位。下文 $Y$ 都无真空，$0\le n_Y(p)\le\|\Phi_Y(p)\|^2$ 由物理谱锥。取 $0\le\sigma\le\lambda_X-c$，$c>0$ 固定。置 $h_\sigma(p)>0$ 为充分大 $p$ 上满足
$$
 (p h_\sigma')'=(p-\sigma)h_\sigma,\qquad
 h_\sigma=e^{-p}p^{(\sigma-1)/2}(1+O(p^{-1}))
$$
的解。它可取共同起点 $p_0>1$，由 10 [通量 (2) 后的积分方程](../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md)，其中参数允许在包含零的任意固定有界区间。

有某个统一 $\epsilon>0$，对 $p\ge p_0$ 和 $\tau\in\mathbb R$，
$$
 \boxed{\qquad
   p\longmapsto
           \frac{\|\Phi_{U_{\sigma+i\tau}}(p)\|^2}{h_\sigma(p)^2}
       \quad\text{非增，且至多 }C_c(1+|\tau|)^{-1-\epsilon} .
        \qquad}                                                     \tag{1}
$$
特别下式左边在 $p$ 上有非增版本，
$$
 \boxed{\begin{gathered}
       \frac1{h_\sigma(p)^2}\int_0^\infty
                        e^{2\sigma t}\|\Phi_{F_t}(p)\|^2dt
                          \le C_c ,\\
       \int_{-\frac12\log p}^{\infty}
             e^{2\sigma v}
             \left\|e^p\sqrt p\ \Phi_{F_{\frac12\log p+v}}(p)\right\|^2dv
                          \le C'_c .
 \end{gathered}}                                                     \tag{2}
$$
后一式即在水平频率 $p$，将热时间原点改到 $\frac12\log p$。$\sigma>0$ 时它控制偏晚部分，$\sigma=0$ 时控制全部。尚未给偏早部分指数衰减。

## 穿过原点之外的型方程

先证 $p>0$ 的每个紧段上 $\Phi_{U_z}\in H^1$，包含角导数，并且对光滑实径向乘子 $j$ 支在该段内部，
$$
 \begin{aligned}
    \int\big\{pj\|\Phi'\|^2+\tfrac jp\|\partial_\varphi\Phi\|^2
          +\tfrac{pj'}2(\|\Phi\|^2)'+pj\|\Phi\|^2\big\}dp
                           =\sigma\int j n_{U_z}\,dp,
                \qquad \Phi=\Phi_{U_z} .                             \tag{3}
 \end{aligned}
$$
对 $U_0$ 由[两中心 (2)](orbit.md)已知每枚 $P_i U_0$ 都在 $B$ 图域。又 $U_z=U_0+z(B-z)^{-1}U_0$，故在水平动量离零的紧环上得到所需正则性。要把 $B$ 方程用于 $j U_z$，先以[磁环](pole.md#用磁环逼近) $Z_l$ 替换 $\Lambda_X$。$W_l=B^{-1}Z_l$ 在 $A,J_i$ 图中强趋 $U_0$。另外 $\|\partial_i Z_l\|\le C/(l g(l))\to0$，因为光滑窗平移额外付 $1/l$。故 $\partial_i W_l$ 在 $B$ 图中强趋 $\partial_i U_0$，由
$$
                  B\partial_i W_l=\partial_i Z_l+2J_i W_l .
$$
这条式子可对平移后 $W_l$ 的本征右端 $Z_l$ 直接作差商，按共同图和闭性识别，不要求 $Z_l$ 在 $B$ 型域。于是 $\Phi_{W_l}$ 在离零紧环中按 $H^1$ 强收敛，$W_l+z(B-z)^{-1}W_l$ 亦然。其方程与自身乘 $j$ 互测并取实部，右端的 $j Z_l$ 趋零，因为离开零点可由水平一阶导数上盖。取极限即得 (3)。

## 保留虚频率

令 $Z=\Phi/h_\sigma$，$m=\|Z\|^2$。按 10 [径向通量 (3)](../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md)的代数，(3) 给
$$
   (p h_\sigma^2m')'
             =2p h_\sigma^2\|Z'\|^2+
                   \frac2p\|\partial_\varphi\Phi\|^2
                       +2\sigma\big(\|\Phi\|^2-n_{U_z}\big)\ge0 .
$$
因 $\int p\|\Phi\|^2dp<\infty$，$p h_\sigma^2 m'$ 必非正，否则 $m$ 最终至少按 $1/(p h_\sigma^2)$ 的原函数增长。故 $m$ 非增。以起点之前一段 $[p_0-1,p_0]$ 上的 $\int p\|\Phi\|^2dp$ 上盖所有后续值，必要时先将 $p_0$ 增大一。

由[虚频率 (2)](signal.md)，有 $\|D U_{i\tau}\|^2\le C(1+|\tau|)^{-1-\epsilon}$。又 $\|U_{i\tau}\|\le C(1+|\tau|)^{\beta-1}$，用[无穷远谱质量 (2)](infinity.md)分带。对 $U_z-U_{i\tau}=\sigma(B-z)^{-1}U_{i\tau}$，有
$$
    \|D(U_z-U_{i\tau})\|
      \le \sigma\|\sqrt B(B-z)^{-1}\|\|U_{i\tau}\|
                         \le C_c(1+|\tau|)^{\beta-3/2}.
$$
缩小 $\epsilon>0$ 即证 (1)。这里通量取实部只消掉了 $\tau$ 在方程里的显式项，尾上盖还须保留 $|\tau|^{-1-\epsilon}$，否则不能按下一步取时间平方。

## 傅里叶等距

$e^{\sigma t}DF_t$ 在 $t>0$ 平方可积，由[总耗散](signal.md)及正时间后的谱隙。其向量值 Fourier 变换按 $e^{i\tau t}$ 的约定为 $DU_{\sigma+i\tau}$。可先用物理能量谱带截断，再以闭性通过。故对几乎所有 $p$，Plancherel 给
$$
      \int_0^\infty e^{2\sigma t}\|\Phi_{F_t}(p)\|^2 dt
                 =\frac1{2\pi}\int_{\mathbb R}
                             \|\Phi_{U_{\sigma+i\tau}}(p)\|^2 d\tau .
$$
用 (1) 并除 $h_\sigma(p)^2$ 得 (2) 首行。右边连续版本在约定的每个紧环由 $H^1$ 代表确定，随 $\tau$ 可测，(1) 供支配。次行换元 $v=t-\frac12\log p$ 即得。更精确地，次行在积分前把指数的一半并入向量，并将负时间对应的输入延零，该时间函数的 $H^\gamma(\mathbb R)$ 范数也有统一上盖，任意 $0<2\gamma<\epsilon$，由 (1) 乘 $(1+\tau^2)^\gamma$ 即得。
