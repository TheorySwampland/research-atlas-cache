# 移位视界与无穷远代数

[临界切](critical.md)需要沿真正的 Killing 视界作一次不均匀移位。这里证明该几何的半侧模包含不留下独立的无穷远代数。精确地说，留存代数等于静态楔的中心。如果有非平凡中心，结论保留它。该结果针对全模生成元，不假定单侧通量公式。

## 有限墙上的两个零坐标

沿用 $L=1$，$P=T+Z,\ Q=Z-T$，$X=(X_1,X_2)$，$R=\sqrt{1+|X|^2}$，$C^2=R^2+PQ$。取

$$
 u=\frac{P}{C+R},\qquad v=\frac{Q}{C+R}.
$$

在右静态楔 $u,v>0$，有精确度规与墙条件

$$
 g=dX^2-dR^2+\frac{4R^2\,du\,dv}{(1-uv)^2},
 \quad C=R\frac{1+uv}{1-uv},
 \quad uv\leq \frac{c-R}{c+R}.
\tag{1}
$$

将 $(T,Z,C)$ 写成 $R$ 乘单位 $\mathrm{AdS}_2$ 嵌入坐标即证。过去静态视界为 $u=0$，参考切 $Q=2C$ 为 $u=0,v=1$，共同锥为 $v=1$，圆切 $C=wR$ 为 $v=1,u=(w-1)/(w+1)$。静态 boost 保持墙，并把 $(u,v)$ 变成 $(u/b,bv)$。特别地，双叉面上零移 $Q=2bR$ 的域是

$$
 \mathscr W_b=\{u>0,\ v>b\},\qquad b\geq0 .
\tag{2}
$$

包含相应的物理墙内点。沿未来定向的因果曲线，$u$ 不减而 $v$ 不增。处于静态楔且 $v<b$ 的点，在固定 $X$ 上可从切口先沿 $u=0$ 前进到相同 $v$，再增加 $u$ 到目标。整条折线满足 (1)，在内部可作类时微扰。这也核实了有限墙不会在临界域侧额外留下一个空间区域。式 (2) 只取覆盖空间的这个楔支。

若 $\boldsymbol n$ 是北极轴，$\mathscr W_b(\boldsymbol n)$ 表示相应空间旋转。任意两个不同的固定轴在 $b$ 足够大时，其 $\mathscr W_b$ **处处类空分离**。事实上，

$$
 Q>b(C+R),\qquad |X|/Q<1/b,\quad C/Q<1/b,\quad P/Q<1/b^2.
$$

在全局共形圆柱的时间 $\vartheta=\arg(C+iT)$ 和空间半球坐标 $(X,Z,1)/\sqrt{C^2+T^2}$ 中，整个区域一致趋于 $(-\pi/2,(\boldsymbol n,0))$，误差 $O(1/b)$。两个不同极限点有正的空间距离。这个估计与 $c$ 无关，去墙后仍成立。

## 结构定理

假设有同一 Hilbert 空间中的局域协变可观测网，满足等距协变和包含同向性。在该表示中，$\Omega$ 对各 $M_b=\mathcal A(\mathscr W_b)$ 循环分离，由强连续的 $SO^+(1,3)$ 表示（或其连通自旋覆盖）保持。令 $M=M_0$。静态楔模群为保墙 boost，

$$
 \Delta_M^{is} M_b\Delta_M^{-is}=M_{e^{2\pi s}b}.
$$

这里取 $\Delta_M^{is}$ 实现上述 $b=e^{2\pi s}$ 的时空变换。符号相反时可按相反视界写同一论证。这些假设是球面真空的通常静态热性质和局域性输入。它们不要求移位楔有几何模流，不要求任意窄条带的代数都有循环向量。

