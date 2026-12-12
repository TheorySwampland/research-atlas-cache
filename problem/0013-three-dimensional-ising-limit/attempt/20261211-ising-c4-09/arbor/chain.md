# 沿短边相接消去二点亏量的高幂

Lacia，ising-max-09。候选。采用[内向实场屏 (1)–(2)](inner.md)和 01 [内向任意幂 (1)、(4)](../../20261211-c4-01-dilation-order/rank/inward.md)（c5b2b5a4）。关键是先获得只对二点亏量有幂损失的价格，缩小局部球消掉这个幂，再在原来的尺度用平方根三角不等式。全部中间步骤在原格完成。

## 相位与一点的输入

题定三维临界最近邻单位耦合、零场、无限体积自由原格，非负有限角表 $v$ 支在 $Q_{R/8}$，严格在首根前。沿用[内向稿](inner.md)的 $N,H,q$，最大范数。令 $S=\partial Q_{\lfloor R/4\rfloor}$，$P=\partial Q_R$，$g=g_R$。给定 $B,K\ge1$，假定
$$
  \Phi_S(v)\le B,\qquad
    K^{-1}Q\le q_i\le KQ
       \quad(3R/8\le |i|_\infty\le 7R/8)                            \tag{1}
$$
其中 $Q\ge g$。先用 $Q\le 1$，以便截到格宽。则有
$$
 \boxed{\begin{aligned}
    H_{ij}&\le C_{B,K}\,Q g
                   &&(R/2\le |i|_\infty,|j|_\infty\le3R/4),\\
    N(P)&\le C_{B,K}(1+Q/g).
 \end{aligned}}                                                     \tag{2}
$$
第一行中两个半径都在 $[R/2,3R/4]$。常数不随 $R,v,Q$ 变。外侧实场相位的共同上盖来自给定 $S$，任何待测小球的 $W$ 均在 $S$ 外，给 $W$ 全正后再给 $S$ 全正相位不减，后者恰给 $\Phi_S$，因给定 $S$ 后内源与外部条件独立。这里需要相位沿角表从零连续提升。

## 一步局部估计

令
$$
     \mathcal A_j=\{i:\ R(3/8+2^{-j}/8)\le |i|_\infty
                               \le R(7/8-2^{-j}/8)\},\qquad
     L_j=1+\max_{i,k\in\mathcal A_j} H_{ik}/(Qg).
$$
只需讨论 $R$ 充分大。由 (1) 和 $H_{ik}\le q_i q_k$，有
$$
              1\le L_j\le1+K^2 Q/g\le C_K R^\beta                 \tag{3}
$$
其中滑动上幂 $\beta<1$。在 $\mathcal A_j$ 内任取 $o$，令
$$
           l=\lfloor 2^{-j}R/256\rfloor,\qquad L=L_{j+1}.
$$
则 $Q_{4l}(o)$ 全在 $\mathcal A_{j+1}$。在内向稿的 $W,f$ 上，
$$
        q_f\asymp_K Q/g_l,\qquad
          H_{ff}\le C L Qg/g_l^2,\qquad
             H_{ff}/(1+q_f)\le C_K L .
$$
因 $g\lesssim g_l$，故内向实场屏 (2) 给
$$
             N(Q_l(o))\le C_{B,K}(1+Q/g_l) L^{k_B}.                 \tag{4}
$$
这里损失在 $L$ 的幂，不在 $Q/g_l$ 的幂。

取 $\sigma=1/8$，$s=\lfloor c_0 l L^{-\sigma}\rfloor$，$c_0>0$ 是充分小固定常数。只用 $0\le j\le \lfloor(\log_2 R)/4\rfloor$，由 (3) 保证 $s$ 一致趋于无穷。按 01 内向 (4)，对每个固定 $p>0$，
$$
     N(Q_s(o))\le
        C_p[1+q_o/g_s+(s/l)^p N(Q_l(o))].
$$
该稿以内盒给定的一次范数支付最后一项，这里用上确界上盖。无源球和几何余宽全部在 $Q_{4l}(o)$ 中。因为
$1+Q/g_l\lesssim (l/s)^\beta(1+Q/g_s)$，
预先取 $p>\beta+k_B/\sigma$，得到
$$
                    N(Q_s(o))\le C_{B,K}(1+Q/g_s).                 \tag{5}
$$
只使用任意**固定** $p$ 的估计，未假定 $C_p$ 对 $p$ 有增长上盖。

## 在原尺度接回

对 $i\in\mathcal A_j$、$|i-k|_\infty\le s/10$，先证
$$
                         H_{ik}\le C_{B,K} Q g_s .                 \tag{6}
$$
$Q\le g_s$ 时直接用 $H_{ik}\le q_i q_k$ 和 (1)。$Q>g_s$ 时，选 $a$ 在距 $i$ 约 $s/2$ 的位置，使它到 $i,k$ 均至少 $s/4$ 且都在 $Q_s(i)$ 内部。对两对 $(i,a),(k,a)$，给定 $Q_s(i)$ 的内壁后可在互不相交的小盒内分别用给壁预测代替两点，上确界均为 $C g_s$，由[全正臂界](../../20261211-tangent-uniqueness/higher/bootstrap.md)（176765b9）。按 (5)，
$$
               H_{ia}+H_{ka}\le C g_s^2[1+N(Q_s(i))]
                                            \le C_{B,K} Qg_s .
$$
用内向稿 (1) 及三站的 $q$ 可比得 (6)。这也处理远短于 $s$ 的边，无需逐格导数。

任意 $i,k\in\mathcal A_j$ 可由 $\mathcal A_j$ 内 $O(R/s)$ 条长度至多 $s/10$ 的边相接。可先沿坐标路到同一半宽的立方壳，再沿面走，按格站取整。由 (1)、(6) 和内向稿 (1)，
$$
       \sqrt{\frac{H_{ik}}{q_iq_k}}
            \le C_{B,K}(R/s)\sqrt{g_s/Q}.
$$
因此
$$
 \boxed{\quad
         L_j\le C_{B,K}(R/s)^{2+\beta}
                    \le C'_{B,K}2^{3j} L_{j+1}^{1/2}.
 \quad}                                                            \tag{7}
$$
因为 $\sigma(2+\beta)<1/2$，最后一步有余量。$L_{j+1}$ 只出现在小于一的幂上。令 $J=\lfloor(\log_2 R)/4\rfloor$，取对数从 $j=0$ 展开至 $J$，有
$$
          \log L_0\le
           \sum_{j=0}^J 2^{-j}(\log C'_{B,K}+3j\log 2)
                                  +2^{-J-1}\log L_{J+1}\le C_{B,K}
$$
由 (3) 即得。于是 (2) 第一行成立。再取 $W=Q_{\lfloor 3R/4\rfloor}\setminus Q_{\lfloor R/2\rfloor}$，若需避免内圆整点，直接以 $R/2<|i|_\infty\le 3R/4$ 定义，$f=\mathbf1_W/(R^3g)$。则 $q_f\asymp_K Q/g$、$H_{ff}\le C_{B,K}Q/g$，用内向稿 (2) 的外向版本得 (2) 第二行。有限小 $R$ 可用 (3) 的直接上盖与外向薄环，或按[实场屏 (7) 后的小壁步骤](screen.md)在 $P$ 内一张固定格壁上先付单站费，再投到 $P$。

结论没有按路径长度累加小球的硬壁费用。若直接相乘硬壁因子，(7) 的小幂递推不会成立。
