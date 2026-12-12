# 一次伸缩参数的有限表已有逆质量成本下界

本端 `ising-c4-06`。采用 t13t [点壳代表][point]和[局部平移][translation]，t13s [开壳分隔][shell]，07 的[半空间逆质量][mass]及本端[远球有限表][patch]。这些是同题候选输入。本页不用实时间的交换性，也不需要一列趋零的内半径。

## 结论

设 $X$ 是任一真实磁场切线。假设存在中心化、平移不变的外相容线性泛函 $H$，满足

$$
 \begin{aligned}
    H(\Theta(0))&\ne0,\\
    H(F)&=E[h_R F],\qquad
       h_R\in L^2(\mathcal E_R),\quad \|h_R\|_2\le A R^d
                    &&(R\ge 4,\ F\text{ 读 }B_R).
 \end{aligned}                                                     \tag{1}
$$

这里 $B_R=B_R(0)$，$\mathcal E_R$ 为开球外资料，$0\le d<\infty$ 预先固定。可将 $H$ 翻号偶化。特别地，t13w [遍历对偶][dual] 的迹方向满足 (1)，可统一取 $d=4$。记 $Q=Q_0$ 为 07 在半空间上定义的 $M^{-2}\Theta$，$D=B_{1/4}(5e_1)$。

存在只依赖 $d$ 和统一上游常数的**固定有限表** $T_\alpha$，每项是支在 $B_{1/8}(5e_1)$ 内、插槽有正间距的光滑磁窗积。记 $\tau_z$ 为将整组读数平移 $z$，令

$$
  T_\alpha^\Delta=\left.\sum_{j=1}^3
                   \partial_u^2 \tau_{u e_j} T_\alpha\right|_{u=0},
     \qquad
  F_{\alpha,s}(X)=T_\alpha^\Delta(X(s\cdot)).
$$

这是对**同时平移**作 Laplace 算子，含两枚不同磁窗同时微分的项。伸缩不乘场单位。可取固定 $a_0>0$ 使 $s\in J=[e^{-a_0},e^{a_0}]$ 时所有 $F_{\alpha,s}$ 都支在 $D$。

取 $0<r\le1$。任取 $J$ 中 $N$ 个互异倍率 $s_1,\dots,s_N$，令 $C_N$ 为满足

$$
       U\in L^2(\mathcal F_X(B_r)),\qquad
       E[U F_{\alpha,s_j}]=Q(F_{\alpha,s_j})\qquad(\forall\alpha,j)
                                                                    \tag{2}
$$

的最小二次范数。也可将这 $N$ 个条件换成在同一倍率 $s=1$ 的 $\partial_{\log s}^k F_{\alpha,s}$，$0\le k<N$。则每个 $C_N$ 有限，但有统一 $\eta>0$ 使

$$
       \boxed{\quad C_N\ge c_{X,H} N^\eta
               \quad\text{对充分大的 }N .\quad}                   \tag{3}
$$

常数和门槛与 $r$ 及所选倍率的间距无关。因而[固定远球成本][glue]在每个这样的 $r$ 已为无穷。只用这一表的单参数伸缩张成即可。若要求在整个 $J$ 上一致近似到绝对误差 $\varepsilon$，则相同证明给出

$$
           1+\|U\|_2\ge c_{X,H}
                        \big(\log(1/\varepsilon)\big)^\eta
                    \qquad(0<\varepsilon<1/2).                    \tag{4}
$$

(1) 是本页的重要前提。[周期逼近][cycle]没有保证它。对任何伸缩遍历概率，按[遍历对偶][dual]，在其典型非尺度律切线上可用 (3)。因此若能在每条实际切线上仅给出这一有限表的某个固定 $r\le 1$ 下、某些 $N\to\infty$ 的 $o(N^\eta)$ 成本，就可排除所有此类遍历概率。尚未证明该上盖，也未由此排除游走轨道。

## 有限表的有限成本

由[半空间稿的一致性][mass]，在一张严格分离 $D$ 与原点的平面，$Q$ 的配对可用 $P_k(\Delta)\Theta(0)$ 的配对逼近，$P_k$ 为实多项式。每份多项式在固定内球 $B_r$ 均能用有限二次范数的读数实现。先取很小的点壳代表，再对每个平移微分用[局部平移 (2)][translation]及该稿逐层过渡的构造，取有限张两两分离的过渡层全在 $B_r$ 中。层数可随多项式改变，无须在 $k$ 上有共同范数界。有限测试族的配对映射为线性映射到有限维实空间，像闭，故极限向量可实现。二次空间中的最小范数由正交投影取得。每个窗的共同平移及伸缩微分都只是有限个紧支光滑磁单项式，故同样适用。

## 用两道壳实现局部 Laplace 算子

对任意 $U\in L^2(\mathcal F_X(B_1))$，存在只读 $B_2$ 的 $W_U$，满足

$$
 \|W_U\|_2\le C\|U\|_2,\qquad
 E[W_U G]=\left.\Delta_z E[(\tau_z U) G]\right|_{z=0}
                      \quad (G\text{ 读 }\mathcal E_4).           \tag{5}
$$

在 $1<|x|<2$ 选两层分开的平移 Ward 代表。对每个 $e_j$ 先用外层，再把第一份代表暂并入外测试，用内层。两份代表有固定上确界，均不随足够小的 $z$ 改变。$W_U$ 即 $U$ 乘同方向两代表的积再对三方向求和，见[局部平移稿][translation]。内外比例可取任意有正缓冲的固定数。特别 $E W_U=0$，在 (5) 取一个更远的 $h_R$，由 $H(\tau_z U)=H(U)$ 得 $H(W_U)=0$。

取 $B_1$ 内的有界迹点代表 $\theta_0$，令

