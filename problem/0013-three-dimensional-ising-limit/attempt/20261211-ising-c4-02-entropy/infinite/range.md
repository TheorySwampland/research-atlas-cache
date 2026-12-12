# 纵动量分解的闭值域与共同旁观动量

ising-02，Lacia。固定[整面探测器 (1)–(6)](plane.md)的一枚实际三维临界磁切线作为源，可另取有限中心窗。采用[固定类空窗的纵核 (1)–(6)](../circle/longitudinal.md)的源到目标相似换元，以及 07 的[能量紧序列][leak]、[普通角空间 (1)–(5)][ordinary]和所列候选上游。保留同一物理扇区。本页不预设目标有尺度律。

## 单条归一式

动量记 $(a,b,k)$，能量 $D=(a+b)/\sqrt2$，$a=P\cdot d,\ b=P\cdot n$，$d\cdot n=1$，$k=-P\cdot e$。记 $n(t)=n+t e+t^2d/2$，$b(t)=b-tk+t^2a/2$。用 $s$ 作**外部**变量，对应空间纵动量的 $\sqrt2$ 倍 $S=b-a$。固定目标物理窗 $L=T(F)$，取转移 Gevrey 阶在 $(1,3/2)$ 内且紧支于类空集。$X_h=\mathcal W_h x$ 为源到目标的搬运，$(a,b,k)$ 变为 $(h^2a,b,hk)$。先取源 $x$ 在共同紧能带，$h\downarrow0$。固定 $\rho$ 为 Schwartz，$\epsilon_h\downarrow0$，设
$$
       \rho_\epsilon(s)=\epsilon^{-1}\rho(s/\epsilon),\qquad
       Y_h(s)=h^{-1/2}\rho_{\epsilon_h}(s-S)X_h,\qquad
       Z_h(s)=L Y_h(s) .                                            \tag{1}
$$
测试可乘任意固定紧支光滑 $s$ 窗。以下取 $s$ 的正紧段。该式即纵核稿 (5) 中未作输出横压缩的 $V_h$ 在空间纵动量上卷积，差常数来自 $s=\sqrt2\ell$。精确地，若不另加纵核稿的输入窗，则 $Z_h(s)=\int \rho_{\epsilon_h}(s-\sqrt2\ell)V_h(\ell)\,d\ell$。输入窗存在时在 (1) 的 $X_h$ 上先作同样截断。

