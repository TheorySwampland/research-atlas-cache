# 原格任意内径的环带首项

ising-03，Lacia，2026-12-12 UTC。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。按[同心环带 (5)–(8)](annulus.md)的两个滤过，在原格把**每对增量**各自分离出磁首项。只用 t16v [有号首项 (1)–(2)](../20261211-tangent-uniqueness/higher/signed.md)、[实场赔率 (3)](../20261211-tangent-uniqueness/box/posterior.md)、[严格滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)、02 [原格远点 (1)–(5)](../20261211-ising-c4-02-entropy/front/remote.md)与其中引用的真实面臂等原格候选输入。代数步骤沿 07 [滤过 (2)–(9)](../20261211-ising-c4-07-radial-comparison/orbit/information.md)、t16x [双壳 (3)–(10)](../20261211-ising-kac-fold/modular/split.md)。估计本身不取连续极限，不用无穷远插入在真实网中的模域。最后与 C 等价时另用 02 [盘缘 (4)](../20261211-ising-c4-02-entropy/front/rim.md)全部前提。

## 两个原格端点

令 $I_r$ 为零层半径 $r$ 的开圆盘格点集，$g_r^2=G(re_0)$，半径取正整数。任取 $R<S$，记
$$
     A=I_R,\qquad B=I_S^c,\qquad m=I_S\setminus I_R,\qquad
                \epsilon=R/S,\qquad q=g_S/g_R .
$$
在 $A,m$ 两侧用计数空间，$B$ 用 $L^2(\pi_B)$，其中 $\pi$ 为真面律。在此三重张量积中取真空
$$
                       \Omega(a,m,b)=\sqrt{\pi(a,m\mid b)} .
$$
真空限到 $A,B$ 的联合态记 $\rho$，边际为 $\sigma_A,\sigma_B$，积态为 $\sigma$。$B$ 虽无界，$\sigma_B$ 只支在至多 $2^{|I_S|}$ 维的空间。对两边际取支撑压缩不改读数。负幂皆只在支撑上取。

用 02 远点稿的 $S_R,Z_R,X_S,\Xi_R,\Gamma_S$，其中 $S_R(a,a')=\ell(W_{aa'})$ 是盘内局域矩阵元的原格磁荷。写
$$
       l_R(C)=g_R\operatorname{tr}(S_R C),\qquad
       h_S(E)=\omega(\sigma_0 E)/g_S ,
              \qquad L=q\, l_R\otimes h_S .
$$
$C,E$ 分别作用在 $A,B$。当 $E$ 是支撑压缩时上述读数取其任意有界延拓。由真空的 Schmidt 分解，两个泛函分别在各自边际上的 $*$ 范数平方为
$$
                 \|l_R\|_*^2=\Xi_R,\qquad \|h_S\|_*^2=\Gamma_S.
$$
第一项的加权矩阵是 $Z_R=g_R\sigma_A^{-1/4} S_R\sigma_A^{-1/4}$。第二项在 $I_S$ 的 Schmidt 坐标中为 $X_S$ 的转置，其中 $X_S$ 是 02 的加权中心自旋矩阵。记 $\mu_R,\nu_S$ 为两个加权矩阵的谱测度，具体是对边际的正本征值 $\lambda_i$，将矩阵元模方放到 $\log(\lambda_i/\lambda_j)$。两测度均为偶测度。

## 结论

设 $\mathcal T(R,S)$ 为[两枚收缩 (1)](witness.md)在上述原格态上的值。令 $k(x)=x/(2\sinh(x/2))$，$k(0)=1$。则有某个固定 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
    I(A:B)&=q^2\left(\tfrac12\iint k(x-y)d\mu_R(x)d\nu_S(y)
                                        +O(\epsilon^\delta)\right),\\
     \mathcal T(R,S)&=q^2\left(\Xi_R\Gamma_S+O(\epsilon^\delta)\right).
 \end{aligned}}                                                     \tag{1}
$$
所有误差只要求 $S/R$ 充分大，**统一于 $R\ge1$**。两个括号都有与半径无关的正常数上下界。两个测试容许使用全矩阵，亦可都限为实对称、翻号奇的收缩。熵用自然对数。

