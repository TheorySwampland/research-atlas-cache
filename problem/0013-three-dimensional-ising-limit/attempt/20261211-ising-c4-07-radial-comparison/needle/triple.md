# 零自旋的远环波与截断后全逃逸的三通道例

ising-max-07，Lacia。对[一次低质量检验 (1)](../pole/witness.md)（3897f110）与 t16w [远参考波 (1)–(2)、(5)–(6)][far]（32fbe1aa）作抽象反测。试腿来自同一 Hilbert 空间、同一等距嵌入的不同远环。可见横窗全部落在质心，原长度保留完整二阶矩。其质量和角速率的低端平方谱**均精确到** $s^{2\delta}$，却没有消去高自旋。下文给出模型失效的具体接口。本例没有 Ising 网，也未假定或构造全一系数。

## 结论

任取 $0<\delta<1/4$。以 $d\rho_c(r)=r^{2c-1}dr$ 记半轴测度。可在一个固定空间上取正质量 $M$、正长度 $\Lambda$、与 $M$ 强交的整数自旋 $S$、$\mathcal J=MS$，以及固定等距 $L:L^2(d\rho_\delta)\to\mathcal H$。$L$ 以参考长度为输入，交织伸缩与质量，$S L=0$。两个半轴均无零谱原子。$\cos(tM)$ 在原长度上传播速度至多一，$\mathcal J$ 及其各次幂保持长度支撑。对数长度取 Lebesgue 测度，$D=\partial_{\log\Lambda}$，真长度角重数记为 $\mathcal N$。存在实角正交单位列 $a_n$、实紧支光滑参考波 $f_n$ 支在 $R>e^n$，使 $b_n=L f_n$ 对每个固定 $s>\delta,k\in\mathbb N_0$ 满足
$$
 \boxed{\begin{aligned}
  \|(1+\Lambda)^{-s}(D^k b_n-\delta^k\Lambda^\delta a_n)\|&\to0,\\
  \|M^sD^k b_n\|+\|R^{-s}D^k f_n\|&\to0 .
 \end{aligned}}                                                     \tag{1}
$$
参考侧的 $D$ 亦在对数 Lebesgue 表示下读。$\|b_n\|\to\infty$。对任意实光滑紧支 $g$、零附近为常数，令 $h_n=\Lambda^\delta g(\Lambda)a_n$，则
$$
 \begin{aligned}
   \|g(\Lambda)b_n-h_n\|&\to0,\\
   \|M g(\Lambda)b_n\|^2&\to\int |g'|^2d\rho_\delta,\\
   \lim_n\|\mathbf1_{\{M\le s\}}h_n\|^2
      &=\lim_n\|\mathbf1_{\{|\mathcal J|\le ns\}} h_n\|^2
        =\int_0^s|(\mathcal U_\delta g)(m)|^2\,d\rho_\delta(m)
                                           \qquad(s>0).
 \end{aligned}                                                       \tag{2}
$$
$\mathcal U_\delta$ 是下述 Bessel 变换。$\int g\,d\rho_\delta\ne0$ 时 (2) 末行随 $s\downarrow0$ 等价于正数乘 $s^{2\delta}$，且对任意 $N_n=o(n)$，
$$
    \|\mathbf1_{\{|\mathcal J|\le N_n\}} h_n\|\to0,\qquad
    \|\mathbf1_{\{|S|=n\}}h_n\|-\|h_n\|\to0.                       \tag{3}
$$
因此把[一次低质量检验](../pole/witness.md)中的对数去掉、同时达到 t16w [角速率下盖 (4)][velocity]（0347b332）和远参考波的**任意次数**局部转动检验，仍可允许这一逃逸。按 (1)，(2) 末行与 (3) 中的 $h_n$ 也可换为 $g(\Lambda)b_n$。取 $g=|f|^2$ 就是一次检验的共轭窗乘试腿。

## 三个相邻的 Bessel 阶

取 $0<d<1/4-\delta$，$c_j=\delta+d/j$，$j=1,2,\ldots$。第 $j$ 份内部空间为 $L^2(d\rho_{c_j})\otimes\mathbb C^3$，各份取正交和。$\Lambda$ 是乘 $r$，第 $j$ 份用 $r^{c_j}$ 搬至对数 Lebesgue 表示，$a_j$ 取该份第零行。沿用 t16w [双径向例][pair]（9f26d535）的酉变换 $\mathcal U_c$，由
$$
          e^{-t m^2}\longmapsto (2t)^{-c}e^{-r^2/(4t)}
                           \qquad(t>0)
$$
定义。Gaussian 的 Gram 核与全体性给出酉和逆变换。固定 $c=c_j$，对行 $l=0,1,2$，统一在质量侧用 $d\rho_c$，写
$$
       U_l F=r^l\mathcal U_{c+l}[m^{-l}F].
