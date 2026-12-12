# 选中动量的解析密度和楔表示的正规性

使用[带标签空间](module.md) 和[计数稿 (4)](leibniz.md#正规性和矩阵元) 的候选输入。取 $\Delta=\Delta_{\mathcal N,\Omega}$，$B=-(2\pi)^{-1}\log\Delta$，$\beta_s=\operatorname{Ad}e^{isB}$，$e^{isB} b e^{-isB}=e^s b$。本页证明按 $L_*$ 单独分解时，几乎处处的两份表示在**整个**相应楔代数上都正规。单纯分解一份正规表示不能直接得到这个结论。用到实极点在四分之一模时间后成为光滑核。

## 光滑输入

取 $C,D\in\mathcal N'$，先用 $b$ 的负时间和横向平移作紧支光滑卷积，再以实推进的 Gaussian 核作卷积。可取任意有限线性组合和乘积、伴随。它们都对推进整解析，记
$$
           C_-=\beta_{-i\pi/2}(C),\qquad C_+=\beta_{i\pi/2}(C).
$$
任一闭水平条带上复推进后的算子及其与 $b$ 的一次对易子在实部的紧段有界，实部无界时对易子模至多为常数乘 $e^{|\Re s|}$。由 Gaussian 卷积和推进缩放关系直接得到。特别 $C_\pm\Omega\in\operatorname{Dom}b$。横向平移生成元 $k$ 与推进交换，其有限次对易子也有界。用相反时间的 $b$ 平移对 $\mathcal N$ 作同样选择。

上述 $C\Omega$ 在 $\operatorname{Dom}\sqrt S$ 中图稠密。先用[计数稿末节](leibniz.md#正规性和矩阵元) 的单侧光滑逼近，横移在 $\operatorname{Dom} b$ 中图连续，最后趋于单位的 Gaussian 推进卷积在同一图中收敛。因为 $S\le C_f b$，所得族足够。

## 四分之一模旋转

用[Schur 稿 (1)](schur.md) 的 $F=S-iG$ 和固定的 $I,\varphi$，在实正轴上 $F^*$ 对应于每个 $l_y$ 取 $i\,\overline{h_\varphi(l_y)}$ 的和。对 $\Im z<0$，其解析延拓用 $i\overline{h_\varphi(\bar z)}$。令
$$
        R_\lambda(I)=\frac2\pi\sum_{y\in I}
                         \frac{l_y}{\lambda^2+l_y^2},\qquad
        R_\varphi(I)=\int_0^\infty
                               \varphi(\lambda)R_\lambda(I)\,d\lambda .
$$
有向量等式
$$
              \Delta^{-1/4} F^* C\Omega=R_\varphi(I) C_-\Omega .
                                                                    \tag{1}
$$
确实在实推进参数 $s$，左侧对应的被推进向量是
$$
        e^{isB}F^* C\Omega
             =\left(\sum_{y\in I}
                      i\overline{h_\varphi(e^s l_y)}\right)
                                             \beta_s(C)\Omega .
$$
复参数取 $-\pi/2\le\Im s\le0$，和号内改用上述下半平面延拓在 $e^s l_y$ 处的值。该函数在下半平面绝对值至多 $C_\varphi |z|$，由零邻域解析、有界光滑边值的 Cauchy 积分和远处衰减。故算子和按 $\operatorname{Dom} b$ 有 $C_\varphi e^{\Re s}b$ 的上盖，给出图连续的向量延拓。把 $B$ 谱压到任一有界带，按边界解析唯一性该延拓等于相应的复推进。再穷尽带得到闭算子 (1)。在 $z=-i l_y$ 时，(1) 的实核由 $i(-i)=1$ 给出。另对 $A\in\mathcal N$，
$$
            \Delta^{1/4}D A\Omega=D_+\,\Delta^{1/4} A\Omega.
$$
这里 $\|\Delta^{1/4} A\Omega\|\le\|A\|$，而 $D$ 整解析，故右端是实推进向量的相应条带延拓，按同一有界谱带论证。乘积 $D^*C$ 可直接用 (1)。

定义
$$
         T_\lambda^I(C,D;A)=
               \langle R_\lambda(I) C_-\Omega,
                                      D_+\Delta^{1/4}A\Omega\rangle .
$$
内积右槽线性。对固定 $C,D$，这是 $A$ 上的正规泛函。事实上 $\Delta^{1/4}A\Omega$ 的任一弱配对可先用 $\operatorname{Dom}\Delta^{1/4}$ 中的测试向量逼近，再把幂移到测试上，误差由 $\|A\|$ 支付。$\lambda>0$ 时它在预对偶范数中实解析，且对紧段有统一上盖。因为 $\lambda$ 在右半平面紧集上时，核及其每阶导数都由常数乘 $l_y$ 上盖，$C_-\Omega\in\operatorname{Dom} b$。首槽的复共轭不影响实解析性。

## 标记谱的解析密度

设 $A\in\mathcal N$ 任意，写
$$
 \begin{aligned}
       J_\lambda^I(C,D;A)
            =\tfrac12\Big(&T_\lambda^I(C,D;A)
                       +\overline{T_\lambda^I(D,C;A^*)}\\
                       &-T_\lambda^I(D^*C,1;A)\Big).
 \end{aligned}                                                       \tag{2}
$$
在[计数稿 (4)](leibniz.md#正规性和矩阵元) 第一项用 $AD=DA$ 及 (1)，第二项先取共轭并用 $A^*C=CA^*$，第三项直接用 (1)，得到
$$
         \langle\delta C\Omega,\pi(A)\delta D\Omega\rangle
               =\int_0^\infty\varphi(\lambda)
                              J_\lambda^I(C,D;A)\,d\lambda .
$$
更一般地，任意 Borel 集 $I_0\subset I$、任意有界 Borel 函数 $h$ 都有
$$
 \boxed{\displaystyle
   \langle\delta C\Omega,\mathbf1_{I_0}(Y_*) h(L_*)\,
                          \pi(A)\delta D\Omega\rangle
     =\int_0^\infty\varphi(\lambda)h(\lambda)
                              J_\lambda^{I_0}(C,D;A)\,d\lambda .}  \tag{3}
$$
对连续标签函数，按[细分构造](module.md#同时分辨位置和动量) 对各小格先用 (2)，再乘代表点的数并相加即可。具体在每个 $T$ 中，替换成精确标签函数值的误差按 $b C_-\Omega$ 范数、$\|D_+\|\|A\|$ 及标签的一致连续模控制，因核为非负、$\sum l_y\le b$。因此对连续函数积分恒等。右端对应的矩阵元是有限复测度，因为 $y$ 的谱和按 $C_\lambda b$ 上盖，故由测度唯一性得 Borel 版本。对相反楔使用其模群和 $F^*$ 即得同式，两个四分之一推进的符号对调。

当 $A\ge0,\ D=C$ 时，(2) 对每个 $\lambda>0$ 都非负。因为可选任意非负光滑紧谱窗，(2) 在正轴上连续。同一理由对有限矩阵层给完全正性所需的联合核。特别 $A=1$ 时，$C\Omega$ 的位置限在 $I$ 的动量计数测度有非负实解析密度。若非零，其在每个开动量段都有严格正质量。这里只对上节解析测试向量使用此结论。

## 按选中动量的单独分解

$\mathcal K$ 可分。两份表示分别正规，原两楔在可分空间上，故各自可取可数有界强星稠密表，配合 $\delta$ 图稠密表及可数标签函数表生成稠密空间。$L_*$ 的谱对 Lebesgue 测度绝对连续，由 (3) 及两份表示和标签对易得到。对 $L_*$ 作直积分分解。存在几乎处处定义的两份彼此交换的正规幺表示 $\pi_\lambda,\pi'_\lambda$，使对每个固定 $A\in\mathcal N,B_0\in\mathcal N'$，
$$
                 \pi(A)=\int^\oplus\pi_\lambda(A)\,d\lambda,
       \qquad \pi'(B_0)=\int^\oplus\pi'_\lambda(B_0)\,d\lambda .
                                                                    \tag{4}
$$

给出正规性的细节。在两楔各取可数有理复数 $*$-代数，其单位球经强星拓扑稠密于原单位球。可先用可数稠密表并对略大范数的有理近似作标量缩放。先同时分解这两份可数代数，逐纤维的 $*$-关系、交换关系和算子范数上盖在一个共同满测集成立。给 $\delta C\Omega$ 的 $C$ 也取可数个上述整解析输入，在相应图像中稠密。对这些 $C$ 的有理组合及可数左代数，(3) 同时成立。因此几乎每个非零纤维上，$\delta C\Omega$ 对可数左代数的正泛函均为 (2) 乘 $\varphi(\lambda)$，从而有正规延拓到 $\mathcal N$。

这些向量在逐纤维正规性检验中足够。乘连续位置标签及右代数元后，所得正泛函受原正泛函乘常数支配。再乘左代数元 $a$ 时在原泛函中取 $a^*(\,\cdot\,)a$ 即可。有限和用 Cauchy。因此对稠密的可数生成向量，任一有界强星趋零的左代数列在该纤维上强星趋零。取闭包后对所有纤维向量同样成立，即有从单位球的强星连续唯一延拓。更明确地，对固定原算子取一致有界的可数代数强星逼近，纤维中的序列在稠密生成向量上给双向强 Cauchy，且范数上盖仍成立。表示性由有界乘积的强星连续性得到。对正泛函的正规上盖也传到延拓，故表示正规。反向相同。纤维中所用生成向量的稠密性由全空间生成性取可数表后得到。最后对固定原算子有界强星逼近，使用全空间正规性和逐纤维正规性，即核对 (4)。两份表示的交换关系由延拓保持。

这里先只分解动量，保持位置积分。若同时按位置分解，(2) 的 $R_\lambda(I)$ 变为横向点密度，$\|\Delta^{1/4}A\Omega\|\le\|A\|$ 单独不足以对这一点值给全楔的正规性。
