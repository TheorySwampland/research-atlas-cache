# 只在对数长度的算子线上取联络

Lacia，ising-c2-08。本页沿用[角中心短窗](window.md)、[负向角波](witness.md)、[有限步长](step.md)的候选物理上游，进一步放宽这三页的整体角条件。整份长度轴上的一阶配对与二阶几何导数，同期的[高角方向稿 (3)–(9)](../pencil/direction.md)也独立使用。这里采用该稿的实空间微分式和[分数阶图稿 (5)–(8)](../pencil/fraction.md#在有两次伸缩导数的波上取联络)的 Fourier 论证。本文另处理逐轨道选择的可变中心权和步长。

## 一份共同条件

写 $L=1+A,\ \mathcal V=\operatorname{Dom}\sqrt L,\ T=iC:\mathcal V\to\mathcal V^*$。先不要求 $C$ 在 $\mathcal V$ 上有算子代表。置
$$
   \mathcal D=\{u\in\operatorname{Dom} A:\ Tu\in\mathcal N\}.
$$
以下条件足够。存在某个有限整数 $p\ge0$ 和常数 $c$，使几乎每个实 $\xi$ 上有
$$
 \boxed{\quad
    u\in\mathcal V,\quad f=(A+(2-2i\xi)T)u\in\mathcal N
       \quad\Longrightarrow\quad
    u\in\mathcal D,\qquad
        \|Tu\|\le c(1+|\xi|)^p(\|f\|+\|u\|).
       \quad}                                                       \tag{1}
$$
这里 $f$ 从反对偶读，允许例外参数零集与 $u$ 无关。条件 (1) 涉及整份直积分。没有把它证明为一般正二次铅笔的自动性质。

采用 (1) 时，[短窗稿 (2)–(3)](window.md#结论)、[角波稿 (1)–(3)](witness.md#必要的角波)及[有限步长稿 (2)–(4)](step.md#步长与必要增长)仍成立。将三页里角测试的 $\operatorname{Dom} A$ 全换成 $\mathcal D$，将 $\bar C$ 换成 $C|_{\mathcal D}$ 的闭包。有限步长稿取自伴扩张时也只需扩张这份对称算子。没有额外沿用短窗稿末节关于全角图不变的推论。

说明闭包存在。取一枚满足 (1) 的 $\xi$，$\tau=2-2i\xi$。$A+\tau T$ 的型算子域正是 $\mathcal D$。将它加充分大的正常数，由 $|T[u]|\le\|u\|\sqrt{A[u]}$ 得在 $\mathcal V$ 上的强制型。其从 $\mathcal V$ 到 $\mathcal V^*$ 的逆连续，$\mathcal N$ 在 $\mathcal V^*$ 稠密，故 $\mathcal D$ 在 $\mathcal V$ 稠密。$C|_{\mathcal D}$ 为底空间中稠密定义的对称算子。

特别，以下更易表达的角图条件蕴含 (1)，
$$
     C:\operatorname{Dom} L^\theta\longrightarrow\mathcal N
        \text{ 有连续的算子代表},\qquad
                           1/2\le\theta<1 .                        \tag{2}
$$
这时 $\mathcal D=\operatorname{Dom} A$。对每个 $\tau$，因 $\|T(L+\omega)^{-1}\|\le C(1+\omega)^{\theta-1}$，将 $A+\tau T$ 加一充分大常数后从 $\operatorname{Dom} A$ 到 $\mathcal N$ 满射，Neumann 级数即可。与强制型的解比较，得算子域确为 $\operatorname{Dom} A$。再用
$$
         \|Lu\|\le\|f\|+\|u\|
               +c|\tau|\,\|Lu\|^\theta\|u\|^{1-\theta}
$$
吸收一半 $\|Lu\|$，得 (1)，可取 $p=\lceil\theta/(1-\theta)\rceil$。这里只对每个固定的 $\theta$ 使用，未取临界端点。

## 增加光向导数

取 $m_*=p+4$。在上述三稿中均改取
$$
       y_R=(\partial_b^{m_*}X_1)
                      \tau_R(\partial_b^{m_*}X_2)\Omega,\qquad
       z_R=b^{m_*+1} y_R .
$$
允许有限和。见证角波和中心权的记号仍照原稿。固定单簇的居中偶向量近似也可要求 $m_*$ 份导数，见[同楔稿末节](../charge/side.md#从总光向导数取回单簇)。因此最后读出压力时总 $b^{2m_*+3}$ 及每簇的 $m_*$ 次导数均可撤去。

考虑单簇或固定 $R$ 的乘积波 $z$，已有总 $b^{m_*}$ 的预乘，允许任意固定平移多项式及沿流光滑的紧中心权。由[分数阶图稿的导数展开](../pencil/fraction.md#光向导数的数目)，对 $0\le j\le p+2$，
$$
               G_\lambda^j z,\qquad
               G_\lambda^j(\kappa H z)
                          \quad\text{均在底空间}.                   \tag{3}
$$
其中 $G_\lambda$ 在正长度为 $D_\lambda+1/2$。确实 $G_\lambda=k\partial_k+1/2-i D_{\rm geom}$，每个 $k\partial_k=-ikG/b$ 至多用去一份总 $b$，其余有限导数仍是平移多项式与各簇群微分，至多多出 $R$ 的固定幂。对第二个向量用伸缩协变将 $G_\lambda$ 移过 $\kappa$，变成 $\kappa(G_\lambda+2)$。在 $H z$ 上的群导数仍有同样的平移多项式展开。预乘还剩至少一份 $b$，$\|\kappa b\,w\|\le\|Q w\|$，右端由抛物线域和同楔乘积式给出。严谨地说，$\kappa$ 与伸缩的共轭关系在整个域上成立，若 $w,G_\lambda w$ 都在 $\kappa$ 域，则 $e^{sG_\lambda}w$ 在该域的图连续，且沿群积分 $G_\lambda w$ 还在图中成立。故可在图中求导，归纳即得所写的换位。(3) 只需逐输入有限，不要求对 $R$ 或中心权的高阶导数一致。

如分数阶图稿的 (6) 首式，$P_+ z$ 属于 $L^2(d\lambda;\mathcal V)$，$P_+$ 为正长度投影。取 $u=\mathcal F(P_+z),\ F=\mathcal F(P_+\kappa H z)$，$\mathcal F$ 为 $\lambda^{1/2}z(\lambda)$ 在 $x=\log\lambda$ 的酉 Fourier 变换。该稿 (7) 给
$$
            (A+(2-2i\xi)T)u=F-(\xi^2+2i\xi-1)u .
$$
由 (1)、(3)，$Tu\in L^2(d\xi;\mathcal N)$。投到 $L$ 的有界谱带后从 $\mathcal V^*$ 读取即知可测。反变换给 $P_+Tz$ 的底空间代表。与此同时，$P_+z$ 属于 $\bar C$ 的逐长度算子域，$\bar C P_+z=P_+Cz$。事实上 Fourier 侧的 $u(\xi)$ 几乎处处在 $\mathcal D$，且 $(u,Cu)$ 二次可积。闭图子空间在对数长度的酉 Fourier 变换下保持，故物理侧是闭包中的相同代表。这里没有要求第一行的 $F$ 另有对角能量的高阶正则性。

## 一致上盖只用两次中心导数

得到底空间代表后，[联络上盖 (7)–(10)](../charge/decay.md#检查零长度端)按分数阶图稿的证明逐项适用，给 $P_+ C_{\rm phys}z=P_+ C z$，零端保留物理联络。对含足够多份 $\partial_b$ 的单簇使用这一识别，再用[同楔乘积 (2)](../charge/product.md#几何伸缩与联络)，得[短窗稿 (4)–(5)](window.md#整条长度轴上的一阶配对)的全部结论。

令 $z=h z_R$。再对 $G_\lambda z$ 作展开。总 $b$ 仍有 $m_*$ 份，故有同一识别。在 $G_\lambda z_R$ 中，分别微分各簇所得算子仍含 $m_*$ 份 $\partial_b$，搬动簇距至多额外一阶 $R$。这些乘积的 $C_{\rm phys}$ 像仍受固定单簇像的逐中心上盖，见[短窗稿 (5)](window.md#整条长度轴上的一阶配对)。把 $G_\lambda$ 与 $C_{\rm phys}$ 各自对 $h$ 的微分也展开，得到
$$
      \|P_+ T G_\lambda z\|
                  \le C(1+R)\sqrt{B_*(h)},\qquad
      B_*(h)=\sum_{j=0}^2
          \left(\|\partial_\sigma^j h\|_m^2+
                      \|f_*\,\partial_\sigma^j h\|_m^2\right) .
                                                                    \tag{4}
$$
$f_*\in L^2(m)$ 取这些有限个固定单簇像所需的上盖之和。它与 $R,h$ 无关。[二阶中心分割 (6)–(7)](witness.md#选择窗的两阶求和)逐点给出相同的平方和界，故 $B_*$ 仍能对所有时刻、所有片求和。

在 $\lambda\sim R$ 的中带用[高角方向稿 (6)](../pencil/direction.md#两份伸缩导数和角图)，按 $\mathcal V^*$ 有
$$
      A z=\lambda^2 H z+
               (D_\lambda^2-D_\lambda+1/4)z+
                                      2T(D_\lambda-1/2) z .
$$
由 (4)、[二阶几何导数](witness.md#二阶导数的代价)及短窗稿 (5)，右侧在该带的二次范数至多 $C_{\delta,N} R^2\sqrt{B_*(h)}$。于是 $z(\lambda)\in\mathcal D$ 几乎处处，且 $v=\lambda^{-1/2}\eta(\lambda/R)z$ 满足
$$
 \begin{aligned}
    R^{-2}\int\|A v\|^2dx+R^2\int(\|v\|^2+\|Cv\|^2)\,dx
                  +\int A[v]\,dx\le C_{\delta,N}B_*(h).
 \end{aligned}
$$
中带的 $K$ 配对用[高角方向稿 (9)](../pencil/direction.md#只在真长度与簇距同阶的带上取角型)的分部，或按短窗稿用 $p=-i\partial_x$。后者所需的 $Tpv=pTv$ 在 $\mathcal V^*$ 先作弱微分，再由 (4) 识别为同一底空间向量。因此 (3) 中的高阶导数只用来判断域，所有最终的一致上盖都只用中心权的二阶导数。

最后核对[有限步长稿 (5)](step.md#联络像的一致逼近)。单簇用有 $m_*$ 份 $\partial_b$ 的单簇逼近，其 $C_{\rm phys}$ 像均有底空间代表。对拟逼近的乘积 $y$ 先用 $b^{m_*}y$，再在正紧 $b$ 带上除去 $b^{m_*}$，用 $\bar C$ 闭性去带。这样同样得到 $q_R,\bar C q_R$ 的逐中心共同上盖。中心权直接放在乘积第一簇，$[C_{\rm phys},h]=-i\dot h$ 仍成立。因此该稿 (6) 及其后的压力消项均可照用。

**边界。** (1) 是一条沿固定复直线的算子域和多项式增长要求。本文没有把 $\operatorname{Dom} A$ 上逐向量有一个联络代表当成 (1)，也没有从 $P_\xi\ge0$ 单独推出这份增长控制。
