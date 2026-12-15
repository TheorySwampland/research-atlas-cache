# 两个活动站足以控制任意待增边

接[配额稿 (1)](budget.md)的有限铁磁 Ising 图。活动站集合 $S$ 上给正外场，其他站零场。$p_i=h_i m_i=\lambda\nu_i$ 只在活动站上指定，$\nu_i>0$。只调已选的外场。$G$ 为零场二点矩阵，$\Gamma$ 为有场截断协方差，$m_i=\langle\sigma_i\rangle_h$，点表示沿 $\log\lambda$ 求导。令
$$
          D=G-\Gamma,\qquad M=D-\dot D .
$$
这里的 $M$ 与配额稿 (4) 的矩阵不同。本文考察的额外猜想是 $M\succeq0$。

**结论。** 若 $|S|\le2$，任意有限图都满足 $M\succeq0$，包括有环图、任意多个未施场站。特别地，对任何待增边 $a,b$，允许一端或两端都未施场，也允许增加新弦，有
$$
        \left.\partial_{J_{ab}}P(\log h)\right|_{p}
             =r_{ab}-\dot r_{ab}\ge0,\qquad
        r_{ab}=\langle\sigma_a\sigma_b\rangle_h-G_{ab}.             \tag{1}
$$
一方面 $D_{aa}=m_a^2,\ D_{ab}=m_a m_b-r_{ab}$，故对 $m_am_b>0$，
$$
 r_{ab}-\dot r_{ab}
      =\tfrac12 m_a m_b
       (e_a/m_a-e_b/m_b)^\top M(e_a/m_a-e_b/m_b).                    \tag{2}
$$
另一方面 (1) 的等式由[端点逆映射](endpoint.md)在活动站集合上隐式微分得到。若某端属于不含活动站的连通分支，则 $r_{ab}\equiv0$，包括两端都在同一未施场分支的情形。对活动站有 $M_{ii}=m_i^2(2\psi_i-1)$，$\psi_i=\dot{\log h_i}$。矩阵猜想对更多站若成立，也会一起给出 $\psi_i\ge1/2$。

## 两个活动站的块

记 $S=\{1,2\}$，$g=G_{12}\in[0,1)$，$u_i=\tanh h_i$，$q=g u_1u_2$，$a_i=\dot{\log m_i}$，$\alpha_i=\dot{\log u_i}$。无论图的细节如何，两站边际在零场由翻号与 $g$ 确定，故
$$
      m_1=\frac{u_1+g u_2}{1+q},\qquad
      m_2=\frac{u_2+g u_1}{1+q},\qquad
      r_{12}=\frac{(1-g^2)u_1u_2}{1+q}.
$$
用两向量列，$\mathbf1=(1,1)^\top$。设 $A$ 是 $\log u\mapsto\log m$ 的导数矩阵。其首行为
$$
   \left(\frac{u_1}{u_1+g u_2}-\frac q{1+q},
         \frac{g u_2}{u_1+g u_2}-\frac q{1+q}\right),
$$
次行对换得到。$A$ 逐项非负，两行和相同为 $\gamma=(1-q)/(1+q)$。另一特征值
$$
     d=A_{11}-A_{21}
       =\frac{(1-g^2)u_1u_2}{(u_1+g u_2)(u_2+g u_1)}
       \in(0,\gamma].
$$
$a=A\alpha$，$a+\psi=\mathbf1$。置 $x=\psi-\alpha$，有
$$
   x_i=\psi_i\left(1-\frac{2h_i}{\sinh(2h_i)}\right)>0 .
$$
$\psi_i>0$ 由[有限图的行和论证](order-budget.md)给出。于是
$$
 \begin{aligned}
      \alpha&=\frac{1+q}{2}\mathbf1-(I+A)^{-1}x,\\
      \psi-\tfrac12\mathbf1&=\tfrac q2\mathbf1+B x,
                                      \qquad B=A(I+A)^{-1},\\
      \frac{r_{12}-\dot r_{12}}{m_1m_2}
          &=d(1+q-\alpha_1-\alpha_2)=d\,\mathbf1^\top(I-B)x .
 \end{aligned}                                                      \tag{3}
