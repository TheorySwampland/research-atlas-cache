# 给一阶表示保留物理谱和选中标签

使用[计数的算子实现 (3)–(4)](leibniz.md)和[内相位弱极限 (3)](schur.md)。本页构造一份带额外谱坐标的空间，下一页[实极点共振](resonance.md)在该空间证明光向动量减去选中原子后仍非负。以下是固定切线上的候选论证。

## 固定权及目标

固定有界区间 $I$ 和非零非负 $\varphi\in C_c^\infty(0,\infty)$，用
$$
    f(y,l)=\mathbf1_I(y)\varphi(l),\qquad
    K=\overline I\times\operatorname{supp}\varphi,\qquad
    S=m(f),\qquad 0<d\le l\le D_0\quad((y,l)\in K).
$$
允许 $S=0$，此时下面空间取零。令 $\pi,\pi',\delta,\mathcal K$ 为[计数稿 (3)](leibniz.md#一阶的算子实现) 的一份实现，以下构造使它另有下述性质。

* 在 $\mathcal K$ 上有支在 $K$ 中的交换标签 $(Y_*,L_*)$，与两份表示对易。它用计数而非质量作标记，有
$$
       \langle\delta\xi,h(Y_*,L_*)\delta\eta\rangle
                          =\langle\xi,m(f h)\eta\rangle              \tag{1}
