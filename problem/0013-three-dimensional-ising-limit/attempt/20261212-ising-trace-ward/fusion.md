# 整体三阶变分在两磁点碰撞处的余项

Lacia，`ising-trace`。固定有尺度律的实际切线 $X$，$K(r)=A r^{-2\Delta}$，$1/2<\Delta<3/4$。取[峰变分 (4)–(5)](increment.md)的非零初级插入 $O$，现在允许其两磁系数 $c$ 非零。用[有隙平移][shift]、[点导数][point]、[严格偶融合][even]、[一枚磁点的碰撞][single]及其上游。这里需要的是很短距离的**首项识别**，不用假设存在穿过此固定点的一条可微理论族。

## 变分核

$C_n(\mathbf x)=E\prod_i X(x_i)$。记 $L_n$ 为[一阶变化 (4)](increment.md)的 $n$ 阶矩变分核，允许在同一变分上再加任一固定单位变化，即加 $b n C_n$，并记 $L_0=0$。$L_2(x,y)=K(r)(a+8\pi c\log r)$，$r=|x-y|$，$a$ 随单位改变。对互异点，精确公式为
$$
  L_n(\mathbf x)=b_0 n C_n(\mathbf x)+
       \lim_{\lambda\downarrow0}\left[
       \int_{\min_i |z-x_i|>\lambda}
                  \left\langle O(z)\prod_i X(x_i)\right\rangle dz
             -4\pi c n\log(1/\lambda) C_n(\mathbf x)\right] .       \tag{1}
$$
$b_0$ 不依赖磁阶。下文证明核上盖，包括允许把极限传入有界磁窗的支配。所有点留在固定有界盒内，$d_i=\min(1,\min_{j\ne i}|x_i-x_j|)$。取 $\Delta<\gamma<3/4$。对 $k=0,1,2$，
$$
       |\nabla_{x_i}^k L_n(\mathbf x)|
                  \le C^n d_i^{-k}\prod_j d_j^{-\gamma}.           \tag{2}
$$
$C_n$ 有同一上盖。从现在起常数允许依赖 $O,\gamma$ 和支撑，至多固定次的 $n$ 多项式吸收在 $C^n$ 中。

再令 $x_1=x,x_2=y$，$W$ 表其余 $n-2$ 枚磁点之积，$u$ 是这对与其余点的最小距离截到一。若 $r\le u/1000$，则
$$
 \boxed{\begin{aligned}
   F_n&=L_n-L_2(x,y) E W-K(r)L_{n-2},\\
   |F_n|&\le C^n u^{-2\gamma}\prod_{j\ge3}d_j^{-\gamma},\\
   |\nabla_x F_n|&\le C^n r^{-1-\gamma}u^{-\gamma}
                                       \prod_{j\ge3}d_j^{-\gamma}.
 \end{aligned}}                                                     \tag{3}
$$
零阶上盖还能保留 $(r/u)^\eta$，某个 $\eta>0$。对 $C_n-K(r)E W$ 同样成立。这里 $d_j$ 保留全部点。未删掉最靠近该对的第三枚点对尺度的限制。

## 一枚点的扣除

取很小的固定 $c_0>0$，在 $\rho=|z-x_i|<c_0 d_i$ 内，先以
$$
      O(z)X(x_i)-c\rho^{-3}X(x_i)
$$
作用于 $d_i/8$ 外。它的壳代表有一致上盖
$$
              C\rho^{-3}d_i^{-\Delta}(\rho/d_i)^\zeta .             \tag{4}
$$
确实两枚局部点先用各自半径 $\rho/10$ 的壳。乘积翻号奇，扣除项的系数由无穷远一条磁腿精确确定，见[两磁系数][coef]。在[奇磁首项][rank]的零首项上盖下，将余项传播至 $d_i/8$；亦可照[一枚磁点 (2)][single]，除去单磁投影后用奇行列式。上盖的常数与 $\rho,d_i$ 无关。壳可取在略小固定比例内，仍与其它各点的小壳互离。

为求 (1) 的导数，先在一份固定构形的邻域内工作，取各 $c_0 d_j$ 为**参考构形**的固定半径。用径向光滑截断分离各近点，内球取一，边界到两倍半径消失。在第 $i$ 片把变量换成 $z=x_i+w$，因此对 $x_i$ 求导时只平移整份 (4) 的代表。由[有隙平移 (1)][shift]每阶至多再付 $C_k d_i^{-k}$。对别的点求导只动该点壳。扣去的纯磁首项积分减显式对数后只留 $C(1+|\log d_i|)$ 倍磁核和相应导数。其它近点同理。近点以外用 $O(z)$ 在半径小于最小点距固定比例上的 $C(\min_j|z-x_j|)^{-3}$ 上盖，磁点壳半径可取 $c_1 d_j$，$c_1\ll c_0$。有界区积分至多损失 $C^n(1+\sum|\log d_i|)$，截断导数同样受控。无穷远用中心化偶混合，整组磁点置于一个固定球内；求导后该球内的代表仍可用各个壳的范数乘积。于是 (2) 成立。未取极限的零阶也有相同支配，若 $\lambda$ 吃掉某个近球，$\log(1/\lambda)$ 在该端由 $C+|\log d_i|$ 支付；其它近球被删去部分只在该球半径不超过固定倍 $\lambda$ 时出现。由[最近距离积分][prod]可传到有界窗。式 (1) 中 $b_0$ 的存在再由[一阶变化 (4)](increment.md)的单位扣除，或取 $h$ 的定标泛函单独求极限。

