# 速度的零旋转下盖与饱和子空间

ising-max-03，Lacia。2026-12-12 UTC。沿用[多平移上盖 (1)–(5)](direction.md) 的三维题定实际切线、增广网、记号与候选上游，特别用 02 [速度 (1)–(4)](../../20261211-ising-c4-02-entropy/front/velocity.md)（d2ac209e）。再取 12 [零旋转与质心的关系](../../20261212-ising-12-scale-flow/cone/edgecost.md#一枚和两枚测试)（842707a6）和 02 [适配标架](../../20261211-ising-c4-02-entropy/front/hankel.md#适配标架中的四个复点)（eb04774f）的归一。低能测度沿用 02 [磁荷 (1)](../../20261211-ising-c4-02-entropy/front/charge.md)（f6cd24d3）。去掉真空。

## 两个亏损

同期的 06 [单平移与零旋转 (1)–(6)](../../20261211-c4-06-exterior-response/front/joint.md)（0cbeafa7）亦给出了 (1)、(2) 的第一项及 $d=1\Rightarrow y=1$，[轴端 (5)](../../20261211-c4-06-exterior-response/front/edge.md)也有 $1-y$ 的平方上盖。此处保留直接用联合强预解的推法，新增的 $y=1\Rightarrow d=1$ 及 $1-y$ 下盖用[多平移稿](direction.md)。

对每个联合谱值，置 $d=|D|\le1,\ y=4V_0\le1,\ w=4\mathbf V$，则
$$
 \boxed{\qquad
       (D\cdot n^\perp)^2\le 2(y-w\cdot n)
                                    \quad(n\in S^1).
        \qquad}                                                      \tag{1}
$$
结合前稿 (2)，有
$$
  \boxed{\quad
   \tfrac12 d^2\le y,\qquad
   \frac{16}{9\pi^2}(1-d^2)\le1-y\le(1+\sqrt2)\sqrt{1-d^2}.
         \quad}                                                      \tag{2}
$$
故 $|D|=1$ 与 $4V_0=1$ 的谱子空间相同，其上 $4\mathbf V=D$。在此之外，零平移速度恰要求 $D=0$ 作为必要条件。并未反推 $D=0$ 一定有 $V=0$。

特别，在 02 磁荷的 $L^2(dN)$ 表示中，$dN_{V_0}=\tfrac14 dN$ 当且仅当 $dN_{|D|^2}=dN$，亦可在任一给定的 Borel 子集上使用。更定量地，若 $c=dN_{|D|^2}/dN,\ a=4dN_{V_0}/dN$，则
$$
       \tfrac12 c\le a,\qquad
       \frac{16}{9\pi^2}(1-c)\le 1-a\le(1+\sqrt2)\sqrt{1-c}
                                      \qquad(dN\text{ 几乎处处}).
$$
最后一个上界由平方后的交换算子式及压缩的 Schwarz 不等式得到。尚未由磁荷确定任一等号。

## 先读横向频率

取 $n=e_x$，$H=E-p_x=2b,\ k=p_y$，纵推进记为 $K_x$，横推进为 $K_y$。在光向适配标架，保持 $H$ 的零旋转生成元 $L$ 为 $K_y\pm J$，号按空间角 $J$ 的方向选择，其作用为 $\pm 2bY$，$Y=i\partial_k$。确实在动量上选 $\dot E=\dot p_x=k,\ \dot k=E-p_x$ 的无穷小作用。此时 $H$ 不变，零旋转无内部转角项，$k$ 平移 $2b$ 倍参数。于是 $L$ 与 $H$ 强对易。由 $Q(n)=b(Y^2+\Lambda^2)$，有型不等式
$$
                 \frac{L^2}{2H}\ \le\ Q(n)\ \le\ P=Z^2 .            \tag{3}
$$
除法先按 $(L,H)$ 联合谱，$H>0$ 由去真空后的正质量。第二项用全方向的低谱包含和分层积分。此时不要求 $Q(n)$ 与 $P$ 对易。

取实 $f\in C_c^\infty(0,\infty)$，在任一给定正紧段的邻域有 $f'=1$。置 $W_s=e^{is f(Z)}$。由速度 (3)，有两份强预解极限
$$
 \left(
   \frac1s W_s^* L W_s,\frac1{s^2}W_s^* H W_s
 \right)
      \longrightarrow
       \left(\tfrac12 Z f'(Z) D_y,\ f'(Z)^2 V_{(1,n)}\right) .
                                                                    \tag{4}
$$
第一份也可直接看成 $L/s$ 加上有界自伴的 $\frac12 Z f'(Z)D_y$。具体 $J$ 与 $P$ 强对易，$W_s$ 保持 $\operatorname{Dom}K_y$ 及 $\operatorname{Dom}J$。在两域交上可用普通群差商求 $L$，例如零旋转的小群元可局部分解为两推进和转动，其参数的一阶项如上。在 Lorentz 光滑向量上求得加法式，再以它们是 $L$ 的核延伸。核性可先用沿 $L$ 方向的小光滑卷积，再在固定卷积宽度下以全群光滑向量逼近输入，卷积后的 $L$ 用窗的一阶导数控制。故 (4) 不要求 $D_y$ 保持任何无界域。

左右两对都有联合谱。由一元强预解、取乘积、紧盒上的连续函数逼近可取联合有界连续函数极限。盒外在固定向量上的两种谱尾皆紧。对任意 $\epsilon>0,\ R>0$，用联合函数
$$
         (l,h)\longmapsto
            \min\left(R,\frac{l^2}{2(\max(0,h)+\epsilon)}\right).
$$
左侧作用的二次型由 (3) 上盖为 $Z^2$，因为 $W_s$ 与 $Z$ 对易。右侧在 $f'=1$ 的紧段上，令 $R\uparrow\infty$ 后即有
$Z^2 D_y^2\le 8 Z^2(V_{(1,n)}+\epsilon)$。再令 $\epsilon\downarrow0$，穷尽所有正紧段并旋转，得到 (1)。这里先用有界连续测试，没有将 $H^{-1}$ 直接传过强预解极限。

## 点态优化

在 (1) 取 $n$ 垂直 $D$ 并平均两号，得 $d^2\le2y$。若 $d>0$，按 $n\cdot D=d t$，$0\le t<1$，将相对于 $D$ 镜像的两方向平均。由前稿 (2)，$w\cdot D/d\ge d+y-1$。所以
$$
          y\ge \tfrac12 d^2(1+t) -\frac{t(1-d)}{1-t} .
$$
当 $d=1$ 时取 $t\uparrow1$。当 $d^2\ge 2(1-d)>0$ 时取 $1-t=\sqrt{2(1-d)}/d$，有
$1-y\le d(1-d)+d\sqrt{2(1-d)}$。其余 $d$ 用 $1-y\le1$ 便得 (2)。

**核验范围。** 候选，自核了光向的二因子、共同相位的两个尺度及联合谱点的优化。对同一切线和同一 $P$ 作比较，没有得到不同切线的速度辨认或 Comparator C。
