# 用圆角正多边形从帽内角恢复完整伸长

接[方向导数 (1)–(2)](support.md)、[圆角正方形 (2)](rectangle.md)、[孤立凸角 (BO)、(BX)–(BY)](arc.md)、[截角直扫 (1)](inner.md)和[两端真弧的比较](crown.md)。保留全部原格候选前件。给定圆角半径 $r$，把一条短直边重复放在正多边形的每条边上。放大内切圆时，所有相同方向读数相加；改动圆角半径时，每一端只付很小的一段转角。以下公式中这两种变化的系数不同。

## 记号与目标

取 $k=k_\alpha$，$0<\alpha<1/8$。写 $r=e^t$，$y=rL(r)$，$x=r i_{\rm lat}(2r)$，$j_v=r F'_{r,+}(vr)$，$\bar F(t)=F_r(r)$。本页取 $\gamma=1/4$，定义
$$
 \begin{aligned}
      J(t)&=\int_0^1\gamma v^{\gamma-1} j_v(t)\,dv ,\\
      m_0(\theta)&=\min(\theta^p,1),\qquad
      S(t)=S^{m_0}(t)=\int_0^{\pi/2}m_0(\theta) Z_\infty(t,\theta)d\theta .
 \end{aligned}
$$
$p>0$ 取充分小。$J$ 不指其它稿中使用的多变量长度表。有限时刻 $J,\bar F,S$ 各自不超过 $y$，这些量的卷积有限。由 $j_v$ 非增，$\bar F\le J$，且
$$
       j_v\le (1+v^{-\gamma})J,\qquad
       F_r(ur)\le C u^{1-\gamma}J\quad(0<u\le1).
$$
目标是
$$
       \boxed{\qquad
        k*J\le C(1+k*S),\qquad
        k*(\bar F-F^{m_\epsilon^*}(\,\cdot\,;1))
                    \le C\epsilon^\delta (1+k*S)
        \qquad}                                                     \tag{1}
$$
对某个固定 $\delta>0$，$m_\epsilon^*$ 取[连续角表](arc.md)中任何一份所述常数的权，$\epsilon$ 充分小。因 $m_\epsilon^*\ge m_0/2$，第一式在小口径下可以吸收[圆角势 (7)](fillet.md)中含 $\bar F$ 的误差。

## 沿圆角半径的比较

以 $q>r$ 为内切圆半径，$K_n(q,r)$ 为半径 $r$ 的盘加内切圆半径 $q-r$ 的正 $2n$ 边形，$n\ge2$。置
$$
 \beta=\pi/n,\qquad z=\tan(\beta/2),\qquad
 l=2z(q-r),\qquad
 B_n(q,r)=S_{\rm lat}(K_n(q,r))-\tau|\partial K_n(q,r)|.
$$
每条平直边长 $l$，每个角的圆弧法向角宽 $\beta$。设 $H_n(\theta)$ 为一条弧上从相邻边的法向开始量起 $\theta$ 的平均根增量。它关于 $\beta/2$ 对称。沿固定 $q$ 增大 $r$，直边的法速为零，圆弧法速为 $-w_\beta(\theta)=1-\cos\theta-z\sin\theta$。由[有号一阶公式](support.md)得
$$
 \begin{split}
   r\partial_r B_n(q,r)
      &= n\mathcal D_n - n(2z-\beta)(y-x),\\
   \mathcal D_n&=2r^2\int_0^\beta w_\beta(\theta)
                                      [h(r)-H_n(\theta)]d\theta .
 \end{split}                                                         \tag{2}
$$
确实周长变分为曲率乘法向位移的积分，$2r^2[h(r)-\tau/r]=y-x$。正多边形包含相邻两圆心之间的线段，且整图含于相应孤立凸角。在靠一边的半弧上有
$$
       \delta_{l/r}(\theta)\le h(r)-H_n(\theta)\le e_{\beta,r}(\theta)
                           \qquad(0\le\theta\le\beta/2).
$$
其中 $e_{\beta,r}=h(r)-C_{0,r}$ 是[圆角](fillet.md)的单角下降。

下盖用 $w_\beta=z\sin\theta-(1-\cos\theta)$。由 $2nz\le4$、$n\beta=\pi$ 及 $\int Z_{l/r}=y-j_{l/r}$，
$$
    r\partial_r B_n(q,r)
          \ \ge\ \pi y-C j_{l/r}
                  - C\int\min(1,\theta/\beta)Z_\infty\,d\theta
          \ \ge\ \pi y-C j_{l/r}-C n^p S .                       \tag{3}
$$
熵的首斜率允许很大，需保留精确的 $\pi y$。

上盖也有相同的首项。存在只依赖 $r,n$ 的非负量 $G_n(t)$，使
$$
 \begin{split}
    r\partial_r B_n(q,r)&\le \pi y+G_n(t),\\
    k*G_n&\le C(1+k*\bar F+n^p k*S).
 \end{split}                                                        \tag{4}
