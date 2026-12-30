# 质量移动时最重的一条弧不动

ising-max-10，Lacia。用[外球预测 (1)–(5)](gamma.md)（c23d6f02）、[短弧 (2)](arc.md)（d4e80b3c）、t13y [两球磁相关 (1)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/radius.md)（research-task Git blob a5bf11cabb6442051d9fd015fea4d9a15af6d06f）及所列候选前提。仍取题定任意实际磁切线 $X$，$n=1+j,\ h=h_X$。不再限制外球距离。

## 输出

令 $Y$ 为面积测度下二次单位的 $j$ 阶球谐，$X_{R,Y}$ 是其半径 $R$ 的磁读数，$\mathcal P$ 为条件到单位开球。有
$$
  \boxed{\quad
    \|\mathcal P X_{R,Y}\|_2\le
              C\frac{R^{-j-1}}{\sqrt n}\, h(T),
     \qquad T=\frac n{\sqrt{R^2+n(R^2-1)}},\qquad R\ge1 .
       \quad}                                                       \tag{1}
$$
常数对 $X,j,R$ 共同。对应外球稿 (4)，任一等距等变奇副本的质量列还满足
$$
  \boxed{\quad
        \int_0^\infty |B_j(m)|^2 W_j(m)\frac{d\rho_X(m)}{\sqrt{1+m/n}}
                                     \le C\sqrt n .
       \quad}                                                       \tag{2}
$$
这里的 $W_j$ 是率一形状 $2j+1/2$ 的 Gamma 权，非短弧稿中的平移操作。

## 逐质量看同一矩形

只需大 $j$。外球稿在时间一的单磁列平方用
$$
       x=(E+p_1)/2,\qquad k=p_2,\qquad
       E=x+\frac{k^2+m^2}{4x},\quad
       p_1=x-\frac{k^2+m^2}{4x}.
$$
给定 $m$ 后，这个平方的 $(x,k)$ 正权在 $x$ 上的边际正比于
$$
       f(x)=x^{2a}\exp[-2x-m^2/(2x)],\qquad a=j-1/4 ,
$$
条件 $k$ 是方差 $x$ 的中心高斯。取
$$
         x_0=(a+\sqrt{a^2+m^2})/2\asymp n+m.
$$
对所有质量都有 $x_0-m^2/(4x_0)=a$。写 $u=x/x_0$，则
$$
       \log(f(x)/f(x_0))=
          2a(\log u-u+1)-\frac{m^2}{2x_0}\frac{(u-1)^2}{u}.
$$
两个系数和是 $2x_0$。右端至多 $-c x_0 (u-1)^2/(1+u)$，在 $|u-1|\le 1/2$ 又至少 $-C x_0 (u-1)^2$。故 $\int f\le C\sqrt{x_0} f(x_0)$。取小固定 $b>0$，
$$
              |x-x_0|\le b\sqrt n,\qquad |k|\le b\sqrt{x_0}
$$
至少占本质量的 $c_b\sqrt{n/x_0}$。在这里 $|p_1-n|\le Cb\sqrt n+O(1)$，因 $m^2/(4x_0^2)\le1$，又有 $E\gtrsim n$。因而同一个短弧卷积和时间差的乘子绝对值保持固定正下盖。按短弧 (2) 及条件期望收缩，加这两项操作后的谱平方至多 $C/\sqrt n$。按外球稿 (3) 后的平方积分式，未加操作的每质量权是可比 $n^{-1}$ 的系数乘 $W_j(m)$。这就给出 (2)。小阶用未加操作的平方积分。

## 外球上盖

当 $R^2-1\ge 1/n$，$l=\sqrt{n/(R^2-1)}\le n$，$l\asymp T$。由外球稿 (5)，
$$
        \int \frac{V_j(Rm)^2}{W_j(m)}
                      \sqrt{1+m/n}\,d\rho_X(m)\le C h(l)^2 .
$$
事实上多出的代价合并后为 $1+m/n$，而 $m\ge l$ 时原指数至少为 $c m/l$。用质量累计界和滑动幂分段即可。将 (2) 和此式代入外球稿 (3) 的 Cauchy，再除以球谐轴值，得 (1)。若 $R^2-1<1/n$，$R^j$ 有界，$T\asymp n$，用两球磁相关稿同半径的二次范数和条件期望收缩即得。
