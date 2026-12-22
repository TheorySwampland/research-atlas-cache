# SU(3) 的嵌入渠道匹配

## 结论与输入

本轮研究同一个实际 SU(3) 核心候选态在全部开放渠道上的精确消光。结果是无阈值外部估计的改进、完整闭渠道消元和同一核心的出射振幅公式；实际匹配核仍未判定。

本文件记录首次增量。其后的 [指数场与核心迹检验](exponential-field.md) 在相同实际构造上证明零辐射场的正指数矩，并建立精确因子化 \(T_E=-S_EZ_E\)；没有改变本文的共同核或全局未解决状态。

固定来源为 cache 的 f6d78d1b50b038870c717a2a617c6b940d15be7b、BFSS 主仓的 5394bf6c33dceef59993e4a8b5145716daa3bcfa，以及 [Qi v1](https://arxiv.org/html/2611.31649v1#S3.SS2)。来源的逐文件 SHA 与读取范围列在 [来源记录](../input/source.json)。

本推导使用主仓已登记的下列研究结果作为输入：

| 输入 | 在本轮中的作用 |
| --- | --- |
| [零阈值渠道判据][criterion]、[普通类型的渠道构造][sector] | 选定扇区；证明全部允许子态属于同一个紧预解式 SU(2) 子空间 |
| [全局外部 Feshbach 构造][feshbach] | 固定实际投影、正谱隙补空间、完整非局域相互作用及重建 |
| [畸变外部匹配][exterior] | 带导数源的 Green 核、物理出射幅、光学恒等式 |
| [阈值 conormal 响应][lap]、[固定尾部的高行预解式][complex] | 非实能量上的实际外部逆及其加权边界值 |
| [有限核心辐射矩阵][finite] | 完整紧边界、高边界模与内部 Dirichlet 极点的精确有限化 |
| [核心 Fano 消元][fano]、[边界辐射秩][rank] | 已有同一核心振幅公式；已有满行秩结果的准确范围 |
| [batch 108][batch108] | 最新实际提取、源响应及仍保留的核心和补空间项 |

这些文件中的全局构造有各自的既有证明链；本轮不把它们重新宣称为已独立重证的结果。以下从这些明确输入推出的估计与消元是本轮正文。Qi 的完备性单独标明，不能补足核心核判定。

## 固定扇区与能窗

令
\[
\lambda=(9,9,9,0),\qquad C=+1,
\qquad
\mathscr H=\mathcal H_{3,\lambda,+}.
\tag{1}
\]
采用主仓的 Clifford 奇偶约定，普通整数旋转类型对应偶费米子宇称。这里的投影是普通 Spin(9) 与颜色共轭投影，均与物理 Hamiltonian 对易。没有以依赖归一化超荷的 superspin 替代局部边界投影。

\(\lambda_3>4\) 排除该扇区的 \(1+1+1\) 标量渠道。激发二聚体的 \(2+1\) 渠道仍明确存在：主仓 [普通类型构造][sector] 给出
\[
\chi(|B|)\left[\det(w_i\!\cdot B^a)_{i,a=1}^3\right]^9s,
\tag{2}
\]
其中 \(s\) 是偶的 Spin(9)\(\times\)SU(2) 费米子单态，\(w_i\) 为三个复各向同性最高权向量。这个非零物理向量的内部类型是 \(\mu=\lambda\)。改变径向支撑得到无限维内部类型空间。

相对 Clifford 纤维与球谐满足
\[
F_{\rm rel}=44_+\oplus84_+\oplus128_-,
\qquad \mathcal H_2(S^8)\simeq44,\qquad
\mathbf1\subset44\otimes\mathcal H_2.
\tag{3}
\]
故 \(\mu=\lambda\) 可经 \(44_+\) 与二次球谐耦合到 (1)，且颜色共轭号为 \(+(-1)^2=+\)。

所有允许的内部类型必须一起保留。定义
\[
\mathcal B=
\left\{\mu:\ \mathcal H_{2,\mu}\ne0,\
\exists\,(\sigma,\ell),\
\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\lambda,V_\mu\otimes\sigma\otimes\mathcal H_\ell)\ne0,\
p_\sigma(-1)^\ell=+
\right\}.
\tag{4}
\]
[零阈值判据][criterion] 证明：当指定的 fully split 渠道缺席时，所有这些类型都位于同一个 SU(2) 标量渠道补空间，且整个补空间有紧预解式、零核为空。其核心算子事实是
\[
(H_2+1)^{-1/2}P_{\rm miss}
=(1-J_{\rm sc,2}J_{\rm sc,2}^*)(H_2+1)^{-1/2}P_{\rm miss}
\quad\text{为紧算子}.
\tag{5}
\]
其中 \(J_{\rm sc,2}\) 是主仓的 SU(2) 标量渠道等距嵌入。这是整个约化和的紧性，不是分别对每个类型应用紧性后求和。

