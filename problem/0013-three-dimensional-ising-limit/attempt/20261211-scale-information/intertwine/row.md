# 共同创新下后验单行的随机微分与接触

ising-c4-04，Lacia。本页为[单行判据](atom.md)作准备。采用[强实现](realize.md)、[逆后验谱的核与尾部](../fisher/precision.md#核与尾部)、t15p [任意实场三阶 (1)、(6)](../../20261211-ising-c4-09/third.md)、t13s [短点对自平均 (4)](../../20261211-tangent-uniqueness/entropy/recovery.md)的前提。模型固定为三维最近邻单位耦合、精确临界、零场、无限体积自由态。上游依候选稿使用。

## 共同过滤中的条件矩

令 $X=\mathcal X_\mu(B)$ 是一条方差一实际切线的强实现，$B$ 是共同的时空白噪声。时刻 $u$ 的过去 $\mathcal F_u$ 取 $B$ 在 $(-\infty,u]\times\mathbb R^3$ 的资料。写 $E_u=E[\cdot\mid\mathcal F_u]$，$v=v_\mu(u)$，$t=t_\mu(u)$，见[时钟 (3)](realize.md)。论证可用任意严格正连续的确定性 $v$，只要求 $t(u)=\int_{-\infty}^u v(w)dw$ 从零增至无穷。强实现若用这种时钟，可对每层作确定性的时间换元。以下界只要求在每个固定紧时间区间上一致。

对紧支光滑实窗及其复化，写
$$
 \begin{split}
    M_u(f)&=E_u X(f),\\
    C_u(f,g)&=\operatorname{Cov}_u(X(f),X(g)),\\
    T_u(f,g,h)&=\kappa_{3,u}(X(f),X(g),X(h)).
 \end{split}
$$
在每个确定时刻，它们作为随机张量的联合分布与本层在精度 $t$ 的完整真实报告 $W+\sqrt t X$ 下计算的相同，此处 $W$ 独立于 $X$。确实在有界域内的原格创新中，给出本时刻以前的全部驱动噪声与给出相应的报告路径等价，正交补只有独立噪声。路径的本层后验只读本时刻的末值。原格的强收敛使所有固定窗乘积及其在固定 $\mathcal F_u$ 上的条件期望均在二次范数下收敛，另一种描述的后验矩也由[固定盒强收敛 (3)–(4)](../posterior.md)收敛。最后将盒穷尽全空间，左侧用[强实现 (7)](realize.md)及矩界，右侧在同一份真实报告上用增大盒的条件期望鞅收敛。因此可以在共同过滤中使用每一层本身的后验估计。

对任一固定的有限个窗的乘积 $F=\prod_j X(f_j)$，有
$$
     d E_u F=\sqrt v\int\operatorname{Cov}_u(F,X(dz))\,dB_u(z).
                                                                    \tag{1}
$$
右边指密度 $z\mapsto\operatorname{Cov}_u(F,X(z))$ 与白噪声作随机积分。核可先作为平方可积系数定义。对有限格域和有限格宽，用后验均值鞅公式即有 (1)。在逐次取极限时，左边来自固定过滤上终值的正交投影。由等距关系，系数在每个紧时间区间上的 $L^2(du\,dz\,d\Pr)$ 中收敛。对任一固定紧窗作空间测试，就由所有乘积的强收敛识别系数。也可将格上时钟改为固定的目标 $v$，对固定域直接用[白噪声平移 (6)](realize.md)。均方收敛已足以传递随机积分。于是
$$
 \begin{split}
 d M_u(f)&=\sqrt v\int C_u(f,z)\,dB_u(z),\\
 d C_u(f,g)&=\sqrt v\int T_u(f,g,z)\,dB_u(z)
                  -v\int C_u(f,z)C_u(g,z)\,dz\,du .                \tag{2}
 \end{split}
$$

## 随机核的界

以下在一个固定紧时间区间，略去下标 $u$。令 $K(z-w)=E X(z)X(w)$，$D(z,w)=K(z-w)-C(z,w)$，并记
$$
       J_m(z)=\int (1+|z-y|)^m C(z,y)\,dy,\qquad J=J_0 .
$$
有可测核，满足
$$
 \begin{split}
     &0\le C\le K,\qquad 0\le E D(z,w)=E[M(z)M(w)]\le C_0,\\
     &|T(y,z,w)|^2\le 4 C(y,z)C(y,w) D(z,w),\\
     &\underset{z}{\operatorname{ess\,sup}}\
          E[|M(z)|^q+J_m(z)^q]\le C_{m,q}\qquad(1\le q<\infty).
 \end{split}                                                       \tag{3}
$$
估计在每组固定时间和几乎处处空间坐标成立。第一行、第三行用[逆后验谱稿 (3)–(4) 与 (5) 前的局部四阶界](../fisher/precision.md)。其单站均值证明用指数鞅，故同时给任意固定高矩。也可先对平均窗用 Jensen，再用近似单位取出 $M$ 的 $L^q$ 密度。$J_m$ 的高矩只须将该稿的二次论证改为 $q$ 次。在每个远环带上用 $K$ 给确定的多项式上盖，乘该带平均质量的任意幂衰减，再对 $q$ 次根求和。平移不变给空间本质一致界。$D$ 的期望等式来自总协方差。

第二行对非负三窗的版本由[任意实场三阶 (6)](../../20261211-ising-c4-09/third.md)得到，先在格上对给定实报告使用，再取固定盒及全空间极限。因格胞信号各坐标平方确定，后验只含实场。共用可数个非负有理矩形窗后可取出核。具体地，在任意固定紧盒上，三窗矩形值由三份零场二点乘积平方根的窗版本上盖。把每一变量按二幂格细分，三线性表的胞均值构成沿空间网格的鞅，二次范数平方上盖于
$$
        4\int_{Q^3} K_h(y,z)K_h(y,w)K_h(z,w)\,dy\,dz\,dw
                          \le 4\|K\|_{L^2(Q^2)}^3 .
$$
$K_h$ 是矩形平均，末步用三次 Hilbert–Schmidt 乘积的迹界。故有 $L^2$ 极限核，沿网格微分即得 (3)。密度先和所有固定测试配对，再取可测版本即可。

## 单行的时间连续性

定义平面波 $e_p(y)=e^{ip\cdot y}$，不把它当作有限方差磁窗。令
$$
          S_u(z,p)=\int C_u(z,y)e_p(y)\,dy,\qquad
          V_u(z,w;p)=\int T_u(y,z,w)e_p(y)\,dy .
$$
设 $Q$ 为任一有界立方。则按照 (2) 有下列三组在 $L^2(Q,dz)$ 中的随机微分，噪声系数在 $L^2(\Pr\times Q\times\mathbb R^3,d\Pr\,dz\,dw)$ 随 $u$ 连续，漂移在 $L^2(\Pr\times Q)$ 局部一致有界。这里只写 $M_u$、$S_u$，$C_u(z,g)$ 对固定紧窗的式子把后式中的 $e_p$ 换成 $g$ 即可。
$$
 \boxed{\begin{aligned}
    dM_u(z)&=\sqrt v\int C_u(z,w)\,dB_u(w),\\
    dS_u(z,p)&=\sqrt v\int V_u(z,w;p)\,dB_u(w)
                      -v\int C_u(z,w)S_u(w,p)\,dw\,du .
 \end{aligned}}                                                     \tag{4}
$$
对 $C_u(z,g)$，噪声系数为 $\sqrt v\,T_u(z,g,w)$。

给出连续性和取极限的细节。在紧空间区域内，一至三阶非中心条件矩核在固定时刻都有二次界，由 (3) 及 $K$ 的局部平方可积性。它们在更早的时刻恰为对这些核求 $L^2$ 值条件期望，先用张量测试和塔式，再用可分性。白噪声过去过滤上的平方可积鞅在二次范数下连续，例如先对有限个白噪声线性坐标的多项式证明，再按二次逼近。因此这些核随时间二次连续。中心化时 $M$ 的任意高矩和 $C\le K$ 给同样结论。具体地 $M$ 的差可在任意固定高阶空间插值至零。$C(y,z)$ 的差与 $M(w)$ 的乘积可先截断后者，再用 $4K(y-z)^2$ 与 $M(w)$ 的一致高矩控制尾。

对空间尾部，(3) 的第二行换序后给出
$$
 \begin{aligned}
 \left|\int_{A} T(y,z,w)e_p(y)\,dy\right|^2
     &\le 4 C(z,w)
            \left(\int_A\sqrt{C(z,y)K(w-y)}\,dy\right)^2\\
     &\le C_* C(z,w)
                  \int_A(1+|z-y|)^4 C(z,y)\,dy .                    \tag{5}
 \end{aligned}
$$
最后一步因 $\int (1+|z-y|)^{-4} K(w-y)dy$ 一致有界。取 $A$ 为全空间证明 $V$ 所需的二次界，取为 $Q$ 的大邻域外部，用更高 $J_m$ 得其截断误差任意幂小。积分变量 $w$ 的远尾也由同一估计及 $J_m$ 控制。故紧区域的二次连续性传给整个噪声系数。漂移项由 $\int C(z,w)J(w)dw$ 上盖。其近处二次界用 $C\le K$ 及 Minkowski，远环带上再对 $C$ 的高矩使用 $C^q\le K^{q-1}C$ 和 $E C$ 的任意阶位移矩。具体地远环带 $L\le|w-z|<2L$ 的二次根范数至多
$$
 C\int_{\text{带}} (E C(z,w)^4)^{1/4}\,dw
           \le C L^{9/4}\left(\int_{\text{带}}E C(z,w)\,dw\right)^{1/4},
$$
取任意大位移矩即可。以上论证允许在 (2) 中以有界紧支截断逼近 $e_p$，再用 $L^2$ 值的随机积分和稠密空间测试给出 (4)。

## 两种短点收缩

取紧支非负光滑偶概率核 $\phi$，$\phi_{h,x}(y)=h^{-3}\phi((y-x)/h)$。固定 $u,p$ 及任意实光滑紧支 $b$，在任意有界 $Q$ 上有
$$
 \boxed{\begin{aligned}
 &\int \phi_{h,x}(z)\!\int \phi_{h,x}(w)V_u(z,w;p)\,dw\,dx
          \ \rightharpoonup\ -2 M_u(z)S_u(z,p)
                              &&\text{于 }L^{4/3}(\Pr\times Q),\\
 &\int b(x) T_u(z,\phi_{h,x},\phi_{h,x})\,dx
          \ \rightharpoonup\ -2\int b(x) C_u(z,x)M_u(x)\,dx
                              &&\text{于 }L^2(\Pr\times Q).
 \end{aligned}}                                                     \tag{6}
$$
这两式允许在极限后识别任意依赖共同白噪声的有界随机测试乘子。

先在一枚固定的普通紧窗 $g$ 上计算。由三阶中心化恒等式，
$$
 \begin{split}
 \int b(x)T(g,\phi_{h,x},\phi_{h,x})\,dx
     &=\operatorname{Cov}_u(X(g),U_h)
          -2\int b(x) M(\phi_{h,x})C(g,\phi_{h,x})\,dx,\\
 U_h&=\int b(x)\big[X(\phi_{h,x})^2-E X(\phi_{h,x})^2\big]dx .
 \end{split}                                                       \tag{7}
$$
由[短点对 (4)](../../20261211-tangent-uniqueness/entropy/recovery.md)有 $\|U_h\|_2\to0$。故第一项在一次范数中消失，第二项按卷积逼近趋于 $-2\int b(x)M(x)C(g,x)dx$。即使乘依赖整个联合构造的有界随机数也可取期望。

对 (6) 第二行，用 (3) 及 $C\le K$，$T(z,y,w)$ 的概率二次范数至多 $C\sqrt{K(z-y)K(z-w)}$。积分对两枚磨光窗再对 $x$ 求积，利用几何平均不超过算术平均及 $K$ 局部可积，得左侧的二次上盖。固定测试的 (7) 与张量稠密性给所述弱收敛。

对第一行，用 (3) 的原排列及 Cauchy，有
$$
    |V(z,w;p)|\le 2\sqrt{J(z)J(w)D(z,w)} .
$$
由 $J$ 的高矩和 $E D\le C_0$，概率 $4/3$ 次范数一致有界，故左侧有同阶上盖。将左侧用普通空间窗 $b(z)$ 测试，换成 $b(x)$ 时在一次范数上只费 $O_b(h)$。再将 $e_p$ 截到大盒，所付误差在 $h$ 上一致趋零。确实，只需把上式两个 $J$ 都换成所截尾部，且 (3) 给任意幂余量。固定截断时即为 (7)，再去掉截断即可。矩形截断可用光滑截断实现。结合张量稠密性即得第一行。
