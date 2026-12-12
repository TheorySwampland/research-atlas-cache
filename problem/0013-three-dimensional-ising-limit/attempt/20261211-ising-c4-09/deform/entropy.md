# 全部阶数的零点熵严格热导数

沿用[热方向](thermal.md)与[全部前缀](major.md)的固定非负非零光滑紧支窗、原格、定标和候选输入。在每个正实宽度 $R$ 写
$$
     p_n=2\lambda_n/V,\qquad \lambda_n=y_n^{-2},\qquad
     S_q=\sum_n p_n^q,\qquad
     H_q=\frac{\log S_q}{1-q}\quad(1/2<q<\infty,\ q\ne1).
$$
$y_n$ 是 $\sigma(w)$ 的特征函数正根，按重数递增排列。概率表 $p$ 的两种端点读数记为 $H_1=-\sum p_n\log p_n$ 和 $H_\infty=-\log p_1$。本页的 $p_n$ 只表示谱概率。$\partial_b$ 沿原格短键方向 $b_j=w_j r_j/D_j$，对 $p_n$ 微分时方差单位一并改变。

## 结论

存在 $c_v,C_v>0$ 使全部充分大的正实宽度及**全部** $q\in(1/2,\infty]$ 同时满足
$$
   \boxed{\qquad c_v\le-\partial_b H_q\le C_v .\qquad}             \tag{1}
$$
每个这样的固定 $R$ 有
$$
                     \lim_{q\downarrow1/2}(-\partial_b H_q)=2 .   \tag{2}
$$
若 $\beta<3/4$ 为滑动磁幂上端，记 $q_0=3/[2(3-\beta)]<2/3$。每个固定 $q>q_0$，$H_q$ 连同 $\partial_b H_q$ 在任一取得归一磁切线的列上都有极限。这里包含 $q=1,\infty$。不对 $q\le q_0$ 断言熵的一致有界性，也不把 (2) 传给切线。

## 压强表示

令
$$
  P(x)=\log E\exp(\sqrt{2x/V}\,W)
       =\sum_n\log(1+p_n x),\qquad K(x)=-\partial_b P(x)\qquad(x>0).
$$
在固定 $R$，磁窗有有限支撑，原格有限重权后仍为自由耗尽的极限，只要改变后的每条键保持铁磁。由 Lee–Yang 及有限指数型整函数的偶乘积，有以上表示和 $\sum p_n=1$，零计数 $O_R(1+y)$ 保证全部 $q>1/2$ 时 $S_q$ 有限。前述等式允许在基点附近取正负小实热参数。由[热方向 (4)–(8)](thermal.md)，注意 $t=\sqrt{2x/V}$ 且 $\partial_b V=2V$，有
$$
       c_v\min(x,1)\,2xP'(x)\le K(x)\le
                                \min(C_v x,1)\,2xP'(x).           \tag{3}
$$
事实上 $K(x)$ 等于 $t \sum_j w_j E_{tW}\sigma_j$ 中各项分别乘
$\int a t^2(1+a t^2)^{-1}\,d\nu_j(a)$ 后之和，$\nu_j$ 的支撑有界且离零固定距离有固定正质量。因 $1/(1+x)\le P'(x)\le1$，在 $0<x\le1$ 有 $K(x)\asymp x^2$。又有
$$
                  2xP'(x)\le C_v x^{q_0}\qquad(x\ge1).            \tag{4}
$$
为证，$H=t u_R\|v\|_\infty/R^3$ 时，FKG 给 $2xP'(x)\le t u_R m(H)\int v$。若 $H$ 小，取 $s=(H m(H))^{-1/3}$，沿用[热方向 (6) 前的齐次界](thermal.md)。在 $s\le R$ 时有 $u_R m(H)\lesssim(R/s)^\beta\lesssim t^{\beta/(3-\beta)}$，$s>R$ 时 $u_R m(H)\lesssim1$。若 $H$ 不小，直接用 $u_R\lesssim R^\beta$ 及 $t\gtrsim R^{3-\beta}$。这证明 (4)。

