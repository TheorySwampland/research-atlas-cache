# 不预设尺度律的双镜同位分离

沿用[双镜同位稿](independent.md)的 $C_a(x,y),B_a(x)$。这次**不假设尺度协变**。使用[角动量界](boost.md)、[磁点壳表示][point]、[平移正规性][translation]、[分离解析性][kernel]和磁两点的[严格滑动幂][power]。全篇为这些输入下的候选推导。

## 命题

令 $\mathcal E$ 是固定有限组互异点局部插入与活动磁点的分离矩阵元。这里的局部插入指[角动量稿 (2)](boost.md)的相容局部代表，可以是不同插入，不必同阶，也允许普通磁点。只在各磁点与固定点彼此分开的区域作运算。假设
$$
               \mathcal E\left(\prod_j B_{a_j}(x_j)\right)=0
                                  \qquad(a_j\ne1)                   \tag{1}
$$
对任意组数、任意开正象限中的互离轨道成立，位置只需在同一非空开区域内。则
$$
               \mathcal E\left(\prod_j C_{a_j}(x_j,y_j)\right)=0
                                  \qquad(a_j\in\mathcal R) .         \tag{2}
$$
位置可按[同位稿](independent.md)分别移动。若两端只有一般有界局部函数，没有可任意缩小的代表，则下文恢复的全部同位导数仍有效，**不自动断言**能用实解析性分开两端。

## 几何与近点对的角投影

令 $a,b$ 为两个不同非单位元，$c=ab$。令 $z$ 属于开正象限，$t,s$ 均在零点小邻域，记
$$
 \begin{split}
  U(t,s)&=\sum_g\mathcal E[X(g(z+t))X(gz)X(ga(z+s))X(gbz)],\\
  H(s)&=\mathcal E[C_c(z+s,z)],\\
  R(t,s)&=U(t,s)-G(t)H(s),\qquad G(t)=E[X(0)X(t)] .
 \end{split}
$$
$\mathcal E$ 中可预先放其它分离的 $B$。由[同位稿 (5)](independent.md)，有 $U(t,t)=0$。$H$ 在零点解析。对 $t=r\omega$，$\omega$ 在单位球面上，$G(r)=G(t)$。取 $\eta=1/4$，自旋零也可用更强的偶混合。对任意固定多重指标 $I,J$ 及球谐阶 $l$，
$$
 \begin{split}
 |\partial_t^I\partial_s^J R(t,s)|
                         &\le C_{I,J} r^{-|I|}G(r),\\
 \left\|\Pi_l^\omega\left(\left.\partial_s^J R(r\omega,s)\right|_{s=0}
             \right)\right\|_2&\le C_{l,J}G(r)r^{l+\eta}.          \tag{3}
 \end{split}
$$

第一式中，两碰撞点在半径 $r/8$ 的各自小壳上取磁点及导数代表，代价用[磁点稿末式][point]。两远腿及其固定阶导数有固定大小的代表，其余插入亦然。各壳距离至少是小者半径的固定倍，按两枚近点组成一组与其余远组先分离，再在近点间作一次比较，即得此式。

第二式中，把近对减去均值且条件到以 $gz$ 为中心半径 $2r$ 的外资料，其二次范数至多 $C G(r)$。这从上一段的两壳代表与开壳分隔直接得到。该条件读数可取为绕心旋转协变的向量值球面函数，因为构造由实际条件期望唯一确定，$\omega$ 的连续性亦可用[磁点导数界][point]得到。对 $\omega$ 取 $l$ 阶投影后，读数属于绕 $gz$ 的自旋 $l$ 等型分量，均值为零。用[角动量稿 (1)](boost.md)传到固定半径球外，代价 $C_l r^{l+1/4}$。在此步将 $\partial_s^J$ 的其余插入固定，它们不依赖于 $\omega$。逐 $g$ 求和给第二式。

将 $U(t,t)=0$ 除以 $G(r)$，对 $s$ 在零处展开 $R$ 至 $n$ 阶，再取角向 $n$ 阶系数。$s^J$ 的角次数至多 $|J|$，所以乘它后能贡献的 $l$ 必有 $l+|J|\ge n$。由 (3) 这些项均为 $O(r^{n+\eta})$，Taylor 尾为 $O(r^{n+1})$。故 $H$ 的第 $n$ 个最高角系数为零。对任一复向量 $u\cdot u=0$，即得所有 $m\ge0$ 的
$$
           \left.(u\cdot\partial_s)^m\mathcal E[C_c(z+s,z)]
                                                        \right|_{s=0}=0 .
$$
这对预乘任意多枚其它 $B$ 成立。对 $C_a$ 用这一式，另乘 $B_b(z)$，将碰撞中心改在 $z+t$，便有
$$
       \left.\big[(u\cdot\partial_t)^m+(u\cdot\partial_s)^m\big]
                                  U(t,s)\right|_{s=t}=0              \tag{4}
$$
于任意 $t\ne0$ 足够小。这是[同位稿](independent.md)在 (5)–(6) 所用的两种碰撞。

## 用任意多阶的恒等式分离低角项

反设 $H$ 有首个非零齐次 Taylor 项 $H_n$。取次数 $L\le n$ 的一枚实球谐 $Y$ 使
$h=\int_{S^2}Y(\omega)H_n(\omega)\,d\omega\ne0$。只使用 $m>n$ 的 (4)。固定 $\omega$，让 $\nu$ 在与 $\omega$ 正交的单位圆上均匀取值，用 $u=\omega+{\rm i}\nu$，先乘 $r^m/(2^m m!)$ 再对 $\nu$ 平均。$u$ 是在取完微分后就 $t=r\omega$ 逐点选定，微分不作用于 $u$。

