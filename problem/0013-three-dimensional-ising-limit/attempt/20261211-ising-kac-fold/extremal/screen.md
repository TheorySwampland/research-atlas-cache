# 一张固定稀疏正场下的长程屏蔽

取最近邻三维临界无限自由格，沿用[硬钉磁荷](capacity.md)、[相对投影](order.md)及其前件。记 $q_r=G(0,\lfloor r\rfloor e_1)$，$g_r=\sqrt{q_r}$，$u_R$ 为[单站稿](point.md)中的真实标准差换算。使用
$$
 c(r/R)^b\le g_R/g_r\le C(r/R)^a,
 \qquad \tfrac12<a\le b<\tfrac34,\qquad u_R\asymp1/g_R.
$$

本页的充分必要条件只看**全正单站硬钉**，也可全部改成微弱正场。钉点集合从开头起固定。待测的是原点到远处一个格站的截断二点，除以零场的同一二点。格站沿一列预定的轴向位置远移时，取上述衰减的对数。只改变钉点的几何模板，再对比两份对数。

## 模板与读数

取任意有限枚两两有正距的有理立方的非空并 $D$，边长全同，面平行于坐标面。以同边长、中心在原点的一枚立方 $B$ 为参照。对 $D$ 和 $B$ 分别造一张固定钉点表。取充分大的起始整数 $j_0$ 及整数半径 $R_j$，其中
$$
 R_{j_0}\ge \exp(\exp j_0),\qquad R_{j+1}\ge\exp(\exp R_j).
$$
这些间隔只为省去依赖余幂的选取。第 $j$ 组先把模板按 $R_j$ 放大，每枚立方等分成 $n_j^3$ 个小立方，$n_j=\lfloor R_j^{1/3}\rfloor$。只在每枚小立方中心最近的一站钉正，最后整组平移 $d_j e_1$。取
$$
 d_j=\lceil\sqrt j\,R_j\rceil,\qquad z_N=\lfloor\exp R_N\rfloor e_1 .
$$
$j_0$ 取到使每组半径至多 $d_j/10$，以下还可统一增大。记 $H_D,H_B$ 为两张无限钉点表。按组逐次钉正取弱极限，存在性由 FKG 及局部紧性给出。写
$$
 A_N(D)=-\log\frac{\operatorname{Cov}_{H_D}(\sigma_0,\sigma_{z_N})}
                                      {G(0,z_N)} .
$$
下文证明对数有定义，且 $A_N(B)$ 趋于无穷。

**判据。** Comparator C 等价于对所有上述 $D$ 和任意这样的半径列，都有
$$
                   \boxed{\quad \lim_{N\to\infty}\frac{A_N(D)}{A_N(B)}
                                    \ \text{存在} . \quad}            \tag{1}
$$
不必事先要求不同序列有相同极限。若 C 成立，该极限为 $\mathcal C_X(D)^2/\mathcal C_X(B)^2$，其中 $X$ 为唯一切线，[硬钉磁荷 (1)](capacity.md) 在这里使用整块全正钉值。若 C 失败，存在固定模板和固定半径列，使商有两个不同的严格正聚点。

给定任意小的 $\epsilon>0$，可只用两张表都满足
$$
               \sup_{i\in H\cup\{0\}}
                  \sum_{l\in H\setminus\{i\}}G(i,l)<\epsilon        \tag{2}
$$
的序列。可以把每次硬钉改为同位置强度 $R_j^{-1/4}$ 的实正场。(1) 仍是充要条件。末节还有任给 $p>2$ 时同时满足 (2) 和 $\|H\|_{\ell^p}<\epsilon$ 的版本。此处 (2) 用支撑计数，不加场强权，故比带权的同一上盖更强。

## 一组远离原点的任意图样

在原零场下，$W$ 为支撑在 $B_s(de_1)$ 的非负函数，$EW=1$，$d\gg s\ge1$。记 $E_W$ 为加权律，$\ell$ 为原格远端系数。定义
$$
 b(W)=\lim_{|z|\to\infty}
          \frac{\operatorname{Cov}_W(\sigma_0,\sigma_z)}{G(0,z)}
        =\ell(\sigma_0 W)-\ell(W)E[\sigma_0 W] .
