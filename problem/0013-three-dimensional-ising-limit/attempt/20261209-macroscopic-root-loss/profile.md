# 固定比例半径与近宏观分位

沿用[原判据的精确根律](baseline.md)。本节对原模型的两点作全尾条件假设

$$
 q(r)\asymp r^{-3/2}L(r),\qquad L(r)=(\log r)^\alpha
             \exp\{b(\log r)^\gamma\},\qquad
 b>0,\quad 0<\gamma<1,\quad \alpha\in\mathbb R.                    \tag{4}
$$

两个比较常数固定，实际振幅可在其中振荡。置 $m_R=(\log R)^{1-\gamma}$，
$a(s,R)=\min\{1,(1+\log(R/s))/m_R\}$。对充分大的 $R$、每个 $x\in Q_R$、$\sqrt R\le s\le c_0R$，有

$$
 \begin{aligned}
 \nu_{x,R}(\rho_x\ge s)&\asymp a(s,R),\\
 \nu_{x,R}(N_s\ge c u_s)&\asymp a(s,R),&
 E_{\nu_{x,R}}N_s^2&\le C a(s,R)u_s^2 .
 \end{aligned}                                                       \tag{5}
$$

其中 $N_s=|C_x\cap\{s\le |z-x|_\infty<2s\}|$。所有量也可按 $F_x/V_R$ 混合。在固定 $0<\epsilon\le c_0$ 处，原磁损加权概率为 $\asymp_\epsilon 1/m_R$。在 $s=\lfloor R e^{-\lambda m_R}\rfloor$ 处，概率为 $\asymp\min(1,\lambda+1/m_R)$，只要 $s$ 在上述区间内。例如 $\gamma=1/2$ 时，固定比例处是 $1/\sqrt{\log R}$，而在 $R e^{-\sqrt{\log R}}$ 的厚壳以固定正概率有 $cu_s$ 个真站。后一半径已经有固定泡份额，旧矩估计在该处也能给正常数。式 (5) 的改进在于同一原律在份额趋零时的尖锐上下界。所有结论以 (4) 为前提。

## 一阶供应与原有界限

由 MMS 及慢变性，$u_t\asymp t^{3/2}L(t)$，$h_t\asymp t^{-3/2}L(t)$，$J_t\asymp L(t)^2$。以 $v=\log r$ 积分或按二幂壳求和，

$$
 B_R\asymp \int^{\log R}v^{2\alpha}e^{2bv^\gamma}\,dv
       \asymp J_R m_R,\qquad
 \frac{J_R+[B_{cR}-B_{Cs}]_+}{B_{CR}}\asymp a(s,R).
$$

具体地，离顶端不超过 $m_R$ 的对数距离内，各完整壳磁量均与 $J_R$ 可比。截取这一段和 $[Cs,cR]$ 的交集即得下界，两头缺少的固定数目壳用 $J_R$ 补齐。较长区间上界用全泡。由[逐锚一访 (2)](annulus.md) 得 $E_{\nu_{x,R}}N_s\ge c a(s,R)u_s$。旧截断可给 $c a/\log^2(e/a)$。原四阶 $d_R\asymp1/m_R$ 与半径判据在 $s=\epsilon R$ 给 $C_\epsilon/\sqrt{m_R}$ 的上界。以下直接对同一根证明 (5) 两侧，因而在该处收紧为 $c_\epsilon/m_R$ 至 $C_\epsilon/m_R$。对照的固定对数幂旧稿已在其自身假设下得到 $1/\log R$。[原有四阶量级 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md) · [固定对数幂原根 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/f2ad6bc3c4da78e52912d03c46b9c3ae177b2025/research/critical-3d-ising-yang-mills-transfer/work/magnetic-projection-saturation.md)

## 一壳的平衡荷

平移使 $x=0$，磁窗随之平移。写 $K_j=C_0\cap Q_{L_0 2^jR}$，$L_0$ 为固定大数。以下沿用旧稿的原谱格 Markov Green 核 $C_*$，其正平衡荷 $e_K$ 满足 $C_*e_K\le1$、$\sum e_K=\operatorname{cap}_*(K)$、$0\le e_K(y)\le C$。真实磁窗的确定性投影给

