# 精确指数增长排除一维奇异速度

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[纯时间磁谱带交 (1)–(6)](radial.md)、[单重积分核 (1)–(6)](single.md)及各自候选上游。物理能量 $E$ 在纯时间磁场空间 $\mathcal R$ 约化。$r$ 表谱带交得到的 $\widetilde Z$ 的变量，$\Pi_r=\mathbf1_{\{\widetilde Z\le r\}}$，$d\mu=d\|\Pi_r u\|^2,\ u(E)=(1+E)^{-1}$。沿用单重稿的 $dm=\nu_m$，这里先只在开正半轴读两份测度。

## 精确速度

$\mu,m$ 在开正半轴都局部绝对连续，且
$$
 \boxed{\qquad
                  \mu'(r)m'(r)=4
                   \quad\text{Lebesgue 几乎处处}.
        \qquad}                                                      \tag{1}
$$
$\mu'$ 指密度。因而 $\widetilde Z$ 单重、纯绝对连续，标量谱型与 $dr$ 等价。沿 $e^{is\widetilde Z}$ 共轭能量，二次项恒为 $1/4$。特别对任意 $\xi\in\mathcal R\cap\operatorname{Dom}\sqrt E$ 及实 $s$，
$$
 \boxed{\quad
   \|\sqrt E e^{is\widetilde Z}\xi\|^2+
   \|\sqrt E e^{-is\widetilde Z}\xi\|^2
           =2\|\sqrt E\xi\|^2+\tfrac12 s^2\|\xi\|^2 .
        \quad}                                                       \tag{2}
$$
这里的相位是交谱的相位，不是先在全空间作用 $e^{is\sqrt P}$ 再投到 $\mathcal R$。

## 有限速度先给一侧

