# 固定核、非负补偿与平面容量

取 $J(z)=J(-z)\ge0$，$J(0)=0$，支撑有限，正键位移生成 $\mathbb Z^3$，在坐标置换与独立变号下不变。键强取 $K(z)=\beta_c(J)J(z)$，$m=\max_{J(z)>0}|z|_\infty$ 固定。无限格零场均指自由极限。用 $Q_s(x)=x+[-s,s]^3$ 的格点，省略中心时为原点。记
$$
 G(z)=\langle\sigma_0\sigma_z\rangle,\quad q(s)=G(\lfloor s\rfloor e_1),\quad
 \chi_s=\sum_{Q_s}G,\quad B_s=\sum_{Q_s}G^2,\quad J_s=s^3q(s)^2 .
$$
带下标的 $J_s$ 是泡的壳尺度，不表示核。常数可依赖于固定核。下文对图 $T$ 用 $G_T$，缺点延零，$G_T(f,h)=f^{\mathsf T}G_T h$，单个参数表示二次型。

## 两个起点

沿用[迁移稿 (2) 及临界通量][kac]，对 $s\ge r\ge0$，
$$
 c q(|z|_1)\le G(z)\le Cq(|z|_\infty),\qquad q(s)\le C q(r),\qquad
 \chi_s\ge c s .                                                     \tag{1}
$$
只要弱比较。为便于独立使用，这里给出其电流版本。相对于过格点的坐标或面对角面，同时保留一条边与其反射像的总整数，给每个单位标号，固定自镜边的整数。投影到镜像轨道图。在一条折后路径上交换每条边的一个单位与其镜像位置，路径用总数选定。若路径从 $x$ 所在轨道到第一枚固定点，操作恰改变 $x,\theta x$ 的源，权不变。自镜键只可能是投影自环或两端都固定，均无需使用。

若 $x,y$ 分居两边，取法坐标 $v\cdot z$，$v=e_i$ 或 $e_i\pm e_j$，最大步幅 $d\le2m$。在两端间选连续 $d$ 个整数高度，任一带源实路至少碰其一。对每个高度，触面事件用该面的折图连通上盖，换源到同侧。取不同对称耗尽无妨，原路径可先限在一枚固定盒内。更直接地，对每面只测一份电流中 $x$ 到有限面片的连通，固定源的局部极限由配分比确定，见下段。各镜像位置相差 $O(m)$，用 GKS 的 $G(u+w)\ge G(u)G(w)$ 支付固定距离，所得常数可依赖核。高度不够或奇偶不配时目标本就只差固定距离，或移动目标 $O(m)$。由此可使单个坐标的绝对值变小，或将一个较大坐标与一个较小坐标向中间拉近而保其和，二点至多损失固定倍数。前者用于从 $z$ 去掉两个小坐标及轴向比较，后者用于从 $|z|_1 e_1$ 分出 $z$ 的各坐标。也可直接引[有限程弱 MMS，附录 A][mms]。末式由[临界 Simon 通量][dt]在 $Q_{jm}$ 上求和，因出界键的内端落在互不相交的厚壳，每壳至少贡献 $1/\sum_z\tanh K(z)$。

上述有限路论证若需要无穷耗尽的细节，可改为只测到高度集的首次到达。对固定 $xy$ 源的一份电流，局部生成函数是将有限条键 $K_e$ 替成 $t_e K_e$ 的 $xy$ 配分与原 $xy$ 配分之比，可用原自由自旋对局部指数乘 $\sigma_x\sigma_y$ 的期望之比求出。为避免无限路漏项，先在 $\beta<\beta_c$ 处理，再由自由态单调收敛传到临界。亚临界下源分量到盒外的权至多 $\sum_{|u|_\infty>L}G_\beta(x-u)G_\beta(y-u)$，由加一份独立无源电流及一访式，趋于零。只在 $\beta_c/2\le\beta<\beta_c$ 使用比较，局部位移费用一致。

## 正锥删点

在任意有限零场铁磁图上，对 $f\ge0$ 及任意站集 $F$，
$$
 G_{T-F}(f)\ \ge\ \min_{b\ge0,\ \mathrm{supp}\, b\subset F}G_T(f-b). \tag{2}
$$
此处的方向和非负限制同时重要。证明是 t13h [正障碍的极大化][bar]的二次型版本。让每条键独立在 $[0,K_e]$ 变化，记当前图为 $S$，$V(S)$ 为右端极小值。协方差在紧参数盒上一致正定，极小点唯一连续。写 $a=f-b$，$v=G_Sa$，则 $v\le0$ 于 $F$，且 $b_i v_i=0$。由极值差商夹逼及 [Ding–Song–Sun 推论 1.3][dss]，
$$
 \partial_{K_{ij}} V=2v_i v_j+\kappa_4(\sigma_i,\sigma_j,a\cdot\sigma,a\cdot\sigma)
                    \le 2v_i v_j .
