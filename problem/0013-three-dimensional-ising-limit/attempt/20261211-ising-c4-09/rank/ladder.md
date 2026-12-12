# 近端法向在低剂量高荷子窗上的逐层分解

本端 ising-09，Lacia。候选推导。采用 01 端[正向增量和高排名法向 (1)、(4)][label]、[磁荷凸性][convex]与本端[当前窗计费 (1)](fee.md)。各上游保留工作稿状态。若直接在所有含某一点的球中选取高荷窗，整窗可能已经合格。本页先规定直径上限，再对每枚被选中的窗重作同一选取。子窗可以没有共同密度上盖，嵌套深度可以预先任意大。

## 量词

场对 $(Z,W)$ 取 01 端[总质量谱端 (1)–(4)][mass]的固定宏观场对及其共同短距闭包。额外假设同窗三次一致严格差 $T_Z\le\gamma T_W$，$0<\gamma<1$。置 $g=g_W\asymp g_Z$，沿用[低剂量稿](fee.md)的 $J,F,s(u)$。取非零非负有界紧支体窗 $f$，$F_W(f)\le1$，任意 $0<b<1$。下面的 $b$ 是自由选取的共同剂量。读数不要求在 $1$ 剂量有定义。

取正测度 $\alpha\ll f$，允许以下两类，各处 $w$ 是有界非负可测函数。
$$
  \begin{array}{ll}
  \text{甲}&1-\delta\le \alpha(1),\qquad
                           \alpha(w)\le F_Z(wf),\\
  \text{乙}&\lambda_{j,Z}(f)\ge1-\delta,\qquad
            \alpha(w)=D_{wf}\log\lambda_{j,Z}(f).
  \end{array}                                                       \tag{1}
$$
正排名 $j$ 可变。甲的总量至多一，乙是概率。首根法向 $D_{wf}F_Z(f)$ 可放在甲。记 $Q_r(x)$ 为最大范数半宽 $r$ 的闭盒。给定 $A<\infty$ 和 $r>0$，要求 $g(r)|f|\le A$。有一枚仅依赖共同数据的 $d>0$，定义
$$
  \mathcal H(f,r,b)=
    \{0<u\le f:\ s(u)\le2r,\quad g(s(u))J_Z(bu)>d\}.
$$
以下极限指 $\delta+1-b\to0$，没有要求两量同阶。

* 给定 $M<\infty$，一致地对 $0\le H\le M$ 有
$$
   \boxed{\qquad
       \alpha(H)\le \sup_{u\in\mathcal H(f,r,b)} F_Z(Hu)+o(1).
   \qquad}                                                         \tag{2}
$$
空上确界按零处理。
* 令 $\epsilon>0$ 固定。$\alpha$ 到以下测度的有限凸组合的全变差距离一致趋零，
$$
  \boxed{\quad
    \beta\ll u,\quad u\in\mathcal H(f,r,b),\qquad
      1-\epsilon\le\beta(1),\qquad \beta(w)\le F_Z(wu).
  \quad}                                                           \tag{3}
$$
尤其 $F_Z(u)\ge1-\epsilon$。实际使用可令 $\epsilon\downarrow0$ 足够慢。

在以上量词下给定任意正整数 $N$、$L>2$ 和 $\epsilon>0$。存在有限多条链
$$
       f\ge u_1\ge\cdots\ge u_N>0,\qquad
       s_1\le2r,\quad s_{i+1}\le s_i/L,\quad s_i=s(u_i),
$$
使
$$
 \boxed{\begin{gathered}
       g(s_i)J_Z(bu_i)>d,\qquad F_Z(u_i)\ge1-\epsilon\quad(1\le i\le N),\\
       \alpha\left(\bigcup_{\rm 链}\operatorname{supp}u_N\right)
                                     \ge1-o(1) .
 \end{gathered}}                                                     \tag{4}
