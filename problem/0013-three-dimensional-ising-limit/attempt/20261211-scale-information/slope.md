# 最优分配耦合强度与逆压强斜率的平方

ising-c4-04，Lacia。沿用 [双层极限 (3)–(4)](gradient/layer.md)、[严格夹角 (1)](gradient/angle.md)、[单位压强 (5)–(6)](gradient/flow.md) 与 [反向伸缩 (5)–(7)](gradient/slice.md) 的候选输入。仅考虑题定模型的实际磁切线及其正单位。本页不假定双层热力学压强可微，也不要求伸缩不变测度有限。前几篇没有对 Cauchy 比较中两侧的耦合强度优化。优化后，归一两层的夹角分成有界的二次余项和一个确定的正测度。压强有角点时，后一项可以含奇异质量。

## 记号

把每一条实际磁切线取到 $P_X(1)=1$，其中 $P_X(t)=P(X,X;t)$，$P(X,Y;t)$ 是两份独立信号以强度 $t$ 耦合时的单位体积对数配分。归一化后的紧集记为 $\mathcal K$。置
$$
 F_X(z)=P_X(e^z),\qquad
 \rho_X(u)=\log P_X^{-1}(e^u),\qquad
 U_s X=e^{3s/2}X(e^s\,\cdot),\qquad
 \sigma_s X=e^{\rho_X(-3s)/2}U_s X .
$$
$P_X$ 在正轴严格递增且凸，$P_X(0)=0$，$F_X(0)=1$，而 $\rho_X(0)=0$。用实数 $H_h(X)$、$D_h(X)$ 分别表示使下列两式成立的对数耦合强度，
$$
       P(U_hX,U_{-h}X;e^{H_h})=1,\qquad
       P(\sigma_h X,\sigma_{-h} X;e^{D_h})=1 .
$$
由已有结果，
$$
 \begin{aligned}
  H_h(X)&=D_h(X)+\tfrac12\big(\rho_X(-3h)+\rho_X(3h)\big),\\
  |H_h(X)|&\le C h^2,\qquad D_h(X)\ge0\qquad(|h|\le1),\\
  \rho_{\sigma_s X}(u)&=\rho_X(u-3s)-\rho_X(-3s).
 \end{aligned}                                                       \tag{1}
$$
第二行没有给出 $D_h$ 的逐点二阶上盖。令 $K_h(X)$ 为唯一实数，使
$$
  \inf_{v\in\mathbb R}
     \frac{e^{3h}F_X(K_h+v)+e^{-3h}F_X(K_h-v)}{2}=1.              \tag{2}
$$

取 $\mathcal K$ 中任意伸缩不变开集 $\mathcal U$ 和其上任意伸缩不变正 Radon 测度 $\mu$，容许 $\mathcal U=\mathcal K$。用 $\partial$ 记沿 $\sigma$ 的导数，以连续紧支且沿流有连续一阶导数的实函数为测试。令
$$
       g(X)=\rho'_X(0+),\qquad
       T=\partial g,\quad
       \langle T,\phi\rangle=-\int g\,\partial\phi\,d\mu,\qquad
       m=g\mu+T/3 .
$$

## 结论

$T$ 是局部有限有号测度，$m\ge g^2\mu$，且有一致的 $0<c\le g\le1$。令
$$
 R_h(X)=H_h(X)-K_h(X).
$$
则 $0\le R_h(X)\le C h^2$，且在 $\mathcal U$ 上对连续紧支测试有
$$
 \boxed{\quad \frac{D_h}{h^2}\,\mu
     -\frac{R_h}{h^2}\,\mu
       \ \longrightarrow\
             \frac12\left(\frac{dT}{dm}\right)^2\,m .
           \quad}                                                   \tag{3}
$$
左边两项的差本身也为正测度。$T$ 在 $\mu$ 奇异部分非负，(3) 右端在这部分恰为 $\tfrac32 T_{\rm sing}$。因此在任一紧支非负测试下，夹角的二次量至少要支付这份斜率变化。若在某一列 $h\downarrow0$ 有
$$
                 \liminf\int_{\mathcal U}D_h h^{-2}\,d\mu=0,        \tag{4}
