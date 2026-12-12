# 应力迹的类空传递与短距离端

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线 $X$，单位距二点为一。沿用[传递稿 (2)–(5)](transfer.md)的实时间、因果分裂与坐标前提。另用[实时间磁场的能量界](../../20261211-ising-kac-fold/modular/energy.md)、[实时间应力](../../20261211-ising-c4-08-even-spectrum/operator.md)、[单磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)、[分离应力](../../20261211-conformal-locality/stress/separated.md)、[分离迹判据](../../20261211-conformal-locality/stress/trace.md)及末节[短距自旋二首项 (1)](../../20261211-conformal-locality/escape/length/shear.md)。均按候选输入，未独立复证上游。

## 结论

以实时间应力迹替换[传递稿](transfer.md)中的张量，写
$$
        W(y,z)=\langle\Omega,\Theta(0)X(y)X(z)\Omega\rangle,
  \qquad V(y,z)=\langle\Omega,X(y)\Theta(0)X(z)\Omega\rangle .
$$
实时间迹与欧氏迹在 Wick 约定下可能差一个总负号，以下只用消失与光滑性。仍用 $p,q$ 分别作为 $y,z$ 的动量。考虑条件
$$
 \begin{gathered}
 \text{对每个 }m_0>0\text{，存在 }m_0\in I\Subset(0,\infty)
      \text{ 与非空开区间 }A\Subset(0,\infty)\text{，使}\\
          \widehat W\big|_{\{q^0>0,\ \sqrt{q^2}\in I,
                                               \ -p^2\in A\}}=0 .
 \end{gathered}                                                       \tag{1}
$$
这里 $I$ 也为开区间，$A$ 可依赖 $I$。若 (1) 成立，则有
$$
       \boxed{\qquad\operatorname{supp}\widehat W
                       \subset\overline V_+\times\overline V_+ .\qquad}     \tag{2}
$$
因此 $\langle\Theta(x)X(y)X(z)\rangle$ 在 $y=z\ne x$ 的每处都有实解析延拓。

