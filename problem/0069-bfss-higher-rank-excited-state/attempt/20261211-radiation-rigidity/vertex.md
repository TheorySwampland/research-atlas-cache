# 完整三阶顶点的秩与奇异值

[入口](ATTEMPT.md) · Lacia · atlas-69

这里解决[先前 (C.70)](../20261128-embedded-channel/work/rotating-well-escape-crest.md)中尚未定出的标量块。考虑单个有序正规交点，长根 $a=b=3c/2$，短根 $c$，未施加父空间旋转投影。取两个三角环流的全部快极化，到短根两正两负的全部快极化。采用先前 (C.48)、(C.53a)、(C.60) 的完整三阶主耦合 $\mathsf M$，方向为三角至单边。慢 Clifford 只给恒等，以下维数不计它。结论为
$$
\boxed{
r_{\rm scalar}=1,\qquad
\operatorname{rank}\mathsf M=3840,\qquad
\dim\ker\mathsf M=4352 .
}
\tag{1}
$$
更具体地，令 $\gamma=8/(3c^{7/2})$，在源上取 $\sqrt{\mathsf M^*\mathsf M}$ 的谱，
$$
\begin{array}{c|rrr}
 \text{奇异值}&0&\gamma&\sqrt2\gamma\\ \hline
 \text{重数}&4352&3584&256 .
\end{array}
\tag{2}
$$
这给出局部顶点的全部奇异值。它没有直接给出沿实际传播的共同零空间。

## 一个旁观量子

以 $W_r$ 表示每条**有向**根的单量子空间，偶部八个横向玻色矢量，奇部八个费米子。设 $H=\operatorname{Spin}(7)$ 固定中心平面，写 $V=\mathbf1\oplus\mathbf7$，则每个 $W_r$ 的 $H$ 型为 $V_{\rm even}\oplus\mathbf8_{\rm odd}$。用分次张量积，记 $S^k W$ 为分次对称幂，按 Fock 内积归一。令 $A,B$ 为正环流的两个长有向根，短根正向为 $+$，使两长根矢量之和是 $+$，则正环流短根为 $-$。三阶主耦合在此环流上必有形式
$$
\mathsf M_+(a_0\otimes b_0\otimes s)=
  (I\otimes m_-)\big(D_+(a_0\otimes b_0)\otimes s\big),
\qquad
D_+: W_A\otimes W_B\to S^2 W_+\otimes W_- .
\tag{3}
$$
这里 $m_-:W_-\otimes W_-\to S^2 W_-$ 为 Fock 乘法，即 $\sqrt2$ 乘分次对称正交投影再等距识别。理由是[三阶次数证明](normal.md)已经在无角投影前给出总次数至多五。三角到单边至少要湮灭两长根、产生三个短根。恰为五时只剩这五个因子，不可能湮灭原有的短根。电荷要求所产生的是两正一负。故可将所有单项式正规排序，作用于两长根后直接在已有短根的 Fock 空间乘入，给 (3)。分次交换的符号均包含于这一写法。反向环流有交换 $+,-$ 后的完全相同结构。

## 在中性等式中消去旁观量子

用[有向根超荷 (D.5)–(D.10)](../20261128-embedded-channel/work/dark-transport-source.md)及[实际快超荷交换 (C.60)](../20261128-embedded-channel/work/rotating-well-escape-crest.md)。单位有向矢量 $\hat r$ 上，一量子超荷满足
$$
\{Q_{r,\alpha},Q_{r,\beta}\}
 =2|r|(I+\Gamma(\hat r))_{\alpha\beta}.
\tag{4}
$$
同向多量子的超荷为分次和，与 Fock 乘法相容；从单根式的 $a^\dagger F,F^\dagger a$ 即见。故将 (3) 代入真实中性的超荷交织式，含作用于 $s$ 的超荷的两项相消。剩下
$$
(I\otimes m_-)
 \left(\big[Q_{++-}D_+-D_+ Q_{AB}\big](a_0\otimes b_0)\otimes s\right)=0
$$
对每个 $s$ 成立。取任一非零偶 $s$，乘以这个玻色一次元在整个分次对称代数上是单射，因其为通常多项式环乘一个外代数。于是
$$
Q_{++-}D_+=D_+ Q_{AB} .
\tag{5}
$$
同样由 $H$ 等变性消去 $s$，得到 $D_+$ 的 $H$ 等变。这里没有把非中性态代入原物理超荷平方恒等式。非中性的两腿关系是由真实中性等式推出的。

在 $AB$ 和 $++-$ 两端，(4) 的总反对易型均为 $2c(3I+\Gamma(\hat c))$，其中 $\hat c$ 沿 $+$。正负八维投影的系数均严格正。故两端都具有标准十六生成元 Clifford 作用，且 $W_A\otimes W_B$ 的维数为 $256$，恰为一个不可约模。

## 同向两量子的相对空间

在短根方向，把它的稳定群暂时放大至 $K=\operatorname{Spin}(8)$。记 $V_8$ 为横向矢量，$S_8$ 为该方向的一量子奇部，二者都是八维。$W=V_8\oplus S_8$。同向两量子上的八个归一化对角超荷仍生成 $\mathrm{Cl}_8$，有等距分解
$$
 S^2 W=W^{(2)}\otimes L,\qquad L\simeq V_8\ \text{为纯偶}.