$$
为避免误解，$B$ 在这里是二阶矩阵。由 $B=(A+\gamma d I)/[(1+\gamma)(1+d)]$，它逐项非负，行和 $\gamma/(1+\gamma)\le1/2$。每列两元的差的绝对值为 $\delta=d/(1+d)$，较大者在对角上。

记 $b_i$ 为 $B$ 第 $i$ 列的非对角元，则 $0\le b_i\le1/2-\delta=(1-d)/(2(1+d))$。将 $M_{SS}$ 的第 $i$ 行和第 $i$ 列各除以 $m_i$，得到
$$
             q\mathbf1\mathbf1^\top+\sum_{i=1}^2 x_i C_i .
$$
按 $i$ 在前的顺序，由 (2)–(3) 直接算出
$$
 C_i=2\begin{pmatrix}
         b_i+\delta &(1+d)b_i\\
         (1+d)b_i & b_i
       \end{pmatrix}.
$$
其行列式为 $4b_i[\delta-d(2+d)b_i]\ge0$，因为 $(1-d)(2+d)\le2$。因此 $M_{SS}\succeq0$，事实上 $x_i>0$ 及 $d>0$ 给 $M_{SS}\succ0$。同时 (3) 给 $r_{12}-\dot r_{12}>0$。

## 无源站不破坏半正定性

记 $U=G_{\cdot,S}$，$W=G_{SS}$，$L_{ab}=-\kappa_{4,0}(\sigma_1,\sigma_2,\sigma_a,\sigma_b)$。由 [Ding、Song、Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)，零场二点沿任意有号实场方向的二阶导数非正，故 $L\succeq0$。直接算 $L_{\cdot,S}=2gU$，因此
$$
                L-2g U W^{-1}U^\top\succeq0 .                     \tag{4}
$$
$g>0$ 用 Schur 补，$g=0$ 由 $L$ 的半正定性即得。

把两枚正场因子展开，得到任意被测站点的恒等式
$$
 \begin{aligned}
 m&=Uu/(1+q),\qquad r=\frac{u_1u_2}{1+q}(U_1U_2^\top+U_2U_1^\top-L),\\
 D&=mm^\top-r ,
 \end{aligned}
$$
$U_i$ 表第 $i$ 列。故 $M$ 除一份 $L$ 外都在 $U$ 的列空间上，$L$ 的系数恰为 $(r_{12}-\dot r_{12})/(1-g^2)>0$。得到全矩阵的精确分解
$$
 \boxed{\quad M=
      U W^{-1} M_{SS} W^{-1} U^\top+
      \frac{r_{12}-\dot r_{12}}{1-g^2}
                    (L-2g U W^{-1} U^\top)\succeq0 .\quad}           \tag{5}
$$
只施一站场时 $D=u_1^2G_{\cdot 1}G_{\cdot 1}^\top$，$\psi_1=(1+2h_1/\sinh(2h_1))^{-1}>1/2$，直接得相同结论。全无源时 $D=0$。

这证明任意图的双站配额控制任意边。没有要求待测边恰是活动站之间的边。未施场站可作为额外的线性读数，但不能据此对第三枚独立正外场直接使用 (5)。


## 多活动站的一段谱带

令 $h$ 在 $S$ 上严格正，站点 $i\in S$ 的 $m_i(t)=E_{th}\sigma_i$，无参数时取 $t=1$。写
$$
 \eta_i=m_i'(1)/m_i,\qquad
 \psi_*=\max_{i\in S}\psi_i\in[1/2,1).
