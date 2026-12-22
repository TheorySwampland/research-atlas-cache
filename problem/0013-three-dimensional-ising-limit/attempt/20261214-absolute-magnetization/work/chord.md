# 三个尺度的一侧绝对磁化不等式

取[题定模型](../../../problem.md)与[绝对矩稿](absolute.md)的记号。本文的直接目标是让每条切线各自具有尺度律，指数先允许依赖切线。这个目标与 C 之间还有慢漂移问题。

任取 $1<r<s$，$\theta=\log r/\log s$ 无理。对 $f\in\mathcal P$ 写
$$
  N_R(f)=E|M_{1/R}(f)|,\qquad
  C_R(f)=(1-\theta)\log N_R(f)+\theta\log N_{sR}(f)-\log N_{rR}(f).
$$
也可统一改用[平滑单位](noise.md) $N_R(f)=L_R(f)$。三个半径同时用原始和 $\sum_x f(x/R)\sigma_x$ 也完全一样，因为 $3\log R$ 的弦差为零。无需计算方差、预选指数或比较两个窗的单位。

## 定理

在[滑动红外界 (6)](noise.md#对角和混合的伸缩序)下有
$$
 \boxed{\quad
 \forall f\in\mathcal P,\quad
      \limsup_{R\to\infty} C_R(f)\le0
 \quad\Longleftrightarrow\quad
 \begin{gathered}
   \text{每一枚切线 }T\text{ 各有一个 }\Delta_T,\\
   T(D_b\,\cdot)\overset{\rm law}=b^{-\Delta_T}T
                      \quad\text{对全部 }b>0.
 \end{gathered}
 \quad}                                                           \tag{1}
$$
右端 $D_b f(x)=b^{-3}f(x/b)$，等式为全场联合律。特别地，假设只要求上极限非正，结论却强制每个弦差都趋于零。在右端成立时 $1/2\le\Delta_T\le3/2$，下界来自 (6)，上界只用盒易感率单调。若采用[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)则可收紧指数区间。

若额外接入[全部固定后的消漂移候选链](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其前提，(1) 也就等价于 C。本稿没有证明该候选链，也没有在原格证明 (1) 左端。下面的等价证明本身不用该链、应力构造、非高斯性或共形性。

## 沿整条伸缩轨道

固定一枚以某窗方差一为单位的切线 $T$，给每个正窗定义
$$
 Z_f(t)=\log N(T(D_{e^t}f)),\qquad -\infty<t<\infty ,
$$
其中 $N(U)=E|U|$ 或 $L(U)$。设 $a=\log r,\ d=\log s$。假定 (1) 左端，沿给出 $T$ 的同一列 $R_j$ 在 $e^tR_j$ 读数，得
$$
 D Z_f(t):=(1-\theta)Z_f(t)+\theta Z_f(t+d)-Z_f(t+a)\le0 .           \tag{2}
$$
式中格距数据所除的共同常数抵消。对任意两窗 $Z_f-Z_g$ 有界，界可依赖这两窗，但与 $t$ 无关。每个 $Z_f$ 在全实轴 Lipschitz。事实上，$N$ 的三角不等式给增量上盖，$D_{e^h}f-f$ 的加权上确界在 $|h|\le1$ 时为 $O_f(|h|)$。在半径 $e^t R_j$ 上比较此窗和基窗 $f$，由[格点半范数界](absolute.md#格点输入与紧性)得相对误差 $O_f(|h|)$，再取极限即可。此处不用绝对值在折点可微。

下面的三角核积分与[轴上三点的带号曲率](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md)相同。设
$$
 k(u)=
 \begin{cases}
 (1-\theta)u&0\le u\le a,\\
 \theta(d-u)&a\le u\le d,\\
 0&\text{其它},
 \end{cases}
 \qquad Y_f(t)=\frac1K\int k(u)Z_f(t+u)\,du,\quad
 K=\int k=\frac{a(d-a)}2 .
$$
两次分部积分给 $K Y_f''=D Z_f$，故 $Y_f$ 凹。$|Y_f-Z_f|\le B_f$ 一致有界。导数在两端有极限 $b_-\ge b_+$。两窗之差有界，比较 $Y_f(t)/t$ 的两端极限可知 $b_\pm$ 在同一条轨道上与窗无关。

## 两个远隔的尺度共用一张窗

这是从单向弦差到刚性的关键。单个凹函数当然可以在两端有不同斜率。这里却能把同一枚窗的两个缩本放入**同一次测量**。

固定 $p\in\mathcal P$，取 $u<v$，令
$$
  w=e^{-Z_p(u)}D_{e^u}p+e^{-Z_p(v)}D_{e^v}p .
$$
每次 $u,v$ 固定后，$w$ 只是允许的一枚确定正窗。正窗保序与三角不等式给
$$
 \max_{z=u,v}\{Z_p(t+z)-Z_p(z)\}
 \le Z_w(t)
 \le \max_{z=u,v}\{Z_p(t+z)-Z_p(z)\}+\log2 .                         \tag{3}
$$
$L$ 的保序由凸偶函数 $F$ 及 FKG 得到，具体地 $E F(U+H)\ge E F(U)+E[H F'(U)]\ge E F(U)$，其中 $H$ 为非负权磁化。绝对值同理。

假使 $b_->b_+$，固定一个大 $H>d$，再将 $u$ 送往足够远的负端，$v$ 送往足够远的正端。因为 $Y_p'$ 在两端收敛，在 $|t|\le H+d$ 上可令
$$
 |Z_p(u+t)-Z_p(u)-b_-t|,\quad
 |Z_p(v+t)-Z_p(v)-b_+t|\ \le 2B_p+1.
$$
由 (3) 再与 $k/K$ 卷积，有
$$
 Y_w(H)\ge b_-H-C,\qquad
 Y_w(-H)\ge -b_+H-C,\qquad
 Y_w(0)\le C ,
$$
其中 $C$ 只依赖 $B_p,d,|b_-|,|b_+|$，特别地不依赖 $w$ 的支撑、窗权比或 $H$。这与 $Y_w$ 的凹性矛盾。因此两端斜率相同，记为 $b_*= -\Delta_T$。每个凹函数 $Y_f$ 都有这个共同的两端斜率，故在整条实轴上仿射。

## 去掉卷积

于是 $D Z_f=0$，且 $g(t)=Z_f(t)-b_*t$ 有界。零弦差给
$$
 g(t)=(1-\theta)g(t-a)+\theta g(t+d-a).
$$
迭代 $m$ 次，右端为 $E g(t-ma+dJ_m)$，$J_m$ 具有参数 $(m,\theta)$ 的二项分布。比较 $g(t+d)$ 和 $g(t)$，二项概率的单峰性给
$$
 |g(t+d)-g(t)|\le2\|g\|_\infty\max_j \Pr(J_m=j)\longrightarrow0 .
$$
故 $d$ 为周期，代回得 $a$ 也是周期。由非公度性和连续性 $g$ 是常数，即
$$
              N(T(D_b f))=b^{-\Delta_T} N(T(f)).                     \tag{4}
$$
把 (6) 及 $\chi_{bR}\ge\chi_R$ 代入正窗的方差比较得
$c_f b^{-3/2}\le b^{-\Delta_T}\le C_f b^{-1/2}$ 对全部 $b\ge1$ 成立，故 $\Delta_T$ 在上述区间。$T$ 和 $b^{\Delta_T}T(D_b\,\cdot)$ 有同一正窗读数，由 (4) 对大盒的衰减，可逐字应用[绝对矩的副本反演](absolute.md#从一个绝对矩泛函恢复场律)或[平滑单位 (5)](noise.md#定标与全场判据)。所以两场同律。反过来，任何趋无穷的半径列可选出切线，尺度律使对应的弦差趋于零。这完成 (1)。

## 可缩小的检验族

* 为排除两端斜率不同，只需一枚中心窗 $p$ 和它的两份同心缩本之和，两个正系数的比和两个尺度的比只需遍历正有理数。可取 $p$ 径向非增。由连续性恢复 (3) 所用的任意实参数。
* 余下测试可以各自任选弦差的方向，即每个 $f$ 可满足 $\limsup C_R(f)\le0$ 或 $\liminf C_R(f)\ge0$。因为此时 $Y_f-b_*t$ 有界，无论凸或凹都只能是常数。也可以只在稠密族上检验。
* 对平滑单位，余下测试还可压到[单频稿 (3)](shape.md#固定曲线与反复偏离的下界)的正窗曲线上任意无穷多个整数参数。对固定切线、固定倍率，$N(T(f))$ 由 $E F(T(f)/s)=\sqrt2 m$ 的唯一正根给出。它在每个正窗附近解析，因为 $F''$ 为高斯，固定有限窗的线性组合有次高斯尾，在实参数小复邻域的虚部平方指数可积，且根处 $s$ 导数非零。为处理无限方向，对任意有限和 $\sum z_j u_j$ 在 $|z_j|\le2$ 时统一用 $2\sum |T(u_j)|$ 控制。它的每阶均值范数至多 $C\epsilon\sqrt k$（$k$ 为阶数），故 $\epsilon$ 小时可积性和隐函数邻域统一。亦可将 $u_j$ 再缩小到 $\|u_j\|_{C^j}\le \epsilon 4^{-j}$，在 $|z_j|\le2^j$ 作 Cauchy 估计，全部系数的绝对和由常数乘 $\prod_{j\ge1}(1-2^{-j})^{-1}$ 控制。由唯一素因子分解与首个非零项论证，(4) 遂在基窗附近每个扰动方向成立，正射线延拓得到小球内的全部正窗。对每个 $t$ 都已得到同一个恒等式，故可沿轨道放大球并平移，恢复全体正窗。

关键限制仍是 (2) 的反向正偏差能否排除。单窗随半径严格下降并不决定弦差方向。即使所有弦差都趋零，单靠一般正性也不能排除[不同固定点之间的慢漂移](obstruction.md)。
