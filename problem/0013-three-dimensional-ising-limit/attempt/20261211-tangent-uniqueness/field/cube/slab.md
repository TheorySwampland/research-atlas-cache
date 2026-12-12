# 任意有场薄层上方的清洁点与硬块

这是[同号升高](block-log.md)中的半空间输入。模型最近邻三维临界，$\mathbb H=\{z\ge1\}$ 的前 $k$ 层可有任意实场及硬钉，全部其余站无场，原键不动。这里 $k\ge1$ 为任意整数。使用 05 端[逐图样贴壁 (1)–(3)](../../../20261211-ising-c4-05/wall.md)、[清洁中转 (1)–(5)](../../../20261211-ising-c4-05/relay.md)、[反向两段 (7)–(9)](../../../20261211-ising-c4-05/second.md)、[正壁](../../../20261211-ising-c4-05/positive.md)、t13v [清洁盒相对投影 (1)](../../../20261211-ising-kac-fold/extremal/order.md)和[严格自由壁臂](../../../20261211-conformal-locality/surface/arm.md) $p>1$，均按候选前提。先有限实场，硬钉取极限。常数独立于 $k$。下述固定大常数可逐次放大。

## 高于薄层的点

写 $a_x(r)$ 为给定 $\mathbb H\cap\partial Q_r(x)$ 的记录后 $\sigma_x$ 的条件均值振幅。对高度至少 $3k$ 的 $x,y$，$r\ge k$，$d=|x-y|\ge k$，
$$
  \begin{aligned}
      \Gamma(x,y)&\asymp a_x(d)a_y(d),\\
      \Gamma(x,v_r)&\asymp a_x(r)g_r
       &&\big(|v_r-x|\asymp r,\ \operatorname{height}(v_r)-k\gtrsim r\big).
  \end{aligned}                                                     \tag{1}
$$
第二式的常数依赖两个固定几何余量。$a_x(r)$ 在固定倍数半径可比。

这是逐图样贴壁的同一证明，给出所需的统一性。$r\ge C_\delta k$ 时，照[贴壁稿 (3)](../../../20261211-ising-c4-05/wall.md)在 $[r/2,3r/4]$ 取侧顶壁避开与底面平行的近片，将高度不足 $\delta r$ 的部分分成 $O(1/\delta)$ 枚贴底片。取 $C_\delta$ 充分大，使其余片的 $c\delta r$ 缓冲全部无场。改变每一贴底片在半宽 $r/8$ 内壁的边际，代价至多 $C\delta^p$，由[任意实场交叉比 (3)](../../box/posterior.md)和严格自由壁臂，允许第一至第 $k$ 层的任何共同场。清洁部分用中转稿 (5)。得到
$$
        a_x(r)\le C_\delta\Gamma(x,v_r)/g_r
                               +C\delta^{p-1}a_x(\lfloor r/8\rfloor).
$$
可先选 $v_r$ 为 $x$ 正上方高度差 $\asymp r$ 的点。清洁点在固定倍数内改换或移至上式所需的任意方向，使用内区 Harnack 链，常数与 $\delta$ 无关。选 $\delta$ 足够小后从 $k\lesssim r\le C_\delta k$ 的起始档吸收递推。起始档有 $a_x(r)\le C g_r$，用实场差比较和全格正臂。此时 $\Gamma(x,v_r)\gtrsim_\delta q_r$，$q_r=g_r^2$，由[两段稿 (7) 后的清洁内区下盖](../../../20261211-ising-c4-05/second.md)及 Harnack。两点的无场缓冲半径为 $r$ 的固定正比例，可在 $k$ 层以上连通。这证明第二式的一个方向，另一个方向把清洁点取在 $2r$ 处，在两端条件预测后乘振幅，条件独立给上盖。由第二式得固定倍数比较。第一式同[贴壁稿 (2)](../../../20261211-ising-c4-05/wall.md)，上盖由分开两盒，下盖用同一个清洁高点中转。距离仅为 $k$ 的小固定倍时同样成立，直接用清洁内区估计。

## 两种外端

以 $o$ 为底面一点，$z_s$ 为它正上方高度 $s$ 的站，$\Sigma_s=\mathbb H\cap\partial Q_s(o)$。对外端读数 $Y$，令
$$
                V(s,Y)=\operatorname{osc}_{\xi} E[Y\mid\Sigma_s=\xi].
