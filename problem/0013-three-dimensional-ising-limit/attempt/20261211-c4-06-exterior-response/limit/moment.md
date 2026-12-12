# 自旋比在三阶以下的一致矩界

Lacia，ising-c4-06。沿用[二阶极限](second.md)的单切线候选输入与记号。本页把该稿 (6) 的有限 $v$ 误差也消掉。证明只用高自旋上的向量交换，质量、长度及调和能量的上盖。

## 结论

取复 $g\in C_c^\infty(\mathbb R^\times)$，$u_v=v^2G(g)Z_v$，$D_v=(1+M^2/v^2)^{1/2}$，$T_v=2jM/(v^2+M^2)$。对每枚实际切线 $X$，$v\ge2$，
$$
 \boxed{\quad
       \|\mathbf1_{|T_v|>L}T_vD_v u_v\|^2\le C_g/L,\qquad L\ge1 .
 \quad}                                                            \tag{1}
$$
常数对 $X,v$ 一致。在 $0\le b<3$ 时，谱测度的 $b$ 次绝对矩一致有界且可去尾。对实 $g$，
$$
  \lim_{v\to\infty}\int h(t)\,d\|\mathbf1_{T_v\in dt}D_v u_v\|^2
        =\int h(-x)\langle B_g(x),\mu_X(dx)B_g(x)\rangle             \tag{2}
$$
适用于任意连续 $h$ 满足 $|h(t)|\le C(1+|t|^b)$。符号按 $\mathscr R(v)$ 的第 $j$ 行取 $((v-iM)/(v+iM))^j$。不主张 $b=3$ 时有相同结论。

## 两阶参数图上盖

令 $p\ne0,\ F_p(v)=v^2\nu(p)Z_v$，则在 $v\ge2,\ 0<s\le1$，
$$
       \|D_v(F'_p(v+s)-F'_p(v))\|\le C p^2 s v^{-3/2}.              \tag{3}
$$
说明两阶处的域。对实剖面 $f$ 光滑有界，$f(0)=0,\ \|f''\|_\infty=L_f$，取[调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)，对参数 $v$ 作二阶导数。因精确源在该参数至多一次，
$$
       (M^2+v^2)\partial_v^2 Z_{v,\epsilon}
              =-4v\partial_v Z_{v,\epsilon}-2 Z_{v,\epsilon}.