$$
则在 $\operatorname{supp}\mu$ 上每一枚 $X$ 都满足
$$
                    P_X(t)=t^{q_X}\qquad(t>0)
                                                                    \tag{5}
$$
且 $q_X$ 沿该条轨道不变。这里只得到双层压强的幂律，未由此断言磁场有尺度律。

## 优化 Cauchy 的精确界

固定 $X$，本节略去下标。记 (2) 左侧把 $K_h$ 换成 $z$ 后为 $Q_h(z)$。对任意实数 $v$，把两份报告密度中的信号振幅分别取到 $e^{(z+v)/2}$ 和 $e^{(z-v)/2}$，两者的乘积不变。先对有限盒用 Cauchy，再取热力学极限，得
$$
              P(U_h X,U_{-h}X;e^z)\le Q_h(z).
$$
因 $P$ 严格递增凸且从零开始，$F$ 在实轴严格凸，(2) 的最小点存在且唯一。对 $h\ge0$，最小点一定在 $[-3h,0]$。确实 $v=0$ 处右导数非负，$v=-3h$ 处左导数非正，后者由
$$
     e^{3h} F'_-(z-3h)=e^z P'_-(e^{z-3h})
           \le e^z P'_+(e^{z+3h})=e^{-3h} F'_+(z+3h)
$$
得到。负 $h$ 用对称性。$Q_h$ 因而连续、严格递增，在负、正无穷分别趋零、无穷。另有
$$
       \cosh(3h)\,P(e^z/\cosh(3h))
               \le Q_h(z)\le \cosh(3h)\,P(e^z).                   \tag{6}
$$
下界用 $P$ 的凸性和 $\cosh(3h+v)\ge1$，上界取 $v=0$。由 (6) 及 $P(1)=1$ 得 $|K_h|\le\log\cosh(3h)$。例如在 $z=\log\cosh(3h)$ 左端至少一，在 $z=-\log\cosh(3h)$ 右端至多一。故 $0\le R_h\le C h^2$。

取 $z_0=\tfrac12(\rho(-3h)+\rho(3h))$，在 (2) 中选 $v=\tfrac12(\rho(-3h)-\rho(3h))$，则 $Q_h(z_0)\le1$，从而 $z_0\le K_h$。于是
$$
        0\le R_h\le D_h,\qquad D_h-R_h=K_h-z_0 .                    \tag{7}
$$
这是所需的逐点次序。由严格夹角，$R_h=0$ 当且仅当 $\sigma_h X=\sigma_{-h}X$。正向在 (2) 的最小点上应用严格夹角，反向由 (1) 与 (7) 得到。

## 轨道上的二阶测度

把 $f=P_X^{-1}$ 视为正轴上的凹函数。因 $f(1)=1$，$g$ 为 $f$ 在一处的右导数。压强在一的右导数至少为一，且至多为 $P_X(2)-1$，这个上盖由紧性一致有限，故 $0<c\le g\le1$。对任意 $u$，
$$
       \rho'_X(u+)=g(\sigma_{-u/3}X),\qquad
       \rho''_X\le(\rho'_X-(\rho'_X)^2)\,du .                       \tag{8}
$$
前式由 (1)。后式是 $u\mapsto\log f(e^u)$ 的分布导数，可先对 $f$ 在任一正紧区间内部用一维正磨光核卷积，保持凹性，取极限时一阶导数有界且几乎处处收敛。特别地，沿任一轨道，$s\mapsto g(\sigma_s X)$ 在长度一的区间上有一致有界的总变差，其导数测度至少为 $-3(g-g^2)\,ds$。上盖只要求总变差，由负部上界和端点有界即得。

说明这些一维公式如何用于 $\mu$，以免假定轨道空间有好的整体截面。取非负光滑紧支函数 $\eta$，$\int\eta=1$。对 $T$ 的测试先用不变性插入 $\int\eta(s)\,ds$ 并沿轨道积分分部，得到
$$
     T(\phi)=\int_{\mathcal U}d\mu(X)
              \int\eta(s)\phi(\sigma_s X)\,d_s g(\sigma_s X) .