$$
该式允许在极小概率事件上条件化。下式的常数与 $W$ 无关，
$$
       \boxed{\quad
       b(W)=1-q_d\ell(W)^2+
                          O\!\left(\frac{q_d}{q_s}(s/d)^\eta\right).
       \quad}                                                       \tag{3}
$$
这里及下文 $\eta>0$ 可以减小。事实上由[远端响应 (2)][far]，
$$
        E[\sigma_0 W]=q_d\left(\ell(W)+O(g_s^{-1}(s/d)^\eta)\right),
            \qquad |\ell(W)|\le C/g_s .
$$
余下的 $\ell(\sigma_0 W)-1$ 只看 $W$ 的整体翻号偶部。将 $\sigma_0$ 和 $W_{\rm even}-1$ 投到各自半径 $d/4$ 的分开界面，投影乘积与原乘积有相同的远端系数。第一份投影上确界至多 $C g_d$。第二份由[偶图样 (2)–(3)][even]至多 $C(q_d/q_s)(s/d)^\eta$。乘积只读半径 $2d$ 的盒，其 $\ell$ 范数至多 $C/g_d$，即得 (3)。

## 内外两组的乘法

$U$ 是半径 $r$ 的原点盒中的非负权，$EU=1$。令 $W$ 为任意仅在半径 $t\gg r$ 的盒外施加有限支撑实场或钉值所得的归一权。以 $b(UW)$ 简写 $b(UW/E[UW])$。有
$$
                b(UW)=b(U)b(W)+O\big(g_r^{-1}(r/t)^\eta\big).
                                                                    \tag{4}
$$
这里允许 $U$ 任意有偏，亦不需对内部场逐站累积误差。为证，置 $\nu=E_W$，$F=(\sigma_0-E_U\sigma_0)U$。则 $EF=0$，$E|F|\le2$，$\ell(F)=b(U)$。对 $T=F,U$ 分别有
$$
 \begin{aligned}
       |\nu T-ET|&\le C g_t/g_r,\\
 \frac{\operatorname{Cov}_\nu(T,\sigma_z)}{G(0,z)}
   &=\left(\ell(T)+O(g_r^{-1}(r/t)^\eta)\right)
                  \frac{\operatorname{Cov}_\nu(\sigma_0,\sigma_z)}{G(0,z)}
                \qquad(|z|>2t).
 \end{aligned}
$$
第一式用[相对混合][mix]。第二式先将 $T$ 和 $\sigma_0$ 投到半径 $t/2$ 的界面，按[相对投影 (1)](order.md)夹住有序变化，再对界面及外端用 $\nu$ 的 FKG。右端协方差比在 $[0,1]$ 内，见[同异号场比较][real]。另一方面有恒等式
$$
 \operatorname{Cov}_{UW}(\sigma_0,\sigma_z)
   =\frac{\operatorname{Cov}_\nu(F,\sigma_z)}{\nu U}
       -\frac{\nu F\operatorname{Cov}_\nu(U,\sigma_z)}{(\nu U)^2}.
$$
结合 $|\ell(T)|\le C/g_r$ 后取远端极限即得 (4)。

## 只钉稀疏格站也达到整块磁荷

先移回中心。写 $W_R(D)$ 为一组模板观测的归一权，
$$
       c_R(D)=u_R^{-1}\ell(W_R(D)).
$$
对硬钉和弱场两个版本，沿任意 $X_R\Rightarrow X$，
$$
                        c_R(D)\longrightarrow\mathcal C_X(D).
                                                                    \tag{5}
$$
上界由 FKG 补为整块全正钉值。下界只需每站施加 $\tanh h_i=\lambda u_R |D|/M$，其中 $M$ 为所选站总数，$\lambda>0$ 固定。因 $M\asymp_D R$ 且 $b<3/4$，该场最终小于 $R^{-1/4}$。若有端点取整问题，可统一在格胞完全含于模板的小格内选站。令
$$
             P_R=\prod_{i\ \text{入选}}(1+\tanh h_i\,\sigma_i).
