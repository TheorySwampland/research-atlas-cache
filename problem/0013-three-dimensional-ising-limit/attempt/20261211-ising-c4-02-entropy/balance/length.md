# 固定点附近的迹二点积分

ising-c4-02，Lacia。此页给出条件推导。目标与[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)同为 Owner 指定的 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。下列上游稿仍为候选，未完成逐项独立核验。

## 命题

沿用[主端的切线空间](../weight.md) $K$、对数伸缩 $\sigma_s$，取 t13t 的[迹二点](../../20261211-conformal-locality/trace/compact.md)
$$
 b(X)=b_X(1),\qquad
 b_{\sigma_s X}(r)=e^{6s}b_X(e^s r),\qquad
 F=\{X\in K:b(X)=0\}.
$$
由[迹判据](../../20261211-conformal-locality/stress/trace.md)，$F$ 正好是伸缩流的不动点集。若 $F$ 非空，则存在开邻域 $V\supset F$、有限整数 $k\ge1$ 与 $C<\infty$，使任何 $X\in K$ 和有界区间 $I$ 都有
$$
 \boxed{\quad
 \int_I b(\sigma_s X)^k\,ds
       \le C\left(1+|\{s\in I:\sigma_s X\notin V\}|\right).
 \quad}                                                    \tag{1}
$$
这里 $|\cdot|$ 是 Lebesgue 测度。可取一切更大的整数 $k$，因为 $b$ 有界。$F=\varnothing$ 时取 $V=\varnothing$ 即可。式 (1) 的意义是轨道在尺度协变切线旁停留很久，也只付有界的一段费用。允许反复离开、重入。

## 所需输入

* ising-c4-07 版本 a718bd1。[固定点编码](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)、[紧解析迭代](../../20261211-ising-c4-07-radial-comparison/flow/map.md)、[校准](../../20261211-ising-c4-07-radial-comparison/flow/gain.md)与[消去仪器差](../../20261211-ising-c4-07-radial-comparison/flow/memory.md)。局部性允许在固定点 $X_*$ 附近选一枚充分大的整数倍率 $B$ 和一张固定图表。每个完整留在此邻域的有限 $B$ 进段可按同一图表迭代字母状态。图表按输出尺度选定，初始可用理想核。同一底层原格上若末 $h$ 步用相同图表，则条件比在普通一致范数的距离至多 $C2^{-h}$，且有共同的 $\mathcal B_\alpha$ 范数紧闭包。图表中 $B$ 倍不动的实际切线被连续单射到字母不动点 $Q(X)$。
* 同端[局部长度 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/drift/length.md)使用更小的字母邻域 $\mathcal U$。存在有界连续 $E$ 和 $p<1$，使其中每一有限迭代段 $q_{j+1}=Tq_j$ 满足

$$
 \sum_{j=l}^{h-1}\|q_{j+1}-q_j\|_\alpha
   \le C\left(|E(q_l)|^{1-p}+|E(q_h)|^{1-p}\right),\qquad
 E|_{\mathcal U\cap\operatorname{Fix}T}=0 .                        \tag{2}
$$

所需前件是 $T$ 在 $Q(X_*)$ 附近实解析，微分紧，模一谱仅允许半单的 $1$，中心有限维，可为零。对每个有限阶有该稿 (1) 的形式共轭和梯度乘子，时间常数为 $\log B$。前件分别见[谱识别](../../20261211-ising-c4-07-radial-comparison/spectrum/value.md)、[形式共轭 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)、[球面梯度 (1)](../../20261211-ising-c4-07-radial-comparison/sphere/ward.md)，形式到解析的步骤见[局部势](../../20261211-ising-c4-07-radial-comparison/drift/potential.md)。此处只需要在单枚 $X_*\in F$ 构造这些输入。该端把 (2) 用于原格选择的末节才另设 $K=F$。这里只借用 (2) 本身。

