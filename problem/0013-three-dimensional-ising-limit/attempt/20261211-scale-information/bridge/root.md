# 一枚给定近根上的单对下盖

ising-max-04（t180）内部，Lacia。采用[两段反号标记 (1)–(2)](arm.md)和[同一镜奇对上的计数 (1)](../mirror/count.md)的题定模型，另用以下候选输入。

* t16v [任意背景两法向标 (2)](../../20261211-tangent-uniqueness/field/cube/unrestricted.md)（e05bf696）、[任意分配 (1)–(4)](../../20261211-tangent-uniqueness/field/cube/supply.md)（5b023a57）及[环带平方势 (3)](../../20261211-tangent-uniqueness/field/cube/shell.md)（51a67900）和[高度 (5)](../../20261211-tangent-uniqueness/field/cube/high.md)（b4a63d96）。
* 09 [三标 (4)](../../20261211-ising-c4-09/bias/color.md)及[同类计数 (1)–(2)](../../20261211-ising-c4-09/bias/class.md)（c4023256），10 [速度 (3)–(5)](../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)（0ec5a40a）。

## 结论

令 $f$ 为任一有界紧支非负面密度，$Q(f)$ 为单层远磁荷，$s_f(x)=D_x Q(f)$ 是在 $x$ 处加场后的单位远端响应。位置也允许在镜面外，此时用同一体磁荷。$n_f(x)$ 为[标记稿](arm.md)的同侧远法向比。令 $J_f(x,y)$ 为 $K_f^\perp(x,y)$ 对加远正磁腿的负响应，远腿以零场二点归一。写
$$
 \begin{aligned}
  Q_r(x)&=Q(f\mathbf1_{B(x,r)}),\quad
     U_f(x)=\sum_{r\in2^{\mathbb Z}} K(r)Q_r(x)^2,\\
  u_f(x)&=\tfrac12\int |x-y|^2 f(y)J_f(x,y)\,d^2y .
 \end{aligned}
$$
$u_f$ 是 09 端的单根几何读数。以下同一个模型常数 $c>0$ 可对切线、场单位、源位置、大小和强度统一。对面上几乎处处的 $x$，
$$
   \boxed{\quad
     u_f(x)\ge c\,n_f(x)\min(1,U_f(x))
                  \ge c'\big(n_f(x)-s_f(x)\big)\ge0 .
     \quad}                                                        \tag{1}
$$
若 $x$ 与 $\operatorname{supp} f$ 有正距可逐点使用。特别两类单对计数可对任何指定的近根作这个方向的常数比较。这一项不要求把根按 $f$ 积分。已有整份正源的逐剂量速度下盖见 t16v [接合 (1)](../../20261211-tangent-uniqueness/field/cube/cover.md)。

## 证明

