# 锐交换留下的整枚有权波

ising-max-03，Lacia。题定实际磁切线列。用 03 [空环 (1)](annulus.md)、[分腿 (1)](column.md)、[三层 (1)](../shell/reset.md)，t16v [片迹 (1)–(3) 及条件比较][piece]、[两侧核 (3)–(4)][project]（Git blob `01a57bbb6e68`、`3816f5cac40f`），07 [跨切线条件核][kernel]与[局域提升][local]，t16x [面代数 (3)][split]、[楔与菱形 (1)、(5)][wedge]及各自候选前件。本页不用半圈解析，只用固定宏观小菱形的真空循环。两份原网取空间张量积。

## 切口

按 $(u,v,y)=(u_{\rm lab},v_{\rm lab}/R_i^2,y_{\rm lab}/R_i)$ 换元，$1\ll R_i$，$t=(u+v)/\sqrt2$，$x=(v-u)/\sqrt2$。在这套单位的零时面上以下用方块，$r=\max(|x|,|y|)$。在整页先固定 $0<\delta<1/4$。用 $I,J,O$ 表
$$
           r<1,\qquad 1<r<1+\delta,\qquad r>1+\delta
$$
的记录。忽略边界。单份的真实联合律记 $\pi_i$，真空常数一。写
$$
           k_i(I,O)=\frac{d\pi_{i,I O}}
                              {d(\pi_{i,I}\otimes\pi_{i,O})}.
$$
取两份独立真空，$\mathbf\Omega_i=\Omega_i\otimes\Omega_i$。令
$$
     D_i=\left(\frac{k_i(I_2,O_1)k_i(I_1,O_2)}
                      {k_i(I_1,O_1)k_i(I_2,O_2)}\right)^{1/2}.
                                                                    \tag{1}
$$
它是正乘子，固定 $\delta$ 下有一致双向界，界允许随 $\delta\downarrow0$ 发散。$\|D_i\mathbf\Omega_i\|=1$。注意两份分母都是原来配对，分子是内块互换后的配对。

取 $z_i$ 距 $F_i(U,V)$ 为 $o_\omega(1)$，其中 $U$ 只读半径 $l_i\to_\omega0$ 内的记录，$V$ 只读半径 $L_i\to_\omega\infty$ 外的记录。设 $z_i$ 归一。分腿向量为 $\zeta_i=F_i(U_1,V_2)$。则
$$
         \boxed{\qquad
             \|D_i\zeta_i\|=\|F_i(U,V)\|\longrightarrow_\omega1 .
                     \qquad}                                       \tag{2}
$$
等式逐项成立，因乘 $D_i^2$ 就是交换整份内块边际的配对。单独的真空重合 $\langle\mathbf\Omega_i,D_i\mathbf\Omega_i\rangle$ 没有在 $\delta$ 上要求任何统一正下界。

## 去掉两端

取固定 $0<h<1/4$、$H>4$，缩小内、外侧读数为 $I'=I\cap\{r>h\}$、$O'=O\cap\{r<H\}$，相应核及乘子用上标 $h,H$。有
$$
 \boxed{\quad
      \|\log(D_i/D_i^{h,H})\|_\infty
                      \le C(h^\alpha+H^{-\alpha}),\qquad\alpha>1/2.
           \quad}                                                   \tag{3}
$$
确实先在 $k_i$ 去掉 $I\setminus I'$。两核之商是给出 $I'$ 后再加 $O$ 与未加 $O$ 时 $I\setminus I'$ 的条件律之比。用给定任意共同记录的两组比较，近片径为 $O(h)$，间距至少固定正数。然后去掉 $O\setminus O'$，用给定 $O'$ 后直径有界的 $I'$ 与距离 $H-O(1)$ 的远组。以上可以先在有限截断做，再穷尽无界余面。核的双向界允许在乘积底测度及真实律上同时使用，亦允许交叉配对。故有 (3)。尤其 (2) 使删去两端的相对误差无需乘上 $\|F_i\|_\infty$。

沿超滤取宏观目标切线 $Y$。固定 $h,H,\delta$ 时
$$
            D_i^{h,H}\mathbf\Omega_i
                   \longrightarrow D_Y^{h,H}\mathbf\Omega_Y
                             \quad\text{宏观强收敛}.                 \tag{4}