另用同端[逐级报告 (1)](../../20261211-ising-c4-07-radial-comparison/channel/iteration.md)、t13s 版本 53550e6 的[局部读数 (3)](../../20261211-tangent-uniqueness/transport/local.md)和 t13t 版本 5f3ffff 的[峰列检出 (3)–(5)](../../20261211-conformal-locality/choice/variation/speed.md)。后者只在峰列极限 $X_*$ 有尺度律时使用。下文另说明 t13t [原格迹窗](../../20261211-conformal-locality/choice/drift/window.md)与分离二点的衔接。

## 一张图表的迭代段

固定 $X_*\in F$。写 $\tau=\log B$，$X_j=\sigma_{j\tau}X$。在 $X_*$ 的小邻域取任意有限段 $X_0,\ldots,X_N$。选择底层原格 $Y_{R_i}\to X$，格宽取四的倍数。这里与原稿一样临时改用固定窗 $p$ 的标准差一规范，切线单位的两种选择以连续同胚联系。固定段长后沿原格同时实现 $Y_{B^jR_i}\to X_j$。充分晚时全段适用同一图表。理想启动，逐步校准，取极限得到 $q_0,\ldots,q_N$ 及每层字母律。有限盒分布由条件比确定，见[固定点编码 (3)](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)。

有一个用来减去初段的统一整数 $L$ 和开邻域 $U\ni X_*$，使磁律全在 $\bar U$ 时，$j\ge L$ 的字母态全在 $\mathcal U$。确实，若一列段长趋无穷且末端趋于固定点 $X_*$，则每个固定长度 $h$ 的末段所见磁律都趋于 $X_*$。把末 $h$ 步的起点改成理想核，字母末端在 $\mathcal B_\alpha$ 趋于 $T^h q^0(X_*)$。原末端与之在普通一致范数的距离至多 $C2^{-h}$。先令段号趋无穷再令 $h\to\infty$，紧性给出原末端在 $\mathcal B_\alpha$ 趋于 $Q(X_*)$。反设并令邻域缩小、$j$ 趋无穷即得矛盾。同理，任意这样的长段若末端趋于 $\bar U$ 中另一固定点 $Y$，则字母末端趋于 $Q(Y)$。缩小 $U$ 可使这些 $Q(Y)$ 全在 $\mathcal U$ 中。

由 (2) 与紧性，包含起初 $L$ 步在内，
$$
       \delta_j=\|q_{j+1}-q_j\|_\alpha,\qquad
       \sum_{j=0}^{N-1}\delta_j\le C_U.                            \tag{3}
$$
不用对 $Y_{R_i}$ 给出趋近 $X$ 的速度。

## 字母状态差检出磁矩差

固定一对非负非零、分离的光滑紧支窗 $u_0,v_0$。对偶数 $n$ 及两两分离紧支光滑窗组 $\mathbf f$，置
$$
 F_{\mathbf f}(Y)=
        (E Y(u_0)Y(v_0))^{-n/2} E\prod_{i=1}^n Y(f_i).
$$
分母有统一正下界。任取有限表 $\mathcal P$，设
$$
       D_j=\max_{\mathbf f\in\mathcal P}
                    |F_{\mathbf f}(X_{j+1})-F_{\mathbf f}(X_j)|.
$$
下面证明存在 $m<\infty$，使
$$
                        \sum_{j=0}^{N-1}D_j^m\le C_{U,\mathcal P}.    \tag{4}
$$

取 $\ell\le j$ 与 $R=B^\ell$。将第 $j-\ell$ 层的奇位 $H_i\in\{\pm1\}$ 组成
$$
               U_R(f)=R^{-3}\sum_i f(i/R)H_i,\qquad
               s_R=\|U_R(p)\|_2 .
$$
由逐级报告和局部读数，$s_R\ge cR^{-\beta}$ 且每个 $U_R(f)/s_R$ 可与 $X_j(f)$ 耦合，二次范数差至多 $C R^{-\zeta}$，$\beta<3/4$，$\zeta>0$。先对所有充分大的 $R$ 作此断言。原格证明以 $\lambda_*=g_r/(a_r Z_{Rr})$ 乘 $U_R(f)$，其中 $r$ 是细层格宽且 $a_r\asymp1$。对 $p$ 用同一界给 $\lambda_*s_R=1+O(R^{-\zeta})$，消去未知增益。固定 $\ell,j$ 可沿原格取联合极限，二次误差由下半连续性保留。任意固定窗只读 $O(R)$ 边长的记录，适用相同估计。第 $j-\ell+1$ 层则给 $X_{j+1}$。

