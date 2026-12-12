# 逐段比较两个首根最优表的留数和截断余量

Lacia，ising-max-09。候选。接[同时孤立 (1)–(4)](optimal.md)、[标尺 (1)–(5)](scale.md)（ce6d9a5b）、[边层 (3)–(6)](rim.md)（702a92c0），04 [分段 (1)–(3)](../../20261211-scale-information/contact/product.md)和[内核外推 (1)](../../20261211-scale-information/contact/amplify.md)（1821504f）。不使用跨场截顶平台或两场先在无限维取等。

## 截断的两侧

沿用同时孤立稿，$\Delta_Z\ge d>0$。按标尺稿选中心 $o$，固定 $s=g_{Z,1}=1$、$b$，$z,w$ 为两张自身 $F=1$ 的表。以下用 $u=z,w$ 对应场 $U=Z,W$，$g_r$ 用 $Z$ 的二点根。两表均有
$$
            F_U(u|_{Q_{2b}}),\quad F_U(k^U)\le1-\eta,\qquad
                         k^U=u|_{Q_b^c},                           \tag{1}
$$
其中 $\eta>0$ 固定。对 $R\ge b$ 记
$$
       P_R^U=h_o^U(k^U|_{Q_R}),\quad
       p_R^U=\lim_{l\downarrow F_U(u_R)}
                      (l-F_U(u_R))J_U(u_R/l),\quad
       u_R=u|_{Q_R},\quad \delta_R^U=1-F_U(u_R).
$$
有固定 $R_1$，对所有 $R\ge R_1$，
$$
   \boxed{\qquad
         \delta_R^Z\asymp\delta_R^W,\qquad
              p_R^Z\asymp P_R^Z\asymp P_R^W\asymp p_R^W .
          \qquad}                                                  \tag{2}
$$
零余量允许出现在两侧。特别取 $b\le r<R$，则
$$
           h_o^Z(z|_{Q_R\setminus Q_r})
                       \asymp h_o^W(w|_{Q_R\setminus Q_r}),          \tag{3}
$$
不要求每个固定倍率段上有正质量，常数不读 $R/r$。每侧仍用按自身首根归一的剂量。

## 从内核传到任意半径

在 (1) 下，标尺稿 (3)–(4) 在**两侧**分别成立。特别 $g_R P_R^U\lesssim R^{-\xi}$，两侧可统一缩小指数。每个半径 $R$ 至 $2R$ 的环上，
$$
       \int_{Q_{2R}\setminus Q_R} D_x F_U(u)\,du(x)
                    \lesssim g_R P_R^U
\quad(R\ge 8b),                                                     \tag{4}
$$
由标尺 (3) 再用固定小比例覆盖，各盒上 $L_R$ 的积分以稍大盒的径向导数支付，仍有 (1) 的余量。按标尺 (4) 向外求和，则 $D_{u-u_R}F_U(u)\lesssim R^{-\xi}$。由凸性先有 $\delta_R^U\lesssim R^{-\xi}$，再由边层 (6) 得充分大 $R$ 时
$$
                     \delta_R^U\asymp D_{u-u_R}F_U(u) .
$$
网格 (1) 在有源区给两法向可比，故余量可比。

$u_R/F_U(u_R)$ 在 (1) 中仍有 $\eta/2$ 的双侧余量。用 04 内核外推 (1) 次行，得到 $p_R^U\asymp h_o^U(k^U|_{Q_R}/F_U(u_R))$。换回原剂量只付有界倍数，事实上对数误差为 $O(R^{-\xi}\log(2+R))$。依 04 分段 (1) 末行，在 $1\le t\le1/F_U(u_R)$ 沿 $t k^U|_{Q_R}$ 求 $\log h_o^U$ 导数。每个二幂层 $r$ 至 $2r$ 的费用至多
$$
        C g_r D_{k^U|_{Q_{2r}\cap Q_R}}J_U(t k^U|_{Q_{6r}\cap Q_R})
                                                       \le C ,
$$
用固定余量和球质量即可。内端从半径 $b$ 起，故得所述误差。留数随窗的常数倍一次齐次。

## 质量很稀时的定位

取 $r_j=8b\,2^j$，$m_j=g_{r_j}|w|_{Q_{2r_j}\setminus Q_{r_j}}$。有
$$
       0\le\log(P_{2r_j}^U/P_{r_j}^U)\le C m_j^\theta
                                                                    \tag{5}
$$
对某个 $\theta>0$。由 04 分段 (3) 去掉内层，若直接使用会多一个固定常数。这里在 $k^U|_{Q_{r_j}}$ 上直接加入下一层。按 04 分段 (1) 末行，费用至多 $C g_{r_j}$ 乘整张两倍盒在该层方向的 $J$ 导数。边层 (3) 给 (5)。

称 $j\ge1$ 为可用，如果 $m_j>0$ 且
$$
                m_{j-1}+m_j+m_{j+1}\le 8m_j .
$$
在这样的环内，用标尺 (3) 时把局部半宽缩至 $r_j/16$，由 (1) 及径向导数上盖，$L$ 对原表在该环的积分不超过 $C m_j/g_{r_j}$，因扩大覆盖只碰三层。$L\gtrsim1$ 给反向。因此 (4) 左端与 $g_{r_j}P_{r_j}^U m_j$ 可比，两侧的 $P$ 在此层可比。

一段连续不可用指标内，任一正 $m_j$ 至少有一邻项大于 $3m_j$。往该邻项走，每步同比增长且不能折返，直到离段或碰零号。所有 $m_j\le C$。因此 $m_j^\theta$ 在整段可和且和有统一上盖，按距离两端的几何级数求和即可，单侧无穷段同理。由 (5) 在任一整段上比较 $P$ 只付固定倍。首层两份 $P$ 都与一可比，由内点空盒及固定倍率一层估计。至此得 (2)，(3) 再用一次 04 分段 (3)。