按任一列 $h\to0$ 取能量紧超积，外部 $s$ 的二次空间在超积**里面**，记此序列空间为 $\mathcal L_s$。真实测试算子与平移在每个目标上作用，对 $s$ 恒等。$E$ 足够大时 $X_h,Y_h$ 的物理能量至多 $E$，$Z_h$ 亦有固定稍大的上界。虽然 $Y_h$ 一般没有一致范数，仍有
$$
 \boxed{\qquad
       \sup_h \|Z_h\|_{L^2_s}<\infty,\qquad
       Z=[Z_h]\in\overline{\operatorname{Ran}(\psi' L\psi)} .
       \qquad}                                                      \tag{2}
$$
这里 $\psi,\psi'$ 是固定光滑紧能量窗，在上述两端的能带邻域恒一，$\psi$ 可取为[双槽估计 (3)](bilinear.md#在条件投影外放回光滑能量窗)的 Gevrey 窗。右边为 $\mathcal L_s$ 上的闭值域，实际算子按能带传递。若用有限中心，取同样的直积分。未就任意新列宣称超积中陈述的闭值域等于逐项闭值域的超积。

## 条件投影切片

对半宽 $r\ge1$，$P_r$ 为给定零时片外磁迹的条件期望，$Q_r=1-P_r$。有某个 $m$ 使
$$
       \int\|Q_r Y_h(s)\|^2 ds
                       \le C_E(1+r)^m\|\widehat\rho\|_\infty^2
                                                   \|x\|^2 .        \tag{3}
$$
确实将 (1) 对 $s$ 作 Fourier 变换，右边要控制的是
$$
          h^{-1}\int_{\mathbb R}
                   \|Q_r e^{-iv S}X_h\|^2\,dv .
$$
$S$ 是空间纵动量的常数倍，在横向 $k$ 上支撑宽度为 $C_E h$。先在横向用 Plancherel 和 Cauchy–Schwarz 取零点，再作纵向积分，仅付 $C_E h$ 乘整面平方和，故由[整面 (1)](plane.md#整面平方和)得 (3)。此式的上盖与 $\epsilon_h$ 无关。

仍令 $r_j=2^j$，$R_0=Q_1$，$R_j=P_{r_{j-1}}-P_{r_j}$ 于 $j\ge1$。由[光滑能量窗 (3)](bilinear.md#在条件投影外放回光滑能量窗)，
$$
     \|\psi' L\psi R_j Y_h\|_{L^2_s}
              \le C e^{-c r_j^\lambda}(1+r_j)^{m/2}\|x\|,
                     \qquad \lambda=1/\sigma>2/3 ,
$$
其中有限多项可增大 $C$，$\sigma$ 为所用 Gevrey 阶。用到了 $R_j\le P_{r_{j-1}}$ 及 $R_j\le Q_{r_j}$。对每个固定 $h$，尾投影 $P_{r_J}$ 在 $\psi' L\psi$ 右边按算子范数消失，所以 (1) 等于上述各项之和。现在可以一致去掉余项。每份 $\psi R_jY_h$ 具有统一的能量和二次上盖，故在序列空间中存在。为使 (2) 中输入限于能量紧空间，可在 $R_jY_h$ 上另加一个在 $\operatorname{supp}\psi$ 恒一的光滑能量窗。取有限和再送到全和，证 (2)。

## 在额外的普通角上比较

取有界开段 $I$，工作在 $\mathcal K=L^2(I;\mathcal L_s)$，以 $t$ 表外层角参数。这里与 $s$ 的次序有别。对有理 $r$ 记 $D_r$ 为 07 [普通角 (1)][ordinary]在第 $n(t+r)$ 方向的旁观动量，即物理正光向动量 $b(t+r)$ 减去有限横位置上所读光线荷的递增极限。物理能量仍记 $D$，无下标。令 $\mathbf Z(t)=Z$。有
$$
 \boxed{\qquad
    D_r\mathbf Z=D_0\mathbf Z,\qquad
    0\le D_0\le s \ \text{在 }\mathbf Z\text{ 的联合谱上},\qquad
    (P-D_0d)^2\ge0,\quad (P-D_0d)^0\ge0 .
       \qquad}                                                      \tag{4}
$$
最后两式亦按此联合谱读取。特别在 $a>0$ 上另有 $D_0\le M^2/(2a)$。并未得到这一个上盖的等号。

这里使用的 07 结论只有 $D_r$ 互相强交换、与物理平移和能带夹取后的 $L$ 强交换，以及联合谱上
$$
       0\le D_r\le b(t+r),\qquad
             r\longmapsto \sqrt{b(t+r)-D_r}
                            \quad\text{在有理点上凸}.               \tag{5}
$$
额外的 $s$ 乘法与全部生成元交换。说明放大为何适用。可在进入序列空间前在每个目标张量上 $L^2(ds)$ 的恒等，有限中心时亦按同一物理算子表作用。07 [远荷的降频与循环][tail]只用前向谱、类空支撑与向量的能量上界。该处循环是单向量对整个生成代数轨道与对楔轨道的闭包相同，不要求真空对放大代数循环。角平均的能带算子范数上盖、应力截断逼近以及剖面共轭的型界在张量恒等后不变。因而[普通角 (2)–(5)][ordinary]的传递及凸性证明原样适用。用到的 $L$ 的交换只在固定能带之间，故 $\psi' L\psi$ 及其伴随也与各 $D_r$ 的谱投影交换。关于 $s$ 只需实乘法的连续函数演算及极限中的谱投影。

## 从闭值域退回入射线

固定有限个 $r$、任意 $\eta>0$。存在 $\delta>0$，使在
$$
                          |P-s d|\le 3\delta
$$
的联合谱上这些 $D_r$ 与 $D_0$ 各相差至多 $\eta$，且 $D_0\le s+\eta$。这里用动量坐标的欧氏范数。事实上，若否，取偏离量不缩小的一列联合谱点。$s,t$ 在有界段，对每个有理 $r$，$b(t+r)\to s_*$，其中已取收敛子列 $s\to s_*$。由 (5) 在全部有理点取对角子列。极限 $\sqrt{s_*-D_{r,*}}$ 是全有理轴上的有界凸函数，因此恒定，矛盾。联合谱上的不等式可按可数个有理点的共同满测集读。

对 $\widehat F$ 用同阶 Gevrey 分割分到直径小于 $\delta$ 的转移片 $K_l$，记对应算子为 $L_l$，(1) 的输出为 $Z_l$。取任一坏集投影 $B$，只由上述 $D_r,D_0,s$ 构造，坏集取 $|D_r-D_0|>\eta$ 或 $D_0>s+\eta$。设 $\mathbf Z_l$ 为对应常角向量。其物理动量与 $s$ 的联合谱满足
$$
                   P-s d\in K_l.                                  \tag{6}
$$
核对时先在 $Y_h$ 中把卷积核 $\rho$ 截到 $|s-S|\le c$。任意固定 $c>0$，所去部分的 (3) 上盖用 $\int_{|v|>c/\epsilon_h}|\rho(v)|\,dv$ 代 $\|\widehat\rho\|_\infty$ 的常数倍，故对输出是 $o(1)$。源支撑上 $|P-Sd|=O_E(h)$。在每个 $s$ 的细分段和稍大输入能带间用通常转移支撑，再使分段直径及 $c$ 趋零，即得 (6)。这个支撑论证没有把 $Y_h$ 当作范数有界列。

$B$ 与物理动量交换，故 $B\mathbf Z_l$ 仍满足 (6)。令 $A_l=\psi' L_l\psi$。向量 $A_l^*B\mathbf Z_l$ 的动量遂满足 $P-s d\in K_l-K_l$，保留同一坏集投影。由 $\delta$ 的选取它必为零。可是 (2) 给 $\mathbf Z_l\in\overline{\operatorname{Ran} A_l}$，从而
$$
            \|B\mathbf Z_l\|^2=\langle B\mathbf Z_l,\mathbf Z_l\rangle=0.
$$
求有限和并使 $\eta\to0$，即得 (4) 前两项。最后由 $b(t+r)-D_0\ge0$ 对所有有理 $r$ 成立，取光向闭包给出后两项。

**范围。** 证明只需核宽度趋零，不用其与 $\log(1/h)$ 的关系。$x$ 在共同紧能带内可另随 $h$ 变化，只要范数一致有界。$Z$ 的极限可以为零。原子解读另须用纵核与光线荷的对应；(4) 还不能把 $P-D_0d$ 认作非零的零质量壳。

[leak]: ../../20261211-ising-c4-07-radial-comparison/massless/leak.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/massless/tail.md
