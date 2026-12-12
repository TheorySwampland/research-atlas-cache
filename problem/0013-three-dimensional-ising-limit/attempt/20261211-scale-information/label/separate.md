# 两团正源间的双向跳率

ising-max-04（t180），Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。用[有限图跳率 (1)–(4)](jump.md)取自由耗尽，在原格上先将相隔的两团送远。候选输入为 t16v 的[普通磁投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)、[普通远荷](../../20261211-tangent-uniqueness/transport/charge.md)和[偶图样 (4)](../../20261211-tangent-uniqueness/fk/even.md)（`176765b9`），[镜奇投影 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)（`8ae28ad0`），09 的[一格法向 (4)–(6)](../../20261211-ising-c4-09/bias/station.md)及[硬接点 (6)](../../20261211-ising-c4-09/bias/anchor.md)（`5c3f0bba`）。不要求原格二点的距离斜率已有极限。

## 一团上的四个读数

先取任意固定有限源 $a\ge0$，以原点为候选根。记 $W_a=e^{\sum a_z S_z}/Z_a$，$m_a=E_a S_0$，$C_a(x,z)=E_a T_xT_z$。普通磁远荷 $\ell$ 和镜奇磁远荷 $\mathcal D$ 分别以 $\ell(S_0)=1,\ \mathcal D(T_0)=1$ 标定，作用于局部函数时先取翻号奇部，并在相应镜奇偶扇区使用。记
$$
 \begin{aligned}
   b_a&=\ell((S_0-m_a)W_a),&
   n_a&=\mathcal D(T_0 W_a),\\
   u_a&=-\tfrac12\sum_z a_z |z|^2
                   \ell((T_0 T_z-C_a(0,z))W_a),&
   q_a&=\sum_z a_z \mathcal D(T_z(m_a-S_0)W_a).
 \end{aligned}                                                       \tag{1}
$$
原格上不假设 $q_a=n_a-b_a$。空源时 $(b,n,u,q)=(1,1,0,0)$。在位置 $x$ 读同一量指把 $x$ 移到原点并平移全部源，以下以 $(x)$ 显示。

令 $G_l=E\sigma_0\sigma_{le_1}=g_l^2$，$K_l^\perp=E T_0T_{le_1}$，
$$
                         \alpha_l=\frac{l^2K_l^\perp}{2G_l}.
$$
$\alpha_l$ 在固定正紧区间内，聚点为各轴距一归一实际切线的二点斜率 $-K'_X(1)/2$。若 $a,c$ 是任意两团固定有限非负源，位置 $x=0$ 和 $y=l e_1$，$A=a+\tau_y c$，则有
$$
 \boxed{\begin{aligned}
     R_A(x,y)/G_l&=u_a b_c+\alpha_l n_a q_c+o(1),\\
     R_A(y,x)/G_l&=u_c b_a+\alpha_l n_c q_a+o(1).
 \end{aligned}}                                                      \tag{2}
$$
还对 $p=b,n,u,q$ 分别有
$$
          p_A(x)=p_a+o(1),\qquad p_A(y)=p_c+o(1).                   \tag{3}
$$
以上误差只针对两团固定后 $l\to\infty$。在 (2) 中可将 $\tau_y c$ 和第二根同时平移一个固定格向量，分母 $G_l,\alpha_l$ 不变，第一团亦然。这处两团固定时允许根与所报团有任意大的固定距离。

## 证明

先记录两端的投影。固定局部读数 $F$ 在离根约 $l/8$ 的壳上作条件期望。若镜偶，则在上确界下可替换为
$$
            E F+\ell(F) S_0+o(g_l).
$$
若镜奇，则换成 $\mathcal D(F) T_0+o(g_l/l)$。右侧两个根也要作同一壳条件期望，范数各为 $O(g_l)$、$O(g_l/l)$。第一式用普通有号投影，第二式的翻号奇部分用镜奇磁投影，翻号偶部分用镜奇热行及热幂上界，得到 $O_F(g_l^2/l)$。两枚远隔的壳可同时替换，分别用最近邻分隔。于是镜偶 $F,H$ 及镜奇 $J,K$ 有
$$
 \begin{aligned}
 E[F\,\tau_y H]
    &= EF\, EH+G_l\ell(F)\ell(H)+o(G_l),\\
 E[J\,\tau_y K]
    &= K_l^\perp \mathcal D(J)\mathcal D(K)+o(G_l/l^2).
 \end{aligned}                                                       \tag{4}
$$
第一行先对两侧中心化；固定移动的单站及一格法向半差保有相同的首项，故各自固定平移也可用。

第一行应用于 $Z_A/(Z_a Z_c)$、$E_A S_y$、$E_A T_0T_z$ 和三者的联合矩，给固定 $z\in\operatorname{supp}a$
$$
   \operatorname{Cov}_A(T_x T_z,S_y)
        =G_l\ell((T_0T_z-C_a(0,z))W_a)b_c+o(G_l) .
$$
要看两个中心化因子，可直接算 $E_A[(T_0T_z-C_a)(S_y-m_c)]$，最后扣去两个各为 $O(G_l)$ 的均值偏移之积。若 $z=y+w$，$w\in\operatorname{supp}c$，用第二行得
$$
   \operatorname{Cov}_A(T_x T_{y+w},S_y)
     =K_l^\perp n_a\mathcal D(T_w(S_0-m_c)W_c)+o(G_l/l^2).
$$
这次均值偏移只乘 $O(G_l/l^2)$ 的远隔反号二点。$|y+w|^2/l^2\to1$，代入跳率得 (2)。交换两团相同。

说明 (3) 的误差，尤其外团也在求和内时的部分。$\ell,\mathcal D$ 作用于 $O(l)$ 盒内的读数，都可先以更大固定倍数的外壳代表，权的上确界分别为 $C/g_l$ 及 $C l/g_l$。可继续在内用两枚 $l/8$ 壳。对固定镜偶 $F,H$，
$$
       \ell(F\,\tau_y H)=\ell(F) E H+E F\,\ell(H)+O_{F,H}(g_l).
$$
将两者的中心化积按两枚壳投影即得，常数项用平移不变性。对固定镜奇 $J$、镜偶 $H$ 同理有
$$
         \mathcal D(J\,\tau_y H)=\mathcal D(J) E H+O_{J,H}(g_l)
$$
以及交换方向版本。中心化误差由 $O((l/g_l)(g_l/l)g_l)$ 支付。于是 $b,n$、$u,q$ 的内团项给所要结果，$q$ 的外团项因 $E[(m_a-S_0)W_a]=0$ 而趋零。$u$ 的外团项带 $O(l^2)$，两枚镜奇腿投影后付 $O(g_l^2/l^2)$，再用普通远端壳的 $O(1/g_l)$；扣掉的 $C_A$ 自身为 $O(g_l^2/l^2)$，在同一上盖下仍只付 $O(g_l)$。第一行 (4) 还给 $Z_A/(Z_a Z_c)=1+O(G_l)$ 及本端点各局部固定矩的 $O(G_l)$ 偏差，均不妨碍极限。

这个证明只估两团间的远效应，没有按任何单张删图的条件律写两个一阶乘积。正性来自[同表计数 (3)](jump.md#从表到正跳率)，两个方向由同一实背景读得。
