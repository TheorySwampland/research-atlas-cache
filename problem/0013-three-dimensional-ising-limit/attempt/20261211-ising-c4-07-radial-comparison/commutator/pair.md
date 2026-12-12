# 单原子层产生的双无质量平移

本端 ising-c4-07，Lacia。候选推导。采用[楔生成场 (1)–(3)](generator.md)与 [chart 的全网提升 (7)](../chart/lift.md)及其单切线输入。沿用 [02 的有界剖面 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/ward.md)与 [08 的光向分解](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)。若上游仅对偶代数成立，本页亦只取偶标准表示。本文不把两侧楔上有相同真空向量的算子视为相同。

## 结论

固定一枚实际切线 $X$，假设 $\mathcal H_{1,X}\ne 0$。取 $\delta\downarrow0$，$X_\delta=\sigma_{\log\delta}X$。在 $\mathcal H_{X_\delta}$ 内写 $a_\delta=P_u,\ b=P_v,\ k=-P_y$，$2a_\delta b=M_\delta^2+k^2$。在
$$
            \mathfrak h=L^2(\mathbb R_+\times\mathbb R,db\,dk/b)
$$
上记 $a_0=k^2/(2b)$，$U_0(s)=\exp(is a_0)$。可选等距映射 $j_\delta:\mathfrak h\to\mathcal H_{1,X_\delta}$，令
$$
        D_\delta=C_{11,\delta}(j_\delta\otimes j_\delta)
                   :\mathfrak h\otimes\mathfrak h\to\mathcal H_{2,X_\delta}.
$$
这里 $C_{11}$ 见[最高项 (1)](highest.md)。则对任意 $F\in\mathfrak h\otimes\mathfrak h$，
$$
 \boxed{\quad
     \|e^{is a_\delta}D_\delta F
              -D_\delta(U_0(s)\otimes U_0(s))F\|\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
收敛在紧 $s$ 段上一致。其它平移、推进与保持零方向的零旋转有精确交织。$\|D_\delta\|\le\sqrt2$，在两腿的 $Y=i\partial_k$ 分属两个不交 Borel 窗的张量子空间上等距。这给随纤维变化的向量族，未断言该族在某一实际切线上有强极限。

## 选择单腿

在 $b>0$ 上用 $(b,Y)$ 坐标。单原子就是内部二阶矩 $\kappa$ 的零空间，因为概率质心为零。楔模共轭 $J$ 保持 $b,Y$，与推进及横向实平移交换，故在该坐标逐点作用同一内部共轭。取 $X$ 上一个 $J$ 实的内部单位向量 $c\in\ker\kappa$。可同时选为翻号特征向量，因为翻号固定真空及楔，保持所有几何模生成元。把 $c$ 经单位换元的内部酉送到 $c_\delta$，置 $j_\delta z=z c_\delta$。按有界剖面 (2) 和质量换元，$c_\delta\in\ker\kappa_\delta$，在该向量上的 $M_\delta$ 分布为 $M_X$ 在 $c$ 的分布按 $M\mapsto\delta M$ 的像。因而对任意 $z\in\operatorname{Dom}\sqrt b$，
$$
 \sup_{|s|\le S}
 \|(1+b)^{1/2}(e^{is a_\delta}j_\delta z-j_\delta U_0(s) z)\|
                           \longrightarrow0 .                       \tag{2}
$$
只需将 $\sup_{|s|\le S}|\exp(is\delta^2 M^2/(2b))-1|^2$ 对 $(1+b)|z|^2$ 和上述原始质量律积分，支配收敛即可。不需要 $c\in\operatorname{Dom}M_X$，也不需要质量约化单原子层。

## 对楔次序

令 $\xi,\eta$ 分别属于 $\mathfrak h$ 中右、左楔的标准实空间，且在 $b^{1/2}, b^{-1/2}$ 的共同域。标准实空间采用同一推进 $B=-ib\partial_b$ 与 $(b,Y)$ 的共轭 $J_0$，固定算子分别是 $J_0 e^{-\pi B},J_0 e^{\pi B}$。两者的上述图域部分各自复张成稠密。可对任意实向量先做光向内移的光滑紧支卷积，再用[生成场末节](generator.md#仅用光向能量的估计)的去小动量近似，左楔取负移。

记 $R,L$ 为 $j_\delta\xi,j_\delta\eta$ 的全网右、左楔自伴场。左楔版本由模共轭得到。两者在 $\operatorname{Dom}\sqrt b$ 上都有[提升 (7)](../chart/lift.md)的上盖，与 $\delta$ 无关。对任何 $z\in\mathfrak h$，先取有限 $b$ 频带再按固定层界延拓，有
$$
 \begin{aligned}
       R j_\delta z&=D_\delta(\xi\otimes z)+\langle\xi,z\rangle\Omega,\\
       L j_\delta z&=D_\delta(z\otimes\eta)+\langle\eta,z\rangle\Omega .
 \end{aligned}                                                      \tag{3}
$$
内积第二槽线性。第二式的最高项次序可直接在[计数稿](degree.md)交换两端核验。两份完全正映射的像仍对易，交换两端和两个参数后 $st$ 系数不变，故左场的二次项是有序乘法的另一端。真空项由自伴性决定。

设 $s\ge0$，$U=e^{is a_\delta}$。$U^* R U$ 从属于原右楔，故与 $L$ 强对易。两份场及其共轭都把真空送入 $\operatorname{Dom}\sqrt b$，故两种乘积在真空上有定义，得到精确式
$$
                U L U^* j_\delta\xi=R U j_\delta\eta .             \tag{4}
$$
左边为 $U L (U^* R U)\Omega$，交换后即右边。按 (2) 和两份图界，把内侧两向量换成 $j_\delta U_0(-s)\xi$ 和 $j_\delta U_0(s)\eta$，误差为 $o(1)$。用 (3)，再投离真空，得
$$
         U D_\delta(U_0(-s)\xi\otimes\eta)
                 = D_\delta(\xi\otimes U_0(s)\eta)+o(1).            \tag{5}
$$
这里仅对两枚未平移的实向量取场。不必将 $U_0(-s)\xi$ 或 $U_0(s)\eta$ 用作场的参数。

两侧均为复双线性表达，故 (5) 对两份稠密复张成成立。由 $\|D_\delta\|\le\sqrt2$ 可延至任意张量，紧 $s$ 段上一致。输入第一腿再乘 $U_0(s)$ 时，用紧轨道的有限网即可保持一致性，给出 (1) 的正半轴，反向用酉性和同样的有限网。其它三个动力学及 $b$ 的交织见[最高项的分割](highest.md#各分割上的等距映射)。其中零旋转的生成元 $bY$ 是未归一位置测度的一阶矩。

## 支撑与限制

两腿可选同一翻号特征值，输出必偶，因翻号保持两侧楔和计数乘法。式 (1) 不能直接接[跨切线紧性 (1)](../massless/transfer.md)。$D_\delta(\xi\otimes\eta)$ 是跨过两对楔的乘积去真空项，尚未给出固定有界菱形的实定位。即使 $\xi$ 同时属于两座有交叠纵窗的左、右楔标准实空间，也只得到两份场分别作用在真空上相同。对对易的外侧 $A,C$，两种混合配对为 $\langle \xi,A^* C\Omega\rangle$ 与 $\langle C^* A\Omega,\xi\rangle$，从 $AC=CA$ 本身不能推出两数相同。
