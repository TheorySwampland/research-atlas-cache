# 任意预定小窗和相距至少胞数的整数平移

Lacia，`ising-01`。候选。接[纯首根稿](one.md)，沿用该稿的短距代换、首根恢复、不变概率与固定点出口输入。以下加强几何、去掉远隔填充，直接使用每个指定的充分大胞数。只问**一个固定模板**。无须对增长的排名作计数比较，也不用在极点之后读磁荷。证明中的不变概率分支用不到 07 端局部长度。出口分支仍有这一上游输入。文末的原格估计尚待证明。

## 结论

沿用前稿 $\mathcal K,S_t,\sigma_t,\widehat X_t=e^{dt}S_tX$ 及二点给出的 $d$。预定任意非负非零光滑紧支体窗 $h$ 及任意 $\rho>1$。再预定包含 $\rho$ 的开区间 $I\Subset(1,\infty)$，它可以任意窄。令
$$
  \begin{aligned}
    \mathcal G_n&=\left\{\sum_{i=1}^{n}h(\cdot-x_i):
       \ x_i\in\mathbb Z^3,\quad |x_i-x_j|\ge n\ (i\ne j),\quad
       \operatorname{diam}\{x_i\}\le n^2\right\},\\
    R_X(f)&=F_X(f)/F_X(h),\\
    U_X(f)&=F_X(h)\left(R_X(f)+\rho^2/R_X(f)\right),\\
    W_n(t)&=\sup_{X\in\mathcal K,\ f\in\mathcal G_n,\ R_X(f)\in I}
                     \log\frac{U_{\widehat X_t}(f)}{U_X(f)} .
  \end{aligned}
$$
$F_X$ 是首个正特征根倒数，距离取欧氏距离。平移不变性允许把一个中心固定在原点，故每个 $n$ 只有有限张表。只在 $W_n(t)$ 的起点限制 $R$。

若 Comparator C 失败，则存在 $N,T,\eta>0$ 使
$$
  \boxed{\qquad
       W_n(t)\ge\eta t\qquad(n\ge N,\ 0<t\le T).
  \qquad}                                                          \tag{1}
$$
因此与[纯首根判据 (2)](one.md)相同，
$$
   \boxed{\quad
       \text{C 成立}\iff
       \exists\ n_i\to\infty,\ t_i\downarrow0,\quad
                 \liminf_i W_{n_i}(t_i)/t_i\le0 .
   \quad}                                                          \tag{2}
$$
也可将 $W_n(t)/t$ 换成先对每个固定窗求导再取上确界，
$$
 \sup_{X,f:\ R_X(f)\in I}
              \left(d+\left.\partial_t\log U_{S_t X}(f)\right|_{t=0}\right),
 \qquad X\in\mathcal K,\quad f\in\mathcal G_n .                     \tag{3}
$$
在 (3) 的版本只需 $n_i\to\infty$ 和下极限非正。以下证明还给一固定正时间 $s$、沿整段 $R\in I$ 的 $n$ 胞表和一个有正下界的**总**增量。起点场与表允许随 $n$ 改变，(1) 不承诺所有小步都用同一张场表。

## 整数中心和恰好 $n$ 枚胞

令 $A(X)>0$ 为固定规范探针的标准差，故 $A(X)=1$ 于 $\mathcal K$，$\sigma_t X=S_t X/A(S_t X)$。假设每个 $n$ 给定
$$
     X_n\in\mathcal K,\quad l_n\downarrow0,\quad
     c_n=A(S_{\log l_n}X_n)\asymp n,\quad
     Z_n=S_{\log l_n}X_n/c_n .
$$
这里只要求 $l_n\to0$，无须单调。由[滑动幂][power]及紧族规范，$c_n\asymp g_{X_n}(l_n)$ 且
$$
            c n^{1/\beta}\le l_n^{-1}\le C n^{1/\alpha},
             \qquad 1/2<\alpha\le\beta<3/4.                        \tag{4}
$$

给定固定光滑紧支概率密度 $v$，可取恰好 $n$ 枚整数中心 $x_i$ 使 $n^{-1}\sum_i\delta_{l_n x_i}\to v\,dx$，在宏观单位内最小间距至少 $c' n^{-1/3}$，直径有共同上盖。确实先按步距 $a n^{-1/3}$ 备足候选格，$a>0$ 固定充分小，在边长可比 $n^{-1/6}$ 的粗格内按目标数量向下取整后把余数按小数余量补齐，每格误差至多一。候选数由 $v$ 的上确界保证，粗格共 $O(n^{1/2})$ 个。最后把每点移动 $O(l_n)$ 到 $l_n\mathbb Z^3$。由 (4)，在胞单位下最小间距至少 $c'' n^{1/\beta-1/3}$，直径至多 $C'n^{1/\alpha}$。前者幂严格大于一，后者幂严格小于二，所以充分晚所得 $f_n$ 属于 $\mathcal G_n$。

