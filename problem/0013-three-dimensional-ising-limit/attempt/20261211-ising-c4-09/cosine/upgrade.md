# 大磁荷胞补成整胞的代价在全部尺度上可和

本页使用[任意实场的双向相对传递 (1)](relative.md)、[同盒合并下盖 (1)][loss]和[局部磁荷上界][charge]。对象为题定三维临界格的正实场，允许任意正硬钉。出发点是 [10 端一次删除][activation] 的次模预算。下面引入它在粗细两层间的差额。

## 结论

设 $h$ 为任意非负有限支撑场，$H$ 为其支撑，$Q$ 为原格磁荷，$g(r)^2=G(0,\lfloor r\rfloor e_1)$。对每一二幂边长 $r$，任取原格的平移立方铺砌，记作 $\mathcal C_r$，半开约定。不同 $r$ 的选法无需嵌套，可以依赖 $h$。固定 $\delta>0$，把
$$
              g(r)Q(h\mathbf1_C)\ge\delta
$$
的胞称为强胞，$E_r$ 为该层全部强胞的并。存在 $r_0,C_\delta<\infty$ 使
$$
     \boxed{\quad
       \sum_{r\ge r_0,\ r\text{ 二幂}}
              \big[Q(h+(+\infty)\mathbf1_{E_r})-Q(h)\big]
                          \le C_\delta Q(h).
      \quad}                                                        \tag{1}
$$
这里每次补钉都在**同一份原场上单独**计算。更一般地可加厚一固定倍 $r$，常数依倍数。若只对任意连续的 $N$ 个尺度择一，便可把该尺度的全部强胞补为硬钉且相对费用至多 $C_\delta/N$。

## 删除的层间差

对站集 $P$，写
$$
      d(P)=Q(h)-Q(h\mathbf1_{P^c}),\qquad
      D_w(u,v)=Q(w+u)+Q(w+v)-Q(w)-Q(w+u+v).
$$
由 GHS，$D_w\ge0$。将 $P$ 分成互不交的小胞 $P_j$，$d(P)\ge\sum_j d(P_j)$。事实上从 $w=h\mathbf1_{P^c}$ 开始，按任意次序补回各胞，每个边际增量都至少为其 $d(P_j)$。更强地，取两个不交子组，其并分别为 $A,B$，$u=h\mathbf1_A,v=h\mathbf1_B$，则
$$
                   d(P)-\sum_j d(P_j)\ge D_w(u,v).                \tag{2}
$$
先加 $u$，首项比 $d(A)$ 至少多出 $D_w(u,v)$，因为与仅有 $v$ 和 $w$ 时的边际相比，放回其余部分只能使边际减小。余下用上一句和 $d(A)\ge\sum_{P_j\subset A}d(P_j)$。

另有一条在原点平移至 $x$ 后的[相对传递](relative.md)推论。$u$ 在半径 $C r$ 的盒内，$w$ 在半径 $M r$ 外，$M/C$ 足够大。则
$$
       Q(w+u)-Q(w)=\big(1+O((C/M)^\gamma)\big)b_x(w)Q(u).          \tag{3}
$$
沿 $s u$ 积分 $b_i(w+s u)$，对任一作用站 $i$ 用所引稿 (1)，内场 $s u$，内读数 $\sigma_i$，外读数 $\sigma_z$，基准位置 $x$。除以 $G(x,z)$ 并送远后，$b_i(w+s u)$ 的主项为 $b_i(su)b_x(w)$，余项对其自身相对一致。硬钉由有限强度逼近。$b_x(w)=0$ 时左边为零。

## 一枚强胞的付款

取一枚强胞 $C$，选其中一站 $x$ 作中心，另取一枚大盒 $P$ 满足
$$
                      B_{M r}(x)\subset P\subset B_{8 M r}(x),
$$
$M$ 将依赖 $\delta$ 取固定大值。细分 $P$ 到边长 $b r$ 的小胞，$b$ 是小的固定二幂分数，假设可整分。由局部磁荷上界，单个小胞的荷至多 $C_1/g(b r)\le C_2 b^\alpha/g(r)$。先取 $b$ 小使其至多 $\delta/(4g(r))$，再取 $r_0$ 大使各小胞半宽至少一。

把所有碰 $C$ 的小胞列成表，仅看这些胞中的原场。总荷至少 $\delta/g(r)$。按顺序累计到首次达到 $\delta/(4g(r))$，第一组荷在该值及两倍之间，余组至少有 $\delta/(2g(r))$，用 GHS 次可加。两组场 $u,v$ 均在 $B_{3r}(x)$ 内。由[同盒合并下盖][loss]和局部荷上界，有
$$
                   D_0(u,v)\ge c\delta^3/g(r),\qquad
                           Q(u)+Q(v)\le C/g(r).
$$
对 $u,v,u+v$ 各用一次 (3)，$M$ 取大使误差小于下盖一半。于是 $w=h\mathbf1_{P^c}$ 时
$$
                  D_w(u,v)\ge c_\delta b_x(w)/g(r).
$$
另一方面，在原来 $h$ 的背景上补死整胞 $C$，增量至多是只在 $w$ 的背景上给 $C$ 钉正的增量，由 GHS。后者按 (3) 至多 $C b_x(w)/g(r)$。故这枚强胞的费用由 (2) 控制。加厚时只需先相应增大 $M$。

## 对尺度相加

令 $M$ 取二幂。对所需的任意有限段二幂尺度，另取一套独立均匀平移的二幂树，最大边长至少为 $4 M$ 乘最大 $r$。对每个 $r$ 在边长 $4 M r$ 的层取大盒 $P$，边长 $b r$ 的层为 (2) 所用细胞。每枚指定强胞以固定正概率落在合适的位置，即 $B_{M r}(x)\subset P$。每枚 $P$ 至多付 $O(M^3)$ 枚强胞。取期望后，由 (2) 和 GHS，整层补钉费用至多
$$
               C_\delta E\big[ J(4 M r)-J(b r)\big],
                   \qquad J(s)=\sum_{P:\,\operatorname{side}P=s}d(P).
$$
$J$ 非负，随边长非减，且上盖为 $Q(h)$。故对连续有限段二幂相加，右边至多 $C_\delta\log_2(4M/b)Q(h)$。吸收常数并穷尽尺度即得 (1)。

[loss]: ../../20261211-scale-rigidity/capacity/loss.md
[charge]: ../../20261211-tangent-uniqueness/higher/signed.md
[activation]: ../../20261211-ising-c4-10-replica-coupling/hinge/activation.md
