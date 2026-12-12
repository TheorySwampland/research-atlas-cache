# 镜偶三次插入在真平面的弱极限

依赖 [面片](slit.md)、[能量](energy.md) 的输入，另用 t13t [点插入 (1)–(2)](../../20261211-conformal-locality/local/point.md)、[法向通量 (1)](../../20261211-conformal-locality/choice/comparison/flux.md)。这是条件证明。这里先取正高度点再趋向真面，只处理弱配对。此前的通量结论需将 $T_{33}$ 对水平位置用光滑权积分。本页得到其逐点版本，并处理其他镜偶插入。

## 插入与结论

$X$ 表实际磁切线，$u_F=E[F\mid\xi]$，$\xi$ 是零层真面迹，$e_y$ 为 [已标定的法向能量密度](../../20261211-ising-c4-05/energy/square.md)。取一个关于水平面镜像为偶的点插入 $O$，随位置作平移，满足以下性质。

* 对与点相距 $a$ 的全部读数，$O$ 及其位置一阶导数可用该点附近半径 $a/2$ 的薄壳读数表示，范数依次至多 $C a^{-3},C a^{-4}$，允许改变固定比例。与 $a$ 无关的是常数。只需 $0<a\le1$。
* 在与外部读数配对时壳表示一致，可在任一固定的分离小区内用同一张外壳表示。镜偶指 $\theta O(y,t)=O(y,-t)$，$\theta$ 为水平镜像。无需假设全翻号对称。

这些条件适用于 $T_{33}, T_{11}, T_{22}, T_{12},\Theta$。对固定的有界正高度紧支撑读数 $F,G$，定义
$$
         Q_t^O(y;F,G)=E\big[u_G\,\Gamma_\xi(O(y,t),F)\big],
                           \qquad t>0 .
$$
取充分小的 $t$，用半径 $t/8$ 的正高度壳代表。两项条件配对可同时测试任意面函数，故定义无关壳的版本。等价地，
$$
         Q_t^O(y;F,G)=\langle O(y,t)(F-\theta F)u_G\rangle .        \tag{1}
$$
若 $H=A_1^y$，取水平径向对称的磁平均并作清洁壳替换。记
$$
           c_O(t)=Q_t^O(y;H,H)/e_y(H,H) .
$$
它不依赖 $y$。则 $|c_O(t)|\le C$，且对某个 $\epsilon>0$，
$$
 \boxed{\quad Q_t^O(y;F,G)=c_O(t)e_y(F,G)+O_{F,G}(t^\epsilon).\quad} \tag{2}
$$
费用可对有界的 $y$ 集合统一。尤其
$$
 \begin{aligned}
 Q_t^{T_{33}}(y;F,G)&=-e_y(F,G)+O_{F,G}(t^\epsilon),\\
 Q_t^{T_{11}-T_{22}}(y;F,G),\quad Q_t^{T_{12}}(y;F,G)
                    &=O_{F,G}(t^\epsilon) .                        \tag{3}
 \end{aligned}
$$
若 $X$ 有尺度律，$O$ 同时按维数三换元，则 $c_O(t)=c_O+O(t^\epsilon)$ 有极限。一般情形不主张迹的 $c_\Theta(t)$ 有极限。

## 外面片投影的变化

固定 $y$ 并移为原点。取 $F,G$ 的最低高度的充分小固定倍 $\ell$，同时使 $0<\ell\ll1$。常数可依赖该选择。定义
$$
      V_s(G)=E[G\mid \xi_{P\setminus Q_s}],\qquad
      R_s(G)=u_G-V_s(G),\qquad 0<s\ll\ell .
$$
有
$$
                       \|R_s(G)\|_2\le C_G s^{3/2}.                \tag{4}
$$
还需要它在乘另一份条件协方差时的主项。先在原格上工作，公式中先把所有宏观半径乘对应的格宽，省略取整。取 $w=16s$，用轴站 $Y_a=\sigma_{z_a}/g_a$，写 $b=\Gamma_\xi(Y_w,Y_\ell)$，$P_2=E_\pi b^2\asymp s^3$，$d\pi_2=b^2 d\pi/P_2$。取 $\ell$ 使 $F,G,H$ 都在 $Q_{M\ell}$ 外。$S=\Sigma_w$ 为半宽 $w$ 的半盒侧顶面，$\nu_\xi$ 为给定底面后 $S$ 的条件律。令
$$
       g_G(z)=E[G\mid \xi,\sigma_S=z].
$$
它不读 $P\cap Q_s$。$\xi'$ 表按 $\xi_{P\setminus Q_s}$ 条件独立补回 $P\cap Q_s$ 后的底面。

