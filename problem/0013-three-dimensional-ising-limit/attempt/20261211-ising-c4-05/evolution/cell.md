# 真面小片的统一上盖与嵌套筛选

**ising-05，条件证明。** 用 03 [小片质量 (1)–(5)](../../20261211-ising-c4-03-even-channel/mass.md)、[测度的面梯度 (1)–(6)](../../20261211-ising-c4-03-even-channel/regular.md)，本端[随机测度 (1)–(5)](../energy/measure.md)、[两点响应核 (1)–(4)](../energy/kernel.md)、[全底面相对比较](../../20261211-tangent-uniqueness/fk/mixing.md)及各自输入。在一条实际切线里工作，服务于[联合型域](domain.md)。所有位置的局部界均限于事先固定的紧集及其固定倍加宽区。下文 $p>1$ 是严格自由壁臂幂，可缩到 $1<p<3/2$。

取固定正高度的参考窗 $H=A_1^0$，$M=M^H$，$D_z u_J=b_J(z)$。置
$$
   w_s(x)=\Gamma_\xi(A_s^x,H),\qquad
   L_B=s M(B)/w_s(o)^2 ,
$$
$B$ 为边长 $s$、中心 $o$ 的水平正方形，$0<s<s_0$ 足够小。若改变方片大小和中心固定倍数，$w_s$ 只改固定倍。对 $u\le s$ 及 $|x-o|\le C s$，有
$$
 \begin{gathered}
      c(u/s)^D\le w_u(x)/w_s(o)\le C(u/s)^p,\qquad
      k(x,z)\asymp w_{|x-z|}(x)^{-2}\quad(|x-z|<s_0),\\
      |c_H(x,z)|+|c_F(x,z)|\le C_F k(x,z)^{1/2},\\
      |D_z\log w_s(o)|\le
         C/w_{s\vee |z-o|}(o)\qquad(|z-o|<s_0).
 \end{gathered}                                                       \tag{1}
$$
这些均为 03 正则稿 (2)–(4) 与两点稿 (4) 的逐面比较。固定正距离以外，$D_z\log w_s(o),c_H(x,z),c_F(x,z)$ 一致有界，$z$ 可在无穷远。最后一项用 03 (4)；对 $c$ 先用同式再取内端极限。$F$ 始终为固定正高度有界紧支读数。

## 正尾

令 $\rho_*=3-2p<1$，固定 $\rho_*/2<\beta_*<1/2$。有
$$
  \boxed{\qquad
           \Pr(L_B>t)\le C\exp(-c t^{2/\rho_*})\qquad(t>0).
        \qquad}                                                      \tag{2}
$$
由 03 小片 (2)，$L_B$ 受换到 $s$ 为单位后的固定方片参考能量质量乘统一常数上盖。具体先在原格对比有限内窗 $h\ll s$ 及其局部振幅，令格距趋零后再令 $h\downarrow0$。固定参考 $H$ 换动参考时用 (1) 和同一固定倍 Harnack 夹住。换单位后的矩估计用[随机测度 (5)](../energy/measure.md)的 $C^n\prod d_i^{-\rho_*}$，$d_i$ 为最近邻距离截在固定小常数。这里每剥一个只读 $c d_i$ 内的正因子，全部其它小片仍有固定比例的缓冲，故相对表费用是每点一个固定常数。无需用未指定增长的 $C_n$。

说明最近邻积分。把每个 $d_i^{-\rho_*}$ 除以 $C n^{\rho_*/2}$ 后，用
$$
       1+\sum_{j\ne i}\mathbf1_{\{\sqrt n|x_i-x_j|<1\}}
                         (\sqrt n|x_i-x_j|)^{-\rho_*}
$$
上盖。展开成各点出度至多一的有向图。每个含 $s$ 个点的连通分量，其积分至多 $C^s n^{1-s}$。删去入度零的叶，每次付 $C/n$。余下若为环，先积掉一个点用两核的二次 Cauchy，仍花 $C/n$，因 $2\rho_*<2$，余下为路径；二点环也如此。固定 $s$ 个标签的分量至多 $(s+1)^s$ 种。所有分割求和后积分至多
$$
   C^n n! n^{-n}[t^n]\exp\left(n\sum_{s\ge1}(s+1)^s t^s/s!\right)\le C_1^n .
