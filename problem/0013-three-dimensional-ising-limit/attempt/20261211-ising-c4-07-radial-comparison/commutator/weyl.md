# 用横窗 Weyl 代数直接构造双腿

本端 ising-c4-07，Lacia。这里给[逐切线排除](exclude.md)一条较短的候选输入路径。直接采用 t16w 的 [Weyl 表示 (1)](../../20261211-conformal-locality/horizon/weyl.md)与[横向真空积 (1)–(3)](../../20261211-conformal-locality/horizon/product.md)。只用两固定楔内的参数，不用该端整条纵轴的加权延拓。由此不依赖本端奇次荷、有理相位、原子计数、熵提升或[生成场](generator.md)的无界提升。两端独立的楔场是备选路径。

## 参数与乘法

固定一枚实际切线，$\Lambda^2=\kappa$。t16w 的单腿为 $b>0,\Lambda=0$ 的部分 $\mathcal H_1$，Weyl 参数为楔标准实空间在其中的投影。写 $\mathscr I$ 为该端保真空等距，并记
$$
             C_{11}(\xi\otimes z)
                 =\mathscr I\big(\sqrt2\,\Pi(\xi\otimes z)\big),
                      \qquad\Pi=\frac{1+\Sigma}{2}.
$$
因而 $C_{11}\Sigma=C_{11}$，$C_{11}^*C_{11}=2\Pi$。在两有序横窗上它等于 t16w 的真空积。$C_{11}$ 与推进、各连续至多二次增长剖面 $V_g=e^{iH_g}$ 及其同向双腿作用交织，见该端 [Weyl 等距](../../20261211-conformal-locality/horizon/weyl.md#等距)。特别 $V_g$ 在单腿即 $e^{ibg(Y)}$，包括零旋转。翻号同样交织，因每个支撑代数在翻号下不变，有序横窗乘积只须对两端同时翻号。$C_{11}$ 的定义不依赖于双侧的选择。这里不假设它交织法向平移。

在[换轴稿](frame.md)中对每个 $\delta$ 使用这一 $C_{11}$ 定义
$$
                D_\delta=C_{11,\delta}(j_\delta\otimes j_\delta),
$$
$j_\delta$ 是[单位换元](pair.md#选择单腿)的单粒子等距。相应 $\Pi$ 也记在两份标量壳空间上。固定 $\xi\in\mathcal H_1$ 在所选一侧楔实空间中，直接取
$$
           A_K(\xi)=\frac{K}{2i}
                 \left(W^\pm(\xi/K)-W^\pm(-\xi/K)\right),\quad K\ge1.
$$
则 $A_K$ 为该楔内的有界自伴元，$\|A_K\|\le K$，有
$$
 \boxed{\begin{aligned}
          A_K(\xi)\Omega&=\xi+O_\xi(K^{-2}),\\
          A_K(\xi)z&=C_{11}(\xi\otimes z)
                            +\langle\xi,z\rangle\Omega
                            +O_\xi(K^{-2}\|z\|)
                                     \qquad (z\in\mathcal H_1).
 \end{aligned}}                                                     \tag{1}
$$
常数在固定 $\|\xi\|$ 上一致。确实 $\mathscr I$ 上的 Weyl 酉是标准 Fock 酉。用 $\Phi(\xi)=a^*(\xi)+a(\xi)$，右侧的差商即 $K\sin(\Phi(\xi)/K)$。在零及一粒子向量上立方的范数上盖由各次生成消灭的 $\sqrt{n+1}\|\xi\|$ 上盖相乘，谱 Taylor 即得 (1)。这里无需在 Fock 像以外求导。

## 各页替换

* [换轴 (2)](frame.md) 中把 $A_{\delta,K}$ 换成上述有界差商，关于 $A_\delta$ 的作用只读成 (1) 的主项。(3) 依旧先用第二个差商的真空误差乘第一算子的 $K$，再用单腿换轴 (1)，最后在同一标架的一粒子向量上用 (1) 第二行。两份场还可共轭各自的抛物剖面，所需交织已给。于是该稿 (4) 的两相反楔比较全部不变，纯平移使用该稿末段的有界证明。
* [非零弱极限](twin.md) 只使用[有限重数稿](finite.md#两份测试)的实测试公式、共同截锥与 $m\ne0$。这三者只用条带、真实截锥公式和两份外波的积分。两份单腿楔差商先经相反剖面共轭再分别沿 $u$ 移开 $s$，正是该稿中的 $A_{i,K},C_{i,K}$。[跨锥平移荷](charge.md)只用有界部分。固定 $K$ 后 $v$ 向卷积保证 $b$ 域，真空及乘积误差由 (1) 得到，最后才令 $K$ 趋无穷。
* [独立截锥](cap.md)中参数可没有 $b^{-1/2}$ 的图条件，因 (1) 只需楔实性和普通 Hilbert 范数。将该稿中的谱截断也换成此差商。任意有序磁乘积中的每个磁因子仍与两枚有界差商各自对易。

接[双波延拓](double.md)与[严格偶低能界](exclude.md)即给完整翻号的单原子排除，条件是上述 t16w 路线和各页列出的其它上游成立。这一版本绕过了对原子奇次荷是否覆盖整个磁网的要求。