于是允许内部算子
\[
h_{\rm adm}
=H_2\big|_{\widehat\bigoplus_{\mu\in\mathcal B}\mathcal H_{2,\mu}}
\tag{6}
\]
的不同本征值可排列为
\[
0<e_1<e_2<\cdots,\qquad e_j\longrightarrow\infty.
\tag{7}
\]
它们是实际内部本征能，不由数值近似定义。这里的紧性与正性沿用 (5)，并未重复阈值以下的结合能估计。

先设
\[
I_0=\left[e_1+\frac{e_2-e_1}{3},
e_1+\frac{2(e_2-e_1)}3\right].
\tag{8}
\]
为同时避开 Qi 全物理空间的阈值约定，记
\(\mathcal T_3=\{0\}\cup\sigma_{\rm pp}(H_2)\)。
采用 Qi §4.4 与 Appendix F.4 的局部有限性输入，
\(\mathcal T_3\cap I_0\) 有限。取
\(\operatorname{int}I_0\setminus\mathcal T_3\) 最左侧非空连通分量的中间闭三分之一，固定为 \(I\)。因此
\[
I\Subset(e_1,e_2),\qquad
\operatorname{dist}(I,\mathcal T_3)>0.
\tag{9}
\]
这一定义只使用谱次序。后面的实际外部构造只需要所选扇区的阈值间隔；这个额外缩小使其也满足 Qi 的全阈值约定。

在整个 \(I\) 上，开放的内部能量值只有 \(e_1>0\)。开放输出空间仍可能具有很大的维数。

## 全部简并与物理渠道

令 \(\mathscr K_e=\ker(H_2-e)\) 为完整内部本征空间，定义
\[
\mathscr C_e=
\operatorname{Hom}_{\operatorname{Spin}(9)}
\left(V_\lambda,
[\mathscr K_e\widehat\otimes F_{\rm rel}
\otimes L^2(S^8)]_{C=+}\right).
\tag{10}
\]
只在耦合到指定物理扇区后取这个空间；不选取简并能级中的单个内部向量。开放输出为
\[
\mathscr R_E=V_\lambda\otimes\mathscr C_{e_1},
\qquad k(E)=\sqrt{2(E-e_1)}.
\tag{11}
\]
记 \(d_1=\dim\mathscr C_{e_1}\)。
若 \(m_e(\mu)\) 是内部本征空间中 \(V_\mu\) 的重数，则
\[
\dim\mathscr C_e
=\sum_\mu m_e(\mu)
\sum_{\substack{\sigma,\ell\\p_\sigma(-1)^\ell=+}}
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_\lambda,V_\mu\otimes\sigma\otimes\mathcal H_\ell).
\tag{12}
\]
固定能量以下、能耦合到本扇区的内部总维数有限；固定 \(\lambda,\mu,\sigma\) 的允许球谐次数也只有有限个。因此 (11) 有限维。三个标号化的 pair 是同一个物理 \(2+1\) 渠道的规范/Weyl 相关嵌入，物理重构先于取范数；不把它们另算成三个独立概率。

下面把共同的 \(V_\lambda\) 因子按 Schur 引理分离，在完整多重度空间计算。所有内部简并、相对 Clifford 分量、允许球谐和 Clebsch–Gordan 重数均留在指标 \(a\) 中。

