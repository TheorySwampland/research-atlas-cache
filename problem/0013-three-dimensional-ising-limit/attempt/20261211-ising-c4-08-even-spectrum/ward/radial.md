# 二阶饱和的抛物线极限

采用[有界饱和 (1)–(3)](saturation.md)，不要求 $h=\kappa$。此处 $Q_*=b(Y^2+\kappa)$。记 $a$ 的二次型为 $a(\xi,\eta)$，简写 $a(\xi)=a(\xi,\xi)$，其余非负算子同理。以下先在公共型域
$$
       \mathcal V=\operatorname{Dom}\sqrt a\cap
          \operatorname{Dom}\sqrt b\cap\operatorname{Dom}\sqrt{Q_*}
$$
上工作。$\mathcal V$ 稠密，例如[紧局域的域估计](domain.md#紧局域向量的-q-域)及 $Q_*\le Q$ 即可。记 $\mathcal F$ 为可微实函数 $f$，满足 $|f(y)|\le C(1+y^2),\ |f'(y)|\le C(1+|y|)$，且 $f'$ 连续。用 [measure (1)](measure.md) 的公共交换表示定义 $H_f=b\mu(f(Y+\,\cdot\,))$，$U_f=e^{iH_f}$。不涉及无界剖面的几何代数识别。

## 型域的精确作用

对 $f\in\mathcal F$，$U_f$ 保持 $\mathcal V$。有连续 Hermitian 型 $K_f$，关于 $f$ 实线性，满足
$$
 \begin{aligned}
 a(U_{tf}\xi)&=a(\xi)+t K_f(\xi)+\tfrac12 t^2 H_{(f')^2}(\xi),\\
 |K_f(\xi)|&\le\sqrt{2 a(\xi) H_{(f')^2}(\xi)},\\
 K_f(U_{sg}\xi)&=K_f(\xi)+s H_{f'g'}(\xi)
                                         \qquad(f,g\in\mathcal F).    \tag{1}
 \end{aligned}
$$
对有界光滑剖面及 $b$ 正紧带，这是[饱和式](saturation.md)及 [02 二阶展开](../../20261211-ising-c4-02-entropy/metric.md)。第二行用全部实 $t$ 的非负性。去带时第一、二行给 $\|\sqrt a U_{tf}\xi\|\le\|\sqrt a\,\xi\|+|t|\sqrt{H_{(f')^2}(\xi)/2}$，各带正交，$b=0$ 处平凡。混合式可在 $U_{sg+tf}$ 上比较一次项，$U_{sg}$ 保持其他两份型域。

取光滑紧支 $f_j$ 使 $f_j,f_j'$ 分别逐点趋于 $f,f'$，有上述同一二次、一次增长上盖。可先乘尺度 $j$ 的光滑截断再作窄卷积。共同交换表示及有界收敛给 $U_{tf_j}\xi\to U_{tf}\xi$，且对于 $\xi\in\mathcal V$，
$$
           H_{(f'_j-f'_k)^2}(\xi)\longrightarrow0 .
$$
由 (1) 的有界情形得 $\|\sqrt a\,U_{t(f_j-f_k)}\xi\|\to\|\sqrt a\,\xi\|$。连同 Hilbert 收敛和 $\sqrt a$ 的闭图，这给出 $\sqrt a$ 图收敛至 $\xi$。$b,Q_*$ 图收敛由共同强对易得出。$U_{tf_k}$ 对 $\mathcal V$ 的图范数有一致上界，因为 $H_{(f_k')^2}\le C(b+Q_*)$。所以 $U_{tf_j}\xi$ 是 $\mathcal V$ 图 Cauchy 列，极限即 $U_{tf}\xi$。在 $t=\pm1$ 恢复 $K_f$，再取极限得全部 (1)，也有对 $t$ 的图强连续性。此步骤保证二次项没有在弱极限中损失。

在 $\mathcal V\cap\operatorname{Dom}a\cap\operatorname{Dom}H_f$ 上，$K_f$ 就是 $i[a,H_f]$ 的伴随配对。对角上，由正型
$$
       a(U_{tf}\xi)-a(\xi)
             \ge 2\Re\langle a\xi,(U_{tf}-I)\xi\rangle
$$
分别取正、负 $t$ 的差商，即得无须对型域内的酉轨道作强微分。交叉项由极化。此处没有假设 $a H_f\xi$ 是向量。

## 一阶型

取 $p(y)=y^2$，$D=K_p/2$ 为对称型。按 (1)，
$$
 \begin{gathered}
     a(e^{ic Q_*}\xi)=a(\xi)+2cD(\xi)+2c^2 Q_*(\xi),\\
     |D(\xi)|\le\sqrt{2a(\xi)Q_*(\xi)},\qquad
     D(U_g\xi)=D(\xi)+H_{y g'}(\xi).                                 \tag{2}
 \end{gathered}
$$
故 [02 径向稿 (2)](../../20261211-ising-c4-02-entropy/loss/radial.md) 的形式等式在 $\mathcal V$ 上成立，若再用[二阶矩识别](equality.md)即可取 $Q=Q_*$。强算子陈述和一阶本质自伴性需另证。

对[不变平均](../net.md)令 $S_s=V_{e^s}e^{-is B}$，$D_{\rm geom}$ 为该酉群的生成元。$S_s$ 保持 $b$，把 $a,Q_*$ 分别共轭成 $e^{2s}a,e^{-2s}Q_*$，且 $S_s H_g S_s^{-1}=H_{g(e^{-s}\,\cdot\,)}$。在 $\mathcal V\cap\operatorname{Dom}D_{\rm geom}$ 上，若 $g$ 光滑紧支，则
$$
                D_{\rm geom}(U_g\xi)=D_{\rm geom}(\xi)-H_{y g'}(\xi).
$$
由 $b$ 的强对易及 $b$ 谱带先作计算，若要求 $U_g\xi$ 在算子域中可另取 $\xi\in\operatorname{Dom}b$。一般在 $\sqrt b$ 域上按期望差商理解，或只在 $b$ 紧带使用。因而
$$
     (D+D_{\rm geom})(U_g\xi)=(D+D_{\rm geom})(\xi) .                 \tag{3}
$$
这里符号由 $U_g=e^{iH_g}$ 固定，$D$ 的共轭采用 $U_g^*D U_g$。该剩余型与全部有界紧支剖面酉的作用相容，未证明它为零或具有自伴实现。
