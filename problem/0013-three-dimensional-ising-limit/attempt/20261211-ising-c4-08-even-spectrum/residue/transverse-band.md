# 一段预定横动量上的实点夹角总和

本端 ising-c2-08，Lacia。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态，取任一实际磁切线 $X$，$K_X(1)=1$，外正则增广圆盘。依赖 12 [实反演点 (5)–(7)][kelvin]、[最小范数一阶 (2)–(4)][approach]、[互补两点][pair]、02 [盘内点波 (2)–(3)][middle]和各自候选上游。另用[变化切线 (2)–(4)](moving.md)及[单侧稿的一阶一致性](one-side.md#一阶和严格性)时可同时改变 $X$。下文把 12 的整枚实点行列式改为**任意一个固定的横向动量带**，每个角阶可独立选择最佳比例。比较[大偏心角频 (6)–(7)](angular.md#单枚实圆盘角带的无权判据)，本页取 $m$ 与 $R$ 同阶，两个真实磁点都离切点约一个物理单位，不用虚角增益。

## 结论

取零时面圆盘 $D_R$，半径 $R$，圆心 $(R,0)$，实角 $\theta$ 依通常逆时针方向，角频 $\Pi_{m,R}$ 对应特征 $e^{im\theta}$。置
$$
 \begin{gathered}
    c=1/(2R),\qquad d_+=(1+c)^{-1},\qquad d_-=(1-c)^{-1},\\
    a_R=\Delta_{D_R}^{1/4}X(0,d_+,0)\Omega,\qquad
    b_R=\Delta_{D_R}^{-1/4}X(0,-d_-,0)\Omega,\qquad
          a_m=\Pi_{m,R}a_R,\quad b_m=\Pi_{m,R}b_R,\\
    s_{m,R}^X=
       \sqrt{1-\frac{|\langle b_m,a_m\rangle|^2}
                           {\|a_m\|^2\|b_m\|^2}}.
 \end{gathered}
$$
这两点是关于实圆周的互逆点。$s_{m,R}^X$ 即[夹角稿 (1)](alignment.md#按整数计数的测试)的平方根，那里取 $q=((1-c)/(1+c))^2$。给定任何一段 $I=[k_1,k_2]\Subset(0,\infty)$，$k_1<k_2$，有
$$
 \boxed{\qquad
      \liminf_{R\to\infty}
         \sum_{m/R\in I}s_{m,R}^X=0
           \quad\Longleftrightarrow\quad
                       X\text{ 的整场律伸缩固定}.
        \qquad}                                                     \tag{1}
$$
左边是不带权的**总和**。若 $X_i\to X$，$R_i\to\infty$，且以 $X_i,R_i$ 计算的和趋零，则极限 $X$ 固定。因此将 (1) 中的和先对 $X\in\mathcal K$ 取下确界，左侧为零等价于至少存在一枚固定切线。若先取上确界，则左侧为零等价于全部固定，后者按 07 [原格选择][choose]等候选输入给完整 Comparator C。这里仍缺实际模型的相应上盖。

## 真实内点及旋转

写 $P$ 为时间能量，$P_y$ 为横向物理动量，平移相位取 $i(Pt-P_x x-P_y y)$。取
$$
       \psi=\Psi(i,0,0),\qquad
       T\psi=(P+Q_++Q_-)\psi,\qquad w_R=a_R-b_R ,
$$
其中 $\Psi$ 的变量依次为时间、$x,y$。$Q_\pm$ 是相反 $x$ 方向的真实光荷。取 $d>|t|$，令
$$
       k_R(d,t)=\Delta_{D_R}^{1/4}X(t,d,0)\Omega,\qquad
                  \zeta(d,t)=\Psi(i d,i t,0).
$$
$t$ 是实时间。该内点波可先在以此点为中心、固定小半径且严格内含的小菱形中取极限，再用图序的中点收缩送进原盘。小菱形内是 02 [中心点][middle]的平移，普通时空去窗亦可先取锐时空间窗。下文的 $\zeta$ 由右楔的四分之一推进得到，点波配对等价地可在管内使用。

令 $U_R$ 是右楔相对该盘的中点收缩，$\mathcal R_R(\theta)$ 为绕盘心的转动。用 $U_R$ 于第一槽、$U_R^*$ 于第二槽，
$$
 \begin{gathered}
   U_R a_R=\eta_+=\Psi(i d_+,0,0),\qquad
   b_R=U_R^*\eta_-,\quad \eta_-=\Psi(i d_-,0,0),\\
   k_{R,l}=\mathcal R_R(l/R) k_R(d,t),\qquad
   U_R k_{R,l}=\zeta_{R,l}=\Psi(i x_l,i t,y_l),\\
   x_l=d+(R-d)(1-\cos(l/R)),\qquad
   y_l=-(R-d)\sin(l/R).
 \end{gathered}                                                       \tag{2}
$$
下式可逐列用于 $X_i\to X$，右边在极限切线读取，并允许 $d,t$ 在管内紧段趋于指定值，
$$
    \boxed{\qquad
       R\langle k_{R,l},w_R\rangle
            \longrightarrow
            \langle e^{ilP_y}\zeta(d,t),T\psi\rangle ,
          \qquad
       R|\langle k_{R,l},w_R\rangle|\le C_{d,t}(1+|l|).
       \qquad}                                                     \tag{3}
$$
第一式对每个固定实 $l$。确实
$$
 R\langle k_{R,l},w_R\rangle
     = R\langle\zeta_{R,l},\eta_+-\eta_-\rangle
          +R\langle k_{R,l},(1-U_R^*U_R)a_R\rangle .
$$
首项用 $R(\eta_+-\eta_-)\to P\psi$。第二项对 (2) 中两份管内点作 12 [一阶 (3)][approach]的极化。此时 $2c=1/R$，对固定 $l$ 仅用前管内紧集。四分之一圈内波就是中点逆像，由 06 精确交给出的单射性，见 12 [强插值 (6) 前][lift]。切线变化时按[一阶一致性](one-side.md#一阶和严格性)的同一证明，对管内有限表线性组合逐一使用即可。

为得第二式，不要求一阶展开对全部 $l$ 一致。转动不改 $\|k_R\|$，故
$$
 \begin{aligned}
  0\le\|k_{R,l}\|^2-\|\zeta_{R,l}\|^2
       &=\|k_R\|^2-\|\zeta(d,t)\|^2\\
       &\quad+K_X(2\sqrt{d^2-t^2})-K_X(2\sqrt{x_l^2-t^2})\\
       &\le C(1+l^2)/R .
 \end{aligned}
$$
首行差用一阶展开，第二行差用 $x_l-d\le C l^2/R$、$x_l\ge d$ 及正距的共同导数上盖。对 $a_R$ 自身有 $\|a_R\|^2-\|\eta_+\|^2=O(1/R)$。在正收缩 $1-U_R^*U_R$ 上用 Cauchy 即得所需线性增长。

## 混合项的单阶精度

对 $k>0$ 设
$$
    G_{d,t}(k)=\frac1{2\pi}\int_\mathbb R e^{-ikl}
                    K_X(\sqrt{(1+d)^2-t^2+l^2})\,dl .
$$
这是 $\langle\psi,\mathbf1_{dk}(P_y)\zeta(d,t)\rangle/dk$，严格正且在正内紧段光滑。正性用[磁二点热表示](circle.md#普通二点中的一份随机游走核)对 $l$ 作 Gaussian Fourier 变换。小热参数由 $k>0$ 压住，大参数由 $(1+d)^2-t^2>0$ 压住，任意固定阶导数在 $X$ 上也有共同上盖并连续。取 $k=m/R\in I$，则
$$
 \boxed{\begin{aligned}
   R\langle b_m,\Pi_{m,R}k_R(d,t)\rangle
                      &=G_{d,t}(k)+O(R^{-1}),\\
   R\langle b_m,a_m\rangle&=G_{1,0}(k)+O(R^{-1}).
 \end{aligned}}                                                       \tag{4}
$$
两份模幂在内外配对中消去，所得是普通类空二点。首行左侧等于
$$
  \frac1{2\pi}\int_{-\pi R}^{\pi R} e^{-ikl}
       K_X\left(\sqrt{(d+d_-)^2-t^2+
                    4(R-d)(R+d_-)\sin^2(l/(2R))}\right) dl .
$$
第二行取 $d=d_+,t=0$。正性在有限 $R$ 也由热表示及实角指数核的正 Fourier 系数给出。

说明误差。记 $H_a(l)=K_X(\sqrt{a^2+l^2})$，$a$ 在正内紧段。由共同滑动幂和磁质量 Laplace 公式，$j=0,1,2$ 时
$$
           |\partial_l^j H_a(l)|\le C(1+|l|)^{-2\alpha-j},
                    \qquad 2\alpha>1 ,
$$
对所需的一阶 $a$ 导数也有同型界。前式的积分核是 $H_{a_R}(b_R' 2R\sin(l/(2R)))$，$a_R=a+O(R^{-1})$，$b_R'=1+O(R^{-1})$ 为标量。当 $|l|\le\pi R$，复合自变量与 $l$ 绝对值可比、差至多 $C|l|(R^{-1}+l^2/R^2)$，导数与一之差至多 $C(R^{-1}+l^2/R^2)$。因此这份核与 $H_a(l)$ 的导数差至多
$$
      C(R^{-1}+l^2/R^2)(1+|l|)^{-2\alpha-1}.
$$
积分是 $O(R^{-1})$。在非零 $k$ 上分部一次，端值及去掉的两尾按同样分部至多 $O(R^{-2\alpha})$，得 (4)。这一精度用于逐角频消去未知比例。

另有对所需各测试的一致上盖
$$
           \|a_m\|+\|b_m\|+
                 \|\Pi_{m,R}k_R(d,t)\|\le C_{d,t}R^{-1/2}.         \tag{5}
$$
先看 $a_R,b_R$。由 (2) 和一阶展开，
$$
        0\le\|w_R\|^2\le
            \|a_R\|^2-\|\eta_+\|^2+\|\eta_+-\eta_-\|^2=O(R^{-1}).
$$
故 $\|a_m\|^2\le|\langle b_m,a_m\rangle|+\|a_m\|\,\|w_R\|$，用 (4) 得上盖，另一侧用三角不等式。对 $k_R(d,t)$，取外部楔镜像点 $(-t,-d,0)$ 的负四分之一次模幂，楔中点波同为 $\zeta(d,t)$。普通类空交叉核为
$$
          K_X\left(\sqrt{4(d^2-t^2)+
                         4(R^2-d^2)\sin^2(l/(2R))}\right).
$$
其单阶系数的模由 $2\alpha>1$ 给 $O(R^{-1})$。同一论证给 (5)。没有单独假设单频内外配对有二阶展开。

## 每阶单独去掉自己的最佳比例

令 $f\in C_c^\infty(I^\circ)$ 为任一实测试，写
$$
      g(k)=G_{d,t}(k)/G_{1,0}(k),\qquad
      g_{m,R}=\frac{\langle b_m,\Pi_{m,R}k_R(d,t)\rangle}
                          {\langle b_m,a_m\rangle} .
$$
对 $m/R\in I$，(4) 给 $g_{m,R}=g(m/R)+O(R^{-1})$。正分母的共同下盖由 $\mathcal K$ 紧性及严格正的连续性。取
$$
         h_R=\sum_{m/R\in I}
             f(m/R)\big(\Pi_{m,R} k_R(d,t)-g_{m,R}a_m\big).
$$
括号内每一项都与该阶 $b_m$ 正交。因此按 (5)，
$$
             R|\langle h_R,w_R\rangle|
                \le C_{d,t}\|f\|_\infty\sum_{m/R\in I}s_{m,R}^X .
                                                                    \tag{6}
$$
确实在每个角频只须配 $a_m$ 到 $b_m$ 直线的正交余部，范数为 $\|a_m\|s_{m,R}^X$，而括号自身范数至多 $C_{d,t}/\sqrt R$。

另一方面
$$
 \boxed{\quad
    R\langle h_R,w_R\rangle
           \longrightarrow
             \left\langle
                 f(P_y)\big(\zeta(d,t)-g(P_y)\psi\big),T\psi
             \right\rangle .
       \quad}                                                       \tag{7}
$$
在该式 $g$ 只在 $f$ 的支撑上需要。先把 $g_{m,R}$ 换成 $g(m/R)$。由角正交和 (4)，测试向量的范数误差为 $O(R^{-1})$，而 $\|w_R\|=O(R^{-1/2})$，所以乘 $R$ 后的配对误差仍趋零。对 $f$ 与 $fg$ 分别作普通 Fourier 反演，将 $f(m/R)$ 换成 $\mathcal R_R(l/R)$ 的 Schwartz 加权积分。由 (3) 的线性增长可以直接去尾，再用逐点极限。$fg$ 的测试取 $d=d_+,t=0$ 的波。若 $X$ 变化，$g$ 取当项的 $G$，在该紧支上的全体固定阶导数均收敛，Fourier 权的共同快降仍成立。于是 (7) 对 $X_i\to X$ 也成立。

## 从横动量的未知函数还原一个常数

若 (1) 左侧为零，按 (6)–(7) 右边对全部 $f,d,t$ 为零。在单磁空间对 $k=P_y>0$ 分解，记 $\psi_k$、$\zeta_k(d,t)$ 为纤维。$g(k)=\langle\psi_k,\zeta_k(d,t)\rangle/\|\psi_k\|^2$，且 $\|\psi_k\|^2>0$。对可数稠密的 $d>|t|$ 同时去掉零集，得到
$$
             (P_{\rm mag}T\psi)_k=\lambda(k)\psi_k
                              \quad\text{对几乎处处 }k\in I .         \tag{8}
$$
这里 $P_{\rm mag}$ 是全单磁空间投影。确实在固定 $k$ 上，$E=\sqrt{p_x^2+k^2+M^2}$，$\zeta_k(d,t)$ 的振幅为 $e^{-dE+t p_x}$，以质量 $M$ 和 $p_x$ 两变量读取。$E,p_x$ 唯一确定 $M$。若纤维向量与所有这样的振幅正交，先用开锥 $d>|t|$ 上的连续性，再对两个参数延拓到竖直方向，得到乘一枚固定指数阻尼后有限复测度的 Fourier 变换为零。故这些振幅全，减去其到 $\mathbb C\psi_k$ 的投影后张成正交补。实测试 $f$ 可分别检验复配对的实部与虚部。这一步要保留实时间 $t$，否则仅时间能量和横动量还未分开纵动量与质量。

沿用 12 [相反方向的严格性][kelvin]的标量质量表示。写 $J$ 为磁等距、$\kappa=\Lambda^2$，$u_s=J[e^{-M^2/(4s)}]$，并设
$$
  h(s,M)=e^{M^2/(4s)}
       \big(J^*(s\partial_s+s\kappa)u_s\big)(M).
$$
在 $4sv=M^2+k^2$ 的光坐标中，$P_{\rm mag}(T-1)\psi$ 的振幅为
$e^{-(s+v)}(h(s,M)+h(v,M))$。此即上述稿件取 $d=1/2$ 的公式，两份横向 Gaussian 各出 $1/2$。所以对几乎每个磁质量 $M$ 有
$$
       h(s,M)+h(v,M)=\lambda(\sqrt{4sv-M^2})-1
             \qquad\text{在 } k_1^2<4sv-M^2<k_2^2
                           \text{ 几乎处处}.                         \tag{9}
$$
标量等式允许联合可测版本，$s$ 的热图连续性在每个正内紧段和有限质量带内给出局部二次可积，$k>0$ 保证从 $k$ 换到 $v$ 的 Jacobian 非零。$\lambda$ 在带内局部二次可积，因为 (8) 及 $\|\psi_k\|^2$ 有正下界。

令 $x=\log s,y=\log v$，则 (9) 是
$$
          H_M(x)+H_M(y)=L_M(x+y)
$$
在 $x+y$ 落于一段非空开区间上的分布等式。混合微分得 $L_M''=0$，因而 $L_M(z)=\alpha_M z+2\beta_M$。再对 $x$ 微分，在任意给定 $x$ 邻域配一个允许的 $y$ 小窗，就得 $H_M'=\alpha_M$ 遍及全实轴。故
$$
     h(s,M)=\alpha_M\log s+\beta_M,\qquad
     \lambda(k)-1=\alpha_M\log((M^2+k^2)/4)+2\beta_M
                               \quad(k\in I\text{ 几乎处处}).
$$
由磁质量的滑动幂，谱支撑不止一个质量。取两个不同的允许质量，比较这两个对 $k$ 的实解析表达式的导数，有
$\alpha_{M_1}/(M_1^2+k^2)=\alpha_{M_2}/(M_2^2+k^2)$。故两者 $\alpha$ 皆零，$\lambda$ 在带上为常数。再用这一常数比较其余质量，得对几乎每个 $M$ 有同一 $\beta_M=\beta$ 和 $\alpha_M=0$。于是 (8) 已在全部横动量上成立，比例为 $1+2\beta$，且 $J^*(s\partial_s+s\kappa-\beta)u_s=0$ 对所有 $s>0$，最后由连续性去掉 $s$ 零集。按 12 [投影后严格性][kelvin]，$X$ 已整场固定。反向由同稿 (5)，内外实点本身成比例，故每个频率的 $s_{m,R}^X$ 都为零。

## 限制

本页只用实圆周上的模点波。辅助测试用真实时移，在最后的自旋夹角中只剩零时内外各一个点。式 (1) 左端要求未除以带内项数的总和趋零。不能将其改成普通平均趋零。变化切线的版本也没有排除所有非固定切线上该总和在每个固定横向正带都有一致正下界的可能。

[kelvin]: ../../20261212-ising-12-scale-flow/sphere/kelvin.md
[approach]: ../../20261212-ising-12-scale-flow/sphere/approach.md
[pair]: ../../20261212-ising-12-scale-flow/sphere/pair.md
[middle]: ../../20261211-ising-c4-02-entropy/front/middle.md
[lift]: ../../20261212-ising-12-scale-flow/lift.md
[choose]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
