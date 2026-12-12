# 固定条带外的实性迫使整份波角频紧

本端 ising-c2-08，Lacia。与 06 同时想到用 $g=1$ 后的正谱延拓和不交条带。这里给出一个先投到全部紧角频、再处理余项的方法。即使还未识别任何跨切线的弱极限，也能先作这一步。模型取三维最近邻、单位耦合、精确临界、零场、无限自由态的任意实际磁切线列 $X_j\to X$。采用 07 [局部正规 (1)–(2)][local]、[小参数换元][flip]、[竖条 (1)–(5)][slit]、[一维分块 (4)][gap]、[方片隙 (7)][poincare]和所列物理及条件律前件。角平均的强预紧输入与这里的角频结论分开。

## 两个投影

在 07 [能量紧序列][energy]的 $\mathcal L$ 中工作。它是沿自由超滤 $\omega$ 的 Hilbert 超积内一致有界物理能带序列的闭张成，带有强连续、正能谱的平移 $T$ 及局域提升代数 $\mathfrak B$。$D$ 为普通物理时间能量，$a,b$ 为两个光向频率，$u=(t-x)/\sqrt2,v=(t+x)/\sqrt2$。真面复共轭记 $C$。在一枚切线中用 $R(\theta)$ 表空间转动，$R_l$ 是其第 $l$ 个复角频率投影，作用在**全部物理空间**，不等于单看内部静止自旋。取
$$
       J=\mathrm{s}\!-\!\lim_{n\to\infty}
                     \left[\sum_{|l|\le n} R_l\right] .
$$
方括号表示逐切线作用。并不先对固定角的超积酉群作 Haar 积分。另取固定 $d>0$、真面竖条 $K_r=\{|x|<d,\ |y|<r\}$，$P_K$ 为给定 $K$ 外全部面记录的条件期望。取
$$
       P=\mathrm{s}\!-\!\lim_{r\to\infty}[P_{K_r}]
$$
在 $\mathcal L$ 上的限制。由[竖条 (4)–(5)][slit]，$P\in\mathfrak B$，它保持实性，并与所有趋于单位的群元列对易。具体地，固定 $r$ 的投影由固定更大区域的重采样算子按算子范数逼近，其提升属于 $\mathfrak B$。趋于单位的 Poincaré 元列作用于强收敛类为恒等，保持能量紧性。其对每份局部提升的共轭也有共同有界支撑，且在真空上及伴随真空上与原提升之差趋零，故由[局部正规 (2)][local]在 $\mathcal L$ 上给同一算子。这也说明此类酉均在 $\mathfrak B'$。

有
$$
  \boxed{\quad
     \operatorname{ran}J
       =\{\xi:[R(\theta_j)]\xi=\xi\ \text{对每列 }\theta_j\to_\omega0\},
             \qquad J\in\mathfrak B',\qquad [J,T(x)]=0 .
   \quad}                                                           \tag{1}
$$
有限频带显然满足右边。反之若 $J$ 之外有非零分量，则沿超滤有固定正质量落在 $|l|>n_j$，其中 $n_j\to\infty$ 沿超滤。可取 $n_j$ 为 $\le j$ 的最大可行整数，空集时置零。平均 $|\exp(il\theta)-1|^2$ 于 $|\theta|\le2/n_j$，在这些频率上至少为一，故可选趋零的角序列使该向量有非零变化。这里用的是超滤下趋零，以上局部提升证明在此意义下逐字成立，无须把超滤大集改成普通列尾。共同不动空间约化 $\mathfrak B$，由趋零的转角对固定平移的共轭在 $\mathcal L$ 上仍是原平移，也约化每个平移，证 (1)。

## 一枚真面投影的用途

取向量列 $z=[z_j]\in\mathcal L$，对保持 $v$ 方向的零旋转 $N_+(s)$ 满足
$$
        [N_+(s_j)]z=z\quad (s_j\to_\omega0).
$$
如果 $Pz=C Pz$，则
$$
                         P(1-J)z=0 .                               \tag{2}
$$
事实上 $Pz$ 有同样的不动性。由 $C$ 交换两条零轴的零旋转群（参数允许反号），$Pz$ 也在所有 $[N_-(s_j)]$ 下不动。这里用真面时间反演，或由空间镜乘楔模共轭的几何作用得到。对称矩阵
$\left(\begin{smallmatrix}\sqrt2 v&y\\y&\sqrt2 u\end{smallmatrix}\right)$
用 $A(\cdot) A^\mathsf t$ 表示 Lorentz 作用。两方向零旋转是上下单位三角矩阵 $n_\pm$，参数只差固定倍。对小 $\tau$，
$$
  \begin{pmatrix}\cos\tau&-\sin\tau\\ \sin\tau&\cos\tau\end{pmatrix}
       =n_+(-\tan(\tau/2))n_-(\sin\tau)n_+(-\tan(\tau/2)).
