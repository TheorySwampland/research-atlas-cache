# 中点压力的无权总量恒等式与磁指数的平方变化

## 1　直接作用在物理压力上的结论

采用[高角稿 (10)](clocksolve.md)、[复热波稿 (1)、(5)–(8)](anglepoisson.md)、[单档刚性 (1)](anglegap.md)及所列候选输入。中点压力是 [t16w 单线段 (1)][line] 的 $P_X(r,1/2)$，即端点为零的双原函数。与[原判据 (2)–(5)][old]对接，使用 02 [回归稿 (4)–(7)][return]的同一平衡和 07 的选择前提。本文为纸面候选。

实际磁切线 $X$ 归一成 $K_X(1)=1$，$\sigma_t X$ 是长度乘 $e^t$ 后重新归一。记
$$
    P(X)=P_X(1,1/2),\qquad h(X)=-K_X'(1),\qquad
         \dot f(X)=\left.\frac d{dt}f(\sigma_tX)\right|_{t=0}.
$$
$h/2$ 为磁二点的局部幂指数。取确定的核与势
$$
    k(l)=\frac{2}{\pi\sqrt{e^l-1}},\qquad
    V(X)=\int_0^\infty k(l)
             \log\!\big[e^{-l/2}K_X(e^{-l/2})\big]\,dl .
$$
$V$ 只用磁二点，一致有界连续。这里有一个**没有任何切线权重**的等式
$$
 \boxed{\qquad
        4P(X)=\tfrac12\dot V(X)+\mathcal E(X),\qquad
       \mathcal E(X)=\mathcal E_{\rm dir}(X)+\mathcal E_{\rm rel}(X).
 \qquad}                                                          \tag{1}
