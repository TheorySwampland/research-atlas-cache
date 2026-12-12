# 同一张方格纵横取比后的两个相反方向

Lacia，`ising-trace`。用[原格径向守恒 (2)–(5)](sum.md)、[刚体转动 (1)](rotate.md)、[任意阶磁点格差 (5)](pin.md)、[深度 (1)–(4)](depth.md)和各自上游候选。以下出现的纵横比均由四自旋及二自旋原格期望直接给出。相反号的两个累计不等式不借用回归泛函。

## 原格定义与结果

取高度 $h$ 的长方格
$$
    F^h(x)=\sigma_{x,0}\sigma_{x+e_1,h}
                            -\sigma_{x+e_1,0}\sigma_{x,h},\qquad
    R_h(n)=\frac{-E F^h(0) F^h(n e_1)}{E F^h(0)F^h(n e_2)} .
$$
用两个独立样本代替两层，记为 $h=\infty$。写 $K(y)=E\sigma_{0,0}\sigma_{y,0}$，于是
$$
 \boxed{\quad
    R_\infty(n)=
       \frac{K((n-1)e_1)K((n+1)e_1)-K(n e_1)^2}
            {K(n e_1)^2-K(n e_1+e_2)^2}.
 \quad}                                                             \tag{1}
$$
对 $h=1,\infty$，在所有充分大 $n$，分子、分母皆正且两个比值各有共同正上下界。写 $\mathcal S(M,N)=\sum_{M\le n<N}n^5 C_{\rm tr}(n,0)$ 为同一原格上的非负迹和。存在常数 $c,C>0$，不依赖于充分大的 $M<N$，使
$$
 \boxed{\begin{aligned}
   \sum_{M\le n<N}\frac{\log R_1(n)}n
      &\ge c\,\mathcal S(M,N)
                 +c\sum_{M\le n<N}\frac{\log^2 R_1(n)}n-C,\\
   \sum_{M\le n<N}\frac{\log R_\infty(n)}n
      &\le C-c\sum_{M\le n<N}\frac{\log^2 R_\infty(n)}n .
 \end{aligned}}                                                     \tag{2}
$$
这里 $\log^2$ 表对数的平方。故若某个固定 $M$ 起，沿一列 $N\to\infty$，
$$
       \sum_{M\le n<N}\frac1n\log\frac{R_1(n)}{R_\infty(n)}
                              \quad\text{有上盖},                    \tag{3}
$$
就有 $\mathcal S(M,\infty)<\infty$，给出原格真迹的六次小量。只取 $\log R_1$ 的部分和有上盖也足够。加入 [07 选定固定点][selection]等候选，任一条件足够给完整 C。若 C 失败，(3) 左端和贴镜一项本身都趋于正无穷。**未证 (3) 有上盖。** 这里不从所有极限比值为一推导有号和有界。

## 真实剪切的对数导数

先在任一实际切线上使用[轴向 (3)–(5)](axis.md)记号，后移到原格。取
$$
       D=Q_0-G,\qquad P=-Q_1,\qquad Q=Q_2,\qquad G=r^6g(r),
                   \qquad B=r^6 b(r).
$$
$D$ 仅在本页表一个径向函数。点表示 $d/d\log r$。则
$$
    \dot D=3(D-P-G),\qquad
    \dot P=3P-D-2Q-3G,\qquad
    \partial_{\log r}(G-B/6)=3G-B.                                 \tag{4}
$$
由反射有 $P\ge0$，剪切下盖给 $Q\ge c$，轴向 (4) 给 $G\ge0$。第一式和全轴有界性给
$$
       D(r)=3\int_0^\infty e^{-3u}(P+G)(r e^u)\,du\ge0 .
$$
若某处 $P=0$，则该处导数应为零，第二式却严格负。故 $P,D$ 均正。紧性或同一微分不等式给共同正下界。例如 $P<c/3$ 将迫此后 $\dot P\le-c$。所有函数另有共同上界。

对 $x>0$ 置 $f(x)=x-1-\log x\ge0$。于是有精确的非线性守恒式
$$
 \boxed{\quad
   2\log(P/Q)=
      \partial_{\log r}\log(P D^{1/3})
          +\frac{(D-P)^2}{DP}
          +\left(\frac3P+\frac1D\right)G+2 f(Q/P).
 \quad}                                                             \tag{5}
$$
事实上 $\dot P/P+\dot D/(3D)=4-D/P-P/D-2Q/P-(3/P+1/D)G$。加回平方和 $G$ 恰是 $2(1-Q/P)$。最后加 $2 f(Q/P)$ 即得左端。正的非线性余项使得纵横比取对数后仍保留所需方向。单将[斜向式 (5)](face.md)除以某个变动定标并不能推出 (5)。