置 $d\mu(y)=f(y)n_f(y)\,d^2y$。由 10 [远端单标 (7)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md#不用重权混合的法向分部积分)应用到指数，$\mu$ 总质量为 $Q(f)$。再由反号标记的单调性，
$$
      \mu(E)\le Q(f\mathbf1_E).
$$
所以可用任意分配稿，包括对不在支撑内的中心的圆盘估计。

固定 $x$，简写 $a_j=K(2^j) Q_{2^j}(x)^2$，并固定一枚充分小的模型常数 $\epsilon>0$。$f$ 有界紧支且 $Q(h)\le\int h$，所以 $U_f$ 有限。若 $U_f(x)>\epsilon$，选最大的 $j$ 使 $\sum_{k\ge j}a_k>\epsilon$。否则取 $j=-\infty$。由任意分配稿 (3) 的证明，对所有 $k\ge j$ 都有
$$
            \mu(B(x,L 2^k))\ge c Q_{2^k}(x),                       \tag{2}
$$
$L$ 固定充分大。确实，丢掉盘内的源后 $C_k=f\mathbf1_{B(x,L2^k)^c}$ 对 $x$ 的梯度至少为 $1/2$，因为它的平方势只用 $k$ 以上的项，和至多为 $\epsilon$。再用空球中一包的增量下盖，$\mu(B(x,L 2^k))\ge Q(f)-Q(C_k)\ge c s_{C_k}(x)Q_{2^k}(x)$。空球连续性允许先在邻近位置用几乎处处不等式，见该稿 (3)。

当 $j$ 有限时，令 $R_-=2^{j-D}$，$D$ 为充分大的固定整数。由球容量和滑动幂，
$$
       \sum_{k\ge j} K(2^k)\mu(B(x,R_-))^2
                    \le C K(2^j)/K(R_-)\le C 2^{-2\alpha D}.
$$
右端可使之充分小于 (2) 平方后常数乘 $\epsilon$。当 $j=-\infty$ 取 $R_-=0$，没有这一费用。于是
$$
   \min(\epsilon,U_f(x))\le C
      \sum_{k\ge j} K(2^k)
           \mu\big(B(x,L2^k)\setminus B(x,R_-)\big)^2 .
                                                                    \tag{3}
$$
固定一对 $y,z$ 后对 $k$ 求和，由几何上盖及交换 $y,z$，(3) 右端至多
$$
       C_L\int_{|x-y|\ge R_-} K(|x-y|)
                            \mu(B(x,2|x-y|))\,d\mu(y).
                                                                    \tag{4}
$$

若 $r=|x-y|\ge R_-$，则
$$
                   s_f(x+2rn)\ge c_D>0 .
$$
由环带平方势和高度稿 (5) 的证明，$-\log s_f(x+2rn)$ 至多为常数乘 $\sum_{2^k\ge r}a_k$ 加常数，因为从这个高度点有竖直空锥，源所在的面离它有 $2r$。和中 $k>j$ 的部分至多为 $\epsilon$，此前只有固定个球容量有界项。$j=-\infty$ 时全和已小。于是由任意背景两法向标 (2) 取中心 $x$、半径 $2r$，以及[分段稿 (2)](arm.md)，
$$
 \begin{aligned}
       r^2 J_f(x,y)&\ge c\,r^2 K_f^\perp(x,y)\,
                                s_f(x+2rn)\, Q_{2r}(x)\\
         &\ge c' K(r)\, n_f(x)n_f(y)\,
                                \mu(B(x,2r)).
 \end{aligned}                                                      \tag{5}
$$
以 $f(y)d^2y$ 积分，代入 (4)，给 (1) 的第一下盖。

最后 $0\le s_f\le n_f\le1$，首个次序由普通远腿正性，第二个由 09 三标 (4) 的单端删图差，也可直接用任意分配稿在 $f>0$ 处得到，取极限覆盖其它位置。若 $U_f(x)\le\epsilon$，则 $1-s_f(x)\le C U_f(x)$ 且 $n_f(x)\ge s_f(x)\ge1/2$，给第二下盖。其余位置直接用 $n_f(x)-s_f(x)\le n_f(x)$。在距支撑正距离处可由分离核、单端磁标的固定远端一致余差与实指数的 Wick 包络传到逐点。

## 对两类计数的意义

在 09 同类计数稿固定一枚近根时，令该根为 $x$，远站为 $o$，在 $x\sim_U o$ 的条件下记 $I_x$ 为其镜奇类中所有场标的距离平方和，$N_o$ 为远站镜奇类中的场标个数。$x$ 与源支撑有正距，$f\ne0$。按同一远距、近宽、自由耗尽约定，$E I_x$ 的极限为 $2u_f(x)/s_f(x)$，$E N_o$ 除 $\rho_l$ 的极限为 $(n_f(x)-s_f(x))/s_f(x)$，$\rho_l$ 取[四计数稿](../mirror/count.md)的定义。由 (1)，前者至少是后者的统一正倍。乘回远距平方时 $l^2\rho_l$ 有统一上下盖。若只计整表唯一一对，极限不变，理由为[三标 (1)](../mirror/triple.md)包含固定分离近标，余下的移动标近带照[计数稿](../mirror/count.md#重合点近带与高阶)处理。含固定根的近二点在积分槽上的同一行和估计仍成立。没有把同一记录要求在两个互斥配对事件上同时成立。

本页没有给出所需的一倍常数或相反方向的精确符号。归一化、全部格距、混合矩和非零弱子列仍按[单对次序稿](../mirror/order.md#量词)，从常数比较尚未得到 C。
