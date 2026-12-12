# 保持外表时，远标的相对权只由外表决定

Lacia，ising-max-09。候选。接[四标 (1)、(4)](four.md)（7aa77c7b）、[两侧有界时的面上导数](narrow.md)（0e9fbfa7）、[读数发散 (2)–(5)](extreme.md)（7aa77c7b）及[同一近表 (1)](interior.md)（7aa77c7b）。另用 04 [共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。04 [改动内表 (3)–(5)](../../20261211-scale-information/contact/outer.md)（2047145a）处理固定首根余量，[远标 (2)](../../20261211-scale-information/contact/ray.md)（5e81759d）处理孤立首根。这里不设任何排名余量。

## 结论

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，允许正单位倍数。对 $v$ 非负有界紧支体窗，$F(v)\le1$，内点 $x$、远点 $z$，记
$$
   R_{xz}(v)=
       \begin{cases}
         \Gamma_{xz}(v)/h_x(v),&F(v)<1,\\
         D_z F(v)/p(v),&F(v)=1,
       \end{cases}
 \qquad
    p(v)=\lim_{\lambda\downarrow1}(\lambda-1)J(v/\lambda).
$$
$h_x=D_x J$，$p$ 按[边层 (1)](rim.md)（702a92c0）取单位。若两张这样的表 $v,v'$ 在 $Q_r(o)$ 外相同，$x,y\in Q_r(o)$，$z\notin Q_R(o)$，则
$$
           \boxed{\qquad R_{xz}(v)=(1+o(1)) R_{yz}(v')
                             \qquad(R/r\to\infty).\qquad}         \tag{1}
$$
误差只读倍率及模型。不要求两表有共同内标、原有局部空区或围住两表的共同首根前上表。特别，整表恰根时删去任意非空内份 $a\le v|_{Q_r}$，即有
$$
   \boxed{\qquad
       D_z F(v)=(1+o(1))\,p(v)\,
                     \frac{\Gamma_{oz}(v-a)}{h_o(v-a)} .
          \qquad}                                                  \tag{2}
$$
若 $F(v)<1$，则
$$
       q_z(v)-q_z(v-a)
           =(1+o(1))\, R_{oz}(v-a)
                                  [J(v)-J(v-a)].                   \tag{3}
$$
(3) 由 (1) 沿 $a$ 从零积分。各式均可对远标正平均。

只证严格根前。两表同步乘 $t\uparrow1$，首根的单纯性及点标正性给 $R_{xz}(t v)\to D_z F(v)/p(v)$，可直接取 $M^2\Gamma_{xz}$ 与 $M^2 h_x$ 的比值。以下在两远点 $z,w$ 下证明 $\Gamma_{xz}/\Gamma_{xw}$ 的结论，$w$ 可送无穷，分子分母中只需有一个点这样做。由四标 (1)，一张表上的内点可另外改为距 $o$ 为 $o(R)$ 的任一辅助点。

## 有界切面

取中间尺度 $\sqrt{rR}$ 改单位至 $1,g(1)=1$。写 $u_s=v|_{Q_s}$，$k_s=v-u_s$，对 $v'$ 加撇。先设 $J(u_2),J(u'_2),q_o(k_1)$ 皆有上盖。外表 $k_1=k'_1$。按[选面 (2)](bridge.md)（89116029），在 $[5/4,7/4]$ 取半径 $l$ 支付三份固定深度费用。只须证明由任一表删去原小盒中的全部内份 $a$ 后远标比保持。写
$$
        h(t)=u_l-a+t a,\quad k=k_l,\quad f(t)=h(t)+k,\qquad
        S(t)=\frac{M(f(t))}{M(h(t))M(k)} .
$$
沿 $0\le t\le1$，$S$ 非增，深度费用不增加。选辅助点 $p$ 满足 $1/8\le|p-o|_\infty\le1/4$，故与新增各点相隔固定正距。写 $H_i(t)=h_i(h(t))$，$P_z=\Gamma_{oz}(k)$。按同盒两点 (1)，
$$
    D_a\log H_p\le C D_a J(h(t)),\qquad
           0\le\frac{d}{dt} q_p(h(t))\le C H_p(t)D_a J(h(t)).
$$
因此 $H_p(1)\lesssim H_p(0)$，内表上的 $q_p$ 总增量至多 $C H_p(0)$，即使原来 $q_p$ 很大也成立。

先走 $S(t)\ge\delta$ 的区间，$\delta>0$ 固定。由面上导数 $-D_p^h S\le C H_p(t)$ 及 $q_p(f(t))=q_p(h(t))-D_p^h S/S$，得到
$$
       \int_{S\ge\delta}\Gamma_{pa}(f(t))\,dt
                                         \le C_\delta H_p(0).
$$
04 共同外标 (3) 用在 $f(t)$ 和 $h(t)$ 上，比较 $i\in\operatorname{supp}a$ 与 $p$，局部权在两表可比。确实两点距离与一可比，取小固定倍后局部盒不碰 $k$。所以
$$
       \frac{\Gamma_{iz}(f(t))}{\Gamma_{pz}(f(t))}
                     \lesssim H_i(t)/H_p(t) .
$$
用四标 (4)，先对 $a$ 积分再用 Cauchy，
$$
   \left|\frac{d}{dt}\log
               \frac{\Gamma_{pz}(f(t))}{\Gamma_{pw}(f(t))}\right|
         \le o(1)
           \sqrt{\Gamma_{pa}(f(t))\,
                        D_aJ(h(t))/H_p(0)} .                       \tag{4}
$$
由于 $J(u_l)$ 有上盖，右侧在该区间的积分是 $o_\delta(1)$。这里没有用 $G(a,a)$ 的上盖，也未要求 $H_p(0)$ 自身有界。

在 $S\le\delta$ 的余段，由有界面稿的下盖及混合上盖，
$$
  \begin{aligned}
      &-D_i^hS\asymp H_i(t),\quad -D_z^kS\asymp P_z,\quad
                  |D_i^h D_z^kS|\le C H_i(t)P_z,\\
      &\Gamma_{pz}(f(t)) S^2
                         =D_p^h S D_z^k S\,[1+O(\delta)] .
  \end{aligned}
$$
第一行的 $i$ 可为 $p$ 或 $a$ 中任一点，分母同时求导。由第一式，$\int_{S\le\delta}D_aJ(h(t))dt\le C\delta$。故 $D_z^k S$ 在此段上只变 $O(\delta P_z)$，远标比同样只变 $1+O(\delta)$ 倍。先送分离倍率到无穷，再送 $\delta$ 到零。

## 至少一表的内荷发散

若某个固定倍率上的内荷发散，按读数发散稿的第一种几何，重定单位，把两张表均写为
$$
                  A+C+B,\qquad A'+C+B .
$$
两切面半径 $r_0\in[1,2],R_0\in[D,2D]$，$D$ 充分大且固定，$A,A'$ 是内份，$C$ 为共用中环，$B$ 为共用外表。取 $J(u_{1/8})\to\infty$，则 $P=q_o(B)\to0$ 且中环所在加宽段上 $J=o_D(1)$。取 $J(u'_{3/2})$ 的子列。它若也趋无穷，内面取在 $3/2$ 之外留固定缓冲，按两表各自的逆荷深度同时选面。若有上盖，则在 $3/2$ 以内留缓冲为第二张表选普通的低荷面。第一张表仍按逆荷深度。读数发散稿的平均选面允许这些固定缩段，中环和小胞分割取共同版本。

