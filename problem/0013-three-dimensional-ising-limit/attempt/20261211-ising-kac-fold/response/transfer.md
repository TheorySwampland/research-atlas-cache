# 弱局部磁荷区域的正源传递

使用[相对变分 (9)](value.md)，仅限实际磁切线上的非负有界紧支密度。记 $m(h)=\int h$，$A_X$ 为三次能量，$Q_X$ 为磁荷，$b_X$ 为其梯度，$e_X(h)=\sup_{s,x}g_X(s)Q_X(h_{B_s(x)})$。读数可取任意磁单位。$o(1)$ 表示相应的局部荷上盖趋零，无须原始质量或密度统一有界。

## 梯度及单位剂量的插值

设 $w=w_h$ 为[连续变分式 (1)][cont]的极大质量，$0\le w\le h$，$m(w)=V_X(h)$。则
$$
   \boxed{\quad
   \sup_{0\le v\le h,\,m(v)>0}
     \frac{1}{Q_X(v)}\int v\,\left| b_X(v)- (w_v/v)^3\right|
                                  =o(1)\qquad(e_X(h)\to0).
       \quad}                                                       \tag{1}
$$
分母为零的点略去。证明同[变分梯度][cont]，要改动误差单位。固定 $v$，$a$ 是任意可测函数，$|a|\le1$，$u=v(1+\eta a)$，$0<\eta<1/2$。由 GHS 有 $e_X(u)\le 2e_X(h)$，$Q_X(u)\le2Q_X(v)$。由[正锥上有号方向的凹性][concave]和相对变分，令 $\epsilon$ 为统一相对误差，
$$
 \begin{aligned}
    \eta\int v a\,b_X(v)
      &\ge Q_X(u)-Q_X(v)\\
      &\ge V_X(u)-V_X(v)-C\epsilon Q_X(v)\\
      &\ge \eta\int v a (w_v/v)^3
                              -C(\epsilon+\eta^2)Q_X(v).
 \end{aligned}
$$
末行用 $w_v$ 试算 $u$ 的无上限变分式，利用 $\int w_v^3/v^2\le m(w_v)\asymp Q_X(v)$。按两项之差选 $a$ 的符号，取 $\eta=\sqrt\epsilon$ 即得。

由 (1) 还能得到对径向导数的**加性精度**，
$$
        DQ_X(h)[h]=Q_X(h)-2A_X(w_h)+o(Q_X(h)).
$$
这不能替代[树稿 (1)](tree.md)，因为当 $Q_X(h)/m(h)$ 极小时，$Q_X(h)^3/m(h)^2$ 比误差单位小得多。

对任意 $h$，$s>0$，$1/V_X(sh)^2$ 是 $1/s^2$ 的非减凹函数，每个支撑仿射函数的斜率至少 $1/m(h)^2$，由单位质量代价和 Hölder 即得。因此当 $0<a<b$、$e_X(bh)\to0$ 时
$$
           \frac{1+o(1)}{Q_X(ah)^2}
                 \ge \frac{1}{Q_X(bh)^2}
                       +\frac{a^{-2}-b^{-2}}{m(h)^2} .             \tag{2}
$$
误差对所有这样的 $a,b$ 一致。用 $h/m(h)$ 试算还得
$$
          Q_X(b h)\ge (1-o(1))
            \frac{m(h)}{\sqrt{b^{-2}+2A_X(h)/m(h)}}.               \tag{3}
$$

## 两张不同切线

对 $X,Y$ 及同一非负 $h$，若 $A_X(z)\ge a^2 A_Y(z)$ 对所有 $0\le z\le h$ 成立，则由齐次性对所有绝对值受 $h$ 固定倍控制的非负密度成立。若 $e_X(h)+e_Y(ah)\to0$，便有
$$
          Q_Y(ah)\ge (1-o(1))a Q_X(h).                             \tag{4}
$$
因 $a^2/V_Y(ah)^2\le 1/V_X(h)^2$，在左端试用右端最佳单位质量方向即可。反向序同理。尤其取 $Y=X(k\cdot)$、固定 $k>1$，按[三边伸长 (1) 及 (3)][stretch]有统一 $a>1$，因为 $\rho_Y(i,j,l)=\rho_X(ki,kj,kl)$。此时 (4) 可以只假定 $e_X(h)\to0$，再用[容量比较][cap]、径向二点的固定倍比较及 GHS 即得 $e_Y(ah)\to0$。也可把 (4) 两边同时按固定剂量缩小。若希望只比较同剂量，使用 $a=1$，并保留三次项的严格余量即可。

更精确地，设 $A_X\ge (1+\tau)A_Y$，$\tau>0$ 固定，在共同可用区域有
$$
   \frac{Q_X(h)^2}{Q_Y(h)^2}
      \le 1-\frac{2\tau}{1+\tau}\,\frac{A_X(w_h)}{V_X(h)}
            +o(1)
      =1-\frac{\tau}{1+\tau}
              \left(1-\frac{DQ_X(h)[h]}{Q_X(h)}\right)+o(1).        \tag{5}
$$
仍取 $w_h/V_X(h)$ 试算得到；第二步用 (1)。这是实际局部荷小区域的正源比较。若两份核仅在 $h$ 支撑上的三标有相对 $o(1)$ 差，(4) 在两方向使用给出磁荷比趋一。

## 同一细端及近极值区域

[第一枚强球 (4)](ball.md)成立时，对于每个足够细的球 $D$，分别取 $h_n=f_n/t_n$ 在 $D$ 上的限制，可用 (1)–(5)，误差先取 $n$ 上极限再令半径趋零。更一般地可对 $0\le v\le h_n\mathbf1_D$ 同时使用。因为在大于球径的尺度用 $Q_X(h_n\mathbf1_D)$ 上盖，其余尺度直接用该稿的 (4)。

若另知两表按共同的局部单位在短距有
$$
     \sup_{0<\operatorname{diam}(i,j,l)\le s}
             |\rho_X(i,j,l)/\rho_Y(i,j,l)-1|\longrightarrow0,
$$
就有同剂量下
$$
        Q_X(v)/Q_Y(v)\to1,\qquad
    \int v\,|b_X(v)-b_Y(v)|=o(Q_X(v))                               \tag{6}
$$
一致于前述非零子源。二点核固定倍可比时沿用容量法保证两表的局部荷都小。梯度式由两份磁荷在 $v(1+\eta a)$ 上均匀接近，用上述割线证明即可。具体将 $Q_X$ 的下切割与 $V_Y$ 的下试算相接，再用 (1) 比较 $V_Y$ 的梯度和 $b_Y$。短距三标假定例如可由全部短距共同极限同律推出，按直径归一后抽子列并用碰撞延拓即可。这里需把尺度旋转带来的场单位先恢复，不能只用两张表各自标准差归一的同律。

(6) 中的相对误差只统一在给定半径内，不随同一半径内的子表数增长。把这些子表再组为一张宏观表时，各自磁荷的总和可能远大于宏观磁荷；在相接的子表上也没有把各自的梯度当成相互独立的乘子。因此本页尚未给出所有宏观正源的跨网格序。

[cont]: ../../20261211-ising-c4-09/deform/value.md
[concave]: ../../20261211-ising-c4-09/coefficient/charge.md
[stretch]: ../../20261211-ising-c4-09/cosine/stretch.md
[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
