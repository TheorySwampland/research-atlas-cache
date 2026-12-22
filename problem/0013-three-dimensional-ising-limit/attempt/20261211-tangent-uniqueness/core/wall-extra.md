# 接线单臂的全半径严格幂界

沿用[按磁化水平求和的接线单臂](wired.md)的记号，$q(r)=G(r e_1)$，$u_r=\sum_{|x|_\infty\le r}G(x)$，$J_r=u_r^2/r^3$，$B_r=\sum_{|x|_\infty\le r}G(x)^2$，$w_r=B_r/J_r$。$a_n^+$ 表示临界立方盒内边界钉正时中心的磁化，$a_n$ 表示临界无限自由 FK 原点簇碰到盒边界的概率。

**结论。** 在[切面磁压](surface.md)、[正场反泡](../field/positive-field.md)、[全尺度二点比较](../../20261211-critical-magnetic-path/paper/scale.tex)和[平方泡严格上指数][upper]的仓内推导成立的前提下，存在固定 $\delta>0$，使全部整数 $n\ge1$ 满足
$$
          c\sqrt{q(n)}\le a_n\le a_n^+\le C n^{-1/2-\delta}.         \tag{1}
$$
所用接线单臂输入为 [wired.md](wired.md) 中的逐层估计及两臂下界。这里不采用其正下密度选取，不要求 $w_n$ 有界或磁化率指数存在。严格上指数引用的原磁切线径向性及 Coulomb 刚性保留其原证明状态。

## 绝对指数

固定 $1<\lambda<3/2$、$3/2<p<2$ 使
$$
 u_x/u_y\lesssim (x/y)^\lambda\quad(1\le x\le y),\qquad
 u_y\lesssim y^p.
$$
前者取自全尺度二点比较，后者取自[严格上指数][upper]。则 (1) 的上界指数 $1/2+\delta$ 可以取
$$
 b=\min\left\{\frac{3-\lambda}{4(2-\lambda)},\frac{3-p}{2}\right\}.  \tag{2}
$$

确实，固定二幂 $r$，以 $V=u_r/r^\lambda\gtrsim1$ 为这一半径的参数。对每个二幂 $s\le r$，$u_s\lesssim\min(s^p,V s^\lambda)$。按壳求和得
$$
 B_r\lesssim\sum_{s\le r}\min(s^{2p-3},V^2s^{2\lambda-3})
       \lesssim V^a,\qquad a=\frac{2p-3}{p-\lambda}.
$$
第二步可将上盖的和延及全部二幂，分界取 $s=V^{1/(p-\lambda)}$，两侧都是几何级数。因此由 $u_r\asymp r^3q(r)$，
$$
       r w_r=\frac{r^4 B_r}{u_r^2}
              \lesssim r^{e}q(r)^{a-2},\qquad
                  e=(3-\lambda)a-2.                              \tag{3}
$$
若 $e\le0$，由 $q(r)\gtrsim r^{\lambda-3}$ 得 $r^e\lesssim q(r)^{-e/(3-\lambda)}$。若 $e\ge0$，改用 $q(r)\lesssim r^{p-3}$ 得 $r^e\lesssim q(r)^{-e/(3-p)}$。两种情形给出
$$
     r w_r\lesssim q(r)^{-\theta},\qquad
     \theta=\max\left\{\frac{2(2-\lambda)}{3-\lambda},
                          \frac1{3-p}\right\}<1.                   \tag{4}
$$
两项恰是 $2-a+e/(3-\lambda)$ 和 $2-a+e/(3-p)$。由于 $q(R)/q(r)\lesssim r/R$，逐二幂求和无对数损失，$T_R\lesssim q(R)^{-\theta}$。用 [wired.md (1)](wired.md) 得 $a^+_{\lceil C_1q(R)^{-\theta}\rceil}\le C_2\sqrt{q(R)}$。对每个充分大 $n$ 选最后一个满足 $C_1q(R)^{-\theta}\le n$ 的二幂 $R$。由 $q(2R)\asymp q(R)$，$q(R)^{-\theta}\asymp n$。单调性给出 (2)。

若另有 $u_r\gtrsim r^s$，$\lambda\le s\le p$，可把 (4) 第一项改为 $2-a+e/(3-s)$。这只在 $e<0$ 时改进上界。尤其若 $u_r=r^{p_0+o(1)}$，$3/2<p_0<2$，让 $p,s$ 分别从上、下方趋于 $p_0$ 即得 $a_n,a_n^+=n^{-(3-p_0)/2+o(1)}$。这里尚未得到振幅极限。

## 从一个原记录向任意更大半径传递

还可从固定一批记录得到带有起点磁量的相对估计。设 $t$ 是二幂，$T_t\le Kt$ 且 $a_t^+\le K\sqrt{q(t)}$，则 $w_t\le K$。取 $p$ 使[相对平方泡上界][upper]成立，即
$$
 u_r\lesssim r^{3/2}(r/t)^{p-3/2}\sqrt{B_t}\quad(r\ge t).
$$
取 $\lambda$ 如前。对所有 $n\ge t$，
$$
 a_n^+\le C_K\sqrt{q(t)}(n/t)^{-b},                              \tag{5}
$$
其中 $b$ 为 (2)。特别地，该式适用于 [wired.md 的前缀记录](wired.md)及其下方任意固定层数的二幂半径，常数允许依赖层数。

证明时用 $u_x/u_t$ 代替 $u_x$，横坐标改为 $x/t$。对 $t\le x\le r$，
$$
 \frac{u_x}{u_t}\lesssim_K
 \min\left((x/t)^p,\frac{u_r}{u_t}(x/r)^\lambda\right).
$$
故 $B_r/J_t\lesssim_K [(u_r/u_t)/(r/t)^\lambda]^a$，其中早于 $t$ 的部分由 $B_t/J_t\le K$ 支付。重复 (3)–(4) 得 $r w_r/t\lesssim_K(q(t)/q(r))^\theta$，继而
$$
 T_R\le C_K t(q(t)/q(R))^\theta\qquad(R\ge t,\ R\text{ 为二幂}).
$$
这已经给出 $n\ge C'_K t$ 的 (5)，这一段只需要 $T_t\le Kt$。当 $t\le n<C'_K t$ 时，用 $a_t^+\le K\sqrt{q(t)}$ 和单调性补齐。前缀记录具有这两项性质；把起点往前移固定层数时，$T$ 由单调性控制，臂估计则在终端回退时多留同样层数的余量即可，在该稿的 $2^{-m\epsilon}$ 中把 $m$ 取大。

[upper]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md
