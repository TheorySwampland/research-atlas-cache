# 只改动一个格站的实面源检验

Lacia，ising-05。候选条件证明。本页只需有限面源。采用[两种损失 (1)](ray.md)、[一格镜差的传递 (2)](alternate.md)、[单条切线的两个比值](ray.md#两条不同的损失比)与 07[消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。一格传递依赖 t13v [混合格差](../../20261211-ising-kac-fold/mirror/difference.md)、t13t [二点格差](../../20261211-conformal-locality/fold/difference.md)及[反号单流删除](../../20261211-conformal-locality/choice/magnetic/delete.md)。不使用非定常测度、无限面源或随机选择。

## 原格式

取整数 $R\to\infty$。以 $e_1,e_2$ 张成原格水平面，$e_3$ 为格面法向，$G(x)=E\sigma_0\sigma_x$，$g_R=G(R e_1)^{1/2}$，$T_y=(\sigma_{y+e_3}-\sigma_{y-e_3})/2$。取任意非负非零
$f\in C_c^\infty(\mathbb R^2\setminus\{0\})$，并设
$$
            h_y=R^{-1} f(y/R),\qquad
            t_R=(R g_R)^{-1},\qquad x=R e_1 .
$$
$E_{th}$ 是在零场自由态按有限窗 $\exp(t\sum h_y\sigma_y)$ 归一倾斜。定义
$$
 Z_h(t)=
 \frac{\displaystyle\sum_y |y|^2h_y
          [E T_0T_y-E_{th}T_0T_y]}
      {\displaystyle\sum_y h_y G(y)-t^{-1}E_{th}\sigma_0}
                         =F_h(t)/J_h(t).
$$
以下两项等价。

* 完整 Comparator C。
* 对每枚上述固定 $f$，当 $R\to\infty$，
$$
 \boxed{\qquad
            R\big[ Z_{h+\delta_x}(t_R)-Z_h(t_R)\big]
                            \longrightarrow0 .
        \qquad}                                                     \tag{1}
$$
只需在固定方向一处加一，实际指数倾斜的改动为 $t_R\sigma_x$，$t_R\to0$。允许原窗在该站非零。点差也可改为加任意 $a_R>0$ 且 $t_R a_R\to0$，在 (1) 外再除以 $a_R$。特别 $a_R=1/R$ 时是只改变宏观采样函数在一个格胞的值，外因子变成 $R^2$。

## 固定实面源的导数

在一枚单位距归一实际切线 $X$ 上，采用[包络稿 (4)](envelope.md#传到实际切线)中紧环上的两份损失 $\mathcal F_X(f),\mathcal J_X(f)$。用 $m_f(a),\Gamma_f(a,b)$ 表真面倾斜磁化和协方差，$K_f(0,q)$ 表[法向二点](../../20261211-conformal-locality/choice/magnetic/pressure.md)在源 $f$ 下的核，$K_0(0,q)=-K'(|q|)/|q|$。在 $a\ne0$ 处有
$$
 \begin{aligned}
    \mathcal J'_X(f;a)&=K(|a|)-\Gamma_f(0,a),\\
    \mathcal F'_X(f;a)&=|a|^2[K_0(0,a)-K_f(0,a)]\\
        &\quad-\int |q|^2 f(q)\,\partial_{f(a)}K_f(0,q)\,d^2q .
 \end{aligned}                                                      \tag{2}
$$
偏导是对窗变量的变分密度，即加入一份光滑有号窗时，先用该窗对密度积分。给 $K_f$ 取导，按指数展开在分子增一枚面磁点 $a$，再减去 $K_f m_f(a)$。其与 $q$ 重合时单点值可略。这些密度随 $a\ne0$ 连续。具体地，在各项中，普通分离磁核用 Wick，对于两反号根的原矩用[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)后只在其余标签上用 Wick。若多出一枚 $a$，每份配对至多多出一个 $K(|a-y|)$，对紧窗 $y$ 一致可积且在 $|a-y|\le d$ 的积分为 $O(d^{2-2\beta})$。端点 $a$ 与原点保持正距。截去这些小片后用分离连续性，再去掉截断和指数尾，得到连续性与逐项求导。同样给出
$$
          R_X(f)=\mathcal F_X(f)/\mathcal J_X(f),\qquad
          R'_X(f;a)
        =\frac{\mathcal F'_X(f;a)-R_X(f)\mathcal J'_X(f;a)}
                     {\mathcal J_X(f)} .                            \tag{3}
$$
因 $f$ 非负非零，分母严格正。这里没有将格点上的指数源直接放到连续磁点上。

## 单站更新

沿产生 $X$ 的同一 $R$ 列，允许 $x/R\to a\ne0$。有
$$
     \boxed{\quad
      \frac{R}{a_R}
        [ Z_{h+a_R\delta_x}(t_R)-Z_h(t_R)]
                          \longrightarrow R'_X(f;a).
           \quad}                                                   \tag{4}
$$
为免混淆，$a_R$ 此处仅为加站幅度，磁单位始终写作 $g_R$。置 $t=t_R$，$E_*=E_{t h}$，$w_y=E_*T_0T_y$，$\gamma_{yx}=\operatorname{Cov}_*(T_0T_y,\sigma_x)$，
$$
         b=\frac{\tanh(t a_R)}{1+(E_*\sigma_x)\tanh(t a_R)} .
$$
对任意读数 $P$，加站后其期望减去旧期望恰为 $b\operatorname{Cov}_*(P,\sigma_x)$，来自 $\sigma_x^2=1$。于是
$$
 \begin{aligned}
   \frac{\Delta J}{a_R}
        &=G(x)-\frac b{t a_R}\operatorname{Cov}_*(\sigma_0,\sigma_x),\\
   \frac{\Delta F}{a_R}
        &=|x|^2(E T_0T_x-w_x)
                -\frac b{a_R}\sum_y |y|^2h_y\gamma_{yx}
                -b |x|^2\gamma_{xx}.
 \end{aligned}                                                      \tag{5}
$$
注意第二行末项也须保留。$b/(t a_R)\to1$。按镜根删除，$\gamma_{yx}$ 是正权下删图磁化与全图磁化之差，故
$$
     |\gamma_{yx}|\le (E T_0 T_y)\,E_*\sigma_x
                            \le C_f (E T_0 T_y)\, g_R .
$$
末步用 GHS 及 $t\sum_y h_y G(x-y)\le C_f g_R$。因此 (5) 末项除以 $g_R^2$ 趋零。

其余各项除以 $g_R^2$ 后正好趋于 (2)。说明含 $\gamma_{yx}$ 的传递。按 $t_R\sum h_y\sigma_y$ 的展开，$R^2\gamma_{yx}/g_R^3$ 在几乎每个 $q=y/R$ 的极限处给 $\partial_{f(a)}K_f(0,q)$。除过 $g_R^2$，(5) 第二行的求和就是对它用格胞权 $|q|^2 f(q)R^{-2}$，再乘 $-b/(t a_R)$。为验证增点后的格差，选水平坐标方向 $e_i$ 使 $a\cdot e_i\ne0$，另一水平轴记为 $e_j$。用 $e_i,e_i+e_j$ 或 $e_i,e_i-e_j$，取符号使第二方向也分开 $0,a$，再用 $e_i+e_3$。这三条轴构成格基，所有积分点的投影在几乎每个构形中互异，故可用 t13v 混合格差。与 $a$ 放大后重合的小带，若碰普通磁腿则由前述 $O(d^{2-2\beta})$ 的离散版本支付，若碰另一反号腿则无需多付，反号删除上盖中只在普通磁腿间配对。固定外环及给定 $a$ 的场单位下，指数尾一致。故有
$$
     \frac{(\Delta F,\Delta J)}{a_R g_R^2}
                 \longrightarrow
             (\mathcal F'_X(f;a),\mathcal J'_X(f;a)).
$$
另一方面 $(F_h,J_h)/(R g_R^2)\to(\mathcal F_X,\mathcal J_X)$，由同一格差传递或[包络稿 (3)](envelope.md)。因 $a_R/R=o(g_R)$，分母的相对改动趋零，取商得 (4)。

## 任意一处已足够

若 C 成立，则每枚实际切线都有尺度律，故 $R_X(f)=2d$ 于全部非负窗。沿增加任一非负窗求右导数即有 $R'_X(f;a)=0$，因密度连续。由 (4) 和切线紧性得 (1)。

反向设 (1) 成立。每条实际切线有 $R'_X(f;e_1)=0$ 对所有上述 $f$ 成立。整数列足够，因为磁单位相邻比趋一，实半径取整不改变切线。给定 $a\ne0$，写 $a=s O e_1$，$s>0$，$O$ 为面内正交变换。$Y(q)=X(sO q)/g_X(s)$ 仍为单位距归一实际切线，$g_X(s)=\sqrt{K_X(s)}$。令 $\widetilde f(q)=s^2g_X(s)f(sO q)$。按二点与法向核换元，
$$
       R_Y(\widetilde f)=R_X(f),\qquad
      R'_Y(\widetilde f;e_1)=R'_X(f;a)/g_X(s).
$$
故 (3) 的密度在每处都为零。连接任意两枚非负非零紧环面窗的正线段上求导，得 $R_X$ 为常数。由[单条切线的两份损失比](ray.md#两条不同的损失比)推出尺度律。对全体切线应用 07 的排漂移即得 C。

**尚缺。** 一格更新、磁化上盖和紧性只给 (1) 左边有界。未证明其为小量。
