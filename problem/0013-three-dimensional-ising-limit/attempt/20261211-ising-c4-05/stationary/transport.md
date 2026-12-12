# 陡锥包络和通量的搬运代价

**条件证明，ising-c4-05。** 采用[预扫损失 (2)](../obstacle/loss.md)、[体积余项 (1)–(3)](../obstacle/deficit.md)、[高柱的边际 (5) 所用估计](../obstacle/pressure.md)、[最深层屏蔽](penalty.md)和[组最大图 (4)](../obstacle/block.md)的证明。保留这些稿件及其上游的假设。这里 $f$ 是向上高度，$P$ 为周期，水平距离用周期最大范数，局部几何计算在周期提升上进行。

记 $c(f)$ 为一种格胞倍率下三次归一的单胞容量，$E(f)=c(f)-c_0\sum_i f_i$。整数 $L\ge2$ 时写
$$
        G_L(i)=\max_j(f_j-L|i-j|),\qquad e_i=G_1(i)-G_L(i)\ge0 .
$$
存在绝对整数 $L$ 和 $c_*>0$，对每个整数图及所有格胞倍率都有
$$
 \boxed{\quad
          c(f)\ge c_0\sum_i G_L(i)+c_* E(G_L).
 \quad}                                                            \tag{1}
$$
要点是第一项取整壁移动的**精确常数**。单纯的几何可比界没有这个系数。下文先在倍率一证明。

## 预扫项分成两部分

令 $v_t=(f-t)_+$。在整数层 $t$ 扫过全部 $f_i\le t$ 的位置。按[有号扫层 (3)](../audit/variation.md)及[周期分层](../obstacle/deficit.md)，对任一平移不变总序，
$$
 E(f)=\sum_t\sum_{i:f_i\le t}(c_0-q_{i,t}),\qquad
 q_{i,t}=d_{(i,1)}(B_i\cup A_{v_t})\in[0,c_0].
$$
$B_i$ 为第一层已预扫的全部先前站，$A_{v_t}$ 是以本层为底的柱并。对该顺序与其反序取平均。

在 $t\ge G_L(i)$ 的部分，所得和至少为 $c_1 E(G_L)$，其中 $c_1>0$ 与 $L$ 无关。确实令 $w=(G_L-t)_+$，有
$$
                  T_i(w)\le C T_i(v_t)                              \tag{2}
$$
（$T_i$ 见[预扫损失](../obstacle/loss.md)）。若某 $v_t(y)\ge |y-i|/2$ 且 $y\ne i$，由单柱已足够。其余情形，$w_j>0$ 时，选 $y$ 使 $v_t(y)=w_j+L|j-y|$。则 $|j-i|\asymp|y-i|$，且 $|z-j|\le w_j$ 蕴含 $|z-y|\le v_t(y)$。故 $w$ 每一距离档的柱包络由 $v_t$ 固定多个相邻档的包络和上盖，应用[柱并 (2)](../hull.md)即可。这和[组最大图 (4)](../obstacle/block.md)相同，这里无需多丢一段层高。再用预扫损失的两序下盖和[体积余项 (3)](../obstacle/deficit.md)得结论。

在 $f_i\le t<G_L(i)$ 的部分，$c_0$ 各项之和正好为 $c_0\sum_i(G_L(i)-f_i)$。因此只需证明余下费用满足
$$
     \sum_i\sum_{f_i\le t<G_L(i)}q_{i,t}
                        \le o_{L\to\infty}(1)\sum_i e_i .           \tag{3}
$$
因为 $G_1$ 同时是 $f$ 和 $G_L$ 的最小 $1$-Lipschitz 上盖，按[体积余项 (1)](../obstacle/deficit.md)有 $\sum e_i\le C E(G_L)$。固定充分大的 $L$ 就可吸收。

## 一根高柱和一片密柱

对 (3) 中的每一项，取唯一二幂 $k\ge1$ 使 $k\le G_L(i)-t<2k$。在 $G_L(i)$ 选取得最大值的 $j$。因 $f_i\le t$，必有 $j\ne i$，且 $v_t(j)\ge k+L|j-i|$。故某个绝对 $0<\alpha<1$ 给出
$$
                          q_{i,t}\le C L^{-\alpha}.                 \tag{4}
$$
这是[单柱的边际估计](../obstacle/pressure.md)所用的[最深处整片计数 (1)](../obstacle/disk.md)的直接反解，半宽在 $2|j-i|$ 与 $v_t(j)/2$ 之间的档各有常数贡献。额外预扫只会使边际减小。

令 $S=\{z:f_z\ge t+k/2\}$。它包含 $j$ 但不包含 $i$。在水平提升上定义
$$
       D=\min\left(k,\max_{|y-i|\le k/8}
                                    \operatorname{dist}(y,S)\right),
       \qquad R\le D<2R,\quad R\ \text{为二幂}.
