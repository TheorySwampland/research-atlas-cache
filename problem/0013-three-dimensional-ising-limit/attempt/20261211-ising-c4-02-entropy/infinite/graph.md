# 原子荷的图极限与磁点交换

ising-02，Lacia。沿用[单枚磁点](selection.md)的模型和候选输入，加用 t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)。本页给 07 [逐格幂 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/chart/boundary.md)两种极限相容的充分条件。该条件在实际切线上未证。真实原子的同点贡献从需估计的谱量中完全扣除。把磁点沿零面涂抹且两槽取自晚楔后，需要的幂从 $2\beta$ 降到 $2\beta-1$。

## 去掉精确同点的谱量

在 $b>0$ 的表示中写 $p$ 为加回质心的概率，$w_t=p(\{t\})$。取 $n\ge2$ 为整数，$\chi$ 如[单枚磁点](selection.md)，支在 $[-R/2,R/2]$，$c_n=\int\chi^n$，$f$ 实光滑紧支。写
$$
\begin{aligned}
 g_z(t)&=\chi((t-z)/h),\qquad
 U_h=\frac1{h c_n}\int f(z)p(g_z)^n\,dz,\qquad U_0=\sum_t f(t)w_t^n,\\
 Q_{n,h}&=b^n U_h,\qquad Q_n=b^n U_0,\qquad E=1+a+b,\\
 D_h(p)&=\int p(dt)\big(p([t-Rh,t+Rh])^{n-1}-w_t^{n-1}\big)^2,\\
 d_h(\xi)&=\|(1+b)^n\sqrt{D_h(p)}\,\xi\|.
\end{aligned}
$$
以上乘子在 $b=0$ 置零。$0\le D_h\le1$，$h\downarrow0$ 时逐谱点单调趋零。若 $p$ 纯非原子，积分内就是小窗质量的 $2n-2$ 次幂。一般情况下由 $x^2\le x$ 可得
$$
       D_h(p)\le p^{\otimes n}
           (0<\max_{2\le j\le n}|t_j-t_1|\le Rh).
$$

对 $\xi\in\bigcap_{j\ge1}\operatorname{Dom}E^j$，$0<h\le1$，有
$$
\boxed{\quad
  \|(Q_{n,h}-Q_n)\xi\|
      +h\,\|\sqrt E\,Q_{n,h}\xi\|
                     \le C_\xi\big(h+d_h(\xi)\big).
       \quad}                                                       \tag{1}
$$
这里只用有限阶平移图范数。证明如下。把 $U_h$ 写作 $p^{\otimes n}$ 的积分，固定第一点 $t$。所有点都等于 $t$ 的项是 $w_t^{n-1}$ 乘以 $f$ 在 $t$ 的近似单位，误差 $O(h)w_t^{n-1}$。其余核由 $\|f\|_\infty$ 上盖，且所有点与 $t$ 相距至多 $Rh$。故 $|U_h-U_0|\le C(h+\sqrt{D_h})$。

按[二重对易子 (1)](../review/local.md)，$\tfrac12[U_h,[2ab,U_h]]$ 等于
$$
 \begin{aligned}
   \Gamma_h&=\int p(dt)|T_h(t)|^2,\qquad
   T_h(t)=\frac n{h c_n}\int f(z)g_z'(t)p(g_z)^{n-1}\,dz .
 \end{aligned}
$$
这是先对有限个剖面的多项式用乘法法则。固定 $h$ 后在 $z$ 上取 Riemann 和，乘子和 $T_h(t)$ 都一致收敛。图极限可将二次型公式用在两个 Riemann 和之差上，将 $E$ 移到固定光滑输入，见下式。再按有界平移带逼近，可处理分母 $b$。展开 $p(g_z)^{n-1}$，其中 $n-1$ 点全等于 $t$ 的一项为
$$
            \frac{w_t^{n-1}}{h c_n}
                       \int f'(z)\chi((t-z)/h)^n\,dz ,
$$
因为 $\partial_t g_z=-\partial_z g_z$。其余项的模至多
$C h^{-1}(p([t-Rh,t+Rh])^{n-1}-w_t^{n-1})$。于是
$$
 \begin{aligned}
   \Gamma_h&\le C(1+h^{-2}D_h),\\
   \|\sqrt E Q_{n,h}\xi\|^2
      &=\Re\langle E\xi,b^{2n}U_h^2\xi\rangle
                        +\tfrac12\langle\xi,b^{2n-1}\Gamma_h\xi\rangle .
 \end{aligned}                                                      \tag{2}
$$
这里 $b$ 与 $p$ 强对易，$b^{2n-1}$ 在小 $b$ 端无奇性。结合普通范数估计即得 (1)。

## 临界指数的可和条件

对 $0<s<1$，定义
$$
        N_s(u)=\sum_{j\ge0} 2^{sj}
             \|\mathbf1_{[2^j,2^{j+1})}(\sqrt E)u\|.
$$
写 $\mathcal B_s$ 为此范数有限的空间。若
$$
                \sum_{j\ge0}2^{sj} d_{2^{-j}}(\xi)<\infty,         \tag{3}
$$
则 $Q_{n,h}\xi\to Q_n\xi$ 在 $\mathcal B_s$ 成立。事实上 $h/2\le r\le h$ 时，由 (1) 及单调性有
$$
        N_s((Q_{n,r}-Q_{n,h})\xi)
                     \le C h^{-s}(h+d_h(\xi)).
$$
在 $\sqrt E\le h^{-1}$ 用普通范数，在以上用一次图范数，两段均按几何级数求和。先逐二幂尺度相加，再取任意中间尺度即可。如果 $d_h(\xi)^2=O(h^\gamma)$，$2s<\gamma\le2$，则收敛速度为 $O(h^{\gamma/2-s})$。

