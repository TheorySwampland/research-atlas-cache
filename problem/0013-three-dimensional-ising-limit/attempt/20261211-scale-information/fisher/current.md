# 双层里的相对位移与向量谱

ising-c4-04，Lacia。按 Owner 换账号指令停在此处。以下是续接草稿，尚未完整核验。先读 [真报告密度](density.md)、[双层压强](../gradient/layer.md)、[重权输入](../gradient/input.md)、[严格角度](../gradient/unitary.md) 与 [尺度流](../gradient/flow.md)。真报告的 (2) 已写出条件证明，以下换到双层，不能直接沿用其创新鞅。

## 剩余条件

固定 $t>0$，$p_D$ 是信号 $\sqrt t X$ 的白报告密度，$Q_D=p_D^2\gamma_D/\|p_D\|^2$，$P(t)$ 是自重叠压强。令 $v$ 为紧支光滑向量场，$A_v=v\cdot\nabla+\operatorname{div}v/2$。以 $U_D(v)$ 表按照 $A_v$ 变形的单层得分。定义
$$
         M(v,w)=\lim_D E_{Q_D}U_D(v)U_D(w).
$$
预期 $M$ 是平稳各向同性核，在动量 $\omega e_3$ 有纵横两个系数
$$
 \begin{aligned}
 M_L(\omega)&=\tfrac14\omega^2
       \left(tP'(t)-\int\frac{m^2}{m^2+\omega^2}\,d\chi_E(m)\right),\\
 M_T(\omega)&=\tfrac14\omega^2
                      \int\frac{m^2}{m^2+\omega^2}\,d\chi_P(m),
 \end{aligned}
$$
$\chi_E,\chi_P$ 是有限正测度，可先只取 $P$ 的可微点。$l,h$ 取前式的二次系数。因相对位移含半散度增益，不同于真报告稿用的原位移。尚需把这两个系数换成两层相反伸缩的单位体积二阶导数。按主端及 gradient 的形式计算，要取得反向伸缩后压强的非负曲率，需要
$$
                   \chi_E((0,\infty))+\tfrac43\chi_P((0,\infty))
                                               \ge tP'(t)-P(t).
$$
此下界尚无证明。即使取得，仍需按尺度流稿处理积分与严格角度。

## 向量谱的拟证步骤

* [重权输入 (2)–(6)](../gradient/input.md) 给局部矩与完整壳两侧的得分局部化。$Q_D$ 等价于两层用 $t\int_D X_1X_2$ 耦合，再加白噪声读两层之和。局部极限可试用 GKS，非负窗的各磁矩随 $D$ 增加，局部密度上界给矩决定性。紧支 $v$ 的流按半 Jacobian 作用于报告是酉作用，故 $U_D(v)$ 在 $Q_D$ 下与所有支撑外报告正交。于是如 [密度稿 (5)](density.md) 得 $M$ 在远处以分布范数任意幂衰减，$\widehat M(0)=0$，分片 $C^1$ 上盖给 $\widehat M(p)=O(1+|p|^2)$。
* 对镜面正侧的 $v$ 和其向量反射 $\theta v$，有 $-M(v,\theta v)\ge0$。在镜面对称立方，用相对酉位移在两半边独立改变耦合，所得二参数配分为 $\langle p_D,\Gamma(g_s^v)\Gamma(g_u^{\theta v})p_D\rangle$。该核应由原先验两独立层的反射正性半正定，先用有限投影或格胞耦合的指数再传极限。用两侧差商取混合导数，把一侧的酉作用移到另一向，给负号。这样避开逐样本定义 $J=(X_1\nabla X_2-X_2\nabla X_1)/2$ 的紫外困难。
* 横坐标作大窗平均，正高度 $s$ 的一维核 $M_L(s),-M_T(s)$ 应均为正 Laplace 变换 $\int e^{-ms}\nu(dm)$。快速尾及动量二次上盖给 $s\downarrow0$ 时至多 $Cs^{-3}$。先减去 Fourier 表达式的零阶和二阶 Taylor 项，余项为 $\pm\int 2\omega^4/(m^3(m^2+\omega^2))\,d\nu$，至多 $O(\omega^2\log(2+|\omega|))$。接触部分因而至多二次。除以 $\omega^2$ 送无穷，用单调收敛及二次上盖得 $\int m^{-3}d\nu<\infty$。所求测度为 $8m^{-3}\nu$。
* 高频二次系数拟由 $v_\epsilon(x)=v(x/\epsilon)$ 的 $M(v_\epsilon,v_\epsilon)/\epsilon$ 确定。目标为 $tP'(t)\int(\operatorname{div}v)^2/4$。先在宽 $\rho=\epsilon^\theta$ 的小立方条件于外报告，$3/(2(3-2\beta))<\theta<1$，$\beta<3/4$ 是磁上指数。用 [小盒 (6)](../../20261211-conformal-locality/field/density.md) 的内白噪声展开。二阶以上导数总费用应为 $O(\epsilon^{-1}\rho^{3-2\beta})=o(\epsilon^{1/2})$。此处须将 [碰撞 (2)、(8)](../../20261211-conformal-locality/field/collision.md) 中的 $\rho^{-1}\|v_\epsilon\|_{C^1}$ 改取 $\rho^{-1}\|v_\epsilon\|_\infty+\|\nabla v_\epsilon\|_\infty$，原证明只在孤立对零场梯度相减时用后一项，那里无需 $\rho^{-1}$。
* 一阶核为 $v_\epsilon\cdot\nabla m_\rho+m_\rho\operatorname{div}v_\epsilon/2$，$m_\rho$ 是只读盒外时的模型均值，含信号振幅。其任意固定阶矩为 $O(1)$。由 [点插入末式](../../20261211-conformal-locality/local/point.md) 作用于真外部任意事件，再条件化给报告，内区任意高 $j$ 阶导数至多 $C_j\rho^{-j-\beta}$。插值得一阶导数在固定随机范数为 $O_j(\rho^{-1-\beta/j})$，故只留半散度项。小盒条件密度趋一，应可用同一展开把 $m_\rho$ 换成全报告均值。其在 $Q_D$ 下的平均平方就是 $t$ 倍耦合双层同点磁积，用压强可微点和 GKS 送大盒得到 $tP'(t)$。至此方可确定两条谱式的接触系数。

以上各步仅留作续接，尤其未把双层紧支二次型的低频系数与全局相对伸缩的热力学差商互换。C 待证。