$$
$M$ 由三行各自的 $U_l$ 搬运乘 $m$ 定义。在质量表示令
$$
  \epsilon_j=(1+j)^{-1},\quad d_j=(1-\epsilon_j^2)^{1/2},\qquad
  S_j=j\begin{pmatrix}0&d_j&0\\ d_j&0&-\epsilon_j\\0&-\epsilon_j&0\end{pmatrix}.
$$
其特征值为 $0,\pm j$，零行方向 $v_j=(\epsilon_j,0,d_j)^t$。

这里自动满足 12 [有限自旋交 (1)、(1a) 及图逼近][finite]（4f1fd667）的内部结论。保留前 $k$ 份的投影与 $\Lambda,M,S$ 都强交，强趋于一，像支在 $|S|\le k$。故在任意固定质量图内都可不扩大长度地逼近，连附加的固定阶自旋图也一样。(3) 中每个 $h_n$ 本身就在 $|S|\le n$ 内，但任何 $o(n)$ 上界都不能在普通范数近似这列非零试腿。这里不主张 12 的网论输入。

在长度开轴上 $D_l=\partial_r-l/r$ 有 $D_l U_l=-U_{l+1}m$，先在 $F=m^l e^{-t m^2}$ 上微分，再按质量图稠密性及分布导数传递。$D_l$ 取该酉式定义的闭实现。于是 $\mathcal J$ 在相邻行上的每个非零项都是 $D_l$ 或其伴随乘常数，故保持长度支撑。对仅在 $\operatorname{Dom}\mathcal J$ 而未必在质量图的向量，逐份用紧质量窗逼近，普通范数收敛保证各行微分在开轴上按分布收敛，各行之和的极限由 $\mathcal J$ 图给出，故同一结论仍成立。逐次使用即可处理各幂。

各行 $M^2$ 的型为 $\|D_l u\|^2$，第三行可另用辅助 $U_3$。确切地，乘 $r^{-l}$ 降至 $c+l$ 行，型即最大加权一阶导数平方。最大域的闭性可在离零紧片上看，Gaussian 在此域分部无边项。靠近零用
$$
 |w(r)-w(1)|\le\|w'\|_{L^2(d\rho_{c+l})}
                  \left(\int_r^1 v^{1-2(c+l)}dv\right)^{1/2}
$$
即可，无穷端同理。Gaussian 在质量平方图稠密，故算子相同。由此有单位径向速度的乘法公式。具体对波 $w(t)=\cos(tM)w_0$，在 $\Lambda>R+t$ 的能量密度 $|\dot w|^2+|D_l w|^2$ 前乘光滑非降截断 $\chi(r-R-t)$ 积分，导数为 $-\int\chi'|\dot w+D_lw|^2d\rho_c$。先取开轴光滑紧支初值再作普通逼近，反向同理，得到有限传播。对数角铅笔相应为
$$
          C=0,\qquad A_{j,l}=(1-c_j-l)^2 .
$$
这是把 $w(r)=r^{1-c_j}\phi(\log r)$ 代入能量型后直接展开。

## 同一磁列和远环

令 $\pi_j=Z^{-1}e^{-j^4}$，$Z$ 使 $\sum\pi_j^2=1$。在参考质量侧取固定列
$$
         (J F)_j(m)=\pi_j v_j\,m^{\delta-c_j}F(m),\qquad
                                      L=J\mathcal U_\delta .
$$
此式的输出在质量坐标，改用长度时各行再作 $U_l$。$J$ 等距，交织质量和伸缩，磁列静止自旋恒零。在对数质量、长度的约定下，每行的 Mellin 对照乘子是
$$
       b_{c_j+l}(z)
            =2^{-iz}\frac{\Gamma((c_j+l-iz)/2)}
                            {\Gamma((c_j+l+iz)/2)} .
$$
将 Gaussian 搬到两个对数轴作 Fourier 变换相除即可。因而 $a_n$ 除了弱趋零，还满足
$$
  \|(A-(1-\delta)^2)a_n\|+\|\mathsf S(i\delta)^*a_n\|\to0 .          \tag{4}
$$
这里只说明 t16w [共同近核 (1)][joint] 的两项数值，不假定该稿真实磁乘子在全上半面的延拓。

取固定非零 $u\ge0$，$u\in C_c^\infty(1,2)$，$F=\mathcal U_\delta u$。给第 $j$ 份的两个非零行定义
$$
          A_{c,l}(r)=r^l\mathcal U_{c+l}[m^{\delta-c-l}F](r),
                  \qquad l=0,2,\quad c=c_j .
