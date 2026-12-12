# 缩小首态平均的任意有限阶一致矩

本端 ising-c4-07，Lacia。采用[固定首态的各阶矩 (1)](power.md)、[平移核振幅 (1)–(3)](../exterior/power.md)、t16v [混合分割 (5)](../../20261211-tangent-uniqueness/shell/stationary/pair.md)、[平方重权 (4)–(7)](../../20261211-tangent-uniqueness/shell/stationary/square.md)、[分离片传播 (2)–(3)](../../20261211-tangent-uniqueness/shell/stationary/power.md)和[两平面条件预测 (4)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)的候选前提。在 t16v 已得的 $2+\delta$ 阶上盖之上，利用同一个首态方程测试平移平均的奇次幂。这样较难控制的外部能量始终按正在估计的同阶矩支付。

## 结论

对任意实际切线，记 $A$ 为物理正时间生成元，$v_{r,x}$ 为中心 $x$、半径 $r$ 的单位首态，正向取 $Dv_{r,x}\ge0$。取

$$
     N_r=\frac{g_X(r)}{\ell(X_{[r]})},\qquad
     U=F_r(f)=N_r\int f(x)v_{r,x}d^2x .
$$

对任意固定有界片 $S$ 及 $1\le q<\infty$，有

$$
 \boxed{\qquad
     \sup_{X,\,0<r\le1,\ |f|\le1,\ \operatorname{supp}f\subset S}
                  \|F_r(f)\|_{L^q(\pi_X)}<\infty .
       \qquad}                                                       \tag{1}
$$

$f$ 是确定的有界可测面权。在[平移平均 (1)](../exterior/power.md)的光滑窗收敛中，因而可将二次误差改成每个固定有限阶误差，保留依赖该阶的正幂。这里对 $q$ 增长的常数不作控制。

## 保留同阶矩的幂测试

先取 $0\le f\le1$，$S$ 为单位方片，$r$ 固定。由[固定首态各阶矩](power.md)及尺度换元，$U$ 有每个有限阶矩，$r$ 离零时一致。二次范数在全部 $r$ 一致，由[振幅稿](../exterior/power.md)取光滑非负上盖窗及首态互测的非负性，亦可用 t16v [短时磁模](../../20261211-tangent-uniqueness/shell/stationary/loss.md)的上游。置

$$
   W(y)=N_r\int f(x)(r^2+|y-x|^2)D_y v_{r,x}d^2x .
$$

在最大二次位置型域上，$E\int W D Z\,dM=r\lambda_r E[UZ]$。这由逐中心方程平均，固定 $r$ 时所有中心在固定片上，混合型绝对积分由 Cauchy 上盖。逐记录有 $W\ge (r^2+\operatorname{dist}(y,S)^2) D U\ge0$。故任意整数 $m\ge1$ 有

$$
 \boxed{\begin{aligned}
    &(2m-1)\int |U|^{2m-2} W D U\,d\mu
                                  =r\lambda_r E|U|^{2m},\\
    &\int (r^2+\operatorname{dist}(y,S)^2)
                       |D(U_\pm^m)|^2d\mu
       \le \frac{m^2 r\lambda_r}{2m-1}\,E[U_\pm^{2m}] .
 \end{aligned}}                                                     \tag{2}
$$

$U_+=\max(U,0)$，$U_-=\max(-U,0)$。首行用 $Z$ 为 $U^{2m-1}$ 的高度截断，次行分别用 $U_+^{2m-1}$ 和 $-U_-^{2m-1}$ 的高度截断。截断链式与单调收敛给恒等式，导数平方的上盖同时保证 $U_\pm^m$ 在物理型域，因 $r>0$。注意没有使用 $W$ 在全标记二次空间可积，也没有给一般有号 $f$ 使用点态下盖。

## 归一化后在分离片上不能共同集中

考虑任意变动切线、$r\to0$。若 $w$ 是非负物理型域读数，$D w$ 一致非负或一致非正，且

$$
       \|w\|_2\le C,\qquad
       \int\operatorname{dist}(y,S)^2|D_y w|^2d\mu\le C r,\qquad
       \|w\|_1\longrightarrow0 ,
$$

则对任意固定 $t>0$，$\|P_t w\|_2\to0$。这里 $S$ 可为任一固定方片。给出细节，因为 $w$ 不必等于平移平均本身。

取 $\mathcal O$ 为包含 $S$ 的大方片之外的全部面记录，离 $S$ 正距。对任意 $B\in\mathcal O$，按 t16v [平方重权 (4)–(7)](../../20261211-tangent-uniqueness/shell/stationary/square.md)有某固定 $\theta>0$ 满足

