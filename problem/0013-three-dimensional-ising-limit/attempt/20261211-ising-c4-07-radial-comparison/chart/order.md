# 向内位置测度由总量决定

采用[稀疏窗](../global/sparse.md)、[两正生成元 (1)](../../20261211-ising-c4-08-even-spectrum/ward/semigroup.md) 和 [08 生成性 (2)](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md) 的候选输入。取一枚固定切线，或先对几乎每个满足这些输入的纤维各做一次。$\mathcal N$ 为楔代数，$B$ 为使 $\Delta_{\mathcal N}^{-is/(2\pi)}=e^{isB}$ 的推进生成元。$b$ 为向内光向平移生成元。以下 $p$ 为加回质心 $Y$ 的光线位置概率，$p(y)=Y,\ p((y-Y)^2)=\kappa$。使用
$$
     Q_z^*=b\,p((y-z)^2)
           =b\big((Y-z)^2+\kappa\big),\qquad
     \bigvee_{z\in\mathbb R}\operatorname{Ad}(e^{it Q_z^*})\mathcal N
                      =\mathcal N\quad (t>0).                       \tag{1}
$$
各 $Q_z^*$ 非负且向内。这里已用位置二阶矩定义，故不另需几何抛物线与此二阶矩相同。

称 $0\le q\le C p$ 为一份容许测度，若于 $b>0$ 的共同谱上逐点给出，所有 $L_f(q)=b q(f)$ 对有界 Borel $f\ge0$ 都向内，且各与 $b,Q_z^*$ 和其它所用读数强交换，消灭真空并有推进一次权。对 $\ker b$ 补零。有限和、差按共同谱演算。原始 $p$、[原子和两种连续分量](../global/sparse.md)、[下局部维数的联合标记](../commutator/dimension.md)均按这些前提使用。

## 总量的序

对两份容许测度 $q,r$，有
$$
       \boxed{\quad L_1(q)\le L_1(r)
                    \quad\Longleftrightarrow\quad
                      q\le r\text{ 于几乎每个共同谱点} .\quad}      \tag{2}
$$
特别地，若一份子测度的总量为 $c b$，则它逐点恰为 $c p$。若它与余下部分互斥，则 $c$ 只能为零或一。任意有限实系数线性组合的总量非负时，该组合也是非负测度。

先证一个误差消去。设 $K=P-R$，$P,R$ 为强交换的非负向内生成元，均满足上述交换、真空和推进条件，且 $P,R\le C b$。若对每个 $\epsilon>0$ 都有同一个 $C_\epsilon>0$ 使
$$
                       K+\epsilon b+C_\epsilon Q_z^*\ge0
                                \qquad(\text{全部 }z),             \tag{3}
$$
则 $K\ge0$ 且向内。确实，将 $P+\epsilon b+C_\epsilon Q_z^*$ 与 $R$ 作差，按两正生成元引理，(3) 左侧向内。固定 $t>0$，故 $\operatorname{Ad} e^{it(K+\epsilon b)}$ 把每个 $\operatorname{Ad} e^{it C_\epsilon Q_z^*}\mathcal N$ 送入 $\mathcal N$。由 (1) 得 $K+\epsilon b$ 的向内包含。送 $\epsilon\downarrow0$，强连续性给 $K$ 的向内包含。

还须检查 $K$ 的正性。由于其正时间共轭向内，模对数序给
$$
                           e^{itK}B e^{-itK}\le B .
