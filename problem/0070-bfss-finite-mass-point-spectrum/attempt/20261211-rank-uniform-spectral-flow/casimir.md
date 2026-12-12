# 两个颜色投影之间的旋转耦合

这里将[单态配对](singlet.md) 的点态常数进一步改进，使半整数型的统一逆矩指数超过 $5/2$。这也允许把波延拓证明用到的 $b^{5/2}$ 取到端点。

## 加强

沿用[旋量列的点态计算](singlet.md#点态-clifford-计算)。有
\[
 \boxed{\quad \|\Sigma(n)\|\le\frac{9\sqrt{31}}7,\qquad
 \|r^{-s}P_{\rm odd}u\|\le C_s\|h_N^{s/2}P_{\rm odd}u\|,
 \quad 0\le s<\frac{14}{\sqrt{31}} .\quad} \tag{1}
\]
在全部正谱上，
\[
 \boxed{\quad \|r^{-s}P_+u\|\le C_s\|h_N^{s/2}P_+u\|,
 \qquad 0\le s<\frac{14}{\sqrt{31}}-1 .\quad} \tag{2}
\]
常数与秩无关。$14/\sqrt{31}>5/2$，因为 $784>775$。以下论证只加强[两个颜色的矩阵](singlet.md#秩二颜色矩阵的进一步加强) 中的交叉项。关键是用正算符的加权范数控制两个不同颜色作用的点积。

## 一个颜色上的正映射

固定 $i$，在一个秩一颜色投影上写 $r_j=R_{ij}$，$j\ne i$，仅在本节用 $r_j$ 表旋转生成元。令
\[
 A=\sum_{j<k,\ j,k\ne i}R_{jk}^2,\qquad
 P=\sum_{j\ne i}r_j^2=18I-A,\qquad
 \mathcal T(X)=\sum_{j\ne i}r_j X r_j .
\]
这里使用的是单个 256 维 Clifford 模，可有旁观重数。将它按旋转 $2\pi$ 的符号分为整数型和半整数型，两部分均被所有生成元保持。则
\[
 P>0,\qquad
 \mathcal T(P)\le
 \begin{cases}11P,&\text{整数型},\\6P,&\text{半整数型}.\end{cases} \tag{3}
\]

先计算
\[
 \sum_{j\ne i}[r_j,[r_j,A]]=4A-14P,\quad
 \mathcal T(A)=P A-2A+7P,\quad
 \mathcal T(P)=P(11I-A)+2A .
\]
第一式中，对每个 $R_{kl}$，只在 $j=k,l$ 有贡献，分别给 $R_{kl}$，从 $R_{kl}^2$ 的两个位置得系数四。两个一阶交换子相乘则按每个 $r_j^2$ 计七次，各带因子 $-2$。第二式用 $A$ 与 $P$ 对易。第三式由 $P=18I-A$。

$A$ 是 $\operatorname{Spin}(8)$ 的二次 Casimir，$A\le18I$。对已用归一化，最高权 $\lambda$ 的值为
\[
 \sum_{j=1}^4\lambda_j(\lambda_j+2\rho_j),\qquad
   \rho=(3,2,1,0),\qquad
   \lambda_1\ge\lambda_2\ge\lambda_3\ge|\lambda_4| .
\]
这是根 $\pm e_i\pm e_j$、长根平方二的标准 Casimir 公式。也可由 Cartan 平方与每对相反根的升降算符在最高权向量上的作用求和得到，正根之和为 $2\rho$。在整数型，$\lambda_1=2$ 时其余必须为零，$\lambda_1\le1$ 时至多 16。故 $0\le A\le16$。半整数型只有 $\lambda_1=1/2$ 或 $3/2$，其余坐标绝对值都是 $1/2$，给 $A=7,15$。因此 $P\ge 2I$。标量函数 $11-x+2x/(18-x)$ 在 $[0,16]$ 凸，两端都为 11，在 $7,15$ 均至多 6。代入上式得 (3)。

## 交叉项的算符范数

对相互正交的秩一颜色投影，在对应两份模上取 $r_j,r'_j$。固定各自的整数或半整数分次，记 (3) 两系数为 $c,c'$。有
\[
 \boxed{\quad
 \left\|\sum_{j\ne i}r_j\otimes r'_j\right\|\le\sqrt{c c'} .
 \quad} \tag{4}
\]
事实上，左边算符可识别为矩形矩阵上的映射 $X\mapsto\sum r_j X (r'_j)^t$。用可逆相似变换 $X=P^{1/2}Y((P')^t)^{1/2}$，新映射为
\[
 Y\longmapsto\sum
   (P^{-1/2}r_j P^{1/2})\,Y\,
   (((P')^t)^{1/2}(r'_j)^t((P')^t)^{-1/2}) .
\]
由 (3)，左算子行和右算子列的范数至多为 $\sqrt c$ 和 $\sqrt{c'}$。于是新映射对矩阵**算符范数**的作用至多为 $\sqrt{c c'}$。这控制其谱半径，进而控制原自伴算符的 Hilbert 空间范数。这里不能直接把相似变换当作酉算符。

将 (4) 用到[共轴平方](singlet.md#秩二颜色矩阵的进一步加强)。若 $H_i=\lambda P_1+\mu P_2$ 是两个正交秩一投影的实线性组合，则
\[
 4 L_i(H_i)^2=
 \lambda^2(25I-B_1)+\mu^2(25I-B_2)
             +2\lambda\mu\sum_{j\ne i}r_j\otimes r'_j .
\]
$B_l$ 是在颜色 $l$ 上与右侧旋量配对的 $\operatorname{Spin}(8)$ 对角 Casimir。颜色 $l$ 在整数型时，右侧为半整数型，故 $B_l\ge7I$。在半整数型时只用 $B_l\ge0$。两个分次可分别固定，(4) 的右端再用
$2|\lambda\mu|\sqrt{c c'}\le c\lambda^2+c'\mu^2$，得到
\[
  4 L_i(H_i)^2\le
       \max(25-7+11,25+6)\operatorname{tr}(H_i^2)I
           =31\operatorname{tr}(H_i^2)I.
\]
用 $\Sigma=\frac97\sum_i L_i(H_i)$ 及 $\sum_i\sqrt{\operatorname{tr}H_i^2}\le2$，即得 (1) 的算符界。

## 逆矩

为升级 (2)，令 $1<s<14/\sqrt{31}-1$，仍记 $f=(r^2+\ell^2)^{-1/2}$。对非平凡旋转型使用[多平面计算](hardy.md#多平面估计)，取权 $f^{2s}$，与[半整数逆矩](odd.md#其余半整数表示) 相同。吸收只需 $m>s b_*$。向量型可取 $m=1,\ b_*=\sqrt{32/77}$，其中四阶张量证明只用径向权，故仍适用。其余非平凡型可取 $m\ge2,\ b_*\le\sqrt{61}/7$。两种情形均有余量。用已证的 $s-1$ 阶正谱估计控制 $Q_\alpha u$，获得所需非平凡型结论。

对旋转单态重做[全正谱权计算](singlet.md#超过一次的逆矩)，将新算符界代入后只需 $18>(s+1)9\sqrt{31}/7$。这证明 (2)。最后对旋量及其余半整数表示分别按[高阶逆矩](odd.md) 的两段论证，分别需 $18>s\cdot9\sqrt{31}/7$ 和 $3>s\sqrt{61}/7$，使用 (2) 的 $s-1$ 阶界。即得 (1)。

## 波延拓的端点

在[超过能量一次幂的压缩](fraction.md#归纳) 中令 $s=5/2$，并选 $5/2<s_0<14/\sqrt{31}$。$j=0$ 的小壳界由 (1) 给出，$j=1,2$ 的小壳界由 (2) 给出。壳代价中的 $b^{5/2}$ 不再需要和 $b^s$ 比较，余下仍按 $s_0>s$ 作几何求和。因此对 $0<q\le1$，
\[
 \boxed{\quad
 \|\Pi_q\,a\mathfrak m_\alpha\,\Pi_q\|\le C^N q^{5/2}
 \quad} \tag{5}
\]
具有该文完全相同的乘子条件。对任意 $2<s<5/2$，同文的望远镜证明还给全域的 $s/2$ 幂次估计。这里未由 (5) 宣称**全图域**的 $5/4$ 次幂端点，因为去掉谱截断时需要保留正的求和余量。