现在取[求和稿](sum.md)的原格平滑径向量。三条 (4) 都只多 $O(r^{-\epsilon})$。 $P,Q,D$ 的共同正下界仍成立，因沿任一列再取实际磁切线，径向量均在该单位下收敛。对 $G$，原格 $B$ 在格点是 $r^6 C_{\rm tr}(r,0)$ 加余幂，且对数一阶导数有界；于是 $B\ge-Cr^{-\epsilon}$。求解第三条得到
$$
        G(r)=B(r)/6+\tfrac12\int_0^\infty e^{-3u} B(re^u)\,du
                         +O(r^{-\epsilon})\ge-Cr^{-\epsilon}.
$$
又有 $3\int_M^N G(r)\,dr/r=\mathcal S(M,N)+O(1)$。原格 (5) 只增 $O(r^{-\epsilon})$。依[同一格面还原 (5) 后的论证](sum.md)，
$$
                    R_1(n)=P(n)/Q(n)+O(n^{-\epsilon}).
$$
因为沿第一轴格面分量投到纵向混合槽，沿第二轴投到纯横向槽，两者都有同一 $l_F^2/2$。在共同正紧区间 $f(x)\asymp\log^2 x$。按 $dr/r$ 积分，用对数一阶导数界换成整数和，得 (2) 第一行。

## 独立两层的方向

在原格大半径上取 $\log K$ 的径向插值 $k(r)$，满足
$$
 \begin{aligned}
        \Delta_{e_1}\log K(n e_1)&= k''(n)+O(n^{-2-\epsilon}),\\
        \Delta_{e_2}\log K(n e_1)&= k'(n)/n+O(n^{-2-\epsilon}) .
 \end{aligned}                                                       \tag{6}
$$
$\Delta$ 为二阶中心差。具体用[求和稿的局部插值](sum.md)对全三维原格对数磁矩作保立方对称的插值。各正阶对数导数到四阶在同比带内有界，由磁点格差上盖及磁二点下盖。取球均，原插值和球均在函数值上相差 $O(r^{-\epsilon})$，由[旋转余幂 (1)](rotate.md)。二阶导数内插保留缩小的余幂，得 (6)。这里的对数导数指位置缩放后求导，不要求 $k$ 有界。

令 $d=-\dot k$。$d$ 与 $d-\dot d=r^2k''$ 都有统一正上下界。确实在任一实际切线上 $K_X(r)$ 是非零正谱的 Laplace 变换。其一阶导数严格负，对数二阶导数是倾斜谱的方差，若为零将全程为单一指数，违反两侧滑动幂。紧性和格差插值给原格共同下界。由 (1) 得
$$
 \begin{aligned}
       R_\infty(n)&=\frac{d(n)-\dot d(n)}{d(n)}+O(n^{-\epsilon}),\\
 \log\frac{d-\dot d}{d}
               &=-\partial_{\log r}\log d
                         - f\!\left(\frac{d-\dot d}{d}\right).
 \end{aligned}                                                       \tag{7}
$$
同样积分即得 (2) 第二行。因此在 (3) 里，忽略一个可求和的格误差，全部端点是 $\tfrac12\log(P D^{1/3})+\log d$ 的差。两份 $f$ 余项都朝同一个方向。

## 逐切线比较

还可仅提出一个**渐近非严格**的比较。在[回归平衡 (7)][balance]和 [07 选择][selection] 等候选下，
$$
        \boxed{\quad
           \limsup_{n\to\infty}
                   \frac{R_1(n)}{R_\infty(n)}\le1
                        \quad\Longleftrightarrow\quad\text{完整 C}.
        \quad}                                                       \tag{8}
$$
确实左端给每条实际磁切线每一处 $\log(P/Q)\le\log((d-\dot d)/d)$，此处用其实际二点核的 $k=\log K_X$。故连续有界函数 $\tfrac12\log(P D^{1/3})+\log d$ 沿伸缩流非增，且非固定时严格下降，由 $G>0$ 及 (5)、(7)。若仍有非固定切线，回归稿的非零测度支在非固定集，对任一固定正时差的函数增量，一侧恒零，依其平衡 (6)–(7) 积分必为零，矛盾。反向 C 给所有切线共形，$d$ 恒定且 $P=Q$，所以比值趋一。

同一证明允许把 $R_\infty$ 换成 $R_\infty^a$，任一固定 $a\ge0$。从归一化后的符号看，贴镜比的上界如果只能做到独立两层的对应比，也已经足够。对一般正温有限格距没有给出这种比较。

[base]: ../20261211-tangent-uniqueness/rigidity/upper.md
[balance]: ../20261211-ising-c4-02-entropy/balance/return.md
[selection]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
