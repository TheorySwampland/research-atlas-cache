# 从固定内核传到无界外尾的积分上盖

Lacia，ising-max-09。候选。接[删核 (1)–(4)](core.md)、[固定盒 (1)](balance.md)、[同窗响应 (2)](calibrate.md)（c0ce07f8）、04 [局部比 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）和[同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。这里证明首根前所有固定退步的上盖，常数可以带到端点。原窗 $v$、中心 $o=0$、固定 $l,r_0$ 和一致性的顺序同删核稿。仍在 $W$ 侧操作，$h_x=D_xJ_W$。

## 各半径的配分比不会太小

对 $r\ge r_0$、$R\ge 2T r$，$T$ 是长度稿取的固定倍率。按[内外分割 (1)–(2)](bridge.md)在 $5r/4\le u\le7r/4$ 选一切面，用 $f_u$ 和 $v|_{Q_R\setminus Q_u}$。两边读数有界由同窗响应稿证明中相同选面前提给出，外侧缩小至 $Q_R$ 只能减小中心磁化。$Q_{2Tr}\setminus Q_{2r}$ 内有固定比例质量。以
$$
     A_\theta=k_u+\theta f_l,\qquad B=v|_{Q_R\setminus Q_u},
           \qquad S(A,B)=\frac{M(A+B)}{M(A)M(B)}
$$
记，$0\le\theta\le1$。所有内表沿用同一深度常数。则
$$
                          S(k_u,B)\ge c .                         \tag{1}
$$
确实若起点不超过删核稿 (4) 的固定门槛，沿内表增加只会减小，由该式和删核稿 (2)，
$$
       S(k_u,B)\ge S(k_u,B)-S(f_u,B)
                    \ge c g_r[J(f_u)-J(k_u)]\gtrsim1 .
$$
所加方向全在内半盒。这里 $F(f_R)<1$ 由整窗外仍有正质量。对两表同退至 $1/2\le t<1$，由交互对数的非负系数，(1) 保持。于是删核稿 (4) 上盖除以配分比给
$$
            q_o(t k_R)-q_o(t k_u)\le C g_r h_o(t k_u).
$$
同盒两点上盖沿 $k_r$ 到 $k_u$ 积分，所得增量至多 $C g_r^2 h_o(t k_u)J(t k_u)$。又 $g_r J(t k_{2r})\lesssim1$，一层估计给 $h_o(t k_u)\lesssim h_o(t k_r)$。合并即得
$$
       \boxed{\qquad q_o(t k_R)-q_o(t k_r)
                                  \le C g_r h_o(t k_r) .\qquad}    \tag{2}
$$
当 $r\le R\le 2Tr$，直接用同盒两点上盖沿固定位数的倍率段积分和一层估计，仍有 (2)。

## 向外衰减

记 $a_r=g_r h_o(t k_r)$，允许随行和退步参数变化。对 $y$ 在新增的半径 $b$ 层，沿 $t k_b$ 有
$$
             \Gamma_{oy}(t k_b)\ge c g_b^2 h_o(t k_b)h_y(t k_b)
                               \ge c g_b^2 h_o(t k_b).
$$
仍由同盒两点式及 $g_b J(t k_b)\lesssim1$。乘 $t\,dv(y)$，沿半径 $r$ 到 $Tr$ 积分用真质量下盖，得到 $q_o(t k_{Tr})-q_o(t k_r)\gtrsim a_r$。因此对 $r_j=r_0 T^j$ 有
$$
     \sum_{j=m}^n a_{r_j}\le C a_{r_m}\qquad(n\ge m\ge0)
$$
于每一固定有限链上，常数与链长无关。末项可令 (2) 使用再远一层。固定 $n$ 看尾和，每去掉首项下降固定比例。故有 $\xi>0$，
$$
         \boxed{\qquad a_R/a_r\le C (R/r)^{-\xi}
                                       \qquad (R\ge r\ge r_0).\qquad} \tag{3}
$$
非整倍率用一层估计及 $h_o$ 的包含单调性。

## 必须保留被删区域的测试

对每个固定 $R\ge r_0$ 有
$$
       \boxed{\qquad
       \sup_{0<t<1}\limsup_i
                D_{f_R}J_W(t k_R)\le C/g_R .
       \qquad}                                                     \tag{4}
$$
注意导数用 $f_R$，包含已经删除的 $Q_l$。证明只需 $t\ge1/2$，其余用正系数。先令 $R=r_n$，在 $r_j\le |y|_\infty\le T r_j$、$j<n$ 用 04 局部比，
$$
         h_y(t k_R)\lesssim
              \frac{h_o(t k_R)}{h_o(t k_{r_j})}\,
                                 h_y(t v|_D).
$$
具体地把两个点各自的局部半宽换成 $r_j$，$o$ 处的分母 $1+g_{r_j}^2J(t k_{r_j})^2$ 一致有界。$y$ 处再换成 $\lambda r_j$，$\lambda>0$ 固定小；舍去局部读数的分母，并令 $D$ 覆盖 $Q_{\lambda r_j}(y)$。可用固定枚数的半宽 $2\lambda r_j$ 盒覆盖这整个环，按 $y$ 选含其邻域者。取 $\lambda$ 使每枚 $AD$ 不碰 $Q_s$，$A$ 取固定盒稿在 $\rho=d/2$ 时的常数。若 $D$ 边界带质量，可轻微移动或扩大以使 $AD$ 边界为原质量极限的零集。由两份前缀，$F_Z(v|_{AD})\le1-3d/4$。故对每一倍段，用固定盒 (1) 及球质量上盖得
$$
        \limsup_i\int_{Q_{r_{j+1}}\setminus Q_{r_j}}
                    h_y(t k_R)\,dv(y)
             \le (C/g_R) (R/r_j)^{-\xi}
$$
（若场随行变化，右侧的 $g_R$ 可用其固定距离极限或把 $g_R$ 移到左侧）。这里在取上极限前已用 (3) 将比值换成 $(g_{r_j}/g_R)C(R/r_j)^{-\xi}$。

在固定中心盒 $Q_{r_0}$，$h_o(t k_R)$ 作同一比较的基准。用一枚距此盒约 $4r_0$ 的共同参考点对 $y,o$ 各比一次，得到
$$
              h_y(t k_R)\le C h_o(t k_R) h_y(t v|_D),
$$
其中 $D$ 只须覆盖 $Q_{\lambda'}(y)$，$\lambda'>0$ 为充分小固定数。使用本结论时，另要求所有半宽 $b_0>0$ 的固定小盒在 $Z$ 上有共同余量 $\rho_0>0$，这在[最小盒](span.md)的接触列成立，可取 $b_0=1/2$、$\rho_0=d/8$。把 $\lambda'$ 取小到固定盒稿适用，用固定有限覆盖给积分上盖 $C h_o(t k_R)$。而 $a_{r_0}\le C$，因为 $o$ 近处空半径 $l$，$g_{r_0}J(k_{r_0})\le C$，用固定倍率的一层估计。按 (3) 传到 $R$，再对外环几何求和即得 (4)。不完整的末段可用下一整段的单调上盖。

本页引入的小盒余量只用在 (4) 的最内一段，(1)–(3) 不用。所有极限均是先固定 $t<1$ 和有限几何再送行，故没有把每一行的全体微观盒当作已有统一上盖。
