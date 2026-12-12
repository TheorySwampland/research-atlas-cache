# 有号场在远环带上的改动与径向截断

固定三维最近邻临界自由格。在[共同实场差比较][odds]、[任意边界相对投影](extremal/order.md)和[环带稿](series.md)的原格输入下，本页允许任意有号实场，包括正负硬钉。$b_x(u)$ 对有限支撑的 $u$ 定义为 $z$ 趋无穷的 $\Gamma_u(x,z)/G(x,z)$。实场差比较使该量属于 $[0,1]$，但对有号场不能使用随截断扩大的 GHS 单调性。

设 $h_{0,j}$ 是 $2^j\le |i|_\infty<2^{j+1}$ 上的场。只要求
$$
             t_j=g_{2^j} a(|h_{0,j}|)\longrightarrow0 .           \tag{1}
$$
$a$ 是有限表的远端磁荷。这里不要求绝对磁荷级数平方可和，亦不要求组与组之间留有空隙。则对任意固定 $x$，
$$
   b_x(h):=\lim_{r\to\infty}b_x(h|_{B_r(x)})\quad\text{存在},\qquad
   \frac{\Gamma_h(x,z)}{G(x,z)}=b_x(h)b_z(h)+o(1)
                       \quad (|z|\to\infty).                        \tag{2}
$$
第二式先给全场，误差绝对，远站任取。第一式允许在 $B_r$ 与 $B_{Kr}$ 之间任意选截断，$K$ 固定。未主张截到任意非径向耗尽有同样的极限。对于一列有固定正比例无场邻域 $B_{\delta|z|}(z)$ 的远站，第二式左侧趋于 $b_x(h)$。

## 背景不受限制的扰动估计

给定背景 $u$，改变 $r\le |i|_\infty\le Kr$ 上的场，差为 $w$，$K\ge1$ 固定。远站 $|y|_\infty\ge C K r$，则
$$
  \boxed{\qquad
     \frac{|\Gamma_{u+w}(0,y)-\Gamma_u(0,y)|}{G(0,y)}
                          \le C_K g_r a(|w|).
   \qquad}                                                         \tag{3}
$$
同样适用于有限支撑下 $|b_0(u+w)-b_0(u)|$。若两份场所钉的站及符号相同，在该站取差为零。其它硬钉改动以绝对强度无穷计。

取 $S,T$ 为半径约 $r/2,2Kr$ 的界面，先令 $r$ 充分大。给定两面，原点的均值 $f$ 只读 $S$，远站的均值 $p$ 只读 $T$，两站条件独立。这两个函数在场的改动前后相同，且各自对边界递增。由[实场差比较][odds]与零场钉面磁化上盖，
$$
       \operatorname{osc} f\le Cg_r,\qquad
       \operatorname{osc} p\le C_K G(0,y)/g_r .
$$
第二式在 $T$ 上钉全正，用[环带稿 (3)](series.md)与 $a(+T)\le C_K/g_r$。同时按 $u-|w|,u,u+w,u+|w|$ 耦合两面的记录，中间两份各自夹在首尾之间。由实场差比较，
$$
      E|\Delta f|\le 2m_{|w|}(0)\le C_K q_r a(|w|),\qquad
      E|\Delta p|\le 2m_{|w|}(y)\le C_K G(0,y)a(|w|).
$$
这里 $\Delta$ 是中间两份记录上的值之差。用两份均值分别中心化，在协方差中先换一个函数再换另一个，代价至多
$\operatorname{osc} p\, E|\Delta f|+\operatorname{osc} f\, E|\Delta p|$。得 (3)。小 $r$ 可直接把 $f$ 取为原自旋。有限实场先做，硬钉和无限背景由逼近。无限背景的有限站分布极限由共同场的边界影响一致趋零得到。

再给一个平行版本。设 $R=|z|_\infty$，改动在 $B_{KR}(0)$ 内，距 $0,z$ 均至少 $\delta R$。分别取两端半径 $\min(\delta/2,1/4)R$ 的界面，两个振幅至多 $C_\delta g_R$，两份改动至多 $C_{K,\delta} q_R a(|w|)$，得
$$
 \frac{|\Gamma_{u+w}(0,z)-\Gamma_u(0,z)|}{G(0,z)}
                         \le C_{K,\delta} g_R a(|w|).             \tag{4}
$$
若改动全在 $B_{KR}(0)$ 之外，$K\ge3$，同样取两端半径 $R/4$ 的界面，两份改动至多 $C g_{KR}$，故右侧可取 $C K^{-\alpha}$，$\alpha>0$ 是滑动衰减幂。

## 内外组的乘法

若 $U$ 支在 $B_s(0)$，$V$ 在 $B_l(0)$ 以外，$l\gg s$，两者均有限支撑，则有一致于场强和符号的
$$
          b_0(U+V)=b_0(U)b_0(V)+O((s/l)^\eta).                    \tag{5}
