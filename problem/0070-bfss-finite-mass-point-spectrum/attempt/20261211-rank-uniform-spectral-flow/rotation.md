# 正能本征空间内的旋转与四极矩

这里给出一个对秩一致的必要条件。它只用正能点态自身，允许本征值嵌入连续谱。不使用零模唯一性、正矩估计、固定秩间隙或散射假设。初步推导来自本次旋转方向的协作，Lacia 复算算符与归一化，并另行给出带权估计。

## 结论

取题面的任一正本征值 $E$，$q=\sqrt E$。在该能量可取一个完整有限维超多重态 $W$，归一化迹平均记作 $\langle\cdot\rangle_W$。记
\[
 G_{ij}(x)=\operatorname{Tr}(X_i X_j),\qquad
 r^2=\operatorname{tr}G,\qquad
 A=G-r^2 I_9/9,\qquad \alpha=|A|_{\rm HS}.
\]
设 $c$ 是多重态中与所有归一化超荷对易的旋转部分的二次 Casimir，归一化见下文，$d=18+c$。有如下两个结论。

* 不加位置矩假设，对所有 $L\ge32/q$ 都有
\[
 \boxed{\quad E\left\langle \frac{\alpha}{L^2+r^2}\right\rangle_W
 \ \ge\ \frac{\sqrt d}{60}
 \left\langle\frac1{L^2+r^2}\right\rangle_W .\quad} \tag{1}
\]
两边都有界。这个结论不会把要求的四极矩完全推到概率极小、半径任意大的尾部。证明见[带权估计](shape.md)。
* 无权的更强二次矩结论为
\[
 \boxed{\quad E^2\langle\alpha^2\rangle_W\ \ge\
 \frac{77}{18}(4+c).\quad} \tag{2}
\]
左边允许 $+\infty$。在 $\langle\alpha\rangle_W<\infty$ 时，只取同一超多重态内的矩阵元就已满足这个下界。它来自下文的等式 (7)，并非对低能连续谱的估计。

特别地，在 $E\le b/(2N)$ 且 $\Pr_W\{r\le K N^{5/6}\}\ge p>0$ 时，取 $L=32/q$，有
\[
 \left\langle \frac{\alpha}{r^2}\right\rangle_W
 \ge\frac{\sqrt d\,p}{60(1024+bK^2 N^{2/3}/2)}. \tag{3}
\]
这里 $r=0$ 处的商置零。归一化形状若有 $o(N^{-2/3})$ 的一阶上界，就与这种半径内的点态质量不相容。尚无这样的通用上界。正答并不要求上述半径条件。

## 算符与空间

取颜色实括号 $[x,y]_{\mathfrak k}=[X,Y]/i$，$p_i^a=-i\partial_{x_i^a}$，$\theta=\psi$，$\gamma^i$ 为题面的实空间伽马矩阵。记 $\gamma^{ij}=\gamma^i\gamma^j$（$i\ne j$）。超荷为
\[
 Q_\alpha=\sum_a(\theta^a)^t\left(
 \sum_l \gamma^l p_l^a-\sum_{l<m}\gamma^{lm}[x_l,x_m]^a_{\mathfrak k}
 \right)e_\alpha .
\]
标准核心恒等式 $Q(v)^2=|v|^2h_N$ 的代数可见 [OpenAI 阈值稿 §2 的 Square of a charge，取质量零](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/02-algebra.tex)。这里 $Q(v)=\sum v_\alpha Q_\alpha$，$v$ 实。核对方法是先用 CAR 得动能和平方势，括号平方中的四形式由 Jacobi 消失。交叉项的导数部分为 $(v^t\gamma^j v)p\cdot{\rm ad}(x_j)x$，与对括号求导产生的同系数费米规范生成元相消，剩下 $-i|v|^2\theta^t{\rm ad}(x_j)\gamma^j\theta/2$，即题面 Yukawa 项。此处只引用核心代数。