$$
其范数均为 $\|F\|$。在 $0\le r\le1$ 一致地有
$$
  A_{c,0}(r)=a(c)+O(r^2),\qquad A_{c,2}(r)=O(r^2),\qquad
                                  -a(c)\asymp c-\delta.             \tag{5}
$$
前两式右端的误差可取任意固定次对数导数。以下核对。变换核相对 $d\rho_c$ 为
$$
       K_c(z)=\sum_{l\ge0}
          \frac{(-1)^l z^{2l}}{2^{2l+c-1}l!\,\Gamma(l+c)},
                     \qquad z=mr .
$$
对 Gaussian 逐项积得定义式。$c>1/2$ 时以 $K_c(0)$ 乘 $[-1,1]$ 上密度正比于 $(1-v^2)^{c-3/2}$ 的概率特征函数即得该式，由幂级数比较可验。$K_c=2c K_{c+1}+zK_{c+1}'$ 使所有所需核及固定次导数都只有统一多项式增长。于是对所有在两端有相应绝对矩的二次输入，可用该核表示，先配 Gaussian，再由 Laplace 唯一性。$F$ 在零端光滑偶，在大端连固定次对数导数均迅降，由对 $u$ 反复作用开轴 Bessel 微分式并分部得出。因此小 $r$ 的误差由核的偶 Taylor 公式给出。

为核对常数，$a(c)=K_c(0)\int m^{c-\delta}F(m)d\rho_\delta(m)$，并且 $\int Fd\rho_\delta=0$，由 $u(0)=0$。写 $z=(c-\delta)/2$，将 $m^{2z}$ 换成
$\Gamma(-z)^{-1}\int_0^\infty(e^{-tm^2}-1)t^{-1-z}dt$，绝对积分用 $F$ 的迅降。去掉常数后得到
$$
      \frac{a(c)}{K_c(0)}
       =\frac{1}{\Gamma(-z)}\int_0^\infty t^{-1-z}(2t)^{-\delta}
               \int u(r)e^{-r^2/(4t)}d\rho_\delta(r)\,dt .
$$
积分正且在 $0\le z\le d/2$ 上有统一上下界，这证明 (5)。

令
$$
         R_n=\exp(4n^5/d),\quad
         p_n=\pi_n\epsilon_n a(c_n) R_n^{-c_n},\qquad
         f_n(R)=p_n^{-1}R_n^{-\delta}u(R/R_n).
$$
在对数长度表示，$(b_n)_{j,l}$ 正是
$$
        p_n^{-1}\pi_j (v_j)_l (r/R_n)^{c_j} A_{c_j,l}(r/R_n)
                                  \qquad(l=0,2).
$$
主项取第零行的常数 $a(c_j)$。其在第 $n$ 份为 $r^{c_n}$。其余系数的绝对值至多为
$$
     C n^2\exp[-(j^4+4n^5/j-5n^4)]
          \le C n^2\exp[-c_* n^2(j-n)^2] ,
$$
因为 $x^4+4n^5/x$ 的极小点是 $n$ 且正半轴二阶导数至少为 $c_*' n^2$。这给主项在任意 $c_j<s$ 且与 $s$ 保持固定余量的部分按 $(1+r)^{-s}$ 收敛，固定次 $D$ 亦然。