选择固定内部谱窗 \(\Pi_\Lambda\)，包含 \(I\) 以下的全部允许内部态，并使其补空间底高于 \(\sup I+4\delta\)，\(\delta>0\)。窗内高于 \(I\) 的所有态保留为闭渠道。窗外无限多个态由实际带谱隙补空间逆精确消去。

径向酉变换 \(u(r)=r^4f(r)\) 后，每条保留渠道的自由能量算子为
\[
F_{0,a}(E)=
-\frac12\partial_r^2+
\frac{(\ell_a+3)(\ell_a+4)}{2r^2}+e_a-E,
\quad r>R.
\tag{13}
\]
开放块 o 为 \(e_a=e_1\)，闭合块 c 为 \(e_a\ge e_2\)。不存在阈值块。

## 实际外部算子与所用空间

固定
\[
1<s<\frac54.
\tag{14}
\]
令 \(X_q\) 为范数
\[
\|u\|_{X_q}^2
=\|r^qu\|_2^2+\|r^qu'\|_2^2
\tag{15}
\]
有限的径向一阶图空间，\(X_q^0\) 加内边界零迹。源空间 \(Y_q\) 由
\[
g=g_0+\partial_rg_1,\qquad
r^qg_0,r^qg_1\in L^2
\tag{16}
\]
及其表示的下确界范数定义。边界 conormal 使用完整形式定义，不能把一个未支付的边界 delta 视为 (16) 中的内部源。

[全局 Feshbach 输入][feshbach] 给出一个固定实际等距嵌入 \(\mathcal I\)、物理投影 \(P=\mathcal I\mathcal I^*\)、补投影 \(Q_{\rm f}\)，以及
\[
L_{\rm f}-E\ge\delta,\qquad
R_{\rm f}(E)=(L_{\rm f}-E)^{-1}.
\tag{17}
\]
其完整 coupling 形式记为 \(B\)。实际保留能量形式及重建为
\[
F_E=F_0(E)+V_E,\qquad
\mathcal T_E=\mathcal I-R_{\rm f}(E)B,
\tag{18}
\]
\[
V_E:X_q^0\to Y_{q+5/2},\qquad
\|V_E\|_{X_{-s}^0\to Y_s}
\le C_I R^{2s-5/2}.
\tag{19}
\]
\(V_E\) 是完整的 Hermitian 非局域形式。它含快模、Gram、内部高能级、坐标和切断反馈，不被替换为一个领先 Yukawa 项。非零边界数据先减去紧 collar extension；(19) 的小量只作用在剩余零迹部分。

## 先建立实际边界值

这里使用 Dirichlet 外部算子的边界值。完整父算子在待判定 \(E\) 上是否有本征值不进入这一构造。

[阈值 conormal 输入][lap] 已在一个共同复条带证明
\[
\|G_0(z)\|_{Y_s\to X_{-s}^0}\le C R^{2-2s},
\qquad
\|V_z\|_{X_{-s}^0\to Y_s}\le C R^{2s-5/2},
\tag{20}
\]
以及这些映射的适当边界范数连续性。投影和嵌入不随能量改变。复能量连续性的实际恒等式是
\[
V_z-V_E
=-(z-E)B^*R_{\rm f}(z)R_{\rm f}(E)B.
\tag{21}
\]
两个补空间逆由共同谱隙及相同加权 coupling 图控制。[固定尾部输入][complex] 与 [阈值 conormal 输入][lap] 支付的是完整 Schur 形式的这个复条带估计。

先把 \(R\) 选到满足这个已有复条带构造，再使用后面的实轴改进。令
\[
G(z)=G_0(z)(1+V_zG_0(z))^{-1}.
\tag{22}
\]
Neumann 级数在 (20) 的空间收敛，且有 incoming/outgoing 边界值。对非实 \(z\)，右侧解实际零迹方程；因其自由源属于 \(H^{-1}\)，普通非实自由逆使解属于 \(H^1\cap L^2\)。完整补空间重建属于物理形式域，因此自伴性与非实 resolvent 唯一性把它识别为真正的物理外部逆。

