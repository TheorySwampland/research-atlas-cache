# 外环梯度因子保留到单胞替换误差

ising-10 内部 tilt，Lacia。采用[空球稿 (1)–(6)](probe-loss.md)、09 端[相对增量 (3)](../../20261211-ising-c4-09/cosine/upgrade.md)及[实际四点上盖](../../20261211-ising-c4-09/cosine/conditional.md)。此处以额外的外部弱荷条件换取误差中一份外梯度的正幂，供[多层代价](ancestor.md)使用。外场不含探针。仍为上游未独立核验的候选。

空球半径为 $r$，中心 $o$，$g,Q,b$ 同[外部稿](exterior.md)。取足够大固定的 $M$，$w$ 支于 $B_{M r}(o)$ 外，$s=M r 2^k,\ k=0,1,\ldots$，用 $w_s$ 表距 $o$ 在 $[s,2s)$ 的外环。写
$$
      a_s=g(s)Q(w_s)\le e,\qquad
      J=\sum_{s\ge Mr}(r/s)^\gamma a_s,\qquad B=b_o(w).
$$
$e$ 为足够小的固定正数。$w$ 是任意有界紧支非负体源，故这些环有限，环数不需有共同上盖。所有 $\gamma$ 可共同减小。

## 从外向内的比值

写 $B_s=b_o(w_{\ge s})$。若 $s\ge M r$，有
$$
             1\le B_{2s}/B_s\le 1+C e^2,\qquad
                  B_s\le C(s/r)^{C e^2}B .                          \tag{1}
$$
这里从外向内添加，和[逐环稿 (1)](../../20261211-ising-c4-09/cosine/increment.md)从内向外的次序相反。证明只需双流与 GHS。

