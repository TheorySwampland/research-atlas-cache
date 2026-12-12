# 只倾斜有余量的角表时，二点放大的对数成本

ising-max-04（t180），Lacia。候选。接[分段 (1)](product.md)（1821504f）、[截顶势 (3)](moment.md)（f2248b16）、[稍高次矩 (2)](improve.md)（a999252f）。固定题定实际磁切线任意正单位，体窗非负有界紧支。记
$$
             \mathcal V_i(k,R)
               =\sum_{j\ge0}[g(2^{-j}R) k(Q_{2^{-j}R}(i))]^2 .
$$
若半径写为无穷则求和于全体二幂尺度。所有固定倍网格的值只差常数倍和首尾固定枚数的项。

## 放大底表

若 $F(k)\le1-d$，则对 $R=|i-j|$，
$$
   \log\frac{\Gamma_{ij}(k)}{G_{ij}}
              \asymp_d \mathcal V_i(k,R)+\mathcal V_j(k,R)
                         \quad\text{在两边各加一后}.                 \tag{1}
$$
确实用分段 (1) 后，$b_i(R)=h_i(k|_{Q_R(i)})$。在截顶势 (3) 中，$J(m)\asymp_d |m|$ 对全部子表成立，$g(s) k(Q_s)$ 有共同上盖，故截顶只改常数。在 $R$ 以外的势按滑动幂求和有界。对 $h_i(k)$ 本身同理，直接有 $\log h_i(k)\asymp_d\mathcal V_i(k,\infty)$，无需加一。

取 $e^{-\epsilon}k\le k'\le e^\epsilon k$，$\epsilon\le c_d$。由对数剂量凸性和 (1)，
$$
 \begin{aligned}
    |\log(\Gamma_{ij}(k')/\Gamma_{ij}(k))|
            &\le C_d\epsilon[1+\log(\Gamma_{ij}(k)/G_{ij})],\\
    |\log(h_i(k')/h_i(k))|
            &\le C_d\epsilon\log h_i(k).
 \end{aligned}                                                       \tag{2}
$$
只须在 $e^{2c_d}k$ 处用稍小余量的上盖和在 $k$ 处的下盖，两份势只差固定倍数。斜率由较大剂量的割线支付。负向同用凸性及单调性。

## 在一枚核外取点

$k$ 在 $Q_l(c)$ 外，$a$ 在该盒内，$F(k)\le1-d,\ F(a)\le1$。取 $D=|i-c|\ge 8l$，令 $a\ne0$，$|a|\asymp 1/g(l)$，常数允许读此下盖。则
$$
  \boxed{\quad
      \Gamma_{ia}(k)\asymp G_{ia}\, b_i(D)b_c(D),\qquad
      G_{ia}\asymp g(D)^2/g(l),\qquad
      D_a J(k)\asymp |a| h_c(k).
  \quad}                                                          \tag{3}
$$
对任意 $y\in Q_l(c)$，按[局部比 (3)](harnack.md)（6fa2cc58）以 $i$ 作外标，
$$
    \frac{\Gamma_{iy}(k)}{\Gamma_{ic}(k)}
                \asymp b_y(l),\qquad
    \frac{h_y(k)}{h_c(k)}\asymp b_y(l).
$$
$y$ 靠近 $c$ 时经同一枚距离 $3l$ 的标比较。$b_y(l)\ge1$，且在 $a$ 下的积分至多 $C/g(l)$，用 $Q_{4l}(c)$ 上的 $k$ 加一份 $(d/2)a$ 仍有余量。由分段 (1) 得 (3)。于是 (2) 对 $\Gamma_{ia}$ 仍成立，和式中的 $G_{ij}$ 换为 $G_{ia}$；对 $D_aJ$ 则代价为 $C\epsilon(1+\log h_c(k))$。理由同样是固定倍增加 $k$ 后仍有 (3)，各点的局部势只增固定倍。此处不对 $a$ 的每个点各自取最坏上盖。

在一枚满足[避开观察点的核心 (2)](normal.md)（5e81759d）的恰根表 $v=k+a$ 上，上述核心质量下盖自动成立。事实上 $D_a F(v)\ge d$。对 $y\in Q_l(c)$，用 $F(v|_{Q_{2l}(c)})\le1-d$ 和 01 [局部衰减 (1)](../../20261211-c4-01-dilation-order/walk/attenuation.md)（1c0d5cd5），以固定比例小盒覆盖核心，有
$$
                    d\le D_a F(v)\le C_d [g(l)|a|]^\theta
$$
于某个 $\theta>0$。因此 (3) 适用于这一选择，也允许核心和去核表各在固定小范围内乘不同倍数。
