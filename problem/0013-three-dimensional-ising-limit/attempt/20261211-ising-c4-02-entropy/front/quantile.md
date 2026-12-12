# 一条切线上的累积概率

Lacia，`ising-02`。在三维临界最近邻自由态的任意实际磁切线 $X$ 上，取轴距一二点为一。写 $p$ 为光线内部位置概率，质心为零，$\Lambda^2=p(x^2)$。采用[无原子 (1)](../infinite/exclude.md)的[逐扇区前提](../infinite/scope.md)、[质量型 (1)](../review/internal.md)、[磁源消去 (2)](variance.md)、t16w 的[转动 (1)、(3)](../../20261211-conformal-locality/marginal/rotation.md)及[低频剖面 (2)、(6)](../../20261211-conformal-locality/marginal/central.md)。保留各项的候选状态。后两稿的版本依次为 `27aa7f562e00`、`46673e271121`。

**勘误**　08 指出原转动 (2) 的单频证明少一份质量。本文只用其 (1)、(3) 的链式和图核。磁列所需的光滑紧窗及 Schwartz 窗图改用[任意横窗 (1)](../pencil/profile.md)的主证，低频窗也可直接用[环带 (1)](../isolate/ring.md)。

记 $u=J[(m^2+z)^{-j}]$，$j$ 为固定正整数，$z$ 属于固定正紧段。以 $E$ 表 $u$ 诱导的位置谱积分，不除以 $\|u\|^2$。设
$$
       F(y)=p((-\infty,y]),\qquad Q(t)=\inf\{x:F(x)\ge t\},
                          \qquad 0<t<1 .
$$
无原子保证 $F$ 连续，$F_*p=dt|_{[0,1]}$，$Q_*dt=p$。以下读数允许 $p$ 为奇异连续概率。

## 两团之间

取三段互相有正间隔的有界闭区间 $I_-<I<I_+$，$b>0,\ L<\infty$ 固定。令
$$
       \mathcal E=\{p(I_-),p(I_+)\ge b,\ \Lambda\le L\}.
$$
则对任意 $1\le q<\infty$，有
$$
 \boxed{\quad
  E\left[\mathbf1_{\mathcal E}\int_I \mathbf1_{\{F(y)\in dt\}}\,dy\right]
       =\rho(t)\,dt,\qquad \|\rho\|_{L^q(0,1)}\le C_q .
 \quad}                                                             \tag{1}
$$
常数对 $X,z$ 一致。因而在 $\mathcal E$ 内，若存在 $I$ 中长至少 $d$ 的无质量开段、其左侧总概率属于给定长度 $\tau$ 的窗，则事件的谱质量至多 $C_\lambda \tau^\lambda/d$，$0<\lambda<1$。允许换为该段上所有 $F(y)$ 都属于此窗。结论对 $y$ 作了 Lebesgue 积分，不把 $p(dy)$ 代进去。

用下述光滑乘子 $a(p)\in[0,1]$、$\chi\in C_c^\infty$，满足 $a=1$ 于 $\mathcal E$，$\chi\ge\mathbf1_I$。将 (1) 的两指示换为 $a(p),\chi(y)$，所得正测度
$$
    \nu(dt)= E\left[a(p)\int\chi(y)\mathbf1_{\{F(y)\in dt\}}\,dy\right]
$$
支在 $(0,1)$ 内固定紧段。更精确地，按单位周期读有
$$
             \boxed{\quad \|\nu\|_{H^{1/2-\epsilon}}\le C_\epsilon,
                                     \qquad 0<\epsilon<1/2 .\quad}   \tag{2}
$$
由一维 Sobolev 嵌入与测度支配得 (1)，不将正则阶转给锐截断。

## 转动方向

取 $g=1-g_0(x/R)$，$g_0$ 为低频剖面稿 (2) 的实偶窗，$R$ 充分大后固定。写 $G=p(g)$，$\mathcal J=MS$ 是质量乘静止自旋，$D=(1+M^2)^{1/2}$。因 $\mathcal J u=0$，对实光滑柱函数 $A$，
$$
  E\mathcal B(A,G)=2\Re\langle Au,\mathcal J G u\rangle,\qquad
  \|D^{-r}\mathcal J G u\|\le C_r,\qquad 1/2<r<1 .                  \tag{3}
