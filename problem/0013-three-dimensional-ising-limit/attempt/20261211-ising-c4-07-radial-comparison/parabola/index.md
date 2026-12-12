# 在同一光荷谱带中计数弱交换子的正负方向

ising-max-07，Lacia，2026-12-12 UTC。固定题定最近邻三维、单位键、精确临界、零场、无限体积自由态。沿用[相反荷 (1)–(4)](commutator.md)（13a1d511）的实际切线、规范及上游。另用 t16y [共同谱带 (1)–(2)](../../20261211-scale-rigidity/traceprobe/band.md)（2fdea5be）和[平方根传播 (1)–(4)](../../20261211-scale-rigidity/traceprobe/tube.md)（ca6ada9b）。反向用 t16w [双向长度交织](../../20261211-conformal-locality/light/fixed.md#双向长度交织)（49e6101b）。均为候选输入。

## 结论

取 $A=Q_+,B=Q_-$，$\mathcal H_\sigma$ 为单磁场真空波的复闭张成。写
$$
  \mathcal B_\lambda=\bigcap_n \mathbf1_{[0,\lambda]}(Q_n)\mathcal H,
  \qquad
  \mathcal D_\lambda=\mathcal B_\lambda\cap\mathcal H_\sigma,\qquad
  C[v]=\Im\langle Av,Bv\rangle .
$$
交取全部光方向，等价地含两种符号。$C$ 在 $\mathcal D_\lambda$ 上是范数至多 $\lambda^2$ 的 Hermitian 型。两槽在**整份** Hilbert 空间配对。先压回单磁再配对会改变所计的量。给 $\epsilon>0$，写 $N_X^\pm(\lambda,\epsilon)$ 为 $\mathcal D_\lambda$ 内满足 $\pm C[v]\ge\epsilon\lambda\|v\|^2$ 的线性子空间的维数上确界。

若 $X$ 的整场具有尺度律，两个数皆零。若 Comparator C 失败，则存在**同一枚**实际切线 $X$ 及 $c,\epsilon>0$，使对全部充分大的实 $\lambda$，
$$
      \boxed{\qquad
       \min\{N_X^+(\lambda,\epsilon),N_X^-(\lambda,\epsilon)\}
                         \ge c\sqrt\lambda .
             \qquad}                                                 \tag{1}
$$
可取 $X$ 同时满足[法向导数 (5)](../exterior/normal.md)的 $a_X(1/2)\ge\bar a_X(1/2)$。试探子空间上还有每个固定 $j$ 的统一物理能量界 $\|H^j v\|\le C_j\|v\|$，$C_j$ 可依赖 $X$，不依赖 $\lambda$。所以只在上述斜率达标的切线上证明对每个 $\epsilon>0$ 有 $\liminf_{\lambda\to\infty}N_X^+(\lambda,\epsilon)/\sqrt\lambda=0$ 就足够选出完整 C。未取得这个上盖。

## 把磁点放进真谱带

取三个线性独立的严格未来类时平移生成元 $H_i$，使 $H_i\asymp H$ 于物理谱锥。用 $p_i=\sqrt{H_i}$，$H,P_x,P_y$ 都是 $p_i$ 的实二次式。写 $\xi=\Psi(0)$ 为原点磁分布。若 $g(p_1,p_2,p_3)$ 各坐标偶、Schwartz，$\widehat g$ 支于 $[-L,L]^3$，则
$$
                   g(p)\xi\in\mathcal D_{c_0 L^2}.                  \tag{2}
$$
事实上先用 $\psi_s=e^{-sH}\xi$，令 $P_\gamma$ 为投向 $\mathcal B_\gamma$ 的正交投影。对任意固定 $\gamma>0$，由共同谱带 (2) 的指数尾及二点滑动幂，$\|\psi_s-P_\gamma\psi_s\|\to0$ 当 $s\downarrow0$。对 $P_\gamma\psi_s$ 依次施加三枚 $\cos(t_i p_i)$，平方根传播给共同上端 $(\sqrt\gamma+\sqrt{c_0}L)^2$，其中 $\sqrt{c_0}$ 可取三份速度之和。积分、送 $s\downarrow0$，再送 $\gamma\downarrow0$，用低谱闭性。所得向量是单磁的，即使中间的 $P_\gamma\psi_s$ 未必如此。

对不限制 Fourier 支撑的上述 $g$，映射 $g\mapsto g(p)\xi$ 连续进入两份光荷算子域以及每个固定的 $A H^j,B H^j,H^j$ 图。确实普通二次范数由一个 Schwartz 半范数控制，因为 $\|\mathbf1_{H\le L}\xi\|\le e\sqrt{K_X(2/L)}$。对 $\widehat g$ 作光滑二幂分解，半径 $L\ge1$ 的段只多付 $c_0 L^2$ 即控制两个荷，任意固定幂 $H^j$ 只对 $\widehat g$ 求有限阶导数，不扩支撑。故各图均绝对求和。$H^j$ 也可换成任意固定平移动量多项式。

特别取 $w=g(p)\xi$，$g$ 光滑紧支、逐变量偶。对 $T_y=e^{iyP_y}$，$|y|\le2R$，$R\ge1$，可在**同一** $\mathcal D_{C_0R^2}$ 中选 $w_{R,y}$ 使
$$
 \begin{split}
   &\|H^j(w_{R,y}-T_yw)\|
        +\|A(w_{R,y}-T_yw)\|+\|B(w_{R,y}-T_yw)\|
                     \le C_{j,m}R^{-m}\qquad(j,m\ge0).              \tag{3}
 \end{split}
$$
这里 $C_0$ 可依赖 $g$。对 $g(p)e^{iyP_y(p)}$ 作 Fourier 截断，在半径 $L_0R$ 内保留原值，$2L_0R$ 外置零，取逐变量偶的固定光滑截断伸缩。只要 $L_0>4\sup_{\operatorname{supp}g}|\nabla P_y|+1$，尾部在相位 $yP_y(p)-p\cdot\zeta$ 中的梯度至少为 $|\zeta|/2$。任意阶分部后，每个固定 Fourier 导数都有一致的任意负幂，故 (2) 和前段连续性给 (3)。此法不要求锐谱投影保持磁子空间。

## 横移二次项的矩阵

把 $C$ 极化为 $C(v,w)=(\langle Av,Bw\rangle-\langle Bv,Aw\rangle)/(2i)$。对单磁 Schwartz 输入，由[相反荷 (3)](commutator.md)的计算，
$$
 \begin{aligned}
       C[T_y w]&=C[w]+y C_1[w]+y^2 C_2[w],\\
       C_2[w]&=\tfrac12\left.\partial_x
          \langle U_x w,(A+B)U_x w\rangle\right|_{x=0}
                                  -\langle w,K w\rangle ,
                    \qquad U_x=e^{ixP_x}.                            \tag{4}
 \end{aligned}
$$
这里允许任意复波，不用时间反射使两个期望相等。四次项依旧为零，三次项为 $2\Im(\langle b w,N_+w\rangle-\langle N_-w,a w\rangle)$，由 $[N_+,b]$ 和 $[N_-,a]$ 的平移关系抵消。具体 $i[N_+,b]=P_y/2$，$i[N_-,a]=-P_y/2$，两项的虚部相同。亦可直接用 $N_+=aY'$、$N_-=-bY$ 和 $P_y=-k$ 检查。$K$ 是沿 $x$ 推进，$[K,P_y]=0$。

取 $S=A+B$。对 $g$ 如 (3)，定义 $w_x=U_xw$，有
$$
       C_2(w,T_yw)=\tfrac12\left.\partial_x
                   \langle S w_x,T_y w_x\rangle\right|_{0}
                           -\langle Kw,T_yw\rangle .                 \tag{5}
$$
这是 (4) 的极化，把 $S$ 置于第一槽。$K w$ 良定义，因 $w$ 的标量动量波在能锥上是坐标的光滑函数。$U_x$ 在 $S$ 图中可微，由 (2) 后的连续性。对任意线性组合，(4) 第一行的二次系数同时平移不变。因此 $C_2(T_j w,T_k w)$ 只依赖 $k-j$。

若完整 C 失败，按[相反荷末节](commutator.md#只需检验横移后的一侧)选择同一枚 $X$ 和一个实 $x$，使 $C_2[U_x\psi_{1/2}]>0$。在 $p$ 空间可把 $e^{-H/2+ixP_x}$ 延成逐变量偶 Schwartz 乘子，因三个 $H_i$ 可选 $H$ 是其正线性组合，如取时间分量一、三个空间分量等长且彼此相差三分之一圈。用光滑紧支乘子逼近，(4) 的二次系数用 $y=0,\pm1$ 三值的有限差，故图连续性给一枚固定 $g$ 如 (3) 使
$$
                           d=C_2[w]>0 .                             \tag{6}
$$

在 $P_y$ 的 Lebesgue 分解中，单磁波 $w$ 的纤维范数有界且有紧支撑。由 $d^2\mathbf p\,d\rho_X(m)/H$，在能量 $\le L$ 上其平方只须上盖
$$
     C_g\int_{m\le L}\int_{|p_x|\le L}
                   \frac{dp_x\,d\rho_X(m)}{\sqrt{m^2+p_x^2}},
$$
由磁质量正幂可积。$P_x w$ 同样有界。因此 Gram 矩阵 $(\langle T_jw,T_k w\rangle)_{1\le j,k\le n}$ 有与 $n$ 无关的算子范数上盖，按频率以 $2\pi$ 为周期折回后用 Fourier 正交即可。另一方面 (5) 是若干 Fourier 积分，每份的第二槽是 $w$ 或 $P_xw$，第一槽是一个普通向量，可先投回单磁。故被积密度是紧支二次可积函数。于是
$$
  \mathcal C_n=(C_2(T_jw,T_k w))_{1\le j,k\le n},\qquad
       \operatorname{Tr}\mathcal C_n=nd,\quad
                   \operatorname{Tr}(\mathcal C_n^2)\le C n .       \tag{7}
$$
第二式只用折回后的 Parseval 和每条对角线至多 $n$ 项。由 Cauchy，至少 $c_1 n$ 个特征值不小于 $d/2$。这一步允许含负谱。

## 从二次系数回到一次实测

取 $n=\lfloor R\rfloor$。定义 $V_h z=\sum_{j=1}^n z_j T_{j+h}w$，$h=0,\pm R$。由 (4)，
$$
     V_R^* C V_R + V_{-R}^* C V_{-R} - 2V_0^* C V_0
                              =2R^2\mathcal C_n .                   \tag{8}
$$
把 $V_h$ 每个向量改为 (3) 中的 $w_{R,j+h}$，记 $\widetilde V_h$。算子范数 $\|H^j\widetilde V_h\|\le C_j$，由原波能量紧支、Gram 上盖和 (3) 即得。两份光荷作用后的误差也比任何负幂小，未换前的范数至多 $O(\sqrt n(1+R^2))$，将各列用 (3) 中的谱上盖逐个估计即可。因此 (8) 的误差在矩阵范数下为 $o(R^2)$。

在 (7) 的高谱子空间上，(8) 右侧至少为 $dR^2$。三个左项中至少一个，在维数 $\ge c_1 n/3$ 的子空间上带所列符号后至少为 $dR^2/8$（第三项计入系数二）。否则取三份小谱空间的交，再与右侧的大谱空间相交即可矛盾。相应的 $\widetilde V_h$ 在所选空间上单射。为保留物理能量界，还须有其最小奇异值的固定下盖。可直接在 (7) 前将整数步改为充分大的固定步 $L_1$，并令 $n=\lfloor R/L_1\rfloor$，$j+h$ 换成 $L_1j+h$。确实 $w$ 非零，动量密度 $\|w(k)\|^2$ 在一枚开区间有正下盖，由光滑性、非零性和对非负质量测度取 Fatou 即得。选 $2\pi/L_1$ 小于此区间长度，折回密度就有共同正下盖。上盖及 (7) 仍成立，$C$ 可依赖固定步长。三份 $\widetilde V_h$ 均保留下盖，故像空间上的 $H^j$ 估计成立。

取 $R=\sqrt{\lambda/C_0}$，由 $\|\widetilde V_h\|\le C$ 得到 (1) 的一个符号。另一符号用 $x$ 反射，保持整个共同谱带、单磁子空间与物理能量，交换 $A,B$。不要求实物理平移保持任何固定光荷带。

## 固定点

有整场尺度律时，采用 t16w 所引的双向长度交织。磁子空间约化 $A$，同理约化 $B$。在此空间 $d\rho_X(m)=c_\delta m^{2\delta-1}dm$，$\Delta=\delta+1/2$。用稠密波
$$
       f_Z=\exp(-da-eb+w k),\qquad
       Z=\begin{pmatrix}d&-w\\-w&e\end{pmatrix}>0 .
$$
稠密性来自前管磁点在纯虚开集的唯一性。$e^{-sA}$ 的 $k$ 方向是热时 $s b$ 的一维热核，质量方向在参考长度坐标上把 Gaussian 乘 $e^{-sb r^2}$。由固定点稿中的 Gaussian 公式，
$$
       e^{-sA}f_Z=(1+sd)^{-\Delta}f_{(Z^{-1}+sE_{11})^{-1}} .
$$
具体 $d,w$ 同除 $1+sd$，$e$ 减去 $sw^2/(1+sd)$。反向 $e^{-l B}$ 用 $l E_{22}$。两次相继作用，无论顺序，矩阵都成为 $(Z^{-1}+sE_{11}+lE_{22})^{-1}$，倍数是 $\det(I+Z(sE_{11}+lE_{22}))^{-\Delta}$。正热半群在整个单磁空间对易，故两荷在这里强对易，$C$ 在共有域为零。没有向一般非磁列推广此结论。