定义 $D_+(Z,q)$ 为[前稿](one.md#首根前的一支)中首根之前 $J_Z(r h)=1/q$ 的解的倒数。则在任意固定紧时间段一致有
$$
   F_{\widehat{(Z_n)}_t}(f_n)=
       D_+\left(\widehat{(Z_n)}_t,\,
                   \frac n{c_n}F_{\widehat{(X_n)}_t}(v)\right)+o(1).
                                                                    \tag{5}
$$
沿任何子列再取 $X_n,Z_n,n/c_n$ 及时间的极限即可按[前稿 (3)](one.md)证明。其所用[子集估计 (4)–(5)][array]允许宏观场变化，紧族上分离磁核与固定窗磁荷连续。为与该估计的单位核对，可在 $Z_n$ 上取大半径 $l_n^{-1}$，则放大后的磁场除以 $g_{Z_n}(l_n^{-1})$ 恰为 $X_n/g_{X_n}(1)$，同乘 $g_{X_n}(1)$ 由经验测度的 $1/c_n$ 复原。近碰撞和紧时间的估计不随所选的极限分支改变。只在首根前一个紧区间夹逼所求根，单窗分母在该区间一致非零。这里 (5) 只给函数值，无需大阵列的导数收敛。

## 在指定比值处定剂量

记
$$
       q_\rho(Z)=\frac1{J_Z(h/(\rho F_Z(h)))} .
$$
它正且连续，正紧单位族上有共同上下盖，$q_\rho(a Z)=a q_\rho(Z)$。在 (5) 中只要
$$
                   (n/c_n)F_{X_n}(v)=q_\rho(Z_n),                  \tag{6}
$$
就有 $R_{Z_n}(f_n)\to\rho$。此时 $\log U_{Z_n}(f_n)-\log F_{Z_n}(h)$ 逼近其最小值 $\log(2\rho)$。不要求实际有限表恰好命中 $\rho$。

有两种满足 (6) 的办法。

* 固定宏观 $X$，令 $X_n=X$。当 $l$ 从一到零时，
  $$
             A(S_{\log l}X)\,q_\rho(\sigma_{\log l}X)
  $$
  连续且趋无穷。选其等于 $n F_X(v)$ 的一处 $l_n$。必有 $l_n\to0$ 且 $c_n\asymp n$。若两枚概率窗有同一个 $F_X$，则可用**同一列** $l_n$、保持同一微观场 $Z_n$ 及同一胞数。
* 固定微观 $Z$，令 $X_n=\sigma_{-\log l_n} Z$。此时 $Z_n=Z$，$c_n=1/A(S_{-\log l_n}Z)$。只要令 $A(S_{-\log l}Z)F_{\sigma_{-\log l}Z}(v)$ 取值 $q_\rho(Z)/n$ 即可。此连续函数在 $l\downarrow0$ 时趋零，在一处为正，故也可逐个 $n$ 选择。

以上也证明不论 C 是否成立，$W_n$ 的检验族在充分大 $n$ 非空。C 成立时唯一切线在 $\widehat X_t$ 下不动，(2)–(3) 所测上确界都为零。

## 两枚概率窗的同一首根与不同速度

若 $X$ 非全流不动点，可先把 $X$ 换成轨道上另一时刻，再选两枚非负光滑紧支概率窗 $v_1,v_2$ 有
$$
    F_X(v_1)=F_X(v_2),\qquad
    \left.\partial_t\log\frac{F_{\widehat X_t}(v_1)}
                              {F_{\widehat X_t}(v_2)}\right|_{t=0}
                      \ne0 .                                       \tag{7}
$$
由[首根恢复][recover]，否则若一切固定正窗之间的首根比沿整条轨道恒定，各时刻场律就只差单位。先取一对比值不恒定的窗，除以各自质量，取一处导数非零的轨道时刻。此时两窗 $u_1,u_2$ 的首根倒数未必相等。

选 $0<b<\min_i F_X(u_i)$。令 $p$ 是固定光滑紧支概率窗，$p_R=R^{-3}p(\cdot/R)$。$P_{e^t}p_R$ 及其 $t$ 导窗在小时间紧段的二阶矩都是 $O_p(g_X(R)^2)$，直接换空间尺度至单位盒并用滑动幂。考察
$$
                     \theta u_i+(1-\theta)p_R .
$$
在 $\theta$ 靠近 $b/F_X(u_i)$ 的闭小区间内，首根倒数与伸缩导数均一致趋于 $\theta u_i$ 的对应读数，使用 Wick、紧开整函数收敛以及[单根隐式微分][simple]。取 $R$ 充分大，按连续性为两窗各选一个 $\theta$ 使首根倒数恰为 $b$。实际所取 $\theta$ 趋于 $b/F_X(u_i)$，故对数速度差仍不为零。最后把这两枚概率窗固定。这只调整用于布置中心的宏观密度，没有更改模板 $h$ 的形状或幅度。

## 产生正的总增量

取[最优平均 (4)][avg]中的不变概率 $\pi$。分三种情形。以下的终点 $s>0$ 固定充分小，选择独立于 $n$。

* 若 $\pi$ 支撑上某时刻 $F_{\widehat Z_s}(h)>F_Z(h)$，则沿此轨道取一处定标后对数导数为正的点作为 $Z$。可使上述严格大于对所有充分小的正 $s$ 成立。按 (6) 第二种办法固定微观 $Z$，取任一宏观概率窗。这时起点已在 $R=\rho$ 的极小值附近，末端不论比值朝哪边移动，总有
  $$
     \log\frac{U_{\widehat Z_s}(f_n)}{U_Z(f_n)}
        \ \ge\ \log\frac{F_{\widehat Z_s}(h)}{F_Z(h)}-o(1)>0 .
  $$
* 若 $\pi$ 支撑含非固定点，但上一种情形未发生，则[最优平均 (4)][avg]及连续性给支撑上每个 $Z$、全部 $t$ 有 $F_{\widehat Z_t}(h)=F_Z(h)$。在支撑中取 (7) 的 $X$，按 (6) 第一种办法同时使用 $v_1,v_2$。全列微观场 $Z_n$ 也在支撑中。由 (7) 取固定小 $s>0$，使两枚宏观窗在 $\widehat X_s$ 的首根倒数不同。$n/c_n$ 有正下盖，故 (5) 中的两份第二自变量之差有固定正下盖。第一自变量两边相同，$q\mapsto D_+(Z,q)$ 严格递增，故由紧性两份末端的 $R$ 之差有正下盖。起点二者均趋于 $\rho$，所以至少一份在末端离 $\rho$ 有固定正距。用 $r+\rho^2/r-2\rho=(r-\rho)^2/r$ 即得该表的定标 $\log U$ 有固定正增量。
* 若 $\pi$ 集中在全流不动点而 C 失败，则有指数为 $d$ 的不动点 $P$，由[出口 (1)][exit]取 $X\ne P$，负端趋于 $P$。对该轨道用 (7)，仍有 $Z_n\to P$。故 $\log(F_{\widehat{(Z_n)}_s}(h)/F_{Z_n}(h))\to0$。其余步骤完全同上一项。

小时间段上的比值都可以保持在 $I$ 的一个紧子区间内。确实 (5) 右侧除以 $F_{\widehat{(Z_n)}_t}(h)$ 后，在起点恰等于 $\rho$，且整个族在紧时间段上等度连续，由 $X_n,Z_n$ 属于紧族、$n/c_n$ 在正紧区间及固定的有限个宏观窗得到。先取 $s$ 足够小再用 (5)，不影响所需的严格增量。综上每个充分大的 $n$ 都有一枚 $Z_n$ 和一张 $f_n$，使
$$
         B_n(t)=\log U_{\widehat{(Z_n)}_t}(f_n),\qquad
         B_n(s)-B_n(0)\ge b>0,\qquad
         R_{S_t Z_n}(f_n)\in I\quad(0\le t\le s).                  \tag{8}
$$
$b$ 与 $n$ 无关。三种情况下 $B_n$ 均由等度连续函数族加上一致趋零的误差构成。

## 任意小步长

取 $0<t\le T<s$。将 $[0,s]$ 切成 $\lfloor s/t\rfloor$ 段长 $t$ 的小段及末尾余段。由 (8) 后的等度连续性，先取 $T$ 充分小再取 $N$ 充分大，余段上的对数增量绝对值最多 $b/2$，同时适用于全部 $n\ge N$ 和全部这些 $t$。于是有一段净增量至少 $bt/(2s)$。取该段起点为规范场 $\sigma_{jt} Z_n$，两端的共同单位由 $U$ 的齐次性消去，(1) 得证。同样在 (8) 直接对每一行用中值定理，即得 (3) 在失败时的统一正下盖。此证明没有对处处趋零的量另作微分，也不用将小时间与阵列间距同步选择。

## 原格读数及缺口

在原格上令 $F_R(f)$ 为 $R^{-3}\sum_x f(x/R)\sigma_x$ 的首根倒数，定义同式的 $R_R(f),U_R(f)$。对每枚固定表、固定 $t$，先沿任意给出 $X$ 的原格列 $R_k$ 取极限，$U_{e^t R_k}(f)/U_{R_k}(f)\to U_{S_t X}(f)/U_X(f)$，$R_{R_k}(f)\to R_X(f)$。由[格距传递][mesh]及单根收敛，这些极限取遍所需切线。每个 $n$ 先固定，仅余有限张相对位置表，要求一枚子列的极限比值属于 $I$。此门槛不能按另一条子列挑选。由此可直接检验 (2)，不要求同时取原格宽和增长的表长。

以上把高排名检验改到一枚同形小窗及同样小窗的一张有限稀疏表。仅有 $1<R<c$、长距离弱相关或每张表的一致连续性都没有给出 (2) 所缺的上盖。

[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[array]: ../../20261211-scale-rigidity/zero/array.md
[sub]: ../../20261211-scale-rigidity/zero/ultraviolet.md
[recover]: ../../20261211-tangent-uniqueness/field/first-zero.md
[simple]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[avg]: ../motion/envelope.md#速率与最优平均
[exit]: ../terminal/exit.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
