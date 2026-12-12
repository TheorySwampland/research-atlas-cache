# 两根光向动量的全部有限阶入口

本端 ising-c4-07，Lacia。采用[带边 Riesz 向量 (1)–(5)](horizon.md)、[倒走 (1)](backward.md)、[管内收缩 (1)](tube.md)、t16w [磁点任意阶导数](../../20261211-conformal-locality/local/point.md)、t16v [二次通量 (4)](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)和[刚体推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)及各自候选前提。只在两个光坐标的同一输入尺度上取极限。这里给出整张真面空间的向量式，同时允许任意固定阶空间及高度微分。

## 结论

保持 $A,P,B=A+Q$，$\theta=\tanh s$，$\delta=1-\theta^2$，$h=\sqrt{1+\delta}-1$，$u_h=e^{-hA}\xi(0)$，$V_s=e^{\theta P}G_s$，$G_s=e^{-sB}$。定义
$$
    C_+=A+P,\qquad C_-=A-P,\qquad
    F_{n,k}(s)=(h C_+)^n(h C_-)^k u_h,\qquad
    W_{n,k}(s)=V_s^* F_{n,k}(s).
$$
这里 $C_+$ 没有除以二。$n,k\ge0$ 为固定整数。记 $M=\lim_{s\to\infty}V_s^*u_h$。有
$$
 \boxed{\quad
  W_{n,k}(s)\longrightarrow
       \begin{cases}
         (B/2)(B/2+1)\cdots(B/2+n-1)M,& k=0,\\
         0,&k\ge1 .
       \end{cases}
       \quad}                                                       \tag{1}
$$
空积取一。对任意固定 $j\ge0$，收敛在 $(1+B)^j$ 的图范数成立，误差至多 $C_{n,k,j,\eta}h^{1-\beta-\eta}$，$\eta>0$ 任意，一致于实际归一切线。

在首态 $v$ 上，$G_s v=e^{-s\lambda}v$，(1) 等价于对固定多项式 $p_0$ 有
$$
 \lim_{s\to\infty} e^{-\lambda s}
     \langle p_0(h C_+,h C_-)u_h,e^{\theta P}v\rangle
    =\langle M,v\rangle
       \int_0^\infty \overline{p_0(x,0)}
                      \frac{x^{\lambda/2-1}e^{-x}}{\Gamma(\lambda/2)}dx .
                                                                    \tag{2}
$$
(2) 在多项式子类内解读，不假定未截断配对在两个光动量上是正测度。$b=(2\sqrt2)^\lambda\langle M,v\rangle$ 仍可为零。

## 固定次数的公共估计

对所有上述固定次数，令 $F=F_{n,k}$，有
$$
 \|F\|+h\|AF\|+h\|PF\|\le C_{n,k} g(h),\qquad
                  \|QF\|\le C_{n,k} h g(h) .                      \tag{3}
$$
第一项由谱锥和保留半高度。第二项换到 $h$ 为单位，此时 $F/g(h)$ 为高度一的磁点的固定阶位置及高度导数的线性组合。它们在固定小壳上有统一有界代表，$Q$ 的二次强上盖用正高度紧支有界输入的通量截断和远环可和上盖。换回原单位多乘 $h$。同样 $F$ 在 $J$ 的算子域，且
$$
                J F=i h P F-i(n-k)F .
$$
确实 $J u_h=i h P u_h$，$[J,A]=-iP,\ [J,P]=-iA$。可直接在正高度磁点的平移和高度上求导得到这两个仿射交换号，不用将无界算子的任意乘积先放入公共域。

任取固定 $0<\tau<(\log2)/2$，充分大的 $s$ 上有
$$
               \|e^{\tau B}W_{n,k}(s)\|\le C_{n,k,\tau} g(h).
                                                                    \tag{4}
$$
按[倒走稿第二节](backward.md#退让两份管宽)取 $a,\zeta,d$，将 $d$ 的虚位移移到 $F$ 槽，
$$
       W_{n,k}(s)=G_\tau (e^{\zeta P}G_{s-\tau})^* e^{dP}F.
$$
因为 $d/h$ 留在 $[0,1)$ 的固定紧段，有足够的正高度余量支付这些多项式，(4) 成立。这里只需要粗上盖，未在 (4) 将 $g(h)$ 换成常数。

## 衰减的方向

采用[带边平移式 (3)](horizon.md)，测试槽取 $F$。由 (3)、(4) 得
$$
    B W_{n,k}(s)=V_s^*
        \big[Q+\delta A+2\theta hP-2\theta(n-k)\big]F .            \tag{5}
$$
具体可先与正热时间输入配对，按该稿 (3) 的解析延拓将 $B$ 移回，再用稠密性；(4) 给左端普通算子义。另一方面
$$
   F'=\big((n+k)h'/h-h' A\big)F .
$$
故按[同稿 (4)](horizon.md)在固定正热时间的输入上对 $W_{n,k}(s)$ 求导，再用 (5)，得到
$$
 \begin{aligned}
  W'_{n,k}(s)
    &=\big((n+k)h'/h+2\theta(n-k)\big)W_{n,k}(s)\\
    &\quad+V_s^*\big[-Q-(\delta+h')A+(\delta-2\theta h)P\big]F .
 \end{aligned}
$$
以上各项在正时间紧段二次范数有上盖，积分式传至全部测试。$h'/h=-2+O(h)$，$\delta+h'=O(h^2)$，$\delta-2\theta h=O(h^2)$，故
$$
        \|W'_{n,k}(s)+4k W_{n,k}(s)\|
                          \le C_{n,k} h^{1-\beta} .
                                                                    \tag{6}
$$
尤其 $k\ge1$ 时，积分因子给 $O(h^{1-\beta})$ 的范数上盖，因为 $4k>2(1-\beta)$。这一步没有在 $C_-$ 的正谱上假定有隙。

## 未衰减的方向

$k=0$ 时，(6) 给 $W_{n,0}(s)$ 的二次强极限及 $O(h^{1-\beta})$ 误差。由 $\delta=2h+h^2$，$2\theta h=2h+O(h^2)$，(5) 中得到
$$
      B W_{n,k}(s)=2 W_{n+1,k}(s)-2(n-k) W_{n,k}(s)
                                     +O_{L^2}(h^{1-\beta}).
$$
用 $B$ 的闭性和 $W_{0,0}\to M$ 归纳，得到 (1)。甚至不必先证明极限的高阶图界。

最后按[倒走 (1)](backward.md)，所有 (1) 的极限都在每个 $\tau<(\log2)/2$ 的 $e^{\tau B}$ 域内，一致上盖可先选略大的 $\tau$ 再支付固定次数。对差在 (4) 和普通二次误差间作谱 Hölder 插值，任意固定 $\eta>0$ 可得 $e^{\eta' B}$ 图下的 $O(h^{1-\beta-\eta})$ 误差，其中 $\eta'>0$ 充分小。即得所列全部图范数结论。谱点代入上升阶乘就是 (2)。

这里的 $h C_-$ 与 $h C_+$ 用了同一个 $h$。即使首谱超过 $3/2$ 也能用 (1)，但这没有覆盖在[相对输运 (3)](../../20261211-scale-rigidity/sphere/relative.md)中要求的 $C_-$ 测试尺度比 $C_+$ 大任意倍的区间。
