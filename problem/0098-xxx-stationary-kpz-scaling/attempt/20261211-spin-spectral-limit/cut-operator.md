# 两快度算子束的完整微分算子核

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。本文用 [双向重构](wiener.md) 将 [Wold 分解](wold.md) 中两个原子的算子束实现为一个全空间上的自伴微分算子束。这里的核指图范数稠密的定义域。由此只用静态射影积分即得临界变换的双侧变分公式，不需要用大矩形的数值或小矩形级数。尚未求出变分值的闭式极限。

## 算子和结论

在 [射影概率](projective.md) 的切口上取复 $L^2$ 空间，$\mathcal H$ 为其零均值部分，$\mathcal C$ 是零均值光滑柱函数，即有限个不同上半平面点的方向的光滑函数去均值。以下点标签记为 $z$，固定两个实快度 $x=0,y=1$。对 $j=x,y$ 令 $\nabla_j^a=S_j^a/2$，$S$ 取 [射影扩散](gaudin.md) 式 (2) 的约定。它是同时在各射影列上施加下列无穷小变换的实向量场，且作用于复值函数时复线性，
\[
 \delta v_z=\frac{-i\sigma_a}{2(\bar z-j)}v_z.
\]
记 $\nabla_j=(\nabla_j^1,\nabla_j^2,\nabla_j^3)$ 及
\[
 L_j=\tfrac12\sum_a(\nabla_j^a)^2,\qquad
 L=(L_x+L_y)/2,\qquad C=(L_x-L_y)/2 .
\]
后两者目前先只在 $\mathcal C$ 上使用。置
\[
 \mathscr D=L^2(\mathbb P;\mathbb C^3)\oplus L^2(\mathbb P;\mathbb C^3),
 \quad
 \Gamma F=\frac1{\sqrt2}(\nabla_x F,\nabla_y F),\quad
 A(X,Y)=(X,-Y).
\]
$\mathscr D$ 两侧都包括常向量。不必先做共同旋转分解。定义
\[
 \boxed{\displaystyle
 B\Gamma F=i(\Gamma C F-A\Gamma L F)
     =\frac{i}{\sqrt2}(-\nabla_x L_y F,\ \nabla_y L_x F),
     \qquad F\in\mathcal C .}
 \tag{1}
\]
则 $\Gamma\mathcal C$ 在 $\mathscr D$ 稠密，(1) 良定义且本质自伴。下文用 $B$ 也表示自伴闭包。给定任一固定坐标单位向量 $e_a$，置
\[
 e=2^{-1/2}(e_a,e_a),\qquad u=Ae .
\]
对 $\mathfrak m$ 中 $p=(p_0+p_1)/2$ 的条件值，
\[
 \boxed{\displaystyle
 \left\langle e,e^{it(B+pA)}e\right\rangle
 =\mathbb E_{\mathfrak m}\left[
          e^{it(p_0-p_1)/2}\mid (p_0+p_1)/2=p\right] .}
 \tag{2}
\]
右侧取连续版本。$p$ 在此处是平均快度位移的谱参数，并非单独的 $p_0$。式 (2) 与 [Wold 分解](wold.md) 式 (13) 使用的标量压缩完全相同。这里不要求先证明所有单标签或正向词在整个旋转型中完备。

## 边界值的稠密性

由不变测度、乘积法则及 [射影扩散](gaudin.md) 式 (2)，
\[
 \begin{aligned}
 \langle\Gamma F,\Gamma G\rangle
   &=-\langle L F,G\rangle-\langle F,L G\rangle,\\
 \langle\Gamma F,A\Gamma G\rangle
   &=-\langle C F,G\rangle-\langle F,C G\rangle .
 \end{aligned}
 \tag{3}
\]
内积第二槽线性。第一式并没有给出 $\Gamma$ 在原始 $L^2$ 范数下的可闭性。

