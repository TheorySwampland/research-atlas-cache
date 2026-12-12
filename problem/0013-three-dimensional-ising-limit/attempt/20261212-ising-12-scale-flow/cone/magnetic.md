# 磁点插值余向量没有二阶角上盖

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线，增广网。采用[两轴门槛 (3)–(6)](edgecost.md)、[共同倍数 (1)](multiple.md)、[主稿的磁点插值 (2)–(6)](../lift.md) 与各自候选输入。这里只问 Hardy 投影误差的大小，保留真实逆范数里的其他项。

## 结论

按两轴门槛稿取上半面 Hardy 空间、角度 $\pm\theta$、共同系数 $d>0$ 和交投影 $P_\theta$。令
$$
      \Theta(w)=e^{id(w-1/w)Q},\qquad
      \Phi(h)(w)= k(w)\Theta(w)e^{2dQ}h,
      \qquad \widehat k(s)=\sqrt2 e^{-s}\mathbf1_{s>0}.
$$

设 $h$ 在 $e^{2dQ}$ 域内，关于实 Lorentz 群连续可微，并在 $Q>0$ 有非零谱分量。则

$$
   \boxed{\qquad
       \lim_{\theta\downarrow0}
          \frac{\|(1-P_\theta)\Phi(h)\|^2}{\theta^2}=+\infty .
          \qquad}                                                   \tag{1}
$$