准确的复能量重建必须使用反射参数：
\[
\boxed{
\mathscr R_{\rm ext}(z)
=R_{\rm f}(z)Q_{\rm f}
+\mathcal T_zG(z)\mathcal T_{\bar z}^{\,*}.
}
\tag{23}
\]
不能把最后一因子写成 \(\mathcal T_z^*\)。

对本轮所需的紧 collar 物理 \(H^{-1}\) 源，反射 source map
\[
\mathcal T_{\bar z}^{\,*}s
=\mathcal I^*s-B^*R_{\rm f}(z)Q_{\rm f}s
\tag{24}
\]
有每个所需的有限径向源权重；非局域尾由补空间的分离支撑估计支付。主仓的重建图把 (22) 的边界连续性转移到加权物理形式图及 \(L^2_{-s}\)，紧 collar 内有局部 \(H^1\) 正则性；这不额外断言所有笛卡尔导数都具有相同全局权重。特别有
\[
\mathscr R_{\rm ext}(E\pm i0):
L^2_s\longrightarrow L^2_{-s}.
\tag{25}
\]
因此后文在实际 collar 源及其有限维像上使用的 resolvent 虚部确实存在。全父 resolvent 没有在此被逆掉。

Qi 定理 3.1 的输入为
\(\Omega_\pm\Omega_\pm^*=P_{\rm ac}(H_3)\) 及无奇异连续谱。它保留 \(P_{\rm pp}(H_3)\)。其全父物理 LAP 的能窗还要避开父本征值，不能替代 (20)–(25) 的外部构造，更不能直接提供下面的核心单射性。

## 无阈值收缩估计

在固定 \(I\) 上，开放波数及闭合衰减率有共同正下界：
\[
k_a(E)\ge k_*>0,\qquad
\kappa_b(E)=\sqrt{2(e_b-E)}\ge\kappa_*>0.
\tag{26}
\]
有限的角动量次数已固定。把 \(R\) 选在对应转向半径之外，开放 Dirichlet Green 核及其一阶核导数一致有界。[外部匹配输入][exterior] 的这些具体核与
\[
\int_R^\infty r^{-2s}\,dr
=\frac{R^{1-2s}}{2s-1}
\tag{27}
\]
给出
\[
\|G_{0,\rm o}^{\pm}(E)\|_{Y_s\to X_{-s}^0}
\le C_I R^{1-2s}.
\tag{28}
\]
带导数源的混合核导数还含局部对角项；其加权乘法范数为 \(O(R^{-2s})\)，不超过 (28)。

闭合核受 \(C e^{-\kappa_*|r-t|}\) 控制，权比可被指数吸收。加权 Schur 估计给出
\[
\|G_{0,\rm c}(E)\|_{Y_s\to X_{-s}^0}
\le C_I R^{-2s}.
\tag{29}
\]
同样的微分核估计处理 (16) 的全部源，不需要假设源是 \(L^2\) 乘法项。

合成 (19)、(28)–(29)，得到本轮改进：
\[
\boxed{
\|V_EG_0^\pm(E)\|_{Y_s\to Y_s}
+\|G_0^\pm(E)V_E\|_{X_{-s}^0\to X_{-s}^0}
\le C_I R^{-3/2}.
}
\tag{30}
\]
阈值统一估计中的 \(R^{-1/2}\) 来自阈值 Green 的 \(R^{2-2s}\)；这里不存在该块。

本式作用于同一个已经建立物理 LAP 的外部算子，故
\[
G_E^+=G_0^+(1+V_EG_0^+)^{-1}
\tag{31}
\]
就是 (22) 的实际边界值。没有仅凭一个实轴 outgoing 形式解推定 resolvent 边界值。

所有常数可依赖固定扇区、完整保留谱窗及阈值间隔。没有得到随能量或角动量统一的常数。

## 同一个核心数据的全部振幅

先取主仓 [完整有限核心构造][finite] 的一个固定图。其坐标包含有限低边界空间和完整保留内部 Dirichlet 谱窗 \(Z\)。\(Z\) 含本能窗附近的全部极点，因此不因遇到内部本征值而停止。

