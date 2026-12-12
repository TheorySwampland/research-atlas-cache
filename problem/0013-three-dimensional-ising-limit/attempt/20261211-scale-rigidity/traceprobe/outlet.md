# 盘外单磁点在全部开模幂上的远荷极限

取同题真实增广单位开盘的代数 $\mathcal M$，真空为 $\Omega$，模算子和模共轭为 $\Delta,J$，$K(r)$ 是任一实际磁切线的二点，$K(1)=1$，$g(r)=\sqrt{K(r)}$。沿用 02 [盘外远荷 (1)、(4)][dual]、03 [垂直面 (1)–(2)][vertical]与[磁荷 (1)–(5)][charge]的候选前提，特别使用 03 的 (2a)。另用 t16x [有界算子的欧氏替身 (2)][substitute]、[楔与盘 (1)–(5)][wedge]，以及 t13s [有号远端 (2)–(3)][signed]。这里只用一枚真实盘，不把增广盘换成单磁类空波的辛补，后者有 02 [质量分箱障碍 (1)–(3)][obstruction]。

## 结论

$X(0,\mathbf x)\Omega$ 表零时磁点的真空波。以下模幂在实点上的值按实光滑概率窗缩小的二次极限定义。$z$ 是[盘外远荷][dual]的四分之一模向量，也是[03 磁荷][charge]对应的 $v_l$。对每个 $I\Subset(0,1/2)$ 存在 $C_I,\nu>0$，使任意 $p\in I$、单位水平向量 $n$ 和 $R$ 充分大时
$$
 \boxed{\qquad
      \left\|\Delta^{-p}\frac{X(0,R n)\Omega}{K(R)}
                               -\Delta^{1/4-p} z\right\|
                      \le C_I R^{-\nu}.
             \qquad}                                               \tag{1}
$$
$\nu$ 可在上述紧段间共用，常数允许依赖紧段。各项均对实际切线一致。每边再作用任意固定次 $\log\Delta$ 也成立。这里的增强是实际**远点**在开半带上的范数逼近，03 的 (3) 已给极限向量本身在相应模域内。没有取两个端点。

## 带小算子范数的逼近

先取平面上非负光滑概率窗 $\rho_R$，支在半径 $R^{-2}$、中心 $R n$ 的小圆内，由同一固定形状平移伸缩得到。置
$$
     Y_R=\int\rho_R(x)\,\frac{X(0,x)}{K(|x|)}\,d^2x .
$$
它是实盘外乘法，二次范数至多 $C R^{4\beta}$，且有相应的次高斯尾，$\beta<3/4$ 为磁滑动上幂。允许先将它逐值截到 $[-R^8,R^8]$，所得有界算子记为 $\widehat Y_R$。在普通二次范数及 $\Delta^{-1/2}$ 图范数中所付代价都快于任意逆幂，因为盘外自伴乘法的这两个端点范数相等。

记 $l(A)=\ell(W_A)$ 为 03 磁荷稿的局域泛函，$W_A$ 为[欧氏替身][substitute]，只读固定半径体盒。对任意 $N$ 存在 $B_R\in\mathcal M'$ 使
$$
 \begin{split}
    \|B_R\|&\le C_N R^{-\nu},\\
    |\omega(A Y_R)-l(A)-\omega(A B_R)|
                &\le C_N R^{-N}\|A\|,\qquad A\in\mathcal M .        \tag{2}
 \end{split}
$$
为证，令 $d=R^\lambda$，$\lambda>0$ 固定且充分小。在读体立方 $Q_{32d}$ 的资料上，[有号远端 (2)–(3)][signed]给任意可积 $U$ 以
$$
      |E[U Y_R]-\ell(U)|
              \le C g(d)^{-1}(d/R)^\epsilon E|U|
              \le C R^{-\nu} E|U|.
$$
取 $\lambda$ 使 $\nu=\epsilon(1-\lambda)-\lambda\beta>0$，可再缩小。对面窗可先作薄带逼近，格上远站逐点乘正权再求和，误差不依赖宽度。将该差泛函限到 $Q_{16d}\setminus\overline Q_{9d}$，有绝对值至多 $C R^{-\nu}$ 的密度 $F$。由[开壳分隔][shell]，$E[U F]$ 仍给出 $Q_d$ 内任意 $U$ 的同一差，$\ell$ 一侧可先用实远窗再取极限。

又有 $\omega(A Y_R)=E[W_A Y_R]$。在替身公式中，给定面片外的 $m=(e,c)$，$Y_R$ 只读 $m$，故直接乘进真空配对即可；由截断延至本窗。因而对 $F$ 用[磁荷稿 (2a)][charge]，其中的长度取 $d$，精度幂取大于 $N/\lambda$，即得 (2)。$B_R$ 可取自伴，因 $l$ 和另外一项都厄米。特别这里没有由单次小的局域泛函误差直接推断端点图范数小。

## 开半带插值