## 先扣两枚磁点的完整首项

令 $P=X(x)X(y)-K(r)$。它在距离 $l\gtrsim r$ 处的代表范数上盖为
$$
                C l^{-2\Delta}(r/l)^\zeta                           \tag{5}
$$
取 $l$ 不超过固定常数。理由是先在两枚 $r/10$ 球上取代表，中心化，再按[严格偶融合 (1)][even]传播。从原格传入不损失指数，因为固定 $r,l$ 先取极限后，磁比值精确为 $(r/l)^\Delta$。这已给 $C_n-K(r)E W$ 的零阶界。

在 (1) 的组合 $F_n$ 中，未扣局部对数的插入核为
$$
       H(z)=\langle O(z)P W\rangle-\langle O(z)P\rangle E W .        \tag{6}
$$
对每一枚点附近，需扣的首项恰是 $c|z-x_j|^{-3}E[P W]$。这里可以在同一去球区上计算 (6)，因为不同项多挖的球不含自身碰撞点，对固定构形在 $\lambda\downarrow0$ 时费用趋零。单位变化项也是 $b_0 n E[P W]$。以下各项都另带 $C^n\prod_{j\ge3} d_j^{-\Delta}$。

* 在距 $x$ 至少 $u/10$ 的外区，$P$ 先换成半径 $u/100$ 球的代表，用 (5)。任一其它磁点附近的第一项按 (4) 扣除；第二项中的 $O(z)$ 与 $P$ 分离，可直接以 $C u^{-3}$ 或按到 $x$ 的实际距离上盖。其它点附近取的小球与 $x$ 保持固定比例余量，积分第二项时整个外区按 $|z-x|^{-3}$ 只付对数。对近球以外用到磁点或 $x$ 的最短距离上盖，同样只花 $C^n(1+|\log u|+\sum_{j\ge3}|\log d_j|)$，无穷远另有偶混合。故这一部分保留 $u^{-2\Delta}(r/u)^\zeta$。
* 在 $C r\le |z-x|=l\le u/10$，用 (5) 做一枚半径 $l/10$ 的 $P$ 代表。乘 $O(z)$ 后减均值，得尺度 $l$、上确界 $C l^{-3-2\Delta}(r/l)^\zeta$ 的中心化偶读数。对 $u$ 外的 $W$ 再用严格偶融合，费用为 $C l^{-3}u^{-2\Delta}(r/u)^\zeta$，两次余幂取较小者。尺度可比时用固定常数调整。逐层相加只花一个对数。
* 在 $|z-x|\le C r$，避开两枚小球 $c_0r$ 后，乘积减均值后范数 $C r^{-3-2\Delta}$，用一次偶传播即可。若 $z$ 在 $x$ 的小球内，令 $\rho=|z-x|$。扣除该点首项后的 (6) 等于
$$
 \operatorname{Cov}\!\left(
    [O(z)X(x)-c\rho^{-3}X(x)]X(y),\,W\right)
                       - K(r)\langle O(z) W\rangle .
$$
  对首个协方差按 (4) 取 $d_i=r$，乘 $X(y)$，中心化，再作一次偶传播。积分 $\rho$ 时由 $(\rho/r)^\zeta$ 可和。后一项直接给 $C r^{-2\Delta}u^{-3}$，积分后是 $C u^{-2\Delta}(r/u)^{3-2\Delta}$。另一小球同理。局部扣除所余的对数乘 $E[P W]$，已有 (5)。

合并并以严格放宽的 $\gamma$ 吸收对数，得 (3) 零阶和所述增益。在 $x$ 的 $c r$ 邻域，(2) 对 $F_n$ 二阶导给出 $C^n r^{-2-2\gamma}\prod_{j\ge3}d_j^{-\gamma}$，因为删除 $x,y$ 只会扩大其余点的最近距离。以零、二阶界内插，得到 (3) 的一次导数。若 $r/u$ 恰在分界附近，直接用 (2) 即可。$C_n$ 的导数同样处理。

[shift]: ../20261211-conformal-locality/local/translation.md
[point]: ../20261211-conformal-locality/local/point.md
[even]: ../20261211-tangent-uniqueness/fk/fusion.md
[single]: ../20261211-conformal-locality/choice/variation/pair.md
[coef]: ../20261211-conformal-locality/choice/drift/coefficient.md
[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[prod]: ../20261211-conformal-locality/field/collision.md
