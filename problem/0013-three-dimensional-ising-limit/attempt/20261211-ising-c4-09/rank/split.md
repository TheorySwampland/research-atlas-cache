# 近端法向的整网定位只收平方根亲和测度

Lacia，ising-max-09。候选。接[倒剂量 (4)–(5)](damping.md)、04 [多标签 (1)–(2)](../../20261211-scale-information/contact/inverse.md)（a57d5372）、[平段 (1)–(4)](../../20261211-scale-information/contact/plateau.md)（f2248b16）。比较 01 [外方向 (7)](../../20261211-c4-01-dilation-order/walk/convex.md)及 04 [微观分离 (1)–(4)](../../20261211-scale-information/contact/affinity.md)（56995737）。这里允许网宽随同一行的试验改变，全部胞合计付一次。没有三次严格差前提。

## 一次跨面的精度

用倒剂量稿的题定实际切线 $X$、非负有界紧支密度 $\mu$、$B_X$ 和二点根 $g$。$P$ 为切面，$\mu_1,\mu_2$ 是按两侧限制的密度。由该稿 (5) 和算术几何平均，
$$
   0\le B_X(\mu)-B_X(\mu_1)-B_X(\mu_2)
     \le C\iint [g(d(z,P))+g(d(w,P))]
                                      d\mu_1(z)d\mu_2(w).          \tag{1}
$$
只在被切分的对上支付。下面若把两边都限制在某一共同父胞，仍使用相同的整张平面的距离。

取 $l>0$，在 $\mathbb R^3$ 原点附近宽 $l$ 的基本域均匀平移边长为 $l$ 的方体网格，记为 $\mathcal D_l$。置 $d=|z-w|_\infty$，$g(d)$ 乘零的端点按零延拓。则
$$
 \boxed{\quad
 0\le {\mathbb E}
       \left[B_X(\mu)-\sum_{D\in\mathcal D_l} B_X(\mu_D)\right]
    \le C I_l(\mu):= C\iint g(d)\min(1,d/l)\,d\mu(z)d\mu(w)
    \le C' g(l)|\mu|^2 .
 \quad}                                                             \tag{2}
$$
证明先取 $L=2^m l$ 充分大，$L$ 层整网均匀平移，后续用同一原点依次按三个坐标轴平分父胞。对每一对 $z,w$，在边长 $s$ 层的共同父胞中，若被坐标 $j$ 的中面切分，则 $s\ge d$，该坐标的平面落在 $z_j,w_j$ 之间。略去其它事件，该层 (1) 中 $g(d(z,P))$ 的期望至多
$$
           \frac1s\int_0^{|z_j-w_j|} g(t)\,dt
                      \le C\frac d s g(d).
$$
$w$ 项同理。这里只用 $\beta<1$。求和 $s=2l,4l,\ldots,L$ 且 $s\ge d$，得到所示核。若顶层没有一个共同父胞包括全部支撑，另付最多 $B_X(\mu)$；该事件概率在每行固定 $l,\mu$ 后随 $m\to\infty$ 趋零。底网分布不变。最后一个上盖用二点根的滑动幂。

## 任选近端排名与全部子胞

给 $F_X(f)\le1$ 的非负有界紧支体窗，取 $\alpha\ll f$ 为概率，要求对任意上下有正界的可测 $w$ 有
$$
           F_X(wf)\int w^{-1}d\alpha\ge1-\delta .                  \tag{3}
$$
这里 $df=f(z)\,dz$。适用于以下情形。

* 任一 $\lambda_j(f)\ge1-\delta$ 的正倒根法向
$\alpha(E)=D_{f\mathbf1_E}\log\lambda_j(f)$，或这些法向的任意凸组合，$\delta$ 还可改为加权平均亏量。用 04 多标签 (2) 及单根导数的传递。
* 任何满足 $(1-\delta)\int w\,d\alpha\le F_X(wf)$ 的概率法向。用 Cauchy 即可。

