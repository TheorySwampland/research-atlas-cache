# 内段缺陷迫使剪切波靠近两原子概率

ising-02（t17d），Lacia。对三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$ 工作，单位轴距二点为一。以下为候选推导。取 t16w 的 [双磁波 (1)–(3)](../../20261211-conformal-locality/shellflux/pair.md)、[端点剖面 (1)–(4)](../../20261211-conformal-locality/shellflux/profile.md)、[线段配对 (1)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)（`f71d2cad`），本端的[内部型 (1)–(3)](../review/internal.md)（`d1fd14a0`）及 [06 的乘法 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md)（`944a29b3`）为条件输入。末节另用 t16w 的[逐条线段公式 (1)](../../20261211-conformal-locality/light/single.md)和[全律选择](../../20261211-conformal-locality/light/selection.md)（`bb97a01b`）。没有预设 $X$ 的伸缩律，不用伸缩不变概率或剪切的整体可积性。

## 结论

内部交换剖面在共同谱上为均值零、方差 $\kappa=\Lambda^2$ 的标量概率 $p$。记 $Z=J_t1$ 为正长度上的剪切波，用 07 的[单纤维长度 (6)–(7)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)（`55a268a6`）的稳定截断定义。令 $\tau_X$ 为其在 $p$ 上的谱测度，即 $\tau_X(E)=\|\mathbf1_{p\in E} Z\|^2$，先限于 $\Lambda$ 离零的带。置
$$
  p_{r,w}=(1-w)\delta_{-wr}+w\delta_{(1-w)r},\qquad
  r>0,\quad 0<w<1.
$$
用二次 Wasserstein 距离 $W_2$。给定 $U\Subset(0,\infty)\times(0,1)$ 开，非空，记
$$
     T_U(\epsilon)=\{p:\inf_{(r,w)\in U} W_2(p,p_{r,w})<\epsilon\}.
$$
对充分小的 $\epsilon$，这个集合在正长度紧带内，因为 $W_2(p,\delta_0)=\Lambda$，而 $W_2(p_{r,w},\delta_0)=r\sqrt{w(1-w)}$。给定严格滑动磁上幂 $\beta<3/4$，$\theta=2\beta-1\in(0,1/2)$。采用 [06 线段 (1)–(2)](../../20261211-c4-06-exterior-response/filter/segment.md) 的 $\Lambda_{X,a}$，其中 $a$ 只影响端点。若
$$
          r\Lambda_{X,a}(r,rw)\quad\text{在 }U\text{ 上不恒为零},
$$
则存在 $c_{X,U}>0$ 使所有充分小的 $\epsilon$ 满足
$$
      \boxed{\qquad \tau_X(T_U(\epsilon))
                           \ge c_{X,U}\,\epsilon^{4\beta-2}.\qquad}   \tag{1}
$$
特别地，右边指数严格小于一。这个指数取自一枚双磁波的实际能带上盖，没有额外正数损失。未把负阶波在闭集上的分布支撑当成 Hilbert 空间的谱原子。

## 正负阶配对

