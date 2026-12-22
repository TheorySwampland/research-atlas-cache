# 单张线性迹的转移在增量方差的倒数次复合后仍趋于恒等

采用[可数屏蔽](screen.md)中的全尺度输入、[局部磁读数的严格斜率差](../transport/rigidity.md)，并采用[实际切线的全阶平移旋转不变性及 OS 输入](../../20261211-critical-magnetic-path/work/review.md)。以下只在一枚固定全格切线上工作，未假设二点核是幂函数或不同切线有相同的场律。

记 $K(r)$ 为该切线的径向二点核，$g(r)=\sqrt{K(r)}$。保留[相对双侧幂 (1)](screen.md)的 $\alpha,b$。令 $X_u$ 表时间 $u$ 的平面线性迹，见[平面稿](trace.md)，$\pi$ 为 $X_0$ 的律。对 $h>0$ 定义 $L^2(\pi)$ 上的 Markov 算子与尺度
$$
          A_h F(X_0)=E[F(X_h)\mid X_0],\qquad
          v(h)=4\pi_{\rm circ}\int_0^h s K(s)\,ds
                                  \asymp h^2 K(h).
$$
这里 $\pi_{\rm circ}$ 表圆周率。$A_h$ 自伴且 $0\le A_h\le I$，由反射正性及条件期望收缩。未假设 $A_h$ 满足半群等式。

**结论。** 对任一整数函数 $k(h)\ge0$ 满足 $\sup_{h\downarrow0} k(h)v(h)<\infty$，有
$$
                      A_h^{k(h)}\longrightarrow I
                         \qquad\text{强收敛于 }L^2(\pi).             \tag{1}
$$
而且对任何固定光滑柱函数 $F(x)=\Phi(x(f_1),\ldots,x(f_m))$，其中 $f_i$ 为实平面光滑紧支函数，$\Phi$ 有界且前两阶导数有界，恰有
$$
        \lim_{h\downarrow0}\frac{2\langle F,(I-A_h)F\rangle}{v(h)}
               =\int\!\int_{\mathbb R^2}|D_z F(x)|^2\,dz\,d\pi(x),
        \qquad D_z F(x)=\sum_i \partial_i\Phi(x(f_1),\ldots) f_i(z). \tag{2}
$$
线性函数也可用此式。即使 (2) 右侧为正，(1) 仍成立。原因是 (2) 的柱函数二次型可用能量趋零的另一列柱函数逼近每个给定 $L^2$ 变量。此处 $A_h$ 只读一张线性迹，不能将 $A_h^{k(h)}$ 自动换成真实的多时刻演化。

## 归一化平面增量

写 $Y_h(f)=(X_h(f)-X_0(f))/\sqrt{v(h)}$。有
$$
       E Y_h(f)Y_h(g)\longrightarrow \int fg,\qquad
       \sup_{0<h<1} E|Y_h(f)|^4<\infty ,
$$
且对任意固定的 $L^2$ 场变量 $U$，
$$
              E[U Y_h(f)Y_h(g)]\longrightarrow E U\int fg .         \tag{3}
$$
第一式直接来自非负核
$$
       2\big(K(|z|)-K(\sqrt{|z|^2+h^2})\big).
$$
$K$ 径向非增，取极限前可用轴向单调性。按半径换元，核积分是 $v(h)$，在 $|z|\ge l$ 的积分至多 $C h^2 K(l)$。归一化给近似恒等核。

说明所用的点矩导数界。令 $S_n$ 为互异点的磁矩密度，$d_i$ 为第 $i$ 点至其余各点的最近距离。对任一标号子集 $J$，有
$$
   \left|\prod_{i\in J}\partial_{t_i} S_n\right|
             \le C_n\prod_i g(d_i)\prod_{i\in J}d_i^{-1},           \tag{4}