用[磁荷稿 (2)][charge]取自伴 $C_R\in\mathcal M'$，$\|C_R\|\le C_N R^\beta$，使 $\omega(A C_R)$ 逼近 $l(A)$ 至同一 $C_N R^{-N}\|A\|$。令 $D_R=\widehat Y_R-B_R-C_R$。由该稿 (4)，
$$
 \begin{split}
       &\|D_R\|\le C_N R^8,\qquad
       \|\Delta^{-1/4}D_R\Omega\|^2
            \le \|D_R\|\sup_{\|A\|\le1}|\omega(A D_R)|
            \le C_N R^{8-N},\\
       &\|D_R\Omega\|=\|\Delta^{-1/2}D_R\Omega\|\le C_N R^8 .
 \end{split}
$$
给定开半带内的紧段和所需余幂，先选 $N$ 足够大，再插值即给同一余幂。对 $C_R,C_{2R},\ldots$ 的相邻差也成立，故按二幂求和，
$$
      \|\Delta^{-p} C_R\Omega-\Delta^{1/4-p}z\|
                           \le C_I R^{-\nu} .
$$
具体在 $p=1/4$ 由[磁荷稿 (3)][charge]的唯一性识别极限，在其它 $p$ 用闭图。$B_R$ 本身由 (2) 和两端点插值付 $C_I R^{-\nu}$。这就证明以 $Y_R$ 代替归一点波的 (1)。在 $p=1/4$，按 02 [盘外稿 (5)–(6)][dual]及[原格远点 (1)][remote]，取两份远窗差的估计只用两窗各自总质量和支撑距离，故所得 $z$ 与 02 的相同。也可把 $\rho_R$ 换成其固定比例宽度的远窗，(2) 与插值照旧，直接按 02 的定义识别。

## 楔比较去窗

若盘或楔 $\mathcal M_1\subset\mathcal M_2$，有
$$
                \|\Delta_1^{-p}v\|\le\|\Delta_2^{-p}v\|,
                       \qquad 0<p<1/2 .                            \tag{3}
$$
确实 Tomita 图包含给[盘外稿 (4)][dual]的每个预解二次型次序，将权改成 $c^{2p-1}\sin(2\pi p)/\pi$ 积分即得。特别可在负幂作用之后取极限，定义由较大者到较小者模向量的收缩。

取包含单位盘的楔 $\mathbf x\cdot n<2-|t|$。对其补楔上的点，按[楔模公式][wedge]，$\Delta_W^{-p}$ 就是在以 $2n$ 为轴的推进中转虚角 $2\pi p$。所以 $|x-Rn|\le R/4$ 时，
$$
     \|\Delta_W^{-p} X(0,x)\Omega\|\le C_I g(R),\qquad
     \|\partial_{x_i}\Delta_W^{-p} X(0,x)\Omega\|
                               \le C_I g(R)/R .
$$
事实上转后是虚时间 $(x\cdot n-2)\sin(2\pi p)$ 的点波，加实空间平移，求导按正能谱锥付逆高度。可直接在实面窗上先用该公式，再按右端的范数连续性取点。用 (3)，以及二点对数斜率上盖，换成盘时由 $Y_R$ 到归一化点波的误差至多 $C_I R^{-3}/g(R)$。缩小 $\nu$ 即得 (1)。各次对数矩由两侧稍大紧段的指数余量支付。

## 水平推进

以 $U(a)$ 表沿固定水平单位向量的 Lorentz 推进，实参数 $a$。对任意固定 $A_0$，
$$
   \sup_{|a|\le A_0}
     \left\|\Delta^{-p}U(a)\frac{X(0,Rn)\Omega}{K(R)}
                         -\Delta^{1/4-p}z\right\|
                           \le C_{I,A_0} R^{-\nu} .                \tag{4}
$$
这里 $n$ 可取任意水平方向。取 $s>e^{A_0}$，则逆推进后的单位菱形含于半径 $s$ 的同心菱形，因两个光锥顶点都在其内。以 $\Delta_s,z_s$ 记大盘数据。由 (3) 有收缩
$$
          C_{a,p}\colon\Delta_s^{-p}v\longmapsto
                                           \Delta^{-p}U(a)v .
$$
对大盘按固定倍率换元使用 (1)，所得极限为 $C_{a,p}\Delta_s^{1/4-p} z_s$，与 $n$ 无关。为识别它，只需把 $n$ 取成**垂直推进轴**的水平单位向量。该实点不被推进移动，因而极限为 $\Delta^{1/4-p}z$。点波相等可先用该点附近的小实时间空窗，分别在两枚盘的外侧取楔。虚推进后这些波对位置及时刻都范数连续，故光滑时空窗、锐面窗和推进后的锐面窗给同一极限。这也证明 (4) 在全固定参数段一致。

[dual]: ../../20261211-ising-c4-02-entropy/front/dual.md
[remote]: ../../20261211-ising-c4-02-entropy/front/remote.md
[charge]: ../../20261211-ising-c4-03-even-channel/charge.md
[vertical]: ../../20261211-ising-c4-03-even-channel/vertical.md
[substitute]: ../../20261211-ising-kac-fold/modular/selection.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[signed]: ../../20261211-tangent-uniqueness/transport/charge.md
[shell]: ../../20261211-tangent-uniqueness/box/markov.md
[obstruction]: ../../20261211-ising-c4-02-entropy/isolate/exterior.md
