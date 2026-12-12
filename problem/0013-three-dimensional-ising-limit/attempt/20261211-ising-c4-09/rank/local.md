# 局部点给出的截顶高度

本端 ising-09，Lacia。候选推导。只用[反号增量](increment.md)和[双份比较](mirror.md)的有限图证明，最后再接入原格的零场估计。此处参照点可以位于探测区。仍记
$$
       R=A+D,\qquad
       A=\max_{i\in P}\sum_{j\in P}w_jG_{ij},\qquad
       D^2=\sum_{i,j\in P} w_iw_j G_{ij}^2 .
$$
下文的 $R$ 是探测权决定的数，与物理长度区分。

## 远站换成任一点

在任意零场有限铁磁图上，$0\le u\le v$，$v$ 在首根前，$\Delta$ 作两次角之间的增量。固定 $y$，设对 $i\in P$ 有
$$
                0<b\le G_{yi}\le C_0 b,\qquad h_y=q_y(v)/b .
$$
则存在只依赖 $C_0$ 的 $c,C>0$ 使
$$
  \boxed{\begin{aligned}
     & h_y\max_{i\in P}q_i(v)\le c
             \quad\Longrightarrow\quad
              \sum_i w_i\Delta q_i\le C R\,\Delta q_y/b,\\
     & \sum_i w_i\min\{q_i(v),c/h_y\}\le C R\, h_y .
  \end{aligned}}                                                    \tag{1}
$$
右边为零时截顶取无穷。由[双份稿 (8)](mirror.md#回到原格)，置 $L=\sum_i w_i q_i(v)^2$，$s=\delta/(R+L)$，有
$$
  2e^{-2\delta^2}s\sum_i G_{yi}w_i q_i(v)
   \le e^{4\delta}\left(q_y(v)+s\sum_i G_{yi}w_i q_i(v)
                  +\frac{C_0 b\,s^2 A}{1-sA}\sum_i w_i q_i(v)\right).
$$
取 $\delta$ 足够小，得 $\sum w_i q_i(v)\le C h_y(R+L)$。因此在第一行条件下 $L\le C c R$ 且 $\max_P q_i(v)\sum w_j q_j(v)\le C c R$，取 $c$ 足够小即可。再用 $s=\delta/(2R)$ 套[反号稿 (8) 后的有限表不等式](increment.md#送远)。其 $T_s\Delta q$ 用上式同一线性项和余项估计，$T_s q(v)$ 至多是 $q_y(v)+C_0 b s(1-sA)^{-1}\sum w_i q_i(v)\le C q_y(v)$。吸收余项同前，得第一行。第二行按 $t v$ 在各首次截顶处分段即可。

## 原格上的点与盒

取三维无限自由原格。任给 $r\ge1$、任意格盒 $Q_r(z)$ 及参照点 $y$ 满足 $|y-z|_\infty\le C_1 r$，则
$$
    \boxed{\quad
        \frac1{|Q_r|}\sum_{i\in Q_r(z)}
             \min\{q_i(v),c\,g_r^2/q_y(v)\}\le C q_y(v).
    \quad}                                                         \tag{2}
$$
原格上先对有限表作自由耗尽得到 (1)，比较倍数留少量余地即可。以 $y$ 为心把该盒分成至多 $C(C_1)$ 倍 $r$ 以内的二幂环，并单列 $y$。半径 $d$ 的环上 $G_{yi}\asymp g_d^2$，对环内所取子表用 $w_i=1/|Q_d|$，则 $A+D\lesssim g_d^2$，因 $4\beta<3$。由 (1) 第二行，环的截顶和至多 $C |Q_d|q_y(v)$，顶值至少为 $c g_r^2/q_y(v)$。将所有环相加即得。

特别地，若在 $Q_r(z)$ 的至少 $\epsilon$ 比例上有 $q_i(v)\ge a g_r$，则
$$
           \inf_{y\in Q_{C_1r}(z)}q_y(v)
                     \ge c_{C_1}\min\{\epsilon a,\sqrt\epsilon\}\,g_r .
                                                                    \tag{3}
$$
这是把 (2) 左边下盖为 $\epsilon\min\{a g_r,c g_r^2/q_y(v)\}$ 后分两种情形。无须 $q_i$ 有全盒上盖。

## 多枚同尺度盒

取 $N$ 枚半宽 $r$ 的原格盒 $D_j$，盒心距离至少 $4r$。假定每盒至少 $\epsilon$ 比例上 $q_i(v)\ge a g_r$。记
$$
        E=\max_j\sum_{k\ne j}
                      \frac{g(|z_j-z_k|_\infty)^2}{g_r^2}.
$$
则由[反号增量 (2)](increment.md#结论)，
$$
   \boxed{\quad
      J(v)g_r\ge c\min\left\{\frac{a\epsilon\sqrt N}{1+E},
                             \frac{\sqrt\epsilon\,N^{1/4}}{\sqrt{1+E}}\right\}.
   \quad}                                                          \tag{4}
$$
确实在全并上取 $w_i=1/|Q_r|$，行和至多 $C(1+E)g_r^2$，平方和开根至多 $C\sqrt N(1+E)g_r^2$，对角盒仍用 $4\beta<3$。截顶和下盖为 $N\epsilon\min\{a g_r,c/J(v)\}$，整理即得。若有参照点 $y$ 到各盒的距离都与 $d\ge r$ 可比，可用 (1) 把 $J$ 换为 $q_y/g_d^2$。

(3) 与 (4) 支持从局部峰值覆盖率推回磁荷。若只有一枚直径任意小的盒上有固定覆盖率，(4) 仍允许 $J(v)g_R\to0$ 于远大于该盒的尺度 $R$。并未由此排除[外壁稿 (2)](../../20261211-c4-01-dilation-order/terminal/phase-test.md)的全部小尺度情形。