在固定正紧 $b$ 带，允许另加真空，取 $s=\beta$。磁点在共同截止 $\sqrt E\le L$ 的代价是 $C L^\beta$，故其型连续于 $\mathcal B_\beta$ 的两槽。这里用频带延拓，与原来的点型在共同定义域相合。若 $n\ge3$ 为奇数，两槽同时满足 (3)，则 07 的逐格幂交换可直接传到实际的 $Q_n$，
$$
       \langle Q_n\xi,\Phi\eta\rangle-
       \langle\xi,\Phi Q_n\eta\rangle
                =f(y)\langle\xi,\operatorname{ad}_b^n\Phi\,\eta\rangle .
                                                                    \tag{4}
$$
同一结论适用于这里的带内平移光滑输入，07 估计中的 $Y$ 上确界由 $k$ 一次图支付，见[单枚磁点 (4)](selection.md#双槽中遗留的窄窗因子)。

## 晚楔的降低

现取 $\delta=\beta-1/2\in(0,1/4)$，$F(v,y)$ 实光滑紧支。记
$$
         \Phi_F\Omega=\int F(v,y)\phi(0,v,y)\Omega\,dv\,dy
$$
为真空腿的型，允许它没有 Hilbert 空间范数。由 t16w 磁质量 (1)，
$$
       \|\mathbf1_{\sqrt E\le L}\Phi_F\Omega\|\le C_F L^\delta
                              \qquad(L\ge1).                        \tag{5}
$$
事实上在 $db\,dk/b$ 下乘子为 $\widehat F(b,k)J1$，质量至多 $\sqrt{2b}\,L$。其平方积分由
$$
     C\int_0^\infty\!\int_{\mathbb R}
       |\widehat F(b,k)|^2
       \big((\sqrt b L)^{2\delta_-}+(\sqrt b L)^{2\delta}\big)
                                      \,dk\,\frac{db}b
$$
上盖。小端用 $\delta_->0$，大端用快速衰减。故可与 $\mathcal B_\delta$ 配对。平移光滑有界算子及其伴随在 $\mathcal B_\delta$ 上有界，因为在普通范数和 $\sqrt E$ 图范数上都如此。逐带分解输入后，对每一带的输出在原带高度上下分别用这两个上盖即得。

取 $A,C$ 为平移光滑有界算子，属于同一个晚楔
$W_D=\{u<0,\ v>D\}$ 的代数，$D>\sup_{\operatorname{supp} F}v$。设 $n\ge3$ 奇，$\xi=A\Omega,\eta=C\Omega$ 都满足 **$s=\delta$ 的 (3)**。则
$$
\boxed{\begin{aligned}
  &\langle C^*Q_n A\Omega,\Phi_F\Omega\rangle
                   -\langle\Phi_F\Omega,A^*Q_n C\Omega\rangle\\
  &\qquad=\int F(v,y) f(y)
      \langle A\Omega,(\operatorname{ad}_b^n\phi(0,v,y)) C\Omega\rangle
                                                           \,dv\,dy .
\end{aligned}}                                                      \tag{6}
$$
本式只按左右各自列出的配对使用。没有要求 $Q_n A\Omega$ 属于单个点型的图域。两槽的 $b$ 都不必有界。

为证，先说明 07 的正宽度交换在平移光滑向量上仍有 $O(h^{1-\beta})$ 误差。对固定整数 $m\ge1,j\ge0$ 和这种向量 $u$ 有
$$
 \|(1+b)^j H_{g_z}^m u\|+
        h\|\sqrt E (1+b)^j H_{g_z}^m u\|
                         \le C_{u,m,j}\sqrt h .                    \tag{7}
$$
这是 07 的 $Y$ 上确界估计用于 $(1+b)^j b^m u$，再用 (2) 的同一能量计算。新增的速度项是
$\tfrac12 m^2(1+b)^{2j} b^{2m-1}p(g_z)^{2m-2}p((g_z')^2)$，按 $Y$ 积分给 $O(h^{-1})$，其余用 $E u$ 和高阶 $b$ 范数即可。在两槽以 $\sqrt E\le1/h$ 合为一带，以上照 07 分段，另按 $1+b$ 分二幂带。若两端 $\sqrt E$ 截止量最大为 $L$，$1+b$ 截止量最大为 $B$，磁点代价为 $C L^\beta B^{\beta/2}$。用 (7) 的 $j=1$ 支付两个 $b$ 带的求和。于是双槽各含一份正次窄窗的项仍是 $O(h^{1-\beta})$。对固定 $h$，先取 $b$ 的正紧带及零分量，用磁点共轭的 $n$ 次导数。再由 (7) 及平移图逼近去带。因 $g_z(y)=0$ 处精确交换，需估计的 $z$ 段长至多 $Rh$，故按 07 原证得到涂抹后的正宽度等式。

最后，对固定 $h$ 用 t16w [磁点 (5)](../../20261211-conformal-locality/shellflux/point.md#借一枚晚楔去掉真空腿限制)，将未含荷的一侧算子移过磁点。其余一侧由 (7) 在点型域内。所得左边恰为 (6) 左边将 $Q_n$ 换成 $Q_{n,h}$。用 (3)、(5) 取极限即得。对真空槽 $C=1$，另一槽可用任意平移光滑 $\xi$，不需 $A$，此时第二项为零。

## 涉及的缺口

若实际谱有足够的窄簇靠近精确同点，$d_h$ 可以趋于零却不满足 (3)。因此不能只由强收敛或由 07 [跨楔的磁场乘积 (7)](../../20261211-ising-c4-07-radial-comparison/chart/leibniz.md#跨楔的磁场乘积)得到 (6)。与不满足 (3) 时仍成立的必要条件见[紫外占据](ultraviolet.md)。
