# 两个动量的长度内积扣除

Lacia，ising-02。采用[中心截断 (1)–(8)](cutoff.md)、[单条切线和式 (2)–(4)](fiber.md)及其候选上游。这里特取[回归平衡 (7)](../balance/return.md)的 $m$，用到 $\int\dot a\,dm=0$。允许 $m(S)=\infty$。本页给出 07 [去相位导数 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)在这种测度下的输入。**条件稿。** 无需在每个切线上单独引入三变量余项。

## 两个核

记 $Z_p=Z-v_p$，$N_p=\nu(p)Z$，沿用[有理谱](../balance/dispersion.md)和[全输出换轴 (1)–(3)](../balance/vector.md)。取 $p,r\ne0$ 实，所有配对取实部。写
$$
  \begin{aligned}
    Q_X(p,r)&=\langle Z_p,N_{-r}\rangle
                      =\langle Z,\nu(r) Z_p\rangle,\qquad
    Q(p,r)=\int Q_X(p,r)\,dm,\\
    K_X(p,r)&=\langle\Lambda Z_p,\Lambda Z_r\rangle,\qquad
    K^0(p,r)=\frac{8|pr|\,\mathbf1_{pr>0}}{(|p|+|r|)^3},\\
    k_h(p,r)&=\int h^2\big(K_X(p,r)-a(X)K^0(p,r)\big)\,dm .
  \end{aligned}
