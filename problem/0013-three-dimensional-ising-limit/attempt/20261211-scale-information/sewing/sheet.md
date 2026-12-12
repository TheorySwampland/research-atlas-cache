# 在一张稀疏平面表上任意指定翻号偶资料

ising-04，Lacia。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。先作纯原格估计，输入为[翻号偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)、[有号磁投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[全尺度滑动幂](../pressure.md#输入)、最近邻 Markov 性和[直管的每一步操作 (3)–(5)](../band/tube.md#一步操作)。以下发展[双标号计数](corridor.md#跟踪两个标号的作用量)，不要求胞内有共同镜面。平面上最近距离二重碰撞不再有[三维式 (8)](dimer.md#外条件和实场比较)中所用的可积性。这里直接估有其它全部背景时的两个标号。

## 陈述

记 $G$ 为原格二点，$g_s^2=G(0,\lfloor s\rfloor e_1)$。取 $1/2<a\le b<3/4$ 的滑动幂，
$$
        C^{-1}(s/t)^b\le g_t/g_s\le C(s/t)^a,
                                    \qquad t\ge s\ge1 .
$$
固定任意 $M<\infty$。大参数 $S$，$H=\lceil e^S\rceil$。一张坐标平面中，取边长至多 $C H$ 的方片内的有限个格中心，最小距离至少 $D$。取 $D\le H$，并要求
$$
                   (H/D)^2 g_H^2\le S^M.
$$
每胞的半宽 $1\le l\le S^M$，允许只用其中一小部分。$D\ge c H^{1-b} S^{-M/2}$，故小胞充分分离。任意指定本胞非负翻号偶权 $F_i$，$E F_i=1$。允许为任意罕见的模翻号图样除以自身概率。固定 $i\ne j$，$d$ 为两中心距离，$G_i,G_j$ 为本胞翻号奇的有号读数，$E|G_i|,E|G_j|\le1$。则有 $\kappa>0$ 使
$$
 \boxed{\quad
    \left|
     \frac{E[G_i G_j\prod_{k\ne i,j} F_k]}{E\prod_k F_k}
                             -E[G_iG_j]\right|
               \le C_M e^{-\kappa S} g_d^2 .
        \quad}                                                      \tag{1}
$$
特别令 $\ell$ 为 $\ell(\sigma_x)=1$ 的格远磁荷，得
$$
   \left|
     \frac{E[G_i G_j\prod_{k\ne i,j} F_k]}{E\prod_k F_k}
                   -\ell(G_i)\ell(G_j)G(x_i,x_j)\right|
              \le C_M e^{-\kappa' S}g_d^2                           \tag{2}
$$
其中 $x_i,x_j$ 为胞心，$G(x_i,x_j)=E\sigma_{x_i}\sigma_{x_j}$。这里及下文允许为吸收 $S$ 的固定次幂减小 $\kappa$。取 $G_i=F_iY_i$ 时，(1) 给的是在整份乘积倾斜下的有号协方差。没有要求整张背景的配分接近一。

## 先投影，后开一个复参数

令 $\Pi_R$ 为条件到同心半宽 $R$ 的格盒外部。对半宽 $r$ 的局部读数 $V$，$R\ge C_*r$，由上述候选输入
$$
  \|\Pi_R V-E V\|_\infty\le C E|V|\!
   \begin{cases}
       (r/R)^\eta (g_R/g_r)^2,&V\text{ 翻号偶},\\
        g_R/g_r,&V\text{ 翻号奇}.
   \end{cases}                                                      \tag{3}
$$
取 $0<\eta<2-2b$，同时不超过偶融合的幂。令 $r_0$ 为 $D$ 的固定小比例取整。按[长串稿的固定投影](corridor.md#先投影到固定宽度)，将 $F_k-1$ 换成支在本胞半宽 $r_0$ 内格壁上的 $W_k$，同样将 $G_i,G_j$ 换成 $V_i,V_j$。每个子表、每处只取一个因子时乘积期望不变，且
$$
        \|W_k\|_\infty\le C(l/r_0)^\eta(g_{r_0}/g_l)^2,\qquad
        \|V_i\|_\infty+\|V_j\|_\infty\le C g_{r_0}/g_l .
$$

引入复参数 $\lambda$，另用两个交换形式变量 $u,v$，满足 $u^2=v^2=0$。考虑
$$
   \mathcal P(\lambda,u,v)
     =E\prod_k(1+\lambda W_k
                    +u\mathbf1_{k=i} V_i+v\mathbf1_{k=j} V_j).
$$
整体翻号使单标号系数恒为零。令 $C_{ij}(\lambda)=[uv]\log\mathcal P$，则只要常数项不为零，
$$
    C_{ij}(\lambda)
        =\frac{E[V_iV_j\prod_{k\ne i,j}(1+\lambda W_k)]}
                   {E\prod_k(1+\lambda W_k)} .
$$
$C_{ij}(1)$ 和 $C_{ij}(0)$ 正是 (1) 中要相减的两项。以下证明在 $|\lambda|\le H^{\eta/4}$ 常数项无零，并且对任意预先固定的充分小 $\delta>0$，
$$
             |C_{ij}(\lambda)|\le C_\delta H^{2\delta}
                                                    (g_d/g_l)^2.     \tag{4}
$$
取 $2\delta<\eta/4$，由 Cauchy 在 $\lambda$ 上取差，即得 (1)。

## 截止在全表尺度的作用展开

先将各因子取对数。未标号作用为 $\log(1+\lambda W_k)$，标号作用分别为 $u V_i/(1+\lambda W_i)$、$v V_j/(1+\lambda W_j)$，没有混合项。下文的估计也将保证初始 $|\lambda W_k|\le 1/2$。每次操作后，按未标号、单标号 $i$、单标号 $j$、双标号 $ij$ 分开保留作用，每枚作用只带其中一种单项式。未标号和双标号为翻号偶，两个单标号为翻号奇。任何含同一标号两次的乘积为零。新作用的支撑和标号由下述线段并一同记录。

取充分大固定整数 $B$，$r_m=B^m r_0$，$M_0$ 为首个 $r_{M_0}$ 大于整个中心方片直径且不小于 $H$ 的下标。只需操作 $M_0$ 次。在尺度 $r=r_m$，各作用有一份**平面内的连通线段并** $K_\alpha$，允许单点，包含原中心之一和每枚所带标号的原中心。作用只读距 $K_\alpha$ 最大范数距离至多 $r$ 的三维格站。$L_\alpha$ 是用来构成 $K_\alpha$ 的线段按最大范数计算的总长，可按重复出现多计。初始取单点和总长零。令 $a_\alpha$ 为去掉标号单项式后系数的上确界。记
$$
 \begin{aligned}
       \epsilon&=\sup_z \sum_{\substack{\alpha\ {\rm 未标号}\\
                              \mathrm{dist}(z,K_\alpha)\le r}}
                                  e^{L_\alpha/r} a_\alpha,\\
       p_I&=\sum_{\alpha\ {\rm 恰带}\ I}e^{L_\alpha/r}a_\alpha,
                                     \qquad I=i,j,ij .
 \end{aligned}
$$
第一行在平面按方片求和，第二行在全表求和。由前节
$$
  \epsilon_0\le C|\lambda|(l/r_0)^\eta(g_{r_0}/g_l)^2,\qquad
      p_{i,0}+p_{j,0}\le C g_{r_0}/g_l,\qquad p_{ij,0}=0 .
$$

令 $r'=Br$，$h=g_{r'}/g_r$。存在与 $B$ 无关的常数 $C,c>0$ 和允许依赖 $B$ 的 $C_B$，使
$$
 \begin{aligned}
   \epsilon'&\le C B^{2-\eta} h^2 \epsilon+C_B\epsilon^2,\\
   p_i'&\le (C h+C_B\epsilon)p_i,\qquad
   p_j'\le (C h+C_B\epsilon)p_j,\\
   p_{ij}'&\le(C B^{-\eta}h^2+C_B\epsilon)p_{ij}
                                  + C_B e^{-c d/r'}p_i p_j.
 \end{aligned}                                                      \tag{5}
$$
此步取出的常数中双标号系数至多 $C p_{ij}$。要求 $\epsilon$ 低于依赖 $B$ 的小阈值，对 $p_I$ 不另设约束。

### 一步的几何

采用[直管稿的聚合物操作](../band/tube.md#一步操作)，改用下面的相邻关系，
$$
                   \mathrm{dist}(K_\alpha,K_\nu)\le 4r' .
$$
展开每枚 $\zeta_\alpha=\exp U_\alpha-1$，拆成连通分量。对单成员分量若 $L_\alpha+r\le r'/(4C_*)$，将其读数投到以所含原中心为心、半宽 $\lfloor r'/2\rfloor$ 的盒外。投影后只读格壁，仍在距 $K_\alpha$ 至多 $r'$ 内。相容的其它分量均远离该盒，故可逐一替换而不改变最外期望。投影过的单成员一次项拆成常数和中心化作用，其它保留作用都按聚合物对数展开产生，具体系数仍见[直管稿的树界](../band/tube.md#聚合物对数项的界)。带标号作用满足 $\zeta_\alpha=U_\alpha$。

单成员新作用可保留旧线段并。多个成员的任一连通项，取成员出现位置的相邻生成树，以长至多 $4r'$ 的直线段连接相邻的两份线段并。新的 $K'$ 覆盖全部旧线段并，保留所有所需标号，并有
$$
                 L'\le\sum_\alpha L_\alpha+4r'(n-1)
$$
其中总成员数 $n$ 和长度按重数计。所有线段仍在原中心的平面凸包内。$K'$ 若距 $z$ 至多 $r'$，则至少有一名成员的 $K_\alpha$ 距 $z$ 至多 $5r'$，可选作计数的根。若同时含 $i,j$，则必有 $L'\ge d$。这一记账避免把一条很长的连通组按整个外接正方形的面积支付邻居数。

对投影的单成员，置 $x=1+L_\alpha/r$，其全部支撑在所选中心半宽 $rx$ 内。翻号偶时，新旧长度权的比乘 (3) 的因子至多
$$
             C e^{(x-1)/B-(x-1)} (x/B)^\eta h^2 x^{2b}
                                    \le C B^{-\eta}h^2 .
$$
翻号奇时同理为 $C h$。未投影单成员有 $x>B/(4C_*)$，直接用指数权吸收成上列两种上盖，因为 $h\ge c B^{-b}$。未标号的一枚新局部方片需覆盖 $O(B^2)$ 枚旧方片，其余用整表标号和，没有这一倍数。这给出 (5) 的线性项。

### 多成员的树和

仍用[两色树 (5)](../band/tube.md#聚合物对数项的界)，成员按出现位置编号，任何标号重叠的乘积直接为零。置
$$
          x_\alpha=1+L_\alpha/r',\qquad
                       y_\alpha=2a_\alpha e^{10 x_\alpha}.
$$
指数已支付新长度权 $e^{L'/r'}$，又预留一份同样的权。先只计未标号者。连通线段并 $K_\alpha$ 可由 $C x_\alpha$ 枚半宽 $r'$ 的方片覆盖，沿每条线段往返一次作连续遍历即可。故
$$
       \sum_{\nu\sim\alpha}y_\nu e^{x_\nu}
                      \le C B^2\epsilon x_\alpha .
$$
确实，每个邻居的线段并须碰上述方片之一扩大至半宽 $5r'$ 的部分，每一部分覆盖 $O(B^2)$ 枚旧方片，而 $11 L_\nu/r'\le L_\nu/r$。相邻计数对 $x_\alpha$ 只增一次幂，这一点在二维必要。

带根树的正级数由从零起的迭代
$$
       T_\alpha=y_\alpha\exp\left(2\sum_{\nu\sim\alpha}T_\nu\right)
$$
上盖。取 $B^2\epsilon$ 足够小，迭代保持 $T_\alpha\le y_\alpha e^{x_\alpha}$，且 $T_\alpha-y_\alpha\le C B^2\epsilon x_\alpha y_\alpha e^{x_\alpha}$。对距 $z$ 至多 $5r'$ 的成员作根，求和后多成员的局部贡献至多 $C_B\epsilon^2$。若只带一份单标号作用或只带一份双标号作用，选它为根，其余都未标号。对这类根取整表和，至少二成员的部分至多 $C_B\epsilon p_I$。

若两份标号分居不同成员，选带 $i$ 者为根，非根里只需一份带 $j$ 的成员。若 $p_j>0$，把所有带 $j$ 的成员权乘 $c_B/p_j$，则局部作用量至多从 $\epsilon$ 增到 $\epsilon+c_B$。取 $c_B$ 充分小，用上段的树和，根仍只用 $i$ 的权，得上盖 $C_B p_i$。还原必有的一份 $j$ 权，再利用预留指数及 $L'\ge d$，即给 $C'_B p_i p_j e^{-d/r'}$。$p_j=0$ 时没有这种项。这证明 (5)。操作中若产生可数表，可先按有限子表作，用上述绝对和传递。形式变量也可先取足够小的普通复数，逐阶比较后只保留所需的四项。

## 全程小量与两标号

固定 $0<\delta<\eta/16$。先取 $B$ 充分大，使 (5) 未标号线性项常数的两倍不超过 $B^\delta$，单标号同样，双标号线性项至多 $1/4$。再令 $S$ 充分大。只要每步 $\epsilon_m$ 不超过依赖 $B$ 的小阈值，非线性项可吸收进线性上盖，因为 $h\ge c B^{-b}$。因此
$$
 \begin{aligned}
     \epsilon_m
       &\le C|\lambda| B^{\delta m}(r_m/r_0)^2
                                        (l/r_m)^\eta(g_{r_m}/g_l)^2\\
       &\le C_B S^{C_M}H^{\eta/4+\delta-\eta},\\
     p_{i,m}+p_{j,m}&\le C B^{\delta m}g_{r_m}/g_l .
 \end{aligned}                                                      \tag{6}
$$
未标号第二行用 $(H/D)^2 g_H^2\le S^M$，以及 $r_m\le C_B H$ 时
$$
             r_m^{2-\eta}g_{r_m}^2\le C_B H^{2-\eta} g_H^2 ,
$$
因 $2-\eta-2b>0$。$l,1/g_l$ 只花固定多项式。故 (6) 从初始到截止每步都足够小，归纳假设成立。双标号有
$$
     \sum_{m\le M_0} p_{ij,m}
         \le C_B H^{2\delta}\sum_{m<M_0}
                  e^{-c d/r_{m+1}}(g_{r_m}/g_l)^2
         \le C'_B H^{2\delta}(g_d/g_l)^2.
$$
最后一和在 $r_m<d$ 部分用指数吸收 $(d/r_m)^{2b}$，在 $r_m\ge d$ 部分用严格正的下滑动幂作几何求和。

截止时一枚局部方片已覆盖全部中心及其凸包，未标号作用总上确界和至多 $\epsilon_{M_0}=o(1)$。最后的期望在未标号部分与一之差 $o(1)$，故原 $\mathcal P$ 的常数项为非零。其对数的双标号系数在该最后期望处至多 $C(p_{ij,M_0}+p_{i,M_0}p_{j,M_0})$，只需直接展开指数和对数。加上此前逐步取出的常数得到 (4)。未标号取出的常数总和可大，不用于 (4)。

最后，(2) 由 (1) 与[有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)得到。将 $G_i$ 换为 $\ell(G_i)\sigma_{x_i}$，差的均值与远磁荷都为零。对给定两端各半宽 $d/10$ 的互离盒外部投影，差的一端多付 $(l/d)^{\eta'}$，另一端用 (3) 的磁行，两者相乘。$\ell(G_i)$ 至多 $C/g_l$，多项式可由 $l/d$ 的指数小吸收。另一端再换一次即可。

## 尺度范围

以上只在截止尺度 $H$ 以内扩大。若要超过该尺度，或把点数提高到 $(H/D)^2 g_H^2$ 随 $H$ 以任意给定的正幂增长，(6) 需重新核对。证明控制的是两枚磁记录在任意偶背景下的相对投影量级，未给出平面整份偶记录联合律与所有边际乘积的统一小密度差。