$$
                  E[w^2\mathbf1_B]\le C(\pi(B)^\theta+r).
                                                                    \tag{3}
$$

确实该稿取 $V=P_s\mathbf1_B+\epsilon$，微分 $E[w^2 V^\theta]$。内区只用 $D w$ 的定号及二次范数，若 $D w\le0$ 用 $-w$。外区对交叉项用负平方吸收，余项只付外部梯度上盖 $C r(1+s)^{-3/2}$。即该稿 (4) 之后的证明只使用此处已经列出的条件。可先截断 $w$ 再单调收敛。

令 $Y$ 为高度 $t$ 的平面记录，$z=E[w\mid Y,\mathcal O]$，$B=\{E[w\mid\mathcal O]>\epsilon\}$。按[条件密度 (4) 的证明](../../20261211-tangent-uniqueness/harnack/rotation/count.md)，$z\le C_t E[w\mid\mathcal O]$，因 $w\ge0$。于是在 $B^c$ 上 $z\le C_t\epsilon$，而在 $B$ 上用 Jensen 及 (3)，

$$
           \|P_t w\|^2\le E z^2
              \le C_t^2\epsilon^2+C[(\|w\|_1/\epsilon)^\theta+r].
$$

先固定 $\epsilon>0$ 取列极限，再送 $\epsilon\downarrow0$ 即证。

若 $w_1,w_2$ 各自满足上段的条件，且两固定片相距严格正，则

$$
                          E[w_1 w_2]\to0 .                          \tag{4}
$$

确实固定 $t$ 的 $P_t$ 配对已趋零。对 $1-P_t$ 用 t16v [分离片传播 (3)](../../20261211-tangent-uniqueness/shell/stationary/power.md)，其中两份外能的平方根均为 $O(\sqrt r)$，所以配对绝对值的上极限至多 $C t^\nu$，$\nu>0$。送 $t\downarrow0$。整个论证允许 $w_j$ 同时读出全体面记录。

## 取越来越小的最短半径

取 $m\ge2$。若 (1) 在 $q=2m$ 失败，取 $a_n\downarrow0$，以 $K_n$ 记 $X$ 遍及全体实际切线、$r\in[a_n,1]$、$0\le f\le1$ 支于单位方片的 $\|F_r(f)\|_{2m}$ 上确界。$K_n<\infty$ 且 $K_n\to\infty$。选相应 $X_n,r_n,f_n$ 使 $\|F_{r_n}(f_n)\|_{2m}\ge K_n/2$。于是 $r_n\to0$。

把单位片等分为 $N^2$ 枚边长 $l=N^{-1}$ 的小片 $S_i$，取 $f_i=f_n\mathbf1_{S_i}$，$U_i=F_{r_n}(f_i)$。固定 $N$，对充分大的 $n$ 有 $r_n\le l$。按 $l$ 换元，$U_i$ 对应新场上 $l^2 g_X(l) F_{r_n/l}(\widetilde f_i)$ 的平移，其中 $g_X(l)$ 用换元前的场。这是因为 $N_{r_n}/N^{X_{[l]}}_{r_n/l}=g_X(l)$。而 $r_n/l\in[a_n,1]$，所以

$$
      \|U_i\|_{2m}\le C l^{2-\beta} K_n,\qquad \|U_i\|_2\le C .
$$

第一式的常数独立于 $N$，$\beta<3/4$ 为磁滑动幂的上端。对 $w_i=(U_i)_\pm^m/K_n^m$，由 (2) 有所需的归一化外部梯度上盖，且 $\|w_i\|_1\to0$。后者由二次与 $2m$ 次插值，$m=2$ 时直接用二次范数。对两片闭包不相交的任一对 $i,j$，(4) 因此给

$$
                  E[|U_i U_j|^m]=o_N(K_n^{2m}) .                   \tag{5}
$$

将 $|\sum_i U_i|^{2m}$ 上盖为 $(\sum_i |U_i|)^{2m}$ 后展开。任一出现两枚分离片的项，由 (5) 付这两个因子的 $L^m$ 范数，余下 $2m-2$ 份用 $L^{2m}$，得到 $o_N(K_n^{2m})$。其余每项的片指标全在首片的九邻域，故至多有 $N^2 9^{2m-1}$ 项。逐项用 $2m$ 阶 Hölder，除以 $K_n^{2m}$ 再令 $n\to\infty$，有

$$
          2^{-2m}\le 9^{2m-1} C^{2m} N^{2-2m(2-\beta)} .
$$

$N$ 取大即矛盾。先固定 $N$ 才作所有分离片的估计，不需要控制其常数随 $N$ 的增长。得所有偶数阶，用插值、面权的正负分解及有限个单位片即得 (1)。