$$
该序的型口径与 [08 模比较](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#二阶误差) 相同，由标准实空间的 Tomita 图包含对正算子的预解积分作比较。在 $b$ 有界且推进光滑的向量上，左边为 $B-tK$，因为
$e^{itK}e^{isB}e^{-itK}=e^{it(1-e^s)K}e^{isB}$。对 $s=0$ 求导时 $K$ 在稍大 $b$ 段有界，故两边确实在共同算子域取值。取任一 $b$ 有界向量，再以趋于单位的紧支推进卷积逼近，$K$ 的型连续，得 $K\ge0$。

设 $L_1(q)\le L_1(r)$。对任意有界非负 Lipschitz 函数 $f$，写 $K=L_f(r)-L_f(q)$。对每个 $z$，在 $b>0$ 上
$$
 \begin{aligned}
     b^{-1}K&= f(z)(r(1)-q(1))+(r-q)(f-f(z))\\
             &\ge -C\,\operatorname{Lip}(f)\, p(|y-z|)\\
             &\ge -\epsilon-C_\epsilon p((y-z)^2).
 \end{aligned}
$$
常数不依赖 $z$，故由 (3) 得 $K\ge0$。对可数决定族取共同满测集，即得 (2)。线性组合把正负系数各自收集即可。证明也适用于有界一致连续的窗。

## 集中在单点附近的谱

取任意有限份两两互斥的容许测度 $q_i$，满足 $\sum_i q_i=p$。这里互斥是逐共同谱点的互相奇异，不需要一组对所有谱点通用的空间分割。记
$$
       R_i=q_i(1),\qquad
       E_i=\mathbb R\setminus
            \bigcup\{I\text{ 为有理端点开区间}:\ L_{\mathbf1_I}(q_i)=0\}.
$$
则 $q_i$ 几乎处处支在闭集 $E_i$。若该标签平移协变且非零，则 $E_i=\mathbb R$。

对 $z_0\in E_i$，任给 $\delta,\eta>0$，下列联合谱投影都非零。
$$
      \boxed{\quad
       \mathbf1_{\{b>0,\ |Y-z_0|<\delta,\ \kappa<\delta^2,\
                                          R_i>1-\eta\}}\ne0 .
             \quad}                                                 \tag{4}
$$
只须取 $0<\eta<1$。若 (4) 失败，取非负 Lipschitz 窗 $f$ 支于 $|z-z_0|<\delta/2$，在 $z_0$ 的邻域为一。置
$$
                    K=(1-\eta)L_f(p)-L_f(q_i).
$$
对每个 $z$，如 (2) 证明，将 $f$ 冻结为 $f(z)$，误差可由 $\epsilon b+C_\epsilon Q_z^*$ 上盖。主项可能为负，仅当 $|z-z_0|<\delta/2$ 且 $R_i>1-\eta$。但按所假定的零投影，此时 $|Y-z|\ge\delta/2$ 或 $\kappa\ge\delta^2$，故主项负部也至多 $4\|f\|_\infty Q_z^*/\delta^2$。取 (3)，得 $K\ge0$。对支在上述 $f=1$ 开段的非负窗，复制同一证明，得到该段上 $q_i\le(1-\eta)p$。互斥使 $q_i$ 在该段恒零，违背 $z_0\in E_i$。这证明 (4)。

由于 $Y,\kappa,R_i$ 都与推进强对易，(4) 还可同时限制 $b$ 在预先给定的任一正开区间内。确实若在某一区间投影为零，则在其全部正数倍上亦为零，用可数个倍数即可盖住正轴。

## 全部带标记的有限测度

在同一枚切线上再用[同时相加 (1)](addition.md)。令 $z_i\in E_i$，$\lambda>0$。由 (4)，对任意有限表的有界连续非负窗 $f$，带上 $b$ 本身，
$$
             b=\lambda,\qquad
             b q_j(f)=\mathbf1_{\{j=i\}}\lambda f(z_i)
$$
是其联合谱点。事实上在 (4) 的非零投影内，$p((y-z_i)^2)\le2\delta^2$ 迫使 $p(f)$ 集中在 $f(z_i)$ 附近，且其它标签的总量至多 $\eta$。再收紧 $b$ 窗即可。由 (1) 的相加及有限离散测度逼近，得到
$$
 \boxed{\quad
     \left(\sum_j \gamma_j(1),\ \big(\gamma_j(f)\big)_{j,f}\right)
                    \text{ 属于该联合谱}
               \quad(\gamma_j\ge0,\ \operatorname{supp}\gamma_j
                     \subset E_j,\ \gamma_j(1)<\infty).
     \quad}                                                        \tag{5}
$$
允许不同 $\gamma_j$ 同时落在同一点。这是有限表意义的谱闭包，不要求真实读数在该点具有正概率。特别，对所有非零标签，$R_i$ 在 $b>0$ 的联合谱恰为全部概率单纯形。因而若某个 $R_i$ 有离散谱支撑，则该标签或其补必为零。仅由 (5) 还不能排除连续的标签总量谱。

## 原子质量的幂不能直接作标记

另取一份容许 $q\le p$，不要求互斥。若有 $C<\infty,\gamma>0$，对所有有界区间 $I$ 有
$$
                          q(I)\le C\,p(I)^{1+\gamma},               \tag{6}
$$
则 $q=0$。确实若 $q\ne0$，可取有界开区间 $I$ 及非负连续 $f\le\mathbf1_I$，$\|b^{-1}L_f(q)\|>0$。选有界连续窗 $0\le g\le1$，在 $I$ 上为一且支撑有界。对有限表 $b,L_f(q),L_g(p)$ 用[同时相加](addition.md)，限 $b=1$ 则联合谱为凸集。由 (6) 每一点 $(1,a,c)$ 满足 $a\le C c^{1+\gamma}$。有一点满足 $a>0$，又因 $p$ 在 $\operatorname{supp}g$ 外可集中在任意一点，有 $(1,0,0)$。后一结论用 (4) 的单标签版本及原始 $p$ 的平移协变性即可。凸组合给 $(1,t a,t c)$，取 $t\downarrow0$ 矛盾。

因此若 $q=\sum_y p(\{y\})^{1+\gamma}\delta_y$ 容许，则 $p$ 必纯非原子。对只保留权重不小于某个固定 $\eta>0$ 的原子也一样，因为此时 $q(I)>0$ 必有 $p(I)\ge\eta$。而[稀疏窗](../global/sparse.md)只给全部原子并在一起时的向内性，未给这些更细的非线性标记。
