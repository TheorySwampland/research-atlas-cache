# 四只等大片，比较平行配对和交叉配对

ising-max-10，Lacia。题定三维最近邻、单位耦合、精确临界零场无限自由态，一张第一轴键镜的两色实键。采用[额外簇 (1)](extra.md)（b9e4b66b）、[一色壁臂](wall.md)（449dc01e）、[整盒和成对估计 (3)、(7)](shape.md)（67582174）、[共同强度 (1)、(6)](palm.md)（4eba84fe）、[矩形 (1)–(3)](rectangle.md)（c66b89ee）、[站镜 (1)–(2)](station.md)（d1167cc0）、[基本方格 (1)–(3)](face.md)（c8bc4c21）及 t16v [有号磁首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)、t16w [键镜 (1)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob 9ab10a0a、f3f54705）和各自候选前提。本页也把一致色站换为片，不需要[固定一致站](hit.md)的分歧色停时。代价是每片宽度比对内间隔小。

## 未条件的真实路径

第一层以 $i=e_1$ 为心。两片 $Q_+,Q_-$ 分别以 $i\pm r e_2$ 为心，半径 $s$，取最大范数。另两片是它们平移 $z$ 所得，$z=R e_3$ 或 $R(e_2+e_3)$。只数以下两个事件。

* $A_\parallel$ 有两条颜色相异的实路，一条把 $Q_+$ 接到它的平移，另一条把 $Q_-$ 接到它的平移。
* $A_\times$ 同样两条颜色相异的实路，改将 $Q_+$ 接到 $Q_-+z$，$Q_-$ 接到 $Q_++z$。

每个事件中都**不指定哪边是哪种颜色**，每个成功图只计一次，不数端点、路径、簇或配色数。允许路离开壁面。记
$$
  D(z)=\Pr(A_\parallel)-\Pr(A_\times),\qquad
  a=\frac{s q_r}{r q_s},\quad b_j=p_j/j,\quad
  S_j=b_j/k_j,\quad d=S_r/S_R,\quad W=a k_R/k_r .
$$
取 $s/r\to0,\ r/R\to0$，并要求
$$
                      g_r/g_s=o(d^2).
$$
例如可一直取 $s=\lfloor R^{1/2}\rfloor,\ r=\lfloor R^{9/10}\rfloor$。确实 $g_r/g_s\lesssim(s/r)^\alpha,\ \alpha>1/2$，而 $d\gtrsim(r/R)^{1-\epsilon}$。亦可取 $s=1$。则
$$
 \boxed{\quad
     D(R e_3)\asymp W^2,\qquad
       \text{完整 C}\quad\Longleftrightarrow\quad
         \liminf_R\frac{D(R(e_2+e_3))}{D(R e_3)}\ge0 .
       \quad}                                                       \tag{1}
$$
两种事件概率本身均为 $\asymp (a b_R/b_r)^2$。在任一实现同一磁切线 $X$ 的列上，(1) 的比趋于 $(t_X(\sqrt2)-v_X(\sqrt2))/(2t_X(1))$。

## 每片先挑一站

设 $d_S(l)=g_l,\ d_T(l)=g_l/l$，$\alpha_D=d_D(r)/d_D(s)$，故 $\alpha_S\alpha_T=a$。固定充分小 $\delta>0$，取 $u=\lfloor\delta r\rfloor$。先在每片上按每种颜色 $D$，若有站能沿本色实路在半径 $u$ 闭半盒内到外壁，则在全部这样的站中等概率取一个。置 $G_{D,\pm}$ 为所取站的 $D$ 磁符号（失败取零）给定原自旋后的均值。各片独立选站。由壁臂上盖，
$$
        E|G_{D,\pm}|\le C d_D(u)/d_D(s).
$$
将 $G_{D,\pm}$ 预测到片心半径 $c r$ 的面，$c$ 固定充分小，$\delta\ll c$。以 $\Pi$ 表此操作，$j_\pm=i\pm r e_2$。两种磁首项给
$$
      |c_D|\le C/d_D(s),\qquad
      \|\Pi(G_{D,\pm}-c_D D_{j_\pm})\|_\infty
                                     \le C\delta^\gamma\alpha_D .   \tag{2}
$$
这里常数不依赖 $\delta$，在 $s\ll u$ 后使用。$T$ 端用键镜 (1)，注意 $V_0=2T$。$S$ 端用有号磁首项，标准单站可与其镜像平均，因为局部读数关于第一镜偶。整格单站及其镜像有同一磁荷，由有号磁首项的余幂或二点一格差即知。两个方向选站等变，故 $c_D$ 不随片号变化。

令 $F_+=G_{S,+}G_{T,-}$，$F_-$ 交换片号。由共同强度 (1)，$L_{\rm b}(F_+)$ 是在 $\mathcal I$ 中所取两站各属本色无限簇的积分。则
$$
              L_{\rm b}(F_+)\asymp a/b_r,\qquad
              |\ell_{12}(F_+-F_-)|\asymp a/k_r .                   \tag{3}
$$
第一式的下盖从不挑站的版本开始。以 $N_S,N_T$ 记两片内分别属于所需无限簇的站数，$m_D=s^2d_D(s)$。按共同强度 (6) 与整盒稿 (7)，
$$
   \int N_S N_T\,d\mathcal I\asymp (a/b_r)m_Sm_T,\qquad
   \int N_S^2 N_T^2\,d\mathcal I\lesssim(a/b_r)m_S^2m_T^2 .
$$
后一式对每对首站，另两站的费用分别求和 $\sum_{|x|\le 2s}d_D(1\vee|x|)\lesssim m_D$。故两个无限簇各碰所指定片的质量至少 $c' a/b_r$。上盖用整盒稿 (3)，两片各要出到 $c r$，两盒可分离。

凡碰片而选错站，必有一片在 $[3s,u]$ 有至少两枚本色贯穿。不然所有候选站在该半盒内互相接通。用整盒稿 (3) 和额外簇 (1)，将本色从 $3s$ 到 $u$ 的费用乘以 $C g_u/g_s$ 或 $C (s/u)^{1+\kappa}$。另一片仍需到 $c r$。故错误质量至多 $C_\delta(a/b_r)g_r/g_s$，这里用 $g_r/g_s\gtrsim(s/r)^\beta,\ \beta<3/4$。得第一式，比较常数可取与小固定 $\delta$ 无关，只需再把 $s/r$ 取足够小。

对所取两项在分离的小面上用 (2)，乘积误差的上确界为 $C\delta^\gamma a$。应用热偶极和剪切上盖分别付 $C/b_r$ 和 $C/k_r$，等价替换不改远处配对。于是
$$
 \left(L_{\rm b}(F_+),\ \ell_{12}(F_+)/S_r\right)
     =c_S c_T\left(L_{\rm b}(S_{j_+}T_{j_-}),\
                    \ell_{12}(S_{j_+}T_{j_-})/S_r\right)
                      +O(\delta^\gamma a/b_r).
$$
按矩形稿 (3)，右端主项的第二坐标与第一坐标同阶且比值为正。先取 $\delta$ 足够小，即得 (3) 第二式，因第二轴反射令 $\ell_{12}(F_-)=-\ell_{12}(F_+)$。

## 两端省掉选站及重数

给近、远两端各指定一种配色，取 $a_0,b_0\in\{+,-\}$ 表各自一致色所在的片号。记 $P_{a_0 b_0}$ 为两种指定颜色各在指定片间连通的概率。给簇赋号即得
$$
       0\le P_{a_0 b_0}-E[F_{a_0}\tau_z F_{b_0}]
                    \le C_\delta (a b_R/b_r)^2 (g_r/g_s).           \tag{4}
$$
确实所取站若分别同色相通，原事件已成。反过来若原事件成立而漏掉某色连通，这一色有一端在 $[3s,u]$ 至少两枚贯穿。该端从两片各到 $u$ 按上述同一估计多付 $C_\delta g_r/g_s$。两端各自还需两色穿越 $[K r,c'R]$，代价各为 $C b_R/b_r$，全部必要区域分离，取固定充分大 $K$、小 $c'$。由原格相对混合得 (4)。

同一种配对若两份配色同时可行，则每个片都需两色出到 $u$。在近端一片保留这个更强条件，换掉原单色上盖。由环带稿 [双色 (1)](ring.md)（821e1820），额外比率至多
$$
         C_\delta\frac{b_r/b_s}{\min(\alpha_S,\alpha_T)}
             = C_\delta\frac{p_r/p_s}{g_r/g_s}
             \le C'_\delta g_r/g_s .
$$
最后用热上盖 $p_r/p_s\lesssim(s/r)^\eta(g_r/g_s)^2$。故去掉配色重数与 (4) 误差同阶。单项由 (3) 与键镜首项给 $P_{a_0 b_0}\asymp(a b_R/b_r)^2$，用站镜稿 (2) 的 $H_*(z)$ 下盖。

四项有号求和，选站版恰为 $E[(F_+-F_-)\tau_z(F_+-F_-)]$。两端均整体偶、第一镜奇、第二站镜奇，传到半径 $c' R$。先在片心小面用 (2) 后每端二次范数至多 $C a$，故按站镜稿 (1)，
$$
       D(z)=\ell_{12}(F_+-F_-)^2 L_*(z)
            +O_\delta\!\left(W^2\left[(r/R)^\gamma+
                                 (g_r/g_s)d^{-2}\right]\right).     \tag{5}
$$
这就给 (1) 与所述逐列极限。对照 Comparator C，若真取得对角符号则按[一格稿末节](unit.md#解限)恢复所有正实格距、同一份正的高斯窗实际标准差倒数归一、非零弱律及向这同一律的所有实 Schwartz 混合矩。另任一确定正归一、任一非零弱子列极限，无需另加矩前提，也只能是该律乘正常数。未假设纯幂。尚未证明方向配对的比较。
