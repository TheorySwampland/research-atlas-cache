# 临界有效作用的精确二阶梯度项

## 1　候选定理

采用[对偶均匀源 (1)–(11)](analyticsmooth.md)、[实背景分盒 (2)](analyticbox.md)及其候选输入。记号沿用这两稿。对任意实际临界磁切线 $X$，$v$ 为任意实紧支 $C^2$ 磁化，$v_L(y)=v(y/L)$。有
$$
 \boxed{\quad
    L^{-3}\Gamma_X(v_L)
      =\int p_X^*(v)
         +L^{-2}\int_{\{v\ne0\}} Z_X(v)|\nabla v|^2+o(L^{-2}),
 \quad}                                                            \tag{1}
$$
其中 $q_X=(p_X')^{-1}$，
$$
      Z_X(u)=
        \frac{\int |z|^2 C_{X,q_X(u)}(z)\,dz}{12\,p_X''(q_X(u))^2}
                  \asymp \frac1{R g_X(R)^2},\qquad |u|=g_X(R).
$$
$C_{X,t}$ 为均匀外场 $t$ 的连通磁二点。二阶系数严格正且有限（$u\ne0$），梯度项允许任意零集。误差统一于全部实际切线、固定公共紧支和有界 $C^2$ 范数。这里的系数由**非零磁场下**的均匀二点计算，未假定临界零场的零动量顶角解析。

为看出此式相对于[大磁化首项](actionlimit.md)的增量，取 $Y=S_r X$，$L=1/r$，换单位得到
$$
     r^3\Gamma_X(g_X(r)v)=
       \int p_Y^*(v)+r^2\int_{\{v\ne0\}}Z_Y(v)|\nabla v|^2+o(r^2).
                                                                    \tag{2}
$$
若 $X$ 为伸缩固定点，$g_X(r)=r^{-\Delta}$，则 $Z_X(u)=Z_X(1)|u|^{1/\Delta-2}$，且 $p_X^*(u)=p_X^*(1)|u|^{3/\Delta}$。此时用 $t\to\infty$ 作磁化幅度，上式变成
$$
   \Gamma_X(tv)=t^{3/\Delta}p_X^*(1)\int |v|^{3/\Delta}
       +t^{1/\Delta}Z_X(1)\int_{\{v\ne0\}} |v|^{1/\Delta-2}|\nabla v|^2
       +o(t^{1/\Delta}).
$$
积分中的幂在横截零点处可奇异。一般情形中两项的标签仍可同时流动。

## 2　需要反演的误差

省去下标 $X$。置 $h=q(v)$，$h_L(y)=h(y/L)$，$e(y)=v_L(y)-DP(h_L)(y)$。直接按[实背景分盒](analyticbox.md)中 $\Gamma_{h_L}$ 的定义计算，
$$
    \Gamma(v_L)-\int p^*(v_L)
             =\int p(h_L)-P(h_L)+\Gamma_{h_L}(e).                 \tag{3}
$$
首个差正好是[对偶均匀源式 (1)](analyticsmooth.md)所求量。不能只靠原点附近的反演作最后一项的微扰估计，因为 $h_L$ 的方差可能增长。下面证明对真实逆映射有
$$
                              \Gamma_{h_L}(e)=o(L).                 \tag{4}
$$

## 3　根据磁化和斜率定局部长度

设支撑包含在最大范数球 $B(0,B)$ 内，$B\ge1$。对每个物理点 $y=Lx$，定义 $R=R(y)$ 为唯一正解
$$
     g(R)=|v(x)|+|\nabla v(x)|R/L+(R/L)^2,\qquad
     \epsilon(y)=\frac{|\nabla v(x)|R/L+(R/L)^2}{g(R)}.             \tag{5}
$$
$g$ 严格递减取遍正轴。于是 $0<\epsilon\le1$，$R$ 有统一正下界，$R/L\to0$ 一致。对 $|y'-y|\le R$，有
$$
           R(y')\asymp R,\qquad
           \epsilon(y')\asymp\epsilon(y).
$$
事实上将右侧三项用同一个 $R$ 在两点比较，后两项之和双向可比，由梯度 Lipschitz 及保留的 $(R/L)^2$。首项之差也由后两项控制，故两点之和可比，滑动幂给出所述结论。

为处理无穷远，置
$$
       R_*(y)=R(y)+(|y|_\infty-2BL)_+ .
$$
$\inf_{y'}(R_*(y')+|y-y'|_\infty)$ 与 $R_*(y)$ 可比。对于 $R$ 部分，用上述邻域比较，若距离更大就用距离本身。对附加部分用 Lipschitz 性。取下确界的小固定倍数为 $\rho$，可取 $\rho\le R_*/1000$ 且 $1/1000$-Lipschitz。则
$$
                   N_{B(y,10\rho(y))}(h_L)\le C .                  \tag{6}
$$
在内区，$|v_L|\lesssim g(R)$ 于半径 $R$ 的球上，故 $|h_L|\lesssim1/M(R)$，由[对偶均匀源 (5)](analyticsmooth.md)及滑动幂。把球内源单独取出算真空方差，由二点积分即得 (6)。在 $|y|_\infty>2BL$ 时该小球同支撑分离。于是可用[实背景分盒 (2)](analyticbox.md)。

## 4　抵消一次空间变化

对内区以 $y$ 为中心，将长度单位换成 $R$，磁化单位换成 $g(R)$，源单位相应为 $1/M(R)$。在新单位中，固定中心处磁化轮廓值为 $u=v(x)/g(R)$，$|u|=1-\epsilon$。由[对偶均匀源 (2)](analyticsmooth.md)的局部磁上盖及一阶空间差分界，回到原单位，
$$
             |e(y)|+ R|\nabla e(y)|\le C g(R).
$$
导数取弱导数的几乎处处值。为保留二阶 Taylor 余量，另置
$$
       a(y)=\frac{|\nabla v(x)|R}{L g(R)}
                       +\frac{R}{L\sqrt{g(R)}} .                    \tag{7}
$$
$a$ 介于 $\epsilon$ 与 $2\sqrt\epsilon$ 之间。在上述相邻点 $a$ 也双向可比，由梯度 Lipschitz 性和 $R/L\lesssim\sqrt{g(R)}$。任取固定小 $\delta>0$，有
$$
    |e(y)|\le C_\delta g(R)a^{2-\delta},\qquad
    |\nabla e(y)|\le C_\delta g(R)R^{-1}a^{1-\delta}.                \tag{8}
$$
为证此，只考虑 $a$ 充分小。在新单位中有
$$
    v_L(y+Rz)/g(R)=u+\ell(z)+O(a^2 |z|^2),
         \qquad \ell(z)=(R/L)\nabla v(x)\cdot z/g(R),
$$
其中 $|\ell(z)|\le a|z|$，余项用 $C^2$ 界估计。
在半径 $D=C_0\log(1/a)$ 球上，源换单位后恰为 $q_{S_R X}$ 作用于新磁化。用 $|u|=1-\epsilon$ 远离零，泰勒展开使源等于
$$
    q_{S_R X}(u)+q_{S_R X}'(u)\ell(z)+O(a^2|z|^2).
$$
系数一致有界，常值项远离零。按[对偶均匀源 (6)](analyticsmooth.md)以常值为参考。其一次响应中线性部分因 $C_t$ 关于 $z\mapsto -z$ 对称完全消去。余下的磁化误差至多 $C(1+D)^C a^2+C e^{-cD}$，梯度至多 $C(1+D)^C a+C e^{-cD}$。取 $C_0$ 足够大，得到 (8)。梯度结论可在小球上用共同参考场的差分上界传给弱导数，亦可先用可数覆盖选局部参数可比的球。$a$ 不小时直接用粗界。

## 5　尾部和积分

在 $|y|_\infty=D>2BL$，由[大磁化首项 (5)](actionlimit.md)用长度单位 $L$ 得
$$
          |e(y)|+D|\nabla e(y)|
                   \lesssim g(D)^2/g(L)\lesssim g(D)(L/D)^\alpha . \tag{9}
$$
在此处 $v_L=0$。因此远端 $D\ge 3BL$ 对 $\int\Phi(|e|)+\int |e|^2/V(\rho)$ 的贡献至多常数。因为 $\rho\asymp D$，按二幂环计算，每环至多 $C(L/D)^{2\alpha}$。中间区可将 (8) 直接用到 $3BL$，那里 $a=1$，$V(\rho)\gtrsim V(R)$。

差分能量 $\mathcal E(e)$ 由[分盒 (2)](cellcost.md)计算。距离大于 $\rho(y)$ 固定小倍数的项由 $\int |e|^2/V(\rho)$ 支付，用 Lipschitz 性可交换两端。近项在 $|y|_\infty\ge 3BL$ 直接由 (9) 控制，每环至多同一个几何量。其余近项由 (8) 及参数的局部可比性，差分在距离 $s\le cR$ 至多
$$
                C_\delta g(R) a^{2-\delta}\min(1,s/(Ra)).
$$
这里当半径表含额外的无穷远项且 $\rho\gg R$ 时，对 $s>cR$ 仍可直接用 $|e|$ 上盖。具体可先对全部 $|y|_\infty\le3BL$ 将近项截为 $s\le cR$，余项两端只涉及 $|y|_\infty\le 4BL$ 或 $s$ 已可比外端到原点的距离，前者用 $1/V(R)$ 权（若 $s\ge cR(y)$ 则 $s\ge c'R(y')$），后者用 (9)。这样无需在大于 $R$ 的球上比较 (8) 的参数。

令 $b_+=3-2\alpha<2$。按相对半径求和，$s<R$ 时 $V(R)/V(s)\lesssim(R/s)^{b_+}$，故内区的近项对每个 $y$ 至多 $C_\delta R^{-3}a^{4-2\delta-b_+}$。另外两项由 (8)、$\Phi$ 的下增长指数大于二，也在这一上盖内。选 $\delta$ 小使 $\gamma=4-2\delta-b_+>2$，于是
$$
    \Gamma_{h_L}(e)\lesssim
          1+\int_{|y|_\infty\le4BL} R(y)^{-3}a(y)^\gamma\,dy.       \tag{10}
$$

将右端除以 $L$，换到 $x=y/L$。由 (7)，
$$
         L^2 R^{-3}a^2
            \lesssim \frac{|\nabla v(x)|^2}{R g(R)^2}
                            +\frac1{R g(R)} .                     \tag{11}
$$
第二项有界，$R\to\infty$ 时一致趋零。第一项在 $v\ne0$ 处至多 $C|\nabla v|^2|v|^{1/\beta-2}$，因为 $g(R)\ge|v|$、$g(R)\lesssim R^{-\alpha}$ 且 $g(R)\gtrsim R^{-\beta}$（大 $R$），$1/\beta-2<0$。在零集上 $\nabla v=0$ 几乎处处。由[对偶均匀源 (11)](analyticsmooth.md)，低高度贡献一致小。对第二项，也可先把 $R$ 大的部分一致做小。在 $R$ 有界区，$a^{\gamma-2}\to0$ 一致。在 $|v|$ 远离零时 $R$ 必有界。由此 (10) 除以 $L$ 一致趋零，证明 (4)。代回 (3) 并应用[对偶均匀源 (1)](analyticsmooth.md)完成证明。

**尺度含义。** 两项可分别提取。给定切线上的 $p_X$ 已知，取小的变幅磁化窗叠在非零常值平台上，先依 (1) 提取梯度泛函，再扣除平台本身并除以变幅平方，极限给出该非零常值处的 $Z_X$ 乘以窗的普通 Dirichlet 能量。即使两条切线有同一均匀压力，还要比较非零均匀场下的空间二阶矩。本稿没有证明这些矩沿伸缩方向收敛。