$$
末式取足够小固定正 $t$。于是 $\|L_B\|_n\le C n^{\rho_*/2}$，Markov 不等式给 (2)。

在固定紧集取各级标准格片，再用有限个较大片覆盖任一同级任意中心的方片，(1) 允许增大固定倍。因此存在随机变量 $Z\ge1$，$\Pr(Z>t)\le C\exp(-c t^{2/\rho_*})$，使所有小片都有
$$
                    L_B\le Z(1+|\log s|)^{\beta_*}.                \tag{3}
$$
确实每档 $j$ 至多 $C4^j$ 枚，$2\beta_*/\rho_*>1$。也可直接取好事件
$$
 \mathcal G_N:\quad
       L_B\le C(N+|\log s|)^{\beta_*}\ \text{对所有小片},\qquad
       M(P)\le N^{2\beta_*}.
$$
其中总质量由 07 [全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)对平移单位片的 $C(1+|x|)^{-4p}$ 确定倍数上盖及 (2) 给 $\|M(P)\|_n\le C n^{\rho_*/2}$。故 $\Pr(\mathcal G_N^c)$ 快于任意 $e^{-K N}$。下文亦可将 $M(P)^{1/2}$ 并入 $Z$。

## 一条路径上有足够多质量正常的片

固定平移向量，将边长 $r_j=2^{-j}$ 的二幂网格共同平移，保持嵌套。对任意 $K<\infty$ 有 $\delta>0$，使除去概率至多 $C_K e^{-K N}$ 的事件，每个碰到固定紧集的末级片，在其 $N\le j\le2N$ 的祖先中有至少 $N/2$ 枚满足
$$
                              L_B\ge 2\delta .                       \tag{4}
$$
常数与网格平移无关。方片可半开，平面平均下固定线质量为零。

证明先固定一份末级片及其中一点 $y$。在每份祖先内取一枚边长 $c_0 r_j$ 的小方片 $B'_j$，其二倍片包含在距 $y$ 介于 $c_1 r_j,C_1 r_j$ 的环带，且二倍片仍在祖先内。$c_0,c_1$ 为足够小的正常数。按固定步长分为有限组，使同组的二倍片有固定大比例间距。祖先不满足 (4) 时，由 (1) 有 $L_{B'_j}\le C\delta$。