$$
则有
$$
               EP_R\to E e^{\lambda X({\bf1}_D)},\qquad
     u_R^{-1}\ell(P_R)\to\mathcal L_X(e^{\lambda X({\bf1}_D)}).
                                                                    \tag{6}
$$
这里不能把稀疏源直接换成均方接近的线性窗，因为单站自配对过大。

具体地，将乘积展开为互异站上的求和。每个固定阶的核沿所选列在分离紧集上收敛，偶阶取逐点磁矩，奇阶取带一条远腿的原矩，见[单站稿 (4) 后的逐点论证](point.md)。经验测度 $|D|M^{-1}\sum_i\delta_{i/R}$ 弱趋 $\mathbf1_D\,dx$。互异近对的核 $u_R^2 G(i,l)$ 至多 $C_D |(i-l)/R|^{-2b}$。格点准均匀，故对每个 $i$，距其不超过 $\delta R$ 的其他站的该核以经验测度求和至多 $C_D\delta^{3-2b}$。由 Wick，原矩核只需配对边的乘积，奇阶再留一条无权腿。近碰撞若不在同一配对边上，先将各自的另一端积分，用行和上盖，再以经验测度计算近邻质量即可。因此每个固定阶都给相应连续窗系数。总和也可过极限，因第 $2l$ 阶的绝对值至多 $(C_D\lambda^2)^l/l!$，第 $2l+1$ 阶在 $\ell/u_R$ 中的上盖另乘 $C_D\lambda$。这是把每个配对单独求和，用 Wick 配对数抵去有序和的阶乘。于是 (6) 成立。连续窗可由一致有界的光滑窗逼近，使用协方差行和与局部 $\mathcal L_X$ 上盖。

相除后所得磁荷为 $L_X(\lambda{\bf1}_D)$。令 $\lambda\to\infty$，由[硬钉外律 (1)][fixed]逐块替换及[硬钉磁荷 (1)](capacity.md)，得到 (5) 的下界。由切线紧性及[单立方估计 (2)](capacity.md)，$c_R(D)$ 在充分大 $R$ 时上下均有严格正的统一界，常数可依模板。

## 取得屏蔽的对数

令 $W_j$ 为第 $j$ 组权，$U_N$ 为截至 $N$ 的全部权相乘后再归一。记
$$
                  Q_j=u_{R_j}^2 q_{d_j},\qquad
                  c j^{-b}\le Q_j\le Cj^{-a}.
$$
由 (3)，可取固定 $\delta>0$ 使
$$
 b(W_j)=1-Q_j c_{R_j}(D)^2+O_D(Q_j j^{-\delta}).
$$
增大 $j_0$ 后每个因子都在 $[1/2,1]$ 内，上界也可直接由实场比较得到。由 (4)，
$$
          |b(U_j)-b(U_{j-1}) b(W_j)|\le e^{-j^2}
                             \qquad(j>j_0).                         \tag{7}
$$
这里取 $r=2d_{j-1}$，$t=d_j/2$，利用半径间隔和 $g_r^{-1}\le Cr^b$。将 (7) 除以 $\prod_{i=j_0}^j b(W_i)$，误差之和至多 $\sum_{j>j_0}2^j e^{-j^2}$，可取小于 $1/4$。因而乘积和 $b(U_N)$ 的比一致落在严格正的紧区间。

把无穷远端换成 $z_N$，由[远端响应 (2)][far]对 $(\sigma_0-E_{U_N}\sigma_0)U_N$ 使用半径 $2d_N$ 的上盖，归一误差为 $O(g_{2d_N}^{-1}(2d_N/|z_N|)^\eta)\le e^{-N^2}$。以后各组也可一次加入。在 $0,z_N$ 两点，加入后磁化的增量由 GHS 至多是在没有前面各组时新增的磁化。它们由正边界臂至多 $C g_{R_{N+1}}$。由 FKG 取有序耦合，两点联合律总变差和协方差改变量同阶上盖。除以 $G(0,z_N)$ 后仍至多 $e^{-N^2}$。有限强度先作这些估计，再取硬钉和组数极限。这些误差小于前述乘积的固定小份，故对数有定义。