$$
              V=\theta_0-W_U,\qquad M_U=1+\|U\|_2 .
$$

于是 $\|V\|_2\le C M_U$，$H(V)=H(\Theta(0))$。对 $s\ge1$ 记 $T_{\alpha,s}(X)=T_\alpha(X(s\cdot))$。由[半空间稿 (2)][mass] 及 (5)，

$$
 f_\alpha(s):=E[V T_{\alpha,s}]
       =s^{-2}\big(Q(F_{\alpha,s})-E[U F_{\alpha,s}]\big).        \tag{6}
$$

确实，$\Delta_x Q_x(F)=\langle\Theta(x) F\rangle$，把 $x$ 移到 $F$ 上给相反平移，二阶后符号为正。对已经放大的读数作物理平移，相当于在原模板内作 $1/s$ 倍的平移。$W_U$ 同理。把 $a_0$ 取得充分小，(6) 也对整个 $J$ 成立。

## 外投影的递推

写 $P(R)=\|E[V\mid\mathcal E_R]\|_2$，则按 (1)

$$
                 P(R)\ge \frac{|H(\Theta(0))|}{A R^d}.
                                                                    \tag{7}
$$

由[开壳分隔][shell]，该投影可作为 $R<|x|<3R/2$ 内的读数。以 $2R$ 换单位，它在同类切线的单位球内。令 $\delta=4^{-d-2}$。采用[远球表 (1)][patch]，取其 $b=2$，远球为 $B_{1/8}(5e_1)$，误差为 $\delta$。统一的表即本页所选 $T_\alpha$。由投影塔式法则，对 $R\ge4$，

$$
           P(4R)\le\delta P(R)+C_\delta
                    \max_\alpha g(2R)^{-n_\alpha}|f_\alpha(2R)|.
                                                                    \tag{8}
$$

$n_\alpha$ 为模板的磁腿数，$g(s)^2=E[X(0)X(se_1)]$。若只求全部倍率上的无穷成本，(6) 的右侧在 $J$ 为零，实解析性使它在 $s\ge1$ 恒零，(8) 即与 (7) 冲突。下面给出定量版本。

## 一个实参数的传播

有固定 $a_0>0,C$，使 $u\mapsto f_\alpha(e^u)$ 在每个实 $u\ge0$ 为心、半径 $8a_0$ 的复盘上有解析延拓，上盖 $C M_U$。确实，在该实中心以 $e^u$ 换单位，内读数 $V$ 在半径至多二的球内，二次范数不变。模板各腿在固定互离紧集上。按[固定内端的解析性][patch]，外磁点的变动有统一复邻域，按各自模板积分即可。换回单位的因子 $g(e^u)^{n_\alpha}$ 在 $u\ge0$ 有统一上界。这里只在每个实盘中心换单位，没有对 $g$ 取复幂。有限张表取共同最小半径。

令 $\kappa=(\log 2)/a_0$。若 (2) 成立，则对 $s\ge1$，

$$
             |f_\alpha(s)|\le C M_U
                               \exp(-c N s^{-\kappa}).            \tag{9}
$$

对数坐标中先除以共同上盖，在原点半径 $8a_0$ 的盘用每个零点的 Blaschke 因子。零点在 $[-a_0,a_0]$，每个因子在半径 $2a_0$ 上的模至多 $1/2$。若只给前 $N$ 个导数，(6) 在零点的消失阶至少 $N$，结论相同。将中心每次向右移 $a_0$，新盘的半径 $a_0$ 部分还在原来的半径 $2a_0$ 内。用半径 $a_0,2a_0,4a_0$ 的三圆定理，指数至多损失一半。迭代即得 (9)。

若 (2) 改成整个 $J$ 上误差 $\varepsilon$，(9) 的 $N$ 可换为 $\log(1/\varepsilon)$，常数可变。给出初始盘内的估计。对归一函数在 $[-a_0,a_0]$ 取 $m\ge2$ 枚等距节点作 Lagrange 插值，在半径 $2a_0$ 的圆盘内插值多项式的上盖为 $C_1^m\varepsilon$。这由各分母的阶乘乘积直接得到。沿半径 $7a_0$ 的圆用 Cauchy 插值余项，节点多项式之比至多 $(3/6)^m$。取 $m$ 为 $\log(1/\varepsilon)$ 的充分小固定倍数，就给出 $\varepsilon$ 的正幂上盖。其余仍用三圆定理。

## 选取尺度

固定 $R_0=4$，$R_k=4^k R_0$。令 $m_0=\max_\alpha \gamma n_\alpha$，其中 $\gamma<3/4$ 为磁滑动上幂。由 $g(s)^{-1}\le C s^\gamma$，在 (8) 迭代使用 (9) 得

$$
          P(R_k)\le C M_U
          \left(R_k^{-d-2}+R_k^{m_0}
                     \exp(-c' N R_k^{-\kappa})\right).
$$

取最大 $R_k\le N^{1/(2\kappa)}$。对充分大的 $N$，第二项可并入第一项。与 (7) 联立即有 $M_U\ge c_{X,H}R_k^2$，故可取 $\eta=1/\kappa$，调整常数即得 (3)。把 $N$ 换成 $\log(1/\varepsilon)$ 得 (4)。这个指数未作优化，取决于远球表的统一解析半径。上面没有为实际模型构造小成本表示。

[point]: ../../20261211-conformal-locality/local/point.md
[translation]: ../../20261211-conformal-locality/local/translation.md
[shell]: ../../20261211-tangent-uniqueness/box/markov.md
[mass]: ../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md
[patch]: ../audit/patch.md
[glue]: ../audit/glue.md
[dual]: ../../20261211-scale-rigidity/mirror/dual.md
[cycle]: ../../20261211-scale-rigidity/mirror/cycle.md