先取 $d\alpha/df$ 有本行自己的上盖，实际有界体窗的有限排名符合该条件，见 04 平段稿 (2) 以后。令
$$
          d\mu=\sqrt{df\,d\alpha},\qquad
          m=|\mu|^2,\quad
          b_D=B_X(\mu_D),\quad e_D=\alpha(D)-b_D .
$$
则
$$
 \boxed{\begin{aligned}
     &0\le e_D,\qquad
        {\mathbb E}\sum_D e_D\le\delta+C I_l(\mu),\\
     &\sum_D(1-F_X(f_D))\alpha(D)\le\sum_D e_D,\\
     &\sum_D\alpha(D)\le \sum_D F_X(w_D f_D)
                   \int_D w_D^{-1}\,d\alpha+\sum_D e_D
                     \quad\text{对每胞任意正有界可逆 }w_D .
 \end{aligned}}                                                      \tag{4}
$$
事实上 (3) 等价于 $B_X(\mu)\ge1-\delta$。给定一份可行试窗 $h=\mu/d$，令 $w=h/f$ 于 $f>0$，零处任取正值。若 $w$ 无正下界，用 $w+\epsilon$ 测 (3)，$F_X((w+\epsilon)f)\le1+\epsilon$，再用单调收敛。反向用倒剂量稿 (4) 以前的任意试验上盖并按 $F_X(wf)$ 归一。对子胞逐个用
$$
            b_D\le F_X(w_D f_D)\int_D w_D^{-1}\,d\alpha .          \tag{5}
$$
$w_D=1$ 得 $b_D\le F_X(f_D)\alpha(D)$。按 (2) 求和即得 (4)。若 $F_X(f_D)=0$，胞内无质量，略去即可。每一份网格上最末行对所有权同时成立，故可以先选好网再选 $w_D$。

若有另一场 $Y$ 满足 $F_X\le F_Y$ 于全体正窗，且 $F_Y(f)\le1$，则 $B_X\le B_Y$。于是
$$
     \sum_D [B_Y(\mu_D)-B_X(\mu_D)]\le\sum_D e_D,\qquad
     \sum_D [\alpha(D)-B_Y(\mu_D)]\le\sum_D e_D .                 \tag{6}
$$
两式中各差逐胞非负。不需要两场在同一根上读导数。

## 变动网宽与磁荷

若 $g(l)m\to0$ 且 $\delta\to0$，则除去趋零的平移概率和 $\alpha$ 总量，对同时保留的全部胞，$e_D/\alpha(D)\to0$，$F_X(f_D)\to1$。方向损失可取 (4) 右侧期望的任意小的固定次幂，例如以三次方根依次去坏网、坏胞。对远离首根的一枚子窗不必重测整份 $f$。这里的 $g(l)m$ 可小于 $g(l)|f|$ 任意倍。

再假定全部子胞自身 $J_X(f_D)\le K/g(l)$，$K$ 固定。由 (5) 将 04 平段 (3) 用于 $f_D$ 和 $\alpha|_D/\alpha(D)$，得
$$
 \boxed{\qquad
     g(l)\mu(D)^2\le C K\,\alpha(D)
                         \left(\frac{e_D}{\alpha(D)}\right)^\theta ,
   \quad
     g(l)\,{\mathbb E}\sum_D\mu(D)^2
                      \le C K(\delta+C I_l(\mu))^\theta .
 \qquad}                                                           \tag{7}
$$
空项取零，$\theta\in(0,1)$ 沿用该稿，末式用 Jensen。特别地在[共用窗 (4)](../projection/common.md)（35993015）的固定截顶平台反面，$g_X(R)m\lesssim\delta^\theta$ 于整窗支在 $Q_R$ 时。可取 $l=R\delta^p$，任意 $0<p<\theta/\beta$，使 (4) 期望为 $O(\delta^{\theta-p\beta})$。这把不同格距的近端比较推进到一个明确随余量缩小的网宽。仍未排除 $\mu$ 在更小尺度重分配，且若 $M(c)>M(1)$，这里没有假定或得到相同的整窗磁荷上盖。
