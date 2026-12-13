# 独立随机键在体积负四分之一次方强度下的淬火磁律

**条件候选。** 沿用[多层比较](bilayer.md)的输入、单位及前提。此处回到单个题定 Ising 模型。无序是真实的独立键变量，先验不随自旋重加权。证明包括归一化随机分母，因而结论是关于固定无序后的磁律。

## 1. 模型和结论

用 $e=(x,x+e_i)$ 编号各正向键，写 $g=\mathbb E_0\sigma_e$，$\varepsilon_e=\sigma_e-g$，$C_{ef}=\mathbb E_0\varepsilon_e\varepsilon_f$。取独立公平号 $\zeta_e$，取实表 $a_R(e),b_R(e)$ 幅度一致有界且都支在固定物理盒。不要求 $a_R$ 有极限，$b_R$ 的三方向合计按[体温度定理 (2)](../../20261212-ising-cft-independent/volume.md)趋于 $b$。将最近邻耦合取为
$$
  J_{R,e}=\beta_c+c_R b_R(e)+g a_R(e)^2 R^{-3/2}
                                   +a_R(e) R^{-3/4}\zeta_e,\qquad
  c_R=\lambda_R/R^3 .                                              \tag{1}
$$
在任一磁切线 $X$ 的原列上，给定无序后的磁场律以无序概率趋于 $\mathbb P_X^b$，全部固定阶 Schwartz 混合矩也以无序概率趋于其对应值。弱收敛可取负阶加权 Hermite 空间中的弱律收敛。这里未断言对几乎每一份无序沿全列收敛。

尤其，若 $\theta_R=R^{3/2}/\lambda_R\to\theta<\infty$ 且 $a_R^2$ 三方向合计的密度极限为 $A$，则**不加任何确定补偿**、恰为 $\beta_c+a_R(e)R^{-3/4}\zeta_e$ 的随机键模型，淬火极限为
$$
                          \mathbb P_X^{-g\theta A}.                  \tag{2}
$$
若 $\theta>0$ 且 $A$ 非零，该漂移由任一非负非零平滑磁窗二阶矩严格检出，见[体温度定理 (6)](../../20261212-ising-cft-independent/volume.md)。若 $\theta_R\to\infty$，无补偿的同一问题可能已超出有限热窗，此时 (1) 仍成立。更一般地，只要 $\theta_R a_R^2$ 一致有界且合计弱收敛，就能由 (1) 直接给出无补偿结论。无序区域是放大后的紧盒，不把 (1) 解释为全空间固定噪声的随机临界点公式。

## 2. 自旋侧的二副本估计

设 $\mu_R$ 是仅改 $c_R b_R(e)$ 的确定模型。取两份独立自旋 $\sigma,\tau$，写
$$
                  W_e=\varepsilon_e(\sigma)\varepsilon_e(\tau).
$$
给定有界紧支表 $v_R(e)$，令 $H_R=R^{-3/2}\sum v_R(e)W_e$，$Q_R=\mathbb E_0^{\otimes2} H_R^2$。注意方差使用原参考律。若 $F$ 为两层固定紧支磁窗多项式或有限维磁特征指数，则
$$
 \mu_R^{\otimes2}\!\left(F\exp(H_R-Q_R/2)\right)
                            =\mu_R^{\otimes2}(F)+o(1).             \tag{3}
$$
允许在指数内额外加
$$
         R^{-3}\sum_x t_R(x)\big(D_x-\mathbb E_0^{\otimes2}D_x\big)
                                                                    \tag{4}
$$
的任意固定有限和，其中 $D$ 是固定局部逐层偶函数，$t_R$ 有界紧支。也允许只对一层用 (4)。所有误差对表的指定幅度和支集一致。

证明给出需要额外检查的短距估计。(3) 中的 $W$ 系数不总落在[多层比较 (1)](bilayer.md)的增幅范围。故再用一次其第 3–4 节的配对证明，普通热标归一为 $\lambda_R$，$W$ 标归一为 $R^{3/2}$，两类标之间在参考律的协方差恒零。记 $p_s\lesssim s^{-\delta}$，$\delta=2\alpha+\gamma>1$，可缩小至 $\delta<3/2$。选 $d'$ 满足 $\max(d,3-\delta)<d'<2$。$W$ 单标投影至 $l$ 为 $O(p_l^2)$，$W$ 与普通热标、磁标配对时的投影为 $O(p_s^2p_l),O(p_s^2g_l)$，$W$ 与 $W$ 配对减去协方差后的投影为 $O(p_s^3p_l)$。这是先投影至距离 $s$，再按层投影至外部 $l$ 的直接结果，见[多层比较 (6)](bilayer.md)。乘回归一后，前几项用 $R^{3/2}p_s^2\lesssim w(s)^{3/2}$，$w(s)=\max(1,R/s)$。最后一项用
$$
             R^3p_s^3p_l\lesssim w(s)^{d'} w(l)^{d'} ,