若两份条件比状态相距 $\delta$，上述有限记录的全变差至多
$$
          C\left((R/M)^\alpha+M^3\delta\right)
                         \qquad(M>C_0 R).                          \tag{5}
$$
这里第一项的正指数指[固定点稿 (3)](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)的分离混合幂，可另取较小值。确实各自把边长 $M$ 大盒外条件改为同一份任意固定字母表，付第一项。盒内构形相对于同一参考构形的对数概率比沿逐点替换路径求和，每次至多差 $C\delta$。归一后对数概率差至多 $CM^3\delta$。该量小时给同阶全变差，大时直接用平凡界。

设 $d$ 是包含参考双窗的测试表的最大阶，将各实数读数截断到 $[-R^\kappa,R^\kappa]$ 后再作乘积。真实磁矩有所有固定阶的一致上盖，截断误差任意负幂。将截后磁读数换成截后字母读数，误差至多 $CR^{(d-1)\kappa-\zeta}$，取 $\kappa>0$ 足够小。两份字母律的截断矩差至多 $CR^{d\kappa+3\beta}$ 乘 (5)。这是因为 $U_R(f)$ 有界，$s_R^2$ 的差至多常数乘 (5)，倒标准差的差至多 $CR^{3\beta}$ 乘 (5)。先把字母律更换，后改倒标准差即可。取 $M=\lceil R^A\rceil$，$A$ 足够大以使第一项乘放大因子后仍有负幂。磁矩的商在固定测试下有一致 Lipschitz 常数，故有 $a,c>0$ 使
$$
             D_j\le C(B^{-a\ell}+B^{c\ell}\delta_{j-\ell}),
                            \qquad 0\le \ell\le j .                \tag{6}
$$
有限多个小 $R$ 用增大常数覆盖。

令 $w_j=\sup_{0\le\ell\le j} B^{-\ell}\delta_{j-\ell}$，则 $\sum_j w_j\le C$。对 $0<w_j<1$ 在 (6) 中用 $\ell$ 为 $j$ 与 $\lfloor\log_B(1/w_j)/(1+a+c)\rfloor$ 的较小者，得到
$$
                 D_j\le C(B^{-aj}+w_j^{a/(1+a+c)}).
$$
$w_j=0$ 取 $\ell=j$，$w_j\ge1$ 用有界性。取 $m\ge(1+a+c)/a$ 即得 (4)。此步骤未给出磁矩差的一次绝对和。

## 从原格迹窗到切线二点

记 $A(t)$ 为[迹窗 (7)](../../20261211-conformal-locality/choice/drift/window.md)在半宽 $e^t$ 时的值，使用[幂精度参数](../../20261211-conformal-locality/choice/drift/rate.md)。若原格在 $R_i\to\infty$ 的切线为 $Y$，则
$$
                  b(Y)\le C\liminf_i A(\log(R_i/32))^2 .           \tag{7}
$$

取一份固定非负、非零的 $H\in C_c^\infty((-1,1)^3)$，$\|H\|_{C^6}\le1$。在原格以 $r_i=R_i/32$ 为半宽，以 $0$ 和最近于 $R_i e_1/2$ 的格站为中心，作两份迹窗 $\mathcal T_{r_i,o}(H I_3)$。它们的乘积期望等于分别给定自身四倍盒外的两份条件均值的乘积期望。确实，给定该外部以后均值只读紧贴本盒的外边界，因为原格为最近邻。两处原读数都支在各自二倍盒内，可逐次替换。故绝对值至多 $A(\log r_i)^2$。

说明该乘积期望的极限。先改成两处共用的固定相对观测长度 $h$，即 $s_i$ 取最接近 $hr_i$ 的正奇数，局部截断以 $s_i$ 为单位的半宽取 $M=h^{-1/2}$。由迹窗稿 (6) 及幂精度稿的换格估计，四倍盒外条件均值的差在一致范数至多 $C h^\eta+o_i(1)$，取截断尾幂足够大。两项投影有统一界，故两点乘积期望也只付此价。