有纯原格判据
$$
  \boxed{\quad
       \frac{\mathcal T(1,R)\mathcal T(R,R^2)}
                           {\mathcal T(1,R^2)}
              =\Gamma_R\Xi_R+O(R^{-\delta}),\qquad
       \text{完整 C}\quad\Longleftrightarrow\quad
       \limsup_{R\to\infty}
       \frac{\mathcal T(1,R)\mathcal T(R,R^2)}
                            {\mathcal T(1,R^2)}\le1 .
      \quad}                                                        \tag{2}
$$
这里 $I_1$ 只含原点。比值中连二点单位也约掉。未经证明的部分是比值的上盖。特别不能由一般相关算子的次乘性取得此上盖，次乘给出的预期方向相反。

## 原格熵的共同支配

要使用[熵的误差 (3)](hessian.md)，需 $\rho\le C\sigma_1\otimes\sigma_2$ 对某两个正规态成立，$C$ 不随半径变。这里给出直接的格上版本。

取 $e$ 为 $A$ 外到半宽 $5R$ 方片内的环，$f$ 为 $I_S$ 内半宽 $\lfloor S/8\rfloor$ 方片以外的环，均属 $m$。以 $\nu_e=\mathcal L(a\mid e)$、$\lambda_f=\mathcal L(b\mid f)$ 为参考，$p_m$ 为 $(a,b)$ 给 $m$ 后对参考积的密度。其双向界为共同常数。确实给 $e$ 后改变更远的面记录对 $a$ 的影响用直径与距离比有界的赔率，给 $f$ 后改变较近的记录对 $b$ 的影响同理，后者以有界的内片作直径小的一端。两组给定的记录彼此不需独立。$e,f$ 的联合律对积亦有共同双向界。

取半宽 $3R$ 和 $\lfloor S/4\rfloor$ 的两张格立方表面。与零层相交的两腰都已给出。以 $y,z$ 表其开上半表面的全部图样，下半由反射标号。用 $\mathcal L(y\mid e)$ 和 $\mathcal L(z\mid f)$ 作参考，给定 $a,m,b$ 后的 $(y,z)$ 对此积的密度 $k_m$ 同样有共同双向界。因为改变 $e$ 以外的记录到 $y$ 至少有 $c R$ 的距离，改变 $f$ 以外的记录到 $z$ 至少有 $c S$ 的距离，两个半壳之间另有 $cS$ 间距。逐组使用共同实背景的赔率，直径小的一端均可取有界。无限记录按有限记录穷尽。整数半径很小时取整常数可统一放大。

给整面后上下独立同律，给出两张完整壳后内端和外端各自由其一侧记录决定。于是对 $\sqrt{p_m}k_m$，双壳稿 (5)–(7) 的取对数和去均值在这里给出
$$
             \sqrt{p_m(a,b)}k_m(a,b;y,z)
                        =c_m(y,z)P_e(a;y)Q_f(b;z)
$$
且三个正因子都有共同双向界。全壳 Markov 分隔直接来自最近邻。把 $P_e$ 乘 $\sqrt{\nu_e(a)}$，$Q_f$ 乘 $\sqrt{d\lambda_f/d\pi_B}$，在原两端 Hilbert 空间得向量 $p_{e,y},q_{f,z}$，范数共同有界。给 $m$ 后的单位真空列是 $c_m p_{e,y}\otimes q_{f,z}$ 对参考半壳积的积分。其秩一矩阵由 Cauchy 被两个向量秩一矩阵的参考平均之积的常数倍支配。再按 $m$ 平均，用 $e,f$ 的相对密度上盖，便得到所需支配。作支撑压缩时可将两支配态分别压缩再归一，常数不增。

## 双边滤过

取 $N=\lfloor\log_2(S/R)\rfloor$，$r_i=2^iR$ 于 $0\le i<N$，$r_N=S$。令 $a(m),b(m)$ 是给定 $m$ 的单位真空列的两个正边际矩阵。$a_i$ 为 $a(m)$ 对 $I_{r_i}\setminus I_R$ 的条件均值，$b_j$ 为 $b(m)$ 对 $I_S\setminus I_{r_j}$ 的条件均值。取 $U_i=a_i-a_{i-1},V_j=b_j-b_{j+1}$，$D_{ij}=E[U_i\otimes V_j]$，范围为 $1\le i\le N$、$0\le j<N$。

