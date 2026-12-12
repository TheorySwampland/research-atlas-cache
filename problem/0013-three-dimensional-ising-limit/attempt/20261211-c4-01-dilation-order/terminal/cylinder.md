# 固定剂量对数多壳的端点与回返

本端 `ising-c4-01`。候选，采用[共同短距严格序 (10)][strict]及[首根的径向局部化 (3)][local]。针对[弥散比较 (1)](diffuse.md)以外的一种情况。壳数可以趋于无穷，每枚壳的首根剂量保持固定，两枚相邻壳的支撑允许重叠，两个连续尺度的比可取任意固定 $a>1$。使用同一场的空间倍率关系，主结论限于与此倍率同步的壳距。

## 同步尺度

设 $(X,Y)$ 满足[短距稿][strict]的 $m(X,Y)=1$、$D=m(Y,X)>1$，并且 $X=c Y(a\,\cdot)$，$c>0$，$a>1$。取任一共同短距极限对，改用第二场的轴距一二点平方根作单位，记作 $(Z,W)$。这些对构成共同缩放不变的紧集，满足
$$
             Z=c W(a\,\cdot),\qquad g_W(1)=1,\qquad
             \mathcal R W=W(a\,\cdot)/g_W(a).
$$
弹性地说，下面只用一个在 $\mathcal R$ 下双向封闭的紧族 $\mathcal K$，其各对都有上述关系和正窗逐根严格序。写 $T_r p(x)=r^{-3}p(x/r)$。固定非零非负光滑紧支体窗 $q$。取归一因子
$$
                 N_W(r)=F_W(T_r q).
$$
也可取固定正排名的倒根、$\sqrt{V_W(T_r q)}$ 或有限个此类因子的正齐次、正且严格递增的连续组合。有限排名读数的尺度比较由固定形状、归一场的紧性及正根存在性得到，方差读数的严格序由[方差缺口][variance]或全部根的平方和及逐根严格序。需要的三个性质是
$$
 \begin{aligned}
     N_W(r)&\asymp g_W(r),\qquad
     N_W(ar)=g_W(a)N_{\mathcal R W}(r),\\
     d_j(W)&:=\frac{cN_W(a^{j+1})}{N_W(a^j)}
              =\frac{N_Z(a^j)}{N_W(a^j)}
                          \le \sigma<1\qquad(j\in\mathbb Z).
 \end{aligned}                                                      \tag{1}
$$
最后一项把尺度 $a^j$ 移回一，在紧族上取固定读数的最大比。若有另一个连续正单位满足 (1)，也可以使用。直接取 $N_W(r)=g_W(r)$ 时，第三个要求是一个额外假设，未由正窗逐根序推出。

取非零非负光滑模板 $p$，支在 $\{\ell\le |x|_\infty\le L\}$，其中 $0<\ell<L<\infty$。模板可在这种共同支撑、远离零窗的光滑紧族内变化。本文的一列固定剂量壳为
$$
             u_j(W,p)=\frac{T_{a^j}p}{N_W(a^j)},\qquad
             f_n(W,p)=\sum_{j=-n+1}^{0}u_j(W,p).
$$
当 $q=p$ 且取首根单位，每枚壳的 $W$ 首根倒数恰等于一。任意共同中心及任意终止半径可先平移、共同重标度至上述坐标，所用 $W$ 应是**终止尺度**的场。令 $S=c T_a$。有
$$
           F_Z(f)=F_W(S f),\qquad S u_j(W,p)=d_j(W)u_{j+1}(W,p).
                                                                    \tag{2}
$$

## 结论

设 $\mathcal K_0\subseteq\mathcal K$ 是紧子集，其中每个 $W$ 均向过去回返，即存在整数 $k_i\to\infty$ 使 $\mathcal R^{-k_i}W\to W$。则有
$$
       \boxed{\qquad
           \sup_{W\in\mathcal K_0,\ p,\ n\ge1}
                   \frac{F_Z(f_n(W,p))}{F_W(f_n(W,p))}<1 .
          \qquad}                                                  \tag{3}
$$
若 $\mathcal K$ 在 $\mathcal R$ 下极小，则可取整个 $\mathcal K$。这时甚至有
$$
          \limsup_{n\to\infty}
                 \sup_{W\in\mathcal K,\ p}
                  \frac{F_Z(f_n(W,p))}{F_W(f_n(W,p))}
                                \le \sigma .                       \tag{4}
