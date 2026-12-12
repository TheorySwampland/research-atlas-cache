# 相对熵第一次不同的阶只保留累积量平方

用[相对熵 (1)–(7)](entropy.md)、[两根靠拢 (1)–(4)](collision.md)、[镜奇精度微分 (1)–(4)](marked.md)、[实场树界 (1)、(4)](../screen/tree.md)及 t16x [平面报告密度][density]的候选输入。令 $U_l^X$ 为实际磁切线的普通有号面磁累积量密度，$K_X(1)=1$。读区 $D$ 固定有界，$b$ 在 $D$ 内可测，$0\le b\le1$。

## 结论

$\mathcal E_X(t b)$ 在 $t=0$ 有每个固定阶的单侧 Taylor 展开，余项上盖对切线和此类 $b$ 一致。特别地，
$$
       \boxed{\quad
         \mathcal E_X(t b)=\frac{t^4}{48}
                   \int_{D^4} (U_4^X)^2\prod_i b(x_i)\,d\mathbf x
                           +O_D(t^5) .\quad}                        \tag{1}
$$
若偶数 $m\ge6$，两条切线 $X,Z$ 在 $D$ 内低于 $m$ 阶的累积量一致，则
$$
 \boxed{\quad
        \mathcal E_X(t b)-\mathcal E_Z(t b)
         =\frac{t^m}{2m!}
                \int_{D^m}\big((U_m^X)^2-(U_m^Z)^2\big)
                                      \prod_i b(x_i)\,d\mathbf x
                  +O_{D,m}(t^{m+1}).
       \quad}                                                       \tag{2}
$$
这里不要求报告精度的完整级数收敛。(1) 的四阶项对不同二点的两条切线可直接相减。关键是先用相应的协方差匹配高斯参照，再作 Hermite 展开。

## 原格上的统一余项

原格仍用 $n$ 站一单位，面格胞上 $X_i=\sigma_i/g_n$，$K_n(i,j)=E X_i X_j$，报告站精度为 $t\int_{\mathrm{胞}_i} b$，与按 $b\,dx$ 的白噪声报告等价。以 $C_t(i,j)$ 表给定报告的协方差，$\bar C_t=E C_t$。下文矩阵乘积中的 $b$ 表含格胞面积的积分权，即 $F b G$ 的 $(i,j)$ 项为 $\sum_l F(i,l)G(l,j)\int_{\mathrm{胞}_l} b$。令
$$
              G_t=(I+t K_n b)^{-1}K_n,\qquad Q_t=G_t-\bar C_t .
$$
$G_t$ 是给定同协方差高斯报告后的高斯信号条件协方差，故 $Q_t$ 是普通后验去掉线性预测后再取协方差的核。有限维的[熵微分 (5)](entropy.md)和[后验 Itô (2)](../screen/jet.md)给
$$
 \begin{aligned}
       \partial_t\mathcal E_n(t b)&=\tfrac12\int b(x) Q_t(x,x)\,dx,\\
       \partial_t Q_t&=-G_t b Q_t-Q_t b\bar C_t+S_t,\qquad Q_0=0,\\
       S_t&=E[(C_t-\bar C_t)b(C_t-\bar C_t)] .
 \end{aligned}                                                       \tag{3}
$$
第二式中 $\partial_t\bar C_t=-E[C_t b C_t]$。尤其 $S_t$ 为半正定核，$Q_t$ 是这份涨落在两侧不同的条件协方差方程下的结果。

逐格核在 $t$ 的任意固定小区间 $[0,t_0]$ 上满足
$$
 \begin{aligned}
  |\partial_t^j G_t(i,l)|+|\partial_t^j\bar C_t(i,l)|
                        &\le C_{D,j} K_n(i,l),\\
  |\partial_t^j S_t(i,l)|+|\partial_t^j Q_t(i,l)|&\le C'_{D,j}.
 \end{aligned}                                                       \tag{4}
$$
这里 $t_0>0$ 取只依赖 $D$ 的充分小常数。第一行对 $G_t$ 用 $K_n b K_n\le C_D K_n$ 的逐项界和 Neumann 级数，前者由[漂移行和 (4)](collision.md)。对 $\bar C_t$ 直接用[镜奇精度微分 (2)](marked.md)的普通两根部分。

