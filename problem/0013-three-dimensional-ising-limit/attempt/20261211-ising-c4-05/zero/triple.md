# 两枚远标和任意第三枚近标的三点响应

ising-05 · Lacia。条件几何引理。只用[有号投影 (1)–(2)][odd]、[偶融合 (1)][even]和全尺度二点幂输入。这里第三个盒可与前两者之一交叠。为控制短对碰撞，先在含两枚近标的盒内把近对中心化。

## 结论

在无限原格取 $|x-y|_\infty\asymp R$，$z$ 距两点至多 $C R$。$r\ge1$，$r/R$ 足够小。$U,V,W$ 是分别只读 $Q_r(x),Q_r(y),Q_r(z)$ 的奇函数，记
$$
    n(U)=\|U\|_\infty/g_r,\qquad
    \mathcal T(U,V,W)=\ell(U)E[VW]+\ell(V)E[UW]+\ell(W)E[UV]
                                            -\ell(UVW).
$$
则
$$
 \boxed{\begin{aligned}
    E[UV]&=G(x,y)\ell(U)\ell(V)
              +O((r/R)^\gamma g_R^2 n(U)n(V)),\\
    \mathcal T(U,V,W)&=C_{xyz}\ell(U)\ell(V)\ell(W)
              +O((r/R)^\gamma g_R^2 n(U)n(V)n(W)).
 \end{aligned}}                                                     \tag{1}
$$
这里 $C_{xyz}=\mathcal T(\sigma_x,\sigma_y,\sigma_z)=\partial_x\partial_y\partial_z J(0)$，允许 $z=x$ 或 $y$。若 $z$ 换到距它不超过 $r$ 的任意一站 $z'$，则
$$
                  |C_{xy z'}-C_{xyz}|\lesssim(r/R)^\gamma g_R^2 .    \tag{2}
$$
另对支在 $Q_r(x)$ 的居中偶函数 $E_*$，有
$$
             |\ell(E_* V)|\lesssim(r/R)^\gamma g_R^2
                                      (\|E_*\|_\infty/g_r^2)n(V).
                                                                    \tag{3}
$$
常数可依上述固定倍数。

## 分离两盒

半宽 $s\ge C_*r$ 的同心壁上，奇函数的零场条件均值至多 $C g_s n(U)$，若 $\ell(U)=0$ 可另乘 $(r/s)^\gamma$。居中偶函数投影至多 $C(r/s)^\gamma (g_s/g_r)^2$ 乘其上确界。以上分别用[有号投影][odd]与[偶融合][even]。又 $|\ell(U)|\lesssim n(U)$。对不交两枚半宽为 $cR$ 的壁，先在各自盒内投影再取零场配对或远端磁泛函，值不变。各奇部只留 $\ell(U)$ 乘中心站预测，余项用上述上盖，即得 (1) 首行。对偶部乘奇部，在共同宿主盒另付 $C/g_R$ 乘一次范数，即得 (3)。

把中心位置换到同一支撑盒内的另一站不会改变首行的误差量级。具体地，先在 $Q_{4r}(x)$ 的壁上给定该站与 $\sigma_x$，两种预测范数均至多 $C g_r$，磁系数同为一。其差再投到宏观壁即有严格幂。因此
$$
              |G(x',y)-G(x,y)|\lesssim (r/R)^\gamma g_R^2
                              \quad(|x'-x|_\infty\le r).
                                                                    \tag{4}
$$

## 近对中心化

交换 $x,y$ 后可设 $d=|x-z|_\infty\le|y-z|_\infty$。三点式可精确改写为
$$
    \mathcal T(U,V,W)
        =\ell(U)E[VW]+\ell(W)E[UV]-\ell\big((UW-E[UW])V\big).
                                                                    \tag{5}
$$
若 $d\le C_*'r$，对最后一项直接以 $O(r)$ 的近盒使用 (3)，前两项用 (1) 首行及 (4)。于是
$$
        \mathcal T(U,V,W)
                =2G(x,y)\ell(U)\ell(V)\ell(W)
                       +O((r/R)^\gamma g_R^2 n(U)n(V)n(W)).
                                                                    \tag{6}
$$
真正点读数也有 $C_{xyz}=2G(x,y)+O((r/R)^\gamma g_R^2)$。若 $d$ 有界，(5) 最后一项在常数尺度用 (3)，$y$ 的自旋也从常数尺度投影。若 $1\ll d\le C_*'r$，先将 $\sigma_x,\sigma_z$ 分别投到各自半宽 $d/8$ 的壁，预测范数均至多 $C g_d$。近对中心化后用偶融合传到宏观壁，再乘 $\sigma_y$ 的宏观预测并取磁泛函，得 $C(d/R)^\gamma g_R^2$。余项用 (4)。这就给近对的 (1) 和 (2)。

## 中间距离

若 $C_*'r<d<cR$，分别将 $U,W$ 投至各自半宽 $d/8$ 的壁，令 $C_*'$ 足够大。投影范数至多 $C g_d n(U), C g_d n(W)$，零磁系数者再得 $(r/d)^\gamma$。$V$ 则直接投到自己的宏观小壁，零磁系数者再得 $(r/R)^\gamma$。近对乘积减去均值后，从 $O(d)$ 的共同盒投到与 $V$ 的壁不相交的宏观壁，额外得 $C(d/R)^\gamma(g_R/g_d)^2$。这些投影对 (5) 中的期望和远端读数均保持真值。

因此只要三个函数有一个的磁系数为零，(5) 的末项就由 (1) 第二行的误差上盖。前两项同样成立，因为两项的期望只涉及远隔配对，零磁函数或在磁泛函上或在远配对内。于是可把三个函数逐个换成以各自磁系数乘中心站在半宽 $2r$ 壁上的预测，每次所改为零磁函数，范数至多为原上盖的固定倍。最后三枚预测的所有读数与中心站相同，因为三枚小壁互不相交。这给 (1)。对于 (2) 将 $z,z'$ 的自旋同时在 $z$ 的 $2r$ 壁上取预测，均有 $C g_r$ 上盖，差的磁系数为零，另外两点也在各自 $2r$ 壁上给定即可。当 $d\ge cR$ 时三处均可直接用互不相交的宏观壁投影，零磁函数带一份 $(r/R)^\gamma$，证明相同。

[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