在完整紧边界上，增广匹配为
\[
\widehat M(E)=
\begin{pmatrix}
\Lambda_{\rm int}^{\rm reg}(E)+\Lambda_{\rm ext}^+(E)&C_Z^*\\
C_Z&D_Z-E
\end{pmatrix}.
\tag{32}
\]
选择有限边界投影 \(\Pi\)；它包括 \(Z\)，其补投影只作用在高边界模。设
\[
D_{\rm hi}=Q_{\rm hi}\widehat M Q_{\rm hi},\qquad
\mathcal L_Ec=
c-D_{\rm hi}^{-1}Q_{\rm hi}\widehat M\Pi c.
\tag{33}
\]
局部 ellipticity 支付 \(D_{\rm hi}^{-1}\)。这是精确 lift，不是删除高模。令 \(b_E(c)\) 为 \(\mathcal L_Ec\) 的完整物理边界值。

取一个固定线性紧 collar extension \(e_{b_E(c)}\)，定义
\[
s_E(c)=(H_3-E)e_{b_E(c)},\qquad
j_E(c)=\mathcal T_E^*s_E(c)
=\mathcal I^*s_E(c)-B^*R_{\rm f}(E)Q_{\rm f}s_E(c).
\tag{34}
\]
这里第一个式子定义为外部零迹测试空间上的形式反对偶源：
\[
\langle v,s_E(c)\rangle
=q_{\rm ext}(v,e_{b_E(c)})
-E\langle v,e_{b_E(c)}\rangle,
\qquad v\in D(q_{{\rm ext},D}).
\]
它不表示先把非零迹的 extension 延零到核心再求分布导数，因而没有偷偷加入界面 delta。
每一项来自同一个 \(c\)。特别是第二项完整保留物理补空间对源的再注入。\(j_E(c)\) 具有所需权重，却一般不是紧支撑。

