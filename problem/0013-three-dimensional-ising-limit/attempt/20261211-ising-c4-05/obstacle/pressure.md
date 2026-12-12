# 块平均接近均匀的支撑向量

**条件证明。** 采用[整层体积余项 (1)–(3)](deficit.md)、[最深点整片 (1)](disk.md)、[周期容量](../stationary/period.md)及[共轭 (1)](../stationary/dual.md)。设 $P\ge2$ 为周期，$f$ 是整数向上高度，$c(f)$ 表任意一套整数放大后除回三次方的周期向上容量，或在整格图样上的共同子列极限。写
$$
          E(f)=c(f)-c_0\sum_i f_i .
$$
$p$ 为支撑向量，即 $c(g)-c(f)\ge p\cdot(g-f)$ 对所有整数周期图 $g$ 成立。于是 $\sum_i p_i=c_0P^2$。假定
$$
            p_i\ge \theta>0\qquad(\text{每个位置}).
$$
将周期胞任意分组，每组的周期最大范数直径不超过 $l\ge1$，且
$$
             \sum_{i\in B}p_i\le (1+\epsilon)c_0 |B|
                          \qquad(\text{每一组 }B).                  \tag{1}
$$
则有
$$
  \boxed{\qquad
        \frac{\operatorname{osc} f}{P}
                \le C_\theta \left(\sqrt\epsilon+(l/P)^{1/3}\right).
  \qquad}                                                           \tag{2}
$$
常数与放大倍数、周期和分组无关。另有点态接近均匀时的线性估计 (8)。

## 振幅与体积余项

设 $H=\max f-\min f$，$x$ 是任一最低点。将 $x$ 在每个周期同时升高一格，支撑性给成本至少 $\theta$。只升一枚原胞的成本更高。因此[整片计数](disk.md)及[清洁锥](cone.md)给
$$
             0\le f_y-f_x\le C_\theta |y-x|,\qquad H\le C_\theta P
                                                                      \tag{3}
$$
（距离取周期最小值）。极限容量下可先对给定的一次升高用充分大的倍率，其边际至少为 $\theta/2$。

记 $g$ 为[整层稿](deficit.md)中的最小 $1$-Lipschitz 上盖。则
$$
                              E(f)\ge c_\theta H^3 .                 \tag{4}
$$
若 $\min g\ge\min f+H/2$，由 (3)，最低点附近至少 $c_\theta H^2$ 个位置有 $f\le\min f+H/4$。此时用 $\sum(g-f)$ 即可。否则 $\operatorname{osc} g\ge H/2$。取 $g$ 偏离其均值至少 $H/4$ 的一点，在其半宽 $r=\lfloor H/16\rfloor$ 的方片上平均，仍偏离均值至少 $H/8$。若 $H$ 有界，起始取单站即可。两张半宽 $s,2s$ 的同心片，其平均差至多 $C E(f)^{1/2}/\sqrt s$。这是把每个跨片差平方求和用 [半阶核](deficit.md) 上盖于 $C s^3 E(f)$ 后平均。这里 $1\le s\le P$，周期展开至多固定倍重数。末档直接与整周期平均比较。二幂求和给 $H\le C E(f)^{1/2}/\sqrt{1+H}$，得 (4)。

## 块内尖峰

令 $f^*$ 在每组选取组内最大高度，$v_i=f^*_i-f_i$。则有某个固定 $0<\alpha<1$，
$$
               E(f)\ge c_0\sum_i v_i
                               - C l^\alpha\sum_i v_i^{1-\alpha}.    \tag{5}
$$
注意首项保留整层的精确常数。按[有号扫层 (3)](../audit/variation.md)，只计位置 $i$ 的 $f_i\le t<f_i^*$ 各层。在 $t$ 层，$i$ 是最低站，距它不超过 $l$ 有一根高度 $f_i^*-t$ 的柱。从空平面向上在该站补一格的边际至多
$$
                     C \min(1,[l/(f_i^*-t)]^\alpha).
$$
确实，[最深点整片 (1)](disk.md)的左侧至少含从 $l$ 到 $(f_i^*-t)/2$ 的每档一。把该式反解得到此上盖。其它预扫正钉只使边际更低。故各层损失至少为 $c_0$ 减上述上盖，按 $t$ 求和得 (5)。若乘 $a$ 倍后在细格证明，组径至多 $2al$，层高差成为 $av_i$，同类位置共有 $a^2$ 枚，归一后仍为 (5)。子列极限也保留。