证明两个通道的边界向量可以独立逼近。给定任意固定光滑柱函数 $H$，不要求零均值，取 $z=x+i\alpha$、$Q_z^a=2\alpha n_z^a$。使 $\alpha\downarrow0$，考察 $\Gamma(HQ_z^a)$，默认先去常数。作用在 $H$ 上的部分一致趋零，作用在小球上的部分有
\[
 \nabla_x^b Q_z^a=2(\delta_{ab}-n_z^a n_z^b),\qquad
 |\nabla_y^b Q_z^a|\le C\alpha .
\]
第一式由射影归一化后的 Bloch 向量场 $(I-n_z n_z^{\mathsf T})e_b/\alpha$ 得到。小球 $n_z$ 渐近独立于任意固定有限个不同的内点方向。事实上将它放在首位，由 [删点公式](projective.md) 可将余下方向表示成独立于它的原始联合方向逐点左乘 $G_{z,\alpha n_z}(w)^{-\dagger}$ 的射影像。对这些固定内点，矩阵一致趋于恒等。因此由均匀球的二阶矩及一致有界性，
\[
 \Gamma(HQ_z^a)\rightharpoonup
        \frac4{3\sqrt2}(H e_a,0)\qquad\text{于 }\mathscr D .
\]
用柱函数作测试再用稠密性即可。换 $x,y$ 得另一通道。线性子空间的弱闭包与范数闭包相同，故 $\Gamma\mathcal C$ 稠密。这个论证允许同一个小球与测试生成的无限空间相关，只对固定有限测试取独立极限。

## 单侧位置表示

在 $\mathcal H$ 上 $D_j(t)$，$t\ge0$，是 [双向重构](wiener.md) 的单侧等距，$P_j(t)=D_j(t)^*$ 在光滑柱函数上是 $e^{tL_j}$。两个 $P_j$ 对易，作用后仍为同一批点上的光滑函数。记
\[
 S_t=D_x(t/2)D_y(t/2),\qquad P(t)=S_t^*=P_x(t/2)P_y(t/2).
\]
$P(t)$ 的生成元在 $\mathcal C$ 上为 $L$。它在 $\mathcal H$ 上强趋零，因为 $P_x(t)$ 本身在零均值空间上强趋零。后一点在 $W_x$ 的单侧空间上用仅依赖一个有界区间增量的中心函数直接成立，再取稠密极限。

由 (3) 第一式对 $P(t)F,P(t)G$ 使用并对 $t$ 积分，得到等距
\[
 \mathcal R:\mathcal H\longrightarrow L^2(\mathbb R_+;\mathscr D),
 \qquad (\mathcal R F)(s)=\Gamma P(s)F\quad(F\in\mathcal C).
 \tag{4}
\]
它将 $P(t)$ 化为函数左移 $f(s)\mapsto f(s+t)$。其像对右移也不变。确实 $P(t)S_t=I$ 且 $S_t$ 保范，故 $\mathcal R S_t F$ 左移 $t$ 后等于 $\mathcal R F$ 且不损失范数，在 $[0,t)$ 必为零。于是像是左右移的共同约化空间，必为 $L^2(\mathbb R_+;\mathscr E)$，其中 $\mathscr E\subset\mathscr D$ 闭。为看最后一点，该像的投影和一切区间指示乘法交换，因为右移再作其伴随的乘积给尾区间投影。因而它逐点为投影场，可对可数稠密向量在有界区间的常函数取出各矩阵元。又与左移交换，这个场几乎处处为常数。对每个柱函数，(4) 右侧在 $s=0$ 连续，故 $\Gamma\mathcal C\subset\mathscr E$。边界值的稠密性给出 $\mathscr E=\mathscr D$，即 (4) 满射。

## 仿射束和微分式

将 (4) 延到 $S_t$ 的双侧最小酉扩张。具体地，在 [双侧空间](wiener.md) 内取所有 $S_{-t}\mathcal H$，$t\ge0$，的并的闭包，此处负参数用双侧的逆。$D_x(s),D_y(s)$ 在这个闭包中成为酉群，因为它们正向保持单侧空间，而各自的逆都可写作另一方向的正向位移乘负向 $S$。其位置表示是整个 $L^2(\mathbb R;\mathscr D)$，由 (4) 的像满及右移性质直接得到。使用 $\widehat h(p)=\int e^{isp} h(s)ds$，$S_t$ 就是乘以 $e^{itp}$。

令 $V_t=D_x(t/2)D_y(-t/2)$。它与 $S$ 对易，且 $S_t V_{\pm t}$ 对 $t\ge0$ 分别是 $D_x(t),D_y(t)$。由 [Wold 分解](wold.md) 式 (9)–(10) 及其后的解析乘子证明，
\[
 V_t=e^{it(B_0+p A_0)}
\]
逐纤维成立，其中 $B_0$ 自伴，$A_0$ 有界自伴。这里使用的只是在半线 Hardy 空间上 $S_{|t|}V_t$ 和 $S_{|t|}V_t^{-1}$ 都保正向空间。它使 $V_t$ 的乘子从上下两侧接成范数至多 $e^{|t\operatorname{Im}p|}$ 的整函数，因而生成元在 $p$ 中是仿射的。还没有把 $A_0$ 指定为 $A$。

