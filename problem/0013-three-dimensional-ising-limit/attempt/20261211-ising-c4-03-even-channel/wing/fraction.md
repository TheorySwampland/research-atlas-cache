# 两个不同光轴的任意正矩已经足够

ising-max-03，Lacia。2026-12-12 UTC。数学候选。取题定三维单位耦合、最近邻、精确临界零场、无限体积自由态的实际磁切线增广网。沿用[纵窗 (1)–(7)](ray.md)、[两根轴](turn.md)、[单边角锥](horn.md)、[两基面 (1)–(6)](../flank/base.md)、[强紧性](compact.md)和[共同谱带](band.md)各自所列候选输入。另用 02 [零面型 (2)–(3) 及晚楔](../../20261211-ising-c4-02-entropy/infinite/slab.md)（Git blob `bcd9dd92a18e`）。前次 [角平均](average.md) 在较小的角度输入下已给 $p>2-\sqrt 2$。本页使用零面应力的整份移位式，不再估计零旋转生成元在向量上的误差。

## 结论

取任意 $s,p>0$，两个不同的未来光轴 $n_1,n_2$。物理能量为 $D$，两根真实抛物线荷为 $Q_1,Q_2$。则
$$
              \boxed{\quad D^s + Q_1^p + Q_2^p
                   \quad\text{按型和有紧预解。}\quad}               \tag{1}
$$
三项各自期望有共同上界的单位向量，沿任一收敛的实际切线列强预紧。常数对两轴角距有固定正下界的方向一致。原列能量的正矩还可放宽到定性谱紧。各轴可用不同的正矩。有限门槛以下的维数有共同上界。这里并未要求两轴对易。

