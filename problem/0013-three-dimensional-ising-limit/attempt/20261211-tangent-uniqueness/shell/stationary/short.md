# 二次权首态平移平均的统一短时间损失

采用[正磁窗比较 (1)](probe.md)、主端的[首态互测 (3)](../ground/tail.md)、[标记传播 (1)][prop]、[成对跳率 (2)][rate]、[标记乘法 (3)][axis]及其候选输入。只在最后的强收敛推论使用[跨切线局部性](../ground/compact.md)。本页不要求归一首态在刚体转动下是标量波。

## 结论

$P_t=e^{-tA}$ 是真实面物理半群，$D$ 是真实梯度，$v_{r,x}$ 是半径 $0<r\le1$、中心 $x$ 的递增单位首态。$f\ge0$ 为有界紧支确定性面权，积分严格为正。写
$$
     W_r(f)=\int f(x)v_{r,x}\,d^2x,\qquad
     w_r(f)=W_r(f)/\|W_r(f)\|_2 .
$$
有一致于实际切线和 $0<r\le1$ 的常数 $C_f<\infty,\ \eta>0$，使
$$
 \boxed{\qquad
       \|(1-P_t)w_r(f)\|_2^2
          \le\langle w_r(f),(1-P_t)w_r(f)\rangle
          \le C_f t^\eta,\qquad 0<t\le1 .
       \qquad}                                                      \tag{1}
$$
特别在变化切线和 $r\downarrow0$ 时，若一份弱极限只读固定有界方片的面迹，则沿该弱收敛列已有强收敛。对有号 $f$ 也有以下证明给出的未归一短时间损失上盖，以单位尺度磁窗响应的平方为单位。

## 先控制两组相距正的读数

记 $S_t=e^{-tK}$ 为标记半群，$\mathfrak h(b)=\|\sqrt K b\|^2$，$D P_t=S_t D$，$\|D^*b\|\le\mathfrak h(b)^{1/2}$。以 $W$ 表支在闭面集 $E$ 中的有限正测度对 $v_{r,x}$ 所作的平均。称支在 $E$ 只指**中心**的位置，不是说 $W$ 只读 $E$。由[互测 (3)](../ground/tail.md)，
$$
       \|\operatorname{dist}(y,E)D_yW\|_2
                        \le C\sqrt r\,\|W\|_2,\qquad
                  \|D W\|_2\le C r^{-1/2}\|W\|_2 .                 \tag{2}
$$
梯度的范数在标记测度中取。两式只用每份首态的本征方程以另一份为测试及梯度非负，故任意紧支正测度均可。

若 $0<s\le d$，则对某个固定 $0<\gamma<1/2$，
$$
 \boxed{\quad
  \|\mathbf1_{\operatorname{dist}(y,E)\ge d}D P_s W\|_2
       \le C\big[\sqrt r/d+s^{-1/2}(s/d)^\gamma\big]\|W\|_2 .
       \quad}                                                       \tag{3}
$$
取第一侧区域内任意二次单位标记 $g$，置 $b=S_s g$。选 $0\le\chi\le1$，在 $E$ 的 $d/4$ 邻域为一，$d/2$ 邻域外为零，斜率至多 $C/d$。由[传播 (1)][prop]，
$$
                 \|\chi b\|_2\le C (s/d)^{2p-2}.
$$
这里 $p>1$ 是严格壁臂幂。确实用宽度 $s$ 方格，两端截在距离至少 $d/2$ 的区域时，跨格算子的范数核由 $C(1+|i-j|)^{-2p}$ 上盖，求行列和及 Schur 即得，$s\asymp d$ 时直接用收缩。谱界另给 $\|K b\|\le C/s$、$\mathfrak h(b)\le C/s$。由[标记乘法 (3) 的展开][axis]和[成对跳率 (2)][rate]，取 $0<\zeta<\min(1,2p-2)$，
$$
 \begin{aligned}
     \mathfrak h(\chi b)
       &\le |\langle K b,\chi^2 b\rangle|
          + C\big[d^{-\zeta}\mathfrak h(b)^{1-\zeta}
                                 \|b\|^{2\zeta}+d^{-1}\|b\|^2\big]\\
       &\le C s^{-1}(s/d)^\zeta .
 \end{aligned}
$$
再用
$$
 \langle g,D P_s W\rangle
       =\langle D^*(\chi b), W\rangle
                        +\langle (1-\chi)b,D W\rangle
$$
及 (2)，得 (3)，可取 $\gamma=\zeta/2$。若用复内积则按第一槽共轭。此处直接对 $D W$ 使用传播会引入 $r^{-1/2}$，把靠近 $E$ 的部分转给散度避免了这项损失。

令 $W_1,W_2$ 的中心集相隔至少 $d$。对 $0<t\le d/2$，将
$$
    \langle W_1,(1-P_t)W_2\rangle
             =\int_0^t\langle D P_{s/2}W_1,D P_{s/2}W_2\rangle ds
$$
按距第一组中心是否超过 $d/2$ 分开。一端用 (3)，另一端用 $\|D P_{s/2}\|\le C s^{-1/2}$。于是
$$
 \boxed{\quad
  0\le \langle W_1,(1-P_t)W_2\rangle
        \le C\big[\sqrt{rt}/d+(t/d)^\gamma\big]\|W_1\|_2\|W_2\|_2 .
          \quad}                                                     \tag{4}
