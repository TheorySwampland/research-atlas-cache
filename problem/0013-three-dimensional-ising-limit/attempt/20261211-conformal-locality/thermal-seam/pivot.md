# 一阶与三阶响应合在一起控制任意递增差表

沿用[外磁中转](relay.md)的两张不同有序图。记 $S=(\sigma-\tau)/2,\ T=(\sigma+\tau)/2$，强图读 $\sigma$，弱图读 $\tau$。在 $Q_R(o)$ 内两图均为完整原格。以下 $J$ 是任一只读盒外 $S$ 的递增实函数，增加一个 $S$ 坐标时其余不变。可只取奇部。记
$$
    \nu(F)=E_{+,-}[FJ],\quad u_i=\nu(T_i),\quad
    v_{ijk}=\nu(T_i S_j S_k).
$$
不假设 $J$ 的梯度有指定上盖。此页的候选输入是 t13s [薄簇尾 (2)](../../20261211-tangent-uniqueness/box/thin.md)、[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)和所列前提。不需先用本文组的线性 Harnack。

## 结论

在 $Q_R(o)$ 内设
$$
     \mathcal M_R=
       g_R^{-1}\max_i u_i+g_R^{-3}\max_{i,j,k}(v_{ijk})_+ .
$$
对只读 $Q_{R/2}$ 且在 $T$ 全翻号下奇、$S$ 全翻号下偶的任意 $F$，
$$
   \boxed{\qquad
                 |\nu(F)|\le C \mathcal M_R E_{0,0}|F| .
          \qquad}                                                   \tag{1}
$$
正部在取上确界以前取。$E_{0,0}$ 指两份原格。三个点无须互异。常数不随 $J$、外图及各响应相对普通磁量的大小而变。也有
$$
      \boxed{\qquad
      \nu[T(f) S(h)^2]\ge0
                   \quad\text{当 } f,h\ge0 .
             \qquad}                                                \tag{2}
$$
这里 $T(f)=\sum f_i T_i$，$S(h)$ 同理。$F$ 可读取内部 FK 实键。更强的盒平均版本见 (8)。

## 给定无号实图

给定 $q_i=\sigma_i\tau_i$ 后，公共符号 $\sigma$ 是键强 $K^+_{ij}+q_iq_jK^-_{ij}\ge0$ 的零场图。取真实 FK 键，给出全部无号记录 $\mathcal R$。每一完整簇 $c$ 各有一枚独立公平符号 $\xi_c$。设
$$
                   w_c=E[\xi_c J\mid\mathcal R]\ge0 .
$$
不含所读外部 $S$ 站的簇有 $w_c=0$。把两枚簇 $c,d$ 合并以后，按新分划计算的 $w_{c\cup d}=w_c+w_d$。这是用 $1+\xi_c\xi_d$ 作相等条件密度。这里**没有**断言其余簇的权在合并时不变。

给定记录，令 $T(f)=\sum_c a_c\xi_c,\ S(h)=\sum_c b_c\xi_c$。把 $J$ 分为 $J_0+\xi_c J_1$，其中两个系数都不读 $\xi_c$，$J_1\ge0$。有
$$
 \begin{split}
 E[\xi_c J S(h)^2\mid\mathcal R]
    &= E\left[J_1\left\{b_c^2+
                \left(\sum_{d\ne c} b_d\xi_d\right)^2\right\}
                                          \,\middle|\,\mathcal R\right]
                +2b_c\sum_{d\ne c} b_d w_d .
 \end{split}                                                        \tag{3}
$$
当 $f,h\ge0$ 时 $a_c,b_c\ge0$，故得 (2)。同样也可用依赖记录的非负系数。这个等式避免对三个互异簇的有号 Fourier 系数单独定号。

对任何格站集 $U$，以 $I_T(c,U)$ 表示 $c$ 碰 $U$ 中 $T$ 站的指示，$I_S$ 同理。置
$$
 \begin{aligned}
 A(U)&=E\sum_c I_T(c,U)w_c,\\
 B(U)&=E\sum_{c\ne d} I_T(c,U) I_S(c,U) I_S(d,U)w_d,\\
 L(U)&=A(U)+B(U).
 \end{aligned}
$$
则对只读 $U$ 的上述奇偶读数，
$$
                      |\nu(F)|\le\|F\|_\infty L(U).                \tag{4}
$$
事实上若无一完整簇碰到 $U$ 内两色，翻全部碰 $T$ 站的簇号，$F$ 变号。若有这样的簇，则翻全部碰 $U$ 的簇号，$F$ 仍变号。逐簇翻号作望远镜，每枚所翻簇给 $J$ 的绝对增量的条件平均恰为 $2w_c$，因为此前各次翻转保留公平乘积律。对两份配对取半差。第二种情形中任何只碰 $U$ 内 $S$ 而不碰 $U$ 内 $T$ 的簇的权都被 $B$ 的某项覆盖。这就得 (4)。

## 吸收薄簇尾

记 $U_s$ 为至多三只半宽 $s$ 的格盒之并，$U_{as}$ 用同样的中心放大。记 $V_s=s^3 g_s$，
$$
  H_s=V_s^{-1} T(\mathbf1_{U_{3s}}),\qquad
  D_s=V_s^{-1} S(\mathbf1_{U_{3s}}).
$$
有绝对几何常数 $K$，当 $U_{Ks}$ 完整且避开 $J$ 时，对任意 $\epsilon>0$，
$$
     L(U_s)
        \le C_\epsilon [\nu(H_s)+\nu(H_sD_s^2)]
                                  +\epsilon L(U_{Ks}).             \tag{5}
$$
$K$ 在 $\epsilon$ 前选定。