由支撑性和 (1)，
$$
 \begin{aligned}
 E(f)&\le(p-c_0\mathbf1)\cdot f\\
     &\le \epsilon c_0 P^2 H+(c_0-\theta)\sum_i v_i .
 \end{aligned}
$$
用 Young 不等式将 (5) 的误差上盖于 $\tfrac12\theta\sum v_i+C_\theta lP^2$，相减得
$$
              \sum_i v_i+E(f)\le C_\theta P^2(\epsilon H+l).         \tag{6}
$$
由 (4) 立得 (2)。这个证明只用每组平均的上盖，未要求组内每个压力接近 $c_0$。

## 点态扰动的截断

取 $t$ 为整数，$u=(f-t)_+$，$w=(t-f)_+$。次模性分别给
$$
         E(u)\le (p-c_0\mathbf1)\cdot u,\qquad
         E(-w)\le(c_0\mathbf1-p)\cdot w .                          \tag{7}
$$
例如 $c(f)-c(f\wedge t)\ge c(f\vee t)-c(t)=c(u)$，再用支撑性，另一式同理。若 $v=u$ 或 $v=w$ 的正支撑大小为 $0<k\le P^2/2$，令 $I=\sum v_i$，则相应的左端至少为 $c_\theta I^2/k^{3/2}$。分两种情形说明。

* 对 $w$，令 $z_i=\min_y(w_y+|y-i|)$，于是 $-z$ 是 $-w$ 的最小 $1$-Lipschitz 上盖。由支撑性及[内接盒的周期版 (2)](../stationary/period.md)，$\theta I\le p\cdot w\le -c(-w)\le C\sum z_i$。最后一项在细表上亦成立，因原胞零值时内接半宽为零，正值时子站的内接半宽至多 $2a d_w(i)\le2a z_i$。$z$ 的正支撑至多 $k$。每个正站周围半宽 $C\sqrt k$ 的方片里至少 $c k$ 个零站，由 $k\le P^2/2$，必要时取整个周期胞。故半阶核下盖 $c k^{-1/2}\sum z_i^2\ge c_\theta I^2/k^{3/2}$。
* 对 $u$，令 $z$ 为 $u$ 的最小 $1$-Lipschitz 上盖，$S$ 为 $u$ 的支撑。若 $\sum(z-u)\le I/2$，取 $y\in S$ 及 $j\notin S$、$|y-j|\le C\sqrt k$。每个 $y$ 选至少 $k$ 个不同的这种 $j$，可取恰好 $k$ 个。所有选中对上，$z_y-z_j$ 的和至少 $kI-kI/2$。由 Cauchy 和核权重得到所需下盖。若 $\sum(z-u)>I/2$ 且 $I\le C_* k^{3/2}$，用体积项即可。余下若 $I>C_* k^{3/2}$，记 $a=\max u\ge I/k$。由 (3)，$a\le C_\theta P$。在峰值周围 $z\ge a/2$ 的位置至少有 $c_\theta a^2$ 个，取 $C_*$ 充分大可使其中至少一半在 $S$ 外。故体积项下盖 $c_\theta a^3\ge c_\theta I^2/k^{3/2}$。

于是对任何 $2<q\le\infty$，有
$$
        \boxed{\quad
            \operatorname{osc} f
                    \le C_{\theta,q} P^{1-2/q}
                                    \|p-c_0\mathbf1\|_{\ell^q}.
        \quad}                                                       \tag{8}
$$
为证，取一枚整数中位数 $m$，令 $H_+=\max f-m>0$，$A=\|p-c_0\mathbf1\|_{\ell^q}$。取实阈值 $t_j=m+H_+(1-2^{-j})/2$，在 (7) 使用 $\lfloor t_j\rfloor$，相应支撑数记为 $k_j$。$k_j\le P^2/2$，且 $I\ge k_{j+1}(t_{j+1}-t_j)$。由上述下盖和 Hölder 得
$$
         c_\theta k_{j+1}^2 H_+^2 2^{-2j}
                         \le C k_j^{5/2-1/q} H_+ A .
$$
若 $H_+/(A P^{1-2/q})$ 充分大，令 $w_j=k_j/P^2$，便有 $w_{j+1}\le c_*2^j w_j^{1+\beta}$，$\beta=1/4-1/(2q)>0$，$c_*$ 可任意小。取 $c_*\le 2^{-2/\beta}$，归纳得 $w_j\le 2^{-j/\beta}$，与每档都含最高点矛盾。下端用 $m-H_-(1-2^{-j})/2$ 的上整，同理即得 (8)。若 $A=0$，(7) 直接给常数图。

(2) 目前只控制整周期的振幅，未证明任意单个压力块的内部形状近于平面。