$$
这里可用 [两侧核 (3)][project]，两片分隔于同一立方截面的两侧，允许片内有缺口。先在独立边际共同耦合下逼近，再按双向界退回实际耦合。交叉核只须使用不同副本的两份边际。对两份的乘积、倒数与开平方用固定双向界。跨切线的传递如 07 [两面核末节][kernel]，若固定精度的公共柱逼近失败，每项择足够晚的实现原格，保留有限柱内积、核的二次误差及前若干场律测试。对角原格仍趋于 $Y$，与格核收敛矛盾。这也允许逐个 $i$ 先取原格极限。

## 联合环态

任何固定方环 $K=\{h_0<r<H_0\}$，$0<h_0<H_0<\infty$，记 $\mathcal M_i(K)$ 为其中面代数。则
$$
       \boxed{\quad
       \|(\omega_{\zeta_i}-\omega_{\mathbf\Omega_i})
                   |_{\mathcal M_i(K)\bar\otimes\mathcal M_i(K)}\|
                                           \longrightarrow_\omega0 .
                    \quad}                                         \tag{5}
$$
证明中要处理两张量腿间的任意纠缠。以第一腿为例，按[三层表示](../shell/reset.md)取 $w,f,v$ 为一枚稍大方环、再往两边加的缓冲、余面，令 $K$ 严格落在 $w$ 中。可将两界取成 $l_i\ll h_2\ll h_1\ll h_0$、$H_0\ll H_1\ll H_2\ll L_i$，$w$ 在 $h_1,H_1$ 间，$w\cup f$ 在 $h_2,H_2$ 间。给定 $f$ 后，$w,v$ 的联合律对条件边际乘积为 $1+o(1)$ 一致。先比较整枚半径 $h_2$ 的小内端与 $w$，再在给出小内端后比较整个 $w$ 与半径 $H_2$ 外部即可。无条件下 $f$ 对内 $U$ 和外 $V$ 的联合影响也为 $1+o(1)$，同样分两步。

逐份乘条件密度平方根后，面代数只在 $w$ 上按 $f$ 作用，按 [t16x 乘积表示][split]用参考更新公式，允许两圈缓冲。将两次平方根在向量上删去，误差由其一致界付 $o(1)$。对两份 $\mathcal M_i(K)$ 的联合收缩，给定 $(f_1,f_2)$ 只剩两份 $w$ 常数腿上的一个绝对值至多一的矩阵元，乘以
$$
            \int |F_i(U_1,V_2)|^2\,
                          d\pi_i(U_1\mid f_1)d\pi_i(V_2\mid f_2)
                                     =\|\zeta_i\|^2+o(1)
$$
一致成立。撤去坐标变换，得 (5)。

## 两个测试值

取正收缩 $B_i$，假设它与两份网中某一共同固定宏观小菱形的整份张量代数对易。小菱形可取在零时面离原点有正距的同一小方片内。设
$$
     \|B_i\mathbf\Omega_i\|\to_\omega0,\qquad
                  \|(1-B_i)\zeta_i\|\to_\omega0.
$$
则对**每个固定** $\delta$，
$$
       \boxed{\qquad
        \|B_i D_i\mathbf\Omega_i\|+
                  \|(1-B_i)D_i\zeta_i\|\to_\omega0 .
                 \qquad}                                           \tag{6}
$$
事实上先按 (3) 只读一枚固定方环。由 (4) 及小菱形真空循环，任给 $\epsilon>0$，有小菱形内共同有界提升 $P_i$ 使
$\lim_\omega\|(D_i^{h,H}-P_i)\mathbf\Omega_i\|<\epsilon$。可用两份分别提升的有限和积，可把小菱形略加大仍保对易。两份乘子和 $P_i$ 都在一枚固定较大方环内。故按 (5)，$\lim_\omega\|(D_i^{h,H}-P_i)\zeta_i\|\le\epsilon$。两条范数在 $P_i$ 上均趋零，因与 $B_i$ 对易。先消去 $\epsilon$ 再用 (2)–(3) 撤去小孔和远界。全程只固定 $\delta$ 使用，$P_i$ 的范数上盖对 $\delta$、逼近精度和小菱形均可发散。

[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[project]: ../../20261211-tangent-uniqueness/fk/projection.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