$$
左边表示所列偏导的复合。只需各点在固定有界集。沿[有号矩的单腿导数证明](../rigidity/signed-moment.md)选单位方向 $e$，使全部点对在该方向上的投影相距至少各自实际距离的 $c_n$ 倍。可用方向占球面测度至少一半。用坐标时间的热夹持点插入，宽度 $s$ 的插入算子范数至多 $C g(s)$。为核实此处使用的尺度依赖，在[点插入证明][point]的 Wick 链求和中，两枚相隔 $j s$ 的特殊插入间的二点上盖改成 $C g(s)^2 j^{-2\alpha}$，行和仍至多 $C g(s)^2$。固定端点多项式只改变有界个配对，取任意长链的范数根后其因子消失。其余连续延拓只用有界集内核的可积性。也可在原格先夹两片距离 $\asymp s$ 的时间层，给定两端图样时中心自旋的条件均值至多 $C g(s)$，故夹持矩阵元逐项由无插入矩阵元的 $C g(s)$ 倍上盖，再在固定宽度传切线。

按投影时间顺序，对每枚点用宽度 $c_n d_i/4$ 的插入。剩余的热时间允许每个所选点分别沿 $e$ 作半径 $c_n d_i/8$ 的复位移。Cauchy 同时给所有这些方向导数的上盖。它们对同一 $e$ 是固定阶齐次多项式，在上述半球测度的方向集上的上确界控制任一方向的值，故可换回共同时间方向，得 (4)。此论证无需对不同腿选不同方向。

对四枚增量，固定其平面坐标 $z_i$，写 $D_i=\min_{k\ne i}|z_i-z_k|$。对 $D_i>2h$ 的腿用 (4) 积分一次，其余腿展开两项。三维距离不少于对应平面距离，故乘积期望的绝对值在除以 $v(h)^2$ 之前至多
$$
             C\prod_{i=1}^4 g(D_i)\min(1,h/D_i).
$$
等号坐标集为零测，平面积分的传递可由薄带逼近及 Wick 上盖办理。固定测试支撑中，核 $g(|z-w|)\min(1,h/|z-w|)$ 的平方行和至多 $C v(h)$，近距按 $b<1$ 求和，远距用 $\alpha>0$。对每个 $i$ 指定最近邻。每个有向分量是一枚有向圈附带若干树。先用 Cauchy 逐个积掉叶子，每枚付 $C\sqrt{v(h)}$，圈上用核的 Hilbert–Schmidt 范数乘积，每枚同样付 $C\sqrt{v(h)}$。有限种指定相加即得四阶界。

为证 (3)，可先取 $U$ 为有限个体磁窗的乘积，各窗支撑两两正距，且都离开所用平面。对其各腿固定位置，取两枚增量对应的磁腿 $x,y$。在原点矩中扣去这两腿的二点乘其余矩。所得核 $R(x,y)$ 在当前区域内一致有界，因剩余的 Wick 上盖只须保留把 $x,y$ 分别配到外端的项。具体在格上由 GKS 下盖于零，用 Wick 递推的第一步从 $x$ 配起，将 $x,y$ 配成一对的项恰好抵消，其余项再作普通 Wick 上盖。传到互异点后保留。若平面距离 $l=|z_x-z_y|$ 很小，由 (4) 得
$$
              |\partial_{t_x}\partial_{t_y} R|\le C K(l)/l^2 ,
$$
其余远距有统一界。把两次时间差的平面积分分为 $l\le h^\gamma$ 和补域，取 $1-\alpha<\gamma<1$。内项由无导数界至多 $C h^{2\gamma}$，外项按二幂环至多 $C h^2 K(h^\gamma)$。两项除以 $v(h)$ 都趋零。对上述 $U$ 即得 (3)。这类测试线性张成在 $L^2$ 中稠密。先用共同指数矩取多项式，再将体测试按各腿彼此分离、远离平面的矩形逼近，略去薄邻域的误差在平方中由 Wick 乘积的局部可积性消失。用四阶界传 (3) 到全部 $U$。最后对 $F(X_h)-F(X_0)$ 作 Taylor 展开，四阶界处理平方余项，(3) 处理一阶项平方，即得 (2)。

## 平面上的低梯度逼近

令 $\rho$ 为平面内非负光滑紧支磨光核，积分一。设
$$
       M_s(z)=X_0(\rho_s(z-\cdot)),\quad
       B_s=E|M_s(0)|,\quad U_s(z)=M_s(z)/B_s,\quad
       L(u)=\sin(\tau u)