对 $F\in\mathcal C$ 写 $h=\mathcal R F$，$h'=\mathcal R L F$。在开半轴 $s>0$ 求 $P_x(t),P_y(t)$ 在 $t=0$ 的右导数之差除二，得到
\[
 (\mathcal R C F)(s)=A_0 h'(s)-iB_0 h(s).
 \tag{5}
\]
说明如何在不知道 $h(s)$ 属于 $B_0$ 定义域时作这一步。先取紧支在开半轴的光滑标量测试乘 $v\in\operatorname{Dom}B_0$。双侧上 $D_x(t),D_y(t)$ 在这样的测试上都可强微分。半线伴随只在零处有截断，将导数移到测试上就给 (5) 的弱式。由于 $h,h',\mathcal R C F$ 的柱函数表示在 $[0,\infty)$ 连续，弱式对每个 $s\ge0$ 和每个 $v$ 成立。由自伴定义，$h(s)\in\operatorname{Dom}B_0$，且 (5) 在 $s=0$ 也成立。

在 $\langle C F,G\rangle+\langle F,C G\rangle$ 中代入 (5)，$B_0$ 的两项消去，积分 $\partial_s\langle h(s),A_0(\mathcal R G)(s)\rangle$ 只余下端点的负值。这里 $h,h'$ 都是平方可积的，故无穷远端点为零。由 (3) 第二式，
\[
 \langle\Gamma F,A_0\Gamma G\rangle
       =\langle\Gamma F,A\Gamma G\rangle .
\]
稠密性证明 $A_0=A$。取 (5) 的零端点就得 $B_0$ 在 $\Gamma\mathcal C$ 上按 (1) 作用。

## 图范数稠密性

用 $\overline L_x,\overline L_y$ 记两个单侧伴随半群的闭生成元。$\mathcal C$ 在其共同定义域中对
$\|F\|+\|\overline L_x F\|+\|\overline L_y F\|$
稠密。事实上先以光滑核在两个时间变量均为正的邻域内平均 $P_x(s)P_y(t)F$，再将核支撑收缩到零。对共同定义域中的 $F$，两个导数均可与半群交换，故在所列范数下收敛。对固定紧支于正象限的平均，两个导数均可移到核上，因此可以把 $F$ 在普通 $L^2$ 中用光滑柱函数逼近。对柱函数，平均仍是光滑柱函数，因为固定有限时间内的有限槽随机矩阵作用有所有固定阶导数的矩界，见 [射影扩散](gaudin.md) 式 (3) 的证明。

给定 $\varphi\in C_c^\infty(0,\infty)$，定义有界算子
\[
 J_\varphi F=\int_0^\infty\varphi(s)(\mathcal R F)(s)\,ds .
\]
若 $F\in\mathcal C$，由 (4) 和上述光滑性，$J_\varphi F=\Gamma\int\varphi(s)P(s)Fds\in\Gamma\mathcal C$。由 (5)，
\[
 B_0J_\varphi F=i(J_\varphi C F-AJ_\varphi L F).
 \tag{6}
\]
现在取任意 $v\in\operatorname{Dom}B_0$ 和 $\chi\in C_c^\infty(0,\infty)$ 使 $\int\varphi\chi=1$，其中固定 $\varphi\ne0$。取 $F=\mathcal R^{-1}(\chi v)$。由双侧乘子，$\chi v$ 在两个双侧群的生成元定义域内，压缩到单侧即知 $F$ 在共同定义域中。用上段得到 $F_n\in\mathcal C$ 逼近之，则 $J_\varphi F_n\to v$，而 (6) 说明 $B_0 J_\varphi F_n$ 为 Cauchy 族。由闭性它必收敛到 $B_0v$。故 (1) 是 $B_0$ 的算子核，特别无自伴延拓选择问题。

## 源向量和条件谱

在单侧切口写
\[
 H_a(t)=W_x^a(t/2)+D_x(t/2)W_y^a(t/2)
       =\iota_a(1-e^{it(p_0+p_1)/2}),\qquad t\ge0.
\]
由 [双向重构](wiener.md)，$H_a(t+s)=H_a(t)+S_t H_a(s)$，并且 $H_a(t)\perp S_t\mathcal H$。末式可先对每个半段使用独立前缀，再用 $D_x(t/2)$ 等距。故 $\mathcal R H_a(t)$ 支撑于 $[0,t]$，由加法恒等式，在此区间上等于同一个常向量。具体地，在任意短区间的前缀上限制不变，且余下部分按右移拼接，故所拼出的局部平方可积函数对任意正平移不变。

