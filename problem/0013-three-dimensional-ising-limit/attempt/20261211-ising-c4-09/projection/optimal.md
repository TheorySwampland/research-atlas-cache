# 网格首根比最优窗，两场的首根同时孤立

Lacia，ising-max-09。候选。合并[网格 (1)–(4)](grid.md)、[标尺 (1)–(5)](scale.md)、[有质量环 (1)–(4)](dense.md)、[稀薄段 (1)–(3)](sparse.md)、[穿过各段 (1)–(5)](chain.md)。另用 04 [余量 (1)](../../20261211-scale-information/contact/margin.md)（a999252f）、[共同外标 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）及 09 [内外 (6)](bridge.md)（89116029）、[第二根 (1)](second.md)（fe7ce9c6）。这里的最优性仅在给定有限网格上，允许网格随试验任意改变。

## 结论

取题定三维最近邻单位耦合精确临界零场无限体积自由态的两条实际磁切线正倍数 $Z,W$，全尺度二点根共同双向可比。取一枚立方的有限等距立方网格。非负非零体窗 $f$ 为每格常值，格外为零，在这一族上最大化 $F_Z(f)/F_W(f)$。记
$$
       \Delta_U=1-\lambda_{2,U}(f)/F_U(f),\qquad U=Z,W .
$$
则有只读模型及比较常数的 $C$，每个 $d>0$ 还有 $c(d)>0$ 使
$$
      \boxed{\qquad \Delta_W\le C\Delta_Z,\qquad
                        \Delta_Z\ge d\ \Longrightarrow\
                                     \Delta_W\ge c(d) .\qquad}     \tag{1}
$$
对任意这样的列，两个余量同时趋零，或者同时有一条统一正下盖的子列。第二个方向未给线性精度。不要求 $M(c)$ 在首端有平台，亦不要求格上最优比已等于全窗上确界。

## 按每个格子中的多数取整

用 $z=f/F_Z(f),w=f/F_W(f)$。若 $0\le p\le z$、$F_Z(p)\ge1-\epsilon\ge1/2$，则在每格 $I$ 上 $D_x F_Z(p)$ 上下可比。事实上网格 (1) 证明中的密度界、微小固定比例盒估计和 04 共同外标比较同样适用于 $p/F_Z(p)$，无需 $p$ 本身格上常值。又
$$
                 D_{z-p}F_Z(p)\le1-F_Z(p)
$$
由首根凸性。舍去所有 $p(I)\le z(I)/2$ 的格子，损失的原法向至多 $C\epsilon$，因为每一格按上面的可比性以该格内的 $z-p$ 支付。因此保留格的并集 $D$ 有
$$
                  F_Z(z|_D)\ge1-C'\epsilon,\qquad
                  F_W(w|_D)\ge F_Z(z|_D).
$$
第二步恰用格上最优性。若有若干份 $p_j$ 满足 $\sum p_j\le z$，各自保留的格子不交。取两份，用第二根 (1) 于 $Z$ 选到 $\epsilon\le C\Delta_Z$，再用两份前缀于 $W$，得 (1) 首项。$\epsilon$ 大时调常数即可。取整本身适用于任意份数。

## 小侧孤立时只剩一条无界长的尾窗

从此设 $\Delta_Z\ge d$。沿用标尺至穿段诸稿的固定 $b>0$、中心 $o$、$Q_R=Q_R(o)$，$g_r=g_{Z,r}$。以下读 $W$，$w_R=w|_{Q_R},\ k=w-w_b,\ k_R=k|_{Q_R}$。已有
$$
 \begin{aligned}
   &F(w_{2b})\le 1-c,\qquad
             g_R J(k_R)\le C\quad(R\ge b),\\
   &\frac{g_R h_o(k_R)}{g_s h_o(k_s)}
                       \le C(s/R)^\xi \qquad(R\ge s\ge b).
 \end{aligned}                                                      \tag{2}
$$
另有 $\gamma>0$ 使所有半宽至多 $\gamma\max(b,|x-o|_\infty)$ 的 $x$ 心盒上 $w$ 的限制均有固定首根余量。这在远区用网格 (2) 及 $Z$ 在最小盒外的余量，近区用统一小盒余量。下文常数还允许读 $d$。

## 把二点根倒数改成实际邻域质量

设 $s\ge b$，$s\le |y-o|_\infty\le 2s$，$R\ge s$。04 共同外标比及 (2) 首行给
$$
    h_y(k_R)\lesssim
           \frac{h_o(k_R)}{h_o(k_s)}\,h_y(w|_D)
$$
其中 $D$ 可取覆盖 $Q_{\gamma' s}(y)$ 的半宽 $2\gamma' s$ 盒，$\gamma'$ 足够小固定。$o$ 的局部半宽换为 $s$，$y$ 的局部半宽取 $\gamma' s$ 即得。取固定数目覆盖，使各盒有固定余量且在 $Q_{4s}\setminus Q_{s/2}$ 内。按单腿正分式用各盒自身的径向导数，有
$$
      \int_{Q_{2s}\setminus Q_s} h_y(k_R)\,dw(y)
       \lesssim \frac{h_o(k_R)}{h_o(k_s)}
                                  |w|_{Q_{4s}\setminus Q_{s/2}}.   \tag{3}
$$
在 $Q_b$ 上同理用固定远点比较得右侧至多 $C h_o(k_R)|w|_{Q_{4b}}$，因 $L_b(o;k_R)=1$。先用球质量及 (2) 次行作几何求和，得到
$$
                    D_{w_R}J(k_R)\lesssim 1/g_R .
$$

实际还有
$$
                  \boxed{\qquad
                    D_{w_R}J(k_R)\lesssim |w|_{Q_{8R}} .
                         \qquad}                                  \tag{4}
$$
记右侧质量为 $m$。先有 $J(k_R)\lesssim m$。沿半径增加 $k_s$ 时，新面 $y$ 的 $h_y(k_s)$ 由一层估计及 $g_s J(k_s)\le C$ 上盖为 $C h_y(w|_D)$，用 (3) 的同一局部覆盖。对每个倍段分别积分，此时没有 $h_o(k_R)/h_o(k_s)$ 因子，右侧各放大薄环有界重叠，得所称质量上盖。

若 $g_R m\gtrsim1$，(4) 已证。否则取 $s_*\in[b,R]$ 使 $g_{s_*}m$ 与一可比；如 $g_b m\le1$ 则直接取 $s_*=b$。可取二幂格并用相邻尺度比较。对 $s_*\le s\le R$ 有
$$
        \log\frac{h_o(k_R)}{h_o(k_s)}
                  \le C g_s[J(k_R)-J(k_s)]\le C .
$$
确实在新增面由同盒两点式 $D_y\log h_o(k_u)\le C g_u h_y(k_u)$，$u\ge s$。在 $s_*$ 以下用 (3) 及 (2) 先求和到 $s_*$，再乘刚得的固定倍，费用至多 $C/g_{s_*}\lesssim m$；若 $s_*=b$ 直接用中心盒的原质量式。在其余尺度用 (3) 的实际环质量相加即得 (4)。

## 任意测试盒

对任一立方 $D$，半宽 $r$、中心 $x$，若 $r\le\gamma\max(b,|x-o|_\infty)$，用 $F(w|_D)$ 的余量直接得
$$
                  D_{w|_D} J(k|_D)\le C |w|_D .
$$
否则 $D\subset Q_R$，可取 $R=C_\gamma r\ge b$，且 $Q_{8R}\subset K D$，$K$ 固定。由正系数及 (4) 得左边至多 $C|w|_{K D}$。按 04 余量 (1) 以 $w$ 为测试窗、$k$ 为底窗，得到 $F(k)\le1-\eta$，$\eta>0$ 固定。若 $k=0$ 结论亦成立。

于是 $w$ 的 $Q_{2b}$ 内和 $Q_b$ 外均有固定余量。于单位 $b$ 用内外分割 (6)，两块的荷和中心磁化上盖分别由首根余量、球质量及空内盒给出，亦见 04 [截断留数 (1) 的证明](../../20261211-scale-information/contact/amplify.md)。两块的第一倒根都低于一固定量。故 $\Delta_W\gtrsim1$，这证得 (1) 的第二项。

本结论只计给定格族的**真最优窗**。它没有把任意近似极值列换成这类表而保留原有根隙，也没有推出这些最优窗之中必能选出一列孤立接触。
