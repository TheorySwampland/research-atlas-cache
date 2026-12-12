# 沿 Du Val 曲线的第二 Chern 修正

沿用[秩一原始 Weil 极化](primitive-weil.md)的全部假设，特别是 $Z$ 为 $\mathbf Q$-factorial。只在 $v=L^3$ 充分大时工作，记 $H=\pi^*L$。用 $\Gamma$ 跑过 $Z$ 奇异集的一维不可约分支，在它的一般点横截为 Du Val 奇点，记其极小解消的例外曲线条数为 $r_\Gamma$。本节目标是
$$
 \boxed{\quad B=\sum_\Gamma r_\Gamma (L\Gamma)=O(v^{1/3}),
             \qquad c_2(X)H=O(v^{1/3}).\quad}                \tag{1}
$$
这里的隐常数是绝对的。尤其当 $Z$ 的 Cartier 指数不一致有界时，第一项是加权和，不能直接视为奇点分支总数。

## 横截交数

在 $\Gamma$ 的一般点，解析图为光滑轴与 $\mathbf C^2/G_\Gamma$ 的乘积，其中 $G_\Gamma\subset\operatorname{SL}_2(\mathbf C)$ 为非平凡有限群。事实上[余维二的商图](terminal.md#判据在奇异三维簇上的版本)可在一般点将稳定子线性化，固定轴方向，平凡典范类使行列式为一。一般横截及 $X$ 的拉回给出极小解消。下文的计算可逐个一般横截作，单值群只重排顶点，不改变所用的二次型。用到的 [ADE 对应](https://daigoi.github.io/cDVsing.pdf#page=48) 包括 $A_{r}$ 对应阶 $r+1$ 的循环群，$D_r$ 对应含阶 $2(r-2)$ 循环子群的二元二面体群。

取任一素除子 $P\subset Z$，$P\equiv n L$，$n\ge1$ 为整数。记 $P_X$ 为严格变换。在一张横截曲面上，记例外曲线的负交矩阵为 $C_\Gamma$，即正定 ADE Cartan 矩阵。写 $b_\Gamma(P)$ 为 $\pi^*P-P_X$ 在这些曲线上的系数向量，$s_\Gamma(P)=C_\Gamma b_\Gamma(P)$。后者是严格变换与各条曲线的交数向量，非负整值。对 $\mathbf Q$-Cartier 除子线性扩展 $b$ 的定义，并写
$$
 \mathcal E(P)=\sum_\Gamma
          b_\Gamma(P)^t C_\Gamma b_\Gamma(P)\,(L\Gamma).
$$
这是一个半正定二次型的值，$\mathcal E^{1/2}$ 满足三角不等式。沿一般高次 $L$ 曲面计算，
$$
 HP_X^2=n^2v-\mathcal E(P).                                 \tag{2}
$$
其余映到点的例外除子对该交数无贡献。

## 各素除子的二次型上界

由[原始 Weil 极化的局部正性](primitive-weil.md)和[结式估计](terminal.md#判据在奇异三维簇上的版本)，有一个维数至多一的闭集 $W\subset Z$，使不在 $W\cup Z_{\rm sing}$ 内的曲线在光滑商图上拉回的三维切丛具有最大斜率上界。准确说，若 $f:C\to Z$ 从光滑射影曲线出发，像不在该并内，且只在上述一般商图处遇奇异集，则可在有限覆 $\tau:C'\to C$ 上取所述秩三丛 $E$，满足
$$
 \mu_{\max}(E)\le M\,\deg(\tau)\deg f^* L,\qquad
 M=O(v^{-1/3}).                                             \tag{3}
$$
这里只需使在奇异点上方的局部参数分歧阶被相应群阶整除。可取一个在指定各点有单零点的有理函数，作适当的循环开根并正规化。在小圆盘上映射便能提升至光滑商图，因为穿孔圆盘上的单值群已消去，有限图使提升延拓。取图上切丛的拉回与光滑部分上的原切丛粘合。该向量丛行列式平凡。用这些图上的三维绝对 jet 作同样的粘合，[绝对导数过滤](resultant.md#斜率过大强迫总消失阶)的证明逐字适用。若 (3) 失效，$f(C)$ 会包含在结式高消失阶的投影 $W$ 中。此证法也适用于未包含在任何光滑超平面截面内的曲线。

取 $P_X$ 正规化的光滑解消 $T$，映到 $Z$ 的映射为 $g$。由[导子伴随](weil.md#一零交数与曲面伴随)，
$$
                  K_T\,g^*L\le HP_X^2 .                     \tag{4}
$$
取 $T$ 上从 $Z$ 一般充分高次截面拉回的光滑整曲线 $C\in |k g^*L|$。可令它避开映至点的例外曲线和以下各局部计算中的有限个坏点。它的像不包含在 $W$ 中。与 $Z_{\rm sing}$ 的交在 $C$ 上按不同点计，记为集合 $J$。每个交点在极小解消的横截上至少贡献一次与某条例外曲线的交，故
$$
 |J|\le k\sum_\Gamma\left(\sum_a s_{\Gamma,a}(P)\right)L\Gamma .
                                                                    \tag{5}
$$
这里可在 $P_X$ 上沿一般商轴的有限分支取正规化。解消到正规化的映射在这些分支一般点同构，每个正规化分支在横截上至少计一次，即使若干分支在 $P_X$ 上同点。

在 (3) 中取 $f=g|_C$。微分外积给从 $\tau^*(\det T_T|_C)$ 到 $\bigwedge^2 E$ 的泛非零有理映射。只需在 $\tau^{-1}J$ 上补极点。若分歧阶为 $e$，所需极点至多 $e-1$。确实，在 $T$ 上的一般分支点附近，用局部参数 $(u,w)$ 使 $g^{-1}(Z_{\rm sing})_{\rm red}=(u=0)$ 且 $C$ 与之横截。令 $u=y^e$ 后整个二维小邻域都能提升到商图，理由同前，去掉分支的基本群由一个环生成。新微分外积正则，而参数变换的行列式为 $ey^{e-1}$。限制回曲线即得所述损失。$g$ 在其像上一些光滑点未必浸入，这只会给微分零点。

因 $\mu_{\max}(\bigwedge^2 E)\le2\mu_{\max}(E)$，除去 $\deg(\tau)$ 和 $k$ 后得到
$$
 -K_T\,g^*L\le 2M n v+
       \sum_\Gamma\left(\sum_a s_{\Gamma,a}(P)\right)L\Gamma .
$$
用 (2)、(4) 及 $C_\Gamma$ 的最大特征值至多五（逐行绝对值和），
$$
 \begin{aligned}
 \mathcal E(P)&\le n^2v+2Mnv+
          \sum_\Gamma\left(\sum_a s_{\Gamma,a}(P)\right)L\Gamma,\\
 \sum_a s_{\Gamma,a}(P)
 &\le\tfrac1{10}\sum_a s_{\Gamma,a}(P)^2+\tfrac52 r_\Gamma
 \le\tfrac12 b_\Gamma(P)^t C_\Gamma b_\Gamma(P)+\tfrac52 r_\Gamma .
 \end{aligned}
$$
故 $\mathcal E(P)\le C_1(n^2 v+B)$。对任一有效整 Weil 除子 $D\equiv uL$，按素分解使用三角不等式及 $n\ge1$，
$$
                    \mathcal E(D)\le C_2 u^2(v+B).           \tag{6}
$$
此处未要求 $D$ 的线性系没有固定部分。

## 不变 Taylor 单项式的费用

现在在群阶为 $\ell\ge2$ 的循环横截上，取作用
$(x,y)\mapsto(\xi x,\xi^{-1}y)$，$\xi$ 为本原 $\ell$ 次单位根。令 $i=\lfloor\ell/2\rfloor$，取权
$$
 \alpha=i/\ell,\qquad\beta=1-\alpha,\qquad
 \nu(x^a y^b)=\alpha a+\beta b .
$$
在循环商上这是极小解消的一条例外赋值。可在格 $\mathbf Z^2+\mathbf Z(1,-1)/\ell$ 上将第一象限沿所有 $(j/\ell,1-j/\ell)$ 细分，各相邻向量成格基且和坐标为一，得到光滑 crepant 解消。轴变量的权取零。

记 $N_p=\binom{p+2}{2}$。对 $N_p$ 个循环不变函数，在 $(x,y)$ 方向取从零至 $p$ 阶的全部偏导构成方阵。对每个非零行列式，其 $\nu$ 阶至少为
$$
                 c_0\,\ell\,p^3-C_\ell(p+1)^2               \tag{7}
$$
其中 $c_0>0$ 绝对。函数可带轴变量作系数。按列的多线性展开，先把同一组单项式的各排列合并成其 jet 行列式。任一非零项要用 $N_p$ 个不同的不变单项式；求导付出的总权恰为 $p(p+1)(p+2)/6$。不变性即 $a-b\in\ell\mathbf Z$。

先考虑有界的 $\ell$。权至多 $R$ 的不变单项式数为
$$
                   R^2/(2\ell\alpha\beta)+O_\ell(R+1),
$$
按固定指数 $\ell$ 的格在三角形内计数即得。最小的 $N_p$ 项的权和至少为 $N_p R$ 减去上述计数函数在 $[0,R]$ 的积分。取 $R=p\sqrt{\ell\alpha\beta}$ 得下界
$$
 \tfrac13\sqrt{\ell\alpha\beta}\,p^3-O_\ell((p+1)^2).
$$
因 $\ell\alpha\beta\ge1/2$，减去求导费用后仍有严格正的三次项。

大 $\ell$ 时还应用偏导矩阵的秩。对固定 $j=(a-b)/\ell$，所有相应单项式的 $p$ 阶及以下 jet 在一般点的张成维数至多 $p+1$。确实，它们都是固定单项式乘 $xy$ 的多项式，在该点模极大理想的 $p+1$ 次幂只需 $1,(xy-(xy)_0),\ldots,(xy-(xy)_0)^p$。故非零行列式所选的 $N_p$ 个不同单项式中，对充分大的 $p$，至少一半满足 $|j|\ge p/12$。否则 $|j|<p/12$ 的贡献超过 $(2\lceil p/12\rceil+1)(p+1)$。这些单项式的权各至少 $\ell p/36$，因为 $\min(\alpha,\beta)\ge1/3$。因此减去求导费用后，对所有充分大的 $\ell$ 一致保留 $\gtrsim\ell p^3$。再对剩下有限个 $\ell$ 用上一段证明的严格性，得 (7)。所述展开可以按赋值截断为有限和，每个固定权以下只有有限多个单项式。

## 三维行列式沿一般商轴的消失

由 (1) 所需的[很一般点 Seshadri 下界](primitive-weil.md#结论)，取充分可除的 $a\to\infty$，$q=\lfloor b a v^{1/3}/2\rfloor$，则 $aL$ 在某个光滑点分离 $q$ 阶 jet。与[两点行列式](resultant.md#两点-jet-行列式)相同，这由该点吹起和消没得到。令 $N=\binom{q+3}{3}$。取 $N$ 个截面在单点的全 $q$ 阶 jet 行列式，使其不恒为零。$K_Z\sim0$，故该行列式给出有效 Cartier 除子
$$
                  D\sim a N L,\qquad u=aN .
$$
在商图使用不变的局部线丛标架，即从底上 Cartier 线丛的标架拉回。图在余维一 étale，典范平凡化的拉回为单位乘坐标体积形式，所以计算消失阶时可直接取所有坐标偏导。换标架只使行列式乘单位。

在一般 $\Gamma$ 上，从 $G_\Gamma$ 取阶 $\ell\gtrsim r_\Gamma$ 的循环子群。对 $A,D$ 型由上述群分类可见，三个 $E$ 型只需阶二子群。按轴方向的偏导阶 $j=0,\ldots,q$ 分块作行列式展开。每个块的横向阶至多 $p=q-j$，由 (7)，整个行列式在上述赋值的消失阶至少为
$$
 c_0\ell\sum_{p=0}^q p^3-O_\ell((q+1)^3)
        \ge c_1 r_\Gamma q^4                               \tag{8}
$$
对给定对象取充分大的 $a$ 即可，$c_1>0$ 绝对。因轴方向偏导保持不变性和横向权，分块不产生额外费用。

从循环商到整个商的有限映射在余维一 étale。该赋值下降后仍是极小解消的一条例外素赋值。确实，有限 crepant 覆盖下的对数差异满足 $1=e A_{\rm down}$，$e$ 是赋值分歧指数，上面的 $1$ 是循环商的 crepant 素除子的对数差异。下面为 canonical 且 Gorenstein，故 $A_{\rm down}\ge1$，只可能 $e=A_{\rm down}=1$。这条公式也可在提取下面赋值的模型上取有限扩张的正规化，在一般除子点用分歧公式得到。Du Val 曲面的每个 crepant 素除子已经出现在极小解消上，因为在光滑解消之后继续吹起的差异为正。因此 (8) 就是 $b_\Gamma(D)$ 的某个坐标的下界。

对 ADE 阶数 $r$ 有 $\max_j(C^{-1})_{jj}\lesssim r$。例如 $A_r$ 根系的第 $j$ 个基本权平方范数为 $j(r+1-j)/(r+1)$，$D_r$ 的基本权由前 $j\le r-2$ 个单位向量之和及两个半整数权给出，平方范数为 $j$ 或 $r/4$，其余三个矩阵阶有界。于是对正定型用 Cauchy–Schwarz，
$$
 b_\Gamma(D)^t C_\Gamma b_\Gamma(D)
 \ge \frac{\max_j b_{\Gamma,j}(D)^2}{\max_j(C_\Gamma^{-1})_{jj}}
 \gtrsim r_\Gamma q^8.
$$
相加并与 (6) 比较得
$$
 c_2' q^8 B\le C_2(aN)^2(v+B).
$$
让 $a\to\infty$，$q/a\asymp v^{1/3}$，得 $v^{2/3} B\lesssim v+B$。对于充分大的 $v$，吸收右边的 $B$，即得 (1) 的第一项。

## Chern 数的比较

在充分高次 $kL$ 的一般曲面 $S$ 和其在 $X$ 上的极小解消 $\widetilde S$ 上用法丛列。两边由法线贡献的项都是 $-(kL)^3$，因为 $K_Z$ 平凡且解消 crepant。剩下的差就是光滑曲面的 Euler 数与曲面有理 Euler 数之差。每个横截奇点用例外树的 Euler 数 $r_\Gamma+1$ 取代 $1/|G_\Gamma|$，参见[商曲面局部 Chern 数公式](https://doi.org/10.1007/s40879-025-00809-w)。因此
$$
 c_2(X)H-\widehat c_2(T_Z)L
   =\sum_\Gamma(r_\Gamma+1-|G_\Gamma|^{-1})(L\Gamma)
   \le2B .
$$
再用[原始 Weil 极化的式 (2)](primitive-weil.md#结论) 得 (1)。这个证明仅控制来自曲线中心的数值。孤立奇点及其上方的例外除子不被一般极化曲面切到，不能由此直接计数。