$$
这里 $\mathcal B$ 按乘法求导，$\mathcal B(p(f),G)=p(f' V)+p(f U)$，其中
$$
        V(x)=xg'(x)-g(x)+p(g),\qquad U(x)=p(g')-g'(x).
$$
所需剖面 $g_0(x/R)$ 的频带固定且避开零。先对有足够多消矩的紧剖面用上述转动稿及其乘法法则。对任意实光滑紧剖面 $f$，可在 $x\asymp n$ 用固定窗 $n^{-1}\varphi_i(x/n)$ 的线性组合补足固定多个矩。取不同中心使矩阵可逆，第 $k$ 行右端为 $-n^{-k}\int x^k f(x)dx$，故系数有界。误差在函数及一阶导数上一致趋零。由质量型，左槽 $Au$ 只须在 $D$ 图收敛，右槽保持不变。趋常数的单侧尾可先在大区间缓截，逐点同其一阶导数收敛，二者有共同上盖。$U,V$ 有界，故 (3) 一样可用。$j=1$ 时下文所有 $A$ 都带一个在 $\delta_0$ 附近为零的因子，逼近时也保留该因子。

令
$$
        W(y)=\int_{x\le y} U(x)dp(x)
             =\iint_{x\le y<s}\big(g'(s)-g'(x)\big)dp(x)dp(s).
$$
可取 $a,\chi$ 使 $W\ge w_0>0$ 于其乘积的支撑。具体地，$\chi$ 支在 $I$ 的略大邻域，$a$ 是有限个光滑位置读数的光滑函数，限制两边稍大邻域的质量各至少 $b/2$。因 $g_0''(0)<0$，某 $c>0$ 上 $g''\ge c/R^2$ 于 $[-cR,cR]$，且 $|g'|\le C/R$。两边质量贡献至少 $c_1/R^2$，其它在此大段内的贡献非负。另用一个稍窄的大平台要求段外质量至多 $c_2/R$，取 $c_2$ 足够小。由二阶矩上盖，$R$ 充分大时可使 $a=1$ 于 $\mathcal E$。所用支撑限制留有余量，且 $a$ 在 $\delta_0$ 附近为零。取光滑有界函数 $\zeta$，在上述范围内为 $1/W$，即 $\zeta(v)=1/v$ 于 $w_0\le v\le 2\|g'\|_\infty$。

## 以秩作变量

对光滑实 $H$，写 $h=H'$。用
$$
        A=a\int\chi(y)\zeta(W(y)) H(F(y))dy .
$$
有以下三个估计，
$$
 \begin{aligned}
      \|Au\|^2&\le C\int |H|^2d\nu,\\
      \|D Au\|&\le C\big(\|h\|_{L^2(0,1)}+\|H\|_\infty\big),\\
      E\mathcal B(A,G)
        &=\int h\,d\nu+\int_0^1 h(t)v(t)dt+O(\|H\|_\infty),
               \qquad \|v\|_{\rm BV}\le C .
 \end{aligned}                                                       \tag{4}
$$
最后的 $v$ 与 $H$ 无关。首式用 Cauchy。其余两式的关键是先沿 $y$ 积分再用图界。

具体地将阶跃 $\mathbf1_{x\le y}$ 换为光滑单调卷积 $s_\eta(y-x)$，导数是支在 $[-\eta,\eta]$ 的概率密度。记相应量为 $F_\eta,W_\eta$。对固定 $\eta$ 可把 $y$ 积分作 Riemann 和，按 (3) 处理。令 $f_A(x)$ 是 $A$ 关于 $p$ 的一阶变分，则质量型的导数平方为 $\operatorname{Var}_p f_A'$。在 $F_\eta(y)$ 上变分再对 $x$ 微分给 $-s_\eta'(y-x)$，在 $W_\eta(y)$ 上给
$$
          g''(x)(F_\eta(y)-s_\eta(y-x))-U(x)s_\eta'(y-x).
$$
故除去 $O(\|H\|_\infty)$ 一致有界项，$f_A'$ 在极限为
$$
             -a\chi(x)\zeta(W(x))h(F(x)).