## 阶数小于二

对 $1/2<q<2$ 且 $q\ne1$，在 $q<1$ 时取 $L(x)=\log(1+x)$、$U(x)=P(x)$，在 $q>1$ 时取 $L(x)=x-\log(1+x)$、$U(x)=x-P(x)$。由非负项积分换元，
$$
  A_q=\int_0^\infty L(x)x^{-1-q}\,dx,\qquad
  A_q S_q=\int_0^\infty U(x)x^{-1-q}\,dx,\qquad
   -\partial_b H_q=
       \frac{\int_0^\infty K(x)x^{-1-q}\,dx}{|1-q| A_q S_q}.       \tag{5}
$$
同理
$$
  H_1=\int_0^\infty \frac{P(x)-\log(1+x)}{x^2}\,dx,\qquad
              -\partial_b H_1=\int_0^\infty\frac{K(x)}{x^2}\,dx .
                                                                    \tag{6}
$$
对单个 $p\in(0,1]$，$\log(1+px)-p\log(1+x)$ 非负，除以 $x^2$ 后积分为 $-p\log p$，分部积分可验。以上积分求导先在固定 $R$ 进行。小热参数邻域中，零附近的 $P(x)=x+O_R(x^2)$ 对热参数求导后余项阶数不变。大 $x$ 时 $P$ 和热导数皆为 $O_R(1+\sqrt x)$，由磁窗与重权读数有限支撑及方差有正下盖。故支配收敛可用。

* $1/2<q\le3/4$ 时，(3) 给分子可比于 $1+\int_1^\infty P'(x)x^{-q}\,dx$。分母与 $1+\int_1^\infty P(x)x^{-1-q}\,dx$ 可比。大段积分分部给后者的积分等于 $[P(1)+\int_1^\infty P'(x)x^{-q}\,dx]/q$，所以比值双向有界。
* $3/4\le q<2$ 时，(3)、(4) 及小段 $K(x)\asymp x^2$ 给分子可比于 $(2-q)^{-1}$。由 $p_1\gtrsim1$ 和 (4) 代入 $q=3/4$ 的积分，$S_q$ 有统一正上下盖。$q\ne1$ 时 $|1-q| A_q\asymp(2-q)^{-1}$，直接将积分分为 $(0,1)$ 和 $(1,\infty)$，在无穷远处对 $q<1$ 用 $\log(1+x)\asymp 1+\log x$，对 $q>1$ 用 $x-\log(1+x)\asymp x$。$q=1$ 用 (6)。

这证明 (1) 的该段。为证 (2)，固定 $R$，$W$ 的最大值 $w_*=\sum_j w_j$ 有正概率，且热重权不改变最大值。令 $a_R=\sqrt{2/V}\,w_*$。则 $P(x)=a_R\sqrt x+O_R(1)$，$K(x)=a_R\sqrt x+O_R(1)$，后者因 $\partial_b a_R=-a_R$，其余项由最大值与下一数值之间正间隔直接微分。于是 (5) 分子和 $A_q S_q$ 均为 $a_R/(q-1/2)+O_R(1)$。因 $1-q\to1/2$， (5) 的比值趋向 $2$。

## 阶数至少二

先取充分大的有限连通自由图，用相应的 $r_j,D_j$ 计算 $b$。以下常数对一切充分大 $R$ 及依 $R$ 取足够大的自由图成立。设 $d_j=w_j r_j/V$，$\sum d_j=1$。把[全部前缀 (7)](major.md)的两个积分变量及其概率测度均按 $2/V$ 换元，仍记作 $x,a,\mu_j,\nu_j$。于是
$$
 \begin{aligned}
    \sum_n(\partial_b p_n) f(p_n)
       &=2\sum_j d_j \iint a\,\frac{f(a)-f(x)}{a-x}
                                             \,d\nu_j(a)d\mu_j(x),\\
              \sum_j d_j\mu_j&=\sum_n p_n\delta_{p_n}.             \tag{7}
 \end{aligned}