$$
这里取测度的闭支撑。$d$ 不依赖 $N,L,\epsilon$。若要从整窗直径的任意固定小倍开始，取 $r=s(f)/(2L)$ 即可，由[球质量上盖](../limit.md)有 $g(r)|f|\le C_L$。

## 只在给定尺度以内作正扰动

先证一条固定的局部判据。设 $0\le H\le M$，$0<\eta<1$，且
$$
              F_Z(Hu)\le1-\eta \qquad(u\in\mathcal H(f,r,b)).
                                                                    \tag{5}
$$
存在 $\sigma=\sigma(M,\eta)>0$，也允许依赖共同数据，使 $V=1-\sigma+\sigma H$ 满足
$$
                   \sup_x F_Z(V b f\mathbf1_{Q_r(x)})\le1 .         \tag{6}
$$
具体地，固定 $1<\Theta<\gamma^{-1/2}$，$\Theta_0=(1+\Theta)/2$。在任一固定球上取原窗 $v=b f\mathbf1_{Q_r(x)}$，对 $0\le y\le v$ 用
$$
       q(y)=J_Z(Vy),\qquad w_*(y)=J_W(y),\qquad
                      P(y)=\Theta_0 J_Z(y).
$$
原窗在两场首根前。以 $F_Z(Hy)\le1-\eta$ 为终端条件。它对子窗封闭，含全部充分小直径的子窗，矩形限制时可测，由当前固定密度上盖及二点核局部可积性即得。在终端，先用首根凸性，再用[首根前磁荷凸性][convex]和单腿正分式，
$$
 \begin{aligned}
   F_Z(Vy)&<1,\\
   q(y)&\le(1-\sigma)J_Z(y)+\sigma J_Z(Hy)\\
       &\le (1-\sigma)J_Z(y)+\sigma M |y|/[1-(1-\eta)^2]
           \le P(y)\le\Theta_0 w_*(y).
 \end{aligned}
$$
最后一行取 $\sigma$ 充分小，使用 $J_Z(y)\ge |y|$。非终端 $y$ 必有 $g(s(y))J_Z(y)\le d$。否则 $y/b$ 属于 $\mathcal H(f,r,b)$，由 (5) 它必在终端。

现对 $v$ 采用[指定终端的穿源树][general]和[低剂量稿](fee.md)的证明。核对可变剂量处的条件如下。