由[低谱交稿末段](band.md#紧预解和缩放)，只需在 $\mathbf1_{D\le B}z=z,\ \|z\|=1$、$\|Q_i^{p/2}z\|\le B$ 的前提下给出[两根轴 (2)](turn.md) 第二行的**有限群元**严格幂版本。可令 $0<p\le1$。预先保留[角平均 (2)](average.md)，即两根轴各有 $p$ 次零旋转模，紧群段用 $p/2$ 次模。该步只用 $|G_n|^2\le bQ_n$、有界能带和两个幺幂子群的矩阵分解。

## 对整份外部代数局域化有限参数

固定实奇 $g$ 如两根轴稿，$g'(0)=1$，用[纵窗稿](ray.md)的记号，特别 $g_r(y)=r g(y/r)$。取 $R$ 大，$N=R^{1/2}$，$r=R^\epsilon$，$\epsilon>0$ 待定。记 $\mathfrak E_R$ 为因果锥外余量大于 $R$ 的全部小菱形代数生成的 von Neumann 代数。对 $V_{\theta,t}=e^{itH_{n_\theta,g_r}}$ 和 $|t|\le t_0$，有某个 $c_0>0$ 使
$$
 \boxed{\quad
     \left\|\sup_{|t|\le t_0}
        \|\omega_{V_{\theta,t}z}-\omega_z\|_{\mathfrak E_R^*}
                  \right\|_{L^2(d\theta)}
                                      \le C R^{-c_0}.
       \quad}                                                       \tag{2}
$$
此式对任意共同能带内的 $z$ 一致，**不用** $Q_i$ 矩或 Lorentz 连续模。常数可依赖 $B,t_0$。态的连续性或下述共同逐点上盖即可处理可测性。

说明 (2)。以下取 $0<\epsilon\ll1$，在[纵窗 (7)](ray.md) 中输出 $b_\theta$ 上盖取 $B'=C(1+B+R^\epsilon)$，得到 $\|e_\theta\|_2\le CR^{-c_1}$，取 $\epsilon$ 足够小使 $c_1>3\epsilon$。定 $\theta$ 后记 $a=a_\theta,b=b_\theta$，$\zeta=V_{\theta,t}z$。有
$$
         b\le \sqrt2 B\quad\text{于 }\zeta,\qquad
                    \|(1+D)^{1/2}\zeta\|\le C_{B,t_0},
$$
因为 $H_{n_\theta,g_r}$ 与 $b$ 强对易且半阶图常数只用 $\|g'\|_\infty$。对 $C\in\mathfrak E_R$ 的收缩取
$$
        C_\epsilon=\iint R^{2\epsilon} l(R^\epsilon u_1)l(R^\epsilon u_2)
                         \tau_{u_1 e_0+u_2 n_\theta}(C)\,du_1du_2 ,
$$
$l$ 为实 Schwartz 核，积分一且 Fourier 光滑紧支。则
$$
 \begin{split}
    |\omega_\zeta(C-C_\epsilon)|+|\omega_z(C-C_\epsilon)|
                                               &\le C R^{-\epsilon/2},\\
       \eta=C_\epsilon\zeta\quad\text{或}\quad C_\epsilon^*\zeta:
       \qquad b\le B'\quad &\text{于 }\eta,\qquad
             \|(1+D)^{1/2}\eta\|\le C(1+R^\epsilon).
 \end{split}                                                       \tag{3}
$$
这里沿 $v$ 也作磨光。只在时间上磨光无法由 $\zeta$ 的 $b$ 上盖推出 $b\le B'$，因为 $\zeta$ 的 $a$ 可无界。第一行用两种平移的半阶模，$b$ 带由第二份紧转移得到。第二行的型估计由 $D$ 交换子有界再作图插值。两种磨光的支撑尾在任意固定转移导数上均为任意 $R$ 负幂。

有
$$
   |J_{\theta,N}(\zeta,C_\epsilon\zeta)
        -J_{\theta,N}(C_\epsilon^*\zeta,\zeta)|\le C_j R^{-j}
                          \quad(j<\infty).                         \tag{4}
$$
这里说明零面型的局域性可以用于这两槽。先将 $g_r(y)$ 截到 $|y|\le R/20$ 并将两份卷积的物理平移截到 $|u_1|+|u_2|\le R/10$，取光滑截断。记后者算子为 $C_{\rm loc}$。$J$ 只在 $|v|\le C_\chi\sqrt R$，先在法向作充分小的紧支卷积，所得真实应力支在中心小菱形中，其闭包与 $C_{\rm loc}$ 对易。对能量光滑的向量按算子域使用，$C_{\rm loc}$ 和伴随保持各阶能量图，因时间导数可移到核上。令法向宽度趋零，用零面稿的型连续性。再将 $\zeta$ 用能带光滑向量逼近，在 $(1+D)^\sigma(1+b)^m$ 图上取极限，$1/4<\sigma<1/2$，$m$ 固定充分大，因 $\zeta$ 有 $b$ 界和半阶能量界。$C_{\rm loc}$ 和伴随在这些图上有至多多项式的范数，上述两种卷积给出的混合交换子以导数的一次范数为界，再对能量插值。恢复卷积尾也是在这些图内，任意有限次导数仍付任意 $R$ 负幂。$g_r$ 的截尾在零面稿的固定半范数中可取任意 $R$ 负幂，$v$ 支撑只付多项式成本。这证明 (4)。不能只靠 $D$ 的宽带和 $a^{1/2}$ 的单侧上盖就交换任意未磨光测试。

在 $t$ 上对 $\omega_\zeta(C_\epsilon)$ 求导，$\zeta$ 有共同 $b$ 带，故固定 $r$ 时可以直接求导。减去 (4) 的零面局部作用，余下由[纵窗 (7)](ray.md)及 (3) 至多为
$$
             C(1+R^\epsilon)e_\theta+C_j R^{-j}.
$$
积分到任一 $|t|\le t_0$ 后撤两次卷积，所有上盖与 $C$ 无关，故得 (2)。在这一换槽中，角频估计只作用于原向量 $z$，没有按角对 $V_{\theta,t}z$ 套用固定输入的平方和。

## 两根轴的有限零旋转

在指定轴 $n_i$ 上，$G_i=bY$ 与 $H_{n_i,g_r}$ 强对易，且
$$
                        |G_i-H_{n_i,g_r}|\le C Q_i/r .
$$
因此对 $|t|\le t_0$，
$$
       \|(e^{itG_i}-V_{\theta_i,t})z\|
                              \le C r^{-p/2}\|Q_i^{p/2}z\|.         \tag{5}
$$
不用使 (2) 在预定角上逐点成立。对 $|\theta-\theta_i|\le w$，旋转协变给
$$
       \sup_{|t|\le t_0}
           \|(e^{itG_{n_\theta}}-V_{\theta,t})z\|
                      \le C(r^{-p/2}+w^{p/2}).
$$
这是把 $z$ 反转后与原 $z$ 比较，误差仅付酉范数。由群模，$e^{itG_{n_\theta}}z$ 与 $e^{itG_i}z$ 相差至多 $Cw^{p/2}$。在这份弧中用 (2) 取一角，代价 $C R^{-c_0}w^{-1/2}$。取 $w=R^{-c_0}$，得到
$$
     \sup_{|t|\le t_0}
       \|\omega_{e^{itG_i}z}-\omega_z\|_{\mathfrak E_R^*}
                                      \le C R^{-c_2},\quad c_2>0 . \tag{6}
$$
这一步专门用到**有限**参数。不将 (5) 除以 $t$。接[两根轴稿末段](turn.md#由应力到外代数)的有界字和单位段几何求和，可用于所有方向的一致有限 Lorentz 变换。长角锥稿的副本平均中零旋转误差改为 $L^{-p/20}$，并在一根轴上使用 $q\le C L^{-p/4}$。另两步只要求某个严格正幂，遂得 (1)。

## 仍有差别的两个次序

原列各项若在固定正矩上有统一上盖，结论使用原网的无限远端和。若只有 $\lim_{K\to\infty}\limsup_i\|\mathbf1_{Q_i>K} z_i\|=0$，则 (5) 的误差虽然趋零，沿原列的无穷层和不受控。先逐轴截断或在两个不同近似向量上取得矩界，也不足以从本稿读出强紧性。本页尚未证明一般双轴谱紧或完整 Comparator C。