02 远点 (2) 对圆环也有
$$
      E d(r,s)\le C p(r,s),\qquad
                    p(r,s)=(r/s)g_s/g_r .                           \tag{3}
$$
$d$ 是给出环后两端对数密度比的绝对上界，取内端为 $I_r$、外端为 $I_s^c$。将正方形外界改成圆形，只需取稍小的方形，把圆内剩余部分作为外端的额外条件，按四项比处理。短环下列态距离直接用二。由[环带稿 (5)–(8)](annulus.md#同一增量可在任意更早位置截断)的逐条件计算，取充分小的固定 $\lambda>0$，$K=\lfloor\lambda N\rfloor$，$D=\sum_{j-i\ge K} D_{ij}$，有
$$
 \begin{gathered}
   E\|U_i\|_1\le C p(R,r_i),\qquad E\|V_j\|_1\le C p(r_j,S),\\
   \|\rho-\sigma-D\|_1\le C q^2 2^{-\delta_0 N},\qquad
             -a\sigma\le D\le a\sigma,\quad a\le C2^{-\delta_0 N}.
                                                                    \tag{4}
 \end{gathered}
$$
此处无需辅助缓冲 $S_0$。说明完全相同的提前截断为何可做。给内环至 $r_k$ 后，内端条件律与再给全部其余环及 $b$ 后的条件律的密度比在 $\exp(\pm d(R,r_k))$ 内。因此对每个 $k<i$，用最初的平方根纯态同时逼近 $a_i,a_{i-1}$，迹范数差至多 $C d(R,r_k)$。外端取任意 $h>j$ 同理。故接触项可选 $4\le h-k\le K+6$，两个提前截断量只读互远的环，联合期望以两平均的积控制。以上均直接用原格真面，端点无环时按平凡界。分离项及总和按该稿 (7)–(8)。

## 在每个增量上先取磁首项

写 $F_i=I_{r_i}\setminus I_R$、$G_j=I_S\setminus I_{r_j}$，同时表示相应的记录。令
$$
       L_i(f)=\ell(\mathbf1_{F_i=f})/\Pr(F_i=f),\qquad
                  H_j=E[\sigma_0\mid G_j],
$$
空记录的两项为零。按有号首项，$\|L_i\|_\infty\le C/g_{r_i}$，$\|H_j\|_\infty\le Cg_{r_j}$。置
$$
                P_i=g_R E[L_i U_i],\qquad
                Q_j=g_S^{-1} E[H_j V_j].
$$
二者为作用于各自边际支撑的实对称矩阵。若 $-\lambda s\le F\le\lambda s$，用 $b_s(F)$ 表最小的 $\lambda$。由 (4) 及两个正边际态的均值，
$$
 \begin{aligned}
    \|P_i\|_1&\le C2^{-i},      &b_{\sigma_A}(P_i)&\le C2^{\beta i},\\
    \|Q_j\|_1&\le C2^{-(N-j)},  &b_{\sigma_B}(Q_j)&\le C2^{\beta(N-j)} .
 \end{aligned}                                                       \tag{5}
$$
所以两列的 $*$ 范数分别按 $2^{-\omega i},2^{-\omega(N-j)}$ 衰减，其中 $\omega=(1-\beta)/2>0$。

给 $j-i\ge K$，按有号图样 (1) 的逐图样公式，$F_i,G_j$ 的联合密度扣除 $1+L_i H_j$ 后的绝对值至多
$$
              C (g_{r_j}/g_{r_i})\,2^{-\eta(j-i)} .
$$
在独立两边际里配 $U_i\otimes V_j$，常数项为零。按环带稿 (7) 同取迹范数和相对序，再插值，得
$$
       \boxed{\quad
       \|D_{ij}-qP_i\otimes Q_j\|_*
            \le C q\,2^{-\omega(i+N-j)}2^{-\eta(j-i)} .
                 \quad}                                            \tag{6}
$$
证明中迹范数一项付两个期望范数 $C p(R,r_i)p(r_j,S)$，相对序一项只付常数四，两者都乘同一密度误差。对遗漏的 $j-i<K$ 范围，$i+N-j>N-K$，故用 (5) 求和时同样有额外幂。

## 两端望远镜

空记录取零，有
$$
        \sum_iP_i=g_R E[L_N a(m)],\qquad
        \sum_jQ_j=g_S^{-1}E[H_0 b(m)] .                             \tag{7}
$$
由 $\ell$ 限制时的相容性和普通条件期望塔式，两边分别是逆向和正向的望远镜。第一式相当于以 $m$ 上的远磁荷作为外侧乘法测试 $A$，第二式以同一 $m$ 上的中心预测作为内侧乘法测试 $B$。有
$$
       \left\|l_R-\sum_i P_i\right\|_*
           +\left\|h_S-\sum_j Q_j\right\|_*\le C\epsilon^\omega .    \tag{8}
$$
这里把泛函与密度矩阵认同。第一项是 02 远点稿 (5) 后的外端极限。也可直接逐个倍增开圆环，将 $L_N$ 换为更宽一倍记录上的磁荷，差给定原记录为零，上确界至多 $C/g_{2S}$。由 (3) 和 02 远点稿 (3) 的列差估计，归一 $*$ 代价至多 $C(g_R/g_{2S})\sqrt{p(R,S)}\le C\epsilon^\omega$。其倍增和可和，固定内盘后极限由该稿 (5) 的单远点逼近或方环与圆环交错确定。

第二项把内外交换。把 $G_0$ 中的孔半径从 $R$ 逐次减半，再给出中心。半径 $r$ 到 $r/2$ 的鞅差 $Y$ 条件到原环后均值零，$\|Y\|_\infty\le C g_r$，最后一个有界半径用同一式调整常数。给原环后，外部条件列的平方根到只给原环时的平方根，二次距离至多 $C d(r,S)$。所以 $Y$ 对外端诱导的有号矩阵迹范数至多 $C g_r p(r,S)$，相对序绝对界至多 $C g_r$。除去 $g_S$ 后 $*$ 范数至多 $C(r/S)^\omega$。求和即得 (8)。此步保留单个中心站，没有先做面平均。

## 合成

由 (5)–(8)，$\|D-L\|_*\le C q2^{-\delta_1 N}$，$\delta_1>0$ 可缩小。两端积支配和 (4) 允许使用[二次项 (3)](hessian.md)，即得 (1) 首行。共同正下盖可在两边分别以半径 $R/4$ 的内小面平均除以 $g_R$、距原点 $2S$ 左右的半径 $S/4$ 面平均除以 $g_S$ 为测试。内测试的归一化磁荷为一，外测试的 $h_S$ 值有共同正下盖，普通二次范数由滑动幂和 $2\beta<2$ 有界。压到支撑不会增加分母的两个二次矩，故 Hessian 在 $1<t<2$ 的积分已有共同下盖。

对 (1) 次行，上界按[两枚收缩](witness.md)用 (4) 和 $D$ 的 $*$ 范数。下界在两列分别只取 $i\le n$、$N-j\le n$，$n=\lfloor cN\rfloor$，$c>0$ 足够小。按 (5)、(8)，所得 $P,Q$ 在各自 $*$ 范数中以共同幂逼近 $l_R,h_S$。使用
$$
       C=\sqrt q\,\sigma_A^{-1/2}P\sigma_A^{-1/2},\qquad
       E=\sqrt q\,\sigma_B^{-1/2}Q\sigma_B^{-1/2}.
$$
由 $q\le C_0 2^{-\alpha N}$，只需 $c\beta<\alpha/2$ 保证两者均为收缩。它们实对称且翻号奇，完成平方得下界。$\Gamma_R,\Xi_R$ 的共同上下盖用 02 远点 (1)，因此 (2) 可相除。比值非正偏差的极限上盖与 $\Gamma_R\Xi_R\to1$ 等价，由 02 盘缘 (4) 完成。

上述误差也给出 12 [混合参考 (3)–(4)](../20261212-ising-12-scale-flow/mix.md)所需的两种近似，将 $c$ 依任意所求小幂缩小即可。故 (1) 次行和 (2) 中的 $\mathcal T$ 可同时换为该稿 $T$，或 12 [二值量子标签 (1)–(2)](../20261212-ising-12-scale-flow/label.md)的真实互信息积分。最后这两个换元另保留 12 稿的候选输入。