$$
这里 $1\le R\le k$。对任意固定 $p>0$，
$$
                        q_{i,t}\le C_p (R/k)^p .                    \tag{5}
$$
若 $R/k$ 不够小，直接用常数上盖。否则在中心半宽 $k/8$ 的片内，每处距某一高度至少为 $k/2$ 的已钉柱不超过 $2R$。先在半宽 $k/64$ 的正壁半盒将补钉指标除以均值后投影，振幅至多 $C k^{-3}$。再经半径 $k/64$ 至 $k/12$ 的整盒环带，基面以下保留完整硬钉格。该处每点的 $O(R)$ 邻域有长 $R$ 的正线段，故按[屏蔽 (1)](../screen.md)振幅再乘至多 $C_p(R/k)^p$。外传至远端只付 $C k^3$，与[最深列 (4)](penalty.md)的证明相同。取整仅在 $k$ 足够大时需要此论证。

## 给每个疏处计费

在 $D$ 的定义中选 $y$ 使 $\operatorname{dist}(y,S)\ge R$。对每个 $|z-y|\le R/8$，
$$
       G_1(z)\ge G_L(i)-|z-i|\ge t+3k/4,\qquad
       e_z\ge c\min(k,LR).                                         \tag{6}
$$
若 $G_L(z)\le t+5k/8$，直接用第一项。否则在 $G_L(z)$ 选一位 $u$，有 $f_u\ge G_L(z)>t+k/2$，故 $u\in S$，$|u-z|\ge 7R/8$。于是 $e_z\ge (L-1)|u-z|$。这证明 (6)。

固定 $k,R$。每个符合条件的 $(i,t)$ 有至少 $cR^2$ 枚见证 $z$，都在 $|z-i|\le k/4$ 内。每个 $z$ 可由至多 $C k^2$ 个 $i$ 使用，每个 $i$ 对应至多 $k$ 个层 $t$。因此单胞内这一档的项数至多
$$
       C\frac{k^3}{R^2}\,
           \#\{z\text{ 在单胞内}: e_z\ge c\min(k,LR)\}.
$$
即使 $k>P$ 也成立。先将见证改成满足距离和高度界的全部位置，再把两次周期和交换，计入提升的重数即可。

对每项用 (4)、(5) 的较小者，先固定 $\rho=R/k\in\{1,1/2,\ldots\}$，再求和二幂 $k$。对每个 $z$，
$$
         \sum_{k:\,c k\min(1,L\rho)\le e_z} k
                    \le C e_z/\min(1,L\rho).
$$
于是 (3) 左侧至多为
$$
 C_p\sum_z e_z
      \sum_{\rho=1,1/2,\ldots}
           \frac{\rho^{-2}\min(L^{-\alpha},\rho^p)}
                                      {\min(1,L\rho)} .
$$
取 $p>3$。$\rho<1/L$ 的部分是 $O(L^{2-p})$。余下部分在 $\rho=L^{-\alpha/p}$ 分开，为 $O(L^{-\alpha(1-2/p)})$。这就得到 (3)，进而得到 (1)。

## 变换格距

把 $f$ 按倍率 $a$ 放大。记放大图的陡锥包络为 $U$，把 $G_L$ 本身放大的图为 $V$。逐点有 $U\ge V$，因取同一胞内偏移时距离正好乘 $a$。容量的单调性给
$$
                   E(V)\le E(U)+c_0\sum(U-V).
$$
所以在放大图上用 (1)，取 $c_*\le1$，即可把右边的 $U$ 换成 $V$。除以 $a^3$ 得所述倍率一致版本。固定图样、倍率取共同子列极限时保留。

## 对偶

令 $p\ge0$ 总和 $m=c_0P^2$，$q_i=c_0$。记 $W_1(q,p)$ 为将质量从 $q$ 搬到 $p$ 的最小总费用，每单位使用周期最大范数距离。则
$$
              \boxed{\qquad 0\le c^*(p)\le L W_1(q,p).\qquad}       \tag{7}
$$
对任意运输表 $\pi_{ij}$，行和 $q$、列和 $p$，有
$$
 p\cdot f-c(f)
      \le L\sum_{i,j}|i-j|\pi_{ij}
        -c_*E(G_L)-\sum_j p_j (G_L(j)-f_j).                        \tag{8}
$$
确实 $G_L$ 是 $L$-Lipschitz，故 $p\cdot f\le p\cdot G_L$，再用 (1) 即得。取 $f=0$ 给下界。若每组周期直径不超过 $l$、组均值至多 $(1+\epsilon)c_0$，先将各组内可满足的需求当场配完，只剩跨组质量至多 $\epsilon m$。故
$$
                        c^*(p)\le C P^2(l+\epsilon P).
$$
这个量级不含尖峰幂或截深对数。不要求逐站正下盖。它控制单份的总量，尚未给两种格距的精确相等或一组内部的相对小量。