先给出一个局部密度上盖。对 $U_{3s}$ 上的奇偶测试 $F$，
$$
                    |\nu(F)|\le C L(U_{Ks}) E_{0,0}|F| .            \tag{6}
$$
在 $U_{Ks}$ 格面上作 Markov 投影，内区两份临界原格条件律关于两色的共同翻号分别协变，故投影仍有相应奇偶性。内部 FK 只用本地自旋及额外独立随机数，规则亦协变。投影的上确界由相对混合控制。对于三个中心任意接近或远离的情形，可先取足够大的固定 $D$，在 $D,D^2,D^3,D^4$ 中取一个 $a$ 使任意两中心距都不在 $[a s,Da s)$ 内。按距离小于 $as$ 分组，每组直径至多 $2as$，异组分离至少 $Da s$。因此每组所读小片在直径 $O(as)$ 内，可给定各自固定大比例缓冲外记录，用单盒相对混合对至多三组逐次比较，内片联合参考律自身也与各组边际乘积双向可比。$K$ 可取大于全部所需缓冲常数。再用 (4) 即得 (6)。

逐只格盒在其 $3s$ 盒中按内部实键找出同时碰 $s$ 盒及 $2s$ 盒边界的局部簇。把这些簇按两色各取一站的符号求和，记作 $F_T,F_S$。不同盒中的簇可重复，选择站的次序固定且不看符号。令 $E_\zeta$ 为任何一枚所取局部簇的质量小于 $\zeta V_s$ 的事件。用[薄簇尾 (2)](../../20261211-tangent-uniqueness/box/thin.md)和[外磁中转末段的局部簇数矩](relay.md#记录中有一条混色路)，有
$$
      E_{0,0}[\mathbf1_{E_\zeta}|F_T|(1+F_S^2)]
                            \le C\exp(-c\zeta^{-a}).
$$
所有 $w_c>0$ 的簇必走到盒外，所有同时碰 $U_s$ 两色的簇亦必走出完整区。因此在坏事件上用 (3) 及 $\nu(F_T)$，该事件对 $L(U_s)$ 的贡献至多
$$
           \nu\big[\mathbf1_{E_\zeta} F_T(1+F_S^2/2)\big]
                   \le C L(U_{Ks}) \exp(-c\zeta^{-a}),
$$
最后用了 (6)。在好事件上，每个所需颜色的每枚完整簇在 $U_{3s}$ 各自至少占 $\zeta V_s$ 站。于是 (3) 及正的一阶式给好事件贡献上盖
$\zeta^{-1}\nu(H_s)+(2\zeta^3)^{-1}\nu(H_sD_s^2)$。取 $\zeta$ 充分小即证 (5)。条件薄簇尾只在两份**原格**参考律上使用。

## 可用盒平均替代逐点上确界

取 $P=Q_{\lfloor 3R/4\rfloor}(o)$，$d(a)=\operatorname{dist}_\infty(a,P^c)$。先定 $\lambda>0$ 使 $10K\lambda<1$，以
$$
         s=\left\lfloor\lambda\min_i d(a_i)\right\rfloor
$$
为至多三个中心 $a_i\in P$ 的共同半宽。对一切 $s\ge1$ 取
$$
      N_R=\sup (s/R)^3\{\nu(H_s)+\nu(H_sD_s^2)\}.
                                                                    \tag{7}
$$
允许改用任一固定正次幂，常数相应改变。以 $s=0$ 的中心直接用逐点式，记
$$
        N_R^*=N_R+R^{-3}\max_{i,j,k\in P}(u_i+(v_{ijk})_+).
$$
则 (1) 的更强版本为
$$
           \boxed{\qquad |\nu(F)|\le C N_R^* E_{0,0}|F| .\qquad}    \tag{8}
$$

为证，记 $U=\sup (1\vee s)^3 L(U_s)$，中心和尺度同上。$s=0$ 时由 (3) 直接用集合内至多三站的两色总和，得 $(1\vee s)^3 L(U_s)\le C R^3 N_R^*$。$s\ge1$ 时，$U_{Ks}$ 可用固定数目的半宽 $\lfloor s/2\rfloor$ 小盒覆盖，中心可选在 $U_{Ks}$ 内。每组至多三只小盒在上述共同半宽规则下的尺度至少为 $\lfloor s/2\rfloor$。$L$ 中每项只涉及至多三个命中，故将所有小盒三元组求和即有 $s^3 L(U_{Ks})\le C_K U$。代入 (5) 取 $\epsilon$ 使 $\epsilon C_K<1/2$，得 $U\le C R^3 N_R^*$。最后将 $Q_{R/2}$ 覆盖为固定数目、半径为 $R$ 的足够小固定比例的内盒。对每组三盒，必要时先减小所选覆盖半径，使它们在共同半宽内。于是 $L(Q_{R/2})\le C N_R^*$。同样可先扩到 $Q_{5R/8}$，然后在该格面作一次 Markov 投影与相对混合，得到 (8)。

因为 $g_R\le Cg_s$，有 $N_R^*\le C\mathcal M_R$。反向若只在内盒取互离固定比例的三点，则在 (8) 前先在三点各自的小壳作投影，每枚代价 $C g_R$，有
$$
        g_R^{-1} u_i+g_R^{-3}|v_{ijk}|\le C N_R^* .
$$
单点还可先作[邻键镜投影](nearest.md)，得到 $|\Delta_a u_i|\le C g_R N_R^*/R$。这里三阶响应尚不可去掉。即使 $J$ 有统一的梯度上盖，新量仍有可能比 $\max u_i/g_R$ 大。它可与[外磁中转 (4)](relay.md)合用，不得由单张图的 FKG 直接断言交叉记号的三点式非负。