求此向量只需对 $F\in\mathcal C$ 计算
\[
 \lim_{t\downarrow0}t^{-1}\langle H_a(t),F\rangle
   =\tfrac12\mathbb E[(\nabla_x^a+\nabla_y^a)F]
   =\langle e,\Gamma F\rangle .
 \tag{7}
\]
对第一段用 [双向重构](wiener.md) 式 (6) 的独立末态表示。在长度 $b$ 的段上，射影坐标的变换由 $M_{x,b}(w)^{-\dagger}$ 给出，其一阶项为
$\sum_c W_x^c(b)(-i\sigma_c)/(2(\bar w-x))$。因此 $F$ 的一阶增量为各 $W_x^c(b)$ 乘独立末态的 $\nabla_x^c F$，余项 $L^2$ 范数为 $O_F(b)$，由固定点的线性 Itô 方程以及射影紧性得到。具体可在矩阵离恒等小于 $1/2$ 时用二阶 Taylor 及矩阵的四阶增量界，补集用更高阶增量矩。乘 $W_x^a(b)$ 后计算期望就得第一段的极限。第二段先将 $D_x(t/2)$ 移到 $F$ 上变为 $P_x(t/2)$，它与 $F$ 的 $L^2$ 差是 $O_F(t)$，再用同一证明。由 (4) 的零点连续性及 $\Gamma\mathcal C$ 稠密，(7) 确定
\[
 \mathcal R H_a(t)=\mathbf1_{[0,t]}e .
\]

在双侧扩张中，将 $H_a(t)$ 及其各平移用 [双向重构](wiener.md) 式 (12) 的等距谱实现表示，与 $V_r$ 配对。Fourier 侧的源是 $(e^{itp}-1)/(ip)$ 乘 $e$，谱实现侧是 $1-e^{itp}$，其边缘测度是 $dp/(2\pi p^2)$。任意双侧平移再乘 $e^{isp}$。两种表示对所有实 $s$ 的配对相同，故按 Fourier 唯一性，几乎处处的条件特征函数即为 (2)。可固定一个 $t>0$，零点集合对 Lebesgue 测度为零。取可数个 $r$ 再用连续性即可同时成立。由 [Wold 分解](wold.md) 式 (1) 的连续延拓得到同一个处处版本，特别 $Be=0$。

## 临界函数的双侧变分界

对 $r>0,q\in\mathbb R$，置 $H=B+r^{2/3}q A$ 和
\[
 \Lambda(r,q)=\operatorname{Re}\langle e,r(r-iH)^{-1}e\rangle .
\]
对 $Z=\Gamma F,F\in\mathcal C$ 令
\[
 \begin{aligned}
 \ell(Z)&=2\operatorname{Re}\langle e,Z\rangle-\|Z\|^2-r^{-2}\|HZ\|^2,\\
 h(Z)&=\|Z\|^2+\|e-r^{-1}HZ\|^2.
 \end{aligned}
\]
则
\[
 \boxed{\begin{aligned}
 \Lambda(r,q)&=\sup_{F\in\mathcal C}\ell(\Gamma F)
             =\inf_{F\in\mathcal C} h(\Gamma F),\\
 \lim_{r\downarrow0}\Lambda(r,q)
   &=\int\frac{d\mathcal L_*(v)}{1+|q|^3 v^2}.
 \end{aligned}}
 \tag{8}
\]
第一行用 $B$ 的图范数稠密性以及 $A$ 有界，先在 $\operatorname{Dom}H$ 上完成平方即可。分别取最优向量
$(I+H^2/r^2)^{-1}e$ 及 $(H/r)(I+H^2/r^2)^{-1}e$。第二行由 (2) 和 [Wold 分解](wold.md) 式 (18) 在 $\delta=r^{1/3}$ 处使用，按 $e^{-t}dt$ 在正半轴积分即可。与 [双 Laplace 变换](dual-rectangle.md) 式 (8) 的极限相同。

式 (8) 第一行的一切测试只用有限个射影坐标及其 [行列式密度](projective.md)，通过 (1) 最多作三阶微分。既可取不同的上下界测试，也可分别限制在有限点集上。下确界与上确界相等是对每个 $r>0$ 的结论，不能反转 $r\downarrow0$ 与固定柱函数逼近的次序。