$$
其中 $\tau>0$ 足够小而固定。按[局部磁读数](../transport/rigidity.md)的第一节，有 $B_s\asymp g(s)$，并能选取 $c_s>0$ 使
$$
  E L'(U_s(0))\le c_s-\kappa\tau^3,\qquad
        \frac{B_s}{c_s}\int f(z)L(U_s(z))\,dz
                              \longrightarrow X_0(f)\quad(L^2).      \tag{5}
$$
说明从体窗换到平面窗没有改变所需的严格差。格上平面平均方差由平面行和及近距下盖夹在 $q_{sR}$ 的常数倍之间，Wick 给固定阶矩和一阶绝对矩的反向比较。用[三近一远四点下盖](../quadratic/overlap.md)逐位置积分，立方项与远端磁投影的间隙仍是 $\kappa\tau^3$，Taylor 五阶余项一致。无磁投影的局部余项在相距 $l\gg s$ 两点的协方差上盖为 $C K(l)(s/l)^{2\epsilon}$，见[局部误差 (2)](../transport/local.md)。近处用 $C K(s)$，故只须 $2b+2\epsilon<2$ 即可在平面上积分。取小 $\epsilon$ 后成立。沿固定的可数个 $s\downarrow0$ 抽取这些磁系数即可。

有某个 $\theta<1$ 使
$$
                 E[L'(U_s(0))^2]/c_s^2\le\theta                      \tag{6}
$$
对全部所选 $s$ 成立。事实上 $c_s=\tau+O(\tau^3)$，而
$\operatorname{Var}L'(U_s(0))\le C\tau^6 E U_s(0)^4$，因此 (5) 的均值间隙在平方中给出 $\gtrsim\tau^4$ 的严格改进。可在一开始一次选定 $\tau$。

对 $F(x)=\Phi(x(f_1),\ldots,x(f_m))$，把每一项线性读数换成 (5) 左侧，所得 $F_s\to F$ 于 $L^2(\pi)$。其梯度是
$$
       D_w F_s=\int \rho_s(z-w)\frac{L'(U_s(z))}{c_s}
                                      \sum_i (\partial_i\Phi)_s f_i(z)\,dz ,
$$
下标 $s$ 表示在已换的磁窗上求导。卷积的 $L^2$ 收缩给
$$
 \limsup_{s\downarrow0} E\int |D_w F_s|^2\,dw
                   \le \theta E\int |D_z F|^2\,dz.                 \tag{7}
$$
确实，括号内的有限个随机系数可在 $L^2$ 中换回未改的系数，因为梯度比 $L'/c_s$ 有统一上界。对每一对 $i,j$，$\int f_i f_j(L'/c_s)^2$ 与其期望之差在 $L^2$ 中趋零。用[偶图样比较](even.md)对分离的两个局部读数，协方差对每对不同中心趋零，且统一有界，故由支配收敛得出。结合 (6) 即得 (7)。固定 $s$ 后，平面积分与梯度都可由有限个中心的 Riemann 和逼近，一切被复合的函数有界光滑，故可把 $F_s$ 换成真实柱函数，两个范数的误差任意小。

对每个固定柱函数反复应用 (7)，每次取逼近误差足够小、梯度平方范数压低固定比例。以第一步为例，取 $\theta<\theta'<1$，若当前能量非零，先在 (7) 选一项使能量比小于 $\theta'$，再使柱近似代价落在剩余余量内。若为零，则可停止。使全部 $L^2$ 误差之和不超过预付门槛。柱函数在 $L^2(\pi)$ 中稠密，所以每个 $F$ 都可被 $F_n$ 逼近且 $E\int|D F_n|^2\to0$。这直接排除了 (2) 右侧作为非零可闭二次型的可能性。

## 复合次数

对上述固定的 $F_n$，由谱定理和 $0\le A_h\le I$，
$$
            \|(I-A_h^{k(h)})F_n\|_2^2
                      \le k(h)\langle F_n,(I-A_h)F_n\rangle .
$$
先取 $h\downarrow0$ 用 (2)，再取 $n\to\infty$，由收缩性得到 (1)。此结论不意味着以 $h^{-1}$ 次复合时也不动。由[严格幂输入](screen.md)，$h/v(h)\to0$，两个复合尺度相差一个发散因子。

[point]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/point-operator-rotation.md