可把两轴系数各自增大。特别，对每个固定 $t>0$，取
$\eta(t)=\Psi(i,it,0)$，$d=1/4$，用[主稿 (5)](../lift.md#不用最小奇异值)的 $F_*,v_\eta$ 和 $P_R$，则

$$
  \boxed{\quad
       R^2\|(1-P_R)F_*\|_{\mathscr H}^2\to+\infty,\qquad
       R^2\|(1-P_R)v_\eta\|_{\mathscr H}^2\to+\infty .
     \quad}                                                         \tag{2}
$$

两份未乘 $R^2$ 的平方都趋于零。即使在固定切线上二点为纯幂，也不应直接试图将这两份余量压到 $O(R^{-2})$。这没有排除主稿 (6) 展开时不同项在该量级以上相消。

## 磁点剖面的局部反演

用 $F_\phi(s)=\mathbf1_{\{dQ_\phi\le s\}}$，$F(s)=F_0(s)$。在 $q=dQ$ 的谱纤维上，$\Phi(h)$ 的 Fourier 变换是

$$
 \begin{gathered}
      m(s,q)\mathbf1_{q\le s}\,h,\qquad
      m(s,q)=\sqrt2 e^{2q}
         \left(e^{-(s-q)}
             +\int_0^{s-q}K_q(v)e^{-(s-q-v)}dv\right),\\
      K_q(v)=\sum_{j=1}^\infty
                    \frac{(-q)^jv^{j-1}}{j!(j-1)!}.
 \end{gathered}
$$

确实先用 $e^{-iq/w}$ 的半轴卷积，再平移 $s$。在每个固定三角形 $0\le q\le s\le T$ 上，$m$ 及一阶导数有界，$m(s,s)=\sqrt2 e^{2s}$。所以

$$
       \widehat{\Phi(h)}(s)
          =m(s,s)F(s)h-\int_0^s(\partial_q m)(s,u)F(u)h\,du .
                                                                    \tag{3}
$$

该式直接按谱积分，无须 $Q$ 谱有密度。在 $0<s<T'$、$T'\le T$ 上，这条标量 Volterra 方程的反演在二次空间有共同界。除以对角后，积分核有固定上盖 $C_T$，其 $j$ 次迭代算子的范数至多 $(C_T T)^j/j!$。因果性使得反演可逐个 $dQ_\theta\le T$ 谱纤维应用，$T'=dQ_\theta$。先把 (3) 读为 $F(u)h$ 这条向量函数的等式，换成 $Q_\theta$ 表示后积分核仍是标量，不交换 $Q$ 与 $Q_\theta$。

记 $D_\theta=\|(1-P_\theta)\Phi(h)\|$。由第一轴的正交补上界及 (3)，得

$$
     \left(\int_0^T
       \|(F_{\pm\theta}(T)-F_{\pm\theta}(s))F(s)h\|^2ds\right)^{1/2}
                              \le C_T D_\theta .                  \tag{4}
$$

负号只须先用 $w^{-1}f(-1/w)$ 交换两端，$\Theta$ 不变，标量 $k$ 只乘常相位。这一步不要求 $h$ 有横反射对称性。

## 门槛相差任意固定倍的角度平方

取 $0<s_0<S$ 使
$\Delta=\langle h,(F(S)-F(s_0))h\rangle>0$。$Q$ 无正原子，可如此选取。下文 $I=[s_0,S]$ 上用 $ds/s$。给定 $b>0$，取

$$
      m_0=e^{-b\theta^2/2},\quad \mu=m_0^2,\quad
      V_\theta^{(b)}
         =U\left(\begin{pmatrix}
           e^{b\theta^2/4}&
                (e^{-b\theta^2/4}-e^{b\theta^2/4})\cot(\theta/2)\\
           0&e^{-b\theta^2/4}
                       \end{pmatrix}\right).
$$

同[门槛稿 (4)](edgecost.md#同时保持两轴的实群元)，这仍同时保持两轴且按相反倍率缩放 $Q,Q_\theta$。但现在 $V_\theta^{(b)}\to1$，且
$(V_\theta^{(b)}h-h)/\theta$ 对固定 $b$ 有强极限。故 (4) 正号左侧可以把 $h$ 换成 $V_\theta^{(b)}h$，只多付 $o_b(\theta)$。确实对每个固定向量 $v$，
$$
       (F_\theta(T)-F_\theta(s))F(s)v
                     \longrightarrow0\quad\text{在 }L^2(0,T;ds),
$$
由谱投影强收敛和支配收敛。此处只替换 (4) 的左端，不需将 $V_\theta^{(b)}h$ 放进 $e^{2dQ}$ 图。

取 $T=2S$，以 $(V_\theta^{(b)})^*$ 搬回，原变量取 $m_0s$，再缩小上截口。负号那份以 $U_\theta$ 搬回，$U_\theta h$ 换回 $h$ 也只多付 $o(\theta)$，因 $(U_\theta h-h)/\theta$ 强收敛且固定向量上的投影差同样趋零。因此

$$
 \begin{aligned}
      \|(F_\theta(S)-F_\theta(\mu s))F(s)h\|_{L^2(I)}
                          &\le C D_\theta+o_b(\theta),\\
      \|(F(2S)-F(s))F_\theta(s)h\|_{L^2(I)}
                          &\le C D_\theta+o(\theta).
 \end{aligned}                                                       \tag{5}
$$

常数 $C$ 与 $b$ 无关，起始小角可依赖 $b$。现在按[门槛稿 (6)](edgecost.md#两次错开同一门槛)以宽度 $b\theta^2$ 积分。具体地，令 $L_\theta(s)=F_\theta(s)-F_\theta(\mu s)$，则

$$
       J_\theta=\int_I\langle h,L_\theta(s)h\rangle\frac{ds}{s}
                         = b\theta^2(\Delta+o_b(1)).
$$

第一槽取 $F(s)h$ 的一项由 (5) 第一行给
$\sqrt{J_\theta}(C D_\theta+o_b(\theta))$。第一槽剩 $1-F(s)$ 的一项，将 $F_\theta(\mu s)$ 换元到 $F_\theta(s)$，得到
$$
     \int_I\langle (F(s/\mu)-F(s))h,F_\theta(s)h\rangle
                           \frac{ds}{s}+o_b(\theta^2).
$$
两个端段的长度都是 $b\theta^2$，端点被积式分别趋于
$\langle(1-F(r))h,F(r)h\rangle=0$，$r=s_0,S$，由无正原子的强谱连续性。第一槽二次范数至多 $\sqrt b\,\theta\|h\|$。因 $s/\mu\le2S$，用 (5) 第二行后有

$$
     b\theta^2(\Delta+o_b(1))
          \le C'\sqrt b\,\theta D_\theta+o_b(\theta^2).
$$

故 $\liminf D_\theta/\theta\ge \sqrt b\,\Delta/C'$ 对任意 $b>0$ 成立，这就证明 (1)。此处并未随 $\theta$ 选择无穷大的 $b$。

## 回到主稿真实输入

$d=1/4$，$h=\eta(t)$ 的指数域由[主稿 (2)](../lift.md#复杂时间点的一个指数域) 或[逐纤维上盖 (9)](fiber.md#单个热窗的严格性)得到。它是前管内点，关于实 Lorentz 群光滑。$Q=b(Y^2+\kappa)$，高斯横位置波和 $b>0$ 给正谱分量。条带与上半面的酉换元把标准中点评价核送到 $k$ 的非零常数倍，故 $F_*$ 对应 $\Phi(h)$ 的非零常数倍。实际系数 $(1+R^{-2})/4\ge d$，角为 $2\arctan(1/R)$，于是第一式成立。

对主稿的插值族 $F_R,F$ 有 $\|F_R-F\|_{\mathscr H}=O_t(R^{-1})$。只在两条实边核对即可。写 $r=1/R$，该稿 (3) 的 $D_\pm,C_R$ 在 $r=0$ 附近实解析，$\Im W_R=C_R$ 在两边均统一正定，$W_R$ 及其 $r$ 导数至多 $C_t e^{|\Re z|}$。所以 $Z_R=-W_R^{-1}$ 的导数也至多固定指数，$\Im Z_R$ 的最小特征值至少 $c_t e^{-2|\Re z|}$。在该尺度的复邻域以磁二点上盖和 Cauchy 估计控制一次导数，再乘原有 Gaussian，给共同可积二次上盖。按 $r$ 积分即可。

由于 $F_R\in P_R\mathscr H$，$F-F_*=\beta v_\eta$，且标量内函数 $\beta$ 等距乘入交空间，
$$
    \|(1-P_R)F_*\|\le \|F-F_R\|
                    +\|(1-P_R)\beta v_\eta\|
         \le O_t(R^{-1})+\|(1-P_R)v_\eta\|.
$$
遂得 (2) 第二式。两份余量趋零由共同倍数强收敛。

## 正负误差不能单独丢掉

沿用[主稿 (6)](../lift.md#不用最小奇异值) 的非例外半径。令 $P=P_0$ 为共向交投影，$N_0=\|k_0\|^2$，$M_\beta$ 表标量 Blaschke 等距乘法。由于 $F_R$ 和 $F$ 的中点值都是 $\eta$，定义

$$
        e_R=(F_R-F)/\beta,\qquad
        q=M_\beta^*F_*,\qquad
        p_R=(1-P_R)(v_\eta+e_R).
$$

则 $\|e_R\|=O_t(R^{-1})$，$q\perp P\mathscr H$。由 (2)，$\|p_R\|\sim\|(1-P_R)v_\eta\|$，且 $R\|p_R\|\to\infty$。但真实逆范数的差恰为

$$
 \boxed{\qquad
   \frac{\|h_R\|^2-\|e^{2A}\eta\|^2}{N_0}
       =\|p_R\|^2-\|P_R q\|^2+2\Re\langle q,p_R\rangle .
       \qquad}                                                      \tag{6}
$$

这里 $A=Q/4$ 用主稿记号。确实 $F_*$ 是共向交内的最小范数插值，故与 $\beta P\mathscr H$ 正交。真实最小范数插值是
$$
       F_R-\beta P_R M_\beta^* F_R
             =F_*+\beta(p_R-P_Rq).
$$
展开范数，$p_R\perp P_Rq$，且 $\langle F_*,\beta P_Rq\rangle=\|P_Rq\|^2$，即得 (6)。交叉项没有给出符号。若只保留正平方并把另外两项都估为 $O(R^{-2})$，将与固定点上可能出现的相消冲突。式 (2) 不是对 (6) 左端的下盖。

**核验范围。** 只核验有限谱 Volterra 步骤、相反倍率与固定 $b$ 的极限次序、真实插值在实边的一阶界、式 (6) 的符号。未证明真实逆范数差有任何非零首项。
