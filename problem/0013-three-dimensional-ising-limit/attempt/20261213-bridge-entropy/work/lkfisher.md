# 迟时 boost 约束整个光面测量的 Fisher 信息

用[联合谱稿 (4)–(6)](lklaw.md)的光面概率 $P$、$b$ 正紧带及单位高斯测试 $x$。加用[曲率条件 (1)](kktrace.md)时，要求上游应力谱和 Tomita 双代表在使用的表示成立，允许采用有限对数段直积分。所有结果保留候选状态。以下测量是对同一次光面联合谱取样作后处理，无须事先构造 [Markov 映射](kkmarkov.md) 的可逆实现。

## 1　与仪器数无关的对数界

取实光滑紧支 $g$，在紧时间段 $I$ 上 $1-tg''$ 一致为正。用[紧支中线](kkcompact.md)的几何取 $T_t=(\mathrm{id}-t g')^{-1}$，本篇 $T_t$ 为该稿变换的逆。取任意有限表有界光滑剖面 $f_i$，各阶导数有界，令
$$
     S_t(P)=\left(\int f_i(T_t(y))dP(y)\right)_{i=1}^m,
       \qquad \sup_y\sum_i |f_i'(y)|^2\le1.
$$
在 $P\sim\mu_x$ 后报告 $L=S_t(P)+\delta Z$，$Z$ 是独立标准 $m$ 维 Gaussian，$0<\delta\le1$。记其密度 $p_t$，实际 Fisher 信息 $I_\delta(t)=\int |\partial_t\log p_t|^2p_t$。则
$$
          \boxed{\quad \sup_{t\in I} I_\delta(t)
               \le C_{x,g,I}\log(2/\delta).\quad}                    \tag{1}
$$
常数不含 $m$，也不含各个剖面的高阶导数或支撑大小。可取一份可数表使无噪声联合读数确定整个 $P$，例如将可数稠密的紧支窗逐个乘小正数，使导数平方和一致受控。对可数个独立噪声，信息按有限前缀的上确界读。

**证明。** 令 $h_t=g\circ T_t-t(g'\circ T_t)^2/2$，它恰是中线稿的剖面，直接求导得
$$
      h_t'=g'\circ T_t,\qquad
      \partial_t T_t=T_t'h_t',\qquad
      D_{h_t} S_t=\partial_t S_t .                                 \tag{2}
$$
整个证明也适用于满足后两式的任意 $T_t,h_t$，要求 $T_t'$ 一致有界，$h_t$ 是共同紧支的光滑有界族。例如可取 $g'$ 的自治流，$h_t=g$。由紧支中线稿的饱和公式与本篇微分的同源性，这里与中线方程测试的是同一枚 $K_{h_t}$。

固定 $t$，记 $q=\partial_t\log p_t$，求导时冻结此测试。条件期望给
$$
       q(L)=\delta^{-1}\mathbb E[Z\cdot\partial_t S_t(P)\mid L].
$$
故 $\|q\|_{L^4(p_t)}\le 3^{1/4}\delta^{-1}\sup_P|\partial_t S_t(P)|\le C/\delta$，没有维数因子。令 $F(P)=\mathbb E_Z q(S_t(P)+\delta Z)$，则
$$
 \begin{aligned}
     I_\delta(t)&=\int D_{h_t}F\,d\mu_x,\\
     \|Fx\|&\le\sqrt{I_\delta(t)},\qquad
       \|F^2 x\|\le C\delta^{-2},\\
     \int |\nabla F|^2\,d\mu_x&\le C\delta^{-2}I_\delta(t).
 \end{aligned}                                                       \tag{3}
$$
第一式是对 $\mathbb E q(L)$ 只微分报告律。末式把位置导数移到 Gaussian 核，取 $w(y)=((f_i'\circ T_t)T_t')(y)$，用
$|\mathbb E_Z[(Z\cdot w(y))q(L)]|^2\le |w(y)|^2\mathbb E_Z q(L)^2$。由于每张有限表上均值有界，$q$ 有至多线性增长，卷积后在均值值域光滑，故可用联合谱稿的图公式。

由该稿 (4)，
$$
          \|(1+a)^{1/2}Fx\|\le C\delta^{-1}(1+\sqrt{I_\delta(t)}).
$$
用[单带界 (1)–(2)](kklog.md)于 $Fx/\sqrt{I_\delta(t)}$，在 $I_\delta(t)\ge1$ 时右侧图至多 $C/\delta$。结合 (3) 即得 (1)。这里使用了分数阶估计以外的单带改进。若只用 02 四分之一阶，则联合谱稿 (6) 同样给 $I_\delta(t)\le C_p\delta^{-4p}$，$1/4<p<1/2$。

## 2　直接读出迟时波的必要代价

再加[迟时波 (1)–(3)](kkorbit.md)的略强矩条件。固定 $t$ 及该处的 $h=h_t$。令 $x$ 为高斯测试 $u=A\Omega=D'\Omega$ 的 $b$ 带投影再归一。取真空波稿的 $\chi=1$ 于 $[1,2]$，$U_r=e^{irB}$，$J_\delta=\lceil 2\log_2(2/\delta)\rceil$。有
$$
          I_\delta(t)\le C\left(1+
           \sum_{j=0}^{J_\delta}
              \|(D'-A)U_{j\log 2}\xi_{h,\chi}\|^2\right).           \tag{4}
$$
确实在 $a\le 2^{J_\delta}$ 上按二幂带平方相加，对每带用迟时波公式，$b$ 投影只会减小范数，幂小余项可和。在更高带用单带界和
$\|\mathbf1_{a>R}v\|\le R^{-1/2}\|\sqrt a v\|$ 逐带求和，取 $v=Fx/\sqrt{I_\delta(t)}$ 且 $I_\delta(t)\ge1$，高带费用至多 $C2^{-J_\delta/2}/\delta\le C$。代回 (3) 即得 (4)。

所以若某种同预算的仪器设计沿 $\delta_j\downarrow0$ 真能取得 $c\log(1/\delta_j)$ 的信息，则同一枚应力波的迟时范数在对应前缀内必须以正比例超过一固定正数。这里用到了该范数本来一致有界。这个方向能从联合谱的实际统计下盖排除一阶可和。反过来，若该范数只趋于零，也已排除所有这种正斜率。没有得到一般的反向下盖。

## 3　能恢复多少尺度信息

令 $t$ 在非退化区间 $I$ 上均匀，记 $\bar p$ 为混合密度。以自然对数计，单次报告的互信息满足
$$
      \mathbb I(t;L)\le
          \log\left(1+|I|\sqrt{\sup_t I_\delta(t)}\right)
          \le C+\tfrac12\log\log(2/\delta).                       \tag{5}
$$
事实上对每个报告 $z$，$\sup_t p_t(z)\le\bar p(z)+\int_I|\partial_t p_t(z)|dt$。右端对 $z$ 积分至多 $1+|I|\sqrt{\sup I_\delta}$。在联合律下对 $\log(p_t(L)/\bar p(L))$ 用 Jensen 即得。可数表用有限前缀的单调极限，或对有限可测划分以柱事件逼近。这在可数表完全识别 $P$ 时仍成立。

更直接地，任意估计量 $\widehat t(L)$ 和 $\eta>0$ 都有
$$
     \Pr\{|\widehat t-t|\le\eta\}
        \le \frac{2\eta}{|I|}\left(1+|I|\sqrt{\sup_t I_\delta(t)}\right).
                                                                    \tag{6}
$$
对每个报告只在允许的时间段上积分密度即可。对可数表，先用有限前缀逼近有界估计量，容差放宽后取极限。特别在曲率条件下，若 $\eta=o((\log(1/\delta))^{-1/2})$，任何恢复的成功率都趋于零。

取 $g(y)$ 在指定区间上等于 $y^2/2$，外部光滑截断。对 $g'$ 的自治流，凡仪器的支撑及整个时间窗内所需的逆像都在该区间内，则所报告的 $f_i(T_t(y))$ 与 $f_i(e^ty)$ 处处相同。故 (5)–(6) 适用于**任意固定有限视野内的真实径向倍率**，可以在该视野内同时读取一组完全确定限制测度的窗。常数尚未对视野半径一致。

这里的参数是光面横坐标的形变，不等同于已经实现整个磁网的 RG 作用。估计允许信息无界地缓慢增长，且仅控制交换读数，未控制联合谱重数中的波函数。因此它本身既不保证固定正时间的 [中线通道](kkcompact.md) 非退化，也未给出 C。