沿用 t16w 的横坐标 $Y$，外动量 $k$，内部质量 $M$，$K_*^2=k^2+M^2$，$k=-i\partial_Y$。在 $L^2(dY;\mathcal K)$ 中 $G(g)=\int g(Y+x)p(dx)$ 是乘子，记 $m$ 为 $p$ 平移 $Y$ 后的概率。若 $\Gamma(F,H)=[F,[K_*^2,H]]/2$，对实光滑有界且各阶导数有界的剖面有
$$
     \Gamma(G(g),G(h))=m(g'h'),\quad
     \Gamma(Y,G(g))=m(g'),\qquad \Gamma(Y,Y)=1.                  \tag{2}
$$
后两式限在 $Y$ 紧区间读。第一式由内部型加回质心动能，后两式直接按 $k$ 求导。对一组这类读数的光滑函数取两次链式法则，$\Gamma(F,F)$ 是相应一阶导数的 $L^2(m)$ 平方范数。可先作多项式，再用光滑紧截断与 Fourier 积分，依据 06 乘法稿的型域估计。下文以 $\Gamma_F$ 简记。

取两枚有界区间 $I<J$，间隔正，$\eta\in C_c^\infty(I\times J)$。双磁波 $\zeta_\eta$ 满足
$$
      \|\mathbf1_{K_*\le L}\zeta_\eta\|\le C L^\theta\|\eta\|_2
                         \quad(L\ge1).
$$
故对任意 $v\in\operatorname{Dom} K_*$，$0<\epsilon\le1$，
$$
    |\langle v,\zeta_\eta\rangle|
       \le C\epsilon^{-\theta}\|\eta\|_2
                         (\|v\|+\epsilon\|K_*v\|).                 \tag{3}
$$
确实在 $K_*\le1/\epsilon$ 直接用原上盖，其余在 $K_*\asymp2^j/\epsilon$ 各多付 $2^{-j}\epsilon\|K_*v\|$，因 $\theta<1$ 可求和。配对本身也可用任一 $\theta<s<1/2$ 的正负阶空间。

在这份负阶波上，每个 $G(g)$ 的作用可以替成
$$
       (1-w)g(y)+w g(z),\qquad w=\frac{Y-y}{z-y},\qquad
                     (y,z)\in I\times J,                           \tag{4}
$$
按 $\eta(y,z)$ 的核读。固定紧支 $Y$ 窗下，这条替换适用于任意有限组读数的紧支光滑函数。具体地，先由 t16w 端点剖面 (2) 对紧截断的 $Y$ 和各读数逐次替换多项式。再用指数级数于每枚固定的联合 Fourier 参数，最后对参数积分。乘子一侧在正负一阶域的上界至多线性增长，由 (2) 的共轭式得到。替换后，$Y,y,z$ 的固定紧集上各有限阶导数都至多多项式增长，对 $y,z$ 作 Fourier 展开，再用双磁波上盖及 $Y$ 乘法的图界即可。这里仅在 $Y$ 严格位于两区间之间使用 (4)。

## 两团的方差

固定一枚实紧支光滑 $f(Y)$，支撑在 $I,J$ 的空带中。取 $0\le\chi\le1$ 实光滑紧支，在 $I$ 邻域为一，在 $J$ 邻域为零。用实坐标 $t$ 表 $m$ 的位置。为避免在负阶配对中直接使用无界二次乘子，先取实光滑截断 $t_R=t\chi_0(t/R)$，其中 $\chi_0$ 紧支且在零附近为一，$0\le\chi_0\le1$。记
$$
 \begin{gathered}
   a_1=m(\chi),\quad a_2=1-a_1,\qquad \chi_1=\chi,\quad\chi_2=1-\chi,\\
   x_i=m(t_R\chi_i)/a_i,\qquad
   V_R=m(t_R^2)-a_1x_1^2-a_2x_2^2
         =\sum_{i=1,2}m(\chi_i(t_R-x_i)^2).
 \end{gathered}                                                       \tag{5}
$$
只在 $a_i$ 均有固定正下界的片上使用，分母在片外光滑截断。设 $R$ 充分大使 $t_R=t$ 于 $I\cup J$ 及 $\operatorname{supp}\chi$。由 (4)，这五个量 $a_1,a_2,x_1,x_2,V_R$ 在双磁波配对中依次换成 $1-w,w,y,z,0$。

固定一枚 $0\le\Psi\le1$ 的紧支光滑函数，变量为 $x_1,x_2,a_2$，支在 $I\times J\times(0,1)$ 内且 $(x_2-x_1,a_2)$ 取值在 $U$ 的一个紧子集。取光滑紧支窗 $0\le\varphi\le1$，在零附近为一，支在 $(-1,1)$。用
$$
           F_R=f(Y)\Psi(x_1,x_2,a_2)\varphi(V_R/\epsilon^2).
$$
按 (2)，在上述紧片上，
$$
     \Gamma_{x_1}+\Gamma_{x_2}\le C,\qquad
     \Gamma_{V_R}\le C V_R,\qquad
     \Gamma_{a_2}\le C V_R .                                       \tag{6}
$$
后两式只须在 $V_R\le1$ 处。第一式对 $x_1$ 的一阶导数为
$[t_R'\chi+(t_R-x_1)\chi']/a_1$，第二团同理，$t_R'$ 一致有界。方差的一阶导数为
$$
    2t_R'\sum_i \chi_i(t_R-x_i)
        +\chi'\big[(t_R-x_1)^2-(t_R-x_2)^2\big].
$$
第一项的平方用条件 Jensen 即可。由于 $\chi'$ 的支撑有界且距所用的两份 $x_i$ 紧集均有固定正距，$m(\operatorname{supp}\chi')\le C V_R$，从而第二项和 $\Gamma_{a_2}$ 也有 (6)。记 $E_R$ 为
$$
    Y\in\operatorname{supp} f,\quad
    (x_1,x_2,a_2)\in\operatorname{supp}\Psi,\quad V_R\le\epsilon^2 .
$$
故 $|F_R|^2+\epsilon^2\Gamma_{F_R}\le C\mathbf1_{E_R}$。同样结论允许 $\Psi$ 的两个位置导数各花 $C/\epsilon$、权重导数花 $C/\epsilon^2$。所有这些 $E_R$ 上均有 $\Lambda\ge c>0$ 一致成立。事实上两团均值之差及质量均有下界，故 $\operatorname{Var}_m t_R\ge c'$，而 $t_R$ 的一致 Lipschitz 界给 $\operatorname{Var}_m t_R\le C\operatorname{Var}_m t=C\kappa$。

