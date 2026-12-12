# 同一最近邻键差的两条坐标轴

Lacia，`ising-trace`。题定三维最近邻、单位耦合、零场、$\beta_c$、无限体积自由态。原格使用[最近邻主项 (4)](fixed.md)及[定标 (3)](calibrate.md)。连续部分只用 `t16w` 的[分离守恒与核界][kernel]、[应力换算与连续性][compact]及[迹判据][trace]。下文区分三层后果。排除稀疏游走需要 `02` 的[回归平衡 (7)][return]（`d1fd14a0`）和 `07` 的[固定点选择][select]等候选，均保留手稿前提。

## 一个单侧比较

取同一个有限模板，在同一整数距离 $n$ 上只改变分离方向，
$$
 \begin{aligned}
   J(x)&=\tfrac12\sigma_x
             (\sigma_{x+e_1}+\sigma_{x-e_1}-\sigma_{x+e_2}-\sigma_{x-e_2}),\\
   C_i(n)&=E[J(0)J(ne_i)] \quad(i=1,3).
 \end{aligned}                                                       \tag{1}
$$
两份皆在相应反射下为偶的自配对。**条件性等价**为
$$
   \boxed{\qquad
       \limsup_{n\to\infty}\frac{C_1(n)}{C_3(n)}\le1
               \quad\Longleftrightarrow\quad \text{完整 Comparator C}.
   \qquad}                                                          \tag{2}
$$
成立时比值必趋于一。左侧没有未知单位或任何横向求和。只用连续部分与原格主项，左侧已足以给出至少一条共形切线。反向从 C 也无需回归。尚未证明左侧。下面给出比较中精确的正余量。

## 径向守恒式

固定实际切线 $X$，记 $T^0=T-\Theta I/3$，$b(r)=\langle\Theta(0)\Theta(re_3)\rangle$。在实无迹对称矩阵的五维空间，用 Frobenius 内积。算子
$$
               H_{ij,kl}(x)=\langle T^0_{ij}(x)T^0_{kl}(0)\rangle
$$
在 $x=r n$ 处有三个轴对称本征值 $q_0,q_1,q_2$，下标分别表示轴对称标量、法向切向混合、纯切向无迹成分。这里只在本稿用 $q_i$ 表本征值。令 $N=nn^\top-I/3$、$P=I-nn^\top$。在上述空间
$$
    H=q_0 P_0+q_1 P_1+q_2 P_2,\qquad
    P_0 A=\tfrac32 N(N:A),\quad
    P_1 A=nn^\top A P+P A nn^\top,\quad P_2=I_{\rm op}-P_0-P_1.
$$
$q_i$ 在未作反射的坐标中定义，故 $q_0,q_2\ge0$ 而 $q_1\le0$。由[剪切 (3)](shear.md)，$q_2(r)\asymp r^{-6}$。引入 $g$，
$$
        \langle\Theta(x) T^0_{kl}(0)\rangle=-3g(r)N_{kl}.
$$
对第二端改作迹的守恒式和对第一端改作全应力的守恒式给
$$
 \boxed{\begin{aligned}
        g'+3g/r&= b'/6,\\
        g'&=q_0'+3(q_0-q_1)/r,\\
        2g&=r q_1'-q_0+3q_1-2q_2 .
 \end{aligned}}                                                      \tag{3}
$$

逐项说明。在 $\langle T_{ij}(x)\Theta(0)\rangle=-3gN_{ij}+b\delta_{ij}/3$ 取散度，$\partial_i N_{ij}$ 求和为 $2n_j/r$，得第一式。在 $H_{ij,kl}$ 上取散度，结果为 $\partial_j(gN_{kl})$。令 $n=e_3$。对 $j,k,l=3,3,3$，径向项为 $2q_0'/3$，各横导项为 $(q_0-q_1)/r$，右端为 $2g'/3$。对 $j,k,l=1,1,3$，径向项为 $q_1'/2$，两个横导的和为 $(-q_0+3q_1-2q_2)/(2r)$，右端为 $g/r$。这里可直接把 $P_0,P_1$ 作用到 $\tfrac12(e_1e_3^\top+e_3e_1^\top)$ 再微分。所有步骤在正距离，故与接触无关。

送 $r\to\infty$ 用所有核 $O(r^{-6})$，(3) 前两式分别可积为
$$
 \begin{aligned}
       g(r)&=\frac{b(r)}6+\frac1{2r^3}\int_r^\infty s^2 b(s)\,ds,\\
       g(r)&=q_0(r)-3\int_r^\infty(q_0(s)-q_1(s))\,\frac{ds}{s}.
 \end{aligned}                                                       \tag{4}
