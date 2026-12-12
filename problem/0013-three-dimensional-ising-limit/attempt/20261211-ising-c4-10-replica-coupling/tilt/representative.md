# 每张可比表的立方根测度代表同一份饱和荷

ising-10 内部 tilt，Lacia。采用[换表测度 (1)–(8)](second.md)、[零集容量 (1)–(7)](capacity.md)、[外梯度零点 (1)](shield.md)、09 端[饱和删除 (4)](../../20261211-ising-c4-09/diffuse/delete.md)、[无空环分离 (1)](../../20261211-ising-c4-09/entropy/factor.md)、[分胞 (7)](../../20261211-ising-c4-09/entropy/trace.md)、[无缝窗口 (2)](../../20261211-ising-c4-09/cosine/ledger.md)及 01 端[立方根费用 (1)](../../20261211-c4-01-dilation-order/gauge/budget.md)的候选输入。下文不把另一张表的立方根预设为绝对连续，也没有证明这种绝对连续性。

## 结论

$\mu$ 为[外梯度稿](shield.md#结论)的非零极限控制。$V,W$ 是两张实际磁切线的任意固定正倍数，各自的二点在全尺度上与 $X$ 双向常数可比，特别允许 $X,Y$。$B_r(i)$ 取最大范数开球，$r_j=2^{-j}$，$g_j^2=K_X(r_j)$。写
$$
 \begin{aligned}
    x_W(U)&=Q_W(\infty\mu|_U),\qquad x(U)=x_X(U),\\
    B_j^W(i)&=\lim_{s\to\infty} b_W(s\mu|_{B_{r_j}(i)^c};i),\\
    \lambda_W&=\lim_{s\to\infty}s b_W(s\mu;\cdot)^{1/3}\mu
                              \qquad\text{弱收敛}.
 \end{aligned}
$$
$B_j^W(i)>0$ 对每个固定 $j$ 成立。$\lambda_X=Z\mu$，$Z>0$ 在 $\mu$ 几乎处处成立。则 $\lambda_W$ 有限三点能量，且对**每个开集** $U$，
$$
 \boxed{\qquad
          Q_V(\infty\lambda_W|_U)=Q_V(\infty\mu|_U),\qquad
       \lim_{s\to\infty}s b_V(s\lambda_W;\cdot)^{1/3}\lambda_W
                       =\lambda_V\quad\text{弱收敛}.
 \qquad}                                                           \tag{1}
$$
特别地，$V=W$ 时这项立方根操作第二次就不改变测度。把 $\mu$ 换为 $\lambda_W$ 也不改变[零集容量 (1)](capacity.md#结论)中的发散点集 $E_0$。

另有完整层号上的逐点检验。令 $d_{V,W}=d(\lambda_V)_{\rm ac}/d\lambda_W$，绝对连续部分相对于 $\lambda_W$ 取。对 $\lambda_W$ 几乎每个 $i$，
$$
 \boxed{\quad
      c\,d_{V,W}(i)\ \le\
       \liminf_{j\to\infty}\left(\frac{B_j^V(i)}{B_j^W(i)}\right)^{1/3}
          \le
       \limsup_{j\to\infty}\left(\frac{B_j^V(i)}{B_j^W(i)}\right)^{1/3}
                         \ \le\ C\,d_{V,W}(i).
 \quad}                                                            \tag{2}
$$
$c,C$ 在此只表正比较常数。因而 $\lambda_V\perp\lambda_W$ 当且仅当上式中外梯度比在 $\lambda_W$ 几乎处处趋零。$W=X$ 时由 $\lambda_X\sim\mu$，这是在原控制上逐点的检验。该结论与[换表稿 (7)](second.md#绝对连续部分的检验)的取样精确系数互补。

## 外梯度与累积荷

在含支撑的固定紧邻域内讨论各中心 $i$，记
$$
                q_j(i)=g_j x(B_{r_j}(i)),\qquad
              e_j=\sup_{m\ge j,\,i}q_m(i)\longrightarrow0 .
$$
$x_W(U)\asymp x(U)$ 由[容量比较 (1)](../../20261211-scale-rigidity/capacity/continuum.md)及有限剂量传递。固定大 $j$，对任意 $l\ge j$，有
$$
 \begin{aligned}
     B_l^W(i)&\le C B_j^W(i)
                \exp\left[-c\sum_{m=j}^{l-1} q_m(i)^2\right],\\
     B_l^W(i)&\ge (1-o_j(1)) B_j^W(i)
                \exp\left[-C\sum_{m=j}^{l-1} q_m(i)^2\right].
 \end{aligned}                                                     \tag{3}
$$
其中 $o_j(1)$ 对 $l,i$ 一致。确实在 $s\mu|_{B_{r_l}(i)^c}$ 上，以半径 $r_j$ 将表分为内外两段，按[无空环分离 (1)](../../20261211-ising-c4-09/entropy/factor.md#结论)以乘法误差 $1+o_j(1)$ 分解梯度。内段的梯度负对数由[窗口 (2)](../../20261211-ising-c4-09/cosine/ledger.md#窗口公式)与各环归一荷平方和双向常数可比。按[累积荷判别](capacity.md#累积胞荷的判别)中的滑动幂卷积，各环的和上盖为 $C\sum_{m=j}^{l-1}q_m^2$，反向还须在右端另加 $C q_l^2$。这最后一项有共同上盖。对每段先取固定有限剂量与层数，再令剂量饱和。由[换表稿 (3) 前](second.md#为什么换表后仍能作此传递)的整表上盖，上述相对误差与剂量无关。空球壁若带质量可由稍小开球和稍大开球夹住，或分别磨光每枚固定环的限制，允许端部多两枚环。按夹逼写 (3) 时端部的固定枚额外环费用 $O(e_{j-2}^2)$ 一并放入 $o_j(1)$ 即可。

特别地，对任何固定 $A>1$、$|z-i|\le A r_j$ 及 $r_j/A\le t\le A r_j$，
$$
        \lim_{s\to\infty} b_W(s\mu|_{B_t(z)^c};z)
                          =(1+o_{A,j}(1)) B_j^W(i).                 \tag{4}
$$
先按 (3) 把同一中心的半径放大到 $M r_j$，$M\gg A$ 固定，GHS 与 (3) 第二行使相对变化趋零。在所得空球中用[空球位置 (4)](../../20261211-ising-c4-09/entropy/trace.md#固定空球内的读数)，移点仅有 $C(A/M)^\gamma$ 的相对误差。以 $i$ 为心改用半径 $(M\pm A)r_j$ 的两个球夹住剩余外场。先送 $j$，再送 $M$ 得 (4)。

## 用大球的删除费用控制小球

下文 $B_r$ 不写中心时即以 $i$ 为心，$r=r_j$。取[换表稿 (3)](second.md#为什么换表后仍能作此传递)中的充分大幂 $a>2$，$Z_a^W$ 是对所有层、所有胞的 $(g_l^W Q_W)^a Q_W$ 之和，可用平移平均。对任意 $U\subset B_r$ 及 $s>0$，
$$
        Z_a^W(s\mu|_U)\le C x(B_{4r}),\qquad
  \left|\int_U s b_W(s\mu|_U;u)^{1/3}\,d\mu(u)-Q_W(s\mu|_U)\right|
                               \le o_j(1)x(B_{4r}).                \tag{5}
$$
对 $l\ge j$ 的收费胞，只要碰到 $U$ 就含在 $B_{4r}$ 中。把 $B_{4r}$ 内场全删，这些胞的全部饱和收费都被撤下。因为
$u^a\le C u^2\eta(u)$ 在容量范围内成立，且 $W$ 与 $X$ 荷及二点可比，这笔节省上盖了所需各细胞费用之和的固定倍。该节省至多 $C\mu(B_{4r})$，由[饱和删除 (1)](../../20261211-ising-c4-09/diffuse/delete.md#任意删除)中 $G$ 的差舍去 $P$ 的非负节省，再沿正方向积分 $DL$ 的上盖。又 $\mu(B_{4r})\le C x(B_{4r})$ 由 $Y$ 活跃下盖及容量。更粗各层用 $Q_W(s\mu|_U)\le C x(B_r)$、一层只碰常数枚胞及滑动幂求和。得首式。

$s\mu|_U$ 的所有半径归一荷有一致趋零的上盖，半径大于 $r$ 时直接用本球饱和荷。按 01 端[立方根费用 (1)](../../20261211-c4-01-dilation-order/gauge/budget.md#结论)即得次式。传递可在每个固定 $s$ 将 $s\mu|_U$ 共同磨光。固定有限层对几乎每个平移传递，细层的 $Z_a$ 可用有限剂量的三点能量尾及容量上盖，粗层用紧支与质量。磨光列在趋零半径上的归一荷上极限为零，由 $s$ 固定和 $g(t)\mu(B_t)\le C e_{j(t)-1}$ 的共同上盖。具体地，半径大于磨光宽度用两倍球质量，半径更小时再乘两半径比的三次方。正紧半径用稍大的球和固定剂量传递，所以上游的一致弱荷上盖可以保持到固定倍。积分左项用[点标 (3)](../../20261211-ising-c4-09/entropy/trace.md#有限剂量的代表)。这些磨光步骤在取 $s$ 的极限前完成，(5) 的最终误差不依赖 $s$。

## 立方根测度的局部大小

在所有充分小的二幂半径上有
$$
 \boxed{\quad
  x_W(B_{r/4})-\epsilon_j x(B_{4r})
     \le \frac{\lambda_W(B_r)}{B_j^W(i)^{1/3}}
     \le x_W(B_r)+\epsilon_j x(B_{4r}),\qquad \epsilon_j\to0 .
 \quad}                                                            \tag{6}
$$
这里允许中心任意，误差采用较大球的荷。记 $\lambda_s=s b_W(s\mu)^{1/3}\mu$。对上界在全表撤下 $B_{Mr}\setminus B_r$，按[分离相对传递 (1)](../../20261211-ising-c4-09/cosine/relative.md)在 $B_r$ 上得到
$$
    \lambda_s(B_r)
       \le (1+C M^{-\gamma})
                b_W(s\mu|_{B_{Mr}^c};i)^{1/3}
                   \int_{B_r}s b_W(s\mu|_{B_r};u)^{1/3}\,d\mu(u).
$$
固定半径的限制亦可分别磨光，分离留有余量。用 (5)，送 $s\to\infty$ 时开球质量取下极限，再用 (4)。令 $j$ 充分大后再送 $M$ 得上界。

对下界，固定 $M$ 大，用宽 $r$ 的半开胞 $C$，中心 $z$ 在 $B_{r/8}(i)$ 内均匀选。则 $B_{r/4}(i)\subset C\subset\overline B_{5r/8}(i)$。按[分胞 (7)](../../20261211-ising-c4-09/entropy/trace.md#分胞公式)并用 $|1-u^{1/3}|\le |1-u|$（$u\ge0$），对几乎每个 $z$ 有
$$
    b_W(s\mu|_{B_{Mr}(z)^c};z)^{1/3}
       \int_C s b_W(s\mu|_C;u)^{1/3}\,d\mu(u)
      \le (1+C M^{-\gamma})\lambda_s(C)
                      +\omega_M(j)\int_C w_C\,d\lambda_s ,
$$
$w_C=(r/\operatorname{dist}(\cdot,C^c))^{1/8}$，$\omega_M(j)\to0$ 对固定 $M$。按 $z$ 平均，右边至多 $(1+C M^{-\gamma}+C\omega_M(j))\lambda_s(\overline B_{5r/8})$。左边用 (5) 下盖胞内积分为 $Q_W(s\mu|_{B_{r/4}})-o_j(1)x(B_{4r})$。现在送 $s\to\infty$，右边闭球取上极限，左边外球用有界收敛及 (4)。送 $j$ 再送 $M$，得到 (6)。这里同一 $M$ 下的全部常数与中心无关，故可合成 $\epsilon_j$ 一致趋零。

## 局部三点能量与反向吸收

由 (3)、(6) 有
$$
       \sum_{l\ge j}g_l^2\lambda_W(B_{r_l}(i))^2
                        \le C B_j^W(i)^{2/3}.                      \tag{7}
$$
确实每一层由 $C(B_l^W(i))^{2/3}q_{l-2}(i)^2$ 上盖，先取出 $B_j^W(i)^{2/3}$，其余是指数望远镜，因为 $q_l$ 有界。前两层单列即够。由 (4)，(7) 也控制 $B_r(i)$ 内任一点同起始层的尾，常数只变固定倍。粗层用 $\lambda_W(B_r)\le C B_j^W(i)^{1/3}/g_j$ 支付。故 $\lambda_W$ 有限三点能量，并有
$$
         \mathcal E_X(\lambda_W|_{B_r})
                    \le C B_j^W(i)^{2/3}\lambda_W(B_r).
$$
由[三点容量 (1)](../../20261211-scale-rigidity/capacity/continuum.md)在该球上试用 $c B_j^W(i)^{-1/3}\lambda_W|_{B_r}$。有限能量的试验先取足够小的固定 $c$ 留严格余量，再磨光并传递，得到
$$
       Q_X(\infty\lambda_W|_{B_r})
             \ge c\,B_j^W(i)^{-1/3}\lambda_W(B_r).
$$
另一方面 $\lambda_W(E_0^c)=0$，由[外梯度 (1)](shield.md#结论)。故[零集容量 (2)](capacity.md#结论)给各开球上 $Q_X(\infty\lambda_W|_{B_r})\le x(B_r)$。记 $q_j^\lambda=g_j Q_X(\infty\lambda_W|_{B_{r_j}})$，结合 (6) 得
$$
         q_j^\lambda\le q_j,\qquad
            q_{j+2}\le C q_j^\lambda+o_j(1)q_{j-2}.                \tag{8}
$$
从充分大的固定层起平方相加，后一项吸收入左端，仅多出有限起始层。因此两份累积平方和同敛散。$\mu$ 集中在 $E_0$ 上，故[零集容量的停胞证明](capacity.md#零点上的任意有限能量测度均被吸收)现在也可用 $\lambda_W$ 覆盖 $\mu$。该方向只用三点能量有限和 $q_j^\lambda$ 平方和发散，不用 $\lambda_W$ 自己是极限控制。对每个开集可只取内部停胞，故 (1) 首式成立。

## 再作立方根操作

用 $\rho=\lambda_W$。由 (1) 首式，对几乎每个平移，$\rho$ 与 $\mu$ 在任一固定胞和相应的外球中有相同的饱和荷。对外球的 $b_V$ 也相同，因为上段的双向覆盖对固定正剂量在任一开集内部的限制成立，空球位置可由[点标 (4)](../../20261211-ising-c4-09/entropy/trace.md#固定空球内的读数)传递。对每份固定剂量 $s\rho$，分层独算荷和、细球一致弱及 $Z_a^V$ 的统一上盖均从饱和荷继承，参考[换表 (3)](second.md#为什么换表后仍能作此传递)。例如平移平均时逐个固定胞用 (1) 的开胞形式，负层仍用共同支撑。于是[换表稿 (2) 的证明](second.md#为什么换表后仍能作此传递)可在 $\rho$ 上重作。

说明其中分胞 (7) 的有界体源实现。对 $n\rho$ 作充分细的磨光，称为 $H_n$，取 $t_n=1/n$。因 $g_j\sup_i\rho(B_{r_j}(i))\to0$，可先选 $J_n$，使 $j\ge J_n-2$ 时 $g_j \sup_i n\rho(B_{r_j}(i))\le1/n$，并使 $n|\rho|\le(1+J_n)^p$，$p>0$ 取原有多项式指数。该尾在任意更小宽度的磨光后仍成立到固定倍，且总荷和至多总质量。较粗的有限层先选 $\rho$ 零墙的一套格，用弱收敛和三点能量传递保持每层总荷和的上盖及单胞的弱荷上盖到固定倍加 $1/n$。球上盖用同层有限邻胞覆盖。$Z_a^V$ 的总额可在固定 $n$ 按 (5) 的磨光论证传递到误差 $1/n$，三点尾紧对 $t_nH_n$ 成立。故有满足[强场条件 (5)](../../20261211-ising-c4-09/entropy/trace.md#强场条件)的实现列，并有 01 端预算的统一上盖。原证明中只在每个固定 $s$ 先取 $n\to\infty$，再送 $s$。由此任一弱聚点的分胞逼近均取同样的饱和荷和外球梯度，等于 $\lambda_V$。这就证明 (1) 次式。

## 全层的逐点比值

固定常数 $A$ 足够大。在 $x(B_{r_j})>0$ 时称满足 $x(B_{16r_j})\le A x(B_{r_j})$ 的层为可用层。由 (6)，在充分大的可用层对两张表 $U=V,W$ 都有
$$
          \lambda_U(B_{4r_j})\asymp B_j^U(i)^{1/3}x(B_{r_j}).
$$
常数可依固定 $A$。在 $\lambda_W$ 几乎每一点，$i\in E_0$ 且 $\sum_j q_j(i)^2=\infty$，所以有无穷多个可用层。否则对所有充分大的 $j$ 有 $q_j\le q_{j-4}/2$，取 $A\ge2\sup_j g_j/g_{j-4}$ 即可，矛盾。用有限 Borel 测度在立方球中的微分定理，
$$
             \lambda_V(B_{4r_j})/\lambda_W(B_{4r_j})
                                  \longrightarrow d_{V,W}(i)
                       \qquad\lambda_W\text{ 几乎处处}.
$$
故 (2) 在可用层成立。

从一处可用层 $k$ 到下一处之前，每个其余层均有 $q_j\le q_{j-4}/2$。于是该段的 $\sum q_j^2\le C e_{k-3}^2$ 趋零，即使段长无界仍真。按 (3) 第二行及 GHS，对两张表均有 $B_j^U(i)/B_k^U(i)=1+o_k(1)$。故 (2) 对完整层号成立。若 $d_{V,W}=0$，这给出实际趋零而不限于子列。

本页只证明几何的换表和判别。不同于[等价类价格](class.md)中的另一极限控制，$\lambda_W$ 虽有有限三点能量和相同的饱和数据，却未证其 $S$ 费用有限，也未断言其本身是 $G$ 的极大点。