为统一处理其它项，选 $\delta<s'<\min(s,\delta+1)$。仅在 $c_j\le(\delta+s')/2$ 保留主项。对这部分，$r\le R_n$ 用 (5) 的 $O((r/R_n)^2)$ 误差，$r>R_n$ 用未减项的普通范数及主项的幂尾。对其余有限个 $j$，选 $\delta<t<(\delta+s')/2$，在 $r\le R_n$ 直接用 $(r/R_n)^{c_j}\le(r/R_n)^t$，在 $r>R_n$ 仍用普通范数。合计误差至多 $C_{s,k}|p_n|^{-1}R_n^{-t}$，趋于零。这里普通范数的对数导数由伸缩交织控制。$|p_n|^{-1}=R_n^{\delta+o(1)}$，所以参考端及质量齐次图的费用至多 $C_{s,k}|p_n|^{-1}R_n^{-s}\to0$。这就证明 (1)。

## 低端与角速度

第一行的主项给 (2) 首式。质量型的乘子公式给
$$
    \|Mg(\Lambda)b_n\|^2
         =\Re\langle M^2 b_n,g(\Lambda)^2 b_n\rangle+
                                \|g'(\Lambda)b_n\|^2 ,
$$
由 (1) 得 (2) 次式。$h_n$ 在第 $n$ 份第零行的加权长度表示为 $r^{\delta-c_n}g(r)$。与 $g$ 的普通二次距离趋零，用 $|r^\delta-r^{c_n}|^2dr/r$ 即见。$g$ 的质量表示在每个固定质量紧段随 $c_n\to\delta$ 收敛，用 (5) 的核即可。整个质量高端由 $g'$ 的共同图上盖控制。第零行在自旋零行的投影平方份额仅 $\epsilon_n^2$，其余自旋绝对值一律 $n$，故得 (2) 末式和 (3)。低端常数为
$$
              \frac{K_\delta(0)^2}{2\delta}
                    \left|\int g\,d\rho_\delta\right|^2 .
$$
在原长度紧带上的任意容许局部测试 $v$ 和满足 $P(0)=0$ 的任意多项式，$\langle P(\mathcal J)v,b_n\rangle=0$。此处可取次数随 $n$ 变化，因为每份 $\mathcal J$ 都保持长度支撑。换成 (1) 主项的误差在固定紧带为 $o(1)\|P(\mathcal J)v\|$。

还可直接读出一次角位移的损失。对任意 $\theta_n\to0$ 且 $n|\theta_n|\to\infty$，
$$
       \|\mathbf1_{\{\Lambda\le R\}}e^{i\theta_n\mathcal J} h_n\|
                              \longrightarrow0\qquad(R<\infty).
                                                                    \tag{6}
$$
先把长度波在第 $n$ 份换成 $g$，再在质量紧段 $[\eta,H]$ 中计算。去掉零自旋的范数费用至多 $C\epsilon_n$。其余两行相位为 $e^{\pm in\theta_n m}$，各输出行在固定长度段上的 Bessel 核一致光滑有界，质量系数在此紧段收敛，故分部或 Riemann–Lebesgue 得零，长度段二次范数亦然。放开质量限制用上面两端控制。(6) 只针对内部群，未将其写成物理 Lorentz 群。

## 可见位置及失效处

取 $z_j=(j+1)^{-2}$，在各份各行都以同一概率
$$
       \mu_j=\frac{\delta_{r z_j}+z_j^2\delta_{-r/z_j}}{1+z_j^2}
$$
读横窗。这是[双径向例 (4)][pair]的选择，质心为零、二阶矩为 $r^2$，保留每个原项的真实长度以及质量双交换子
$$
 \tfrac12[\mu_j(f),[M^2,\mu_j(g)]]
                        =\mu_j(f'g')-\mu_j(f')\mu_j(g') .
$$
确实各行的质量型都是一阶导数平方加相应权的版本，乘子公式只读两导数乘积。对 (2) 的所有试腿，有界连续横窗强趋于质心值，逐份二阶矩不随之消失。若只保留 t16w [单纵站 (1)–(4)][one] 中的试腿内部条件，可在每个纵尺度把全部质量给零站，取 $\rho=\delta_0(d\zeta)\delta_0(dx)$。单站、可见二阶矩上盖、有侧对易和任何有限速率下的剪切式都成立，(6) 仍允许原长度不紧。这没有从实际应力构造纵律。

这个模型**违反**磁嵌入的[单向长度支撑 (2)][scalar]（bb97a01b）。选择 Fourier 紧支、偶 Schwartz 的参考质量窗 $F$ 且 $F(0)\ne0$，其任一份第零行的质量表示均正比于 $m^{\delta-c_j}F(m)$，在零点无界。紧长度波的变换在此却必连续，故不能有该支撑。等价的解析症状是 $\mathsf S(i\delta)\mathbf e\ne0$，其中 $\mathbf e=(\pi_j v_j)_j$，与[逐点反演 (1)][column]（edbd2510）冲突。另一个失效点为[混合剖面式 (1)](../commutator/power.md)。一阶 $\mathcal J$ 使两枚标量乘法的双交换子为零，而真实混合式右边一般非零。原项的两原子位置亦不满足 02 [无原子候选](../../20261211-ising-c4-02-entropy/infinite/atom.md)。

本例仅检验从试腿局部数据排除零纵站高自旋的推理。没有反驳实际模型上的全一排除、尺度律或 Comparator C。接续可优先保留单向长度支撑给出的 $\mathsf S(i\delta)\mathbf e=0$，并在与磁列有非零投影的部分检验左逆。若只对试腿的两项共同近核 (4) 提要求，例中这一关已经通过。

[far]: ../../20261211-conformal-locality/marginal/far.md
[velocity]: ../../20261211-conformal-locality/marginal/velocity.md
[pair]: ../../20261211-conformal-locality/marginal/spectator.md
[one]: ../../20261211-conformal-locality/disk/one.md
[joint]: ../../20261211-conformal-locality/midpoint/joint.md
[column]: ../../20261211-conformal-locality/midpoint/column.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