$$
不预设任何倒根幂和上盖。事实上这些窗在首根单位下的每个固定幂和均线性增长的下盖，见下一段。在无回返假设时，任何最优比列都要求终止场的一条极限轨道发生下文 (7) 的严格跳跃。

## 首根上盖与向内局部化

首先
$$
             c_0\le F_W(f_n(W,p)),\ F_Z(f_n(W,p))\le C_0
                                                                    \tag{5}
$$
表示两个首根倒数分别都有共同上下盖。下盖只取一壳。上盖可直接用[径向局部化 (3)][local]，取其中 $\delta=1/2$。一段固定有限层数的二幂壳只碰本列固定有限项，因为 $a,\ell,L$ 固定，且单壳的首根倒数有共同上盖。按正窗次可加性即可。由[幂和超可加性][block]或[二分幂和](power.md)，每个固定 $s\ge2$ 的 $S_{s,W}(f_n)\ge c_s n$，而 $F_W(f_n)$ 由 (5) 上盖，因此[任意固定幂和排除 (10)](annulus.md)没有直接涵盖这里的长列。

定义过去半无限壳的读数
$$
     A(W,p)=\sup_{n\ge1}F_W(f_n(W,p)).
$$
它是有限段读数的单调极限，有限且下半连续，不需定义无穷窗的特征函数。由共同缩放，
$$
 A(\mathcal R W,p)=\sup_{n\ge1}
       F_W\left(\sum_{j=-n+2}^{1}u_j(W,p)\right)\ge A(W,p).
                                                                    \tag{6}
$$
若 $\mathcal R^{-k_i}W\to W$，则 $\mathcal R^{-k_i}(\mathcal R W)\to\mathcal R W$。按下半连续性和 (6)，有 $A(\mathcal R W,p)\le A(W,p)$，故相等。

反设在终止场可变、$n_i\to\infty$ 时比值趋于一。取子列使 $W_i\to W$，$p_i\to p$，$F_{W_i}(f_{n_i})\to\lambda$。对每个固定末端片段先取极限得到 $A(W,p)\le\lambda$。断言
$$
        \boxed{\quad
                \sigma A(\mathcal R W,p)\ \ge\ \lambda\
                      \ge A(W,p)>0 .
               \quad}                                              \tag{7}
$$
不能只将每个有限段的上盖取极限来证明第一式，因为内端可能另有贡献。对 $S f_{n_i}$ 用 $W_i$ 的径向局部化，固定任意 $0<\delta<1-\sigma$。可取固定宽度的一段二幂壳，使其限制窗首根倒数至少 $(1-\delta)F_{W_i}(S f_{n_i})$，允许先在局部化时取更小余量。若这段不碰新增的 $u_1$，则按 (2)，该限制逐点至多 $\sigma f_{n_i}$。其首根倒数至多 $\sigma F_{W_i}(f_{n_i})$，对充分晚的 $i$ 矛盾。故这段必碰 $u_1$。于是其余能碰到的指标都不小于固定的 $-K_\delta$。此限制的首根倒数因而至多
$$
           \sigma F_{W_i}\left(\sum_{j=-K_\delta}^{1}u_j(W_i,p_i)\right).
$$
先取 $i$ 极限再送 $\delta\downarrow0$ 得 (7)。若 $W$ 向过去回返，(6) 的等号与 (7) 矛盾。余下有界长度时用紧性与逐根严格序得 (3)。

事实上证明还给出
$$
        \limsup_i F_{W_i}(S f_{n_i})
           \le \sigma\max\left\{
             \limsup_i F_{W_i}(f_{n_i}),A(\mathcal R W,p)\right\}.
                                                                    \tag{8}
$$
只要分别看局部化片段是否碰新增项即可，不必先假设比值趋于一。因此若所有终止极限向过去回返，(4) 也直接由 (8) 成立。另一方面没有回返时，在一条固定轨道上能满足 (7) 的终止位置至多
$\log(C_0/c_0)/\log(1/\sigma)$ 枚，由 (5)–(6) 单调及每次跳跃的比例得到。

## 允许不同的壳模板