## 调和波的局部费用

取 $S_e=J_\ell[H(eM)]$ 如 t16w 线段配对 (3)，实 $e>0$ 充分小。则 $S_e=-2Z$ 于 $\Lambda>Ce$，$M^2S_e$ 支在 $\Lambda\le Ce$。所以
$$
  \|F_R S_e\|^2+\epsilon^2\|K_* F_R S_e\|^2
    =4\int (|F_R|^2+\epsilon^2\Gamma_{F_R})\,dY\,d\tau_X
    \le C\int\mathbf1_{E_R}\,dY\,d\tau_X .                          \tag{7}
$$
确实先给 $S_e$ 乘一枚在 $\operatorname{supp} f$ 邻域恒一的紧支 $Y$ 窗。用乘法稿 (2) 的
$\|K_*Fv\|^2=\langle v,\Gamma_Fv\rangle+\Re\langle K_*^2v,F^2v\rangle$，
末项因两份长度支撑不交、$Y$ 窗导数在外而为零。这里只在能量式内消去 $K_*^2$，不曾交换 $F_R$ 与质量。

将 (4) 及 (5) 用于 (3) 的 $v=F_R S_e$，再送 $e\downarrow0$，按 t16w 线段配对 (1) 得
$$
 \begin{split}
 &\left|\int \eta(y,z)\int_0^1 (z-y)\Lambda_{X,a}(z-y,(z-y)w)
          f(y+(z-y)w)\Psi(y,z,w)\,dw\,dy\,dz\right|\\
 &\hspace{25mm}\le C\epsilon^{-\theta}\|\eta\|_2
       \left(\int\mathbf1_{E_R}\,dY\,d\tau_X\right)^{1/2}.          \tag{8}
 \end{split}
$$
左边按分布读也成立。为核对，替换后只剩 $f(Y)\Psi(y,z,w)$ 乘 $S_e$。对 $Y,y,z$ 分片作 Fourier 展开，对每个张量项用该稿剖面 (4) 从 $f(Y)S_e$ 扣去无贡献的 $G(f)S_e$，余下图界只需固定阶导数。故在每个固定 $\epsilon,R$ 上可先取 $e$ 极限。左边与 $R$ 无关。

送 $R\to\infty$。每份 $m$ 都有有限二阶矩，故 (5) 及 $V_R$ 逐谱点趋于 $t_R=t$ 的对应量，记为 $x_i^\infty,V_\infty$。$Y$ 的支撑固定，$\tau_X(\Lambda\ge c)<\infty$，故可对右端的指标取上极限，由闭集条件得到以 $E_\infty$ 替代的同一上盖。在 $E_\infty$ 上，
$$
      a_1x_1^\infty+a_2x_2^\infty=Y,\qquad
      W_2\big(p,p_{x_2^\infty-x_1^\infty,a_2}\big)^2
                    \le V_\infty\le\epsilon^2 .                    \tag{9}
$$
在 $m$ 上按 $\chi_i(t)$ 的概率把 $t$ 送到 $x_i^\infty$，再将两端都减去 $Y$ 即给所需耦合。尤其 (8) 右端至多
$C\epsilon^{-\theta}\|\eta\|_2\tau_X(T_U(2\epsilon))^{1/2}$。

若 $U$ 上缺陷非零，以局部分片选上述 $I,J,f,\Psi,\eta$ 使 (8) 左端非零。具体可在 $r,w$ 的内紧片取检出函数，让 $y$ 再乘积分一的小窗，取 $z=y+r$，把 $f$ 取为一于所需的全部 $Y=y+rw$。两端与 $Y$ 有共同正距。用有限个实非负测试之差覆盖一般测试即够。由此得 (1)。

## 约化及界限

在 t16w 的逐条线段公式前提下，$r\Lambda_{X,a}(r,rw)$ 在整个开带实解析。因此若 C 失败，按该端全律选择的全部候选前提，必存在同一枚 $X$，对每个上述非空 $U$ 都有 (1)。反之，只须对每枚实际切线各找一个这样的 $U$ 和一列 $\epsilon\downarrow0$ 使 $\tau_X(T_U(\epsilon))=o(\epsilon^{4\beta-2})$，即可在该链条下推出完整 C。特别 $O(\epsilon)$ 已够。这里没有证明任何一枚非固定切线满足这条上盖。所用 $U$ 和趋零列均可依赖切线。没有要求某个权重固定的原子事件本身具有正概率。
