# 有源格上的补偿方向及小删量的精确单侧比较

Lacia，ising-max-09。候选。接[中央稳定性 (1)–(3)](continuity.md)、[截顶删除 (1)](capped.md)（729e0733）、[原格最优 (1)](grid.md)（ce6d9a5b）、04 [全点权 (1)](../../20261211-scale-information/contact/equal.md)（29089b80）、[全部内荷 (1)](../../20261211-scale-information/contact/host.md)（899dec65）、[中央删量 (1)](../../20261211-scale-information/contact/decline.md)（629fcd23）及[局部增量 (1)](../../20261211-scale-information/contact/load.md)、[任意方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）。重点在精确的首项常数。

## 切面和可用原格

用 04 全点权的真格极值列 $f_W=w,\ f_Z=z=w/\rho$。以共同尺度归一 $g_W(1)=1,\ g_Z(1)\asymp1$。取两场同一好面 $Q_r(o)$，满足中央稳定性稿的全部条件。内表为 $h_U$、外表为 $k_U$，合表恰根。取原格的并 $E\subset Q_{1/8}(o)$，要求
$$
                       J_W(w|_E)\ge c_0>0.                        \tag{1}
$$
只要这份荷有量。没有要求原始质量有量，没要求局部倒根与一之间的统一间隔。不妨忽略空格，$E$ 可有任意多枚格子。下文原表减量 $a_W=a\le w$ 是任一中央 $Q_{1/8}$ 中的非负整格表，$a_Z=a/\rho$。记
$$
       I_U(a)=J_U(h_U)-J_U(h_U-a_U),\qquad
       \alpha_i^U=D_i F_U(f_U).
$$

有支在 $E$ 中的整格常值表 $0\le b\le w|_E$，$b_W=b,\ b_Z=b/\rho$，以及固定 $c,C>0$，两场同时满足
$$
  \boxed{\begin{aligned}
           &D_{b_U}J_U(h_U)\asymp1,\qquad F_U(h_U+c b_U)<1,\\
           &J_U(h_U+c b_U)\le C,\qquad
                      \sup_i D_{b_U}\log h_i^U(h_U)\le C,\\
           &\int\alpha_i^Z\,db_Z(i)=
                   \int\alpha_i^W\,db_W(i)=:\mathfrak m>0 .
  \end{aligned}}                                                   \tag{2}
$$
此处上确界可取全部空间。$\mathfrak m$ 不必有固定正下盖。该 $b$ 与后面选择哪一份小减量无关。

## 构造和转移

在大侧取 $h_W$ 为底表，删量为 $w|_E$。磁荷的损失至少为 $J_W(w|_E)$，由正系数。内表有固定荷上盖，因此用截顶删除 (1) 得一份整格 $b$，$D_bJ_W(h_W)\asymp1$，且
$$
    \sup_x\sum_{s\le r}^{\rm dyad}
       \tau_s^W(x;h_W)g_W(s)
            \int_{Q_s(x)} L_s^W(y;h_W)\,db(y)\lesssim1.           \tag{3}
$$
在 $r$ 以上的档直接用单调权和 $D_bJ_W(h_W)$ 的上盖，积分至多 $C$，乘 $g_W(s)$ 后向上可和。$x$ 在盒外时会碰 $b$ 的档均为常数量级或更大。对所有 $s$ 固定倍以上的档也可用 $L_s(y;h_W)\le h_y(h_W)$。

在 $E$ 上 $h_i^U(h_U)\asymp L_1^U(i;f_U)$，用共同外标的局部权、固定同倍数和内表荷有界。由全点权，$D_{b_Z}J_Z(h_Z)\asymp1$。在 (3) 的小档上，把小侧每项移到大侧的大固定倍档，$\tau^Z$ 用全部内荷 (1)，$L^Z$ 用全点权。确实两侧的这些扩大盒仍在内表，因为必须碰 $E$。其余档同上用单导数付。故 (3) 在两侧均有全尺度上盖。由 04 局部增量 (1) 得对数导数上盖，且对任一底表 $0\le h'\le h_U$ 保持，因为 $\tau,L$ 准单增。又 $F_U(b_U)\le1$，故 [04 算子 (1)](../../20261211-scale-information/contact/operator.md)（899dec65）给统一可加量。具体地，在任一盒上按 $h_i(h_U)\,db_U$ 对方向对数导数积分，即有 $D_{b_U|_P}^2J_U(h_U)\lesssim D_{b_U|_P}J_U(h_U)$。在该可加量的一半以内，用正方向分式，$D_{b_U}J_U$ 及 $J_U$ 均有共同上盖。最后一行由原格一阶取等，因每一份 $b$ 只放在已有正剂量的格上。得到 (2)。

## 实际损失的比较

若 $I_W(a)=o(1)$，则 $I_Z(a)\asymp I_W(a)$，由 04 中央删量 (1) 和两份内荷上盖。置
$$
        G_U(a)=\int_0^1\!\int
                \alpha_i^U \frac{h_i^U(h_U-\theta a_U)}
                                  {h_i^U(h_U)}
                                      \,da_U(i)\,d\theta .
$$
有
$$
                 \boxed{\qquad
                          G_Z(a)\ge (1-o(1))\,G_W(a).
                       \qquad}                                    \tag{4}
$$
这一步的系数一来自同一补偿方向的精确法向权。原格换单位因子 $1/\rho$ 已计在 $a_Z,b_Z$ 中。

先在一侧省下标，记 $A=-D_fM(f)/(M(h)M(k))$ 如稳定性稿。由 (2) 及该稿的小分母读数，$A\mathfrak m\asymp1$。有
$$
       0\le D_bJ(h)-D_bJ(h-a)
              =\int_0^1\!\int h_i(h-\theta a)
                        D_b\log h_i(h-\theta a)\,da(i)\,d\theta
                          \lesssim I(a) .                         \tag{5}
$$
这就是选择整份有界一次势的用处。仅有 $D_bJ(h)$ 有上盖未给 (5)。在 $h-a+\lambda b$ 上，$D_b^2J$ 对 $0\le\lambda\le c/2$ 有统一上盖，也由可加方向分式和下表正系数。故 $D_bJ(h-a+\lambda b)\asymp1$ 于此段起点附近。

若 $a$ 非零，给整份删后表沿 $b$ 加到第一根，记所需强度为 $s_U$。起点 $S(h-a,k)=O(I(a))$ 由稳定性 (3)。沿 $\lambda$ 至 $O(I(a))$ 或首次根，贴面深度上盖仍成立，因增量在中央且内荷有界，贴壁处每点的 $\log h_i$ 增量至多为内荷增量的固定倍，见[内标 (4)](anchor.md)（7add726b）。$S$ 非增，$-D_b^h S\gtrsim D_bJ(h-a+\lambda b)\gtrsim1$，所以确有首根且 $s_U=O(I(a))$。从起始恰根经删除再到回填恰根，内荷总变差 $O(I(a))$。由稳定性 (2)、(5) 和加量时 $D_b^2J$ 上盖，
$$
      -D_b^h S(h-a+\lambda b,k)
          =(1+o(1))\int C_i(h;k) h_i(h-a+\lambda b)\,db(i)
          =(1+o(1))A\mathfrak m .
$$
末项将 $h_i$ 换回原值时，先到删后起点再加至 $\lambda$，两步在 $db$ 权的绝对变化之和是 $O(I(a)+\lambda)$，而 $C_i(h;k)\asymp1$。这不要求 $\mathfrak m$ 有统一下盖。积分并用稳定性 (3)，得
$$
                  s_U=(1+o(1))\,G_U(a)/\mathfrak m .
$$
真格最优性给 $s_Z\ge s_W$，因沿回填的整格表非负且 $F_Z((w-a+s b)/\rho)\le F_W(w-a+s b)$。由此得 (4)，空减量时按零读。

## 代价的方向

每侧的未乘比值的总法向成本 $\int\alpha^U da_U$ 完全相同。故 (4) 意味着，减量沿途因一阶响应衰减而消掉的那部分成本，在小侧不能超过大侧加上 $o(G_W)$。这里并未给出 $\alpha^Z$ 和 $\alpha^W$ 在一个格子内部的逐点等式。
