# 所有闭柱、通量和图上压力的统一停留时间

**候选条件证明，ising-05。** 仍以[集合连续性 (A)](return.md)在非贫壁集成立为前提。使用[指定尺度 (1)](spacing.md)、[周期边界 (1)](period.md)、[闭柱 (4)–(6)](weak.md)、[图上压力 (1)–(4)](graph.md)及其输入。$\mathcal U$ 为单位环面上的归一上半连续闭柱全体，允许部分列为 $-\infty$。$\mathcal M$ 为质量 $c_0$ 的一切非负压力。令
$$
 \begin{aligned}
 d(X,Y)&=\sup_{u\in\mathcal U}|\mathcal C_X(u)-\mathcal C_Y(u)|
      =\sup_{\mu\in\mathcal M}|\mathcal C_X^*(\mu)-\mathcal C_Y^*(\mu)|,\\
 e(X,Y)&=\sup_{u\in\mathcal U}
       d_{\rm Pr}\big(\Pi_X(u)/c_0,\Pi_Y(u)/c_0\big) .
 \end{aligned}
$$
第一行的等号来自[共轭 (6)](weak.md)。第二行取柱尖图上概率测度的 Prokhorov 距离。两者均连续，由参数紧性及相应联合连续性。

## 结论

固定任意伸缩不变概率的支撑上一点 $Y$。所有这些支撑点对 $d$ 等价且 $d(T_tY,Y)=0$，因[单模板 (1)](return.md)对所有负洞都适用，按[周期极限](density.md)给所有周期值。于是存在有限 $p>0$，使
$$
  \boxed{\qquad
       \sup_X\int_{\mathbb R}
              \big[d(T_t X,Y)+e(T_t X,Y)\big]^p\,dt<\infty .
  \qquad}                                                          \tag{1}
$$
对每条轨道，括号在两个时间方向都趋零。这里不对 $X$ 和积分交换顺序。结论允许非恒定轨道有有限次大幅度的偏离。

## 一张粗糙壁换成一个有界模板

存在固定 $B,C$，使充分小的 $b>0$ 可取共同整数 $N=\lceil b^{-4}\rceil$，且
$$
     d(Z,Y)\ge b
       \quad\Longrightarrow\quad
     |q_{S_N Z}(v)-q_{S_N Y}(v)|\ge b^6,\qquad
                 \operatorname{Lip}(v)\le C b^{-B} .                \tag{2}
$$
右侧对某个支撑在单位方片内的 $0\le v\le1$ 成立，只用负洞。这里 $q_W(v)=B_W(v)/c_0$。

取 $d$ 的极大图。先以 $K=C_1\log(2/b)$ 截深，由[指数尾 (2)](tail.md)使损失至多 $b/8$。再用[闭柱收敛证明](weak.md)的最小 $L$-Lipschitz 上盖，柱集位移至多 $K/L$，容量误差至多 $C(K+1)(K/L)^\alpha$。取 $L=C b^{-B}$ 使总差额仍至少 $b/2$。设所得图向下深度为 $h$，周期延拓。令
$$
       H(x)=\min\big(h(x), K\,\mathrm{dist}(x,([0,N]^2)^c)\big)
$$
其中距离指到方片 $[0,N]^2$ 的补集的距离。它夹在内侧 $(N-2)^2$ 份和全部 $N^2$ 份的直接截取之间。由[周期边界 (1)](period.md)先在格上同样夹逼，后用[有号极限 (1)](../audit/variation.md)，对每个 $W$ 有
$$
       |B_W(H)+N^2\mathcal C_W(-h)|
                          \le C N K^2\log(2+N).
$$
这里外框两层的周期项另至多 $C N K$，已吸收。因 $N,K$ 的取值，$B_Z(H),B_Y(H)$ 的差至少 $bN^2/4$。以 $v(x)=H(Nx)/N$，换尺后除以 $c_0N^3$ 即得 (2)。其 Lipschitz 常数不超过 $L+K$。