$$
第一项损失是复热波方向变化的正平均，第二项是一族概率之间的相对熵正平均，见 (4)。两项均非负，$\mathcal E$ 有界，恰在固定切线为零。在远离固定集的每个紧集上有统一严格正下界。对任意整数 $j\ge1$，存在 $c_j>0$ 使
$$
 \boxed{\begin{aligned}
    \mathcal E_{\rm rel}(X)&\ge c_j\left(
        |\dot V(X)|^2+ \sum_{a=1}^j|h^{(a)}(X)|^2
       +\int_0^\infty(-k'(l))|h(\sigma_{-l/2}X)-h(X)|^2\,dl\right),\\
    \mathcal E(X)&\ge c_j |P(X)|^2 .
 \end{aligned}}                                                    \tag{2}
$$
$h^{(a)}$ 指沿长度流的 $a$ 阶导数。即使二点是纯幂，另一个损失仍在非固定场上严格为正。

[此前判据][old]对 $P/A$ 给出严格的导数不等式，其中 $A$ 依赖切线。直接乘回 $A$ 会留下符号未知的乘积。这里保留原始 $P$ 及其系数，允许与任何别的无权恒等式相加。关键是不同质量窗的归一化随尺度改变，必须一起计算。

## 2　以物理二点作归一化

设 $s=\log x$，增大 $s$ 是向紫外，$X_s=\sigma_{-s/2} X$。沿用复热波稿记号，简写
$$
     Z_s=Z(e^s),\quad q_s=(\log Z_s)',\quad e_s=e(e^s),\quad
     D_s=\mathcal D_X(e^s),\quad d_s=e_s-2q_s .
$$
这里撇号表示对 $s$ 求导。定义
$$
 \begin{gathered}
    w(v)=\sqrt\pi \exp(v/2-e^v/4),\qquad
    C_s=\int_{\mathbb R} w(v) Z_{s+v}\,dv,\qquad
    d\mu_s(v)=w(v)Z_{s+v}\,dv/C_s,\qquad Q_s=(\log C_s)' .
 \end{gathered}
$$
则 $\mu_s$ 是概率，且
$$
 \begin{aligned}
    C_s&=r K_X(r),\quad r=e^{-s/2},\qquad Q_s=(h(X_s)-1)/2,\\
    Q_s&=\int q_{s+v}\,d\mu_s(v),\qquad
        -4P(X_s)=\int d_{s+v}\,d\mu_s(v).                           \tag{3}
 \end{aligned}
$$
第一式由 $K_X(r)=(2\pi/r)\int e^{-rm}\,d\rho_X(m)$ 和
$\int_0^\infty\sqrt{\pi/x}\exp(-r^2x/4-m^2/x)\,dx=(2\pi/r)e^{-rm}$，令 $x=e^{s+v}$。最后一式由高角稿 (10) 取 $t=r/2$，除以 $K_X(r)$。等价地，直接在 $X_s$ 的单位尺度用 (10)，其中质量平方除以 $e^s$，热积分整体常数在分子分母消去。$Z$ 的滑动界及质量 Laplace 表示保证 $q$ 和各固定阶对数导数一致有界，也保证下文 $\mu_s$ 下 $e^v$ 的各固定阶矩一致有界。

## 3　一个在换权时保留的符号

精确地，令
$$
 \boxed{\begin{aligned}
    \mathcal E_{\rm dir}(X_s)&=\int D_{s+v}\,d\mu_s(v),\\
    \mathcal E_{\rm rel}(X_s)&=\int_0^\infty
                   (-k'(l))\,{\rm KL}(\mu_s\Vert\mu_{s+l})\,dl .
 \end{aligned}}                                                    \tag{4}
$$
其中 $\operatorname{KL}(\mu\Vert\nu)=\int\log(d\mu/d\nu)\,d\mu$。第二式的次序重要。固定 $s$，设 $R_s(l)=\operatorname{KL}(\mu_s\Vert\mu_{s+l})$。则
$$
     R_s'(l)=Q_{s+l}-\int q_{s+v+l}\,d\mu_s(v).
$$
$R_s(0)=R_s'(0)=0$，二阶导一致有界，大端 $R_s(l)\lesssim l$。因 $k(l)\asymp l^{-1/2}$ 于零，且尾部指数衰减，$k R_s$ 两端均为零。用[复热波稿 (1)](anglepoisson.md)和 $\int k=2$ 得
$$
 \begin{aligned}
   -4P(X_s)
     &=\int_0^\infty k(l)(Q_{s+l}-Q_s)\,dl
                   -\int_0^\infty k(l)R_s'(l)\,dl
                   -\mathcal E_{\rm dir}(X_s)\\
     &=\frac{d}{ds}\int_0^\infty k(l)\log(C_{s+l}/C_s)\,dl
                   -\mathcal E_{\rm rel}(X_s)-\mathcal E_{\rm dir}(X_s).
 \end{aligned}
$$
积分内的势恰为 $V(X_s)$。回到长度轴即得 (1)。与高角稿不同，这里方向损失外又出现一个非负项。若第二项为零，所有 $l>0$ 的概率都相同。由密度比得到 $Z_{z+l}/Z_z$ 与 $z$ 无关，故 $Z_z$ 为指数，$K$ 是纯幂。反向也成立。

对任意与固定集不交的紧集 $C$，其在 $|v|\le1$ 的所有 $\sigma_{-v/2}$ 像仍包含在一个与固定集不交的紧集中。用[单档刚性](anglegap.md)，$D_v$ 在这段上一致离零，且 $\mu_0([-1,1])$ 有统一正下盖。因此 $\mathcal E_{\rm dir}$ 在 $C$ 上有统一正下盖。若 $X$ 固定，两项都为零。势的连续性由有限段连续性、滑动幂及 $k$ 的一阶矩得到。所有损失有界用 $D$ 有界和 $R_s(l)$ 的上述两端界。

## 4　为什么能控制任意阶磁指数变化

记 $\mu_s$ 下 $a=e^v/4$ 的 $j$ 阶矩为 $m_j(s)$。将 $s$ 导数移到 $w$ 及 $a^j$，分部积分给
$$
       Q_s=m_1(s)-1/2,\qquad
       m_j'=m_{j+1}-(j+m_1)m_j .
$$
边界项在两端都消失，因 $w$ 在负端至少按 $e^{v/2}$ 衰减，正端超指数衰减。故 $h(X_s)=2m_1(s)$，以及关于 $s$ 的任意固定阶导数，都是有限多个一致有界矩的固定多项式。

对 $F(s)$ 取这些多项式之一。两概率的矩差用密度平方根差分解及 Cauchy–Schwarz，得
$$
        |F(s+l)-F(s)|^2\le C_F R_s(l).                             \tag{5}
$$
确实，$j$ 阶矩之差的平方至多
$2(m_{2j}(s)+m_{2j}(s+l))\int(\sqrt{d\mu_s}-\sqrt{d\mu_{s+l}})^2$，
末项由 $-2\log z\ge2(1-z)$ 不超过 $R_s(l)$。这直接给 (2) 中的积分项。势导数用
$$
 \left|\int k(l)(Q_{s+l}-Q_s)\,dl\right|^2
       \le \int k^2/(-k')\,dl
                   \int (-k')|Q_{s+l}-Q_s|^2\,dl ,
$$
其中 $-k'\ge k/2$。

要取某阶点导数，不需在 (5) 令 $l\downarrow0$ 后除以趋零的数。固定光滑概率密度 $\chi$ 支在 $(1,2)$。恒等式
$$
   F'(s)=\int\chi(l)(F'(s)-F'(s+l))\,dl
               -\int\chi'(l)(F(s+l)-F(s))\,dl
$$
中两处差值分别对 $F'$ 和 $F$ 用 (5)，而 $-k'$ 在该紧段有正下盖。故 $|F'(s)|^2\le C_F\mathcal E_{\rm rel}(X_s)$。从 $F=h$ 一直到所需阶数的前一阶，再将速度单位换成 $t$，得第一行。第二行用 (1)、第一行和 $\mathcal E^2\le C\mathcal E$。证毕。

## 5　原始压力在所有尺度段上的预算

对任意实际切线、任意 $a<b$，有
$$
 \begin{aligned}
    4\int_a^b P(\sigma_tX)\,dt
       &=\tfrac12[V(\sigma_bX)-V(\sigma_aX)]
                  +\int_a^b\mathcal E(\sigma_tX)\,dt\\
       &\ge-\|V\|_\infty+
         c_j\int_a^b\left[P(\sigma_tX)^2+
                  \sum_{i=1}^j|\partial_t^i h(\sigma_tX)|^2\right]\,dt .
 \end{aligned}                                                     \tag{6}
$$
在最后一行还可留出一半损失，控制离开固定集的总时长。对原格由 02 构造的任何平衡，采用[复热波稿 (8) 前](anglepoisson.md)的双方截断 $\mathcal I_L$。若 C 失败，就有
$$
 \boxed{\qquad
       4\lim_{L\to\infty}\mathcal I_L(P)=\int\mathcal E\,dm>0 .
 \qquad}                                                          \tag{7}
$$
可取 $+\infty$，没有原判据中两部同时无穷的歧义。证明将 (1) 的势差分别在正段和负段望远镜。按 02 端点平衡，回到截面的端点和渐近固定集的端点各自抵消，有界势保证可取极限。损失项用单调收敛。对任意伸缩不变概率则直接有 $4\int P=\int\mathcal E$。

因而反向比较允许平方误差。例如若能对全部反例平衡证明
$$
     \liminf_{L\to\infty}
             \mathcal I_L\left(P-\epsilon(P^2+|\dot h|^2)\right)\le0
$$
且 $\epsilon$ 小于 (2) 给出的一个统一正常数，仍足够 C。甚至若原始压力在所有实际切线的任意时间段积分有统一上界，由 (6) 可排除无限次远离固定集的完整轨道，但仅此还可能留下异宿连接，要用 (7) 的平衡消去。

**独立判断。** 相对熵这里确实给出伸缩的不可逆项，它来源于质量窗的换权。它与真面二次时钟的高角损失同向，无法彼此抵消。可直接作用于 (7) 的物理缺口是 [07 真磁点 (1)][point] 中推进后的二次位置矩与原始点磁能量的反向总量比较。两项都非负并不决定差的方向。尚未得到此比较，C 未解决。

[line]: ../../20261211-conformal-locality/light/single.md
[old]: ../../20261211-conformal-locality/escape/length/README.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[point]: ../../20261211-ising-c4-07-radial-comparison/ground/point.md
