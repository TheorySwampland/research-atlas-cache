# 原格上的任意有界连续实读数

ising-04，Lacia。沿用 [实数读数稿](width.md) 的 $Y_R,\mathcal K,\sigma_t,d$ 和候选前提。$d$ 暂取标准差归一的原格尾紧闭包上的相容度量。这里直接用原格的重复来访，因而读数不必由切线决定。

## 指定一列任意晚的到访

设 $Y_{R_i}\to X$，$R_i\to\infty$，$X$ 非定常。任给一段含内点的时间区间 $I$，有与读数无关的 $\delta>0$ 和固定紧子段 $I_0\subset I$。对任意有界连续实函数 $g(R)$，存在 $i_j\to\infty$、$s_j\in I_0$、$S_j\to\infty$，使
$$
 \begin{aligned}
        |g(R_{i_j}e^{s_j})-g(S_j)|&\longrightarrow0,\\
           d(Y_{R_{i_j}e^{s_j}},Y_{S_j})&\ge\delta .                \tag{1}
 \end{aligned}
$$
特别可在 $s_j$、两边场律及两个读数都收敛的子列上取到同读数的两枚不同切线。$g$ 无需一致连续。给任意有界 $g$，若其与某一连续函数之差在无穷远趋零，结论仍成立。

令 $p_s=\sigma_{t_*+s}X$，$I_0=t_*+[-8u,8u]$，$a>0$ 为 [实数读数稿](width.md#一条与读数无关的下界) 的轨道分离下界。平移后设 $t_*=0$。取 $0<\delta<a/5$ 如下。记 $\ell_i=\log R_i$、$Z_l=Y_{e^l}$。有
$$
 \sup_{|s|\le8u}d(Z_{\ell_i+s},p_s)\longrightarrow0,\qquad
 d(Z_l,p_0)<2\delta\ \Longrightarrow\
               \sup_{|r|\le4u}d(Z_{l+r},p_r)<a/4                 \tag{2}
$$
对充分大的 $l$ 成立。第一条来自原格紧时间换元，第二条若不成立，可令 $\delta\downarrow0,l\to\infty$ 再用同一换元。

反设 (1) 失败。令 $h(l)=g(e^l)$。则有 $\eta>0$，对充分大的 $i,l$ 和 $|s|\le8u$，
$$
      d(Z_l,Z_{\ell_i+s})\ge\delta\quad\Longrightarrow\quad
                        |h(l)-h(\ell_i+s)|\ge\eta .                 \tag{3}
$$
在每一个晚段上，$r-s\ge u$、$|r|,|s|\le8u$ 时，$h(\ell_i+r)-h(\ell_i+s)$ 的绝对值至少为 $\eta$，由 (2) 第一条和 (3)。所以段内这些差具有同一严格方向 $\theta_i=\pm1$。令 $c_i=h(\ell_i)$。声称
$$
                     \theta_i(h(l)-c_i)>0
                         \qquad(l\ge\ell_i+u).                    \tag{4}
$$

固定 $i$，暂取 $\theta_i=1$，另一种情形全体翻号。若 $h(l)=c_i$，$l\ge\ell_i$，则 $d(Z_l,p_0)<2\delta$。按 (2)–(3)，对 $u\le r\le4u$ 有
$$
                         h(l-r)<c_i<h(l+r).
$$
例如从 $l$ 到 $l+r$ 绝不经过 $h(\ell_i-8u)$，因为同值时两位置距离要小于 $\delta$，而 (2) 使这段里的距离都大于 $a/2$。若终值在 $h(\ell_i-8u)$ 和 $c_i$ 间，则在 $[\ell_i-8u,\ell_i]$ 内也能取到此值，终点距离这段的每个位置仍大于 $a/2$，矛盾。负向同理。现在 $[\ell_i+u,\ell_i+4u]$ 已严格高于 $c_i$，此后若有首次回到 $c_i$，此前 $u$ 处必在下方，矛盾。得 (4)。

将晚段抽成依次不交。由 (4)，$j>i$ 时整个第 $j$ 段都在 $c_i$ 的同一侧，而第 $j$ 段中 $c_j$ 的两侧都有距它至少 $\eta$ 的值。所以 $|c_i-c_j|\ge\eta$。这与 $g$ 有界矛盾，得 (1)。没有在无穷远假定 $g$ 的斜率受控，或选取 $g$ 的平移紧闭包。

## 一条准则

在 07 端 [全定常消漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md) 的候选前提下，完整 C 等价于下列条件。对每个 $\epsilon>0$，可选一个有界连续实函数 $g$，使任意两列 $R_i,S_i\to\infty$ 都满足
$$
     g(R_i)-g(S_i)\to0
              \quad\Longrightarrow\quad
                       \limsup_i d(Y_{R_i},Y_{S_i})\le\epsilon .     \tag{5}
$$
充分性用 (1) 对任意非定常切线导出矛盾，必要性用唯一极限直接得出。若读数只给在正整数上，且相邻差趋零，可作线性插值，(5) 只在整数上检查，因把任意足够大的 $R$ 换成其整数部的场距损失趋零。若对读数完全不要求连续性或相邻变化受控，则本证明中介值取等的步骤没有依据。

(5) 也可逐个有限面窗表验证，允许改变 $g$，见 [面源稿](scalar.md)。