$$
对任意有界 Borel 函数 $h$ 成立，右侧按型解释，$\xi,\eta\in\operatorname{Dom}\sqrt S$。
* 每个固定真空且使 $\mathcal N$ 向内的酉 $V$，若与共同谱的全部动量和原子读数强交换，则有提升酉 $\widetilde V$ 与标签对易，
$$
 \begin{aligned}
    \widetilde V\delta\xi&=\delta V\xi,\\
    \widetilde V\pi(A)\widetilde V^*&=\pi(VAV^*)\qquad(A\in\mathcal N),\\
    \widetilde V^*\pi'(B)\widetilde V&=\pi'(V^* B V)
                                             \qquad(B\in\mathcal N').
 \end{aligned}                                                       \tag{2}
$$
这些提升保留酉乘法和强连续性，后一项在向内的酉及其仍向内的酉极限上使用。特别光向平移和每个非负有界剖面的正向酉群有强连续提升。
* 提升还可以和物理谱的**逐坐标**表示一起实现。这里暂在包含 $\mathcal K$ 的更大 Hilbert 空间工作，物理谱的有界函数 $Z$ 逐坐标作用记作 $\widehat Z$。它们保留算子序、乘法、共轭和范数上盖，未断言对不连续函数均保持 $\mathcal K$。在 $\mathcal K$ 中的提升满足 $\widetilde V=\widehat V|_{\mathcal K}$。$Z$ 若为有界共同谱乘子，有
$$
                       \widehat Z\delta\xi=\delta Z\xi .            \tag{3}
$$

## 把单个 Stinespring 空间放进物理空间超积

先按[Schur 乘子 (3)](schur.md#先在光向动量上半平面作逼近) 对一个固定 $t>0$ 和固定的紧谱窗取向内酉 $U_j$，弱收敛到 $e^{-tF}$。对 $A\in\mathcal N$，$\operatorname{Ad}U_j(A)$ 弱收敛到 $\Phi_t(A)$，因为所有有界弱聚点的真空向量相同，$\Omega$ 对楔分离。将[计数稿 Stinespring 空间](leibniz.md#一阶的算子实现)按下式等距嵌入物理 Hilbert 空间的超积，
$$
             A\otimes\xi\longmapsto [U_j A U_j^*\xi]_j .            \tag{4}
$$
内积公式由 $\operatorname{Ad}U_j(A^* C)$ 的弱极限立即得到。左表示为逐坐标 $\operatorname{Ad}U_j(A)$，右表示为逐坐标 $B\in\mathcal N'$。两等距映射 $U_t,W_t$ 分别对应于 $[U_j\xi]_j,[\xi]_j$，故
$$
                   \delta_t\xi=[(U_j-1)\xi/\sqrt{2t}]_j .
$$
共同谱乘子与 $U_j$ 交换，因而已经逐坐标交织此 $\delta_t$。此外对所述向内酉 $V$，在整个超积上用物理 $V$ 逐坐标作用，因 $[V,U_j]=0$，有 (2) 的两条表示共轭。此处没有把 $\Phi_t$ 误作乘法同态。

现在令 $t\downarrow0$ 按[算子实现](leibniz.md#一阶的算子实现)取第二次超积，在 $\operatorname{Dom}b$ 上定义 $\delta$ 再作闭延拓。保留整个较大空间上的逐坐标表示。对共同谱乘子 $Z$，$\|Z\|$ 上盖使 (3) 可沿 $\sqrt S$ 的图逼近传递。即便在较大空间中，(2) 后两式作为逐坐标的共轭关系也仍成立。

## 同时分辨位置和动量

对每个 $\rho>0$，将 $I$ 划成直径至多 $\rho$ 的有限 Borel 区间。在 $\operatorname{supp}\varphi$ 上选直径至多 $\rho$ 的有限区间覆盖和从属的光滑非负单位分解。相乘得
$$
          f=\sum_j f_j,\qquad
          f_j(y,l)=\mathbf1_{I_j}(y)\varphi_j(l),
$$
每片支在直径至多 $2\rho$ 的标签格中。动量方向允许相邻小格重叠，位置方向取不交划分。对每片作上一节两次超积的构造，以下角标 $j$ 改指这一分片。将各片的结果作有限直和，
$$
         \delta^{(\rho)}\xi=\bigoplus_j\delta_j\xi,\qquad
         \pi^{(\rho)}(A)=\bigoplus_j\pi_j(A)
$$
以及右表示和物理乘子同样。对每个非空分片选一个标签代表 $(y_j,l_j)\in K$，取该点的函数值作直和上的标量乘子。令 $\rho\to0$ 再作超积。所得标签函数的表示先取在 $C(K)$ 上，故有谱测度，记两坐标为 $Y_*,L_*$。因为算子范数误差至多为紧集上的连续模，(1) 对连续函数成立，再由测度唯一性给全部有界 Borel 函数。对有界 Borel 函数，(1) 用的是谱延拓，未把任意不连续函数在代表点取值的超极限认作同一延拓。

在此大空间取由 $\delta(\operatorname{Dom}\sqrt S)$ 经两侧表示及连续标签函数生成的闭子空间 $\mathcal K$。它约化两侧表示和标签。两侧在 $\mathcal K$ 上仍正规。事实上[计数稿 (4)](leibniz.md#正规性和矩阵元) 对逐片求和时右侧只含 $F^*$ 的一次项，恰给原 $f$ 对应的同一 (4)，不依赖 $\rho$。同理对另一侧。乘任意连续标签函数后的正泛函受其范数平方乘原正规泛函支配，故正规性按该稿末节传到整个生成空间。Leibniz 等式在两端光滑时逐片成立，此后同样由正规性和图收敛传到一般输入。于是 (1)、(3) 和 (2) 的逐坐标共轭关系都具备。

## 单侧生成和酉限制

重要的是两份表示不需同时用于生成。令
$$
           \mathcal K_0=\overline{\operatorname{span}}
             \{h(Y_*,L_*)\delta\xi:
                 h\in C(K),\ \xi\in\operatorname{Dom}\sqrt S\}.
$$
则
$$
       \boxed{\quad
          \mathcal K=\overline{\pi(\mathcal N)\mathcal K_0}
                      =\overline{\pi'(\mathcal N')\mathcal K_0},
                \quad}                                             \tag{5}
$$
闭包内均取线性张成。确实在第一份表示生成的空间中，对两端 $b$ 光滑的 $A\in\mathcal N,B\in\mathcal N'$，有
$$
             \pi'(B)\delta(A\Omega)
                    =\delta(AB\Omega)-\pi(A)\delta(B\Omega).
$$
右侧已在该空间中。$A\Omega$ 对 $\sqrt S$ 图稠密，标签与两份表示对易，右侧表示正规，故该空间在 $\pi'(\mathcal N')$ 下也不变。反向相同。

由 (3)，$\widehat V$ 与其逆都保持 $\mathcal K_0$。$(2)$ 第二式的逐坐标版本和 (5) 第一种生成给 $\widehat V\mathcal K\subset\mathcal K$，第三式和第二种生成给 $\widehat V^*\mathcal K\subset\mathcal K$。因此得到 (2) 所需满酉。若 $V_n\to V$ 强收敛，$V_n,V$ 都是所述向内酉，则在 $\mathcal K_0$ 上由 (1)、(3) 直接有强收敛，用的是 $V_n$ 与 $\sqrt S$ 对易。在 $\pi(A)\mathcal K_0$ 上再用 $\operatorname{Ad}V_n(A)$ 的有界强星收敛及 $\pi$ 正规性，故在全 $\mathcal K$ 上强收敛。逆元也由酉性传递。上述结论不会把任意物理谱乘子的逐坐标表示自动变成正规表示。
