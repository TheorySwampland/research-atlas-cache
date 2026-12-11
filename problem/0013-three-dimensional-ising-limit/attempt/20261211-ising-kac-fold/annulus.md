# 以高度记录选壳与远端 Harnack 比较

本页不使用谱梯度或逐点的一阶差分。沿用[尺度 (4)](scale.md)及[厚板记号](fold.md)，并设 $q(s)\to0$。先给出稍宽于所需的形式，供全尺度论证复用。

取二幂 $R\ge r_0$，$r_0$ 大于一个固定数，沿所用序列 $R/r_0\to\infty$。设存在固定 $c_*>0$，对二幂 $r_0\le s\le R$，
$$
                         q(s)\ge c_* (R/s)^{5/4} q(R).              \tag{1}
$$
只比较 $s$ 和同一个 $R$。选充分大的 $D$，用单调包 $p(s)=\sup_{u\ge s}q(u)$。$s_j$ 是满足 $p(s_j)\ge D^j p(R)$ 的最大二幂，$j=1,\ldots,N$，其中 $N=\lfloor\log_D(p(r_0)/p(R))\rfloor$。于是
$$
 q(s_j)\asymp D^j q(R),\qquad s_j/s_{j-1}\le C D^{-1/2},\qquad
 R/s_j\le C D^{4j/5},\qquad s_0=R.                                 \tag{2}
$$
首式用固定倍率比较，中式用尺度下界，末式用 (1)。特别可使连续两壳半径差一个任意大的固定倍数。为表述最后一步，置 $s_{N+1}=s_N D^{-1/2}$，不在它上面标点。

设 $0<a<b'<\infty$，$aR\le x_1\le b'R$。选 $0\le\phi\in C_c^\infty(\mathbb R^3)$ 支于最大范数 $1\le |u|_\infty\le2$，在一球上严格为正。置
$$
 W_j^x(w)=\phi((w-x)/s_j)/\chi_{s_j},\qquad
 Y_j(E,x)=\sum_{w\in E} W_j^x(w).
$$
则对折后附板集 $A$ 有
$$
 \boxed{\quad
 \Pr\left(x\in A,\ \sum_{j\le k}Y_j(A,x)<\alpha k\right)
                 \le C q(R)e^{-ck}\qquad (1\le k\le N).
 \quad}                                                             \tag{3}
$$
常数只依赖固定核、$c_*$、深度区间和壳形，$D$ 固定充分大。没有条件概率分母。下文 $|\cdot|$ 取最大范数。

## 远端有完整缓冲时

令 $y=\theta x$，$h=\lfloor aR/8\rfloor$。存在固定 $\lambda>0$，使在任何含完整 $Q_h(y)$ 的自由删图 $T$ 上
$$
        G_T(x,y-z)\asymp G_T(x,y) \qquad (|z|\le\lambda R),          \tag{4}
$$
两边可同为零。取 $r=\lfloor\lambda R\rfloor$，由 (1)、固定倍率比较及[厚板 (5)](fold.md)，可先选 $\lambda$ 足够小，使 $Q_{6r}(y)$ 内原格的任一磁腿至少是截盒误差 $Cq(h)$ 的两倍，且 $6r\le h/4$。故该内盒的 $G_T(i,j)\asymp q(|i-j|)$，包括同点。这里只需要 $r_0/R$ 足够小。

余下为 t13h [内点比较][local]中最大点与二访法，写出有限程的改动。在 $Q_{2r}(y)$ 中最大化 $d(v)^2 f(v)$，其中 $f(v)=G_T(x,v)$，$d(v)=2r+1-|v-y|$。记最大点 $v$，$M=f(v)$，$t=1\vee\lfloor d(v)/4\rfloor$。则 $M\gtrsim(r/t)^2\max_{Q_r(y)}f$。在 $V=\{u:5r\le |u-y|\le6r\}$ 上有
$$
                       f(u)\gtrsim M q(r)/q(t).                      \tag{5}
$$
当 $t<2m$ 时用 $f(u)\ge M G_T(v,u)$ 即可。否则以 $F=Q_t(v)\setminus Q_{t-m}(v)$ 分隔 $v,x$。在 $F$ 上 $f\le C M$，$G_T(i,v)\le C q(t)$，$G_T(i,u)\asymp q(r)$，$F$ 内两点至少 $c q(t)$。用[正补偿](scale.md)分隔 $\delta_x,\eta M\delta_v/q(t)$。记极大荷为 $b$，$P=\sum b_i f(i)$，$E=G_T(b)$。有
$$
       2\eta M^2/q(t)+E\le2P+C\eta M\sum b_i
                         \le2P+E/2+C'\eta^2 M^2/q(t).
$$
取充分小固定 $\eta>0$，得 $P\gtrsim M^2/q(t)$，$E\le4P$。对同一份荷用普通源根的一访、二访和 Cauchy，
$$
 \left(\sum_i b_i G_T(x,i)G_T(i,u)\right)^2
 \le 2f(u)\sum_{i,j} b_i b_j G_T(x,i)G_T(i,j)G_T(j,u).
$$
左边至少 $c q(r)^2P^2$，右边至多 $C f(u)M q(r)E$，得 (5)。$M=0$ 时无需约分。由[尺度 (4)](scale.md)，$f(u)\gtrsim\max_{Q_r(y)} f$。再以 $\mathbf1_V$ 为权、末端改成任一 $w\in Q_r(y)$，令 $S=\sum_{u\in V}f(u)$，同一二访式给 $c q(r)^2 S^2\le C f(w) S q(r) r^3 q(r)$。这证明 (4)。无限删图按自由耗尽使用。

## 标点下的长腿

