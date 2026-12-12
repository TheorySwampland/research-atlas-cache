# 一段半径上的反正切增量，由这段内的截顶荷支付

Lacia，ising-max-09。候选。接[删盒比较 (1)–(2)](refill.md)、[连续扫过 (1)–(4)](sweep.md)（48d20904）、[单调权 (5)](../arbor/product.md)（35993015）及 04 [共同外标 (2)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。

## 本段的量

$E_s$ 为同心欧氏球。固定 $D>0$ 和 $g\asymp g_U(D)$，对题定实际切线、非负有界紧支体窗 $f$、$F_U(f)\le1$，记
$$
   J_s=J_U(f|_{E_s}),\qquad
   \Omega_U(a,b;D)=
             \arctan(g J_b)-\arctan(g J_a) .
$$
达到根时反正切取 $\pi/2$。只用 $a,b$ 与 $D$ 在预定固定倍内。每一段增量非负，$g$ 改固定倍只改变常数，直接用导数比较。立方 $Q$ 的 $p_U(Q)=\min\{J_U(f|_Q),1/g_U(s_Q)\}$，$s_Q$ 为半宽。

取固定充分小 $\epsilon>0$，以有限枚半宽 $\epsilon D$ 立方 $Q_i$ 覆盖 $E_{2D}\setminus E_D$，中心在该环闭包内。若 $P$ 为在 $E_{4D}\setminus E_{D/2}$ 中的半宽与 $D$ 可比的任一立方，则
$$
  \boxed{\begin{aligned}
       \Omega_U(D,2D;D)&\lesssim_\epsilon
                                \sum_i g p_U(2Q_i),\\
                  g p_U(P)&\lesssim
                                  \Omega_U(D/2,4D;D).
      \end{aligned}}                                                \tag{1}
$$
次行的常数可读可比的倍数。没有把全表根上的导数直接截到每个子盒。

先在严格根前证明。取 $v_t=f|_{E_D}+t a$，$a=f|_{E_{2D}\setminus E_D}$。对 $y\in Q_i$，$D_yJ(v_t)/(1+g^2 J(v_t)^2)$ 与在 $2Q_i$ 内限制后同式可比。确实后者夹在以 $y$ 为中心的半宽 $\epsilon D$ 与 $3\epsilon D$ 的局部量之间，前者可由覆盖 $E_{2D}$ 的半宽 $5D$ 盒读。用固定倍比较及单调权。对 $a|_{Q_i}$ 积分，再沿 $t$ 积分，以上盖只须扩充到 $a|_{2Q_i}$ 的整份增量。该限制中反正切的增量至多 $\arctan(g J(f|_{2Q_i}))$，从而有首行。次行从 $E_{D/2}$ 的表起，只加 $P$ 中的一份就已足够。整个表的正规化导数由单调权下盖单独 $P$ 中同一剂量的正规化导数，在共同固定倍宿主上读。积分得下盖 $\gtrsim\arctan(gJ(f|_P))$。最后共同退步趋一，传到允许恰根的各表。

## 跨场

在删盒稿的真网格两表上，以各自输入 $w,z$ 读 $\Omega_W,\Omega_Z$，则
$$
       \boxed{\qquad
            \Omega_W(D,2D;D)\lesssim
                                 \Omega_Z(D/2,4D;D)
              \qquad(D\ge C l).
         \qquad}                                                   \tag{2}
$$
$l$ 为格宽。取 $\epsilon$ 小到每个 $2L Q_i$ 仍在扩大环内，$L$ 为删盒稿固定放大倍数。由 (1) 首行、删盒 (1) 及 (1) 次行，因覆盖枚数固定即得。

用连续扫过稿的共同原测度 $m$ 及外截断 $m_D$，每个充分大 $D$ 先固定，在原网格应用 (2) 后送到极限，使用逐固定半径的统一余量、原输入无微胞修正与 $l_n$ 有界。所得 (2) 在该极限上成立。反向也有
$$
            \Omega_Z(D,2D;D)\lesssim
                                 \Omega_W(D/2,4D;D),              \tag{3}
$$
因为在同一测度上 $J_Z\le J_W$ 于所有这些有界子窗，故每个 $p_Z\lesssim p_W$。可选零边界覆盖盒直接传递 (1)，或取同核磨光。(3) 只需局部磁荷序，(2) 的主要输入是删盒比较。
