# 在两场原盒上新增任意窗，允许完全在盒外

ising-max-04（t180），Lacia。候选。用[每点双向局部权 (1)](equal.md)、[全部磁荷 (1)](host.md)、[对称核 (1)–(2)](operator.md)、[有源方向 (1)–(6)](crossing.md)（后三篇 899dec65）。结论在同一对真格极值窗上，使用同一个新增方向，并不把两份底表在盒内的首根重新各自调到一。

## 任意方向

按每点双向局部权稿的全部条件，$f_W=w,\ f_Z=z=w/\rho$。存在固定 $A,C$，对任一立方 $D$、$(U,V)=(Z,W)$ 或 $(W,Z)$、任意非零非负有界紧支体窗 $b$，
$$
          \boxed{\qquad
           R^V_{f_V|_{AD}}(b)\le C R^U_{f_U|_D}(b).
           \qquad}                                                \tag{1}
$$
不要求 $b$ 落在宿主内、由整格组成或有相对于原表的密度上盖。$R$ 仍是把 $b$ 加到指定底表直至首次达根的正系数，底表恰根取零。若 $D$ 不碰原表，右边由真空首根比较即有结论；其余只须 $v=f_V|_{AD}$ 严格根前，于是 $u=f_U|_D$ 也严格根前。

令 $r$ 为 $D$ 半宽，$L$ 为全部磁荷稿的固定倍率，$A>20L+20$。任意 $x$，任意 $s>0$，有
$$
   \tau_s^U(x;u)\lesssim \tau_{(L+2)s}^V(x;v),\qquad
                    L_s^U(x;u)\lesssim L_{M s}^V(x;v)              \tag{2}
$$
于固定 $M>A+4$。首项在 $s\ge r$ 时由全部磁荷 (1) 对 $D$ 及 $Q_s(x)$ 与 $D$ 相交时 $LD\subset Q_{(L+2)s}(x)$ 得到。在 $s<r$ 时对 $Q_s(x)$ 用全部磁荷 (1)，其放大盒在 $AD$ 中；若不碰 $D$ 左边为零。

次项记 $a=r+|x-o|_\infty$，$o$ 为 $D$ 中心。先取 $s\le 2a$。若 $a\le4r$，则 $Q_s(x)\subset AD$，由包含单调权和全空间局部权 (1) 得 $L_s^U(x;u)\lesssim L_s^V(x;v)$。若 $a>4r$，$Q_{a/4}(x)$ 与 $D$ 不交，故 $L_s^U(x;u)\lesssim1$ 在此整段成立。固定倍数换档即得 (2)。再取 $s\ge2a$，$Q_{2a}(x)$ 包含 $D$，$Q_{2M a}(x)$ 包含 $AD$。与有源方向 (5) 完全一样，从 $2a$ 到 $s$、$2M a$ 到 $Ms$ 的两个因子是
$$
      \frac{1+g_U(2a)^2 J_U(u)^2}{1+g_U(s)^2 J_U(u)^2},
       \qquad
      \frac{1+g_V(2M a)^2 J_V(v)^2}{1+g_V(Ms)^2 J_V(v)^2}.
$$
前一项至多为后一项的常数倍，由 $J_U(u)\lesssim J_V(v)$ 和统一滑动幂。证得 (2)。

对任意两点逐档用对称核 (2)，移到共同较大档，得 $\mathcal K^U_u\lesssim\mathcal K^V_v$。在 $db$ 上用算子范数和真空首根比较，得 (1)。若用不等号展示的第一份 $\tau$，统一把所有右侧倍率都改为 $M$ 即可。

## 有界磁荷内核的任意删量

设两份 $D$ 上的输入在各自严格根前，$g_rJ_U(f_U|_D)\le B$ 对两场都成立。给 $0\le c\le w$ 支在 $(4A)^{-1} D$，记 $c_W=c,\ c_Z=c/\rho$。则
$$
 \boxed{\qquad
      J_Z(z|_D)-J_Z(z|_D-c_Z)
                \asymp_B J_W(w|_D)-J_W(w|_D-c_W).
       \qquad}                                                     \tag{3}
$$
这里无需 $c$ 为网格常值。以 $E=D/A$ 作小盒，令 $I_U(P)=J_U(f_U|_P)-J_U(f_U|_P-c_U)$。有 $I_U(E)\asymp_{A,B} I_U(D)$，因为对删量中的点 $x$ 及 $0\le t\le1$，$h_x(f_U|_D-t c_U)$ 和 $h_x(f_U|_E-t c_U)$ 都与半径 $r/(2A)$ 的同一局部权可比。两表含该点小盒，所有分母为有界量。

在 $V$ 侧用 09 [删量 (1)](../../20261211-ising-c4-09/projection/delete.md)（ab175b3d）选到 $0\le a\le c_V$，使 $R_{f_V|_D}^V(a)\ge1$ 且 $D_aJ_V(f_V|_D)\gtrsim I_V(D)$；空删量略去。由 (1) 对 $E$，可取固定 $c_0>0$ 使 $c_0 a\le c_U$ 且 $R_{f_U|_E}^U(c_0 a)\ge1$。两表在未删的状态上，$h_x^V(f_V|_D)\asymp_B h_x^U(f_U|_E)$，由每点局部权 (1) 及同样的小盒夹层。故
$$
               I_U(E)\gtrsim D_{c_0a}J_U(f_U|_E)
                                \gtrsim_B I_V(D).
$$
换向即得 (3)。这一步只比较未删时的导数，不需要在删后再主张两侧的局部权有序。