对单位 $v$，$Q(v)$ 对称且保持物理核心。由题面 $h_N$ 的本质自伴性，$(h_N+1)$ 在核心的像稠密。此像含于 $Q(v)\pm i$ 各自的像，故 $Q(v)$ 本质自伴，其闭包的平方即 $h_N$。各闭超荷定义域同为 $D(h_N^{1/2})$，线性组合在共同核心上成立，并由图范数等价延拓。它们与 $h_N$ 的谱投影对易。在任一正能原子上，对所有实 $v$ 极化可得归一化超荷 $\Gamma_\alpha=Q_\alpha/q$ 组成 $\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}$ 的 Clifford 系。

对 $i<j$ 取
\[
 L_{ij}=x_i\cdot p_j-x_j\cdot p_i,\quad
 S_{ij}=\frac i4\sum_a(\theta^a)^t\gamma^{ij}\theta^a,\quad
 J^{\rm ph}_{ij}=S_{ij}-L_{ij}.
\]
这组符号使 $[J^{\rm ph}_{ij},Q_\alpha]=-\tfrac i2\sum_\beta\gamma^{ij}_{\alpha\beta}Q_\beta$，由旋转协变或直接用 CAR 得出。紧群 $\operatorname{Spin}(9)$ 保持原子。先取其中非零有限型向量，再施以所有 Clifford 单项式，旋转协变保证所得有限维空间的旋转张成仍有限维。可以从中选取一个最小非零共同不变空间。以 $W:\mathcal K\to\mathcal H_N$ 表示其等距嵌入，$[B]_W=W^*BW$，$\tau=\operatorname{Tr}_{\mathcal K}/\dim\mathcal K$。下文常把 $W$ 和其像等同。
\[
 \mathcal K=\mathcal F\otimes V,\qquad
 \dim\mathcal F=256,\qquad
 Q_\alpha W=qW\Gamma_\alpha,\qquad
 J_{ij}=[J^{\rm ph}_{ij}]_W=R_{ij}+T_{ij},
 \quad R_{ij}=\frac i8\Gamma^t\gamma^{ij}\Gamma . \tag{4}
\]
$\Gamma$ 只作用于 $\mathcal F$。由同一旋转交换式，$T_{ij}$ 只作用于 $V$，给出不可约的旋转表示。因而 $\sum_{i<j}T_{ij}^2=cI$。

还需 $\sum_{i<j}R_{ij}^2=18I$。这里给出不依赖分支表的核对。每个 $\gamma^{ij}$ 在适当正交基中为八个标准反对称块，$R_{ij}$ 为八个相互对易的迹零符号矩阵之和除以 4，各符号的联合迹分布均匀。故 $\tau R_{ij}^2=1/2$，$\|R_{ij}\|\le2$。余下四级部分是 $\sum_{i<j}\gamma^{ij}\wedge\gamma^{ij}$ 的倍数，须证为零。取一单位实旋量 $u$，向量 $\gamma^i u$ 正交归一，且 $\sum_i(u^t\gamma^iu)^2=1$。后一式可把 $\gamma^9$ 对角化为 $\pm I_8$，写 $u=(a,b)$，其余八个伽马的上右块 $B_l$ 满足 $\{B_l b\}_{l=1}^8$ 为长度 $|b|$ 的正交系，再用 $(|a|^2-|b|^2)^2+4|a|^2|b|^2=1$。于是可旋转到 $\gamma^9u=u$。$u^\perp$ 分解为正空间中的七维补和负空间八维。保持 $u$ 的旋转含有把负空间反号的 $\operatorname{Spin}(8)$ 中心元，且在七维补上作用为全 $\operatorname{SO}(7)$（$\mathfrak{spin}(8)$ 在正半旋量上的像由单性、维数即为 $\mathfrak{so}(8)$）。要消去三线性收缩还需处理一正二负项，以下直接计算该项。