为估计 $S_t$，在[镜奇稿 (2)](marked.md)把第二份外权 $L$ 也换成任意另一对普通两根的 $A'$。同一有序收缩证明逐字成立，第二份的零阶漂移也用该稿 (4) 拆成两份 $A$，每次拆分的权行和仍有界。故 $E[AA']$ 各固定阶导数有统一上盖。由[两根靠拢 (2)–(3)](collision.md)中的普通两根估计、Cauchy 和前向插值，取 $1/2<\gamma'<\gamma$，任意固定阶的 $\partial_t^j\operatorname{Cov}(A,A')$ 至多 $C_{D,j}(\delta\delta')^{\gamma'}$，$\delta,\delta'$ 为两对各自截在格距与一之间的物理距离。因而
$$
     |\partial_t^j S_t(i,l)|
          \le C_{D,j}\int_D (d_i\wedge1)^{\gamma'} K_n(i,x)
                             (d_l\wedge1)^{\gamma'} K_n(l,x)\,dx ,
$$
$d_i,d_l$ 是相应格胞距离与 $1/n$ 取大。每行带幂的核平方和有上盖，因为 $2\beta-\gamma'<1$。这证 $S_t$ 的断言。由 (3)、第一行的面积一次行和及 Gronwall，按核的上确界范数先控 $Q_t$，再微分得其余各阶。(4) 不使用未加幂的二点在二维平方可积。

按 (3)，任意固定阶 Taylor 余项在格上一致。固定 $t$ 的相对熵按[平面报告密度][density]在 $d\omega=b\,dx$、$d=2$ 的情形传到切线。该稿的磁单位可乘趋向正常数的系数，或者把该倍数的平方吸收进精度，用 (3)–(4) 控制小精度变化。因而余项也可传递。

## 同协方差白化

以下先在有限格上写系数。取报告的标准正交坐标，信号向量记为 $U$，含权 $\sqrt b$ 和格胞面积平方根。记 $\Sigma=E UU^*$，$L_t$ 为 $(I+t\Sigma)^{-1/2}(\sqrt t U+W)$ 的律相对标准高斯 $\gamma_0$ 的密度。$L_t-1$ 的 Hermite 展开按有限阶形式幂级数为
$$
       L_t-1=\sum_{\substack{j\ge4\\ j\ {\rm 偶}}}
            \frac{t^{j/2}}{j!}
           \left\langle \operatorname{He}_j,\,
             ((I+t\Sigma)^{-1/2})^{\otimes j} M_j^\circ
           \right\rangle .
                                                                    \tag{5}
$$
$\operatorname{He}_j$ 是概率规范的高斯 Wick 张量。$M_j^\circ$ 为 $j$ 个槽的全部分划上各块信号累积量之积的和，只保留每块至少四个标签。确实对指数测试去掉标准高斯配分，噪声和信号的二次对数项正好抵消，剩余由高阶信号累积量指数展开。固定有限格上可用 $u=\sqrt t$ 微分高斯混合密度，零点各阶导数为多项式，且在小区间内对任一预定有限阶有可积的高斯包络；信号有界且维数固定。因而
$$
  \mathcal E_n(t b)=E_{\gamma_0}[L_t\log L_t]
      =\sum_{k\ge2}\frac{(-1)^k}{k(k-1)}
                              E_{\gamma_0}[(L_t-1)^k]              \tag{6}
$$
按有限阶取系数合法。此处不要求 $L_t$ 在全空间一致接近一，(6) 只指零处有限阶导数计算。

对每个 $j\ge4$，信号的 $j$ 阶累积量张量在面积平方范数中强收敛到 $\prod_i\sqrt{b(x_i)}\,U_j^X$。格上可直接把信号取作 $\sqrt b$ 乘格胞常值场，正交补只有纯噪声。证明强收敛时，离碰撞用[分离点磁矩][point]。直径 $\asymp s$ 的一档用[生成树 (1)](../screen/tree.md)，将一枚标签固定，其余按树边从叶积分，平方上界为 $C_j s^{2(j-1)-2j\beta}$，$j\ge4$ 时有严格正幂。若直径有正下盖而某一对靠近，树的最短边亦短，用这一边的面积一次行和 $C s^{2-2\beta}$ 去掉即可。$\Sigma$ 只以算子范数收敛，用近距行和及分离收敛。于是 (5) 每个固定幂次是有限个在平方范数强收敛的 Wick 张量。有限阶高斯多项式的高矩由二次范数控制，故 (6) 逐系数收敛。这一步没有把格上两条不同切线的低阶近似项当成精确相同。

## 第一次出现的新张量

在极限系数中，(6) 到四次只有 $k=2$ 且两份 $j=4$，用 Wick 等距 $4!$ 即得 (1)。对 (2)，取形式系数上的 $L_\theta=(1-\theta)L^Z+\theta L^X$。两端 $\Sigma$ 相同。固定 $\theta$，(6) 的差可按
$$
           \int_0^1 E_{\gamma_0}[(L^X-L^Z)\log L_\theta]\,d\theta
$$
计算每一阶。$L^X-L^Z$ 的 Hermite 次数至少 $m$，幂次至少 $m/2$。而 $\log L_\theta$ 在 $t^k$ 的多项式次数最多 $2k$，故到 $t^m$ 只剩两份 $t^{m/2}$ 的 $m$ 阶 Hermite 部分。第一份系数张量是 $\Delta U_m/m!$ 乘各槽的 $\sqrt b$。第二份最高次项中，(5) 的白化修正不能出现，任一 Wick 收缩也会降低次数。因此其张量恰为
$$
           \frac{(1-\theta)U_m^Z+\theta U_m^X}{m!}
                                         \prod_i\sqrt{b(x_i)} .
$$
这是在普通形式矩母函数上先取低阶相同的两列之凸组合，再取对数。可先作任意有限维截断的最高次计算，再用固定阶张量强收敛。由 Wick 等距，积分 $\theta$ 即得平方差和 (2)。

[density]: ../../20261211-ising-kac-fold/report.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
