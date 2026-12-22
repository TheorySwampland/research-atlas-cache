# 分次径向缝合的范围

本页单独回答 [cc9f507 的输入 II](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/cc9f50773060efcb7ea2f7845cab4495b26e9ac3/sidecar/regular-exceptional-symmetry/tex/radial.tex) 所引出的分析问题。[三点证明](proof.md)不调用本页任何四点性质。

**判读。** 应区分整个物理真空径向 Hilbert 空间 $\mathcal K$、原点处有限能量局域态的闭包 $\overline{\mathcal O}$ 和调和局域态的闭包 $\overline M$。在通常的径向量子化和全部有限范数能量本征态的态算符对应下，双球面论证所需的**积分后**配对可以精确地在 $\overline M$ 中完成，结果落在 $M$。没有必要断言每个未经积分的两插入态都在 $\overline{\mathcal O}$ 中。若额外要求后者，纯点谱完备性或包含相应分次算符的收敛 OPE 能保证这一点，单凭本征空间的代数直和与正性不能保证。

## 1　定义与文献范围

* [Rychkov §3.1.1、§3.1.3](https://arxiv.org/pdf/1601.05000#page=35) 解释分隔面两侧的态及其配对。[Simmons-Duffin §6.1–6.4](https://arxiv.org/pdf/1602.07982#page=27) 讨论由球内插入制备态，并在式 (80)–(83) 附近给出从径向能量本征态到局域算符的定义。这里的本征态指真空扇区中有限范数的实际本征向量，排除广义本征函数。
* [Pappadopulo 等第 25 页](https://arxiv.org/pdf/1208.6449v3#page=25) 明列能量本征态成基的假设。[Kravchuk–Qiao–Rychkov 的式 (3.11)–(3.19)](https://arxiv.org/pdf/2104.02090v2#page=20) 以欧氏 OPE 公理等为起点，其[脚注 21](https://arxiv.org/pdf/2104.02090v2#page=14) 限于玻色场。两篇都不能单独用来宣称已给出每个相互作用 ADE 理论含奇旁观态的完备性定理。
* 本页用幺正径向量子化的 Hilbert 空间定义，即球内插入词有正的反射核、球外插入经径向反射给出对偶配对，内球的径向演化由原理论的 $T(t)=t^H$ 实现，$0<t\le1$，$H\ge0$。用到严格分离的至多四个场的欧氏函数及其后裔光滑，满足原超共形分次 Ward 恒等式。四点分离正则性在此作为通常的物理相关函数性质，不能套用正文第 4.1 节只对三点成立的传递群论证。下文从这些输入推出所需的范数与极限，不预设两插入态可在中心本征态上展开。
* 若只给某个抽象反射正核的再生核空间，还须说明它所制备的态确实属于该理论的真空径向空间，以及其中所得的锐能量极限对应题设局域场。把任意核空间命名为物理空间不能代替该项识别。正文只对题设已经给定的局域态使用三点 Ward 作用，甚至不要求把从反射核新得到的态识别为局域场。

## 2　奇场、后裔和有限范数

把分隔球平移、正缩放到单位球。用普通正定 Hilbert 伴随，径向反射 $\Theta$ 反线性且

$$
 \Theta(F_1\cdots F_n)=(\Theta F_n)\cdots(\Theta F_1).
$$

反序本身无额外符号。若随后按原序重新排列，才由分次局域性乘 $(-1)^{\sum_{i<j}|F_i||F_j|}$。参见 [Osterwalder–Schrader §6，第 103 页的 E2、E3 和 $f^*$](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-31/issue-2/Axioms-for-Euclidean-Greens-functions/cmp/1103858969.pdf#page=21) 的四维旋量写法。这里只借其反序约定。径向标量与张量的公式见 [Simmons-Duffin §7.1–7.2](https://arxiv.org/pdf/1602.07982#page=34)。

具体地，对于自旋表示 $\rho$ 中带极化 $v$、能量 $h$ 的初级场，局部标架中写

$$
 \Theta F_v(x)=|x|^{-2h} F^\sharp_{J_{\hat x}v}(x/|x|^2),
 \qquad
 J_{g n_0}=\rho^\sharp(g) J_{n_0}\rho(g)^{-1}.
$$

$\rho^\sharp$ 是由一次法向反射扭转的对偶表示。可用 $\operatorname{Pin}(6)$ 中法向反射的提升定义这一扭转。固定法向的反线性伴随 $J_{n_0}$ 由实际径向共轭确定。其中 $\sharp$ 包括共轭场与内部指标，按原伴随有 $J_n^\sharp J_n=1$，无须单个伪实旋量表示有平方为一的实结构。$J_{n_0}$ 交织稳定子 $\operatorname{Spin}(5)$，所以上式与 $g$ 的选择无关，在球上光滑。表示类型见 [Karateev–Kravchuk–Simmons-Duffin §2.1](https://arxiv.org/pdf/1809.05111#page=5)。这不要求空间反演是手征理论的对称。原点与无穷远之间用反射局部坐标。平移后裔对整个反射公式取实坐标导数，包括自旋矩阵与尺度因子的导数。

对奇荷 $Q$ 及其分次导子 $\delta_Q$，取普通伴随直接得到

$$
 \Theta(\delta_Q F)=-(-1)^{|F|}\delta_{Q^\dagger}(\Theta F).
$$

再对 $(\Theta F)G$ 应用总 Ward 恒等式，得到 $(\delta_Q F,G)=(F,\delta_{Q^\dagger}G)$。这里 $(F,G)=\langle(\Theta F)G\rangle$，括号表示真空相关函数。两个符号正好抵消，奇的 $F$ 也成立。换成 $Q^\dagger$ 同理。超荷在非中心插入上的作用包括平移共轭项。所有这些操作只改变原有插入为后裔或其有限和，且在反射零范数商上良定。

对单位球内至多两个分离插入的构型 $x$，将对应的态记为 $X(x)$，反射核为 $K(x,y)$。内外严格分离使每个核值只涉及互不相撞的点。因此

$$
 \|X(x)-X(y)\|^2=K(x,x)+K(y,y)-2\operatorname{Re}K(x,y).
$$

若先只给涂抹场的反射正性，在各点的互异邻域内用归一化光滑函数逼近，平滑核给出同一个 Cauchy 极限。差商的内积为核在两组变量上的差商，混合偏导连续同样给出范数微分。故这些态可在紧致严格分离的位置族上按范数积分及微分，范数一致有界。相同半径上的不同点可由严格径向有序的点逼近，重排遵循上述宇称符号。

## 3　缩球极限不需要中心态稠密

在单位分隔球内，令 $A,B$ 为齐次调和场，$0<a<1$。用[正文式 (11)–(12)](proof.md) 的下降和固定常数，置

$$
 X(a)=c\int_{|z|=a}\Omega\,(-z)^\alpha
             (\mathcal U_z A)_2 B(0)|0\rangle\ \in\mathcal K,\qquad n=|\alpha|.
$$

两次 $G$ 总共增加能量一，增加 $S$ 一，降低 $R$ 二。相位旋转下微分和单项式合计权 $3-2+n=1+n$。积分换元得整个向量的紧致权

$$
 s=S_A+S_B-n,\qquad r=R_A+R_B-2,\qquad
 h_*=s+2r=H_A+H_B-4-n.
$$

在固定分隔球上，缩放 Ward 恒等式和径向演化给出

$$
 X(ta)=t^{-h_*}T(t)X(a),\qquad a\,X'(a)=(\delta_H-h_*)X(a).
 \tag{S1}
$$

具体地，$T(t)$ 把一组内插入移到 $t$ 倍位置并乘 $t^{\sum h_i}$。此处 $\sum h_i=H_A+H_B+1$，而积分形式与单项式缩放为 $t^{5+n}$。第二式也可直接对球面积分在固定角变量下微分。$\delta_H$ 在这里是作用于分离词的无穷小缩放，毋须预先把无限能级展开代入无界算符。

令 $N(a)=\|X(a)\|^2$。用上节的伴随关系与 $\{\delta_Q,\delta_{Q^\dagger}\}=\delta_H-\delta_S-2\delta_R$，

$$
 aN'(a)=2\big(\|\delta_Q X(a)\|^2+\|\delta_{Q^\dagger}X(a)\|^2\big)\ge0 .
 \tag{S2}
$$

等式只用了分离点核的导数和 Ward 转移。另一方面，由 $T(t)$ 自伴及半群律，对 $a\le b$ 取 $t=\sqrt{a/b}$，有

$$
 (X(a),X(b))=N(\sqrt{ab}),\qquad
 \|X(a)-X(b)\|^2=N(a)+N(b)-2N(\sqrt{ab}).
 \tag{S3}
$$

$N$ 非负单调，故在零点有有限右极限。由 (S3) 得范数极限 $X_0$。由 (S1) 及 $T(t)$ 有界，$T(t)X_0=t^{h_*}X_0$。所以 $X_0$ 为零或为物理能量 $h_*$ 的本征向量。负 $h_*$ 时只能为零。它保有上述紧致权和物理宇称。在采用全部有限范数本征态的态算符对应时，这给出原局域态域中的单个本征态，$\Delta X_0=0$，故 $X_0\in M$。

更精确地，令 $P_M$ 为 $\mathcal K$ 到 $\overline M$ 的正交投影。任一调和中心态若有权 $s,r$，能量必为 $h_*$，由 (S1) 其与 $X(a)$ 的配对恒定，其他紧致权则配对为零。故

$$
 P_M X(a)=X_0 \quad(0<a<1).
 \tag{S4}
$$

这一步只使用 $M$ 在自身闭包中稠密。即使未经投影的两插入向量有连续谱分量，它也不会留在强极限中。

## 4　带任意旁观态的碰撞面

考虑 [cc9f507 引理 7.1](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/cc9f50773060efcb7ea2f7845cab4495b26e9ac3/sidecar/regular-exceptional-symmetry/tex/collision.tex) 中的两个偶调和流 $A,B$，任意宇称的原点态 $C$ 和外态 $L$ 均调和。十形式取自

$$
 c^2\Omega_z\wedge\Omega_w f(-z)g(-w)
       \langle L|(\mathcal U_z A)(\mathcal U_w B)|C\rangle .
$$

它在 $z,w,0$ 互异处闭，这是 (11) 作用于分离乘积并用总 $Q$ Ward 恒等式的结果。取 $|w|=b$，在 $z$ 的大球中挖去零点和 $w$ 的互不相交小球。按 $z$ 纤维在前定向，Stokes 给出外面减同心内面等于碰撞面。每个面均是闭循环，可在严格分离范围内单独改变其内球半径。两个同心面各只有两次下降的分量存留，两个五形式换序的符号与两个五球面换序的定向符号相消。内侧是一流与原点态，外侧是一流与无穷远态，可用 (S1)–(S4)。

碰撞面令 $\xi=z-w$。体积形式变成 $\Omega_\xi\wedge\Omega_w$，且 $d\bar z=d\bar\xi+d\bar w$。由于 $G_i$ 反对易，分离的两场等价于先在 $\xi$ 变量下降第一场，随后对整对场平移并在 $w$ 变量整体下降。$\xi$ 球面选择二次下降，$f(-w-\xi)$ 作有限 Taylor 展开。**不可直接将外层的 $G_iG_j$ 移过 $P_M$。** 固定二次内下降后的偶插入词 $Y$，先在原始相关函数上用两次 (8)，得到

$$
\begin{aligned}
 \langle L|(\delta_{G_i}\delta_{G_j}Y)|C\rangle
 &=\langle G_j^\dagger G_i^\dagger L|Y|C\rangle
  -\langle G_i^\dagger L|Y|G_jC\rangle\\
 &\quad+\langle G_j^\dagger L|Y|G_iC\rangle
  -\langle L|Y|G_jG_iC\rangle .
\end{aligned} \tag{S5}
$$

符号只看荷所穿过的词。$C$ 为奇时四项仍为这些符号。外侧插入数始终为二，所需场只增加有限多个后裔。

以 $w$ 为球心取固定半径 $0<\ell<b$ 的分隔球，内球半径 $a<\ell$。仿射变换 $x\mapsto(x-w)/\ell$ 后，外部 $0,\infty$ 径向反射到 $-\ell w/b^2,0$。两点互异，距单位球面和彼此均有统一正下界。无穷远处使用该点的局部坐标，后裔的变换只给有限阶导数及光滑系数。故第 2 节给出外态 $Z_j(w)$ 的一致范数上界。内态在移动的仿射坐标中与 $w$ 无关。半径 $\ell$ 到单位球的转换对内侧能量 $h$ 分量给 $\ell^{-h}$，读回原坐标时乘 $\ell^h$，外侧按对偶换算。只在同一分隔球内取范数即可。

取各面完成外层下降和 Taylor 展开后的有限和，以 $j$ 汇集各项，以实测度表示外层积分，复系数 $c_j(w)$ 吸收入第一槽时用 $\overline{c_j(w)}Z_j(w)$。每项的误差至多为球面积乘

$$
 \sup_w\|Z_j(w)\|\,\|X_j(a)-X_{j,0}\|\longrightarrow0.
$$

故对每个完整的面积分 $I(a)$ 有

$$
 I(a)=\lim_{\varepsilon\downarrow0}I(\varepsilon)
 =\sum_j\int (Z_j(w),X_{j,0})\,d\Sigma_w
 =\sum_j\int (P_M Z_j(w),P_M X_j(a))\,d\Sigma_w . \tag{S6}
$$

这里 $X_j$ 指内侧积分后的态，单位球换算已计入。常数 $a$ 可取该面允许的任何内半径。第一等号对完整闭循环成立，无须对 (S5) 的单项作此断言。最后的等号用 (S4)。令

$$
 Z_j^{\rm int}=\int P_M Z_j(w)\,d\Sigma_w\in\overline M .
$$

则 $I(a)=\sum_j(Z_j^{\rm int},X_{j,0})$，每一对都在同一个 $\overline M$ 内。若进一步把每个外向量投到相应内向量的单个联合本征空间，在本页采用的态算符对应下，两端均在 $M$。这就是**同一完备化内足够的有限范数缝合**。它只用于积分后的组合。将 (S5) 反向应用到已经落回 $M$ 的极限局域场，即得原稿的碰撞项。

因此，在本页第 1 节所列物理径向框架中，原稿所需的交换式可写为

$$
 [\mathsf M_f(A),\mathsf M_g(B)]C
 =\sum_\gamma\frac1{\gamma!}\,
 \mathsf M_{g\partial^\gamma f}\big(\mathsf M_{x^\gamma}(A)B\big)C .
$$

这里 $\mathsf M$ 使用 (S4) 的向量。若 $A=J_{A_0},B=J_{B_0}$，内输出 $S=-|\gamma|$，正文第 3 节迫使 $\gamma=0$，再用引理 3 即得通常的多项式流关系。此补证依赖四点反射和极限本征态的局域识别。正文的存在性不借此加强。

## 5　原断言的逻辑边界

一个简短的核例子说明何处仍不可越过。取 $\mathcal K=\mathbb C\oplus L^2([1,2],d\lambda)$，$H=0\oplus M_\lambda$，$X(a)=1\oplus a^\lambda$。则

$$
 K(a,b)=1+\int_1^2 (ab)^\lambda\,d\lambda
$$

是正的光滑反射核，有 (S1) 中 $h_*=0$ 的缩放和 (S3)。全部能量本征态的闭包仅为第一项，有限半径的 $X(a)$ 都不属于其中，极限却属于其中。该例子只检验从核正性、缩放与本征态定义推断纯点完备性的逻辑，不是一个六维 SCFT 反例。

综上，若“径向量子化”已把所有径向向量的中心态展开列为公理，原稿可以按该较强定义使用。若只按通常 Hilbert 空间、反射配对和锐能量态算符对应理解，(S6) 足以替代需要它的部分。若连锐能量态的局域识别也未给出，就不宜用 (S6) 把新极限认作原题向量。三点证明在这三种读法下都无需该识别步骤。
