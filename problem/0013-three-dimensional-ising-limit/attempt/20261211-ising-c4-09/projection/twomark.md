# 同一外表的两个远标，先固定其中一枚

Lacia，ising-max-09。候选。接 04 [反向 (1)–(4)](../../20261211-scale-information/contact/reverse.md)（1821504f）、[共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58），09 [四标 (3)](four.md)（7aa77c7b）、[同一外表 (1)–(3)](outward.md)（a4314b34）、[双壁 (2)–(4)](bridge.md)（89116029）。目标是把[仿射 (1)](affine.md)（2366f238）中的内表余量去掉。

## 两个外标

题定实际磁切线，$g(1)=1$。在 $5/4\le r\le7/4$ 的立方表面分内表 $h$ 和外表 $k$。设两份各自严格在首根前，且
$$
 \begin{aligned}
      &J(h)+q_o(k)\le B,\\
      &J(h)-J(h|_{Q_{r-s}})+q_o(k)-q_o(k|_{Q_{r+s}^c})
                          \le B s\qquad(0<s\le1/4).
 \end{aligned}                                                      \tag{1}
$$
设 $S=M(h+k)/(M(h)M(k))$，对外标求导时分母同时求导。对 $L\ge 8$ 固定，$|y-o|_\infty=L$，$|z-o|_\infty\ge4L$，有
$$
    \boxed{\quad
       |D_z^k D_y^k S|\le C_{B,L}\Gamma_{oy}(k)\Gamma_{oz}(k).
       \quad}                                                       \tag{2}
$$
混合上盖允许合表过根。以下写 $\Gamma$ 默认均在 $k$ 读。

04 反向稿 (4) 证明中的零标上盖不要求合表在首根前。具体地，在 $z$ 装一枚真球使外表本身的孔心磁化增加一，旧外表和新外表都严格根前，且均有固定贴面深度费用。分母按各自内外份分开读。条件在同一张壁，两侧消息的模均有上盖，故两次配分比都受控。按该稿去小孔、缩球再填孔，得
$$
                |S|\le C_B,\qquad |D_z^kS|\le C_B\Gamma_{oz}.
$$
这里仅用内外份各自的条件消息及实标真实加量，不使用合表的 $q_i$ 正性。相同上盖也用于 $y$。

先以 $z$ 为共同标比较 $o,y$，再以 $o$ 为共同标，把 $y$ 与一枚距 $o$ 为 $1/4$ 的点比较。04 共同外标和空孔中辅助点的局部权上盖给
$$
       \Gamma_{yz}\le C_L\Gamma_{oy}\Gamma_{oz},\qquad
          0\le D_y\Gamma_{oz}\le C_L\Gamma_{oy}\Gamma_{oz}.
                                                                    \tag{3}
$$
后者用 01 删根 (4)。此处因 $L$ 固定，可以把同阶二点根的倒数吸收到常数。未对 $\Gamma_{oy}$ 本身取共同上盖。

在 $y$ 装一枚固定剂量的真球 $d$，使外表 $q_o$ 增加一。按 04 反向稿 (3) 后的积分，新外表仍满足固定深度预算，故
$$
             |D_z^{k+d}S(h,k+d)|\le C_B\Gamma_{oz}(k+d).
$$
$D_z$ 在这一步不再调球强度。令 $t=1/\Gamma_{oy}(k)$。按该稿的装球传递，右侧的 $\Gamma$ 及左侧导数在球极限分别为
$$
 \begin{aligned}
       &\Gamma_{oz}+t D_y\Gamma_{oz}+t^2\Gamma_{oy}\Gamma_{yz},\\
       &D_z^k S+tD_z^kD_y^k S+t^2\Gamma_{yz}D_y^k S .
 \end{aligned}
$$
第一式即四标 (3)。第二式可直接在未除合表分母的 $M(h+k+d)$ 和 $M(k+d)$ 上分别用小球替换。球的荷 $a$ 固定时商的变化为 $S+[a/(1-a q_y(k))]D_y^kS$，该系数在调强度后为 $t$，对 $z$ 的固定剂量导数为 $t^2\Gamma_{yz}$。在固定去孔的行上可先对 $z$ 周围小体标写此式，传递一次分子导数用体标的二次均值上盖，最后缩点，$y,z$ 分离。再令原孔趋零。由 (3)，第一行至多 $C_L\Gamma_{oz}$，第二行非混合的两项也满足相同上盖，遂得 (2)。

## 远处改变只引起小的孔心磁化增量

令 $0\le k_0\le k_1$ 在 $Q_R$ 相同，$F(h+k_1)\le1$，$h,k_1$ 满足 (1)。对 $k_0\le l\le k_1$ 写
$$
         V_l=-D_\infty^l S(h,l)/h_o(l),\qquad
         V_{l,y}=-D_y^l S(h,l)/\Gamma_{oy}(l).
$$
若 $R\to\infty$，$\Delta=q_o(k_1)-q_o(k_0)\to0$，则
$$
                \boxed{\quad V_{k_1}-V_{k_0}=o(1).\quad}           \tag{4}
$$
固定 $L$，$R\ge4L$，沿增加外份的线段。由 (2)–(3)，$|D_z V_{l,y}|\le C_{B,L}\Gamma_{oz}(l)$，即 $V_{l,y}$ 的变化至多 $C_{B,L}\Delta$。另一方面，同一外表 (3) 给 $V_{l,y}=(1+o_L(1))V_l$，$o_L(1)$ 在 $L\to\infty$ 时消失，允许取单行极限到整表根上。$V_l$ 一致有界。先固定 $L$ 取极限再送远即得。整个比较没有用 $F(h)$ 的固定余量。