记 \(\phi_a\) 为自由实 Dirichlet 解，
\(\phi_a(R)=0,\ \phi_a'(R)=1\)，
\(h_a^+(r)=e^{ik_ar}(1+O(r^{-1}))\)。
定义自由光学归一化源振幅
\[
(\Gamma_0g)_a
=\frac{\sqrt{2k_a}}{h_a^+(R)}
\langle\phi_a,g\rangle,\qquad a\in{\rm o}.
\tag{35}
\]
由 \(\phi_a,\phi_a'\) 的一致界，
\[
\|\Gamma_0\|_{Y_s\to\mathbb C^{d_1}}
\le C_I R^{1/2-s}.
\tag{36}
\]
物理 Poisson 解为
\[
\Psi_{\rm ext}(c)
=e_{b_E(c)}-\mathscr R_{\rm ext}^+(E)s_E(c).
\tag{37}
\]
紧 extension 不产生远场振幅，故其完整输出为
\[
\boxed{
T_Ec=-\Gamma_0(1+V_EG_0^+)^{-1}j_E(c).
}
\tag{38}
\]
这里 \(T_E\) 使用主仓的光学形式归一化：
若原径向场为 \(a_\alpha e^{ik_\alpha r}\)，则
\(\|T_Ec\|^2=\sum_\alpha k_\alpha|a_\alpha|^2/2\)。
通常概率流的通量是该值的两倍；共同零点不受这个固定因子影响。

对应的实际畸变测试函数为
\[
\chi_a^-=(1+G_0^-V_E)^{-1}\phi_a,\qquad
\Xi_a^-=\mathcal T_E\chi_a^-.
\tag{39}
\]
它们保留消去部分，满足实际外部齐次方程。等价的逐行表达是
\[
(T_Ec)_a
=-\frac{\sqrt{2k_a}}{h_a^+(R)}
\langle\Xi_a^-,s_E(c)\rangle.
\tag{40}
\]
令 \(s\) 属于上述紧 collar 形式源空间，或属于已经支付同样加权映射性质的源空间。因为 (25) 及其形式源版本已证明边界值存在，Hermiticity、完整重建与 Green 恒等式给出
\[
\operatorname{Im}\langle s,\mathscr R_{\rm ext}^+(E)s\rangle
=
\left\|\Gamma_0(1+V_EG_0^+)^{-1}\mathcal T_E^*s\right\|^2,
\tag{41}
\]
\[
-\operatorname{Im}\langle b_E(c),
\Lambda_{\rm ext}^+(E)b_E(c)\rangle
=\|T_Ec\|^2.
\tag{42}
\]
补空间逆在实轴的形式为实；其源反馈仍在 (34) 中，未从幅度删除。

若 \(c=\sum_jc_jv_j\)，则
\[
\|T_Ec\|^2
=\sum_a\left|\sum_j(T_E)_{aj}c_j\right|^2
=\sum_{i,j}\overline c_i c_j
\sum_a\overline{(T_E)_{ai}}(T_E)_{aj}.
\tag{43}
\]
不以对角宽度之和替换此式。完整简并基的酉变换只改变输出坐标，不改变 Gram 或共同核。

## 闭渠道的完整消元

为避免与核心坐标 \(c\) 混淆，以下 c 下标只表示闭合渠道。所有算子均在源空间 \(Y_s=Y_{s,\rm o}\oplus Y_{s,\rm c}\) 上。令
\[
Q=V_EG_0^+
=
\begin{pmatrix}
Q_{\rm oo}&Q_{\rm oc}\\
Q_{\rm co}&Q_{\rm cc}
\end{pmatrix}.
\tag{44}
\]
因为自由 Green 在这个分解下块对角，(28)–(29) 按其输入列给出
\[
\|Q_{\rm oo}\|+\|Q_{\rm co}\|
\le C_I R^{-3/2},\qquad
\|Q_{\rm oc}\|+\|Q_{\rm cc}\|
\le C_I R^{-5/2}.
\tag{45}
\]
闭合输入的额外一幂来自 (29)；不要求跨渠道相互作用对角。

把
\((1+Q)y=j_E(c)\)
的闭合行精确解出：
\[
D_{\rm c}=1+Q_{\rm cc},\qquad
y_{\rm c}=D_{\rm c}^{-1}
(j_{\rm c}-Q_{\rm co}y_{\rm o}),
\tag{46}
\]
\[
L_{\rm o}
=1+Q_{\rm oo}
-Q_{\rm oc}D_{\rm c}^{-1}Q_{\rm co},
\qquad
y_{\rm o}=L_{\rm o}^{-1}
\left[j_{\rm o}-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}\right].
\tag{47}
\]
充分大 \(R\) 时两个逆均由 Neumann 级数存在，并有
\[
\boxed{
\|Q_{\rm oc}D_{\rm c}^{-1}\|\le C_I R^{-5/2},
\qquad
\|Q_{\rm oc}D_{\rm c}^{-1}Q_{\rm co}\|
\le C_I R^{-4}.
}
\tag{48}
\]
因此 (38) 成为
\[
\boxed{
T_Ec=
-\Gamma_{0,\rm o}L_{\rm o}^{-1}
\left[j_{\rm o}(c)
-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c)\right].
}
\tag{49}
\]
这是对完整实际源的消元。窗外无限内部态与快补空间已经精确包含在 \(V_E\) 和 (34) 内；(46) 只消去固定保留窗中的闭合源坐标，不丢弃那些物理态。

令
\[
d(c)=\Gamma_{0,\rm o}L_{\rm o}^{-1}j_{\rm o}(c),\qquad
v(c)=\Gamma_{0,\rm o}L_{\rm o}^{-1}
Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c).
\tag{50}
\]
完整光学形式为
\[
\|T_Ec\|^2
=\|d(c)\|^2+\|v(c)\|^2
-2\operatorname{Re}\langle d(c),v(c)\rangle.
\tag{51}
\]
精确消光要求 \(d(c)=v(c)\)；是否存在满足这一等式的非零实际候选仍待判定。当 \(d(c)=0\) 时，完整输出恰为 \(T_Ec=v(c)\)。其上界为
\[
\|v(c)\|\le C_I R^{-2-s}\|j_{\rm c}(c)\|_{Y_s},
\tag{52}
\]
没有提供正下界。

此外，\(\Gamma_0j_{\rm o}=0\) 不意味着 \(j_{\rm o}=0\)：自由壳上迹具有核。开放块的 \(Q_{\rm oo}\) 反馈仍能产生振幅。不能因 \(L_{\rm o}\) 可逆而把 (49) 的零振幅条件替换成方括号源本身为零。

