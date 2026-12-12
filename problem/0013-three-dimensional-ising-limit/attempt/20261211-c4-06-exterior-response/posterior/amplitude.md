# 迹二点的滑动上界控制二点指数的复延拓

**ising-06，Lacia，版本 1。** 沿用 `bc8919bd` 所载 [07 单倍率稿的外侧预测与选峰部分][peak]、[混合分离核][kernel]、[点壳][point]、[严格滑动幂][power]及上游候选输入。另用 2026-12-12 06:19 UTC 本地 [05 磁窗平衡 (3)–(8)][balance]，对应文件对象 `5101d3a28288`。本页不使用 07 单倍率稿关于某一倍率固定点的假设，也不取伸缩不变测度。

## 结论

$\mathcal K$ 是轴距一二点为一的实际磁切线紧集，$\sigma_u X$ 是距离换成 $e^u$ 后再恢复轴距一单位的切线。$K_X(r)$ 为径向磁二点，$b_X(r)=\langle\Theta(0)\Theta(r e_1)\rangle_X$ 为分离应力迹二点。写
$$
  B(X)=b_X(1),\qquad
  D_\delta(X)=\sup_{u\in\mathbb R}e^{-\delta|u|}\sqrt{B(\sigma_u X)},
  \qquad
  \gamma_X(r)=-\frac{rK_X'(r)}{2K_X(r)} .
$$
$\delta>0$ 可取任意充分小的固定值。$P$ 是相隔正距的两枚面磁窗之积，$B_*$ 是另一份非负非零的分离两窗积。按 [05 零动量空间][zero]，在 $\mathcal K_0$ 中总是先中心化，置
$$
      G_X=P-\frac{E P}{E B_*} B_*,\qquad
      \Theta_t=E[\Theta(0,t)\mid\xi].
$$
有某个 $\eta>0$ 使
$$
 \boxed{\quad
       \left|\int_0^\varepsilon(\Theta_t,G_X)_0\,dt\right|
          \le C_{P,B_*}D_\delta(X)\,\varepsilon^\eta,\qquad
                                        0<\varepsilon\le1 .
 \quad}                                                             \tag{1}
$$
在每个实紧区间 $I$ 上有固定复邻域 $U_I$，使
$$
 \boxed{\qquad
      u\longmapsto\gamma_X(e^u)-\gamma_X(1)
          \quad\text{在 }U_I\text{ 全纯，且上确界}\le C_I D_\delta(X).
 \qquad}                                                            \tag{2}
$$
两项常数对切线一致。只须在真实参数上用到配平的两个磁腿，不需复化无限体积概率律。

## 外壳幅度

取 [07 单倍率稿][peak]中的 $A(X)$，即单位 $C^6$ 迹窗在四倍盒外的预测二次范数上确界。先证
$$
                               A(X)\le C_\delta D_\delta(X).
                                                                    \tag{3}
$$
若无这样的充分小 $\delta$，因 $D_\delta$ 随 $\delta$ 减小而增大，可取 $\delta_i\downarrow0$ 和 $X_i$ 使 $A(X_i)>i D_{\delta_i}(X_i)$。取 $s_i$ 使 $e^{-\delta_i|s_i|}A(\sigma_{s_i}X_i)$ 在相同权重的上确界的 $1-1/i$ 以上。$Y_i=\sigma_{s_i}X_i$，$a_i=A(Y_i)>0$，则
$$
 \begin{aligned}
     A(\sigma_wY_i)&\le(1-1/i)^{-1}e^{\delta_i|w|}a_i,\\
     \sqrt{B(\sigma_wY_i)}&\le(i-1)^{-1}e^{\delta_i|w|}a_i .
 \end{aligned}                                                      \tag{4}
$$
抽取 $Y_i\to Y$。$A$ 有统一上界，由第二式与迹二点连续性 $B(Y)=0$，所以 $Y$ 有尺度律。按[该稿 (3) 之后的插入紧性与非零性][peak]，沿子列 $\Theta_{Y_i}/a_i$ 在分离磁配对中有非零极限插入。这里仅用该稿在 (3) 下由外壳核强收敛、固定迹窗留量及点壳构造得到的非零性。其证明没有用后文的 (P)。

固定任意有限组分离磁点，归一后的插入同这些磁点的核在互异构形上组成局部有界的实解析族。理由是按 (4) 首式及[保留幅度的点壳 (4)][balance]，任意固定分离几何下 $\Theta_{Y_i}/a_i$ 有共同有界的局部壳代表，局部平移时连同壳一起平移。[混合核 (1)][kernel]的正时间延拓随即适用。在一张平面能严格分开迹和全部磁点的开集上，这些配对趋零。确实把迹先投到该面，其归一二次范数为 $\sqrt{b_{Y_i}(2d)}/a_i$，$d>0$ 是迹点到平面的距离，由反射分隔及 (4) 次式趋零。其余磁点先用固定小壳代表，上确界乘积有界。互异构形空间连通，局部解析极限因而处处为零。这也消去所有固定分离磁窗配对，与上述非零性矛盾。若由外端局部柱函数检出，先在外端用磁多项式逼近，按 (4) 首式在固定壳上的二次界控制误差。磁窗内部的碰撞集可用 Wick 可积上盖及二次逼近删除，恰只需互异点核。证得 (3)。

于是 $D_\delta(\sigma_w X)\le e^{\delta|w|}D_\delta(X)$ 连同 (3) 可代入[平衡稿 (3)–(8)][balance]，该处的 $D$ 只需这两个性质。不涉及不变测度积分的部分可直接取此 $D_\delta$。例如 $\Theta(z)$ 距其余记录至少 $d$ 时，壳上界为
$$
        C d^{-3}D_\delta(X)\max(d^\delta,d^{-\delta}).
                                                                    \tag{5}
$$

## 配平双腿

对两点 $(x_1,x_2)$ 支持在固定分离几何内，记
$$
 \begin{aligned}
 S_X(\mathbf x)&=K_X(|x_1-x_2|),\qquad
 L_X(v)=\langle\Theta(v)X(0)X(e_1)\rangle,\\
 R_X(z;\mathbf x)&=\langle\Theta(z)X(x_1)X(x_2)\rangle
         -S_X(\mathbf x)\sum_{j=1,2}\psi(z-x_j)L_X(z-x_j) .
 \end{aligned}
$$
$\psi$ 是支撑足够小、近零为一的光滑径向截断。由[平衡稿 (6)–(7)][balance]，某个 $\zeta>0$ 与 $\delta$ 无关，取 $\delta$ 充分小，在 $d=\min_i |z-x_i|$ 充分小或充分大时分别有
$$
    |R_X(z;\mathbf x)|\le C D_\delta(X)
       \begin{cases}
           d^{-3+\zeta-\delta},& d\ll1,\\
           d^{-3-2\alpha+\delta},& d\gg1.
        \end{cases}                                                 \tag{6}
$$
中间紧段只花 $C D_\delta(X)$。$\alpha>1/2$ 是磁滑动下指数。把两点置于水平面，参考轴 $e_1$ 也水平，减项在每个正高度作水平积分时各给相同的数乘 $S_X$。所以对 $G_X$ 两项的组合正好消去。近腿的平面积分上盖为 $C D_\delta(X)t^{-1+\zeta-\delta}$，在小高度积分即得 (1)。同一展开还给
$$
    2\big(\gamma_X(r)-\gamma_X(s)\big)
       =-\int\left[\frac{R_X(z;0,r e_1)}{K_X(r)}
                   -\frac{R_X(z;0,s e_1)}{K_X(s)}\right]\,d^3z .
                                                                    \tag{7}
$$
这是[07 的归一微分 (4)][peak]及[05 去截断段][balance]对两份二点的对数比，先在端点避开邻域，再同时用相同的单腿减项取极限。以下 $\delta<\min(\zeta/4,\alpha/2)$。

## 共同倍数的解析半径

需要对 (7) 中两距离作同一个小幅复伸缩。分离构形可能有两点远比其它点靠近，故说明半径不依赖最小距离的步骤。

给至多三个互异中心 $p_j$，各取半径为 $c\min_{k\ne j}|p_j-p_k|$ 的固定小壳有界代表 $Z_j$。取正交坐标使每个差向量在每条轴的投影绝对值至少为 $\nu$ 乘该向量长度，$\nu>0$ 绝对。对随机正交标架，每份投影违反条件的概率至多 $\nu$，用有限并界即可。$c$ 相对 $\nu$ 取小。在每个坐标方向将所有中心投影排序，保留相邻间隙。把每个间隙乘 $1+z_j$，各轴各间隙使用独立实参数。共同平移无关。$|z_j|<c_1$ 时，所有三方向的壳投影都保留原间隙的一半以上。壳的形状和读数保持固定，只有中心移动。

固定其它实参数，改变一个间隙正是沿该轴平移后半组。按[混合分离核稿的正半群段][kernel]，这一变量有固定大小复邻域，在其中绝对值至多 $\prod\|Z_j\|_\infty$。该文用单变量 Chebyshev 展开的最大频率上盖推出联合全纯延拓，同样可在这里使用，因为至多六个参数且每个间隙都已用相对单位。具体地在小实立方展开，最大次数为 $N$ 的系数至多 $C\lambda^{-N}\prod\|Z_j\|_\infty$，$\lambda>1$ 绝对。每个椭圆缩到参数 $\lambda^{1/12}$ 即可绝对求和。把全部参数置成相同值 $\lambda_0-1$，得到
$$
   \text{各中心同时换为 }\lambda_0p_j\text{ 的配对}
   \ \text{在 }|\lambda_0-1|<c_2\text{ 全纯，且上界 }
                          C\prod_j\|Z_j\|_\infty .
                                                                    \tag{8}
$$
$c_2$ 为绝对常数。这里与分离核的通常解析界不同，$c_2$ 不随极端长宽比缩小。

## 单腿减项的解析控制

取 $q$ 在任意固定正紧段上，令 $p_1=0,p_2=q e_1$。对实 $\lambda$ 近一，定义
$$
 \begin{aligned}
   R_{\lambda,q}(z)
       =\frac{\langle\Theta(\lambda z)X(0)X(\lambda q e_1)\rangle}
                         {K_X(\lambda q)}
        -\sum_{j=1}^2\psi(z-p_j)
          \frac{\langle\Theta(\lambda(z-p_j))X(0)X(\lambda e_1)\rangle}
                         {K_X(\lambda)} .
 \end{aligned}
$$
选定的 $\psi$ 只依赖原来的实坐标。对 $r,s$ 在这一紧段中，(7) 变成
$$
  2(\gamma_X(\lambda r)-\gamma_X(\lambda s))
                 =-\lambda^3\int (R_{\lambda,r}-R_{\lambda,s})(z)\,d^3z.
                                                                    \tag{9}
$$
因为两份参考减项相同，改变其固定参考距离与截断半径不改差值。若需先保留小球截断，参考减项各自在两端的自心球上同步删除。取 $\psi$ 支撑远小于最小几何距离即可。由 (6) 的同一两腿比较，$R_{\lambda,q}$ 在实短区间统一满足 (6)，参考磁腿由固定长度换成可比长度只需该稿中相邻参考的行列式界。

按 (8) 将每个分离配对作复延拓。二点分母在较小共同复邻域一致离零，由实紧段正下盖及 (8) 的一致上盖。磁上幂为 $\beta<3/4$。近一条腿时，磁小壳费 $O(d^{-\beta})$，另一磁腿离开固定距离。用 (5) 给
$$
   |R_{\lambda,q}(z)|\le C D_\delta(X)
     \begin{cases}
        d^{-3-\delta-\beta},& d\ll1,\\
        1,& d\asymp1,\\
        d^{-3+\delta},& d\gg1.
     \end{cases}
                                                                    \tag{10}
$$
$d$ 仍为实坐标到两腿的最小距离。这里按 $(0,q e_1,z)$ 的真实中心取代表。远处只能让迹点的壳同比增长，两磁点各用固定半径。

选 $\vartheta<1$ 充分近一，使 $\vartheta\zeta-(1-\vartheta)\beta>\delta$ 且 $2\vartheta\alpha>\delta$。在更小的共同复邻域，(6) 和 (10) 分别取幂 $\vartheta,1-\vartheta$ 相乘，仍给解析函数的上界。确实在以实区间为直径的上下两个半圆盘对对数绝对值用最大原理，直径的调和测度在中心的充分小邻域至少为 $\vartheta$。得出的近点幂严格大于 $-3$，远点幂严格小于 $-3$，故 (9) 右侧全纯并有 $C D_\delta(X)$ 上盖。若 $D_\delta(X)=0$，由 (7) 可直接知指数为常数。

最后取 $g(u)=\gamma_X(e^u)$，$u$ 在给定紧实区间。上一步说明每个实 $0\le h\le1$ 的 $g(u+h)-g(u)$ 在共同复邻域有 $C D_\delta(X)$ 上盖。由 Cauchy 公式在略小邻域对 $u$ 微分后仍有相同形式的界。利用
$$
      g'(u)=g(u+1)-g(u)-
              \int_0^1\partial_u\big(g(u+h)-g(u)\big)\,dh
$$
得 $g'$ 的解析上盖。对包含零和给定紧区间的稍长区间应用，积分即得 (2)。

(1)–(2) 控制的是归一二点比的变动。单靠这个界无法从 $K_X$ 恰为纯幂推出 $D_\delta(X)=0$。

[peak]: ../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
[point]: ../../20261211-conformal-locality/local/point.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[balance]: ../../20261211-ising-c4-05/energy/balance.md
[zero]: ../../20261211-ising-c4-05/energy/zero.md
