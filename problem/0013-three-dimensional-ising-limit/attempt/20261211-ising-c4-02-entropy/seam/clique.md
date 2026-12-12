# 只靠非邻接对消去全部近邻项

ising-c4-02，Lacia。这里加强 [二点扣除](subtract.md)。由局部图的团做多点修正，在所有给定的精度下保持次模。它容许近邻条件互信息任意发散。强星逼近仍可在各参数固定后把 [三角间隙](split.md) 取得任意小。实际 Ising 尚缺下文的**非邻接**条件互信息界。

## 一般次模引理

给定局部有限可数图，最大度数 $D<\infty$，记 $N_i$ 为点 $i$ 的开邻域（相邻点集）。$s$ 为有限点集上的次模函数，$s(\varnothing)=0$，例如 [相对边际乘积的负熵](split.md#有限的熵差)。不交的有限集 $X,Y,Z$ 上记
$$
 H_s(X,Y;Z)=s(ZX)+s(ZY)-s(Z)-s(ZXY)\ge0 .
$$
连写表示并。取
$$
  M=\sup_i\ \sup_{\substack{Z\subset N_i\\ F\cap(N_i\cup\{i\})=\varnothing}}
                       H_s(i,F;Z).                                  \tag{1}
$$
这里只取有限的 $F$。对分裂调节，$M\le C/g$，因为 $H_s(i,F;Z)=I(A_i:A_{ZF})-I(A_i:A_Z)$。这里实际需要 $M$ 比 $1/g$ 小的界。

**引理。** 当 $M<\infty$，存在同样保持全部图和态对称性的次模函数 $s^\flat$，使
$$
 \begin{cases}
 H_{s^\flat}(i,j;Z)=H_s(i,j;Z), &i,j\text{ 不相邻},\\
 0\le H_{s^\flat}(i,j;Z)\le 2(2+3^D)M, &i,j\text{ 相邻}.
 \end{cases}                                                        \tag{2}
$$
修正是图中团上的有限体项。若 $s$ 的单点增量绝对值有一致上界，$s^\flat$ 也有，常数可依赖调节。还可把 (1) 换成
$$
                    M_*=\sup_i\sum_{j\notin N_i\cup\{i\}}
                                     \sup_Z H_s(i,j;Z),              \tag{3}
$$
因为按链式法则 $M\le M_*$。

**证明。** 对不相邻的 $i,j$ 和任意给定 $Z$，先把 $Z$ 拆为 $Z_0=Z\cap N_i$ 及 $F=Z\setminus Z_0$。由链式法则，
$$
           H_s(i,j;Z)\le H_s(i,Fj;Z_0)\le M .
$$
对一对相邻的 $i,j$，有恒等式
$$
 H_s(i,j;Z_0F)-H_s(i,j;Z_0)
             =H_s(i,F;Z_0j)-H_s(i,F;Z_0).
$$
右边绝对值至多 $M$，因为 $Z_0j\subset N_i$。交换 $i,j$，再从 $Z_0$ 中剔除不邻 $j$ 的点。因此
$$
 |H_s(i,j;Z)-H_s(i,j;Z\cap N_i\cap N_j)|\le2M .                    \tag{4}
$$

把 $s(A)=\sum_{L\subset A}m(L)$ 作子集 Möbius 展开。删去所有 $|L|\ge2$ 且 $L$ 是团的项，得 $s_0$。非邻接对的混合差不变。相邻对的已删项只依赖共同邻域，故 (4) 对 $s_0$ 继续成立。对 $C=Z\cap N_i\cap N_j$，
$$
       H_{s_0}(i,j;C)=-\!\!\sum_{\substack{T\subset C\\Tij\text{ 非团}}}m(Tij).
$$
每个非团 $L=Tij$ 中存在不相邻的 $a,b$。由 Möbius 反演，$m(L)$ 是 $H_s(a,b;B)$ 在 $B\subset L\setminus\{a,b\}$ 上带符号的交错和，所以 $|m(L)|\le 2^{|T|}M$。右侧总绝对值至多 $3^D M$。配合 (4)，对相邻对有 $|H_{s_0}(i,j;Z)|\le(2+3^D)M$。令
$$
          s^\flat(A)=s_0(A)-(2+3^D)M\,\#\{\text{两端均在 } A\text{ 的边}\},
$$
便得 (2)。混合差逐对非负蕴含次模。单点增量界来自单点只参与至多 $2^D$ 个团，团系数只用原函数的至多 $D+1$ 个点的值。这证明引理。若 $M=0$，全部修正后混合差为零。

## 用于切盘

固定一份 [双曲网格](mesh.md)，把 $d(i,j)\le b\delta$ 定为邻接，$b$ 是足够大的固定常数，使所有闭面相交的标记点对都是邻接对。双曲网格的正则性保证 $D$ 有统一上界。取 $s=\mathfrak s$ 为 [分裂稿 (2)](split.md)，$s^\flat$ 如上。它是对称的局部修正，在所有不相邻对上和真实差完全一致。[近邻稿 (2)](subtract.md#真实四角的保留) 的证明可直接使用，筛掉每次交换的 $X,Y$ 中离对边 $b\delta$ 以内的点，代数目标不变。先在 $s^\flat$ 上排序，再以真实剩余互信息差逼近四角。

记 $J^\flat_\beta$ 为这一修正的 [圆盘 Jensen 缺口](disk.md)。下面给一个可以在**任意小** $g$ 上使用的充分条件。取 $t>0,\beta>0$ 固定，$r=\log((1-\eta)t e^\beta/h)$，$C=\beta+1$。对不相邻点对，令 $B_{ij}$ 上界
$$
           I(A_i:A_{D_R j})-I(A_i:A_{D_R})                           \tag{5}
$$
在 $|R-r|\le C$、同一开双曲盘 $D_R$ 的边界同时经过 $i,j$ 时的值。若无这样的盘，可设为零。这里上界可取本质上确界。对相邻点对令 $B_{ij}=2(2+3^D)M$。则
$$
  J^\flat_\beta
      \le C_\beta\lambda e^{-r}\,
        \mathbf E_*\!\sum_{d(i,j)\le 2r+2C,\ j\ne i}
                            \sinh(d(i,j)/2)\, B_{ij}.                \tag{6}
$$

实际 [切盘稿 (4)–(6)](palm.md) 只用单点增量及它的跳跃，所以一般次模情形将 $I-w$ 换为 $H_{s^\flat}$ 即可。由 [圆盘稿 (3)](disk.md)，$J^\flat_\beta$ 受常数倍的 $|R-r|\le C$ 内 $v\nu^\flat(dv)$ 支配。用 $x=\sinh R$，$y=\sinh(d/2)$。在该带有 $dR\le C_\beta e^{-r}dx$，$z_R/\sinh R\le1$，且
$$
     \int_{\max(y,\sinh(r-C))}^{\sinh(r+C)}
                                \frac{dx}{\sqrt{x^2-y^2}}\le C_\beta
$$
在非空时一致成立，直接用 $\operatorname{arcosh}(x/y)$ 计算。代入 [切盘稿 (6)](palm.md) 得 (6)，包括 $d$ 靠近 $2r$ 的平方根端点。

## 充分的非邻接衰减

对每个固定的充分小 $\delta$，令 $h\to0$，可取 $\eta=\sqrt\delta$。假设以下两界对每个 $h$ 及任意小的同时合格 $g$ 成立，容许 $g$ 沿列趋零。

* (1) 中的 $M=o_\delta(h^{-1})$。这里下标表示先固定 $\delta$，再送 $h\to0$。
* 对 $m\le d(i,j)<m+1$ 的非邻接对，(5) 可取 $B_{ij}\le e^{-m}b_\delta(m)$，其中 $\lim_{m\to\infty} b_\delta(m)=0$，并对固定 $\delta$ 及所有 $h,g$ 一致。

则 (A) 成立。确实 (6) 的邻接部分为 $O_\delta(hM)=o_\delta(1)$。固定 $\delta$，每个单位宽度带内点数至多 $C_\delta e^m$，所以其余部分至多
$$
 C_{\delta,\beta}\,e^{-r}
             \sum_{0\le m\le 2r+2C}e^{m/2}b_\delta(m)=o_\delta(1).
$$
先固定 $\delta$ 把上界压低，再按慢对角送 $\delta\downarrow0$，在每个 $h,\delta$ 上把 $g$ 取得足够小以同时满足 [模图逼近](split.md#只看切盘的一根)，即可应用 [单盘条件](limit.md)。这里并不要求固定 $\delta$ 时的目标网已有模图极限，几何部分只在最后满足 $\delta=o(\eta)$ 的对角列上使用。

尤其，若任意给定有限 $Z$ 下的不邻接对都满足
$$
                  H_s(i,j;Z)\le C_\delta e^{-(1+\epsilon_\delta)d(i,j)}
                            \qquad(\epsilon_\delta>0),              \tag{7}
$$
则 (3) 给 $M=O_\delta(1)$，同时第二项成立。该条件比上面两项强，优点是只涉及一个远距幂次界。配对的**无条件**互信息幂次界不代替 (7)。本页没有从临界 Ising 证明 (7) 或上述两项。