$$
含 $\eta'$ 的一项由不变性消去。紧支随有限时间流过的并仍紧，由一致总变差上盖知该式给局部有限有号测度。各一维下界给 $m\ge g^2\mu$。一维导数的绝对连续部分和奇异部分亦分别给 $T$ 关于 $\mu$ 的对应两部分。具体地，在每条轨道上，取正测度 $d_s g+3\,ds$ 相对于 $ds$ 的对称区间密度为无穷大的点集。它承载奇异部分，Lebesgue 长度为零，这是直线上的测度微分定理。该集合按 $\sigma_s$ 平移相容，能用可数有理半径取上极限定义为 Borel 条件。由不变性和 Fubini，所对应的 $X$ 集合为 $\mu$ 零测集。故不会因轨道平均把奇异质量变成绝对连续质量。若写 $m=m_a\mu+m_{\rm sing}$，则
$$
                 m_a(X)=g(X)-\rho''_X(0)
                      \qquad\mu\text{ 几乎处处}.                    \tag{9}
$$
这里的二阶导数是右一阶导数在零处的普通导数，存在性用单调函数几乎处处可微及不变性。

## 精确极限

在上述满测集上令 $E=F_X'(0)$、$V=F_X''(0)$。一阶导数可按右导数取，二阶按二次展开理解。由 $\rho'_X(0)>0$ 的逆函数展开及 (8)，
$$
           E=1/g,\qquad V=m_a/g^3,\qquad V\ge E .
$$
因 $K_h=O(h^2)$，对 $|v|\le3|h|$，(2) 取下确界前的量一致等于
$$
           1+E K_h+\tfrac92 h^2+3h E v+\tfrac12 V v^2+o_X(h^2).
$$
二次式的最小点 $-3h E/V$ 在允许区间，故
$$
       K_h/h^2\longrightarrow
             \tfrac92(E/V-1/E)
               =\tfrac92(g^2/m_a-g) .                             \tag{10}
$$
由 (6) 其左端一致有界，可以在紧集上配对后取极限。

另一方面，由 (8)
$$
        z_0=\tfrac32\int_0^h
                  \big(g(\sigma_{-s}X)-g(\sigma_sX)\big)\,ds .
$$
故 $z_0\,\mu/h^2\to-\tfrac32 T$。先用沿流光滑的紧支函数及不变性即知，任一紧集上左端的总变差由该集向两侧扩一个单位时间后 $|T|$ 的质量乘常数上盖。此界也可直接把一阶差写成 $T$ 沿流的积分。以轨道磨光逼近连续紧支函数即可。合并 (7)、(10)，绝对连续部分的极限密度为
$$
        \tfrac92(g^2/m_a-g)+\tfrac92(m_a-g)
                 =\tfrac92(m_a-g)^2/m_a .
$$
奇异部分为 $\tfrac32 T_{\rm sing}$。因 $T=3(m-g\mu)$，二者正好合为 (3) 右端。

若有 (4)，用 (3) 对任意紧支非负测试，即得 $T=0$。对每个固定 $s$，由沿流积分得 $g\circ\sigma_s=g$ 在 $\mu$ 下几乎处处成立。再用 Fubini 得 $\mu$ 几乎每一条轨道上 $g$ 几乎处处恒定，故 (8) 积分给 $\rho_X(u)=g(X)u$ 对全部 $u$ 成立。$X\mapsto\rho_X(u)$ 连续，在一个非零的固定 $u$ 处读出这个常数，取可数稠密 $u$ 后由连续性推出整个支撑上的 (5)。

## 尚缺的量

[07 端的轨道测度 (1)–(2)](../20261211-ising-c4-07-radial-comparison/orbit/average.md) 在 C 失败的假设下给出可用的候选 $\mu$。本页可以定位 $D_h/h^2$ 在斜率有跳跃时的集中，也可以把检验改成已扣除最优剂量效应的 $R_h/h^2$。后一量逐点有界，但仅由逐点有界不能推出零。尚缺 (4) 或对 $R_h$ 的有效上盖，及足以从相应无穷小夹角恢复全部场律的论证。文内已逐项复核 (7) 的不等号、(9) 的奇异部分和 (10) 的系数，未核验各上游的完整证明。
