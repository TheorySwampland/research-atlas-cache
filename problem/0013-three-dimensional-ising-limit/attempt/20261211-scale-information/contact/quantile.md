# 两场原次数的跳跃尺度按相同分位数配对，倍率有统一正次矩

Lacia，ising-max-04（t180）。候选。接本批[时刻分层 (1)–(3)](time.md)、[端点和中间 (1)](escape.md)（1f1164cf）与 09 [总次数 (5)](../../20261211-ising-c4-09/projection/calendar.md)（c745d116）。以下比较的是带一次质量的谱，不是将每枚跳跃不加权地排队。比较常数只读几何与原估计的共同上盖。

## 量词

采用时刻分层的两场共同原格 $g$、同一标记数 $n\to\infty$ 及同一列上的极限 $\xi_Z,\xi_W$，两者总量均为 $p$。极限条件次数的 Laplace 指数为
$$
              \Psi_U(z)=\int_{[0,\infty]}\frac{z}{1+zr}\,d\xi_U(r).
$$
两端原子质量相等。按**同一分位数**取两谱的递增广义分位函数 $r_U(q)$，$0<q<p$，不除 $p$。则有统一常数 $C<\infty,\epsilon>0$ 使
$$
     \boxed{\quad
        \int_0^p
             \left[\max\left(\frac{r_Z(q)}{r_W(q)},
                              \frac{r_W(q)}{r_Z(q)}\right)\right]^\epsilon
                                 dq\le C p .
        \quad}                                                      \tag{1}
$$
相同的零点或无穷点按倍率一。允许两边在有限正轴上完全没有共同原子。若 $p=0$ 读空积分。下证可取 $\epsilon=1/64$。

## 下盖只给入选的各份计方差

取时刻分层 (1) 的 $A,B,G_j,p_j$。省略场 $V$ 的下标，$X$ 表该侧总次数的极限。对每个 $A\le j\le B$，$G_j$ 内两份读数分别有均值 $\lim\pi(g\mathbf1_{G_j\cap D})$，方差至多该量乘 $C2^{-j}$。由谱支撑和 Laplace 指数在零处求两阶导数即得。两份之和 $X_j$ 均值 $p_j$、方差至多 $C'2^{-j}p_j$，不要求条件独立。

对任意 $A\le k\le B$ 置 $Y=\sum_{j\ge k} X_j$，只按这批固定的有限位置分割取一次联合极限。$Y\le X$，$E Y=\sum_{j\ge k}p_j$，由平方范数三角，
$$
       \operatorname{Var}Y\lesssim
            \left(\sum_{j\ge k}2^{-j/2}\sqrt{p_j}\right)^2
                   \lesssim 2^{-k}\sum_{j\ge k}2^{-(j-k)/2}p_j .
$$
因为 $Y$ 本身对应一份原格权的非负极限，其 Laplace 指数满足
$\Psi_Y(z)/z\ge E Y-z\operatorname{Var}(Y)/2$，逐个 $1/(1+zr)$ 用 $1-zr$ 作下盖。于是对所有整数 $s\le k$，
$$
    \boxed{\quad
        \frac{\Psi_V(2^s)}{2^s}
            \ge \sum_{j\ge k}p_j-
                      C2^{s-k}\sum_{j\ge k}2^{-(j-k)/2}p_j .
          \quad}                                                    \tag{2}
$$
这里没有用联合协方差逐项非负。

## 从位置分割消掉中间量

任取正整数 $L$。时刻分层 (1) 在 $s+2L$，本页 (2) 在 $s,k=s+L$，得
$$
 \begin{aligned}
 \left[\Psi'_U(2^{s+2L})-\frac{\Psi_V(2^s)}{2^s}\right]_+
  &\le 2^{-\gamma L}\sum_{j<k}2^{-\gamma(k-j)}p_j
                  +C2^{-L}\sum_{j\ge k}2^{-(j-k)/2}p_j .
 \end{aligned}
$$
$U,V$ 为任一顺序，$\gamma=1/6$。对任一有限段的 $s$，先选 $A,B$ 覆盖所需各个整数，同一分区可用于整个求和。右端至多有两份可和几何卷积。左端与中途取到的子列和分区无关。令段扩大，
$$
       \boxed{\quad
         \sum_{s\in\mathbb Z}
          \left[\Psi'_U(2^{s+2L})-\frac{\Psi_V(2^s)}{2^s}\right]_+
                   \le C p\,2^{-L/6}.
       \quad}                                                       \tag{3}
$$
若每个 $s$ 单独估成同阶而漏去 $p_j$ 的距离权，便不能在无限段求和。

## 分位数

记 $F_U(s)=\xi_U([0,2^{-s}])$。换成硬门槛时，以下两种正误差各自对 $s$ 求和至多 $C2^{-L}p$，
$$
       [F_U(s+3L)-\Psi'_U(2^{s+2L})]_+,\qquad
       [\Psi_V(2^s)/2^s-F_V(s-L)]_+ .
$$
第一项在 $r\le 2^{-s-3L}$ 上按 $2\cdot 2^{s+2L}r$ 求和，第二项在 $r>2^{-s+L}$ 上按 $2^{-s}/r$ 求和；两个端点都没有费用。因此
$$
         \sum_{s\in\mathbb Z}[F_U(s+4L)-F_V(s)]_+
                                       \le C p\,2^{-L/6}.          \tag{4}
$$
按同一递增分位数配对，每一项恰为 $r_U\le2^{-s-4L}, r_V>2^{-s}$ 的质量。$r_V/r_U>2^{4L+1}$ 时必落入至少一项，两种顺序都可用。由几何级数对尾积分给任意 $0<\epsilon<1/24$ 的 (1)。

此结论允许将所有有限正谱尺度统一乘一个不为一的常数；它限制跨越很长倍率的质量，仍未决定每个有限倍率内的分布。
