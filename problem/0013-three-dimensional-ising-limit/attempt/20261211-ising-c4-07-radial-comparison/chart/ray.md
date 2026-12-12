# 分居横轴两侧的同向楔算子对易

**查重。** 本页 (1) 的有序横窗论证是 t16w [有序横窗同侧对易 (1)–(4)](../../20261211-conformal-locality/midpoint/tilt.md) 的独立复核。对称 Fock 嵌入亦见该端 [Weyl 稿](../../20261211-conformal-locality/horizon/weyl.md)。下面保留作用在本端最高项 $C_{11}$ 和交换核上的公式。

在单切线的 Poincaré 协变局域网中工作，采用[增广楔 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[剖面测度 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/measure.md)和[稀疏窗第一节后的 Borel 延拓](../global/sparse.md#稀疏窗逼近)。若上游只在某个不变部分有这些条件，则以下仍在该部分使用。这里只要完整剖面、零一阶矩和协变性，不需要质量型等号、奇次荷或纯原子假设。

写 $2du\,dv-dy^2$，未来零向量 $n=(0,1,0)$，$d=(1,0,0)$。对任意两个不平行的未来零向量 $m_1,m_2$，取
$$
            W(m_1,m_2)=\{x:x\cdot m_1<0<x\cdot m_2\},\quad
              \mathcal N=\mathcal M(W(n,d)).
$$
有 $b=P\cdot n$。设 $H_f=b p(f)$ 是加回质心的全位置测度，不只计算原子。对任意 Borel 集 $I$ 写
$$
       E_I=\mathbf1_{\{H_{\mathbf1_{I^c}}=0\}},\qquad
       \mathcal A_I=\{A\in\mathcal N:A\Omega=E_I A\Omega\}.
$$
由[两端点稿](factor.md#两个固定代数)，$\mathcal A_I$ 为固定子代数，$A\in\mathcal A_I$ 与 $I^c$ 中所有剖面酉交换，且 $\mathcal A_I\Omega$ 在 $E_I\mathcal H$ 中稠密。

## 同向对易

若 $I\subset(-\infty,z]$，$J\subset[z,\infty)$，则
$$
             \boxed{\qquad
                   [\mathcal A_I,\mathcal A_J]=0 .
                    \qquad}                                        \tag{1}
$$
即使两楔的光向平移参数相差任意实数，对易仍成立。对 $\mathcal N'$ 有同样结论。这里的关键是**两算子原先都在同一楔中**。

平移横轴设 $z=0$。定义保 $n$ 及保 $d$ 的两种零旋转
$$
 \begin{aligned}
       S_n(c)(u,v,y)&=(u,v+c y+c^2u/2,y+c u),\\
       S_d(c)(u,v,y)&=(u+c y+c^2v/2,v,y+c v).
 \end{aligned}
$$
第一种在物理表示中有
$$
                  U(S_n(c))=e^{ic bY}=e^{i H_{c y}} .               \tag{2}
$$
第一等号是保持该零轴的剪切表示，符号也可由 $S_n(c)(0,0,y)=(0,c y,y)$ 核验。第二等号由 $p$ 的均值为 $Y$。有界窗截断按谱演算趋于此式，因一阶绝对矩有限。真空上两侧为恒等。

若 $A\in\mathcal A_I$ 且 $c\le0$，则
$$
     \operatorname{Ad}U(S_n(c)) A
         =\operatorname{Ad}e^{iH_{c y\mathbf1_I}} A\in\mathcal N.   \tag{3}
$$
确实 $c y$ 在 $I$ 上非负，余下剖面与 $A$ 交换。等式和包含对无界线性窗可先作正负部分的有界截断，再取强星极限。对 $B\in\mathcal A_J$ 的同一式只需 $c\ge0$。

现在取 $\epsilon>0$，令 $m=S_d(\epsilon)n$。直接代入坐标得
$$
            m=\frac{\epsilon^2}{2}S_n(2/\epsilon)d,\qquad
            S_d(-\epsilon)n=\frac{\epsilon^2}{2}S_n(-2/\epsilon)d .
$$
第一条和 (3) 的 $c=-2/\epsilon$ 给 $A\in\mathcal M(W(n,m))$。第二条和另侧的 $c=2/\epsilon$ 给
$$
        \operatorname{Ad}U(S_d(\epsilon))B
                               \in\mathcal M(W(m,n)).
$$
两楔相反，故对易。取 $\epsilon\downarrow0$ 仅对后一算子的共轭用强连续性，即得 (1)。计算中的两枚大剪切只用来判定所属楔，不需对它们取极限。

对任意两次光向平移，把这对算子共同平移到两个参数都非负。$b$ 与 $E_I,E_J$ 强对易，正向平移保持固定子代数，即得所述加强。对楔可用模共轭，它保持横轴及完整剖面谱投影，并将光向平移参数反号。

## 两种乘法一致

设 $V_I$ 是[互补位置的等距映射 (1)](factor.md)。在此处取 $L=H_{\mathbf1_I}$，$R=b-L$。若 $I,J$ 严格分居两侧，对 $\xi\in E_I\mathcal H,\ \eta\in E_J\mathcal H$ 有
$$
                     V_I(\xi\otimes\eta)=V_J(\eta\otimes\xi).
                                                                    \tag{4}
$$
在各自的同向固定子代数中取 $A,B$。确实 $V_I(A\Omega\otimes B\Omega)=AB\Omega$，只需以对楔中 $\mathcal A_J$ 的对应固定算子真空向量逼近 $B\Omega$，再由 $A$ 有界和等距性过极限。另一端给 $BA\Omega$，用 (1) 即得。用两侧稠密性延拓。式 (4) 在紧接的两半轴同样成立，固定横点没有非零原子谱质量，由外部质心变量的 Lebesgue 测度可见。

特别在[纯有限原子最高项 (1)](../commutator/highest.md)的候选前提下，交换算子 $\Sigma$ 满足
$$
               \boxed{\quad C_{11}\Sigma=C_{11},\qquad
                        C_{11}^* C_{11}=1+\Sigma .\quad}           \tag{5}
$$
首式先在支在两互离区间的两单原子波上由 (4) 得到，再用二元位置不在对角的稠密性和有界性。第二式按有序半平面 $y_1<y_2$ 和 $y_1>y_2$ 分开。在第一个半平面以细分格的有序异格张量逼近，每格对分别等距，不同有序格对的输出因无序位置集合可区分而正交，故 $C_{11}$ 在此半平面等距。第二个半平面由首式给出。于是[双无质量交换重叠 (1)](../commutator/exchange.md)中的交换系数取一，前提是两腿用同一单原子等距嵌入。

## 多枚单原子波

对 $r$ 枚单原子波，记 $C^{(r)}$ 为反复用最高乘法得到的 $\mathcal H_1^{\otimes r}\to\mathcal H_r$。由[结合律 (3)](../commutator/highest.md#结合律及模共轭)与 (5)，对任意相邻换位不变，故
$$
           (C^{(r)})^* C^{(r)}
                   =\sum_{\sigma\in\mathfrak S_r}\Sigma_\sigma .   \tag{6}
$$
仍在严格有序的横位置区间按细格证明等距，再按全部次序相加。所有位置碰撞集在输入张量积均为零。由此 $(r!)^{-1/2}C^{(r)}$ 在对称张量幂上等距，直和给一份对称 Fock 空间嵌入。若 $\mathcal H_1$ 非零，该嵌入存在。这里没有证明它填满有限原子层，亦没有断言 (1) 对相互穿插的两个多区间成立。