$$
若 $s\ge C_0 k$，$r\ge 32 s$，则
$$
                    V(s,Y)\le C\Gamma(z_s,Y)/g_s.                 \tag{2}
$$
约定 $\Gamma(x,Y)=\operatorname{Cov}(\sigma_x,Y)$。此处先有两种选择。

* $Y=\sigma_w$，$w$ 高度至少 $3k$，$|w-o|=r$。
* 在半盒 $\mathbb H\cap Q_r(o)$ 中将整个 $\Sigma_r$ 接成一枚自由站，$Y$ 为该站符号。接线站可以另有任意有限场，计算 (2) 时两侧均用此接线图，全部内场不变。

证明沿[反向两段 (8)](../../../20261211-ising-c4-05/second.md)。扩大内壁至 $2s$，离底面 $\ge\delta s$ 的部分有无场缓冲，用[中转 (5)](../../../20261211-ising-c4-05/relay.md)控制，其余切成 $O(1/\delta)$ 片，各以 $C\delta^p$ 影响 $\Sigma_{4s}$。从而
$$
       V(s,Y)\le C_\delta\Gamma(z_s,Y)/g_s
                                  +C\delta^{p-1}V(4s,Y)
                         \quad(s<r/128).
$$
接线站是外部一枚自旋，仍能用中转。对贴壁片以更近的半盒壁截断后比较，外部接线不改变自由臂上盖。取 $\delta$ 小，再取 $C_0$ 使全部递推尺度均有上述缓冲。比较清洁点 $z_{4s},z_s$ 只用与 $\delta$ 无关的常数。

最后一档 $r/128\le s\le r/32$ 上，第一种选择有 $V(s,\sigma_w)\le C a_w(r)$，用 (1) 即可。第二种选择有 $V(s,Y)\le C\operatorname{Var}(Y)$。确实两种 $Y$ 在 $\Sigma_s$ 上的边际密度比有统一上下界，由[任意实场交叉比](../../box/posterior.md)把 $\Sigma_r$ 固为两种极端记录，再作 Bayes 换算即可。另有
$$
               \Gamma(z_s,Y)\ge c\,g_s\operatorname{Var}(Y).
$$
为证，先取正上方高度 $r-\lfloor\eta r\rfloor$ 的站 $v$，$\eta>0$ 足够小固定。给出 $Y$ 的两种值后，$v$ 的磁化分别与相距 $\lfloor\eta r\rfloor$ 的完整正壁、负壁的磁化相差至多 $C g_r$。只须在 $v$ 附近至顶面的一枚半宽 $r/4$ 的向下半盒内比较，侧边与底边影响由任意场差比较和全格正臂上盖。完整正壁值至少 $c g_{\lfloor\eta r\rfloor}$，选 $\eta$ 后两磁化之差至少 $c' g_r$。故 $\Gamma(v,Y)\gtrsim g_r\operatorname{Var}(Y)$，用清洁 Harnack 移到 $z_s$ 即得。阈值 $C_0$ 可在末尾增加。最后一档已证，按上式吸收即得 (2)。

## 底块及其归一权

令 $A$ 为水平边长 $k$，高度为第一至第 $k$ 层的整块立方，水平中心取最近零层格点 $o_A$，$x_A$ 为其正上方高度 $4k$ 的点。写
$$
           F_A=\frac{\mathbf1_{\{+A\}}}{\Pr(+A)} .
$$
先假定 $+A$ 可行，允许 $A$ 内有正场或已钉正。对半径 $r\ge C_1 k$，
$$
       \boxed{\quad
         \operatorname{osc}E[F_A\mid\Sigma_r(o_A)]
                       \le C a_{x_A}(r)/g_k .
             \quad}                                                 \tag{3}
$$
为证，最大和最小记录分别是全正、全负，来自 FKG。用第二种 (2) 的接线图，取接线站场使 $EY=0$，两极端之差为 $2\operatorname{Cov}(F_A,Y)$。先在半宽 $s=C_0 k$ 处分隔，给出 $\Sigma_s$ 后内外独立，故
$$
     |\operatorname{Cov}(F_A,Y)|\le E_{\rm wire}F_A\, V(s,Y).