$$
 \frac{Q_C}{F_x^2}\le C\sum_{j\ge0}2^{-j/2}\operatorname{cap}_*(K_j).
                                                                    \tag{6}
$$

这里先用同尺度、站权覆盖 $Y_R$ 的光滑窗作正项上盖，分母一直是 $F_x^2$。原投影在取平方前的第 $j$ 份系数为 $(h_{2^jR}/h_R)\sqrt{1+u_{2^jR}/u_R}$，由 Potter 界，对每个 $\eta>0$ 均至多 $C_\eta 2^{-j(3/4-\eta)}$。带可和权的 Cauchy–Schwarz 给 (6)。该投影是对原 Ising 删域方差的上界。[逐报告容量投影 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md) · [慢变包络下的延拓，(7) 后的说明](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

给定非负的整簇读数 $A$。设对 $t\le |y|_\infty<2t$ 及这个环的固定倍扩大有

$$
   (E_{00}[A^2\mid y\in C_0])^{1/2}\le M_t .
$$

允许按固定倍扩大取 $M_t$ 的上确界。对足够大的二幂 $t$，任意 $K\subset C_0$ 的有限集合（可以依报告选取）满足

$$
 E_{00}\!\left[A\sum_{y\in K:\,t\le |y|_\infty<2t} e_K(y)\right]
       \le C M_t/m_t .                                               \tag{7}
$$

写清所借用的低势估计。在端距 $t$ 处，取 $n=\lfloor m_t\rfloor$，以被测站为心，从外向内取每块含 $n$ 个二幂尺度的实环。邻块和远端留有至少 $4n$ 级空档。将 $p=8$ 块合一层。每块检测本根在其中的实际 $C_*$ 势。有阈值为该块 $nJ_{\rm block}$ 的小固定倍的窄、宽两种检测。设 $S_{t,k}$ 数扩大端距环中属于 $C_0$ 且前 $k$ 个窄块全低的站。旧稿的估计是

$$
 E_{00}S_{t,k}
   =\sum_y G(0,y)^2 P^{0y,0y}(\text{前 }k\text{ 块低})
   \le C J_t n^{-k/2}.                                              \tag{8}
$$

这是端距环的**加权和**。由同簇后两同端源的换源、带钟的单源避让估计以及同一余域的磁腿比平方至多一次方得到。令层数 $H_t=\lceil D(1+\log(2+J_t)/\log n)\rceil$。由于 $nH_t=o(\log t)$，这些块全部位于 $[\sqrt t,t]$。在每 $O(n)$ 级内 $J$ 只变固定倍，故第 $i$ 层的每个块都有 $J_{\rm block}\ge c e^{-Ci}J_t$。以上成立于 (4) 的整个 $0<\gamma<1$ 范围，费用来自按站合计的 (8)。[带钟的原远磁腿与低势端距环 (4)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

若 $y$ 首次在第 $i$ 层的一块达到宽阈值，把 $e_K(y)$ 乘该处实际势再除 $c n e^{-Ci}J_t$。将和交换给该块中的同簇站 $w$，有 $\sum_y e_K(y)C_*(y,w)\le1$。因内块直径小于以前各空档，$y$ 的前层宽检测全低保证 $w$ 的前层窄检测全低。整批站位于端距 $t$ 的固定倍扩大环。各层分别合计，末层全低用 $e_K\le C$，逐报告得

$$
 \sum_{y\in K:\,t\le |y|_\infty<2t}e_K(y)
 \le \frac{C}{n J_t}\sum_{i=1}^{H_t}e^{Ci}S_{t,p(i-1)}
                 +C S_{t,pH_t}.                                     \tag{9}
$$

这是旧稿的平衡荷分配，收款站允许在 $K$ 外。现在保留同一份报告的 $A$。先在 $y\in C_0$ 条件下 Cauchy–Schwarz，再对 $y$ 以 $G(0,y)^2$ 作 Cauchy–Schwarz，(8) 和 $\sum_{y\ {\rm 在扩大环}}G(0,y)^2\lesssim J_t$ 给
$E[A S_{t,k}]\le C M_t J_t n^{-k/4}$。第 $i$ 层上盖为 $CM_t e^{Ci}n^{-1-p(i-1)/4}$，总和至多 $C M_t/n$。全低项至多 $CM_t J_t n^{-pH_t/4}$，取固定大 $D$ 也至多 $C M_t/n$。这证明 (7)。新增之处是把旧稿乘的盒内站数换成带半径限制的同根读数，并控制其给定远标后的矩。[原稿的首次达标分配，(8) 与 (9) 之间](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

## 带一个远标的两个读数

分别取 $A=\mathbf1_{\{\rho_0\ge s\}}$ 和 $A=(N_s/u_s)^2$。两者均可用

$$
 M_t=C\min\{1,(t/s)^\eta\},\qquad 0<\eta<1/2                       \tag{10}
$$

（小半径以 $1+t$ 代 $t$）。对第一个读数，$t<s/8$ 时带一标六面反射给 $P_{00}(\rho_0\ge s\mid y\in C_0)\le C q(cs)/G(0,y)$，较远处用一。开方并用 (4) 的 Potter 界即得 (10)。[同簇且触镜 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/microscopic-plane-cluster.md)

对第二个读数，展开 $E[N_s^4\mid y\in C_0]$。真空六标同簇上界是有限个磁二点 Hamilton 圈的和，除以 $G(0,y)^2$。在 $0,y$ 切成两条链。若 $t<s/8$，每条含 $k\ge1$ 个壳标的链，首尾腿均 $\lesssim h_s$，依次求其余 $k-1$ 条腿各付 $C u_s$，最后的自由站付 $Cs^3$。故该链支付 $C_k h_s u_s^k$。空链给 $G(0,y)$。相乘后至少有一条非空，得 $E[N_s^4\mid y\in C_0]\le C u_s^4 h_s/G(0,y)$，其中 $h_s/G(0,y)$ 有一致上界。

在 $t\asymp s$，整条链含 $k\ge1$ 个壳标时，各边至少有一条长 $\ge |y|_\infty/(k+1)$。枚举这条边并以上盖 $C_k G(0,y)$ 切开，两边从固定端向内各按行和支付 $C u_s$ 一次一站。$t\gg s$ 时触 $y$ 的长腿可直接切开。于是上述两个区间的条件四矩均至多 $C u_s^4$。取平方根并用 Potter 界即得 (10)。根为 $y=0$ 时用同一非空链首尾跨壳的估计，$G(0,0)=1$。这些单圈界允许形式标记在物理格点重合。[双真空多标单圈 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md)

现在将 (7) 用于 $K_j$。在 $t<\sqrt{s}$ 只用逐站 $e_K\le C$ 和 (10)，各环合计至多 $C\sum_{t<\sqrt{s}} J_t(t/s)^\eta=s^{-\eta/2+o(1)}$，有限个近站并计。其余 $t\ge\sqrt{s}$ 有 $m_t\ge c_\gamma m_R$，因为 $s\ge\sqrt R$。$t\le s$ 时 (10) 按二幂可和，$s<t\le L_0 2^jR$ 只有 $O(1+j+\log(R/s))$ 张环。代回 (6)，两个 $A$ 的加权均值均至多 $C(1+\log(R/s))/m_R$。还可分别用概率上界一和原损失根多标链的 $E_\nu N_s^2\lesssim u_s^2$，故分子可截到 $C a(s,R)$。

最后在 $N_s<c' u_s$ 上最多收取 $c'u_s\,\nu(\rho_x\ge s)$ 的一阶矩，取小 $c'$ 后，高于阈值的报告仍交出 $c a(s,R)u_s$。对这些报告用刚证明的二阶矩及 Cauchy–Schwarz，得其概率至少为 $c a(s,R)$。这完成 (5)。所有有限标记和确定性投影均可先在固定观测尺度作自由耗尽。临界六面估计使整簇几乎必然有限，(6) 的非负可和上界控制外环求和。[同一取权下的多标矩 (2)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/05f6c3228bce722ec78ecacc25047fd326e4610a/research/critical-3d-ising-yang-mills-transfer/work/incipient-root-scale-transfer.md)
