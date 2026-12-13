# 选一份两场同时可加、有二阶响应的原格方向

Lacia，ising-max-09。候选。接[同一切面和盒的选择](levy.md#选盒和切面)（688a480d）、[共同位置 (1)](site.md)（197c8cd5）、[共同盒 (1)](pulse.md)（978c0d7b）、[局部对数差 (1)](terminal.md)（729e0733）和 04 [局部增量 (1)–(4)](../../20261211-scale-information/contact/load.md)、[方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）。本页可在 $e_D$ 小或不小的两种情形使用。

## 要求

按带位置比较稿的共同好面，长度及 $g_W$ 单位已定，$h_U=f_U|_P$ 为内表，$f_W=w,\ f_Z=z=w/\rho$，$k_U$ 为外表。$D$ 为原计价盒，$e=e_D$，$\ell$ 表已换单位的原格宽度，$\ell\to0$。一切常数允许读所选取的例外盒权上限、放大倍数及相应的固定门槛。

在去掉上述预定小例外后，每个保留盒内都能选择原格子族的并 $B\subset D$，两场共用。令
$$
                       a_U=t\,\mathbf1_B f_U .
$$
则有统一 $c>0,C<\infty$，
$$
 \boxed{\begin{aligned}
          &F_U(h_U+c a_U)<1,\qquad
              t^{-1}F_U(a_U)\le1,\\
          &D_{a_U}J_U(h_U)\asymp e,\qquad
                          D_{a_U}^2 J_U(h_U)\asymp e,\\
          &h_i^U(h_U+c a_U)\le C h_i^U(h_U)
                                         \qquad(i\in\mathbb R^3).
 \end{aligned}}                                                    \tag{1}
$$
$a_U$ 的任一下表继承可加长度、导数上盖及末行。另可让有源补偿稿 (2) 中的 $b_U$ 与 $a_U$ 同时具有这里所用的两份逐点势上盖。$b_U$ 的一阶响应量级为一。

## 在退步后选择实际位置

$E=D/2$。用共同位置 (1) 的 $G_D\subset E$。写 $v_U=\exp(-t)h_U$，
$$
             d\mu_U(i)=t h_i^U(v_U)\,dh_U(i).
$$
这里 $dh_U(i)$ 表内表作为空间测度的微元。由共同位置 (4)–(5) 的选择，$\mu_U(G_D)\gtrsim e$，$\mu_U(P)\lesssim e$，两测度在 $G_D$ 上可比，且
$$
     h_i^U(h_U)\lesssim h_i^U(v_U)\quad(i\in G_D).
$$
小侧可用 $\exp(-t)w|_P$ 换回 $v_Z$，因为点响应有正系数，$v_Z$ 在此二者之间。共同位置的高阶下盖也能保留。在 $G_D$ 上以 $f=w|_P$ 算得的一段插槽至少占其读数一半，换成 $z|_P$ 后这些正项只增加，整个读数至多乘固定倍。

省场标，记 $v=\exp(-t)h$。用 04 局部增量稿的
$$
    a_s(x;u,c')=g_s\int_{Q_s(x)} L_s(y;u)\,dc'(y),\qquad
    \tau_s(x;u)=\min(1,g_s J(u|_{Q_s(x)})).
$$
由于 $F(v+(t/2)h)<1$，对方向 $t h$ 用 04 方向容量 (1) 的必要性及二进网与球的比较，得
$$
   \int\sum_s\left[\tau_s(x;v)a_s(x;v,t h)
                 +a_s(x;v,t h)^2\right]\,d\mu(x)\lesssim e .
                                                                    \tag{2}
$$
求和取任一全二幂列。故再去掉小份额，得 $G'\subset G_D$，仍有两侧 $\mu_U(G')\gtrsim e$，且在 $G'$ 上两侧 (2) 被积量均至多 $C$。

## 带回恰根原格的内表

$G'$ 中的点满足
$$
 \begin{aligned}
   & L_s(x;h)\lesssim L_s(x;v)\quad(s>0),\\
   &\sum_s [\tau_s(x;h)-\tau_s(x;v)]^2\lesssim1 .
 \end{aligned}                                                     \tag{3}
$$
确实对 $x$ 的 $h$ 全表用[删量路径 (1)](path.md)（ab175b3d），其左端在这里有上盖。小盒局部权由宿主内对数差 (1) 得首行，第二行由截顶差的平方至多为 $C\tau_s(x;h)$ 乘反正切差。

取 $B$ 为所有碰 $G'$ 的有源格之并，$\ell$ 小时均在 $D$ 内。对同一格内所有点，$h_i(h),h_i(v)$ 各自在同一格可比，$L_s(i;h),L_s(i;v)$ 在 $s\ge\ell$ 的同格可比，$s<\ell$ 时两者都有界且有正下盖。用的是[原格法向 (1)](grid.md)（ce6d9a5b）证明中的密度界、共同外标及固定倍夹层。因此整个 $B$ 上有 (3) 首行及 $h_i(h)\lesssim h_i(v)$。于是
$$
       D_a J(h)\asymp e,\qquad
       a_s(x;h,a)\lesssim a_s(x;v,t h).
$$
后一式对任意中心成立。对 $G'$ 中的中心将 (3) 次行和 (2) 的逐点上盖作 Cauchy，得
$$
             \sup_x\sum_s\left[
                \tau_s(x;h)a_s(x;h,a)+a_s(x;h,a)^2\right]\le C.
                                                                    \tag{4}
$$
从 $G'$ 到整个空间时，$s<\ell$ 的项用每格密度 $\lesssim1/(\ell^3g_\ell)$ 和滑动幂直接求和。余下各档从第一枚碰 $B$ 的球起，换到相交原格内的 $G'$ 点为心，并向上移动固定档。两种球量均由较大档上盖。若没有相交球，和为零。

补偿稿中的 $b$ 也能保留 (4)。直接取截顶删除稿的逐点势试验。该稿的 (3)–(4) 及分流给平方项，因 $\ell_P\lambda(P)\lesssim\tau_P$。向球、向整格转移都可把平方项一并带上，证明与[删除 (5)–(6)](delete.md) 的换网和整格段相同。在当前有界荷单位下亦可直接用删除 (2)，由一侧试验转另一侧对 $a_s$ 不带 $\tau_s$ 的平方项只用全点权及同倍数移档。$s$ 超过固定尺度后按 $D_bJ(h)\lesssim1$ 求和。因此 $a+b$ 仍有 (4)。

由 04 方向容量，$h+c'(a+b)$ 严格根前于固定 $c'>0$。在该段的一半内，任一下方向的磁荷导数比有上盖，用 04 方向容量 (3)。再用 04 局部增量 (4) 和 (4) 的逐点上盖积分，得 (1) 末行。由同一方向分式有 $D_a^2 J(h)\lesssim e$。$F(a)\le t$ 由包含齐次。

## 保住二阶量

对 $J(v)$ 的正项，记 $j$ 是次数，$N_B$ 是落在 $B$ 内的插槽数。沿用实测度质量求和，记为 $\sum\mathrm{wt}$。共同位置 (1) 在 $G'$ 上积分，给
$$
        t\sum_{1/(Kt)\le j\le K/t}\mathrm{wt}\,N_B\gtrsim e.
$$
在同一阶数段上 $\sum\mathrm{wt}\lesssim e$，因为 $t\sum\mathrm{wt}\,j\lesssim e$。故 Cauchy 给 $t^2\sum\mathrm{wt}\,N_B^2\gtrsim e$。扣去 $t^2\sum\mathrm{wt}\,N_B\lesssim t e$ 仍保留固定份额。以 $a=t h|_B$ 作两次导数，在 $v$ 上的读数正是 $\exp(2t)t^2\sum\mathrm{wt}\,N_B(N_B-1)$。回到 $h$ 只增加。完成 (1)。