$$
$E_{\rm wire}F_A$ 有一致上盖，同样由远壁的分块交叉比。由 (2) 再用 $x_A$ 到 $z_s$ 的固定步数清洁 Harnack，
$$
      V(s,Y)\lesssim \Gamma_{\rm wire}(x_A,Y)/g_k
                    \lesssim a_{x_A}(r)/g_k .
$$
末步因为内点磁化在两种接线记录下的差，正是以 $o_A$ 为心的侧顶振幅，可由以 $x_A$ 为心的稍小半径上盖。由 (1) 可改回 $r$。若侧顶壁有硬钉，先取任意有限场，将右端理解为较小半径的振幅，最后取硬钉极限。如此不需要接线图容许本已钉住的点再取两种值。

再假设 $A$ 内无额外场，只允许第一层原有的 $|h_i|\le\beta_c$，没有硬钉。对距 $o_A$ 至少 $C_1 k$、高度不低于 $3k$ 的 $w$，有
$$
       \boxed{\qquad
       \Delta_A(w)=E[\sigma_w\mid +A]-E\sigma_w
                   =\Gamma(w,F_A)\asymp \Gamma(w,x_A)/g_k .
              \qquad}                                               \tag{4}
$$
上盖在半径 $s=C_0 k$ 分隔，再用第一种 (2)，取 $C_1$ 大于 $32 C_0$。下盖在 $A$ 正中取一枚半宽 $c k$ 的小盒 $B$，$c$ 足够小。由[清洁盒相对投影 (1)](../../../20261211-ising-kac-fold/extremal/order.md)，$+B$ 事件按零场全格概率归一后，在半宽 $k/4$ 的清洁盒壁上每次正翻号的预测增量，至少为盒心磁化增量的 $c'/g_k$ 倍。这里 $+B$ 的全格磁荷 $\asymp1/g_{c k}$，只须把投影的相对误差吸收，归一事件在当前背景期望有一致上盖。FKG 及 $+A$ 强于 $+B$ 给出盒心与 $w$ 协方差乘 $c'/g_k$ 的下盖。盒心沿 $A$ 中轴接到 $x_A$ 有固定步数的清洁 Harnack 链，因为第一层以上至块顶是完整无场的一条粗通道。$k$ 有界时可取一枚未钉站，沿有界格路中转，站上原场有统一上盖。得 (4)。

## 以整块为外端

对 $Y=F_A$，$r=|o-o_A|\ge32s$，$s\ge C_1 k$，仍有
$$
                V(s,F_A)\le C\,\Gamma(z_s,F_A)/g_s ,
                                                                    \tag{5}
$$
假设同 (4)。只需重复第一种 (2) 的递推。最后一档有
$$
      V(s,F_A)\le C a_{x_A}(r)/g_k
                  \lesssim \Gamma(z_s,F_A)/g_s .
$$
首步在 $A$ 周围取 $c r$ 半壁，给定此壁后 $\Sigma_s(o)$ 不再影响 $F_A$，用 (3)。末步用 (1)、(4)。相邻档的 $\Gamma(z_s,F_A)$ 由清洁 Harnack 比较，因为外端是递增函数。

核对递推中离底面有余量的清洁部分 $U$。为避免 $F_A$ 的事件分母，给 $A$ 各站同时加场 $t\ge0$，记当前协方差为 $\Gamma_t$。在 $U$ 记录 $u$ 的概率对数上沿 $t$ 求导，得 $\sum_{i\in A}(E_t[\sigma_i\mid U=u]-E_t\sigma_i)$。对每枚 $i$ 使用[中转 (5)](../../../20261211-ising-c4-05/relay.md)，只需 $U$ 附近的清洁盒，外端 $i$ 可带场。故
$$
     \operatorname{osc}_{u}\log E[F_A\mid U=u]
       \le \frac{C_\delta}{g_s}\int_0^\infty
                             \sum_{i\in A}\Gamma_t(i,z_s)\,dt
       =\frac{C_\delta}{g_s}\Gamma(z_s,F_A).
$$
给出 $U$ 后 $F_A$ 的预测由分块交叉比一致有界，故左边换成该预测的振幅仍成立，常数可调整。贴底片的费用照 (2) 乘 $V(4s,F_A)$，因为影响只须穿过中间壁 $\Sigma_{4s}$。对未给出的贴底片，把它们的全部可能记录先夹在两个极端之间再平均即可。得到相同递推，证明 (5)。