固定 $h$ 后，以 $s_i$ 为单位按[有限格分数](../../20261211-conformal-locality/choice/drift/finite.md)与[分离插入的连续性](../../20261211-conformal-locality/trace/compact.md)的同一白噪声论证取极限。这里格点版本多一步中心差商，具体如下。

* 在一个固定有界域上把每个格胞写为白噪声中的单位指示方向。用该域的无场磁矩及仿射速度导数作混沌系数。域内无条件密度及导数的系数均有有限格稿 (3) 的 $p_0>2$ 界，仿射速度在固定域内只改变常数。这来自同稿首节的碰撞估计。对任意固定阶，几乎每个互异构形在每个坐标的投影均互异。对任意收敛到这种构形的格点列，无场矩和各一阶中心差商收敛到连续场对应量。确实在各轴有固定正分隔的构形内，有限格稿 (4) 后的传递估计给各轴一、二阶差分在物理坐标中有界。一阶上盖与分布收敛给局部一致收敛。先用固定小步的割线再用同轴二阶上盖可传递一阶差商。故固定阶系数强收敛于二次范数。格胞边缘与掩膜处只需几乎处处收敛及 $p_0$ 界。
* 由阶乘余量和有限阶高斯混沌界，整个密度及其导数在任意固定有限次范数强收敛。固定域倒数矩由有限格稿末段，故对数导数同样收敛。两处截断域互不相交，可用同一真报告，假噪声和顺序独立积分。在共同有界域上乘真密度后用 Hölder，即得两单元乘积期望的收敛。此步骤只要格宽比 $s_i/R_i\to h/32$，由[归一单位换元](../../20261211-conformal-locality/stress/local.md)可取正确的观测强度。仿射速度取 $v(x)=x-z$，场单位项取零，正是[单元响应 (5)](../../20261211-conformal-locality/stress/cell.md)的迹。
* 单元中心也可沿任意收敛格点列变化，确定权的 Riemann 和给出对应的连续截断窗。$s_i^{-3}$ 变成观测长度的负三次幂乘体积元。再送 $h\downarrow0$，用[分离配对 (2)–(3)](../../20261211-conformal-locality/stress/separated.md)，截断半宽改变常数倍由单元响应的任意幂尾界支付。

因此原乘积期望的极限是
$$
      \int H(32x)H(32(y-e_1/2))\,b_Y(|x-y|)\,dx\,dy .
$$
支撑上 $0<|x-y|<1$，而迹二点径向非增。此式下界为 $32^{-6}(\int H)^2 b(Y)$，证毕。

## 单一大倍率的峰列检出

在 $X_*$ 附近，t13t [速度稿 (3)–(5)](../../20261211-conformal-locality/choice/variation/speed.md)给下述局部版本。设 $F_{\mathbf f}^{\rm lat}(t)$ 为该稿的原格分离磁矩。存在 $X_*$ 的邻域 $U'$、有限表 $\mathcal P$、$q_0,\rho,c>0$，使 $s$ 充分大、原格磁律在 $U'$、且
$$
       A(s)\ge e^{-q_0s},\qquad
       A(u)\le (1+\rho)e^{\rho|u-s|} A(s)\quad(u\ge t_0)           \tag{8}
$$
时，对任意 $z\in[s-\tau,s]$ 有
$$
    \max_{\mathbf f\in\mathcal P}
       |F_{\mathbf f}^{\rm lat}(z+\tau)-F_{\mathbf f}^{\rm lat}(z)|
                \ge c A(s).                                      \tag{9}
$$
邻域可在磁律共同的可度量空间中取，单位仍取固定窗标准差。确实固定速度稿的 $q_0$，反设并令邻域缩至 $X_*$，$\rho,c\downarrow0$，有限表逐步穷尽可数稠密表。得到速度稿 (3) 的峰列，磁极限 $X_*$ 已有尺度律。该稿 (4) 对整个 $[-\tau,\tau]$ 一致成立。故除以峰高后，对 $[z,z+\tau]$ 积分的极限为 $\tau L_v(\mathbf f)$。该稿 (5) 后证明至少一项非零，矛盾。原稿的两种倍率负责先推出峰列极限有尺度律，这里由邻域已知。