## 代回实际核心匹配

完整有限矩阵为
\[
M_E=\Pi\widehat M\Pi
-\Pi\widehat M Q_{\rm hi}D_{\rm hi}^{-1}
Q_{\rm hi}\widehat M\Pi.
\tag{53}
\]
高行在 lift (33) 上为零，故 (42) 与极化给出
\[
M_E=A_E-iT_E^*T_E,\qquad A_E=A_E^*.
\tag{54}
\]
这是主仓已有的实际有限化，不是本轮新增结论。

相干消光首先保证物理平方可积。具体取 (37) 中的零迹逆修正 \(f=G_E^+j_E(c)\in X_{-s}^0\)，它满足 \(F_0f=j_E(c)-V_Ef\)。紧 extension 不贡献出射幅，且 \(j_E(c)\) 有所需全部权重，故完整有效自由源 \(j_E(c)-V_Ef\) 属于 \(Y_{5/2-s}\)。若全部开放振幅为零，开放解可写成 terminal Green 积分，因此
\[
f_{\rm o}\in X_{3/2-s}.
\tag{55}
\]
闭合块的指数逆给出更强的 \(X_{5/2-s}\)。由 (14)，\(3/2-s>0\)，一次提升已进入 \(H^1\cap L^2\)；没有阈值块时无需原先的三次半权重迭代。完整补空间重建保持 \(L^2\)。

于是主仓的域与匹配证明在此能窗给出
\[
\boxed{
\ker(H_{3,\lambda,+}-E)
\cong\ker M_E
=\ker A_E\cap\ker T_E.
}
\tag{56}
\]
令
\[
K(E)=\ker A_E.
\tag{57}
\]
所需判定准确地变成：能否有非零 \(c\in K(E)\) 使 (49) 为零？我们对这些实际保守候选数据使用同一个 (34)，没有改用一般测试源。

在 \(N_E=\ker T_E\) 的正交框架 \(Z_E\) 中，真实方程同时要求
\[
Z_E^*A_EZ_Eu=0,\qquad
(1-Z_EZ_E^*)A_EZ_Eu=0.
\tag{58}
\]
第二条是向辐射方向的完整匹配。只解第一条会漏掉实际方程。

为和既有 Fano 图对应，若其背景块 \(M_b\) 可逆，则
\[
b(a)=-M_b^{-1}Ga,\quad
W=T_bM_b^{-1}G,\quad
F=D-E-\operatorname{Re}(G^*M_b^{-1}G)-iW^*W.
\tag{59}
\]
同一完成边界后的核心 \(a\) 的输出为 \(-Wa\)。这里的保守核心空间
\(\ker[D-E-\operatorname{Re}(G^*M_b^{-1}G)]\)
与 (57) 不是可以在零振幅条件之前混同的空间。本正文始终使用 (57) 与其实际 lift；(59) 只记录已有公式之间的关系。

## 收敛振幅与限制奇异值

令 \(q_R=\|V_EG_0^+\|_{Y_s\to Y_s}<1\)，在 \(I\) 上用 (30) 一致控制。对同一源 (34)，定义
\[
T_E^{[L]}c
=-\Gamma_0\sum_{m=0}^L(-V_EG_0^+)^m j_E(c).
\tag{60}
\]
每项包含所有渠道路径及简并矩阵乘积；这是同一个全局算子的收敛级数。几何级数余项与 (36) 给出
\[
\boxed{
\|(T_E-T_E^{[L]})c\|
\le C_I R^{1/2-s}
\frac{q_R^{L+1}}{1-q_R}
\|j_E(c)\|_{Y_s}.
}
\tag{61}
\]
在有限坐标空间固定一个范数，并令 \(U_K\) 为 \(K(E)\) 的正交框架。当 \(K(E)\ne0\) 时，一个充分的实际排除证书为
\[
\sigma_{\min}(T_E^{[L]}U_K)>
C_I R^{1/2-s}\frac{q_R^{L+1}}{1-q_R}
\|j_EU_K\|_{\mathbb C^{\dim K}\to Y_s}.
\tag{62}
\]
这里严格定义
\(\sigma_{\min}(B)=\inf_{\|u\|=1}\|Bu\|\)，
下确界取遍定义域的单位向量。若矩阵的定义域维数大于秩，此量就是零；不能只取矩形矩阵所列非零奇异值中的最小值。
此时三角不等式给出
\(\sigma_{\min}(T_E|_{K(E)})>0\)，从而 (56) 的核为空。
若 \(K(E)=0\)，该能量直接无本征态。

