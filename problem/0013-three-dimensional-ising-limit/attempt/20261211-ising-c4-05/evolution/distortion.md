# 给定底面时两段改场的对数混差

**条件证明，ising-c4-05。** 采用[半环正传递 (1)–(2)](../annulus.md)、[贴壁比较 (1)](../wall.md)、[两段相乘 (7)–(9)](../second.md)，以及 t13s [任意实场的端组赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[全尺度内外混合 (2)–(4)](../../20261211-tangent-uniqueness/fk/mixing.md)。沿用半空间 $H=\{x_3\ge1\}$、$u=(0,0,1)$、$z_N=(0,0,N)$、$\Sigma_s=H\cap\partial Q_s(0)$，最大范数。第一层水平位置 $i$ 的场 $h_i\in[-\beta_c,\beta_c]$ 任定。记
$$
 G_F(h)=\operatorname{Cov}_h(\sigma_u,F),\qquad
 W_N(h)= G_{\sigma_{z_N}}(h)/g_N .
$$
$F$ 是递增、非常数、有限支撑读数。以下只取 $\operatorname{supp}F$ 距原点至少 $R$，取 $1\le r\le R/C_0$。$G_F>0$，可在一条到有效站的有限路径上给定其它站，靠有限能与严格正键得出，再用 FKG。$C_0$ 可取充分大。所有常数不依赖读数和场。

取 $I=\{|i|\le r\}$、$O=\{|i|\ge R\}$，中间场固定，分别以 $a,b$ 表示 $I,O$ 上的实场。外端标记 $F,F'$ 均可随外场选择。则有一致 $\delta>0$ 使
$$
\boxed{\quad
 \left|\log\frac{G_F(a,b)G_{F'}(a',b')}
                    {G_F(a',b)G_{F'}(a,b')}\right|
       \le C (r/R)^\delta .
 \quad}                                                          \tag{1}
$$
内场 $a,a'$ 可任意，不要求逐点可比。特别，远端除改底图样外还可从一站换至另一站。这个结论比较同一格上的权重比，不声称两种缩放后权重本身趋同。

## 共同外图

取 $s=4^k t\asymp\sqrt{rR}$，$t\asymp r$，$t>r+2$ 且大于半环稿门槛。增大 $C_0$ 保证 $k\ge1$、$4s<R/2$。对给定 $a,b$，写 $\mu_{a,b}$ 为 $\Sigma_s$ 上边际，$w$ 为该壁记录，令
$$
 A_a(w)=E_{a,b}[\sigma_u\mid w],\qquad B_{b,F}(w)=E_{a,b}[F\mid w].
$$
两者递增。由分隔，前者与 $b$ 无关，后者与 $a$ 无关，并且
$$
                 G_F(a,b)=\operatorname{Cov}_{\mu_{a,b}}(A_a,B_{b,F}).
                                                                    \tag{2}
$$
取 $b_*$ 为 $O$ 全取 $\beta_c$，令 $l=d\mu_{a,b_*}/d\mu_{a,b}$。则 $l$ 递增且
$$
          \|l-1\|_\infty\le C (s/R)^\alpha=:\epsilon,\qquad
          0\le \nabla_i l\le
                  C\epsilon\,\frac{\nabla_i B_{b,F}}
                                       {\operatorname{osc} B_{b,F}} .
                                                                    \tag{3}
$$
这里 $\alpha>0$ 可取全格上幂指数，$\nabla_i$ 为一站由负至正的整差。

先将外场只在有限子集升至 $b_*$。此时 $l$ 是递增外权 $\exp(\sum_{i\in O}(b_{*,i}-b_i)\sigma_{i^+})$ 给定 $\Sigma_s$ 的条件均值除以总均值，$i^+=(i,1)$。振幅上盖来自所引端组赔率，已在场 $b$ 的同一模型中计算。$l,B_{b,F}$ 均由同一 $K_s$ 把 $\Sigma_{4s}$ 上的递增函数送近。若 $l$ 非常数，[半环 (1)](../annulus.md) 给两份梯度的比在所有正翻边上可比。把梯度沿全负至全正的路径相加，得到 (3) 末式。$l$ 为常数时自动成立。有限集耗尽后，半空间任意有界实场的远边影响由实场比较及临界零磁化一致消失，有限壁上各图样有正概率，故 (3) 保留。

缩写 $B=B_{b,F}$，$m=\mu_{a,b_*} B$。由 (3)，
$$
     |\nabla_i[(l-1)(B-m)]|\le C\epsilon\nabla_i B.
$$
$C\epsilon B\pm (l-1)(B-m)$ 都递增。在 $\mu_{a,b}$ 下与 $A_a$ 用 FKG，由 (2) 得
$$
 \operatorname{Cov}_{\mu_{a,b_*}}(A_a,B)
     =\operatorname{Cov}_{\mu_{a,b}}(A_a,l(B-m))
     =G_F(a,b)[1+O(\epsilon)].                                    \tag{4}
$$
这里有一阶相对误差，即使 $G_F$ 自身比 $\epsilon$ 小得多也适用。

## 外读数向内传递

(4) 左边等于在模型 $(a,b_*)$ 中将 $\sigma_u$ 与 $B(\Sigma_s)$ 作协方差。给定 $\Sigma_t$，$B$ 的预测为 $K_{t,s}B$，该传递完全不读 $a$。同理可用 $B'=B_{b',F'}$。两份预测均非常数。[半环 (2)](../annulus.md) 给其单边梯度比全落在 $[c,c(1+C(t/s)^\gamma)]$，$c>0$ 可以依赖两种外数据。对 $a,a'$，把 $\Sigma_t$ 上的函数与 $\sigma_u$ 作协方差都在递增锥上非负。故两种内数据的协方差比也分别落在同一区间，交叉相除后 $c$ 消去。由 (4) 得 (1)，可取 $\delta=\min(\alpha,\gamma)/2$。

## 固定倍率的壳改动

对每个固定 $L>1$，若 $h,h'$ 只在 $d<|i|\le Ld$ 不同，且 $C_L d\le R$，则
$$
        |\log G_F(h)-\log G_F(h')|\le C_L.                         \tag{5}
$$
将 (1) 用于内半径 $Ld$，两份外数据取同一场、$F$ 与 $\sigma_{z_R}$，只须证 $W_R(h)\asymp_L W_R(h')$。[两段相乘 (9)](../second.md) 给
$$
           W_R(h)\asymp a_u^h(\lfloor c n\rfloor)V_h(n,R)/g_R
                     \qquad(n\le R/32).
$$
取 $n$ 为大于 $2Ld$ 的固定倍径且 $c n<d$。这里允许把 $c$ 改为依赖 $L$ 的小常数，因[贴壁 (1)](../wall.md)及 Harnack 允许固定倍数变动。右侧两因子都不读变动区域。有界小 $d$ 可先取固定充分大的 $n$，第一项在固定半径下由有限能量和有界路有一致的正下界，第二项仍不读变动区。此法也允许把包括原点在内的整个固定小盒改场。

同样地，(1) 对 $a_u^h(N)$ 也成立，$N\ge R$。确实，它等于 $\sigma_u$ 与
$$
    \frac{\mathbf1_{\{S_u(N)\equiv+\}}}{P_h(S_u(N)\equiv+)}
       -\frac{\mathbf1_{\{S_u(N)\equiv-\}}}{P_h(S_u(N)\equiv-)}
$$
的协方差。先对分母固定在一份内场下使用 (1)。任意改变 $I$ 的场相当于用非负内权倾斜，远事件概率只改变相对 $O((r/R)^\alpha)$，由任意场的端组赔率。两项协方差同号，因此分母恢复时仍是相对误差。取 $R$ 的小固定倍即可避开 $S_u(N)$ 关于 $u$ 居中的一格偏移。相应的 (5) 也保留。