按 [整面秩一 (2)、(6)–(7)](../annealed.md)，有
$$
       (g_G-u_G)\nu_\xi
                 =b\,N_G(\beta)\,m_\alpha+O_{\rm TV}(b s^\delta).
$$
这里 $\alpha,\beta$ 分别为 $Q_a$ 内和 $Q_d$ 外的底面记录，$a\asymp w(\ell/w)^{1/3}$、$d\asymp \ell(w/\ell)^{1/3}$。$N_G$ 为定域化的外系数，$m_\alpha$ 为与 $G$ 无关的有限有号测度，二者的上界一致。证明是以 $S$ 上任意上确界至多一的函数为内测试，在有限表上取全变差。与 [面片 (3)](slit.md) 相比，此处把内外方向交换。

因为 $g_G$ 不变，
$$
 u_G(\xi')-u_G(\xi)
  =\int (g_G-u_G(\xi))\,k_{\xi,\xi'}\,d\nu_\xi,\qquad
      k_{\xi,\xi'}=d\nu_{\xi'}/d\nu_\xi .
$$
$k_{\xi,\xi'}$ 一致有界。将两份底面在 $Q_a$ 外填成同一固定记录，相对表上盖给 $k$ 的一致误差 $O((w/a)^\lambda)$。补表条件律同样只有 $O((s/a)^\lambda)$ 的相对误差，理由同 [面片 (5)](slit.md)，只是此处改变更外侧资料。保持 $b,N_G$ 不动，取补表平均，得到
$$
       R_s(G)=b\,N_G(\beta)\,d_s(\alpha)+O(b s^\delta),
       \qquad |d_s|\le C .                                         \tag{5}
$$
正幂可缩小。由 $P_2\asymp s^3$ 即得 (4)。注意 (5) 只表示原格上的定域化，不须给单站 $Y_w$ 取格极限。

设 $K$ 读 $Q_s$ 内的闭上半空间，$\|K\|_\infty\le1$。按同一整面秩一稿，
$$
       \Gamma_\xi(K,F)
          =b\,l_K(\alpha)N_F(\beta)+O(bs^\delta).
$$
与 (5) 相乘，用 [重权相对混合](../mixing.md)，得
$$
 E[R_s(G)\Gamma_\xi(K,F)]
   =P_2 E_{\pi_2}[d_s l_K] E_{\pi_2}[N_F N_G]+O(s^{3+\delta}).
$$
同样的方法令
$$
        C_w(F,G)=E[\Gamma_\xi(A_w,F)\Gamma_\xi(A_w,G)] .
$$
它等于 $P_2 E_{\pi_2}[l_{A_w}^2] E_{\pi_2}[N_F N_G]+O(s^{3+\delta})$。$C_w(H,H)\asymp s^3$，$E_{\pi_2}l_{A_w}^2\asymp1$，按清洁 Harnack 即得。因此
$$
 \begin{split}
 E[R_s(G)\Gamma_\xi(K,F)]
   &=E[R_s(H)\Gamma_\xi(K,H)]\,\frac{C_w(F,G)}{C_w(H,H)}
                                      +O(s^{3+\delta}).             \tag{6}
 \end{split}
$$
参考窗 $H$ 允许作清洁壳替换。式 (4)、(6) 都可按 [整面](../../20261211-tangent-uniqueness/fk/sharp.md) 及 [挖孔面片](../../20261211-tangent-uniqueness/fk/subplane.md) 的强收敛传到同一切线上，先对有界连续体柱函数，再用等上界的二次逼近。在 (6) 中 $K$ 可随 $t,s$ 改变，只需每次先固定这些正尺度。由 [平方标定 (1)](../../20261211-ising-c4-05/energy/square.md)，
$$
     C_w(F,G)/C_w(H,H)=e_0(F,G)/e_0(H,H)+O(s^{\delta'})
$$
对固定 $F,G$ 成立。式 (6) 中的第一因子至多 $C s^3$，按 (4) 和条件协方差的二次上界即可，故 (6) 可以直接改用能量密度比并保留正幂增益。

## 离点稍远的面资料

若 $v$ 是可积有界面函数、只读 $P\setminus Q_a$，$t<a/16\ll\ell$，则
$$
 \begin{aligned}
 E[v\Gamma_\xi(O(0,t),F)]
   &=\tfrac12\left\langle (O(0,t)-O(0,-t))(F-\theta F)v\right\rangle,\\
 |E[v\Gamma_\xi(O(0,t),F)]|
   &\le C_F\, t a^{-4} a^{3/2}\,\|v\|_2.                           \tag{7}
 \end{aligned}
$$
第一行由 (1) 及镜偶性。第二行先在半径固定小倍 $a$ 的共同外壳上表示括号中的点差，读数 $Z$ 的上确界至多 $C t a^{-4}$，因有位置导数的对偶范数界。给定整面后 $E[F-\theta F\mid\xi]=0$。在与 $F$ 的配对中把 $Z$ 的负侧记录按条件律积掉，所得函数可依赖整面，但逐面绝对值仍受同一上界控制。逐面应用 [任意固定底面下全记录相对影响](../../20261211-ising-c4-05/oscillation.md) 及 [平方 (10)](../../20261211-ising-c4-05/second.md)，得
$$
          \|E[Z(F-\theta F)\mid\xi]\|_2
                            \le C_F\|Z\|_\infty a^{3/2}.
$$
确切地，先在原格取仅读半径 $a$ 内两侧的有界 $Z$，给定底面后对每侧使用相对影响上界 $C b_\xi(a,\ell)$，其二次范数 $O(a^{3/2})$。在连续场上可先把 $Z$ 作有限个上下侧有界连续柱函数乘积的和的等上界逼近。给出整面后二侧独立，两侧各项用 [强收敛](../../20261211-tangent-uniqueness/fk/sharp.md)；也可直接对两侧联合的柱函数作乘积逼近。跨面体窗可先切去零层薄邻，均方误差趋零。再按有界局部读数二次稠密性传到壳代表。与 $v$ 作 Cauchy 得 (7)。

对 $V_s(G)$ 按二幂望远镜到 $\ell$ 的固定小倍。每项 $V_a(G)-V_{2a}(G)$ 只读 $P\setminus Q_a$，其二次范数按 (4) 至多 $C_G a^{3/2}$。故 (7) 给每一项 $C t/a$，末项直接给 $Ct$。求和得
$$
       |E[V_s(G)\Gamma_\xi(O(0,t),F)]|
                                      \le C_{F,G} t/s ,
                          \qquad 16t\le s\ll\ell .                 \tag{8}
$$
特别地，取 $s=32t$，(4) 给剩余 $R_s(G)$ 的二次范数 $O(t^{3/2})$。而取原来半径 $t/8$ 处的壳、直接用上述单侧界，$\|\Gamma_\xi(O(0,t),F)\|_2\le C_F t^{-3/2}$。所以 $|Q_t^O(0;F,G)|\le C_{F,G}$，亦得 $c_O(t)$ 有界。

## 合并及标定

取 $K$ 为 $O(0,t)$ 的正高度壳代表除以 $C t^{-3}$。将 (8) 与改作能量比的 (6) 合并，得到
$$
     Q_t^O(0;F,G)
        =Q_t^O(0;H,H)\frac{e_0(F,G)}{e_0(H,H)}
                      +O_{F,G}(t/s+t^{-3}s^{3+\delta}).
$$
取 $s=t^{1-\rho}$，$0<\rho<\delta/(3+\delta)$，即为 (2)。所有估计在水平紧集内对固定正高度支撑一致。

对 $T_{33}$，以 $F=G=A_1$，将 (2) 对任一固定非负光滑紧支权 $f$ 积分，取 $\int f(y)e_y(F,F)\,d^2y>0$。可以如此选择，因为 $e_0(A_1,A_1)>0$ 且密度连续。按 [法向通量 (1)](../../20261211-conformal-locality/choice/comparison/flux.md) 及其符号约定，左侧为 $-\int f(y)e_y(F,F)\,d^2y +O(t^\kappa)$。因此 $c_{T_{33}}(t)=-1+O(t^{\epsilon'})$。对 $T_{11}-T_{22}$ 与 $T_{12}$，绕竖轴转九十度使指定点处的两个张量变号而保留参考窗，故校准系数恰为零。这证明 (3)。

若有上述齐次性，在 (2) 中取 $F=G=A_a$，$1\le a\le2$。将 $Q_t$ 与能量密度同时按 $a$ 换元，二者都带 $a^{-3}$ 因子，故 $|c_O(t)-c_O(t/a)|\le Ct^\epsilon$。二幂求和得极限。最后，以一般 $O$ 在 (1) 中展开条件协方差，有
$$
     E[E[O(y,t)\mid\xi]\,u_F u_G]
            =\langle O(y,0) F\theta G\rangle
                        -c_O(t)e_y(F,G)+O_{F,G}(t^\epsilon).        \tag{9}
$$
第一项由分离及光滑性取 $t=0$。对法向应力，因 (3)，(9) 的右侧为未扣除配对加 $e_y(F,G)$ 再加小量。

## 范围

(2) 只在两侧均为固定正高度读数时使用，未证明 $\Gamma_\xi(O(y,t),F)$ 有逐点的二次极限。尤其不能将 $G$ 换成依 $t$ 取的近面读数而沿用余项。式 (9) 中的面预测乘积仍可承载独立的标量方向。缺少其对 $\Theta$ 或其他标量的排除，故未从 (2) 得到尺度律或 Comparator C。
