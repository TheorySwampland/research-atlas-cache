# 有质量的一层强制其内圈有相称的磁荷差

Lacia，ising-max-09。候选。接[外层标尺 (1)–(5)](scale.md)、[网格 (1)–(2)](grid.md)、[删核 (2)–(4)](core.md)（b4958388）及 04 [同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。本页 $J,h_x,\Gamma,q_x$ 都取 $W$，$g_r$ 与其二点根可比。$a$ 在此表示待删除的 $W$ 内核。保留[外层标尺](scale.md)的中心、半宽 $b$、$P_r,d_r$ 和两个根上表。

## 给定外环

固定 $m>0$、$L\ge4$，且 $r$ 充分大，若
$$
                   g_r |w|_{Q_{Lr}\setminus Q_{2r}}\ge m ,
$$
则记 $w_r=w|_{Q_r}$、$a=w_b$、$k_r=w_r-a$，有
$$
   \boxed{\qquad
           c/g_r\le J(w_r)-J(k_r)\le J(w_r)\le C/g_r .
   \qquad}                                                         \tag{1}
$$
常数可读 $m,L$ 及外层标尺稿的固定参数。允许内核与外环之间隔任意多层空区。上盖直接由两荷乘积。在有同一份外环的前提下也可以将 $r$ 换成任一预先固定的小比例，只须在选择足够大半径及常数时计入该比例。

## 控制中心点的磁化

选 $x\in Q_b$，使 $q_x(w_{2b})+h_x(w_{2b})\le C$，可由固定余量、球质量及以体积平均的 $G(x,w_{2b})$ 与 $h_x$ 得到，见 04 [分段 (1) 的证明](../../20261211-scale-information/contact/product.md)（1821504f）。为使 $q_x(k_r)$ 在删核后易控，可以把 $x$ 限于 $Q_{b/8}$；选择 $b$ 时让 $Q_{\eta b}(o)$ 的正质量满足[外区 (5)](basin.md)所需的更小比例，并将 $x$ 限于 $Q_{\eta b}(o)$ 即可。该盒体积仍有固定正下盖。于是
$$
              q_x(k_r)\le C,\qquad
                    h_x(k_r)\le1+q_x(k_r)J(k_r)\lesssim1/g_r .
                                                                    \tag{2}
$$
由外层标尺 (1) 及 $x$ 的选择，$\alpha_W(x)\asymp1$。

对 $2b\le u\le r$，
$$
       \frac{h_x(w_u)}{1+g_u^2 J(w_u)^2}\lesssim\frac1{g_u^2 P_u}.
                                                                    \tag{3}
$$
确实左侧与 $L_u^W(x)$ 可比，由共同外标的固定比例换盒。右侧用距 $o$ 为 $u$ 量级的一枚 $y\in P$，其中 $P$ 是网格宿主。可取 $|y-o|_\infty\in[u,3u/2]$，因为该立方碰 $Q_b$ 和 $Q_{2r}^c$。按外层标尺稿中正质量小盒的选取，中心 $o$ 可取在 $\overline P$。$L_u^W(y)\lesssim L_u^Z(y)$ 需要 $y$ 在活跃格上，故此处另选 $y$。当 $u\ge 8b$，在同一环稍缩的体积固定比例小盒与 $P$ 的交内选 $L_u^W(y)\lesssim1$，用[网格 (1)](grid.md)证明中的体积测试矩。该交可含半宽 $\gtrsim u$ 的小盒，因 $P$ 是立方，可从 $o$ 沿向远面的坐标走并向其余各轴内侧平移小比例。于是 $\alpha_W(y)\gtrsim\alpha_Z(y)\gtrsim g_u^2P_u$，由网格首行和外层标尺 (3)。用 $x,y$ 的共同外标比给出 (3)。在 $2b\le u\le8b$ 直接用 $x$ 的小盒、外层标尺 (2) 和一层估计。

在 $u=r$ 还有反向。对给定环用外层标尺 (3)，
$$
          \int_{Q_{Lr}\setminus Q_{2r}}\alpha_Z\,dw
                                      \lesssim g_r P_r .
$$
确实 $Z$ 在此处固定小比例的各盒上有余量，固定数目覆盖后，用相应盒的 $h^Z$ 径向积分付每片的 $L_r^Z$；$P_{Lr}\lesssim P_r$ 由外层标尺 (4)。由质量下盖可在活跃格上选 $y$，使 $\alpha_W(y)\lesssim\alpha_Z(y)\lesssim g_r^2 P_r$。用 $L_r^W(y)\gtrsim1$ 再反推 (3) 下盖。因此
$$
                         h_x(w_r)\gtrsim 1/(g_r^2 P_r).
                                                                    \tag{4}
$$

## 按磁荷大小重新给半径定价

写 $J_u=J(w_u)$。在半径 $u$ 上新加点 $y$ 与 $x$ 相隔固定比例，04 同盒两点及 (3) 给
$$
             \frac{\Gamma_{xy}(w_u)}{h_y(w_u)}
                       \lesssim 1/P_u,\qquad
             q_x(w_r)\le C+C\int_{2b}^r\frac{dJ_u}{P_u}.
$$
声称右侧至多 $C/(g_r P_r)$。这一步不能假定所有较小层 $g_u J_u$ 也有上盖。对每个 $J_u>0$，若 $g_u J_u\le1$ 令 $u'=u$。否则沿二幂放大，直到 $g_{u'} J_u\le1$ 或到达 $r$，末步可不足二倍。于是 $u\le u'\le r$，$g_{u'}J_u\le C$，且 $P_{u'}\lesssim P_u$，因为放大时 $g_{u'}J_u$ 有固定正下盖，可用外层标尺 (5)。按外层标尺 (4)，取足够小的 $\zeta>0$，用滑动上幂有
$$
         \frac1{P_u}\lesssim \frac1{P_{u'}}
             \lesssim \frac1{P_r}(g_{u'}/g_r)^{1-\zeta}
             \lesssim \frac1{P_r}(g_r J_u)^{-1+\zeta}.
$$
对 $J_u$ 积到 $C/g_r$ 即得上盖。初始常数也可吸收，因 $g_r P_r$ 按幂下降。

最后由 (2)、(4) 及 $d_r=g_r P_r\to0$，在足够大的 $r$ 有
$$
       \frac{c}{g_r^2P_r}
         \le(\sqrt{h_x(w_r)}-\sqrt{h_x(k_r)})^2
         \le q_x(w_r)\,[J(w_r)-J(k_r)] .
$$
最后一步与删核稿相同。代入刚证的 $q_x(w_r)$ 上盖，即得 (1)。