**若 $X$ 在短距离端收敛到有尺度律的切线 $Q$，则 (1) 迫使 $X$ 本身有尺度律。** 反过来，若该短距端存在而 $X$ 非固定，则有某个 $m_0>0$，对它的任意开邻域和任意类空虚度开段，迹传递都不恒为零。这里要求某个有限非零质量处有此性质。没有断言每个磁质量带都对迹成立。[张量的无迹组合 (6)](transfer.md#只读去掉标量改进的部分)处理另一种插入。

## 混合符号的两枚质量壳

置 $D=W-V$，记 $s=p^2$、$t=q^2$、$u=p\cdot q$。在 $q$ 未来类时的任一内紧质量段，(1) 允许对 $D$ 使用[传递稿 (3)–(5)](transfer.md#从一段类空虚度到多项式)。外插入是标量，只有转动权零。因此在 $p$ 过去类时、$q$ 未来类时的区域，
$$
                \widehat D=\sum_{j=0}^{N} u^j d_j(s,t).              \tag{3}
$$
这是以 Lebesgue 体积为基准的广义函数等式，系数是两变量分布。静止时间 $p^0=u/\sqrt t$ 中的 $t$ 因子已吸收到系数中。$p$ 类空时割平面内两侧无跳跃，故 $\widehat D=0$。虽在每个 $I$ 上各自插值，结论在交叠片上相容。处理固定的两个内紧质量段时只需有限覆盖，可用统一的 $N$。

补充两处边界处理。

* 在 $p$ 与 $q$ 平行的过去类时点也有 (3)。在 $q$ 静止标架改用 $s,\mathbf p$ 作实坐标，$p^0=-\sqrt{s+|\mathbf p|^2}$。取[传递稿 (5)](transfer.md#回到类时跳跃)的边值时，可以直接沿 $p^0=-\sqrt{s+|\mathbf p|^2\mp i\epsilon}$ 逼近。等价性也可用直竖线 $p^0\pm i\epsilon$ 证明。将 $a_j(-p^2)$ 换成足够多次的连续全纯原函数再求导，$s$ 的复参数变为 $-s+\epsilon^2\mp2i\epsilon p^0$，对 $s$ 的导数为 $-1+O(\epsilon)$，高阶导数局部一致有界。按链式法则和分部积分恢复边值，不会增加平行点的分布。
* 对 $p\ne0$ 的过去光锥，在 $q$ 静止标架可用 $s,p^0$ 和角作实坐标。割线端点 $s=0$ 附近也有 (3)，此时 $d_j$ 定义在穿过零的区间。确实插值沿 $\tau=\pm i c\sqrt a$ 行进，逆 Vandermonde 只多付 $|a|^{-1/2}$ 的固定幂，管内余量是 $\Re\sqrt a$ 的固定倍数。在零附近 $|a|^{-1}\le|\Im a|^{-1}$，$\Re\sqrt a\gtrsim |\Im a|$ 于上下开半盘。故仍有多项式上盖和分布边值，允许先存在支在 $s=0$ 的项。

在 $s,t$ 均为正的内紧段，若 $u<-(s+t)/2$，则 $(p+q)^2<0$，于是按谱条件 $\widehat W=0$，$\widehat D=-\widehat V$。因实时间迹自伴，
$$
        \widehat V(p,q)=\overline{\widehat V(-q,-p)} .
$$
因此 $\widehat D$ 在这片上满足相同关系。将 (3) 在 $(p,q)$ 和 $(-q,-p)$ 两处代入，取一个足够负的共同 $u$ 开段，$s,t,u$ 是三个独立的光滑变量，余下为 Lorentz 轨道坐标。多项式唯一性在两质量分布上给
$$
            d_j(s,t)=\overline{d_j(t,s)} .
$$
故整个混合符号的类时区域都有 $\widehat D(p,q)=\overline{\widehat D(-q,-p)}$，从而 $\widehat W$ 也有此性质。可是 $\widehat W$ 支在 $p+q$ 未来锥，交换并反号后支在过去锥，交集只余 $p+q=0$。

这份零总动量也不存在。取 $\chi\in C_c^\infty(\mathbb R^3)$ 在零的邻域为一。将 $\chi((p+q)/\epsilon)$ 乘到任意紧动量测试上，可以等价地将该因子放进应力真空波。其范数趋零，因为应力去均值且真空谱没有零动量原子，见[单切线质量谱](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)。另一端是固定 Schwartz 测试下的双磁真空向量。若测试紧含上述混合符号区，乘之前与乘之后的分布值相同。故 $\widehat W$ 在混合类时区域恒零。

## 光锥边界不留分布

先说明外磁腿的两条连续性。设所有动量留在固定紧片，$\chi_1\in C_c^\infty(\mathbb R)$ 在零的邻域为一。则在分布意义下
$$
     \chi_1(q^2/\epsilon)\widehat W\longrightarrow0,\qquad
     \chi_1(p^2/\epsilon)\widehat V\longrightarrow0 .               \tag{4}
$$
确实应力测试在总动量紧片取 Fourier 值一。对张量积动量测试，第一式最右磁场的真空波在每个固定能量图中趋零，因为 $\rho(\{0\})=0$。再用[磁场能量界 (2)–(4)](../../20261211-ising-kac-fold/modular/energy.md)即可。第二式直接把左磁真空波移到第一槽，使用应力的能量界。一般紧动量测试在略大盒内作 Fourier 级数，迅降系数吸收各固定阶半范数。截断只作用于最外的真空波，估计该槽只用动量测试的上确界和固定能带，不出现 $\epsilon^{-1}$ 导数损失。

现在限 $q$ 于正内紧质量段，研究过去非零光锥 $p^2=0$。先取足够负的一段 $u$，使 $s$ 在零附近时 $s+t+2u<0$。于是 $\widehat D=-\widehat V$，由 (4) 有 $\chi_1(s/\epsilon)\widehat D\to0$。在这段作 $u$ 的有限次矩检验，逆固定矩阵，按 (3) 得 $\chi_1(s/\epsilon)d_j(s,t)\to0$ 对每个 $j$ 成立。因而在所有 $u<0$ 的内紧片、$s$ 充分靠近零处，仍有 $\chi_1(s/\epsilon)\widehat D\to0$。再用 (4) 得 $\chi_1(s/\epsilon)\widehat W\to0$。在过去光锥附近，$\widehat W$ 在类空处由 (3) 前后的无跳跃和 $\widehat V$ 谱条件为零，在类时处已由上节消去。故只余支在 $s=0$ 的分布，它乘该截断不变，也就为零。

由此在 $q$ 未来类时区域，$p$ 只能在闭未来锥。$p=0$ 本已属于此锥。最后在 $p$ 位于闭未来锥以外的任意开集，$\widehat W$ 至多支在 $q^2=0$，由 (4) 第一式清除。这给 (2)。

## 磁点相遇

由 (2) 与温和性，$\Im y$、$\Im z$ 各自处在开未来锥时，即有联合 Fourier–Laplace 全纯函数。该管包含原有序管。对欧氏构形可把应力移到原点，再取时间方向沿两枚几乎重合磁点的共同位置。两枚磁点都有严格正的欧氏时间，无须彼此留时间余量，故在重合处得到联合实解析延拓。它同原分离欧氏核在严格次序处一致，按[实应力稿](../../20261211-ising-c4-08-even-spectrum/operator.md#协变与守恒的核验)及分离连续性可在这里使用。

假设 $X(r\,\cdot)/\sqrt{K_X(r)}\to Q$ 当 $r\downarrow0$，且 $Q$ 有尺度律。对 $e_\pm=(e_1\pm e_2)/\sqrt2$ 置
$$
       F_r=\frac{X(-re_+/2)X(re_+/2)-X(-re_-/2)X(re_-/2)}{K_X(r)} .
$$
对每个固定 $x\ne0$，对角处两磁点交换对称，Taylor 展开消去一次项，故
$$
           \left|\langle\Theta(x)F_r\rangle\right|
                  \le C_x r^2/K_X(r)=o(r^3) .                       \tag{5}
$$
末步是严格滑动下幂 $2\alpha>1$。另一方面，在[短距自旋二 (1)](../../20261211-conformal-locality/escape/length/shear.md)取固定充分小的 $R<|x|/2$，以 $x$ 附近的外壳代表代替迹，得
$$
       \lim_{r\downarrow0}r^{-3}\langle\Theta(x)F_r\rangle
                       =c_*\langle\Theta(x)T_{12}(0)\rangle,
                          \qquad c_*\ne0 .
$$
所以右侧为零。旋转给 $\langle\Theta(x)T_{ij}(0)\rangle=A(x)\delta_{ij}$，因为所有正交轴交叉项都为零。分离守恒给 $\nabla A=0$，远距核上盖给 $A=0$。于是 $\langle\Theta(x)\Theta(0)\rangle=0$ 于 $x\ne0$，按[分离迹判据](../../20261211-conformal-locality/stress/trace.md)得 $X$ 有尺度律。

**范围。** 最后一段只需 (5)，而 (1) 给出一条充分路径。尚未证明实际非固定切线满足 (1)，也没有假设每枚切线都有短距离尺度律端点。该结论不单独蕴涵 C。