对正空间 $v\perp u$、负空间 $w,z$，记 $\omega_{ij}(s,t)=s^t\gamma^{ij}t$。把 $\sum\omega_{ij}\wedge\omega_{ij}$ 在 $u,v,w,z$ 上的值除以 2。第一配对为 $\sum_{i<j\le8}(u^t B_i B_j^t v)(w^t B_i^t B_j z)$，另两项的和为 $-\sum_i(u^t B_i w)(v^t B_i z)+\sum_i(u^t B_i z)(v^t B_i w)$。为核对第一项，暂记 $a_i=B_i^t u,b_i=B_i^t v$，$D=\sum_i a_i b_i^t$。$D$ 反对称。令 $C=\sum_{i<j\le8}(a_i^t b_j) B_i^t B_j$。在负空间的正交基 $\{B_k^t B_l:k<l\}$（按迹积，各范数平方 8）中，
\[
 {\rm tr}\big((B_k^t B_l)^t D\big)=
 \sum_i u^t B_i B_k^t B_l B_i^t v
 =4 u^t B_k B_l^t v.
\]
最后一步来自八维 Clifford 共轭，$k,l$ 两项为负，其余六项为正。故 $C=2D$，正好消去其余两项 $-2w^tDz$。全正项由七维补无不变三形式而为零，奇数个负空间输入的项由反号对称为零。这样证得四级部分消失。

## 核心恒等式

对实九元颜色向量 $y$ 写 $C_\delta(y)=\sum_{l,a}y_l^a(\theta^a)^t\gamma^l e_\delta$。则 $C_\delta(y)^2=|y|^2/2$。固定 $i<j$，令 $a_i=a_j=1$，其余 $a_k$ 的和为 $-2$，并设
\[
 F=\sum_l a_l G_{ll}=\sum_l a_l A_{ll},\qquad
 B_\alpha=\sum_\delta \gamma^{ij}_{\alpha\delta} C_\delta(ax).
\]
在物理核心有
\[
 [Q_\delta,F]=-2i C_\delta(ax),\qquad
 \frac1{16}\sum_\alpha\{Q_\alpha,B_\alpha\}=J^{\rm ph}_{ij}. \tag{5}
\]
为见第二式，写 $Y_{l\beta}=\sum_a x_l^a\theta^a_\beta$，$U_l(M)=\sum_{\alpha,\beta}M_{\beta\alpha}\{Q_\alpha,Y_{l\beta}\}/16$。收缩单伽马、三伽马时，超荷中的二伽马项由迹正交消失。其余项为
\[
 U_i(\gamma^j)=x_i\cdot p_j-S_{ij}/4,\quad
 U_j(\gamma^i)=x_j\cdot p_i+S_{ij}/4,\quad
 U_k(\gamma^{ijk})=S_{ij}/4\quad(k\ne i,j).
\]
式 (5) 左边为 $-U_i+U_j-\sum_{k\ne i,j}a_k U_k$，给出所需符号。

令 $w$ 为实光滑紧支撑规范不变标量。记 $H_w=[w]_W$，并引入有限维映射
\[
 D_{ij}(M)=-\frac i{32}\sum_{\alpha,\delta}\gamma^{ij}_{\alpha\delta}
       \{\Gamma_\alpha,[\Gamma_\delta,M]\}.
\]
由 (5) 先将 $wB_\alpha$ 与 $Q_\alpha$ 做反对易，再将 $wF$ 与 $Q_\delta$ 做对易，得到
\[
 H_wJ_{ij}+\frac1{16}\sum_\alpha [[Q_\alpha,w] B_\alpha]_W
 =-E D_{ij}([wF]_W)
 -\frac{iq}{32}\sum_{\alpha,\delta}\gamma^{ij}_{\alpha\delta}
   \{\Gamma_\alpha,[[Q_\delta,w]F]_W\}. \tag{6}
\]
这里双层方括号的外层均表示压缩。核心代数可以直接用于 $W$，因为本征向量局部光滑（在不变子空间测试的分布方程可先对任意测试函数做规范平均），乘紧支撑后属核心，旋转有限型向量在各 $J^{\rm ph}$ 定义域内。这避免以未证的全局矩或强导数作为假设。

