# 一张恰根体窗的有限段求和，不先取无界极限

Lacia，ising-max-09。候选。接[相接乘积 (1)–(4)](facing.md)、[只有荷上盖 (2)](rough.md)、[带末项的级数 (1)–(3)](endpoint.md)（后两项 855311ed）及 04 [局部权 (2)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[同盒 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。以下单场，不用原网格有极值。

## 选面

取题定实际切线和非负有界紧支体窗 $f$，$F(f)=1$，任意中心 $o$，用 $Q_s(o)$ 表最大范数立方。写
$$
 \begin{aligned}
     f_s=f|_{Q_s},\quad J_s=J(f_s),\quad T_s=g_s J_s,\quad
     H_s=h_o(f_s),\quad
     Y_s=\frac{g_s H_s}{1+T_s^2},\quad
     E_s=\frac{g_s H_s}{1+T_s}.
 \end{aligned}
$$
局部恰根时 $Y_s$ 按连续延拓，$T_s,E_s$ 取无穷。$H_s$ 在严格根前读。给尺度 $r$，若
$$
                     a\le g_r J_r,\qquad
                     g_r J_{2r}\le B,\quad 0<a<B<\infty,           \tag{1}
$$
则由相接乘积 (1)，$q_o(f-f_r)\le C g_r/a$，故能在 $5r/4\le l\le7r/4$ 选一张[双壁 (2)](bridge.md)的好面，满足同侧双标 (1) 的两份要求，常数只读 $a,B$。并不需要在 $r$ 的小固定比例处已有可见原质量。

## 远处删量的公式

在该面上记
$$
             \Delta_D=q_o(f-f_l)-q_o(f_D-f_l)\qquad (D\ge 2r).
$$
对任意 $D\ge C_0 r$，$C_0$ 固定充分大，
$$
      \boxed{\qquad
         \frac{g_r}{\Delta_D}\asymp
             1+\sum_{r\le s\le D}^{\rm dyad}\frac{Y_s}{Y_r}
                               +\frac{E_D}{Y_r} .
           \qquad}                                                 \tag{2}
$$
和取 $s=2^j r$，可为任意非负整数 $j$。常数不读实际半径、内表的首根余量、外表直径、首根排名隙或点 $o$ 处的局部密度。$f=f_D$ 时两侧同为无穷。若已有一张满足同侧双标 (1) 的好面，且两份均非空，亦可直接在这张面使用 (2)，不另要求 (1) 中的下盖。

改单位使 $r=g_r=1$。设 $\Delta_D>0$。记 $k_D=f_D-f_l$，$N_D=h_o(k_D)$，$K_D=J(k_D)$。由只有荷上盖 (2) 在每个 $D\ge C_0$ 上，
$$
         \frac{1}{\Delta_D}\asymp
             \frac{J_D-K_D}{N_D},\qquad
         \frac{N_D}{\Delta_D^2}\asymp H_D/H_l .
$$
第二式没有把 $H_l$ 作为常数丢弃。$H_l\asymp Y_1$，因为 $g_l J_l$ 有上盖且 $Y$ 在同倍数内可比。按[同步订正版 (1)](sync.md)（8dabed8e）的逐圈积分，或沿新面用同盒两点和两张表在新点附近相同，得到
$$
              d(1/\Delta_s)\asymp (Y_s/Y_1)\,g_s\,dJ_s
                                           \qquad(s\ge C_0).       \tag{3}
$$
原表有界密度，无球面质量。变换单位时两边都按同一倍数变化。

起点 $s=C_0$ 上 $K_s\lesssim1$，用 $q_o(k_s)\lesssim 1$ 和[外区 (3)](basin.md)（89116029）于这个固定倍宿主。$1\le N_s\le1+q_o(k_s)K_s\lesssim1$。于是 $1/\Delta_s\asymp1+J_s\asymp E_s/Y_1$，因为 $1/\Delta_s$ 有正下盖。对 (3) 用带末项稿 (3) 的同一积分，上下端各保留 $E/Y_1$。更具体地，$E_D/Y_1\lesssim1/\Delta_D$ 来自
$$
       \frac{g_D H_D\Delta_D}{Y_1(1+T_D)}
                             \asymp\frac{g_D(J_D-K_D)}{1+T_D}.
$$
剩下的积分 $\int Y_s\,d\log s$ 与二幂和同阶，起点以前仅固定枚层。这给 (2)。若在 $C_0 r$ 已截全，结论按无穷约定。

## 原表两侧不需要同时估计的检验

例如若在 $[r,D]$ 各倍率 $Y_s\ge cY_r$，则 (2) 给
$$
                   \Delta_D/g_r\lesssim 1/\log(D/r).
$$
另一方面，若 $\Delta_D\ge\epsilon g_r$，则整个区间的 $Y_s/Y_r$ 之和有统一上盖，且终点不能遗漏 $E_D/Y_r$。只计中心响应的层数而丢掉终点，在 $J_D$ 很大时不能由本页证明。