记 $p_j=\Gamma_{oj}(B)$，$j=z,w$。第一表由该稿 (4) 得 $\Gamma_{xz}/\Gamma_{xw}=(1+O(\theta))p_z/p_w$，其中 $\theta=O(D^{-\gamma})+o_D(1)$，$o_D(1)$ 先固定 $D$ 送行极限。第二表若内荷也大，用同式。若内荷有界，中环误差 (2) 仅需两低侧的给壁有界性，故同样成立。此时 $H'=J(A')=O_D(1)$，$P=o_D(1)$，空环配分比趋一，用[小球 (6)](jump.md)（81d5246e）及该稿 (2)–(3)，得
$$
            \Gamma_{yj}(v')=(1+O(\theta)) h_y(A')p_j .
$$
确实一次导数乘积相对于 $h_y(A')p_j$ 为 $o_D(1)$，混合导数给主项。两种情形都得 (1)。

## 共用外表的孔心磁化发散

余下只须处理某个固定倍率上 $q_o(k_s)$ 发散的子列。按读数发散稿第二种几何重定单位，取 $r_0\in[1/D,2/D],R_0\in[1,2]$，两表仍有共同 $C,B$，$P=q_o(B)\to\infty$，两张内份的荷都为 $o_D(1)$。面和 Whitney 小胞与刚才一样取共同版本。对每张表令 $a$ 为原先极小盒中的内份，$A_{\rm 共}=A-a$ 对两表相同。置 $A_t=A_{\rm 共}+t a$，$0\le t\le1$，在该稿 (2) 的同一分母约定下写
$$
 S(t)=\frac{M(A_t+C+B)}
                {M(A_t)M(B)\prod_E M(C_E)},\qquad
           T_j(t)=S(t)-\frac{P}{p_j}D_j^B S(t).
$$
因 $D_j^B S\le0$，有 $T_j(0)\ge S(0)>0$。该稿 (5) 给
$$
         \Gamma_{xj}(A_t+C+B)S(t)^2
                =(1+O(\theta)) h_x(A_t)\, p_j T_j(t).
                                                                    \tag{5}
$$
在 $i$ 属于原先两表可能不同的极小盒时，该稿 (2)–(3) 还给
$$
     -D_i^A S=(1+O(\theta))P h_i(A_t),\qquad
     -D_i^A D_j^B S=(1+O(\theta))p_j h_i(A_t).
$$
这两个式子只向 $a$ 积分，因靠近内切面时 $i$ 未必离壁足够远。内侧贴壁深度费用受原内表控制，所有估计同时成立。主项相消给
$$
   |T_j'(t)|\le C\theta\,P\,D_a J(A_t)
                              \le C'\theta\,[-S'(t)] .
$$
从而
$$
          |T_j(1)-T_j(0)|\le C'\theta S(0)\le C'\theta T_j(0).
$$
即使 $S(0)$ 没有统一下盖也是相对估计。对两张表用共同起点，(5) 给相同的远标比，误差 $1+O(\theta)$。最后送 $D\to\infty$。三段已覆盖全部子列。