$$
$\beta$ 充分小时直接将 $\mathcal D_n$ 放大至 $\mathcal D_0$，再用 (BX)–(BY)。具体正部费用除了常数外，只有 $R_\beta(t)/\beta$ 和 $C\int_0^{\beta/2}\theta^{1/12}Z_\infty d\theta$。前一项在卷积下，由 (BX) 只付 $C\beta^{1/32}(1+k*\bar F)$ 和 $C\beta\, k*\int_{c\beta}^{\pi/2}Z_\infty/\theta$，后者至多 $C n^p k*S$。此处 $p<1/12$。可取 (2) 右边使用 $\mathcal D_0$ 后减 $\pi y$ 的正部为 $G_n$，因 (BY) 的点态上盖中已可丢掉负项。

给出大角时的说明。选一枚足够小的固定 $\beta_0$，只处理 $\beta\ge\beta_0$。在距任一端 $\beta_0/2$ 以内，取同端出发的 $\beta_0$ 单角，它含原图，所以上盖仍是 $e_{\beta_0,r}$。在其余弧段，按根角选一枚从本弧内截出的真子弧，法向宽 $\beta_0$，根的相对角任取 $[\beta_0/4,\beta_0/2]$。其两端切线向外延长后的单角含原图。因而 $r^2$ 乘这部分下降由
$$
             C_{\beta_0}r^2\int_{\beta_0/4}^{\beta_0/2}
                                       e_{\beta_0,r}(\theta)d\theta
$$
上盖，卷积只付 $C_{\beta_0}(1+k*\bar F+k*S)$，用 (BO) 的固定角段和 $\delta_\infty$ 即可。在两端用 $w_\beta\le z\sin\theta$，再按 (BX) 的连续角换元，主项至多 $2nz y$，误差仅为同样的上盖。扣掉 $n(2z-\beta)(y-x)$ 就给出 (4)。这包括 $n=2$，没有在大角上给 $y$ 另乘放宽的常数。

## 在同一内切圆上消去首项

记 $u=q/r\ge 4$。随后的卷积使 $q=ue^t$ 和 $r=e^t$ 同步改变。由 (3)–(4)，两体到 $r=q$ 都成为同一枚盘，故
$$
 \boxed{\quad
  k*|B_n(ue^t,e^t)-B_2(ue^t,e^t)|
        \le C_\alpha u^\alpha n^\gamma [1+k*(J+S)(t)] .
 \quad}                                                             \tag{5}
$$
左边卷积的参数是 $t$。确实在固定 $q$ 下，用 $w=\log(q/s)$ 表从共同盘向下积分经过的圆角半径 $s$，$0<w<\log u$。此时 $l/s=2z(e^w-1)$。相减后 $\pi y$ 消去，只剩 $G_n,G_2,Cn^p S$ 和
$$
              C[1+n^\gamma(e^w-1)^{-\gamma}]J
$$
在 $t+\log u-w$ 的取值。核位移至多付 $u^\alpha e^{-\alpha w}$，$w=0$ 处因 $\gamma<1$ 可积，给 (5)。即使 $u$ 随 $n$ 增大也没有多付一次 $u$。边界 $r=q$ 用有限片在面积变化下的连续性。

以 $d_n$ 表在一条平直边的方向加线段时的余熵导数。由[方向一阶式](support.md)，
$$
           \partial_q B_n(q,r)=2nz\,d_n(q,r) .
$$
确实中心对称多边形是半圈中 $n$ 条边所给的对称线段之和，同一边长随 $q$ 的导数为 $2z$。所有方向等值。沿水平方向平移直到无穷长所得矩形宽度是 $2q$。因此
$$
                       d_n(q,r)+i(2q)\ge0 .
$$
取 $0<v\le1$，$n$ 为足够大的整数且 $n\ge v^{-8}$。令 $U=nv$，取 $q/r$ 在 $[U/16,U/12]$ 上的归一光滑密度，即 $q/r=U c$，$c$ 在该固定段上有一份光滑紧支概率密度。写 $\mathbf E_c$ 为此平均。$n$ 的绝对下界可选到 $q>4r$，且 $c_1vr\le l\le vr$。有
$$
 \boxed{\quad
    k*\mathbf E_c\{ r[d_n(q,r)+i(2q)]\}
          \le C n^{-1/2}[1+k*(J+S)] .
 \quad}                                                             \tag{6}
$$
对 $B_n-B_2$ 的 $q$ 导数在 $c$ 上分部，由 (5) 付 $C U^{\alpha-1} n^\gamma$ 乘共同上盖。正方形导数用[横截带 (2)](rectangle.md)和 $q$ 倍率的核位移，付 $C U^{\alpha-1}(1+k*\bar F)$。条带率只付 $C/U$。系数 $2nz$ 在固定正紧段，且 $U\ge n^{7/8}$，$(7/8)(1-\alpha)-\gamma>1/2$。由此得到 (6)。


