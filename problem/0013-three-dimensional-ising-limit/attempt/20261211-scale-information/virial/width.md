# 每段非定常轨道上都有实数读数不能区分的点

ising-04，Lacia。$\mathcal K$ 是 [题定三维磁化场](../../../problem.md) 的全部实际归一切线，任取相容度量 $d$。归一可取一枚固定光滑正窗的标准差为一，或取单位距离二点为一。两者在紧集上连续互换。$\sigma_t$ 为距离放大 $e^t$ 后再归一的连续流。用 [原格紧性与重标](../../20261211-ising-c4-07-radial-comparison/orbit/length.md#一次停留的磁矩变差) 及其候选上游。末段另用 [全体定常后的消漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，不使用游走部分的平衡测度。

## 有界时间段上的近似轨道

对任意 $X,Y\in\mathcal K$、$T,\epsilon>0$，存在 $m\ge1$ 和
$$
          X=X_0,X_1,\ldots,X_m=Y,\qquad
          T\le t_i\le2T,\quad
          d(\sigma_{t_i}X_i,X_{i+1})<\epsilon .                    \tag{1}
$$
取标准差归一的原格磁律 $Y_R$，记 $R$ 为格距倒数。按相对紧性及正实格距换元，$Y_R$ 到切线集的距离趋零，且 $Y_{R_i}\to Z$、$R_i\to\infty$、$s_i\to s$ 时 $Y_{e^{s_i}R_i}\to\sigma_s Z$。这里先在原格尾的紧闭包中取度量。故当 $R$ 足够大时，对 $T\le s\le2T$，只要 $Z,Z'$ 分别足够接近 $Y_R,Y_{e^s R}$，便有 $d(\sigma_s Z,Z')<\epsilon$，否则取反例子列即可。选足够晚的 $Y_R$ 接近 $X$，再选其后的 $Y_S$ 接近 $Y$，使 $\log(S/R)>T$。把这段对数时间等分到步长在 $[T,2T]$ 中，中间各格从 $\mathcal K$ 取邻近点，得 (1)。再用紧集上的一致连续性换回指定度量和归一。

## 一条与读数无关的下界

若 $X$ 非定常，任给一段有非空内部的时间区间 $I$，则存在 $\delta=\delta(X,I,d)>0$，对**每一个**连续函数 $g:\mathcal K\to\mathbb R$，有
$$
 \boxed{\qquad
           t\in I,\quad Y\in\mathcal K,\quad
           g(Y)=g(\sigma_t X),\qquad d(Y,\sigma_t X)\ge\delta .
       \qquad}                                                     \tag{2}
$$
此处 $t,Y$ 可依赖 $g$。任意连续流只要有 (1) 就有此结论。

取 $t_*$ 在 $I$ 内部，$p=\sigma_{t_*}X$，$p_s=\sigma_s p$。取 $u>0$ 足够小，使 $[-8u,8u]+t_*\subset I$，这段上的 $p_s$ 两两不同。确实若有任意小的正周期，取整数倍逼近任意实时间，该点将定常。由紧性
$$
             a=\min_{\substack{s,r\in[-8u,8u]\\|s-r|\ge u}}
                            d(p_s,p_r)>0 .
$$
取 $0<\delta<a/3$，使 $d(Z,p)<\delta$ 时对 $|s|\le 4u$ 都有 $d(\sigma_s Z,p_s)<a/3$。

反设对某 $g$ 不存在 (2) 的点对。则这段轨道上 $r-s\ge u$ 时，$g(p_r)-g(p_s)$ 不为零，且因这块参数域连通而定号。必要时取负并平移，使 $g(p)=0$，上述差为正。现在对所有 $g(Z)=0$ 的点，同时有
$$
 \begin{aligned}
        g(\sigma_s Z)&>0 &&(u\le s\le 4u),\\
        g(\sigma_s Z)&<0 &&(-4u\le s\le-u).
 \end{aligned}                                                      \tag{3}
$$
证第一行。$Z$ 与 $p$ 距离小于 $\delta$，因此 $0\le r\le4u$ 时，$g(\sigma_r Z)$ 无法取到 $g(p_{-8u})$，两位置距离至少 $2a/3$。由连续性，$g(\sigma_s Z)>g(p_{-8u})$。若它非正，沿 $[-8u,0]$ 的参考轨道必能取到同一数值，而参考位置与 $\sigma_s Z$ 仍至少相距 $2a/3$。矛盾。第二行反向同理。这里没有对 $g$ 的模连续性作统一假定。

令 $A=\{Z:g(Z)\ge0\}$。对全部 $s\in[2u,4u]$ 有 $\sigma_s A\subset\{g>0\}$。否则从 $Z\in A$ 到 $g(\sigma_s Z)\le0$ 必在某 $r\in[0,s]$ 经过零。若 $r\ge u$，对过零点向前回溯用 (3) 第二行，违背 $Z\in A$。若 $r<u$，从过零点继续用第一行，违背终值非正。由于 $A$ 和时间段紧，全部这些像与 $\{g\le0\}$ 有严格正距离。于是 (1) 中 $T=2u$、$\epsilon$ 足够小时，不可能从 $p$ 到 $p_{-8u}$，矛盾。

## 应用于全律

在 07 端消漂链及所列同题候选前提下，若 [完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 失败，$\mathcal K$ 必含非定常点。因而 C 等价于
$$
        \inf_{g\in C(\mathcal K,\mathbb R)}
            \max_{\substack{Z,Y\in\mathcal K\\g(Z)=g(Y)}} d(Z,Y)=0 . \tag{4}
$$
若 C 成立，$\mathcal K$ 只有一点。反方向按 (2)。允许每次要求更高精度时另选一个标量读数。事实上只要在任一非定常点的一小段上对所有与之同读数的点有趋零的距离上盖，就能排除该非定常点。流因子的情形也可直接用 (1)–(2)，其中距离下界只对因子断言。

**边界。** 在 (2) 中不能擅自指定 $t$，例如取 $g(Z)=d(Z,X)$。它也不排除紧集嵌入平面或圆。下页 [固定幅度面源](scalar.md) 给几个不含动力学记号的等价检验。