$\cos(t\sqrt E)$ 保持 $\mathcal R$，又以至多 $|t|/2$ 扩大全方向 $\sqrt P$ 的谱半径。故在两个 $\widetilde Z$ 谱段相距严格大于 $|t|/2$ 时没有矩阵块。用 02 [共同速度稿的有限速度微分](../../20261211-ising-c4-02-entropy/front/velocity.md#有限速度的微分)，沿 $\widetilde Z$ 相位的共轭有二次项 $0\le \widetilde V_0\le1/4$，与 $\widetilde Z$ 对易。由单重性它是标量函数。若 $\mathfrak q$ 表 $1+E$ 的闭型，取实光滑紧支的 $\phi(r)$，由同稿链式有
$$
       \mathfrak q[\phi f]-\Re\mathfrak q(f,\phi^2 f)
                     =\int|\phi'|^2 |f|^2\widetilde V_0\,d\mu .
                                                                    \tag{3}
$$
任意正紧段内有型域函数 $f$ 在该段及邻域为一。例如按[单重稿 (4)](single.md#能量的闭型)取 $f=\mathcal J(\mathbf1_{[0,a]}/m(a))$，$a$ 足够小。因光滑乘子保型域，在该段内可令 $\phi$ 与 $r$ 相同，$\phi f$ 的分布微分对 $dm$ 绝对连续。故在开正轴 $dr\ll dm$。

取 $\phi$ 支在上述平台。用 (4) 的原函数型，$\mathfrak q(f,\phi^2 f)=0$，因两份导数分离，得到测度恒等式
$$
             \left(\frac{dr}{dm}\right)^2dm
                           =\widetilde V_0\,d\mu .
$$
由所有导数平方得到测度相等，可以分别取 $\phi=\eta\sin(jr)/j,\eta\cos(jr)/j$，相加再送 $j\to\infty$ 给任意光滑紧窗的平方。写 $\mu',m'$ 为两份测度的绝对连续部分密度。$dr\ll dm$ 保证 $m'>0$ 几乎处处。比较绝对连续部分得
$$
           \frac1{m'}=\widetilde V_0\,\mu',
                      \qquad m'\mu'\ge4.                            \tag{4}
$$
特别 $\mu'$ 也几乎处处严格正。此步尚未排除任一奇异部分。

## 负能量评价的对数增长

沿用[单重稿 (5)–(6)](single.md#全部负能量的评价)的 $A_k,B_k$，写 $N_k^*(r)=N_{1+k^2}(r)$，$k\to\infty$。已知
$$
   dA_k=B_k\,dm,\qquad dB_k=k^2 A_k\,d\mu,\qquad
   N_k^*(r)=\int_0^r A_k^2\,d\mu
         \asymp\frac{e^{4kr}}{(1+k^2)w(1+k^2)}                     \tag{5}
$$
于每个正紧段上一致。末式由[谱带交稿 (6)](radial.md#负能量点的精确数量级)，因 $\sqrt{1+k^2}=k+O(1/k)$。$A_k$ 正递增，$B_k$ 正连续递增。在开正轴有非负测度
$$
                 d\log(A_k B_k)-4k\,dr\ \ge0 .                     \tag{6}
$$
确实绝对连续部分的密度满足
$$
    \frac{B_k}{A_k}m'+k^2\frac{A_k}{B_k}\mu'
                         \ge 2k\sqrt{m'\mu'}\ge4k ,
$$
奇异部分非负即可。以下证明 (6) 在每个正紧段上的总量有与 $k$ 无关的上盖。关键是两端的多项式因子相同。

## 两端无对数损失

取 $r>0$ 使 $\mu$ 在 $r$ 处的双侧导数有限且严格正。这些点构成 Lebesgue 满测集。则
$$
 \boxed{\qquad
        A_k(r)\asymp_r \sqrt{k N_k^*(r)},\qquad
        B_k(r)\asymp_r k^{3/2}\sqrt{N_k^*(r)} .
       \qquad}                                                       \tag{7}
$$
取固定充分大的 $H$。由 (5) 在 $[r/2,2r]$ 上的同一组常数，
$$
      N_k^*(r-H/k)\le \tfrac12 N_k^*(r),
             \qquad N_k^*(r+H/k)\le C_H N_k^*(r).
$$
左、右长 $H/k$ 的小段均有 $\mu$ 质量与 $1/k$ 同阶。把 $A_k^2$ 在左段从上、在右段从下用其在 $r$ 的值估计，给 (7) 首项。这个论证也允许 $m$ 在该点暂时有跳。

下盖 $B_k(r)\ge k^2 N_k^*(r)/A_k(r)$ 由 (5) 即得。为取上盖，把 $[r/2,r]$ 从右往左拆成宽 $1/k$ 的小段。在距右端 $j/k$ 的一段，$\mu$ 质量至多 $C_r(j+1)/k$，平方积分至多 $C_r e^{-4j}N_k^*(r)$。第一项由 $r$ 处有限的导数，在离 $r$ 有正距时直接用 $\mu$ 有限。于是各段的 $\int A_k\,d\mu$ 由 Cauchy 求和至多 $C_r\sqrt{N_k^*(r)/k}$。更小端 $[0,r/2]$ 整体用 $\sqrt{N_k^*(r/2)\mu([0,r/2])}$，按 (5) 更小。故 $B_k(r)$ 有 (7) 所写上盖。

任意正紧段可严格夹在两枚上述点 $r_0<r_1$ 之间。由 (5)、(7)，
$$
    \log\frac{A_k(r_1) B_k(r_1)}{A_k(r_0) B_k(r_0)}
                  =4k(r_1-r_0)+O_{r_0,r_1}(1).
$$
这就给出 (6) 的局部一致总量上盖。单用指数型而容许两端有不同的 $k$ 幂，此处会多一份 $\log k$。

## 消去奇异测度

先由 (6) 的总量界及其绝对连续下盖，
$$
        0\le 2k\int_{r_0}^{r_1}
                       (\sqrt{m'\mu'}-2)\,dr
                     \le C_{r_0,r_1} .
$$
令 $k\to\infty$ 得 (1) 的密度乘积。接着，对每个固定 $r>0$，
$$
              \frac{k^2 A_k(r)}{B_k(r)}\longrightarrow\infty .
                                                                    \tag{8}
$$
为此任取 $0<y<x<r$，
$$
        A_k(y)^2\,\mu((y,x))\le N_k^*(x),\qquad
        A_k(r)^2\,\mu([0,r])\ge N_k^*(r).
$$
由 (5)，$A_k(y)/A_k(r)\to0$，且 $A_k(r)\to\infty$。将 $B_k(r)$ 除以 $k^2 A_k(r)$，式 (5) 中积分用支配收敛和 $\mu(\{r\})=0$，即得 (8)。因 $B_k$ 连续，$d\log B_k$ 对 $\mu$ 的密度为 $k^2 A_k/B_k$。特别在 $\mu$ 的奇异部分上，(6) 的一致总量上盖和 Fatou 迫使该部分为零。

对 $dm$ 也要处理可能的跳。若 $0<y<x<r$，
$$
    B_k(y)\le1+k^2\sqrt{\mu([0,y])N_k^*(y)},\qquad
    B_k(r)\ge k^2 A_k(x)\mu((x,r)).
$$
由刚才的 $A_k(x)$ 下盖及 (5)，$B_k(y)/B_k(r)\to0$。$B_k(0)=1$ 亦有同一极限。故
$$
     \frac{A_k(r-)}{B_k(r)}
            =\int_{[0,r)}\frac{B_k(t)}{B_k(r)}\,dm(t)
                          \longrightarrow0 .                         \tag{9}
$$
若 $dm$ 在 $r$ 有原子，则 $d\log A_k$ 在该点的质量是
$\log(1+B_k(r)\Delta m(r)/A_k(r-))$，按 (9) 发散，违反 (6) 的局部界。于是 $m$ 在开正轴连续，$d\log A_k=(B_k/A_k)\,dm$。由 (9) 及 Fatou 再排除奇异连续部分。这里不需要在原点排除 $m(0+)>0$。

最后回到 (4)，$\mu$ 纯绝对连续且等价于 $dr$，故 $\widetilde V_0=1/4$ 于整个 $\mathcal R$。由有限速度稿的二次型等式得到 (2)。

**范围。** 取等证明使用了纯时间标量子空间的交叉秩一及其负能量评价。全空间上 $P_\lambda$ 的相应交叉块不在这里的单重论证内。尚不能据此把所有方向的 $Q_n$ 当成同时可测，亦不能由 (2) 断言整场已伸缩协变。