固定 $k$，只用 $l=\lceil k/2\rceil,\dots,k$。简写 $W_j=W_j^x$，$Y_j=Y_j(\cdot,x)$，$g=G(x,y)\asymp q(R)$。在每一步独立放均值 $W_j(w)$ 的 Poisson 标点。$M_i$ 为 $l$ 至 $i$ 的累计标点集。对同一对普通双无源逐步删去所有碰 $M_i$ 的完整分量，当前图为 $T_i$。另取独立的普通 $xy,0$ 源根 $K$，记
$$
 F_i=\exp(-\sum_{j=l}^iY_j(K)),\quad p_i=E^{xy,0}F_i,\quad
 L_i(v)=E G_{T_i}(v,y).
$$
初始 $p_{l-1}=1$。由[删簇及一访][ann]有
$$
 L_i(x)=gp_i,\qquad
 gE^{xy,0}[F_i\mathbf1_{w\in K}]=E[G_{T_i}(x,w)G_{T_i}(w,y)].         \tag{6}
$$
二访的上界为同一余图中从 $x$ 依次经两站至 $y$ 的两种次序三腿积之和的期望。由 (2) 及行和，
$$
 q(R)E|M_i|\le C D^{-l},\quad
 \sum_w W_j(w)G(x,w)\asymp1,\quad \sup_v\sum_w W_j(w)G(v,w)\le C.      \tag{7}
$$

关键在于只须比较常数倍。固定大 $H_*$，随后取小 $a_0>0$，最后增大 $D$，对各步证明
$$
 p_i\ge a_0p_{i-1}\ (i\ge l),\qquad
 H_*^{-1}gp_i\le L_i(x+z)\le H_*gp_i\quad (|z|\le4s_{i+1}).           \tag{8}
$$
初始的长腿比较由原格固定倍率比较。已知至 $i-1$ 时，(6) 以原图上盖第一腿得 $E^{xy,0}[F_{i-1}Y_i(K)]\le C H_*p_{i-1}$。Jensen 即给 $a_0=\exp(-C H_*)$。

平移 $L_i(x+z)$ 回到 $x$，标点变成 $M_i-z$，远端变成 $y-z$。若余图保留 $Q_h(y)$，则用 (4) 比较末端 $y-z$ 和 $y$。坏记录须有某个标点分量跨过中间厚板。由[厚板 (3)](fold.md)同点版及 (7) 概率至多 $C D^{-l}$，两项磁腿都至多 $C g$。所以若 $L'_i$ 表示只把标点移成 $M_i-z$ 而两端为 $x,y$ 的平均量，有
$$
 H_0^{-1}L'_i-Cg D^{-l}\le L_i(x+z)\le H_0 L'_i+Cg D^{-l}.            \tag{9}
$$
$H_0$ 与步数、$H_*,a_0,D$ 无关。这里仅对最后的位置作一次内点比较。

固定两端后，按[原光滑权伸缩估计][ann]逐步望远镜展开，保留较早的原始因子 $F_{j-1}$，丢掉较晚因子，用 (6) 和归纳假设得
$$
 |L'_i-gp_i|\le C H_*g\sum_{j=l}^i p_{j-1}|z|/s_j .
$$
具体地，权差至多 $C |z|/(s_j\chi_{s_j})$，支在 $Q_{3s_j}(x)$，原图短腿行和至多 $C\chi_{s_j}$。由 (2) 和 $i\le k\le2l$，两种误差除以 $gp_i$ 后共同上盖为
$$
 C D^{-l}a_0^{-(l+1)}
       +C H_*\sum_{j=l}^i (C D^{-1/2}/a_0)^{i-j+1}.
$$
先令 $H_*$ 至少为初始常数与 $4H_0$ 的最大值，定 $a_0$ 后可使两种相对误差任意小。这证明 (8)，没有逐层累乘 Harnack 常数。

## 同一余图中的短腿和收缩

取 $s_i\le |w-x|\le2s_i$。有
$$
 E[G_{T_{i-1}}(x,w)G_{T_{i-1}}(w,y)]
                      \ge \tfrac12 G(x,w)L_{i-1}(w).                \tag{10}
$$
按[同图短腿论证][ann]，逐标披露。当前短、长腿分别为 $U,V$ 时，$(G(x,w)-U)V$ 的增量至多为 $V$ 乘短腿损失。删去标点 $v$ 的分量时短腿条件平均损失是 $G_T(x,v)G_T(v,w)$，$V$ 用本轮开头的长腿上盖。故第 $j<i$ 轮增量期望至多
$$
 L_{j-1}(w)\sum_v W_j(v)G(x,v)G(v,w).
$$
由 (2)，$G(v,w)\lesssim D^{j-i}G(x,w)$，结合 (7)–(8) 后总相对损失至多 $C H_*^2\sum_{j<i}(a_0 D)^{j-i}$，增大 $D$ 可取小于 $1/2$。

在 $F_{i-1}/p_{i-1}$ 倾斜的源根律下，由 (6)–(8)、(10)，$Y_i(K)$ 均值至少 $c>0$。二访给二矩至多
$$
 \frac{2}{gp_{i-1}}\sum_{v,w}W_i(v)W_i(w)G(x,v)G(v,w)L_{i-1}(w)\le C.
$$
因此 $p_i/p_{i-1}\le \rho<1$。在[厚板 (4)](fold.md)中取 $P=M_k$ 并平均，(7) 给
$$
 E[\mathbf1_{x\in A}\exp(-\sum_{j=1}^kY_j(A,x))]
             \le C q(R)\big(\rho^{k-l+1}+D^{-l}\big).
$$
取足够小的 $\alpha>0$ 即得 (3)。常数没有用 $q$ 在任意两半径间的幂衰减。

[local]: ../20261211-tangent-uniqueness/paper/local.tex
[ann]: ../20261211-critical-magnetic-path/paper/annulus.tex