## 每档可换读数

在[指定尺度 (1)](spacing.md)中允许 $n$ 个模板各不相同，每个支撑、幅度同上，Lipschitz 常数都不超过 $M_v\ge1$。另可选系数 $a_j=\pm1$。结论改成
$$
    \int\left|W-\frac1n\sum_j a_j q_{S_{s_j}Z}(v_j)\right|^2
             d\nu_Z^w\le C(\epsilon+L^2/n),
       \qquad L\le C\epsilon^{-C}.                                 \tag{3}
$$
相邻档所需对数间隔可以取
$$
     D=C\big[\log(2+M_0)+
                   n\log((2+M_v)/\epsilon)\big],
$$
$M_0$ 是初始 Lipschitz 壁的常数。这里 $L,C$ 与 $M_v$ 无关。

核对参数依赖。[一档 (2)–(3)](read.md)只需单模板平壁容量关于振幅的弦斜率在固定内段统一有界。它在较大闭段的振幅只依赖支撑、幅度，由[柱并 (2)](../hull.md)及[负洞 (1)](../cavity.md)即得。局部平片的相对误差不含模板的 Lipschitz 常数。因此 $m,L,\eta,\theta$ 仍只用 $\epsilon$ 的固定幂。[指定尺度稿](spacing.md)串接时 $C_v$ 可取 $C(1+M_v)$，$c_v$ 取其倒数的小固定倍，$D$ 只多上述对数项。每步仅使用本步模板，旧窗只用 Lipschitz 常数。在末段以 $W=\sum_j a_jY_j/n$ 展开，交叉项按绝对值上盖，得 (3)。

## 时间积分与压力

沿用[停留时间 (3)–(5)](return.md)的反证。对 $\{t:d(T_t X,Y)\ge b\}$ 取 $\epsilon=b^{24}$，$n=\lceil L^2 b^{-24}\rceil$，$M_v=C b^{-B}$。$n$ 及所需的对数间隔 $D$ 均由 $1/b$ 的固定幂上盖，$M_0$ 固定后只影响足够小的阈值。若时间集合长度没有统一多项式上盖，可在任意初始开集内固定 $M_0$ 后取任意小的 $b$、一条轨道 $X$ 及其 $n$ 个互距至少 $D$ 的时刻，按降序记为 $t_j$。由 (2) 取各自的 $v_j,a_j$，使
$$
           a_j[q_{S_N T_{t_j}X}(v_j)-q_Y(v_j)]\ge b^6 .
$$
用 $Z=T_T X$ 和 $s_j=N e^{t_j-T}$。对固定的头 $k$ 条参考切线和有限枚 $v_j$，由[共同极限 (2)](return.md)，取充分大的 $T$ 后各参考值 $q_{S_{s_j} Z_i}(v_j)$ 都离 $q_Y(v_j)$ 至多 $b^6/8$。在 (3) 的 $W$ 中减去 $n^{-1}\sum a_j q_Y(v_j)$，其余按[开集 (5)](return.md)用阈值 $b^6/4,3b^6/4$。均方误差 $O(b^{24})$ 给误判上盖 $O(b^{12})$，仍得到对一致绝对连续性的矛盾。故 $d$ 的总停留时间有统一多项式上盖。

最后
$$
                          e(X,Y)\le C d(X,Y)^{1/20}.                \tag{4}
$$
按[图上压力 (4) 后的夹逼](graph.md)，保持同一壁将 $X$ 换成 $Y$，两笔容量误差都至多 $d(X,Y)$，因为归一平移的常数相同。将该稿的 $\epsilon+|t|^\beta$ 换成此数即可。$d=0$ 时用唯一性。由 $d$ 的分层积分与 (4) 得 (1)。两端极限仍用轨道的统一连续模。

这尚没有证明 (A)，也没有把 $d=0$ 识别为任意非定常两条切线同律。