若 $\langle\alpha\rangle_W<\infty$，取 $w=\chi(r/R)$，在 $[0,1]$ 上为一、$[2,\infty)$ 上为零。第二项由壳层概率控制，末项由 $O(q/R)$ 乘壳层 $\alpha$ 的一阶积分控制。让 $R\to\infty$，即得精确的同能压缩公式
\[
 \boxed{\ E D_{ij}([2A_{kk}-A_{ii}-A_{jj}]_W)=J_{ij}
 \quad(i,j,k\ {\rm 互异}).\ } \tag{7}
\]
只取了 $a_k=-2$、其它额外系数为零的情形。单个 $G_{ll}$ 不必可积。

## 二次矩常数

现在证明 (2)。若左边有限，(7) 自动适用。记 $A_l=[A_{ll}]_W$，$\tau_{\mathcal F}$ 为归一化偏迹。对固定 $i,j$ 写 $K_{ij}=R_{ij}^2-I/2$。对归一化 Hilbert–Schmidt 内积，
\[
 D_{ij}^*I=-R_{ij},\qquad D_{ij}^*R_{ij}=-K_{ij}.
\]
第一式来自迹的循环性。第二式可在上述八个反对称块的基中计算。在偶级的 Clifford 单项式上，$D_{ij}$ 删除同时出现的一个完整块，两指标先带符号移至最前，再乘 $i/4$。因此伴随把每个尚未出现的完整块以 $-i/4$ 系数添在最前，作用于 $R_{ij}$ 即得第二式。奇级与这两个测试矩阵正交。

对 $K$ 的迹积有
\[
 \tau_{\mathcal F}(K_{ij}^2)=7/16,\qquad
 \tau_{\mathcal F}(K_{ij}K_{ik})=1/16\quad(j\ne k).
\]
可直接将反对称矩阵 $U$ 对应的 $K(U)$ 写成四级单项式，其 $a<b<c<d$ 系数为
$-(U_{ab}U_{cd}-U_{ac}U_{bd}+U_{ad}U_{bc})/8$。
用单项式的迹正交，将两组系数相乘求和，得到
\[
 \tau_{\mathcal F}(K(U)K(V))=
 \frac{({\rm tr}\,U^t V)^2-2{\rm tr}((U^t V)^2)}{512}
\]
（$U,V$ 为正交复结构）。相同平面时 $U^tV=I$，仅共一轴时 $U^tV$ 为反对称正交矩阵。以下 $R_{ji}=-R_{ij}$，$K_{ji}=K_{ij}$。

式 (7) 和 $\sum_l A_l=0$ 给出
\[
 E\,\tau_{\mathcal F}\big(K_{ij}(A_i+A_j)\big)=\tfrac7{18}I_V.
\]
取 $B_i=\sum_{j\ne i}K_{ij}$。则 $\sum_i\tau(B_i^2)=9(8\cdot7+8\cdot7)/16=63$，$E\sum_i\tau(B_iA_i)=14$。只看 $A_i$ 的 Clifford 四级，Cauchy 不等式使其总平方至少为 $28/(9E^2)$。

二级也有贡献。令 $x_l=\tau_{\mathcal F}(R_{ij}A_l)$。用 $D^*I$ 得 $E(x_i+x_j-2x_k)=T_{ij}$，故 $E(x_i+x_j)=7T_{ij}/9$，其余七个 $E x_k=-T_{ij}/9$。不同平面的 $R_{ij}$ 正交，范数平方为 $1/2$。于是所有二级的总平方至少为
\[
 2\sum_{i<j}\sum_l\tau_V(x_l^*x_l)
 \ \ge\ 7c/(9E^2).
\]
二、四级互相正交。最后，$U\mapsto [\operatorname{tr}(UA)]_W$ 是从九维空间的无迹实对称张量到多重态上 Hermitian 矩阵的旋转交织映射。前者不可约，故其像的迹内积拉回是标量乘原内积。全 44 维的平方和是无迹对角 8 维平方和的 $44/8$ 倍，$\sum_l\tau(A_l^2)$ 正是后者。压缩矩阵的平方和不超过全空间二次矩，故
\[
 E^2\langle\alpha^2\rangle_W
 \ge E^2\sum_{i,j}\tau([A_{ij}]_W^2)
 \ge \frac{44}8\left(\frac{28}9+\frac{7c}9\right)
 =\frac{77}{18}(4+c).
\]