由[半侧模包含结构定理](https://arxiv.org/pdf/1809.03358#page=7)（[Araki–Zsidó](https://arxiv.org/abs/math/0412061)），存在 $U(b)=\exp(-ibH)$，$H\geq0$，使得

$$
 U(b)\Omega=\Omega,\qquad
 U(b) M U(b)^*=M_b\quad (b\geq0),\qquad
 \Delta_M^{is}U(b)\Delta_M^{-is}=U(e^{2\pi s}b).
\tag{3}
$$

最后由 $b=1$ 的情形共轭得到所有 $b>0$ 的等式。以 $\widehat K_b=-\log\Delta_{M_b}$ 为全模生成元，则在共同光滑核上有

$$
 \widehat K_b=\widehat K_0-2\pi b H .
\tag{4}
$$

此处采用沿过去方向位移的正 $H$ 和负指数的 $U$。式 (4) 也可直接由 (3) 微分。

**结论。** 令 $M^\Omega$ 表示模群不动代数，$\mathcal H^{G}$ 表示 $SO^+(1,3)$ 不变向量空间。则

$$
 \boxed{
 N:=\bigcap_{b>0} M_b=M^\Omega=Z(M)=Z(M_b),\qquad
 \ker H=\mathcal H^{G}=\overline{Z(M)\Omega}.
 }
\tag{5}
$$

证明如下。

* $N$ 交换。对 $A,B\in N$ 和将轴转离原方向的任一旋转 $g$，取充分大的 $b$，则 $A$ 与 $gBg^*$ 由几何分离而对易。取这样的 $g\to1$，得 $[A,B]=0$。
* $N$ 在模群下整体不变，因此其上限制的忠实向量态有同一模自同构群的限制。这是 KMS 唯一性，亦可在 $\overline{N\Omega}$ 上应用模不变子代数定理。交换代数的模群平凡，故 $N\subset M^\Omega$。
* 若 $A\in M^\Omega$，则 $A\Omega$ 不变于所有 boost 时间。由 (3) 取 $s\to-\infty$，得到 $\|(U(b)-1)A\Omega\|=\|(U(e^{2\pi s}b)-1)A\Omega\|\to0$。对 $b>0$，$U(b)AU(b)^*$ 与 $A$ 都在 $M$ 中，作用于 $\Omega$ 相同，故二者相等。因此 $M^\Omega\subset N$。
* 对 $A\in M^\Omega$，$A\Omega$ 也固定于整个连通群。具体地，保持 $P=0$ 和保持 $Q=0$ 的两族零旋转分别在 boost 的正、负无穷时间被共轭压到单位元。对 $A\Omega$ 用上一步的范数论证。两族生成元为 $K_i\pm J_{Zi}$，$i=1,2$，连同交换子张成 $\mathfrak{so}(1,3)$。
* 对任一空间旋转 $g$，$A$ 和 $gAg^*$ 作用在 $\Omega$ 上相同。取第三个不同的方向，足够深的该方向移位楔同时与前两者类空分离。因此二者在第三个楔的代数作用于 $\Omega$ 的稠密子空间上一致，故 $A=gAg^*$。取把北极换到南极的旋转，得 $A$ 也属于相反静态楔，因局域性而 $A\in M'$。模群总固定中心，所以 $Z(M)=M^\Omega$。由 (3) 及中心被 $U(b)$ 逐点固定，$Z(M_b)=Z(M)$。
* 最后，若 $\eta\in\ker H$ 正交于 $N\Omega$，则对任意 $B\in M$，$\langle\eta,U(b)BU(b)^*\Omega\rangle=\langle\eta,B\Omega\rangle$。左边的算符网有弱聚点，且任一 $b\to\infty$ 的弱聚点都在 $N$。故右边恒零，由循环性 $\eta=0$。所有群不变向量也为 $U$ 所固定，反向包含关系已在上文证明。

论证没有从端点的 AdS 真空唯一性推断有限墙流态的 dS 真空唯一性。若 $M$ 是因子，(5) 才直接把留存代数化为标量。

## 两个推论

**端部弱极限。** 记 $E_0$ 为投影到 $\ker H$。则 $U(b)\to E_0$ 弱收敛于 $|b|\to\infty$。事实上，在 $\ker H$ 的正交补上，$\log H$ 的谱投影族被模群平移。若 $D$ 是 Lebesgue 零测集，则对任意向量 $\psi$，$\langle\psi,1_{D+s}(\log H)\psi\rangle$ 对 $s$ 的积分为零。由共轭平移和强连续，它还连续，因此恒为零。故 $H$ 在该补上的谱测度绝对连续，结论由 Riemann–Lebesgue 得到。对 $A\in M$，$U(b)AU(b)^*$ 在 $b\to+\infty$ 的弱极限是唯一满足 $A_\infty\in Z(M)$、$A_\infty\Omega=E_0 A\Omega$ 的中心元，因任一弱聚点都满足这两条。这一步没有给予无界应力或熵的尾界。

**从全模到跨缝一阶变分。** 若 $A\in M_b$、$B\in M_b'$ 有界，且 $AB$ 自伴，在普通张量切割中对态用 $\exp(i\lambda AB)$，熵的一阶变化为

$$
 \left.\frac{dS}{d\lambda}\right|_0
 =i\langle\Omega,[K_b^+,AB]\Omega\rangle
 =i\langle\Omega,B\widehat K_b A\Omega\rangle .
\tag{6}
$$

这里 $K_b^+$ 是归一态的单侧模对数，$\widehat K_b=K_b^+-K_b^-$。后一式只需跨缝矩阵元，按[Tomita 的尾界](convex.md#跨缝矩阵元)在无限维也有意义，并可用双侧模图收敛传递。任意同一代数及其对易代数共有的中心项均不影响这种酉变分。更一般的 Euclidean 态变化可改变中心权重，不能用 (6) 忽略它。即使是因子，抽象的 $H$ 要成为物理应力通量，仍需在一个充分大的核上识别它的矩阵元。

## 边界

[Faulkner–Speranza §3、4](https://arxiv.org/html/2405.00847v2#S3)讨论 Killing 视界、应力零移和无穷远代数，尤其是相互作用场未必存在丰富的半张视界局域代数。这里的 (5) 只用开放时空楔的包含、静态模作用和局域性。它消除了一个可能的独立非交换端部体系。它不证明 $H$ 的应力公式，也没有假定全模对数可以拆成两个独立的自伴单侧对数。物理缝合切割、移动源的中心权重和接触认定仍需补足。