记 $D=r\partial_r$。上述关于 $t$ 的算子在自旋 $l$ 上是 $p_{m,l}(D)$，其中
$$
   p_{m,l}(w)=\sum_{j=0}^{l} d_{l,j}
                    \binom{(w-l)/2}{m-j},\qquad d_{l,0}=1.          \tag{5}
$$
负下指标项置零。为证，算子与旋转和伸缩对易，是关于 $D$ 的多项式，在每个角向阶由 Schur 引理取标量。应用于 $|t|^{w-l}Y_l(t)$，$Y_l$ 为齐次调和式，取
$$
       [z^m]\, (1+z)^{(w-l)/2}
                          E_\nu Y_l\big(\omega+(z/2)(\omega+{\rm i}\nu)\big)
$$
即可。后一个期望为 $Y_l(\omega)$ 乘次数至多 $l$、常数项为一的多项式，给 (5)。

现在以 $Y$ 作角积分。关于 $s$ 的微分一项乘 $r^m$ 后是 $O_m(r^{n+1}G(r))$，由 (3)。关于 $t$ 的微分里，把 $R(t,s)$ 先按 $s$ 展到 $n$ 阶再代 $s=t$，尾项由 (3) 的第一式仍为同一上盖。对于固定单项 $s^J$，将 $Y(\omega)\omega^J$ 作球谐展开，只有 $l\le L+|J|$。记 $j=|J|$，同一对 $j,l$ 的径向系数一起写成 $f_{jl}(r)$，其中已经乘了 $r^j$。它们不含 $m$，且
$$
                      |f_{jl}(r)|\le C G(r) r^{j+l+\eta}.
$$
于是有一组有限未知函数、任意多行的常系数微分关系
$$
 h\,p_{m,0}(D-n)\,[r^n G(r)] +
        \sum_{j+l<n} p_{m,l}(D-j) f_{jl}(r)
                 = O_{\mathcal D'}(r^{n+\eta}G(r)),\qquad m>n.    \tag{6}
$$
这里 $O_{\mathcal D'}$ 的精确定义是，在 $r=\rho e^\tau$ 的任一固定紧 $\tau$ 区间内，除以 $\rho^{n+\eta}G(\rho)$ 后为一致有界的分布族。可随意再用有限次 $D$。确实 $j+l\ge n$ 项在微分前有该界，换到 $\tau$ 后对测试分部积分即可。主项中 $r^n$ 在 (4) 的微分时仍是独立的 $s$ 因子，故出现 $D-n$。高阶 Taylor 余项已含严格额外的 $r$，由 (3) 或对 $G$ 的固定对数导数界支付。

## 一维多项式消去

有一枚非零多项式 $P$，根只能是整数，使
$$
                   P(D)[r^nG(r)]=O_{\mathcal D'}(r^{n+\eta}G(r)).
                                                                     \tag{7}
$$
给出代数细节。把 (6) 的行向量看成 $\mathbb C[w]$ 上的有限列向量，第一列为 $h p_{m,0}(w-n)$，其后列为 $p_{m,l}(w-j)$。令 $N$ 为这些行生成的子模。它有限生成。令 $e$ 为第一坐标行。对任意 $w_0\notin\mathbb Z$，断言 $e$ 在 $N$ 于 $w_0$ 的局部化中。

否则，局部 Smith 标准形给一列有理函数 $c(w)$，每一行乘 $c$ 在 $w_0$ 正则，而 $e c$ 有极点。具体地，选局部自由模基使子模由若干坐标基乘上 $(w-w_0)^{b_i}$ 生成；若 $e$ 在某坐标的消失阶不足，取对偶基除以相应幂，未出现的坐标可用任意大幂。取 $ec$ 的最高极点阶 $b$，考察每行乘 $c$ 的 $(w-w_0)^{-b}$ 系数。第一列给非零常数乘 $\binom{(w_0-n)/2}{m}$。其余列只含 (5) 中有限个值与固定阶导数，除以这个二项式后为
$$
             O\left(m^{-(n-j-l)/2}(1+\log m)^{C}\right)=o(1).
$$
由广义二项式的 Gamma 比值即可得到，固定阶导数也可在 $w_0$ 的小圆上用 Cauchy，选圆半径严格小于一以保留幂差。因 $w_0$ 不是整数，分母非零。送 $m$ 趋无穷矛盾，断言得证。

所以理想 $\{P:P e\in N\}$ 非零且其生成元只可能有整数根。将表示 $Pe$ 的**有限**行组合应用于 (6) 即得 (7)。这里没有把无限阶导数作用在没有一致解析界的余项上。

## 严格滑动幂排除整数

令 $\rho\to0$，抽出
$$
                  u(\tau)=\lim e^{n\tau}G(\rho e^\tau)/G(\rho)
$$
的局部分布极限。由[严格滑动幂][power]，有 $1/2<\alpha\le\gamma<3/4$，在每个紧区间上有一致正上下界，且
$$
 \begin{aligned}
    u(\tau)&\le C e^{(n-2\alpha)\tau} \quad(\tau\ge0),\\
    u(\tau)&\le C e^{(n-2\gamma)\tau} \quad(\tau\le0).
 \end{aligned}
$$
(7) 给 $P(\partial_\tau)u=0$。故 $u$ 为整数指数的有限指数多项式。由两端的界，它的全部指数须在 $[n-2\gamma,n-2\alpha]$ 中，开区间 $(n-2,n-1)$ 内没有整数。与 $u$ 非零矛盾。因而 $H$ 的所有 Taylor 系数为零。由[分离解析性][kernel]及[同位稿最后一节](independent.md)的延拓与逐对归纳，得到 (2)。

[point]: ../../20261211-conformal-locality/local/point.md
[translation]: ../../20261211-conformal-locality/local/translation.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