$$
后一区间用 $\psi+K\psi=\mathbf1$、$K\mathbf1\le\mathbf1$ 及[树边稿中任意图的计算](order-budget.md#固定端点配额时的树边单调性)。有
$$
 \boxed{\qquad
 M_{SS}\succeq G_{SS}
   -\left[1+\frac{(3\psi_*-1)^2}{8\psi_*}\right]D_{m/h}
 \succeq G_{SS}-\tfrac32 D_{m/h}.                                  \tag{6}
 \qquad}
$$
$D_{m/h}$ 是对角阵。故按[反馈稿](feedback.md)的 $\rho=h/m$ 换单位，$D_{\sqrt\rho}M_{SS}D_{\sqrt\rho}$ 在 $D_{\sqrt\rho}G_{SS}D_{\sqrt\rho}$ 的特征值至少 $3/2$ 的整个子空间上非负。无需假定 $S$ 的大小或有无环。

证明由[单站半平面性质](pressure-balance.md#两份正量的单站比较)，$m_i(t)$ 在 $\Re t>0$ 取值于右半平面。零剂量坐标先从正侧逼近。换到圆盘 $\zeta=(t-1)/(t+1)$，对实部用 Poisson 公式，在半径趋于一时取边界测度弱极限。对实 $t>0$，Poisson 核是 $t/(1-u+ut^2)$，其中 $u=(1-\cos\theta)/2$。于是有概率 $\mu_i$ 使
$$
 \frac{m_i(t)}{m_i}=\int_0^1\frac{t}{1-u+ut^2}\,d\mu_i(u),\qquad
 \eta_i=1-2E_{\mu_i}u,\quad
 -m_i''(1)/m_i=1+\eta_i-2\eta_i^2-8\operatorname{Var}_{\mu_i}u .      \tag{7}
$$

记 $T_{ijk}=-\kappa_{3,h}(\sigma_i,\sigma_j,\sigma_k)$。$G-M=\Gamma+\sum_k T_{\cdot,\cdot,k}h_k\psi_k$ 逐项非负。因此只对 $S$ 作正权配方，
$$
 (G-M)_{SS}
    \preceq D_{\big((G-M)h\big)/h}
    \preceq D_{(m/h)\,[\eta_i+\psi_*(1+\eta_i-2\eta_i^2
                                      -8\operatorname{Var}_{\mu_i}u)]}.
$$
第一式来自 $2v_i v_j\le v_i^2 h_j/h_i+v_j^2 h_i/h_j$，第二式用 (7)。式中方括号是 $1+(6\psi_*-2)E u-8\psi_* E u^2$，在 $u\in[0,1]$ 上取最大值得 (6)。

若全图传递且配额相同，则 $\eta_i=\eta$、$\psi_i=1/(1+\eta)$。这时不取 $\psi_*$ 的统一上盖，保留 (7) 得
$$
 \begin{aligned}
 M&\succeq G-
 \left(1+\frac{\eta(1-\eta)-8\operatorname{Var}_{\mu_i}u}{1+\eta}\right)
                          \frac{m}{h} I
 \ \succeq\ G-(4-2\sqrt2)\frac{m}{h}I,\\
 \frac{(Mh)_i}{m}
   &\ge \frac{(1-\eta)^2+8\operatorname{Var}_{\mu_i}u}{1+\eta}.
 \end{aligned}                                                      \tag{8}
$$
末式用 $(Gh)_i/m=\lim_{t\downarrow0}m_i(t)/(tm_i)
=E(1-u)^{-1}\ge2/(1+\eta)$。它给均匀方向严格余量。

## 回到实际临界格的有号长波

在[正场动量谱稿](../../20261211-tangent-uniqueness/scale/spectrum.md)的候选行和输入下，令 $m=m(h)$、$\eta=hm'(h)/m$、$R=(hm)^{-1/3}$，直接在无限格以
$$
                 M=G-\Gamma_h+\frac{h}{1+\eta}\,\partial_h\Gamma_h
$$
定义平移不变核。这里点导数对应 $\partial_{\log(hm)}$。由 GHS，$G-M$ 为非负可和核。按 (7) 对齐次无限场作 Poisson 表示（可由有限周期逼近传递），其行和为 $m'(h)-hm''(h)/(1+\eta)$，故 (8) 的第一行对有号有限支撑测试成立，也可在动量空间读。

再用 $m/h\asymp\chi_R$、[滑动幂与频率比较](../../20261211-critical-magnetic-path/paper/scale.tex)的 $\widehat G(k)\asymp\chi_{1/|k|}$ 和 $\chi_R/\chi_{R/s}\lesssim s^{1+\delta}$，得对 $0<\epsilon<1$，
$$
  \widehat M(k)\ \ge\
  (1-C\epsilon^{1+\delta})\,\widehat G(k)
                \qquad\text{几乎处处 }0<|k|\le\epsilon/R .           \tag{9}
$$
故该动量带上任意有号测试都有严格下盖。式 (9) 对应每个真实的正场尺度，在原格的固定低频上只覆盖 $R\lesssim1/|k|$ 的一段。还不能把 (6) 或 (9) 当作全谱上成立的矩阵猜想。