$$
在质量型近似中用 $G(f)^2$，普通范数上盖为
$\|G(f)\partial_v^j Z_v\|\le C L_f v^{-3/2-j}$，$j=0,1,2$，由[三阶差商段](rate.md#三阶差商)的长度尾再乘 $\Lambda^2$ 即得。$j=1,2$ 的普通向量导数是 $-v_v^{(j)}$ 在正长度上的限制，截断在全空间普通范数收敛。$j=0$ 时仍先乘 $G(f)$。单枚截断及两截断之差用[调和式 (4)](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)，得到
$$
 \begin{split}
     \|(M^2+v^2)^{1/2}G(f)\partial_v^2 Z_v\|^2
       &\le L_f^2\|\Lambda\partial_v^2 Z_v\|^2 \\
       &\quad+\|G(f)\partial_v^2 Z_v\|
             (4v\|G(f)\partial_v Z_v\|+2\|G(f)Z_v\|)\\
       &\le C L_f^2 v^{-5}.
 \end{split}
$$
对差的方差项用固定有界的 $\Gamma_f$ 与二阶导数的普通范数收敛即可。$v$ 在正紧段上所有上述近似均一致，由质量增长与小长度上盖；故可先在截断上对一阶导数用微分基本定理，再去带。代入 $\nu(p)$ 两实剖面，与[换轴稿 (5)](rotation.md)同样处理前系数导数，得 (3)。

## 让余项也在高尾

设 $P=\mathbf1_{|j|\ge3}$，$H_p(v)=p^2\nu(v)Z_p$，$R_v=\mathscr R(v+p)$。则
$$
           P H_p(v)=R_v P F_p(v),\qquad R'_v=iT_{v+p}R_v .
$$
对固定 $p$ 记
$$
 E_p(L)=\sup_{X,\ v\ge2}\|\mathbf1_{|T_v|>L} T_vD_vP F_p(v)\|,
                  \qquad c_p=(1+|p|)^2 .
$$
$E_p(0)\le C c_p(p^2+|p|^{3/2})$，见[换轴稿 (4)–(5)](rotation.md)。以下微分先在正质量紧带和有限自旋上。取向前的差商 $\Delta_s$，则
$$
 \begin{split}
 iT_{v+p}P H_p(v)
   &= P H'_p(v)-R_v P F'_p(v)\\
   &= P(H'_p-\Delta_s H_p)(v)-R_vP(F'_p-\Delta_s F_p)(v)
              +\frac{R_{v+s}-R_v}s\,P F_p(v+s).
 \end{split}                                                       \tag{4}
$$
最后一项把全部移频误差留在 $v+s$ 的输入上。以 $D_v$ 乘回，前两项由[二阶稿 (4)](second.md)与 (3) 给 $C(|p|+|p|^{3/2}+p^2)\sqrt s$。投到 $|T_v|>L$，用 $|T_v|\le c_p|T_{v+p}|$，$R_v$ 与绝对自旋强对易。又 $|T_{v+s}|\ge(4/9)|T_v|$，$D_v\le(3/2)D_{v+s}$，故
$$
 E_p(L)\le C c_p (|p|+|p|^{3/2}+p^2)\sqrt s
                       +\frac{9c_p}{sL}E_p(L/3).
$$
这里后一系数用 $2\cdot(3/2)\cdot3$。各步在谱带上一致，可去带。对 $L\ge36c_p$ 取 $s=36c_p/L$，乘回 $\sqrt L$，递推系数 $\sqrt3/4<1$。更小的 $L$ 用 $E_p(0)$。于是 $E_p(L)\le C(1+|p|)^6 L^{-1/2}$。低自旋 $|T_v|\le2/v$，对 $v\ge2,L\ge1$ 自动消失。对 $F_p$ 作 Fourier 叠加得 (1)。

## 测度收敛

对固定 $X$，有界连续测试的收敛可用 [07 静止谱稿](../../20261211-ising-c4-07-radial-comparison/global/sign.md)的双侧平均步骤，最后以[本端小窗](fiber.md#消去动量平均)消去对伸缩不变性的要求。具体对固定 $s$，
$$
 \begin{aligned}
  D_v(u_{v+s}-u_v)&=O_{s,g}(v^{-1/2}),\\
  D_v K_{v+s}(g)&=-\mathscr R(v+s)D_v u_v+O_{s,g}(v^{-1/2}).
 \end{aligned}
$$
第一式来自[能量差](audit.md)，第二式用 $D_v,D_{v+s}$ 的可比性。$\mathscr R(v)\mathscr R(v+s)$ 是 $e^{-iT_v\ell_v(s,M)}$，$\ell_v(s,M)=s+O_s(v^{-1})$，见[联合谱稿 (3)–(5)](../scalar/spin.md#不截自旋的相位替换)。由[换轴稿 (4)](rotation.md)，在 $D_vu_v$ 上可换成 $e^{-isT_v}$。对 $K_v,K_{v+s}$ 配对，取中心 $\pm V$、宽度 $V^{1/4}$ 的双侧窗，用[小窗能量平均](fiber.md)及其完整复极化于 $B_g,e^{isx} B_g$，得到 $\int e^{isx}\langle B_g,\mu_X(dx)B_g\rangle$。这里在负动量处以相同的 $T_v$ 和 $D_{|v|}$ 读数，楔反酉保 $j$ 并将实 $g$ 的 $u_v$ 变到 $u_{-v}$，故谱测度两侧相同。在正窗中，第一式对 $|s|\le V^{1/4}$ 的误差是 $O_g(V^{-1/4})$，且 $T_{V+s}/T_V=1+O(V^{-3/4})$，由 (1) 和普通图上盖可把谱配对换为中心值。这样得到每个固定 $s$ 的特征函数收敛，由一致尾界与唯一性得有界连续测试版本。对 (1) 求二进尾和得到 $0\le b<3$ 时 $b$ 阶矩在 $|T_v|>L$ 的上盖 $O_g(L^{b-3})$，由下半连续性及截断即得 (2)。