$$
左侧因正时间预测的梯度非负。另有 $\langle W_1,P_t W_2\rangle\ge0$，由递增性及 FKG，$t=0$ 也成立。

## 方片二次范数

记 $a(d)=\langle v_{r,0},h_d\rangle$，$h_d$ 为[正磁窗稿](probe.md)中的预测。令
$$
      F_d=\left\|\int_{[0,d]^2} v_{r,x}\,d^2x\right\|_2^2 .
$$
对 $r\le d\le1$，
$$
                  \boxed{\quad F_d\le C d^4 a(d)^2 .\quad}           \tag{5}
$$
为证，取整数 $k\ge4$，把该方片分成 $k^2$ 枚等方片，以 $W_i$ 为各自不带权的积分，$W=\sum_i W_i$。近对为方片闭包相交的有序对，包括自身，其余各对距离至少 $d/k$。取 $0<\delta<1/(2k)$。由[正磁窗稿 (1)](probe.md)及相近尺度的清洁 Harnack 比较，
$$
    \langle W,P_{\delta d} W\rangle
       \le d^4\|P_{\delta d/2} v_{r,0}\|_2^2
                         \le C_\delta d^4 a(d)^2 .
$$
第一式用平移不变性和三角不等式。在剩余的 $\langle W,(1-P_{\delta d})W\rangle$ 中，近对每对至多 $F_{d/k}$，总数至多 $9k^2$。远对用 (4) 及 $r\le d$。因每对内积非负，
$$
        \left(\sum_i\|W_i\|_2\right)^2
              \le k^2\sum_i \|W_i\|_2^2\le k^2 F_d .
$$
于是
$$
          F_d\le C_\delta d^4 a(d)^2+
                  9 k^2 F_{d/k}+C_k\delta^\gamma F_d .
$$
先取 $k$ 充分大使 $18 k^{-(2-2\beta)}<1/2$，其中 $\beta<3/4$ 是[滑动幂][upper]的上端。再取 $\delta$ 充分小吸收末项，即
$$
                       F_d\le C d^4 a(d)^2+18 k^2 F_{d/k}.           \tag{6}
$$
常数 $C$ 可随固定的 $k,\delta$ 变化。

迭代至 $d_j=d k^{-j}<r$ 为止。对 $d_j\ge r$，由[正磁窗稿 (1)](probe.md)及滑动幂，直接比较到起始尺度，
$$
             a(d_j)\le C \frac{g(d_j)}{g(d)} a(d)
                           \le C k^{j\beta}a(d).
$$
常数只付一次。末项 $d_j<r$ 时，$F_{d_j}\le d_j^4$，且 $a(d)\ge c (r/d)^\beta$，故同样有 $F_{d_j}\le C d_j^4 k^{2j\beta}a(d)^2$。据此以公比 $18 k^{-(2-2\beta)}$ 求和得 (5)。

## 各带宽一起处理

固定上述 $f$ 的支撑和上确界。对 $0<r\le1$ 有
$$
                  c_f a(1)^2\le \|W_r(f)\|_2^2
                                                \le C_f a(1)^2 .    \tag{7}
$$
上盖将支撑盖以固定有限个单位方片，用 (5) 和平移两点非负。下盖与 $h_1$ 配对，因对支撑内每个 $x$，$\langle v_{r,x},h_1\rangle\ge c_f' a(1)$。只需把正高度磁窗水平移动有界距离，按[清洁中转 (2)][relay]固定步数比较。这里 $c_f$ 可依赖 $\int f$。

令 $0<d\le1$，$t\le d/2$。若 $r\ge d$，(2) 给损失至多 $C(t/d)\|W_r(f)\|_2^2$。若 $r<d$，将支撑分成 $O_f(d^{-2})$ 个边长 $d$ 的方片。各组积分为 $W_i$。相邻方片与同一方片的损失之和由 (5) 及[正磁窗稿 (1)](probe.md)的相对上盖控制为
$$
           C_f d^{-2} F_d\le C_f d^{2-2\beta} a(1)^2 .
$$
其余方片相距至少 $d$，由 (4)、$r<d$ 和 (7)，总损失至多 $C_f d^{-2}(t/d)^\gamma a(1)^2$。故对 $r<d$，
$$
       \langle w_r(f),(1-P_t)w_r(f)\rangle
          \le C_f\big[d^{2-2\beta}+d^{-2}(t/d)^\gamma\big].          \tag{8}
$$
取 $d=t^{\gamma/(4+\gamma)}$，充分小 $t$ 时满足 $t\le d/2$，得 (1)。有号窗按正负部分使用未归一上盖和 $(1-P_t)^{1/2}$ 的三角不等式。只要窗支撑与上确界有共同上盖，未归一上盖也有共同常数。

最后由 (2)，按 $w_r(f)$ 归一后，支撑外按距中心集平方所计的能量至多 $C r$。若变化切线上一列此种平均弱趋于只读固定有界方片的变量，由 (1) 和[跨切线局部性](../ground/compact.md)即强收敛。此处尚需单独取得弱极限的支撑。

[prop]: ../../harnack/rotation/propagation.md
[rate]: ../../harnack/rotation/rate.md
[axis]: ../../harnack/rotation/axis.md
[upper]: ../../rigidity/upper.md
[relay]: ../../../20261211-ising-c4-05/relay.md