给出同组联合概率的论证，避免把不同层上的外表条件界错当成独立性。取 03 小片 (2) 的有限内宽度比值。其在 $B'_j$ 上的归一积分与一份只读该片二倍域的非负量双向常数可比。后者正是按所列稿子用每个小窗的局部侧顶振幅平方、除以自身均值，再在片内取面积平均。先在原格，所有比较由两段振幅给出。对固定 $N$ 和足够小的固定内宽度，有限宽度归一积分传到切线，有固定紧集上同一份 (1) 负矩界，见 03 小片稿。因而局部替身小于 $C'\delta$ 的概率上极限至多 $C''\delta$，阈值可先加倍避开等号。任一固定子组全部小于阈值的概率由原格相对表逐片分开，至多为 $(C'''\delta)^{\#\text{片}}$。再以双向比较把事件换回有限宽度积分，先对严格小于阈值的开事件传到切线，最后令内宽度趋零。这里可按每枚片各自相同比例的宽度取极限，不传递局部替身本身。若失败档至少 $N/2$，某一组至少 $cN$ 枚失败。对子组、分组及全部末级片并界，费用至多 $C^N(C'\delta)^{cN}$，选 $\delta$ 足够小即得。这里仅需固定的一次负矩。

## 空间及记录的分档估计

在 $\mathcal G_N$ 上置 $A_N=C N^{\beta_*}$。对 $N\le j\le2N+1$ 的边长 $r=r_j$，有
$$
 \begin{aligned}
    \int k(y,z)(1\wedge |z-y|^2/r^2) M(dz)&\le C A_N/r,\\
    \sup_{z\in C_0 B}\int_{C_0 B}\sqrt{k(x,z)}M(dx)
                               &\le C A_N\, w_r(o)/r .             \tag{5}
 \end{aligned}
$$
第一行仅需 $z$ 在固定紧集内，第二行两点都在同一固定倍片内。确实距 $s$ 的一档积分分别花 $C(N+|\log s|)^{\beta_*}/s$ 和 $C(N+|\log s|)^{\beta_*}w_s(z)/s$。第二行用 (1) 的 $p>1$，小档可和。第一行在 $s<r$ 多乘 $s^2/r^2$。$s$ 有固定正下界的紧片上用 $M(P)\le A_N^2$，并入 $C A_N/r$。

取光滑不减门函数 $\chi$，$0\le\chi\le1$，在 $[0,\delta]$ 为零，在 $[2\delta,\infty)$ 为一。设 $p_B=\chi(L_B)$。在 $\mathcal G_N$ 上有
$$
 \begin{aligned}
  \|D p_B\|_{L^2(M)}^2 &\le C_\delta A_N^2/r,\\
  \int_{|z-y|>u}|D_zp_B|^2 M(dz)
           &\le C_\delta (A_N/u+A_N^2) \quad(C_0r\le u\le1),\\
  \int_{|z-y|\le u}|D_zp_B|^2 M(dz)
           &\le C_\delta A_N^3 (u/r)^{p}/r \quad(0<u\le r),
                                                                  \tag{6}
 \end{aligned}
$$
$y\in B$。$D p_B$ 只在 $\delta\le L_B\le 2\delta$ 上非零。由 03 [正则 (1)](../../20261211-ising-c4-03-even-channel/regular.md)，令 $m_B=M(B)$，则
$$
       D_z p_B=2\chi'(L_B)L_B
             \left(\frac1{m_B}\int_B c_H(x,z)M(dx)-D_z\log w_r(o)\right).
$$
近区 $C_0B$，由 (5) 及 $m_B\asymp_\delta w_r(o)^2/r$，有点态 $C_\delta A_N/w_r(o)$。对该区的平方积分，要对 $c_H$ 的积分算子用两次行和 (5)，即 Schur 上盖 $C A_N w_r(o)/r$，作用在 $\mathbf1_B/m_B$ 后平方至多 $C_\delta A_N^2/r$；$D\log w$ 一项直接用 (1)。小片上的点态界配合 $M(B_u)\lesssim (N+|\log u|)^{\beta_*} w_u(y)^2/u$，再用 $2p-1>p$ 得第三行。远区以 (1) 按 $s\ge u$ 求和，紧集外两项都有固定上盖，证其余行。

对任意一条嵌套路径上第 $j$ 级的 $p_j$，由 (6) 得对充分小固定 $\epsilon>0$ 和某个 $\theta>0$，
$$
     \int |D_zp_i|\,|D_zp_j|\,M(dz)
        \le C_{\epsilon,\delta} A_N^{2+\epsilon}
              \frac{2^{-\theta|i-j|}}{\sqrt{r_i r_j}}.              \tag{7}
$$
取 $i<j$。在 $\sqrt{r_i r_j}$ 处分开，内端用 $i$ 的近尾，外端用 $j$ 的远尾，各自乘另一端的总平方根上盖。远尾中 $A_N^2$ 一项也有幂，因为 $r_j$ 至多 $2^{-(j-i)}$。与全域二次 Cauchy 的 $A_N^2/\sqrt{r_i r_j}$ 插值即可。$\epsilon$ 可取到 $(2+\epsilon)\beta_*<1$。

最后在坏事件上，以上所有估计按粗界 $C_\delta e^{C N}(1+Z)^C$ 使用，包括 $m_B^{-1}$ 时改用其任意固定阶的期望界。确实 $1/w_r(o)$ 由 (1) 至多 $e^{CN}$，$L_B^{-1}$ 用 03 小片 (1)，每个固定网格的片数至多 $C 4^{2N+1}$。所需有限次矩的指数系数 $C$ 可先选，与 $\delta$ 无关；门函数及其导数只贡献 $C_\delta$ 常数。含 $\int_B |c_F|\,dM$ 的积分先用 (5) 第二行的同一证明对所有更小档求和，$A_N$ 换为 $C Z N^{\beta_*}$，再用粗界即可。