$$
故 $g\ge0$，且只要该切线非固定，$g(r)>0$ 对每一 $r>0$。

## 在对数尺度上计数

写 $Q_i=r^6q_i(r)$，$G=r^6g(r)$，$B=r^6b(r)$，均为伸缩到 $X_{[r]}$ 后的单位距连续读数，点表示 $r\,d/dr$。由 (3) 有
$$
 \begin{aligned}
    \dot Q_0-\dot G&=3(Q_0+Q_1)-6G,\\
    \dot Q_1&=Q_0+3Q_1+2Q_2+2G,\qquad
    \dot G=3G+\dot B/6-B .
 \end{aligned}
$$
置
$$
       Z=Q_0-G-Q_1,\qquad
       Y=Z+\tfrac83(G-B/6).
$$
于是有两个等价的精确恒等式
$$
    \boxed{\qquad \dot Z=2(Q_0-Q_2)-8G,\qquad
                 \dot Y=2(Q_0-Q_2)-\tfrac83 B .\qquad}             \tag{5}
$$
特别，任意 $0<a<b_1$ 有
$$
       \int_a^{b_1} r^5(q_0-q_2)\,dr
          =\tfrac43\int_a^{b_1}r^5 b(r)\,dr
                          +\tfrac12(Y(X_{[b_1]})-Y(X_{[a]})).       \tag{6}
$$
端点项一致有界。两项 $Q_0,Q_2$ 可以分别每档都为一阶，直接比较它们的差才检测迹。若只在一条切线上 $q_0(r)\le q_2(r)$ 对每个 $r\ge1$ 成立，(6) 已给 $\int_1^\infty r^5b(r)\,dr<\infty$。由 $b$ 非增有 $r^6b(r)\to0$。同样，沿一列越来越长的对数区间，若左侧除以区间长度的上极限非正，则至少取得一条共形切线。

## 回到同一枚键差

令 $L=L_*$ 为[原格定标](calibrate.md)。沿 $X_n\Rightarrow X$ 有
$$
 \begin{aligned}
   n^6 C_3(n)/L(n)^2&\longrightarrow 2Q_2(X),\\
   n^6 C_1(n)/L(n)^2&\longrightarrow
                              \tfrac32 Q_0(X)+\tfrac12 Q_2(X).
 \end{aligned}                                                       \tag{7}
$$
这次 $Q_i(X)$ 都指单位距。$H_*=e_1e_1^\top-e_2e_2^\top$ 在第三轴是纯切向无迹方向，模方二。在第一轴，$P_1 H_*=0$，$|P_0 H_*|^2=3/2$、$|P_2 H_*|^2=1/2$。故 (7) 来自[定标 (3)](calibrate.md)。特别两轴皆为 $n^{-6+o(1)}$。由所有实际切线均可用整数列取得，(2) 左端等价于整个切线紧集上 $Q_0\le Q_2$。

若全体该比较成立而存在非固定切线，用[回归 (7)][return] 的正线性泛函 $\mathfrak m$。它积掉所有有界连续函数的有界流导数，对 $B$ 则给严格正的有限积分。确实该稿 (1) 给 $\int\sqrt B\,dm<\infty$，$B$ 有界，$m$ 在非固定集上非零。(5) 直接给
$$
        \mathfrak m(Q_0-Q_2)=\tfrac43\int B\,dm>0,                 \tag{8}
$$
矛盾。这里只用整个差的泛函，未把两项分别视为 $m$ 可积。于是全体切线固定，由[固定点选择][select]得 C。若仅用紧性和 (6)，结论止于至少一条固定切线。反之 C 给唯一固定切线，$B=0$ 及 $\dot Y=0$，用 (5) 即得 $Q_0=Q_2$。这个逆向只需尺度协变及守恒，不需要另证应力的共形初级性。

## 分母和横面读数的区别

(2) 在两轴都取点值。与[横面法向检验](ratio.md)相比，(2) 左侧每个尺度不含横面上可能的有号相消，代价是需借 (5) 和回归平衡控制端点。若将来能对同一模板取得沿键方向的上盖，系数一必须保留。只证同阶或多一个任意固定倍不够。

[kernel]: ../20261211-conformal-locality/stress/kernel.md
[compact]: ../20261211-conformal-locality/trace/compact.md
[trace]: ../20261211-conformal-locality/stress/trace.md
[return]: ../20261211-ising-c4-02-entropy/balance/return.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