$$
取 $2\le q<\infty$。左边只需 $f(p_n)=p_n^{q-1}$，即等于 $\partial_b S_q/q$。因 $p_1$ 有严格正下盖且 $p_2/p_1\le\theta<1$，可使 $f$ 在 $[0,p_1]$ 非减、$C^1$，且
$$
       f(x)=x^{q-1}\quad(0\le x\le p_2),\qquad
       f(p_1)=p_1^{q-1},\qquad
                    \|f'\|_\infty\le C p_1^{q-1}.                 \tag{8}
$$
事实上前段的导数至多 $(q-1)\theta^{q-2}p_1^{q-2}$，已有此界。后段从前段端点斜率线性增加导数，使积分恰为所需增量。幂函数凸保证前段端点斜率不超过割线斜率，后段导数至多两倍割线斜率。

由 (7)、(8) 立即有 $\partial_b S_q/q\le C p_1^{q-1}$。再按[全部前缀 (8)](major.md)，存在统一的 $a_*,c_*>0$ 使 $\nu_j([a_*,p_2])\ge c_*$。只保留 $x=p_1$ 及上述 $a$，分差为
$$
     p_1^{q-2}\frac{1-(a/p_1)^{q-1}}{1-a/p_1}\ge p_1^{q-2}.
$$
故 $\partial_b S_q/q\ge 2 a_*c_* p_1^{q-1}$。由于 $p_1^q\le S_q\le p_1^{q-1}$，除以 $(q-1)S_q/q$ 即得 (1)。$q=\infty$ 用前缀稿 $k=1$。

## 有限图耗尽与切线传递

对每个固定的 $q\ge2$，上述有限图的熵和导数在固定 $R$ 的自由耗尽中趋于原格相应读数。若 $q$ 为整数，$S_q$ 是 $P$ 在零处的系数乘固定常数，直接传递。若为非整数，取 $m=\lfloor q\rfloor$，在 (5) 中改用
$$
  L(x)=(-1)^m\left[\log(1+x)-
                         \sum_{k=1}^m\frac{(-1)^{k-1}}k x^k\right],
  \quad
  U(x)=(-1)^m\left[P(x)-
                         \sum_{k=1}^m\frac{(-1)^{k-1}}k S_k x^k\right].
$$
$L(0)=0$，$L'(x)=x^m/(1+x)>0$，$U=\sum_n L(p_n x)$。故 $A_q S_q=\int U(x)x^{-1-q}\,dx$，求导时同步扣去前 $m$ 项的导数。固定 $R$，近零余项与导数为 $O_R(x^{m+1})$，在大段为 $O_R(x^m)$，常数对充分大的自由图一致。按有限支撑重权、$b$ 的收敛及解析传递，支配收敛即得。$q=\infty$ 在自由耗尽中用首根单纯性。由此完成无限体积的 (1)。

最后沿磁切线传递。由[热方向 (2)](thermal.md)及 $V$ 收敛，在任意有限实强度和零附近固定复圆盘内，$P$ 和 $K$ 及其零处各阶系数皆有极限。以上积分在零附近所用的 Taylor 余项估计可取统一常数。在无穷远处由 (3)、(4) 给 $K(x),P(x)=O(x^{q_0})$。于是只要 $q>q_0$，各积分及其一阶导数均可传递。$q=\infty$ 用首根附近热重权分子的整函数传递及单根公式。这个结论只给同一列的极限。不同列的熵值仍有待比较。

## 失效版本

若在 (2) 中用 $1$ 代替 $2$，便漏算了 (5) 的 $1/(1-q)$。趋于 $1$ 的读数是 $-\partial_b\log S_q$。这里的熵是逆平方零点的概率熵，和格点自旋记录的熵无直接等同关系。
