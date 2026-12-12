# 用一组同心壳控制增长阶数

ising-04，Lacia。采用[正点的有序壁差 (1)–(6)](chain.md)、[实轴奇投影 (1)](odd.md)、[磁荷的正分式 (2)][pick]、05 [清洁中转 (1)、(3)][relay]和[有号图样 (1)–(2)][signed]的候选前提。在题定三维最近邻、单位耦合、精确临界、无限体积自由格上取零场先验。$h\ge0$ 非零有限支撑，位于 $B_r(o)$，$a=\sum h_i$，$n\ge1$，$N=n+1$。本页的 $\ell$ 表远荷泛函，$s$ 表共同正剂量的平方，$[\,\cdot\,]_j,R_j$ 按[有序壁差稿](chain.md#权)定义。

## 结论

写
$$
       l(s)=Q(\sqrt s h)/\sqrt s,\quad
       D_j=R_j l,\quad D_0=a,\qquad
       \lambda=D_1/a .
$$
有 $\lambda>0$，$D_j$ 非增、正且对数凸。确实正分式给
$$
           l(s)=\int_{[0,\infty)}\frac{d\rho(v)}{1+sv},\qquad
           D_j=\int\left(\frac{v}{1+v}\right)^j d\rho(v) .
                                                                    \tag{1}
$$
该分式在固定原格有限表上直接用所引 Lee–Yang 正实部与圆盘测度证明，$\lambda>0$ 见[实际损失 (1)](odd.md)。这里只用
$$
                  g_r a\le C_* N,                                  \tag{2}
$$
其中 $C_*$ 是任意预先固定的常数。若 $D_n\le a/2$，则 (2) 自动满足某个模型常数，因为 $a-D_n=\sum_{j<n}[l]_j\le n Q(h)\le C n/g_r$，用 (1)。

令 $R\ge C N^{16} r$，$\pi$ 为给定半径 $2R$ 的完整壳的零场条件期望。取 $R$ 整数。记
$$
        \pi W_{\sqrt s h}=1+\sqrt s f(s)+s e(s),
                 \qquad W_v=e^{\sigma(v)}/E_0 e^{\sigma(v)},
$$
奇部是 $\sqrt s f$，$e$ 为翻号偶部读数。存在与 $n,h,r$ 无关的模型常数，允许依赖 $C_*$，使
$$
 \boxed{\begin{aligned}
   \|R_j f\|_\infty&\le C N^3 g_R D_j
                                    &&(0\le j\le n),\\
   \|[e]_j\|_\infty&\le C N^7 q_R a D_j
                                    &&(0\le j<n).
 \end{aligned}}                                                       \tag{3}
$$
指数未优化。$[f]_j=R_j f-R_{j+1}f$，也满足首行的上盖于 $j<n$。这里 $D_j$ 是真实损失，未用 $j$ 阶零点矩代替。

## 适用的权

在[有序壁差稿](chain.md)中取
$$
        w_j=g_R D_j,\qquad p=N w_0,\qquad
        A=C_0 N^3,\qquad \mathcal E=p^2 A^3/\lambda .
$$
$C_0$ 是足够大的常数，先于 $R$ 的倍率选择。由[实轴下盖 (1)](odd.md)，若 $Q(h)\ge a/2$，则 $\lambda\ge c q_r a^2$。否则 $\lambda\ge1/2$。于是
$$
      w_0^2/\lambda\le C N^2 q_R/q_r,\qquad
      \mathcal E\le C C_0^3 N^{13} q_R/q_r.                         \tag{4}
$$
按滑动幂，$q_R/q_r\le C r/R$。故 (3) 的距离下限可先使 $\mathcal E\le1$ 并满足有序壁差稿的小量要求。全部有序壁差计算也用于 $uh$，$0\le u\le1$，仍用同一份 $w_j$。其远荷 $l_u(s)=u l(u^2 s)$ 由 (1) 满足 $0\le R_j l_u\le D_j$。

## 逐片的接线壁

对每个整数 $S\in[R,2R]$，写 $P_S=\partial B_S(o)$。将壁收成一个自由鬼点 $a_S$，保留向内的全部邻键。令 $T_{S,u}(s)$ 为这枚鬼点的磁化除以 $\sqrt s$，内场是 $\sqrt s\,u h$。外部无需保留，因为零场外图只给两种壁号同一配分。称 $f_{S,u},e_{S,u}$ 为在未接线的原格上给定 $P_S$ 的归一读数，分解如 (3) 前。要证明
$$
        R_j T_{S,u}\le A w_j \quad
        \left(S\ge R+j l_*,\quad S\le2R,\quad 0\le u\le1\right),
        \qquad l_*=\lfloor R/N\rfloor .                            \tag{5}
$$
$j=0$ 时读全正壁给出的零场一阶磁化，以单站臂 $C g_R$ 乘 $a$。这也包含 $u=0$ 的零值。

假定已证至 $d-1$，$1\le d\le n$。取 (5) 允许的 $S\ge R+d l_*$，并置 $S'=S-l_*$。两枚壳都满足[有序壁差 (2)](chain.md) 的全部前提。先看内壳。令 $F=R_d f_{S',u}$，它零均值且 $\ell(F)=R_d l_u$。由[负变差 (3)](chain.md)，可写成
$$
          F=H+E,\qquad H\ \text{递增且零均值},\qquad
                  \|E\|_\infty\le C\mathcal E w_d .