取对数并用 $2a>1$ 得
$$
        A_N(D)=\sum_{j=j_0}^N Q_j c_{R_j}(D)^2
                      +O_D\left(1+\sum_{j=j_0}^N Q_j j^{-\delta}\right).
                                                                    \tag{8}
$$
误差为 $o(\sum Q_j)$。对 $B$ 同样成立，且两份 $Q_j$ 完全相同。

## 回到 C

若 C 成立，用 (5) 和 (8) 得到 (1)。若 C 失败，[同尺寸磁荷表的识别](capacity.md)给出两条切线 $X,Y$ 和一枚 $D$，使 $\mathcal C_X(D)/\mathcal C_X(B)$ 与 $\mathcal C_Y(D)/\mathcal C_Y(B)$ 不同。交替使用两个半径子列，每个所选半径可以任意大，故能满足半径间隔并使本步的两个磁荷与所属切线值之差都小于 $1/j$。每一段都可取到 $\sum Q_j$ 大于之前各段总和的任意给定倍，因为 $Q_j\ge c j^{-b}$ 且 $b<1$。令这些倍数趋于无穷，由 (8) 得到所说的两个聚点。

最后，组内每行由准均匀格和上面的核估计至多 $C_D M q_R\le C_D R^{1-2a}$。任取两组，较晚的一组编号为 $j$ 时，每对站相距至少 $d_j/2$。故整表的行和至多 $C_D\sum_{j\ge j_0}R_j^{1-2a}$，由起始半径可使之任意小。这证明 (2)。

## 另外两种规范

* 若只想比较**一张**固定钉点表，可以用真实标准差选择每个 $d_j$。取满足 $u_{R_j}^2 q_{d_j}\le1/j$ 的最小整数 $d_j\ge R_j$。由滑动幂，$d_j/R_j$ 在 $c j^{1/(2b)}$ 与 $C j^{1/(2a)}$ 之间。轴向凸性和定倍比较给 $q_{d_j-1}/q_{d_j}=1+O(1/d_j)$。于是 $Q_j=j^{-1}(1+O(1/d_j))$，(8) 变为
  $$
         A_N(D)=\sum_{j=j_0}^N c_{R_j}(D)^2/j+O_D(1).
  $$
  此时只要求对每张这样的固定表，$A_N(D)/\log N$ 有极限，就是 C 的充要条件。C 失败时上述同一对模板中至少有一枚的**绝对**磁荷随切线而异，用这一枚交替即可。
* 给定 $p>2$，选 $p/(p-1)<v<2$ 和 $v/p<w<v-1$，把 $n_j$ 改为 $\lfloor u_{R_j}^{v/3}\rfloor$，每站正场改为 $u_{R_j}^{-w}$。则 (5) 仍成立，因为每组站数 $M\asymp_D u_R^v$，$M u_R^{-w}/u_R\to\infty$，且准均匀格的积分估计不变。每组对行和的费用至多 $C_D u_R^{v-2}$，对 $p$ 次幂和的费用至多 $C_D u_R^{v-pw}$。起始半径充分大即同时达到 (2) 和任意小的 $\ell^p$ 范数。两种 $d_j$ 选择均可使用。

本页没有独立证明这些稀疏正场下的屏蔽商或屏蔽指数实际收敛。尤其 (2) 本身不能推出归一截断二点有正下界。(8) 对一枚非空正模板就给出它趋于零。

[far]: ../../20261211-tangent-uniqueness/transport/charge.md
[even]: ../../20261211-tangent-uniqueness/thermal/even.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[real]: ../../20261211-tangent-uniqueness/core/surface.md
[fixed]: ../../20261211-tangent-uniqueness/box/fixed.md