$$
这里用无原子使 $F,W$ 连续，固定 $H$ 后可用有界收敛，导数在 $E\,p(dx)$ 的 $L^2$ 中收敛。由 $F_*p=dt$ 得二式中的导数上盖。质量型余项为 $\Re\langle (M^2+z)u,A^2u\rangle$。$j\ge2$ 时用普通范数上盖，$j=1$ 时由[磁源消去](variance.md#磁波的质量图恒等式)为零。确实 $a$ 中可保留一枚在零点邻域恒零的位置窗的读数作因子，因两段至少有一段离零。由同样计算施于逼近之差，$Au$ 有 $D$ 图收敛。

对转动使用 $p(f_A' V)+p(f_A U)$。对 $F_\eta$ 作一次导数的两项分别给
$$
    -a\int \chi(x)\zeta(W(x))h(F(x))V(x)dp(x),
       \qquad a\int\chi(y)h(F(y))dy .
$$
第二项使用了 $\zeta(W)W=1$。对 $a$ 或 $W_\eta$ 求导的项一律由 $C\|H\|_\infty$ 控制，因 $\int s_\eta'(y-x)dy=1$。第一项取 $E$ 后换 $x=Q(t)$，得到
$$
     v(t)=-E\big[a\chi(Q(t))\zeta(W(Q(t)))V(Q(t))\big].
$$
$W$ 的总变差至多 $2\|g'\|_\infty$，$\chi V$ 光滑紧支且有共同的一阶界，复合单调函数 $Q$ 不增总变差。于是 (4) 成立。

## 窗宽和 Fourier 带

先取 $h$ 非负，在长为 $\tau$ 的小区间上为一，支在两倍区间，$0\le h\le1$，原函数 $H$ 满足 $\|H\|_\infty\le 2\tau$。这直接由 (3)–(4) 给 $\nu(J)\le C_r\tau^{1-r/2}$。为取到任意小损失，可在宽 $K\tau$ 内补回零积分，使
$$
    h\ge\mathbf1_J-(C/K)\mathbf1_{J^*},\quad
    \|h\|_1\le C\tau,\quad \|h\|_2\le C\sqrt\tau,\quad
    |H|\le C\tau\mathbf1_{J^*},
$$
其中 $J^*$ 与 $J$ 同中心，长 $CK\tau$，$K>4$。只须在两侧减去一份平滑宽窗。以 $T(\tau)$ 表长度 $\tau$ 的区间的最大质量上确界，谱插值给
$$
   T(\tau)\le (C/K)T(CK\tau)+C\tau+
                   C_r\tau^{1-r/2} T(CK\tau)^{(1-r)/2}.              \tag{5}
$$
末项用 Young 付 $T(CK\tau)/K$，余项 $C_{r,K}\tau^{(2-r)/(1+r)}$。对给定 $\lambda<1$，选 $r>1/2$ 使 $(2-r)/(1+r)>\lambda$，再选 $K$ 使 $(C+1)(CK)^\lambda<K$。由有限总质量向下迭代得 $T(\tau)\le C_\lambda\tau^\lambda$。

最后令 $h$ 为单位周期、频率 $N\le|k|<2N$ 的实多项式，$\|h\|_2=1$，$H$ 取零均值原函数。则 $\|H\|_2\le C/N,\ \|H\|_\infty\le C/\sqrt N$。将单位区间分成 $N$ 份，在每份用一点平均和导数的 Cauchy 得
$$
    \int |H|^2d\nu \le C_\lambda N^{-\lambda}
                (N\|H\|_2^2+N^{-1}\|h\|_2^2)
                   \le C_\lambda N^{-1-\lambda}.
$$
对 $v$ 作一次分部只付 $C\|H\|_\infty$，故 (3)–(4) 给
$$
   \left|\int h\,d\nu\right|\le C N^{-1/2}
                      +C_{r,\lambda}N^{-(1+\lambda)(1-r)/2}.
$$
取 $r$ 充分靠近 $1/2$，$\lambda$ 充分靠近一，按二幂频带求和即得 (2)。

## 边界

(1) 量的是两团间某处左边的总权，允许谱点有很窄的一团而这团的总权光滑变化。未给同一团内两次取样距离的上盖，也未将单磁列换为正长度上的剪切波。后者若有相同的 (3)、无原子和质量图余项上盖，以上推导才可原样用于该列。