$$
$Q_X$ 绝对可积，因为 $Q_X=B_X(-r)-\langle v_p,N_{-r}\rangle$，用[混合上盖 (1)–(5)](../balance/mixed.md)。则[中心窗](cutoff.md#沿流光滑的中心窗) $h=h_n\to1$ 时
$$
  \boxed{\qquad
       k_h(p,r)\longrightarrow k(p,r)=
           \frac{2(p-r)^2}{r^2(p+r)^2} Q(p,r)
            \qquad\text{局部 }C^\infty\text{ 于 }pr\ne0 .
       \qquad}                                                      \tag{1}
$$
$p+r=0$ 时右端按可去极点读。极限实解析，$k(ap,ar)=|a|^{-1}k(p,r)$，对两个变量对称且同时变号不变。另置 $k(p,0)=2B/|p|$，这是 $r\to0$ 的连续值。对 $m$ 有限时，$k=2(p-r)^2 F(p,0,-r)$ 使用 06 [三变量 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/triple.md)的规范，因而 $Q(1,1)=4F(1,0,-1)$。总质量无穷时，(1) 只按中心窗对组合取极限，不声称对所有参数分别可绝对积分。

## 纯剪切的质量参照

设 $a_h=\int h^2 a\,dm$，$D_h[g]=\int h^2 D_X[g]dm$，$D_X=\rho_{2,X}$。对 $t>0$，
$$
  D_h[(M^2+t^2)^{-1}]=\frac2t A_h(-\log t),\qquad
       A_h(s)=\int h^2 a(\sigma_s X)dm .
$$
于是 $A_h(s)-a_h\to0$ 在每个有界 $s$ 段局部 $C^\infty$。确实
$$
     A'_h(s)=\int h(\sigma_{-s}X)^2\dot a(X)dm\longrightarrow0
$$
由 $\dot a\in L^1$ 和回归平衡。正阶导数再取时，每项在窗上都多一次 $O(1/R_n)$，因此一阶的收敛也局部一致。特别对正参数 $t_i$ 和整数 $l_i\ge1$，若 $g$ 为
$$
      g(M)=\frac{P(M^2)}{\prod_i(M^2+t_i^2)^{l_i}},\qquad
                \deg P<\sum l_i ,
$$
则
$$
     \boxed{\quad D_h[g]-\frac{4a_h}{\pi}\int_0^\infty g(M)dM
                             \longrightarrow0.\quad}                \tag{2}
$$
收敛关于全部正参数局部 $C^\infty$，包括重合极点。具体将分子 $M^2$ 每次换为一项 $M^2+t_i^2$ 减 $t_i^2$，直至只剩乘积型分母。对 $L$ 个分母 $M^2+s_i$，将 $\prod_i(M^2+s_i)^{-1}$ 表为 $\int (M^2+\sum\theta_i s_i)^{-L}d\tau(\theta)$，$\tau$ 是单纯形上的均匀概率。对各分母引入正半轴指数积分，将 $L$ 个参数换成总和与比例即得。后者只需对一个极点作有限次导数即可。这避免在接近重合时取奇异部分分式系数。

## 以一枚剪切向量测试换轴

令
$$
     W_r=\frac{r^2}{r^2+M^2}(v_r-2r v'_r),\qquad
      \alpha=\frac{(r-p)^2}{(r+p)^2},\qquad \eta=-\frac{4rp}{r+p}.
$$
按 08 [有理展开 (2)](../../20261211-ising-c4-08-even-spectrum/permutation.md)，$\mathscr R(r)v_p=\alpha v_{-p}+(1-\alpha)v_r+\eta v'_r$，由 $[v_p]_+=p/(p+iM)$ 直接核验。记 $a_r=a(\sigma_{-\log|r|}X)$，同样定义 $\dot a_r,\ddot a_r$。用[逐条配对 (2)](fiber.md)换元及横反射，
$$
  \begin{aligned}
     \langle v_{-p},N_r\rangle &=B_X(r)-Q_X(p,r),\\
     \langle v_r,N_r\rangle &= B_X(r)+|r|\dot a_r/2,\\
     \langle v'_r,N_r\rangle &= -\operatorname{sgn}(r)(\dot a_r+\ddot a_r)/4 .
  \end{aligned}
$$
由 $r^2\kappa Z_r/2=\mathscr R(r)N_r-W_r$，以 $Z_p=Z-v_p$ 配对，$Z$ 项直接用[标量接触 (4)](../balance/mixed.md)的单条版本，得
$$
   \frac{r^2}{2}K_X(p,r)=\alpha Q_X(p,r)
       -\frac{1-\alpha}{2}|r|\dot a_r
       +\frac\eta4\operatorname{sgn}(r)(\dot a_r+\ddot a_r)
       +\langle v_p,W_r\rangle .                                   \tag{3}
$$
末项为 (2) 的有理质量积分。对参照密度 $(4a_h/\pi)dM$，它恰为 $r^2 a_h K^0(p,r)/2$。例如在 06 [余弦正弦参照](../../20261211-c4-06-exterior-response/scalar/triple.md#只含剪切的参照)中 $W_r^0=(r^2/2)\lambda^2 v_r^0$，且两个 $v^0$ 的长度加权内积为 $a_h K^0$。

最后核对含迹项及 $p+r=0$ 的极点。在每个开象限，令 $s=\log|r|$，$\epsilon=\operatorname{sgn}r$。由单位换元，
$$
   \int h^2 Q_X(p,r)dm
           = |r|\int h(\sigma_s X)^2 Q_X(p/|r|,\epsilon)dm
                          \longrightarrow Q(p,r).                  \tag{4}
$$
关于首变量，$Q_X(x,\epsilon)$ 为 $B_X(\epsilon)-\langle v_x,N_{-\epsilon}\rangle$，实轴离零紧段的各阶导数有共同一次可积上盖，每阶常数可不同。其复延拓用有理质量波的实槽系数逐个延拓，一致于各切线的小复盘可取相同的 $L^1$ 上盖。故 (4) 在实轴取任意阶导数仍局部一致收敛，$Q$ 也实解析。

把 (3) 乘 $(p+r)^2$ 后按 $h^2$ 积分，$\dot a_r,\ddot a_r$ 对应 $A_h$ 的导数，均局部 $C^\infty$ 趋零，末项用 (2)。于是 $(p+r)^2k_h\to2(p-r)^2 Q/r^2$ 局部 $C^\infty$。每一项在 $p=-r$ 都有二阶零点，对 $p$ 用带积分余项的二阶 Taylor 式即可除去。因 $Q$ 实解析，所得 $k$ 在该处也实解析。齐次性由 (4)，对称性和反射由 $K_X$。按[标量接触](../balance/mixed.md)，$Q(p,r)/r^2=Q(r,p)/p^2$，而 $Q(0,p)=B|p|$。$v_r\to0$ 的 $O(\sqrt{|r|})$ 单条上盖和 $N_{-p}$ 的可积性给轴值。至此证得 (1)。
