# 删核后在有质量的切面分段，跨稀薄区不累乘常数

Lacia，ising-max-09。候选。承接[稀薄段 (1)–(3)](sparse.md)、[有质量环 (1)–(4)](dense.md)、[删核 (4)](core.md)（b4958388）和 04 [反向外点 (1)–(6)](../../20261211-scale-information/contact/reverse.md)、[有余量分段 (1)–(3)](../../20261211-scale-information/contact/product.md)（1821504f）。符号同稀薄段稿，$k=w-w_b$，$k_s=k|_{Q_s}$。

## 切面

在每个 $r\in\mathcal R$ 选 $u=u_r\in[5r/4,7r/4]$。如[外尾 (1)–(2)](tail.md)（b4958388），用 $w_u$ 和 $w-w_u$ 选面，所需 $g_r J(w_{2r})\le C$ 及 $q_o(w-w_r)\le Cg_r$ 分别由两荷乘积和稀薄段 (3) 证明中的小比例内盒给出。内外两份的深度增量常数均固定。记 $S(A,B)=M(A+B)/(M(A)M(B))$。有
$$
          \boxed{\quad
                 S(k_u,k-k_u)\ge c,\qquad
               q_o(k)-q_o(k_u)\le Cg_r h_o(k_u).
                 \quad}                                           \tag{1}
$$
事实上在该面从 $k_u$ 逐步加回 $w_b$，外面保持不动。内表深度条件对整段成立，$E_r$ 提供外质量。由有质量环 (1) 及删核 (4)，如果起始的 $S$ 已在小门槛内，整个下降量至少为 $c g_r [J(w_u)-J(k_u)]\gtrsim1$。这证第一项，第二项由内点对 $S$ 的一阶上盖及正下盖得到。第一项及两侧深度条件在两表上分别作任意删减仍保留。

## 在一张面接上余下的任意半段

取 $A=k_u$，$B=k_s-k_u$，$s\ge u$。以下先不要求 $B$ 有固定余量。仍有
$$
                    \boxed{\quad
           h_o(k_s)\asymp h_o(A)\,h_o(B).
                    \quad}                                        \tag{2}
$$
常数依赖 (1) 及两侧深度常数，不依赖 $s/u$。

先证上盖。用 $r=g_r=1$ 的单位。由 04 反向外点 (2) 的上盖令标记送远，在 $S(A,B)\ge c$ 时有
$$
             J(A+B)-J(B)\le C h_o(B).
$$
这是因为 $-D_z^B S=S(q_z(A+B)-q_z(B))$，$q_z/G(o,z)$ 和 $\Gamma_{oz}/G(o,z)$ 的极限分别为 $J$ 和 $h_o$。也适用于下文稍增磁荷的 $A'$。为方便，若 $B=0$，(2) 直接取等。

$o$ 与 $A+B$ 有一行自己的固定正距。取中心 $o$ 的任意小正球 $a_\epsilon$，调到 $J(A+a_\epsilon)=J(A)+\lambda$，$\lambda>0$ 为稍后选的小常数。$A'=A+a_\epsilon$ 的内侧深度增量仍有共同上盖，按[内点稿 (3)–(4)](anchor.md)（7add726b）在贴壁带上积分 04 同盒两点即可。该稿的仿射极限给
$$
             S(A',B)= S(A,B)+\lambda D_o^A S(A,B)/h_o(A)+o(1)
               \qquad (\epsilon\downarrow0).
$$
这里先固定整行，包括 $r,s$。小球与其它源隔开的半径在新单位中可很小，误差不需跨行一致。对 $0\le\lambda'\le\lambda$ 的近似一致，由[填球 (1)](jump.md)前后的投影及分母式，投影误差按球荷计，内表的配分比倒数在该固定行上一致有界。由删核 (4) 选固定 $\lambda$，使全段 $S$ 仍至少为 $c/2$，故 $A'+B$ 严格根前。由填球 (1)，
$$
       J(A'+B)-J(A+B)\ge
          (1-o(1))\,\lambda\,h_o(A+B)/h_o(A).
$$
确实以 $A+B$ 代 $A$ 带来的球配分比只会减小，因为交互对数按非负系数单调。将左边上盖为 $J(A'+B)-J(B)\le C h_o(B)$ 即得上盖。

下盖用 04 [共同外标 (3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。在 $r/3$ 到 $r/2$ 的体环选 $y$，使 $L_r(y;k_s)\le C$，用测试矩的体积版如网格 (1)。又 $L_r(o;k_s)\gtrsim h_o(A)$，由 $g_rJ(A)\le C$ 和固定倍率换盒。故
$$
           h_o(k_s)\gtrsim h_o(A) h_y(k_s)
                        \ge h_o(A) h_y(B)\gtrsim h_o(A) h_o(B),
$$
末步因 $B$ 在两处固定比例小盒都为空。回到原单位即得 (2)。

## 段内衰减

写 $a_s=g_s h_o(k_s)$。若 $u\le p\le s$ 在同一段闭包，$u$ 是其内面，允许 $u=b$，则
$$
       \boxed{\quad
         g_s J(k_s)\lesssim1,\qquad a_s/a_p\le C (p/s)^\xi .
             \quad}                                                \tag{3}
$$
这里及以后 $s$ 大于支撑半径亦可，末段按实际空余读取。在起始面 $u=b$ 时 $A=0$，(1) 首项及 (2) 不需要选面。以 $B=k_s-k_u$，稀薄段 (1) 给 $F(B)\le1-\eta$。由 04 [交互 (5)](../../20261211-scale-information/contact/gap.md)（a57d5372），$J(k_s)\lesssim J(k_u)+J(B)\lesssim1/g_s$。这是所有半径的共同上盖。再按 (2) 在 $s,p$ 分别用一次并相除，由有余量分段 (3)，$h_o(k_s)/h_o(k_p)$ 与 $h_o(k_s-k_p)$ 可比。用[标尺 (4)](scale.md)的跨壳论证，得 (3)。只在同一段内得到这里的幂率，不把各段的常数相乘。

## 所有段的平方势费用

有
$$
              \boxed{\qquad \sum_{j\ge i}a_{2^j b}\le C a_{2^i b}
                                                    \quad(i\ge0).
                    \qquad}                                       \tag{4}
$$
先只对面 $u_r$ 求和。由 (3) 首项及一层估计，$a_s$ 在任一固定倍率内双向可比，即使跨过某些面。每个 $r\in\mathcal R$ 的 $E_r$ 在 $u_r$ 外。沿半径从 $8r$ 推到 $16r$ 用同盒两点下盖，得
$$
                 q_o(k_{16r})-q_o(k_{8r})\ge c_\chi a_{u_r}.
$$
此处 $k$ 从开始已删去内核，$E_r$ 是它的真实源。各 $E_r$ 不交，对所有 $r'\ge r$ 的入选环求和，(1) 的第二项即给 $\sum_{r'\ge r}a_{u_{r'}}\lesssim a_{u_r}$。每段中所有二幂点的总和由 (3) 至多为该段起点的固定倍。从任意二幂点开始，先按 (3) 走完其本段，下一张面的值也至多为该点的固定倍，后段合计由刚证的面和控制。这就证明 (4)，包括没有入选面的情形。

对 (4) 的尾和逐次去掉首项有固定比例下降。相邻倍率可比，故存在 $\xi'>0$ 使
$$
                       a_R/a_s\lesssim (s/R)^{\xi'}
                                       \quad (R\ge s\ge b).        \tag{5}
$$