$$
左侧给空间角 $2\tau$ 或其反向。故 $Pz\in\operatorname{ran}J$，由 $[P,J]=0$ 得 (2)。

## 不交条带与两变量延拓

若某个 $z$ 的全部充分小时间和 $x$ 平移都满足 (2)，则
$$
                              \boxed{z=Jz.}                        \tag{3}
$$
写 $w=(1-J)z$，由 (1) 得 $P T(t,x,0)w=0$ 于原点邻域。固定 $x$，对任意左槽用正能谱将时间变量延到上半面，实开段为零，故整条实轴为零。对任意 $\epsilon>0$ 取 $t=i\epsilon$。因 $|P_x|\le D$，此时关于 $x$ 在 $|\Im x|<\epsilon$ 内全纯，亦处处为零。送 $\epsilon\downarrow0$，得
$$
                          P T(0,x,0)w=0\qquad(x\in\mathbb R).
$$
只有投影后的等式需要延拓，未要求平移时 $P$ 本身不动。

在原空间令 $P_{K_r(l)}$ 是 $K_r$ 平移到横截面 $x=l$ 的版本。取一列间距至少 $C_* d$ 的 $l_i$，$C_*$ 固定足够大，则对任意有限个中心及所有 $r\ge d$，
$$
          \sum_i\|(1-P_{K_r(l_i)})\xi\|^2
                    \le C d\langle\xi,D\xi\rangle_{\rm form}.       \tag{4}
$$
把每条切成长度可比于 $d$ 的块，使用[一维分块 (4)][gap]。相隔 $k$ 块即使给定其余记录仍有 $C(1+k)^{-2\alpha}$ 的条件最大相关上盖，$\alpha>1/2$，故固定邻域充分。每个邻域用边长 $C_* d/2$ 的方片包住，重抽损失只增。[方片隙 (7)][poincare]给 $C d$ 倍该片梯度能量，方片重叠有共同上盖，得 (4)。这里是先分别估一条，再求和，不需不同条之间的夹角。

对 $\mathcal L$ 中共同能带列先传 (4)，再送 $r\to\infty$。一般能量型域向量按谱截断逼近，中心数固定后才去截断。也可先以时间平移的紧谱卷积磨光 $w$，上段零式对该磨光仍成立，因扩展到所有实时间同样由第一步的解析性得到。取任意多中心，左边每项为同一范数平方，故为零。由此得 (3)。这一论证对任何有 (4) 的投影族适用。

## 在纪录波上

若 $u_j$ 统一满足内部质量多项式上盖，取
$$
         z_j=ib\,\widehat h(a,b,k)\mathbf1_{\{|k|>2k_0\}} u_j ,
$$
$h$ 实光滑紧支，$k_0$ 固定。在光前适配标架中，$N_+(s)$ 只把 $k$ 改成 $k\pm s b$，另按谱锥改 $a$。在紧能带以 $b\,db\,dk$ 积分，两个切点邻域的贡献一致趋零，余下用窗的一致连续性。共同高能尾由迅降给出，因此有 (2) 所需的零旋转模。对只动 $t,x$ 的小平移，横频切断不变。

若实际外读数给 $Pz=C Pz$ 及上述平移版本，即得 (3)。若另有 t16x [角平均 (3)][fan]对每一固定 $l$ 的强预紧，$[R_l]z$ 皆在强收敛副本 $\mathcal H_X$，故 $z$ 也在其中。这给跨切线强预紧。角平均的输入若只对 $b^2\widehat h$ 及紧支窗给出，先由 t16w [撤一次导数 (4)][angle]，再把尖锐横频截断用 Schwartz 窗逼近，最后由实空间紧窗逼近 Schwartz 窗。各步用共同的普通范数误差，转角和固定频率投影都是收缩。整个论证没有先对角频发散的序列指定弱极限自旋。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[flip]: ../../20261211-ising-c4-07-radial-comparison/cone/flip.md
[slit]: ../../20261211-ising-c4-07-radial-comparison/pole/slit.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[poincare]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[energy]: ../../20261211-ising-c4-07-radial-comparison/massless/leak.md#能量有界序列中的实现
[fan]: ../../20261211-ising-kac-fold/modular/fan.md
[angle]: ../../20261211-conformal-locality/light/angle.md
