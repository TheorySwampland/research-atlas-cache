# 两枚首根之间的正内积

这是对 t13w [余弦锥](../20261211-scale-rigidity/mirror/acute.md) 的一个单侧估计。用整枚复指数，尚未把翻号偶投影单独分出。下文以 $M(h)=E e^{iX(h)}$ 表零场磁化的特征函数，实窗上 $M$ 为实偶函数。有限图上的 $X(h)=\sum h_i\sigma_i$。

## 差窗

取非负非零窗 $f,g$。设 $M(sf),M(tg)$ 在 $0\le s,t<1$ 均正，端点允许首根。写
$$
 A(s,t)=M(sf-tg),\qquad F(s)=M(sf),\qquad B(t)=M(tg).
$$
任意有限零场铁磁 Ising 图上有
$$
 A(s,t)\ge F(s)B(t)\qquad (0\le s,t\le 1).
 \tag{1}
$$
在开矩形上，$K=A/(FB)$ 的两个一阶偏导及混合二阶偏导均非负。结论对无限体积自由耗尽以及真实切线也成立，只须相应矩及特征函数的传递。

真实切线上另调用 t13s 的[严格 Rayleigh 界 (1)](../20261211-tangent-uniqueness/field/rayleigh.md) 时，对非负非零实 Schwartz 窗，有依赖于场及两窗的 $c>0$ 使
$$
 A(s,t)\ge F(s)B(t)+c st\qquad (0\le s,t\le1).
 \tag{2}
$$
特别是两枚正窗各自调至首根后，$e^{iX(f)}$ 与 $e^{iX(g)}$ 已中心化，它们的复 Hilbert 内积严格为正。正交或成相反方向都不可能。

## 证明

有限图上记 $D=A A_{st}-A_s A_t$。由 [Camia、Jiang、Newman 的勘误引理 1](https://arxiv.org/html/2611.09151v1#Thmlemma1) 或 [t13s 删根公式 (6)](../20261211-tangent-uniqueness/field/simple-zero.md) 得
$$
 D(s,t)=\sum_{u,v} f_u g_v\sum_{U\supset\{u,v\}} w_{uv}(U)
           M_{G-U}(sf-tg)^2\ge0 .                                 \tag{3}
$$
权非负且与两窗无关，$\sum_U w_{uv}(U)=E\sigma_u\sigma_v$。在零点处用消去分母的恒等式。无限体积极限与切线只需 $D\ge0$，也可在给定 $s,t$ 传两阶混合导数。

只要 $A$ 在从原点到 $(s,t)$ 的矩形上为正，就有
$$
 \partial_s\partial_t\log K = D/A^2\ge0.
$$
两轴上 $K=1$，积分得 $K\ge1$ 及 $K_s,K_t\ge0$，再用 $K_{st}=K_sK_t/K+D/(AFB)$。若某个 $s,t<1$ 的矩形出问题，把它绕原点等比缩小，第一次触零以前 $A\ge FB$，而 $FB$ 在该闭矩形有正下界，矛盾。连续到端点得 (1)。

严格输入下 $D>0$ 对所有实 $s,t$ 成立。在 $s,t>0$ 且 $F B>0$ 的内部，由正积分得严格大于。若 $F B=0$，(1) 给 $A\ge0$。边内点的零必有一枚切向偏导为零，违反 $D>0$。右上角的零会使 $A_s,A_t\le0$，也矛盾。这证明所有 $s,t>0$ 时的严格差。

令 $L=(A-FB)/(st)$，用混合导数积分连续到两轴。原点值 $D(0,0)>0$。在 $s=0$ 且 $0<t\le1$，有 $L(0,t)=A_s(0,t)/t$。若 $B(t)>0$，可用 $(A_s/A)_t=D/A^2>0$ 和 $A_s(0,0)=0$。若 $B(1)=0$，则 $A_s(0,1)\ge0$，又 $D(0,1)>0$ 排除等号。另一轴同理。紧性得 (2)。

## 偶投影的缺口

写 $P=E[\sin X(sf)\sin X(tg)]$、$Q=E[\cos X(sf)\cos X(tg)]$，则 $A=Q+P$，而 $Q-P=M(sf+tg)$。上面的证明给 $Q-FB\ge-P$。要推出余弦锥内积非负还需 $Q\ge FB$。在和窗方向，(3) 中行列式变号，不可原样作下界。

[有限搜索](screen.cpp) 检查了 $\prod x_i\prod y_j$ 的指标全不同时 $K$ 的相应项。使用 $\tan x_i,\tan y_j$ 作坐标时这类项不变。对固定高温参数 $\tanh J_{uv}=k_{uv}/16$，零场相关 $m_A$ 用逐边卷积算出。各分母取逆也用子集卷积，奇数项为零。对不交集 $I,J$ 且 $|I|+|J|$ 偶，分子的系数为 $(-1)^{\lfloor |I|/2\rfloor+\lfloor |J|/2\rfloor}m_{I\cup J}$。运行时指定站数与试验数，检查两组各至少三标的项。八站 1500 次、十站 80 次没有检出超过脚本误差阈值的负值。浮点筛查没有证明力。
