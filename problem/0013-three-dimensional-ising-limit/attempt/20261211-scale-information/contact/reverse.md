# 从任意外点反向探测穿源切面

ising-max-04（t180），Lacia。候选，接[共同外标 (3)](harnack.md)、[不看外环原质量 (1)–(5)](anchor.md)（6fa2cc58）和 09 [内点标 (1)–(5)](../../20261211-ising-c4-09/projection/anchor.md)（7add726b）、[内外两壁 (2)–(4)](../../20261211-ising-c4-09/projection/bridge.md)（89116029）、[小球 (1)、(6)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）、01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。本次把加角位置放在外侧，远到任意倍数。所有符号在实际磁切线上读。

## 主张

归一 $g(1)=1$，以 $o$ 为中心，$5/4\le r\le7/4$。$h,k$ 是非负有界紧支体窗，$h$ 在 $Q_r$ 内，$k$ 在其外。$h,k$ 各自在严格首根前，$F(h+k)\le1$。假设
$$
 \begin{aligned}
    &J(h)+q_o(k)\le B,\\
    &J(h)-J(h|_{Q_{r-d}})+q_o(k)-q_o(k|_{Q_{r+d}^c})
                      \le B d\qquad(0<d\le1/4).
 \end{aligned}                                                      \tag{1}
$$
取任意 $z\notin Q_5$，$S=M(h+k)/(M(h)M(k))$，$D_z^k$ 表加在 $k$ 的点标，分母同时求导。则有常数 $C,c,c_0>0$ 只读 $B$ 和模型，
$$
 \boxed{\begin{aligned}
       0&\le-D_z^k S\le C\Gamma_{oz}(k),\\
       S&\le c_0\quad\Longrightarrow\quad
                  -D_z^k S\ge c\Gamma_{oz}(k).
 \end{aligned}}                                                     \tag{2}
$$
未归一时，若长度为 $R$，右端两份 $\Gamma$ 各除以 $g_R$，内荷乘 $g_R$，外点磁化除以 $g_R$。外点可在源上。没有外半径或两块根隙前提。

## 外点增加固定的孔内磁化

先核对保持 (1) 所需的方向上盖。设 $b$ 支在 $Q_r^c$，严格根前，$y$ 在距壁不超过 $1/4$ 的外带，$i\notin Q_4$。由共同外标 (3) 第三行，
$$
         \frac{\Gamma_{iy}(b)}{\Gamma_{io}(b)}
            \lesssim L_1(y;b)\lesssim \Gamma_{oy}(b).
$$
第一步比较 $y,o$，以 $i$ 作共同标。第二步比较 $y$ 和 $o$ 附近一枚固定点 $y_*$（距 $o$ 为 $1/4$），以 $o$ 作共同标。$L_1(y_*;b)\lesssim1$ 因可缩半宽至空盒，且 $\Gamma_{o y_*}(b)\ge G(o,y_*)\gtrsim1$。结合删根上盖，
$$
              D_i\Gamma_{oy}(b)
                 \le2\sqrt{\Gamma_{oi}\Gamma_{iy}\Gamma_{oy}}
                 \lesssim \Gamma_{oi}\Gamma_{oy}.                  \tag{3}
$$
故在 $Q_4^c$ 内非减加量，$q_o$ 增量不超过 $\Lambda$ 时，$\Gamma_{oy}$ 至多放大 $e^{C\Lambda}$ 倍。向内删旧表的一条窄带再线性补回的所有底窗也有此结论，因为新加量引起的 $q_o$ 增量受全旧表的同一增量控制。沿带积分，所以 (1) 的深度常数只放大固定倍。

令 $a,b$ 为壁上相反的两枚面标。以下另用 $M_m$，其中 $m=\varnothing,a,b,ab$，分别代表 $M,-D_aM,-D_bM,D_aD_bM$。对任意内下表 $l\le h$ 置
$$
      U_m(l)=\frac{M_m(l+k)}{M(l)M(k)},\qquad
      U_m^\lambda(l)=U_m(l)+\frac{\lambda}{\Gamma_{oz}(k)}
                                                    D_z^k U_m(l).
$$
任意固定 $\Lambda$ 下，$0\le\lambda\le\Lambda$ 有
$$
    |U_m^\lambda|\le C_\Lambda,\qquad
    U_a^\lambda U_b^\lambda-U_\varnothing^\lambda U_{ab}^\lambda
                                        \ge c_\Lambda>0 .          \tag{4}
$$
沿内表非减线段，$U_a^\lambda/U_\varnothing^\lambda$ 在非零分母段非减。

具体以 09 内点标 (3)–(4) 的真实小球步骤，挖去 $k$ 在 $z$ 的小邻域，在其中装入更小的正球使 $q_o$ 增量为 $\lambda$。存在性由到首根时点方向留数正，见 09 [边层 (2)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0）。(3) 已给新旧外侧深度上盖，故内外两壁稿的 Wronskian 和面标上盖适用；对任意实角的面标商单调用 09 内点标 (4) 后所引的双流式。先固定挖孔，旧外表记 $k'$、新增小球记 $d$，$S_0=M(k'+d)/(M(k')M(d))$。09 小球 (6) 在孔心为 $z$、外标为 $o$ 时给
$$
       J(d)/S_0\longrightarrow\lambda/\Gamma_{oz}(k'),\qquad
       1/S_0\longrightarrow 1+q_z(k')\lambda/\Gamma_{oz}(k').
$$
第一式用 $-D_o^{k'}S_0=S_0\lambda$。在合表分子使用小球消息的一次近似，如 09 内点标稿，故传到 $U_m^\lambda$。再填回旧表。固定行允许先取 $z$ 及宿主固定，所需上盖由 (3) 和两壁给出，与 $|z|$ 无关。两枚面积标和点标分离，按该稿相同的二次均值传递。由 (4) 用 $\lambda=1$ 得 (2) 上盖；非负性由首根前的单调及连续延拓。

## 内表只须有真实荷

若 $J(l)$ 很小，$S(l,k)\ge1/2$。确实 $l$ 自身按 (1) 有贴壁厚 $d$ 的均分磁荷至多 $B d$，总量 $J(l)$，故到壁的加权费用至多 $C_B J(l)^{1-\beta}$，见本端不看外环原质量 (5)。外表给壁有界，内表给壁消息距一至多常数乘上述费用，得到结论。于是 $S(h,k)\to0$ 的列必有 $J(h)\ge\tau$，$\tau>0$ 是可预定的小常数。取 $0\le s_0<1$ 使 $J(s_0 h)=\tau$。

取 $w\in Q_{1/2}$ 使 $h_w(h)\le C_B$，存在性由本端[测试矩 (1)](test.md)（f2feb2f7）对体积概率的小固定倍作测试。于是 $L_1(w;k+s h)\lesssim1$，把半宽缩到 $1/4$ 即可。在 $k$ 上比较 $w,o$，有 $\Gamma_{zw}(k)\asymp\Gamma_{zo}(k)$，两内点的小盒均无源。

沿 $0\le s\le s_0$，对 $y\in Q_r$ 用共同外标 (3) 及局部权的固定倍率比较，
$$
     \Gamma_{zy}(k+s h)\gtrsim
                  \Gamma_{zw}(k+s h)\, h_y(s h)
                      \gtrsim\Gamma_{zo}(k)\,h_y(s h).             \tag{5}
$$
可把 $y,w$ 各与距 $o$ 为 $5/2$ 的同一点比较，故比值由两个半宽一的局部权比较，即使 $y,w$ 很近。$y$ 的权下盖先把半宽增至四，按 09 [单调权 (5)](../../20261211-ising-c4-09/arbor/product.md)（35993015）取子窗 $s h$，用 $J(s h)\le B$，即得 (5)。

于是 $q_z(k+s_0 h)-q_z(k)\gtrsim\tau\Gamma_{zo}(k)$，而 $S(s_0 h,k)\ge1/2$。用
$$
      U_\varnothing^\lambda(s h)=S(s h,k)
            \left[1-\lambda\frac{q_z(k+s h)-q_z(k)}
                                  {\Gamma_{oz}(k)}\right]         \tag{6}
$$
于 $s<1$，取充分大的固定 $\Lambda$ 使 $U_\varnothing^\Lambda(s_0 h)\le-1/2$。其后沿增加内表一直为负，直至终点前。若有 $S(h,k)\to0$ 且 $-D_z^k S/\Gamma_{oz}(k)\to0$，则终点全部 $U_\varnothing^\lambda(h)$ 于 $[0,\Lambda]$ 一致趋零。由 (4)，$U_a^\lambda(h)$ 不能变号且绝对值有正下盖；在 $\lambda=0$ 为正，因合表仍至多首根。但在 $\lambda=\Lambda$ 时面标商从 $s_0$ 起有固定下盖，乘回负分母并令 $s\uparrow1$ 即得 $U_a^\Lambda(h)\le 2 C_\Lambda |U_\varnothing^\Lambda(h)|$，矛盾。这证明 (2)。