$$
因为对 $1\le s\le l\le R$，两边比值至多 $C R^{3-2d'}s^{d'-3\delta}l^{d'-\delta}\le C$。超过 $R$ 的半径可截于 $R$。跨组收缩由 $R^3p_s^4\lesssim w(s)^3$ 控制。于是同一森林整函数上界及固定阶一致可积均成立。

固定阶、任意两标物理距离有统一正下界时，含一个 $W$ 就有 $O(R^{3/2}p_R^2)=o(1)$，由各标独立小盒投影或该标所在的跨组协方差得到。其余位置用一致可积。若有 (4)，可当成普通热标系数再乘 $\lambda_R^{-1}$。完整配对时要还原其协方差项，与普通热标交叉的费用至多
$$
 C R^{-3}\lambda_R\sum_{s\lesssim R}s^2 p_s^2
       \le C R^{d-2\delta}=o(1),
$$
与 $W$ 交叉时用 $R^{-3/2}\sum s^2p_s^3=o(1)$，两个 (4) 更小。按固定阶再求整函数和，除以[实分母](../../20261212-ising-cft-independent/positive.md)，证得 (3)–(4)。这也证明 (4) 本身在 $\mu_R$ 下二次均值趋零。上述估计对有限个复参数紧集一致。

## 3. 乘积权和二阶矩

先用恰好线性的局部权。对 $t=a_R(e) R^{-3/4}$ 取小实根 $h_e$ 使
$$
 d(h)=\operatorname{atanh}\frac{h}{1-gh},\qquad
             (d(h_e)-d(-h_e))/2=t .
$$
因奇部分导数为一，$h_e=t+O(t^3)$，且 $(d(h_e)+d(-h_e))/2=gt^2+O(t^4)$。令
$$
 L_R(\sigma,\zeta)=\prod_e(1+h_e\zeta_e\varepsilon_e(\sigma)),\qquad
 Z_R(\zeta)=\mu_R L_R .
$$
乘积对大 $R$ 为正。给定 $\zeta$ 后，取相对 $\mu_R$ 的密度为 $L_R/Z_R$ 的概率律。其键强度为 $\beta_c+c_R b_R+d(h_e\zeta_e)$，与 (1) 相差确定的 $O(R^{-3})$。为使最终键逐边严格等于 (1)，起始的 $c_R b_R$ 逐键加上
$gt^2-(d(h_e)+d(-h_e))/2$ 即可，所改表幅度为 $O(\lambda_R^{-1})=o(1)$，热极限不变。以下 $\mu_R$ 已包含这项。

记 $\mathbf E$ 为公平号平均。$\mathbf E Z_R=1$。置
$$
             V_R=\sum_{e<f} h_e^2 h_f^2 C_{ef}^2,\qquad
             H_R=\sum_e h_e^2 W_e .
$$
次序任取且只计一次。$V_R=O(1)$，因为 $C_{ef}^2\lesssim p_s^4$ 可和。对任一上述 $F$，
$$
 \begin{aligned}
 \mu_R^{\otimes2}\left(F\mathbf E[L_R(\sigma,\zeta)L_R(\tau,\zeta)]\right)
  &=\mu_R^{\otimes2}\left(F\prod_e(1+h_e^2W_e)\right)\\
  &=e^{V_R}\mu_R^{\otimes2}(F)+o(1).                               \tag{5}
 \end{aligned}
$$
确实乘积的对数为 $H_R-\frac12\sum h_e^4 W_e^2+O(R^{-3/2})$，第二项中心化部分为 (4)，其均值恰抵消 $Q_R/2$ 的对角部分。余项在全自旋上有界，配合 (3) 和 Cauchy 控制带 $F$ 的误差。这给出
$$
      \mathbf E Z_R^2=e^{V_R}+o(1),\qquad
     \mathbf E\big|\mu_R[(F_1-\mu_R F_1)L_R]\big|^2=o(1)             \tag{6}
$$
对单层磁读数 $F_1$ 成立。第二式取两层分别为中心化读数和其共轭，系数由热矩界一致有界。

## 4. 分母的小值和极限律

(6) 尚不排除大量环境上分母趋于零。构造一个只依赖键号的二次式
$$
       Y_{R,m}=\sum_{e<f,\ |x_e-x_f|\le m}
                       h_e h_f C_{ef}\zeta_e\zeta_f ,
$$
$x_e$ 为键起点，$m$ 固定。令 $V_{R,m}$ 是 $V_R$ 同范围的截断。由可和性
$\sup_R|V_R-V_{R,m}|\to0$。有
$$
 \mathbf E e^{uY_{R,m}} = e^{u^2 V_{R,m}/2}+o_m(1),\qquad
 \mathbf E [Z_R e^{uY_{R,m}}]
                = e^{u V_{R,m}+u^2 V_{R,m}/2}+o_m(1)               \tag{7}
$$
对任意固定实 $u$ 成立，这里 $o_m(1)$ 表 $m$ 固定、$R\to\infty$。

第一式中不同无序边对的乘积正交。第二式的大小偏置律可先取 $\sigma\sim\mu_R$，再独立取均值为 $h_e\varepsilon_e(\sigma)$ 的号。给定 $\sigma$，$Y_{R,m}$ 的均值为
$$
    \sum_{e<f,\ |x_e-x_f|\le m} h_e^2h_f^2 C_{ef}\varepsilon_e\varepsilon_f
                                 = V_{R,m}+o_{L^2(\mu_R)}(1)
$$
按 (4) 逐一处理固定偏移即得。这个均值还一致有界。其条件方差为 $V_{R,m}+o_m(1)$，误差对 $\sigma$ 一致，因为共享一条号的不同边对至多 $C_m R^3$ 个，协方差比两权的乘积多 $O(R^{-3/2})$，同一边对的方差修正更小。

两种律中中心化和的每项都是 $O(R^{-3/2})$，有界依赖度 $C_m$。固定阶 $n\ge3$ 的联合累积量只有连通索引族能贡献，给出 $O_{n,m}(R^{3-3n/2})$。各阶矩因而按当前方差与高斯矩之差趋零。给依赖图用 $C_m+1$ 色，同色项独立，逐色用有界中心化变量的指数矩二次上界再用 Hölder，得到任一固定实参数的统一指数矩。于是可按方差收敛子列传递指数期望，且对给定自旋的估计一致。再平均即得 (7)。

令 $P_{R,m}=\exp(Y_{R,m}-V_{R,m}/2)$。(6)–(7) 蕴含
$$
       \mathbf E |Z_R-P_{R,m}|^2
                    = e^{V_R}-e^{V_{R,m}}+o_m(1).
$$
故在 $V_R\to V$ 的任何子列上，先固定半径再令其趋于无穷，得
$$
                Z_R\Longrightarrow\exp(\sqrt V\,N-V/2),
                       \qquad N\sim\mathcal N(0,1).                 \tag{8}
$$
严格地说可先对所有整数 $m$ 抽取 $V_{R,m}$ 的共同收敛子列，所得极限与抽取无关。$V=0$ 亦可。因此
$\lim_{\kappa\downarrow0}\limsup_R\mathbf P(Z_R<\kappa)=0$。式 (8) 是上述线性化权的分母，普通 Ising 配分函数还含逐键的自旋无关随机因子。

## 5. 除法与紧性

由 (6) 与小值估计相除，所有固定紧支磁特征指数与磁矩的条件期望，以无序概率趋近 $\mu_R$ 对应值。分布空间尾部可直接用一次矩。若 $F_1\ge0$，则
$$
 \mathbf P\left(\mu_R[F_1L_R]/Z_R>\epsilon\right)
       \le \mathbf P(Z_R<\kappa)+(\epsilon\kappa)^{-1}\mu_R F_1 .
$$
故[体温度定理 (7)](../../20261212-ising-cft-independent/volume.md)的 Schwartz 尾部和高阶矩一致控制可传为无序概率意义下的控制。特别在该文给出的加权 Hermite 范数平方下，条件二次矩以无序概率有界。取再低一阶的可分 Hilbert 空间，前一空间的闭球在其中相对紧，故作为随机概率测度的这些条件律的分布紧。每一聚点在可数决定族磁特征指数上几乎必然等于 $\mathbb P_X^b$，从而为确定测度上的点质量。得所述依概率收敛。(2) 用 $b_R=-g\theta_R a_R^2$ 即得。

本稿的阈值来自两副本补偿积 $W$ 的可和协方差与其体积平方根涨落，未证明这是无序开始改变磁极限的最小强度。固定非零无序的临界理论及题定纯模型的唯一性仍待解决。