令 $v=w_s$，$H=w_{>s}+\lambda v$，$A_s=\sum_{t\ge s}(s/t)^\alpha a_t$。在[空球稿 (2)](probe-loss.md#两个位置)使用 $0\le m_H(o)-m_H^D(o)\le Cg(s)A_s$，按 $v(y)d\lambda$ 积分并送远端，得
$$
 0\le B_{2s}-B_s\le Cg(s)A_s\,\Delta_v Q(w_{>s})
                   \le C a_s A_s B_{2^N s},                       \tag{2}
$$
$N$ 充分大固定。末步先由 GHS 撤去 $w_{>s}$ 中距 $o$ 不到 $2^N s$ 的外场，再用[相对增量 (3)](../../20261211-ising-c4-09/cosine/upgrade.md)。由于 $A_s\le C e$，从外部空表开始归纳，若此前各比值至多 $1+C_1 e^2$，则 $B_{2^N s}/B_{2s}\le(1+C_1e^2)^{N-1}\le2$。取 $C_1$ 足够大再取 $e$ 足够小，(2) 就给下一比值。相乘得 (1)。空表起点为一，特别有 $B>0$。

## 位置和有号投影

对 $i,i'\in B_r(o)$ 有
$$
                   |b_i(w)-b_{i'}(w)|\le C B^{1/2} J^2 .          \tag{3}
$$
确实，$s$ 环对位置差的改变量按空球稿 (1) 的逐环证明，上盖为 $C(r/s)^\delta a_s A_s$，$\delta>0$。另一上盖直接用 (2) 的证明于 $i,i'$，两点磁化同样至多 $C g(s)A_s$，保留同一个 $B_{2^Ns}$，上盖 $C a_s A_s B_{2^Ns}$。两上盖取几何平均，用 (1) 吸收 $(s/r)^{C e^2}$ 并保留正指数。按空球稿同一几何和即得 (3)。

对零均值实读数 $H_0$，支于 $B_r(o)$，记 $D_w$ 为远腿协方差泛函。则
$$
   |D_w H_0|\le C\|H_0\|_\infty B/g(r),\qquad
   D_0 H_0=0\ \Longrightarrow\
       |D_w H_0|\le C\|H_0\|_\infty BJ/g(r).                       \tag{4}
$$
首式由[空盒条件记录 (2)](../../20261211-ising-c4-09/cosine/replace.md)或同一证明给出。第二式逐环套用空球稿 (4) 的证明，只改最后一步。该稿用 $\Delta_v Q(w_{>s})\le Q(v)$ 的位置，换为 (2) 中的 $C B_{2^Ns} Q(v)$。于是每环至多为
$$
        C\|H_0\|_\infty (r/s)^{\gamma_1} B_{2^Ns} a_s/g(r).
$$
取 $e$ 小使 (1) 的损失吸收进指数，求和即得。式 (4) 如该稿先在原格断言，所用投影及 $D_w$ 无须在切线上单独存在。

## 增量

设 $u$ 支于 $B_r(o)$，且在所有球上归一荷至多小的 $e$。写 $q=g(r)Q(u)$，$L_i$ 与 $\mu_u$ 同空球稿 (6)。那么
$$
 \boxed{\quad
 \left|\Delta_u Q(w)-B Q(u)\right|
   \le C B^{1/2}\left[Q(u)(J^2+qJ)+J\int L_i\,d\mu_u(i)\right].
 \quad}                                                            \tag{5}
$$
在该稿证明的商法则中，(4) 给
$$
     D_wF-b_i(w)=O(B L_i J),\qquad D_wP=O(B q/g(r)).
$$
$b_i(w)\le CB$ 由该稿所引[空盒位置 (3)](../../20261211-ising-c4-09/cosine/replace.md)。分母 $1+O(qJ)$ 和 $E_wF=O(g(r)J)$ 不变。最后换为中心梯度时用 (3)，即得 (5)。各原格不等式固定表传递同空球稿。

## 近邻与外部之间再留一圈

设 $U$ 支于 $B_r(o)$，$N$ 支于 $B_{D r}(o)$，$W$ 支于 $B_{D r}(o)$ 外。$D$ 足够大固定。用 $W=W_0+W_1$，其中 $W_0$ 在半径 $[D r,D' r)$ 内，$D'/D$ 足够大固定。取 $D,D'$ 与前述环端相容。$U,N$ 可以贴近，$N,W_0$ 可以贴近。所有相关子表在所有球上归一荷至多 $e$。写 $D_W(U,N)=\Delta_U Q(W)-\Delta_U Q(W+N)$，则
$$
 \begin{aligned}
 0\le D_W(U,N)&\le D_{W_1}(U,N)
                    + 2\mathcal I(U,W_0)\Delta_N Q(W_1),\\
   \Delta_N Q(W_1)&\le C b_o(W_1)Q(N),\\
   D_{W_1}(U,N)&\le b_o(W_1)D_0(U,N)
                         +\sum_{V=U,N,U+N} \mathrm{err}_{W_1}(V).
 \end{aligned}                                                     \tag{6}
$$
$\mathcal I$ 为零场交叉压强，$\mathrm{err}_{W_1}(V)$ 为 (5) 在半径 $D r$ 处的右边。首行由[有背景四点](../../20261211-ising-c4-09/cosine/conditional.md)给出。具体在 $W_1+\lambda W_0+sU+tN$ 下把 $-\kappa_4(U,N,W_0,z)$ 上盖为 $2\Gamma(U,W_0)\Gamma(N,z)$，只在第一份协方差中撤下 $W_1,tN$，第二份保留 $W_1+tN$。对三个参数积分送远。第二行是相对增量。末行把三次增量分别用 (5) 近似。此步没有分开接触的 $U,N$ 作互相投影。

于是处理一枚胞的增量时，可用 (5) 单独处理 $\Delta_U Q(W)$，再用 (6) 处理加入邻胞的费用。由 GHS，$b_o(W)\le b_o(W_1)$。每项误差都可统一提出 $b_o(W_1)^{1/2}$。外部弱荷是这里的重要附加条件，未在硬屏外场上断言同一加强。