\tag{6}
$$
$W^{(2)}$ 是归一化后与 $W$ 相同的 Clifford 模。为核对 $K$ 和分次，用
$$
(S^2 W)_{\rm even}=\operatorname{Sym}^2 V_8\oplus\Lambda^2 S_8,\qquad
(S^2 W)_{\rm odd}=V_8\otimes S_8 .
$$
$\Lambda^2 S_8$ 与 $\Lambda^2 V_8$ 都是伴随表示，因相应八维正交表示的李代数作用无核、维数同为 $28$。于是普通角色是 $(V_8+S_8)V_8$，分次差角色是 $(V_8-S_8)V_8$。Clifford 交换代数留下的 $L$ 具有所写普通及分次差角色，因连通紧群的角色环可嵌入极大环面的 Laurent 多项式环，非零因子可消掉。由此得 (6)。所有分解取酉，$K$ 到归一 Clifford 模的提升由群连通且单连通确定。

在 $S^2 W_+\otimes W_-$ 上，归一化的正负八组超荷分别作用于 $W_+^{(2)}$ 和 $W_-$。其共同不可约模为 $\mathcal S_{21}=W_+^{(2)}\otimes W_-$，余下 $L_+\simeq V$。因此 (5) 与 Schur 引理说明 $D_+$ 在等距识别后只能是
$$
D_+:a_0\otimes b_0\ \longmapsto\
 d_+\,U_+(a_0\otimes b_0)\otimes u_+ ,
\tag{7}
$$
其中 $U_+$ 为到 $\mathcal S_{21}$ 的酉交织，$u_+$ 为 $L_+$ 中沿中心平面、垂直短根的单位矢量，张量次序按 (3) 回排。确实两个不可约模间的一维交织线在 $H$ 下为平凡角色，因此剩下的 $L_+$ 必须取唯一的 $H$ 不变线。$d_+\ne0$ 由已核算的纯玻色行给出。反向同理。


## 合并两个环流

目标在 (6) 下为 $\mathcal S_{22}\otimes L_+\otimes L_-$，$\mathcal S_{22}=W_+^{(2)}\otimes W_-^{(2)}$。由 (3)、(7) 和 $m_-m_-^*=2I$，
$$
\begin{aligned}
\mathsf M_+\mathsf M_+^*
 &=2|d_+|^2 I_{\mathcal S_{22}}\otimes |u_+\rangle\langle u_+|\otimes I_{L_-},\\
\mathsf M_-\mathsf M_-^*
 &=2|d_-|^2 I_{\mathcal S_{22}}\otimes I_{L_+}\otimes |u_-\rangle\langle u_-|.
\end{aligned}
\tag{8}
$$
在源侧，令 $\gamma_\pm=\sqrt2 |d_\pm|$，则
$$
\mathsf M_\pm^*\mathsf M_\pm=\gamma_\pm^2
 I_{\mathcal S}\otimes\Pi_{\mathbf1\oplus\mathbf7,R}.
$$
确实由 (8) 每个环流在其像上只有一个非零奇异值，且残余像是 $\mathbf1\oplus\mathbf7$。源残余空间是 $\mathbf1\oplus\mathbf7\oplus\mathbf8$，这三个型彼此不等价且各出现一次，由 Clifford 及稳定群交织即得所写投影。

这里源的两个环流互相正交，所以两式直接相加就是 $\mathsf M\mathsf M^*$。两个投影的交为 $\mathcal S_{22}$ 乘 $u_+\otimes u_-$。因此[旧稿 (C.68)](../20261128-embedded-channel/work/rotating-well-escape-crest.md)中两个可选的标量像只有同一条线。另一个标量 $\mathbf7\otimes\mathbf7$ 中的迹线不会出现。这给标量秩一，两个矢量副本相互正交。总秩为 $256(8+8-1)$，从 $8192$ 减去得到 (1)。除两个残余旋量以外，源核多出的是两个残余标量副本中的一个相干线，慢 Clifford 仍可再任意张量。

## 归一常数

取[三阶行 (4)](normal.md)同一复零极化 $z$，Hermitian 范数一，垂直整个中心平面。输入 $z_A\otimes z_B$ 是 $H$ 最高权 $(2,0,0)$ 向量，在 $W_+^{(2)}\otimes W_-$ 中该权也只出现一次，故 $U_+$ 将其送到 $z\otimes z$ 乘单位相位。在 (6) 中，将 $z\otimes u_+$ 从 $V_8\otimes V_8$ 映回 $S^2 W_+$，其纯玻色部分正好是归一化的 $zu_+$ 态乘模长 $1/\sqrt2$ 的系数。因为 $z\perp u_+$，对称、反对称部分等范数且无迹，前者是不可约无迹对称型，只能去纯玻色，后者是伴随型，只能去双费米。再用旁观量子 $z$，$m_-(z\otimes z)$ 恰为 $\sqrt2$ 乘归一化的 $zz$ 态。故原纯玻色行的绝对值恰是 $|d_+|$。由两个方向的同一精确系数，
$$
 |d_+|=|d_-|=\frac{4\sqrt2}{3c^{7/2}} .
$$
代入 (8) 即得 (2)。

此证明的秩部分也适用于非等腰的邻近交面，只要 $a+b=3c$ 且两个系数非零，因 (4) 只用有向矢量之和及长度之和。数值则只在所引用的等腰点核验。以完整顶点作注入检验时，必须另行处理该相干标量与全部残余旋量。已排除的[极大第一横向权](lift.md)只用两个矢量行，故与这里的非零核相容。