本轮尚未获得 (62) 左侧的正下界，也没有给出 \(K(E)\) 上使完整 (49) 精确为零的非零向量。新估计支付了振幅展开的余项，未支付其在实际候选空间上的首个非零量。

## 同一核心的界面不变性

固定最初界面、核心坐标范数及实际重建场 \(\Psi_{E,0}(c)\)。其方程残差支撑在这个固定核心与界面内，故在任意更外侧区域都满足实际齐次方程。

对 \(R>R_0\)，令
\[
b_R(c)=\operatorname{tr}_{\Sigma_R}\Psi_{E,0}(c).
\tag{63}
\]
使用同一个渐近原子基和相位约定，外部 outgoing 唯一性给出
\[
\Psi_{E,0}(c)\big|_{\widetilde r>R}
=P_{{\rm ext},R}^+(E)b_R(c).
\tag{64}
\]
两边是同一个实际场，故其渐近出射数据相等：
\[
\boxed{
T_{\partial,R}(E)b_R(c)=T_{E,0}c.
}
\tag{65}
\]
因此在原核心范数中，
\[
(T_{\partial,R}b_R)^*(T_{\partial,R}b_R)
=T_{E,0}^*T_{E,0}.
\tag{66}
\]
式 (65) 也适用于固定 Fano 核心 \(a\) 的完成边界场，此时右侧为 \(-W(E)a\)。

增大 \(R\) 改善的是 (30)、(48)、(61) 的外部逆与级数。实际 \(b_R(c)\)、\(j_R(c)\) 和其完整相干项必须同时传输；固定 \(c\) 的真实振幅及其核不变。因此不能只把 \(R^{-3/2}\) 或 \(R^{-5/2}\) 取小，就推出实际共同核平凡。

## 本轮核判定与全局量词

本轮在同一物理扇区与无阈值能窗内，得到完整实际条件
\[
A_Ec=0,\qquad
\Gamma_{0,\rm o}L_{\rm o}^{-1}
\bigl[j_{\rm o}(c)
-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c)\bigr]=0.
\tag{67}
\]
这里的 \(A_E\)、源映射和各次反馈都来自实际 BFSS 构造。没有计算出非零共同零点，也没有证明共同核为零。

下一步要支付的是 (62) 一类在实际 \(K(E)\) 上的限制奇异值下界，或者直接构造满足 (67) 的非零数据。不能由以下已有信息补出该结论：散射完备性、辐射映射满行秩、某个测试源辐射、非零 conormal 范数，或闭合贡献的小上界。完整超荷对出射数据的可逆 Clifford 作用已在 [超对称辐射矩阵][susy] 中证明；整条超荷轨道的零辐射条件等价于原条件，不会增加独立行。

即使未来在一个固定区间得到排除，#69 的最终否定仍需 SU(3) 所有物理扇区的高能统一控制。即使排除所有避阈值区间，可能落在无界激发二聚体阈值上的父本征值也仍需处理。当前没有给出 SU(3) 正点谱上界，也没有把单个态作为原目标的完成。

[criterion]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-zero-threshold-channel-criterion.md
[sector]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/sector-extension.md
[feshbach]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/global-exterior-feshbach.md
[exterior]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/distorted-exterior-matching.md
[lap]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/threshold-conormal-response.md
[complex]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/fixed-tail-high-row-resolvent.md
[finite]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/finite-core-radiation-matrix.md
[fano]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/core-fano-reduction.md
[rank]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/bfss-boundary-radiation-rank.md
[batch108]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/output/batch-108.md
[susy]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/supersymmetric-radiation-matrix.md