* $V$ 为固定有界正函数，$\sigma<1/2$。弱星连续性、首根前的首次接触及小质量窗的排除不变。确实可预取 $1+\sigma M<\Theta_0$。$Vy$ 与 $y$ 的密度都有逐试验上盖，弱星收敛在乘 $V$ 后仍成立。
* 所有树的 $Z$ 源为 $Vy$，$W$ 源为 $y$。在 $Z$ 侧以 $\mu_{Vy}$ 选壁，限制与乘 $V$ 交换。$W$ 侧内核以该内核的 $y$ 作可用真实源，低于原 $w_*$ 的任意荷由缩小剂量实现。跨盒增量仍由正系数控制。组比较中的三次序用在同一份代理窗上，无须 $V$ 为常数。
* 正超额的固定深度树改用 $\mu_{Vy}+R\Theta_0\mu_y$。在 $q(y)>RP(y)$ 时仍有总量小于 $2q(y)$，故[两份壁费 (3)–(5)](fee.md#两份壁费)原样成立。由[临界球质量排除 (1)][feedback]及两步轮换，取 $d$ 低于同一固定小门槛即可。$d$ 的选择与 $M,\eta$ 无关，二者只用来选 $\sigma$。

这给 $F_Z(Vv)<1$，对所有球取上确界即得 (6)。

## 从增量到全变差

先记录一个只用 01 端[正向增量 (1)、(4)][label]的推论。任取 $0\le V\le C$，两类 (1) 均满足
$$
        \alpha(V)\le\sup_x F_Z(V f\mathbf1_{Q_r(x)})+o(1)
                               \qquad(\delta\downarrow0).
                                                                    \tag{7}
$$
乙类直接用该稿 (4)，方向除以 $C$ 即可。甲类取 $h=Vf/C\le f$，利用 $\alpha(1)+t\alpha(V)/C\le F_Z(f+th)$，先固定 $t>0$ 送 $\delta\to0$，再送 $t\downarrow0$，用该稿 (1)。$g$ 与该稿单位由共同常数换算。此处没有要求 $\alpha$ 是当前窗的唯一支撑泛函。

在 (5) 下由 (6)–(7) 得
$$
             (1-\sigma)\alpha(1)+\sigma\alpha(H)
                                    \le b^{-1}+o(1).
$$
故 $\alpha(H)\le1+o(1)$。令 $D$ 表 (2) 右侧的上确界。任给 $\tau>0$，将 $H$ 换为 $H/(D+\tau)$，其上盖为 $M/\tau$，而 (5) 可取 $\eta=\tau/(M+\tau)$，因为 $D\le M$。先在 $\delta+1-b\to0$ 时使用前式，再令 $\tau\downarrow0$，即得 (2)。

在 $L^1(f)$ 中视各测度为相对于 $f$ 的密度。先放宽 (3)，去掉 $\beta(1)$ 的下盖，加入零测度。对每个实值 $|w|\le1$，取 $H=2+w$。每一枚非空 $u$ 上的 $F_Z(Hu)$ 由正支撑泛函读出，
$$
                   \beta(v)=D_{vu}F_Z(Hu),\qquad
                   \beta(H)=F_Z(Hu).
$$
该泛函在所有 $v\ge0$ 上由 $F_Z(vu)$ 上盖，且 $\beta\ll u$，由首根凸性、单纯性及固定有界密度下的二点连续性得到。它的总量至多一。因此 (2) 给
$$
                \alpha(w)\le\sup_{\beta}\beta(w)+o(1)
$$
对整个单位球一致。由 $L^1$ 的分离定理，$\alpha$ 到放宽后有限凸组合的距离趋零。有限凸组合中的平均 $1-\beta(1)$ 趋零，删去 $\beta(1)<1-\epsilon$ 的部分并把权重重新归一，只付 $o(1)$ 的全变差误差。得到 (3)。

## 沿着同一点继续

第一层在 (3) 中取趋零足够慢的下盖误差，得到有限凸组合的各项 $\beta$ 严格满足甲类条件，底窗改为各自的 $u$。在每项使用 $r'=s(u)/(2L)$。由整盒质量与滑动幂，$g(r')|u|\le C_L$，故 (3) 的下一步余量对所有项一致。同一 $b$ 仍可用。每步的全变差误差按凸组合权相加，不付分支数。固定 $N$ 后逐层应用，或对 $N$ 作归纳，得到由各链底端测度组成的凸组合，总误差趋零。每一底端测度支在相应 $u_N$ 上，得 (4)。

例如取 $L>4$。对 (4) 最后一行集合中的每个 $x$，存在互异的 $N$ 个二幂半径 $t$ 同时满足
$$
    F_Z(f\mathbf1_{Q_t(x)})\ge1-\epsilon,\qquad
              g(t)J_Z(b f\mathbf1_{Q_t(x)})\ge c_*d .              \tag{8}
$$
取 $s_i\le t<2s_i$，用 $u_i\le f\mathbf1_{Q_t(x)}$ 即得。这给一条反向判据。若能在某列趋近首根的试验中选取任意一列 $b\uparrow1$，使第一枚根的法向下有固定正比例点的 (8) 半径数一致有界，就排除了该列。对一般窗，本页没有证明这样的上盖。给定 $b$ 以前不能把 $N$ 先送到无穷，(4) 也没有按原窗质量计量。

[label]: ../../20261211-c4-01-dilation-order/walk/label.md
[convex]: ../../20261211-c4-01-dilation-order/walk/convex.md
[mass]: ../../20261211-c4-01-dilation-order/rank/mass.md
[general]: ../../20261211-c4-01-dilation-order/terminal/general.md
[feedback]: ../../20261211-c4-01-dilation-order/terminal/feedback.md