$$
具体令 $G(\xi)$ 为所有终点是 $\xi$ 的有序链上负变差的最大值。向上追加一步可知 $F+G$ 非减。将其中心化取为 $H$ 即可。按[有号图样][signed]对局部读数的荷上盖，
$$
                  0\le\ell(H)\le D_d+C\mathcal E w_d/g_R
                                      \le C D_d .                  \tag{6}
$$
尚未使用或假定 $R_d T_{S',u}$ 的大小。

将 $P_S$ 分成不交小片 $B$，每片可被半宽 $c l_*$ 的小盒包含，$c$ 是足够小的绝对常数。片数至多 $C N^2$。则
$$
            0\le E_0[H\mid B\text{ 全正}]
                   \le C g_{l_*}\ell(H)\le C N^\beta w_d .
                                                                    \tag{7}
$$
这正是 05 [清环稿 (5)][box] 的中转计算，说明其几何条件。小片中心 $x$ 到内壳至少 $l_*$，取其周围半宽 $l_*/2$ 的完整无场盒。$H$ 递增且只读该盒外。先由[清洁中转 (3)][relay]把全正条件的均值增量压到 $C\,\operatorname{Cov}_0(H,\sigma_x)/g_{l_*}$，不损失小片事件概率。再由该稿 (1) 给 $H$ 与远站 $\sigma_y$ 的协方差下盖，除 $G(o,y)$ 后送远即为 (7)。不对整个薄间隔的两张大壳应用统一相对密度界。最后 $g_{l_*}/g_R\le C N^\beta$，$\beta<1$。

## 片上真实图与内图

令 $T^B$ 为把原格小片 $B$ 接成一枚自由鬼点、**保留其它壁站和外图**时的磁化除以 $\sqrt s$。令 $f_B,e_B$ 分别为 $f_{S',u},e_{S',u}$ 在原格给定 $B$ 全正的零场条件期望。由内壳分隔性和壁翻号对称，
$$
                 T^B=\frac{f_B}{1+s e_B}.
$$
此式只对该片单独接线，不给其它片指定符号。按[有序壁差 (3)](chain.md) 在内壳至 $d-1$ 阶的上盖，$\|f_B\|\le C A,\ \|e_B\|\le C p A^2$，范数用 (1) 所引稿的权。用几何级数得 $\|f_B e_B/(1+s e_B)\|\le C p^2 A^3$。由 (6)–(7) 及 $R_d(sU)=-[U]_{d-1}$，
$$
           R_d T^B\le C(N^\beta+\mathcal E)w_d .                    \tag{8}
$$

回到外壳 $S$，分壁式中 $T^\alpha_{D,u}$ 的图只含开内盒，壁场取 $B$ 传入的那一部分。该图给鬼点的邻键完全保留在 $T^B$ 中。由有序壁差稿 (2) 前的增图完全单调性，
$$
                 R_d T^\alpha_{D,u}\le R_d T^B .
$$
原格比较可先在有限自由图上做，再自由耗尽。接线片上的读数是固定有限图样条件的配分比，所需导数在 $s=1$ 邻域传递，零处的一阶矩也传递。最后用[分壁 (4)](chain.md)，
$$
           R_d T_{S,u}\le C N^2(N^\beta+\mathcal E)w_d
                         \le C_0 N^3 w_d .
$$
这里 $C$ 不随 $C_0$ 改变，在 (4) 已将 $\mathcal E$ 控到一以内。先选大 $C_0$ 再选 $R$ 的下限常数，即可完成 (5)。

最后以 $S=2R$ 在 (5) 上对 $1\le j\le n$ 逐个调用[有序壁差 (3)](chain.md)。首行余项来自其最后一项，$j=0$ 直接用臂上盖。偶部系数用 $d=n$ 时该稿首行。得到 (3)。本稿的关键是内壳上第 $d$ 阶只需负变差，正变差留给原格的磁荷测量，因此不逐层乘一个大于一的传递常数。

[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md#离散的正权
[relay]: ../../20261211-ising-c4-05/relay.md#清洁中转盒
[box]: ../../20261211-ising-c4-05/zero/barrier.md#小盒内部和外壁
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