设 $P$ 是上述模板的一个紧族，$\Omega\subset P^\mathbb Z$ 是移位 $\mathcal S$ 双向不变的紧集，$(\mathcal S\omega)_j=\omega_{j+1}$。把 $u_j$ 中的 $p$ 换成 $\omega_j$，记作 $u_j(W,\omega)$，相应的 $f_n,A$ 记法相同。模板本身可以含非恒定的正剂量。设 $\mathcal R\times\mathcal S$ 在整个 $\mathcal K\times\Omega$ 上极小。则
$$
      \limsup_{n\to\infty}\sup_{W,\omega}
          \frac{F_Z(f_n(W,\omega))}{F_W(f_n(W,\omega))}\le\sigma .    \tag{9}
$$
这里不要求不同格的剂量逐项形成单调列。确实同 (6)，$A(\mathcal R W,\mathcal S\omega)\ge A(W,\omega)$。由极小性每条负半轨道稠密。下半连续性和沿负半轨道的上盖给 $A$ 在整个乘积上等于同一常数。于是 $F_W(f_n(W,\omega))$ 在紧乘积上单调一致趋于该常数。按 (2)，
$$
      F_W(S f_n(W,\omega))\le
                \sigma F_{\mathcal R W}(f_n(\mathcal R W,\omega)).
$$
右侧的模板序列没有同步移位，故在这里用到了整个乘积极小，或至少要求相对移位前后 $A$ 具有同一连续极限。得到 (9)。例如 $\Omega$ 是周期 $k$ 的有限轨道且 $\mathcal R^k$ 在 $\mathcal K$ 上极小即可。

## 纯几何剂量

还是固定模板，改用 $u_j=b^j T_{a^j}p$，$b>0$。若在一整个紧不变族上有
$$
                   0<c_1\le b^j g_W(a^j)\le C_1<\infty
                                       \qquad(j\in\mathbb Z),
$$
则 (3) 和 (4) 仍成立，取 $\sigma=c/b<1$。为见此，对任一固定 $q$ 用 (1) 连乘，从 $N_W(a^j)\asymp b^{-j}$ 得 $c/b\le\sigma_{\rm old}<1$。现在 $S u_j=(c/b)u_{j+1}$，(5) 如前成立。惟一改变是 (6) 的共同缩放会产生一个因子，需在回返时控制该因子。

若 $\mathcal R$ 在 $\mathcal K$ 极小，可只要求一条轨道的上述正上下盖。取紧斜积轨道闭包
$$
          \overline{\{(\mathcal R^j W,b^j g_W(a^j)):j\in\mathbb Z\}},
           \qquad (U,t)\mapsto(\mathcal R U,t b g_U(a)).
$$
选其非空紧极小不变子集，向第一坐标的投影必为整个 $\mathcal K$。每个纤维至多一点。若同一底点有两个不同正高度，按其比值将极小子集的全部高度同乘该数。所得集合仍极小且与原集合相交，只能相同，这与有界的正最大高度矛盾。故该子集是某个连续正函数 $L(U)$ 的图像，$L(\mathcal R W)=L(W)b g_W(a)$。可用 $N_W(r)=g_W(r)/L(W(r\,\cdot)/g_W(r))$，则 $1/N_W(a^j)=L(W)b^j$，(1) 的固定比数为 $c/b$。全窗同乘 $L(W)$ 不影响所比的两个首根，故前述结论适用。

即使只在紧不变族上有统一双向幂界而不假设极小，向过去回返的单个 $W$ 也能用同样的斜积回返。取 $\mathcal R^{-k_i}W\to W$，沿子列 $b^{-k_i}g_W(a^{-k_i})\to t>0$。斜积中 $(W,t)$ 属于 $(W,1)$ 的负半轨道闭包。按同一列从 $(W,t)$ 出发，有 $(W,t^2)$ 亦在该闭包内。迭代得到全部 $(W,t^m)$ 都在其中。由紧的正上下盖必有 $t=1$。因而可在斜积上用 $1/N_W(a^j)=t b^j$，将底点的高度 $t$ 一并列入单位，(6) 的等号仍成立。

## 边界

本稿允许任意多层固定剂量，前提是剂量与分区的移位相容。任意变动的模板若专门同尺度轨道配合，使相对移位改变极限读数，(9) 的乘积假设未必成立。每层只按一枚点二点读数 $1/g_W(a^j)$ 归一而无第三项 (1) 时，也未证明统一严格序。更一般的非同步空间尺度及非回返终止场仍需处理。

[strict]: ../rank/transfer.md
[local]: ../rank/local.md
[block]: ../rank/block.md
[variance]: ../audit/transfer.md