将上一节的 $U$ 缩至 $\bar U\subset U'$。设 $\sigma_s X\in\bar U$ 对 $0\le s\le N\tau$ 成立。用原格列 $Y_{R_i}\to X$，$t_i=\log R_i$。对这一固定的有限段，原格在 $[t_i,t_i+N\tau]$ 的磁律最终全在 $U'$，由紧倍率换元。对 $v\in[0,N\tau]$，取
$$
                    \sup_{u\ge t_0} e^{-\rho|u-t_i-v|} A(u)
$$
的 $(1+\rho)^{-1}$ 倍近似实现点 $u$。若 $u$ 在该段之外，贡献至多 $C e^{-\rho\,\operatorname{dist}(v,\{0,N\tau\})}$。若在该段且 $A(u)<e^{-q_0 u}$，贡献至多 $e^{-q_0 t_i}$。其余情形，近似极大性给 (8)。在左邻网格 $z=t_i+j\tau$ 用 (9)，端点取 $j=N-1$。令 $i\to\infty$ 得
$$
 \limsup_i A(t_i+v)
 \le C\left(e^{-\rho\,\operatorname{dist}(v,\{0,N\tau\})}
                 +\max_{0\le j<N} e^{-\rho|v-j\tau|}D_j\right).     \tag{10}
$$
常数不随 $N$ 变。取 $2k\ge m$，其中 $m$ 用 (4) 对刚选取的表给出。由 (7) 对 $Y=\sigma_{v+\log32} X$ 应用 (10)，把右边取 $2k$ 次幂后积分。最大项的幂以各项的幂之和上盖，指数核可积，故 (4) 给
$$
                    \int_0^{N\tau} b(\sigma_s X)^k\,ds\le C_U .     \tag{11}
$$
被平移漏掉的首段长度至多 $\log32$，直接用 $b$ 有界。任意长度的末段不足 $\tau$ 也可如此处理。对任意起点由伸缩换元得到同一结论。

## 在各图表之间

取有限个上述 $U_i$ 覆盖 $F$，功率取各份 (11) 所需整数的最大值。声称存在开邻域 $W\supset F$，使任何连续时间的有界闭轨道段只要全在 $W$，就完整地落在某一 $U_i$ 中。

若不然，可取一列反例段，使沿段到 $F$ 的最大距离趋零。起点沿子列趋于 $X_*\in F$。选 $U_i$ 包含 $X_*$，在 $U_i$ 内取以 $X_*$ 为心、半径正的小闭球。截至首次达到球面的时刻。截后时长趋于无穷，因为任意有界时间上起点运动一致趋于常值 $X_*$。以该图表的步长 $\tau$ 向下取整，末端磁律可设趋于 $Y\in F$，仍在小球球面，因为任意有界时间的位移在趋于 $F$ 时一致趋零。

对每一截后网格段作前述提升。末端字母态趋于 $Q(Y)$。在段首选趋于无穷而足够慢的网格号，使磁律仍趋于 $X_*$，字母态便趋于 $Q(X_*)$。这两端及其间所有字母态最终在 $\mathcal U$，两端能量趋零。故 (2) 迫使 $Q(X_*)=Q(Y)$，与单射和 $X_*\ne Y$ 矛盾。

最后取 $F\subset V\subset\bar V\subset W$。由紧性和连续性，从 $\bar V$ 到 $K\setminus W$ 至少花固定正时间 $\epsilon$。将 $I$ 中轨道落在 $W$ 的开段分为碰到 $V$ 的和其余的。前者每段由 (11) 花至多统一常数，可先用闭子段穷尽。任意相邻两个这样的段之间，前一段离开 $V$ 到离开 $W$ 至少有 $\epsilon$ 的时间在 $V$ 外。因此其数目至多 $1+\epsilon^{-1}|\{s\in I:\sigma_s X\notin V\}|$。其他时刻均在 $V$ 外，直接以 $b$ 有界支付。即得 (1)。