## 读一端帽的小角

把顶边放平，沿其方向向左延长 $K_n$，考察不动的右前缘。由一阶有根公式及沿一条直线的凹性，
$$
    d_n+i(2q)
      =\int_{\partial_+ K_n} n_x
                    [H_{K_n}-H_{K_n+(-\infty,0]e_x}]\,ds .        \tag{7}
$$
$\partial_+$ 是外法向横分量为正的前缘，式中最后一份只指有限伸长后的递减极限。事实上每一固定伸长的导数可让后端不动、向右推进，然后连同根平移回去。沿伸长趋于无穷取极限，余斜率的终值为 $-i(2q)$。所有被积差非负。

右上圆角的起始小段 $0<\theta<\sigma<\beta/4$ 是所要的一份前缘，其法向横分量为 $\sin\theta$。以这段弧的盘为基准，$K_n$ 包含长 $l$ 的向左圆头条 $T_l$，而 $K_n+[-L,0]e_x$ 包含长 $L$ 的向左圆头条。由 $l\le vr$ 可得
$$
 \begin{split}
    \int_0^\sigma (Z_\infty-Z_v)d\theta
       &\le 2r[d_n+i(2q)]\\
       &\quad+2\sigma r^2\int_0^{\beta/4}
                         [H_{T_l}-H_{K_n}]\,d\theta .              \tag{8}
 \end{split}
$$
这是在根上先比较 $H_{T_{vr}}\le H_{T_l}$，再由长后臂包含得单向上盖。第二项必须在 $K_n$ 与 $T_l$ 共同的两端弧内处理。

按[两端真弧](crown.md)的同时扫动，存在与 $n,v$ 无关的有限 $A\ge1$ 使
$$
        k*\mathbf E_c\, r^2\int_0^{\beta/4}
               [H_{T_l}-H_{K_n}]\,d\theta
                   \le C n^A(1+k*\bar F).
$$
若扫动只给更小的固定比例 $\beta$，在 (8) 中也把 $\beta/4$ 换成该比例。左侧的角段保持距所用的右固定点有固定比例的 $\beta$ 余量。因 (8) 左端不含 $c$，直接代入 (6)，得到
$$
 \boxed{\quad
       k*\int_0^\sigma (Z_\infty-Z_v)d\theta
           \le C(n^{-1/2}+\sigma n^A)[1+k*(J+S)] .
 \quad}                                                             \tag{9}
$$

## 反馈给完整长度

令 $B>A+2$ 固定，取 $\sigma=n^{-B}$，$n=\lceil n_0 v^{-8}\rceil$。在大于 $\sigma$ 的角段用 $m_0\ge\sigma^p$，由 (9)
$$
     k*j_v\le C n^{-1/2}[1+k*(J+S)]+ n^{Bp}k*S .
$$
取 $0<p<\min(1/12,\gamma/(16B))$。$A$ 来自纯几何，不依赖 $p$。乘 $\gamma v^{\gamma-1}dv$ 积分，第二项可积。固定 $n_0$ 充分大使第一项中 $k*J$ 的系数小于 $1/2$。故 (1) 第一式成立。这里可先对全长积分，因为 $J\le y$ 使卷积在每个有限时刻有值。整数取整不改变任何积分比较。

更定量地，存在常数 $\delta_0>0$ 使
$$
 k*\int_0^1\!\!\int_0^\sigma (Z_\infty-Z_v)d\theta\,dv
     \le C\sigma^{\delta_0}(1+k*S) .                              \tag{10}
$$
取 $n=\lfloor\sigma^{-1/B}\rfloor$，对 $v\ge n^{-1/8}$ 用 (9)。对更小的伸长，用 $k*F_r(rn^{-1/8})\le C n^{-(1-\gamma)/8} k*J$，再用已证的第一式。可取 $\delta_0=(1-\gamma)/(8B)$。对 $\theta\ge\sqrt{\epsilon}$ 用 $1-m_\epsilon^*\le C\sqrt\epsilon$，对另一段用 (10)，得到 (1) 第二式，比如 $\delta=\delta_0/2$。

沿[截角 (7)](inner.md)左侧趋零的任意列，取 $m_j=m_{\epsilon_j}^*$，$\epsilon_j\downarrow0$。由 $S\le 2 S^{m_j}$ 与 (1)，不再需要事先上盖[直边替换 (6)](shortcap.md)中的 $W_*$。该稿 (7)–(9) 的证明自 $\bar F-F^{m_j}(\,\cdot\,;1)\to0$ 起原样成立。特别每个固定物理长度上的完整直扫量和两臂条件量均在同一核下一范数恢复，任意固定倍率集上可用同一列。不能由这一句直接把任意趋零长度处的斜率换成 $i_Q(2)$，仍按固定长度后再缩小的顺序使用。