$$
末项为沿实场 $ta$ 的截断二点在零处的二阶导数。最大化 $V(S)-\epsilon\sum_e K_e(S)$。仍有正键的分量上 $v$ 严格同号，若碰 $F$ 则严格为负，与该分量上 $a^{\mathsf T}G_S a=f^{\mathsf T}v\le0$ 和正定性矛盾。孤立的 $F$ 点可取 $b_i=f_i$。余下分量的总贡献由 GKS 至多为 $G_{T-F}(f)$。比较原图再令 $\epsilon\downarrow0$ 得 (2)。

置
$$
 D_F(f)=\sup_{b\ge0,\ \mathrm{supp}\, b\subset F}
                    \{2G(f,b)-G(b)\},\qquad
 \operatorname{cap}(F)=\Big[\min_{\mu\in\mathcal P(F)}G(\mu)\Big]^{-1}.
$$
空集两量均为零，$\mathcal P$ 表概率权。有限图同理换核。由于 $G\ge0$ 逐项成立，
$$
 D_{F_1\cup F_2}(f)\le D_{F_1}(f)+D_{F_2}(f),\qquad
 D_F(f)\le\operatorname{cap}(F)\,\max_{x\in F}|Gf(x)|^2.             \tag{3}
$$
第一式把荷分拆后丢掉交叉代价。若 $F$ 分开非负源 $u,v$，在 (2) 用 $f=u+v$ 并以 GKS 上盖两侧的删图方差，得 $2G(u,v)\le D_F(u+v)$。固定有限集时这些式子可自由耗尽。

## 全尺度易感率

存在 $\gamma>0$ 使 $1\le r\le s$ 时
$$
 \boxed{\quad \chi_r/\chi_s\le C(r/s)^{1+\gamma},\qquad
 G(z)\asymp q(|z|_\infty),\qquad
 q(s)\asymp\chi_s/s^3,\qquad
 c(r/s)^{2-\gamma}\le q(s)/q(r)\le C .\quad}                      \tag{4}
$$
这里尚无反向的严格幂衰减。以下求和只取二幂。由 (1)，$s^3q(s)\lesssim\chi_s$，且 $\chi_{2s}\lesssim\chi_s$，小半径调常数。记
$$
 a_s=\chi_s/s,\qquad S_s=\sum_{u\le s}a_u,\qquad D_s=S_s/a_s .
$$
取 $s\gg m$，令厚壳 $F=Q_{s+m}\setminus Q_s$。有
$$
                 \operatorname{cap}(F)\le C s^2/S_s .              \tag{5}
$$
事实上对单调包 $p_j=\sup_{t\ge16\cdot2^j}q(t)$，$j=0,\ldots,n$，$s=2^n$，有
$$
 G(x-y)\ge c\left[p_n+\sum_{j<n}(p_j-p_{j+1})
                       \mathbf1_{\{|x-y|_1\le2^j\}}\right]\quad(x,y\in F)
$$
这是 (1) 的直接结果，常数 16 使最外项也适用于全壳。每个尺度将 $F$ 分成 $O_m((s/2^j)^2)$ 个 $\ell^1$ 直径至多 $2^j$ 的块，两个独立同分布点同块的概率至少 $c_m (2^j/s)^2$。求和并分部得能量下界 $c_m s^{-2}\sum_{j\le n}4^j p_j$。另一方面按 (1) 分壳及交换求和，
$$
 S_s\lesssim\sum_{u\le s}u^2 q(u)\lesssim\sum_{j\le n}4^j p_j .
$$
最后一步只把指标向前移四格，有限小项用 $q(16)>0$ 吸收。这证明 (5)。

在厚壳上分开 $\delta_0,\delta_{4s e_1}$，由 (3)、(5) 得
$$
 q(4s)\lesssim s^2 q(s)^2/S_s\lesssim s^{-3}\chi_s/D_s .
$$
故 $(\chi_{8s}-\chi_{4s})/\chi_{4s}\lesssim 1/D_s$。由 $D_{4s}\le4D_s+3$，若 $D_{4s}$ 超过固定大常数，将有 $\chi_{8s}\le(3/2)\chi_{4s}$，继而 $D_{8s}\ge(4/3)D_{4s}$。迭代违反 (1) 的线性下界。故 $D_s$ 有界，$S_{s/2}\le(1-c)S_s$，迭代得 (4) 第一式。取固定大 $L$ 使 $\chi_{Ls}\ge2\chi_s$，以 (1) 对外壳求和得 $\chi_s\lesssim s^3 q(s)$。固定倍率的比较及其余各式随之成立。

[bar]: ../20261211-tangent-uniqueness/paper/barrier.tex
[kac]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/discussion/kac-result-transfer.zh.md
[mms]: https://www.ihes.fr/~duminil/publi/2018universality_pfaffian.pdf#page=48
[dt]: https://arxiv.org/abs/1502.03050
[dss]: https://arxiv.org/abs/2107.09243