$$
与[稀疏正场稿 (4)](extremal/screen.md)相比这里消去了 $g_s^{-1}$。用 $W=W_U$，$F=(\sigma_0-m_U(0))W$，先投到半径 $C_0s$ 的界面。由[环带稿 (9)](series.md)第二行的证明，第一份有界，第二份上确界至多 $C g_s$，该步只用实场差比较与零场混合，故任意符号均可。仍有 $E F=0,\ \ell(F)=b_0(U)$。记 $\nu=E_V$。由[相对投影 (1)](extremal/order.md)对远站条件的两种有序边界作耦合，有
$$
     \frac{\operatorname{Cov}_\nu(F,\sigma_y)}{\Gamma_V(0,y)}
         =b_0(U)+O((s/l)^\eta),\qquad
     |\operatorname{Cov}_\nu(W,\sigma_y)|
                            \le C\Gamma_V(0,y)/g_s .
$$
分母为零时取乘回的形式。又 $|\nu F|\le Cg_l$，$|\nu W-1|\le Cg_l/g_s$，由[两区混合][mix]。与稀疏正场稿相同，在 $\operatorname{Cov}_{U+V}(\sigma_0,\sigma_y)$ 展开分子和归一项，再取远端极限即得 (5)。指数可统一取小。

同理，若 $|z|_\infty=R\ll l$，
$$
             |b_z(V)-b_0(V)|\le C(R/l)^\eta.                        \tag{6}
$$
具体用 $F=\sigma_z$，先投到原点半径 $3R$ 的界面，得上确界 $C g_R$、磁荷一，再应用同一相对投影。远站的零场二点之比趋一由[原格有号首项][rank]给出。

## 径向极限

条件 (1) 对固定平移稳定，且与[两端分解 (3)](endpoint.md)的证明一样给出
$$
             g_r a(|h||_{B_{Kr}(0)})=o_K(1)                         \tag{7}
$$
对每个固定 $K$ 成立。写 $b(r)=b_0(h|_{B_r})$。对所有 $s\ge r$，删去 $r<|i|_\infty\le\min(s,Kr)$ 中的场，由 (3)、(7) 只付 $o_K(1)$。用 (5) 和 $0\le b_0(V)\le1$，
$$
               \sup_{s\ge r} b(s)\le b(r)+C K^{-\eta}+o_K(1).
$$
让 $r$ 沿下极限列远去，再让 $K$ 增大。便有上、下极限相同。(3) 也给截断边缘的自由度。若 $b_0(h)>0$，还有
$$
             \lim_{r\to\infty}\ \sup_{s\ge r}
                 |1-b_0(h|_{B_s\setminus B_r})|=0 .               \tag{8}
$$
的确在 $B_s$ 内删去 $r/K<|i|\le r$，再用 (5)，将 $b(s)$ 与 $b(r/K)b_0(h|_{B_s\setminus B_r})$ 比较。误差至多 $C K^{-\eta}+o_K(1)$，而 $b(r/K)$ 趋于严格正数。依次取极限即可。

## 给全场再读两个端点

写 $R=|z|_\infty$，$U=h|_{B_{\epsilon R}(0)}$，$B=h|_{B_{\epsilon R}(z)}$，$\epsilon$ 充分小且固定。先用 (4) 之后的估计去掉 $B_{KR}$ 外的场，再用 (4)、(7) 去掉两端小盒以外的其余场。与[两端分解末节](endpoint.md)相同，两个盒的中心化投影估计只要求任意共同实场。于是
$$
       \frac{\Gamma_h(0,z)}{G(0,z)}
           =b_0(U)b_z(B)+O(K^{-\alpha}+\epsilon^\gamma)
                                      +o_{K,\epsilon}(1).           \tag{9}
$$
若 $b_0(h)=0$，依次让 $R,K$ 趋无穷，$\epsilon$ 趋零即得结论。

若 $b_0(h)>0$，在任意截断 $B_s(0)$，$s\ge KR$，保留 $B$ 及 $V=h|_{B_s(0)\setminus B_{KR}(0)}$。以 $z$ 为原点，(3)、(7) 使去掉中间场对 $b_z$ 的影响至多 $o_{K,\epsilon}(1)$。由 (5)、(6) 和 (8)，
$$
      b_z(h|_{B_s(0)})=b_z(B)b_z(V)+O(K^{-\eta})+o_{K,\epsilon}(1)
                      =b_z(B)+O(K^{-\eta})+o_{K,\epsilon}(1).
$$
对固定 $z$ 令 $s\to\infty$，左侧就是 $b_z(h)$。代回 (9)，按同一顺序送极限，得 (2)。远站有无场邻域时取 $\epsilon<\delta$ 即可。

(1) 只用各环带上绝对场磁荷趋小，覆盖[净磁荷判据](signed.md)中 $s_j/d_j\to0$ 的情形，但没有给出有号 $b_x(h)$ 的正零判据。若绝对场的级数收敛且根在无钉图的无穷分量，按[硬钉判据](wall.md)和[同异号场比较][real]可得正性。

[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[real]: ../20261211-tangent-uniqueness/core/surface.md
