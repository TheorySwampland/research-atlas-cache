# 任意固定阶的倒根幂和与二分盒质量

本端 `ising-c4-01`。候选，采用[全排名变分式 (11)][count]与[首根三点能量上盖][energy]。09 端的[二分能量稿 (1)][dyadic]以四点估计给出 $2\le p\le4$。此处用计数与正子窗分配，允许全部固定 $2\le p<\infty$。

## 记号与结论

原格有限支撑非负权，或实际切线的三维非负有界紧支密度 $f$。令 $g(r)$ 是二点核的正平方根，$\mathcal D_j$ 为一套嵌套二分网格中边长 $2^j$ 的半开立方体。原格取 $j\ge0$，最小格为单站，连续情形取 $j\in\mathbb Z$。写
$$
      b_Q(f)=g(2^j)f(Q),\qquad E_p(f)=\sum_j\sum_{Q\in\mathcal D_j}b_Q(f)^p,
           \qquad S_p(f)=\sum_{k\ge1}\lambda_k(f)^p .
$$
则
$$
             \boxed{\qquad S_p(f)\asymp_p E_p(f)
                                      \qquad(2\le p<\infty).\qquad} \tag{1}
$$
网格可平移，常数仅依赖 $p$ 和模型。边长不变而换网格，或将网格整体伸缩任意正倍再把层指标归到相邻二幂，$E_p$ 只改变有界倍。每个盒被另一套同级的有界个邻盒覆盖，逐层有界重数。全程取[滑动幂][power] $c(r/R)^\beta\le g(R)/g(r)\le C(r/R)^\alpha$，$R\ge r$，$1/2<\alpha\le\beta<3/4$。

## 单个首根

对每个 $r>3$ 有
$$
                         F(f)\le C_r E_r(f)^{1/r}.                 \tag{2}
$$
记 $b=E_r(f)^{1/r}>0$。取任一子窗 $0<h\le f$，质量 $m$。其三点直径能量至多
$$
           C\sum_j g(2^j)^2\sum_{Q\in\mathcal D_j} h(Q)^3 .
$$
直径在该层的三点只能在有界个相邻盒内，邻盒的质量乘积用立方和上盖。原格最小层含重合标签。令 $a_j=g(2^j)m$。除以 $m$ 后该层代价至多 $C a_j^2$。又由 Hölder，
$$
    \frac{\sum_{Q\in\mathcal D_j} b_Q(h)^3}{a_j}
       \le \frac{(\sum_Q b_Q(h)^r)^{2/(r-1)}
                       a_j^{(r-3)/(r-1)}}{a_j}
       \le b^2 (b/a_j)^{2/(r-1)} .
$$
在 $a_j\le b$ 用第一界，在 $a_j>b$ 用第二界，各自按滑动幂几何求和得到 $C_r b^2$。用[首根上盖][energy]即得 (2)。可测窗的传递用光滑磨光，$E_r(f*\varphi_\delta)\le C_r E_r(f)$ 由 Jensen 和平移网格比较。

## 由子窗数上盖根数

固定 $r>\max(3,p)$，定义超可加函数 $\phi(t)=\min(t^r,t)$，$t\ge0$。超可加性来自 $\phi(t)/t$ 非减。若 $F(h)\ge u$，则
$$
                        \sum_Q \phi(b_Q(h)/u)\ge c_r .
$$
若一盒已过一，显然。否则用 (2)。故任意一组 $F(h_i)\ge u,\ \sum_i h_i\le f$ 的正子窗，其数目至多 $C_r\sum_Q\phi(b_Q(f)/u)$。由[计数稿 (11)][count]，
$$
              \#\{k:\lambda_k(f)>u\}
                   \le C_r\sum_Q\phi(C b_Q(f)/u).                  \tag{3}
$$
在 $u>0$ 上乘 $p u^{p-1}$ 积分。因 $1<p<r$，右侧每个盒只花费 $C_{p,r} b_Q(f)^p$，给出 (1) 的上盖。

## 反向分摊

固定 $u>0$，任取有限族 $\mathcal A\subset\{Q:b_Q(f)>u\}$。设 $D_Q$ 为 $Q$ 扣掉族内所有真子盒，令 $d_Q=g(\operatorname{side}Q) f(D_Q)$。这些剩余集两两不交。沿一盒的所有祖先求和用 $\alpha>0$，得
$$
                   u\#\mathcal A\le \sum_{Q\in\mathcal A} b_Q(f)
                        \le C\sum_{Q\in\mathcal A}d_Q .
$$
故只保留 $d_Q\ge u/(2C)$ 的项，和仍至少 $u\#\mathcal A/(2C)$。每项将 $f|_{D_Q}$ 平分为 $\lfloor 2C d_Q/u\rfloor$ 份，允许分数权。按[计数稿 (3)][count]的球质量下盖或连续版的三点能量下盖，每份的首根倒数至少 $c u$。这些份的总数至少 $c'\#\mathcal A$。再用[计数稿 (11)][count]的下盖，
$$
              \#\{Q:b_Q(f)>u\}
                         \le C \#\{k:\lambda_k(f)\ge c''u\}.
$$
取有限族上确界再积分，得 (1) 另一侧。这个方向不要求 $p\ge2$。

## 两个后果

* 若 $E_p(f)\le B$ 且 $F(f)\ge\epsilon$，则某盒的 $b_Q(f)\ge c(p,B,\epsilon)>0$。由 (2) 和 $E_r\le(\sup b_Q)^{r-p} E_p$。类似地，若全部小盒的 $b_Q$ 一致趋零，则每个小球内余项的首根倒数也一致趋零。此时需注意大于该小球的盒，先用球的总质量及定倍率比较，再按滑动幂求和。
* 有孔删图的各 $S_p$ 在 $p\ge4$ 为偶整数时也有全图的 $C_p E_p$ 上盖。这里只用混合偶阶累积量的交替符号及删图单调性，见[双流删除][delete]，无须逐个排名随增键单调。

[count]: ../rank/count.md
[energy]: ../../20261211-ising-c4-09/limit.md
[dyadic]: ../../20261211-ising-c4-09/coefficient/dyadic.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
