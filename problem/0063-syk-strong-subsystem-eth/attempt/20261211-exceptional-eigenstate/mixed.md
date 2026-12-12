# 独立三次探针的有序乘积与插入

**结论**　取 [#63](../../problem.md) 的四次样本 $H$，可以加入任意确定的 Hermitian 背景。对 $n=N$ 根 Majorana，记 $m_s=\binom ns$，$\Gamma_S$ 为[题面相位](source.md)下的 Hermitian 乘积，$\Phi_s(X)=m_s^{-1}\sum_{|S|=s}\Gamma_S X\Gamma_S$。取与 $H$ 独立的实高斯三次探针

$$
 Z=m_3^{-1/2}\sum_{|J|=3} z_J \Gamma_J,\qquad
 z_J\text{ 独立标准实高斯}.
$$

固定 $b>0$ 和 $0<\delta\le1$。令 $P=P_I$ 遍历全部 $|I|\le n^{-2} e^{-\delta n}$ 的能窗投影。可用全空间，或取正宇称块再在负宇称补零，后者需背景保持宇称。对两个最高 Clifford 阶不超过 $d$ 的任意算符 $A,B$，以至少 $1-e^{-bn}$ 的概率同时对上述全部 $P$ 有

$$
 \boxed{\quad
 \|P A Z B P\|
 \le C_{b,\delta}\frac{1+d}{\sqrt{\log n}}\,\|A\|\|B\| .
 \quad}
 \tag{1}
$$

无下标范数均为算符范数。$A,B$ 可在看到原样本后指定，可依赖其他辅助随机量，甚至对每一个能窗投影作不同选择。要求 $Z$ 独立于原样本及指定乘子时使用的全部辅助随机量。可给定至多 $\exp(O(n))$ 组选择，调整常数后同时成立。没有将全部样本相关的乘子取上确界放在抽取 $Z$ 之后。

特别地，若 $Y$ 是另一组独立的同分布三次探针，由 [cubic.md (4)](cubic.md) 的范数矩界和 (1) 得

$$
 \boxed{\quad
 \sup_{|I|\le n^{-2}e^{-\delta n}}\|P_I Y Z P_I\|
 \le C_{b,\delta}/\sqrt{\log n}.
 \quad}
 \tag{2}
$$

这控制了交换子和反对易子。任意固定长度的独立三次探针乘积，只要其中至少一个探针恰好出现一次，其余探针可以重复，均有同阶结论。也可取 $\exp(O(n))$ 个独立探针及其中全部固定长度的这类词，用并集即可。这里没有把参与生成 $H$ 的耦合当作独立探针。

关键是估计条件高斯方差时区分两个端点与迹矩的中间位置。端点需要任意初态进入能窗的二次转移上界，中间位置还利用四次转移和完整 Clifford 分次。只对所有位置都用端点上界会给出常数阶。

## 预选投影的条件定理

下面只假设给定的正交投影 $P$ 满足

$$
 \boxed{\quad
 \|\Phi_2(P)\|\le C_0/n,\qquad
 \|P\Phi_4(P)P\|\le C_0/n^2 .
 \quad}
 \tag{3}
$$

对原模型，第一项由 [matrix.md (3)](matrix.md) 除以 $m_2$ 得到，第二项由 [resolvent.md (1)](resolvent.md) 得到。两条在所需的全部窗上同时有指数高概率。后者可在该文 (10) 的 Markov 步放大阈值常数，以支付任意给定的指数常数。对确定 $P,A,B$，在 (3) 下证明条件版本的 (1)，然后对至多 $2^n$ 个非零谱窗投影及所给乘子取并集即可。下文不妨设 $\|A\|,\|B\|\le1$，$P\ne0$。

### Hilbert–Schmidt 收缩

以 $\|\cdot\|_2$ 表示未归一化 Hilbert–Schmidt 范数。对自伴矩阵族 $K_j$，映射 $\mathcal M(X)=\sum_j K_j X K_j$ 满足

$$
 \|\mathcal M(X)\|_2\le\left\|\sum_j K_j^2\right\|\,\|X\|_2 .
$$

对 $\sum_j\operatorname{Tr} U^\ast K_j X K_j$ 以 $K_j U$ 与 $X K_j$ 作 Cauchy–Schwarz 即得。于是 $X=PXP$ 时，

$$
 \|\Phi_1(X)\|_2\le C n^{-1/2}\|X\|_2,\qquad
 \|\Phi_2(X)\|_2+\|\Phi_1^2(X)\|_2\le C n^{-1}\|X\|_2 .
 \tag{4}
$$

确实，$\|\Phi_j(X)\|_2^2=\langle X,P\Phi_j^2(X)P\rangle_{\rm HS}$。因

$$
 \Phi_1^2=n^{-1}\mathrm{Id}+(1-1/n)\Phi_2,\qquad
 \Phi_2^2=p_0\mathrm{Id}+p_2\Phi_2+p_4\Phi_4 ,
$$

其中 $p_0=1/m_2$，$p_2=2(n-2)/m_2$，$p_4=1-p_0-p_2$，由 (3) 可知 $\|P\Phi_j^2(P)P\|\le C n^{-j}$ 对 $j=1,2$ 成立。对压缩后共轭的和用上面的范数界，就得到 (4)。

若 $A_1,A_2$ 都是最高阶不超过 $d$ 的收缩，$X=PXP$，则

$$
 \|\Phi_1^j(A_1 X A_2)\|_2
 \le C_j\big(n^{-j/2}+(d/n)^j\big)\|X\|_2,\qquad j=1,2 .
 \tag{5}
$$

在全自旋空间展开，$\Phi_1$ 在 Clifford 阶 $s$ 上的乘数为 $(-1)^s(1-2s/n)$。乘以 $A_1,A_2$ 最多使阶数变化 $2d$。对 $d\ge1$，将阶数分成长度 $2d$ 的连续整数块，记正交分解为 $X=\sum_\nu X_\nu$。$A_1 X_\nu A_2$ 只可能支撑在原块和两侧相邻块，每个输出阶数至多收到三块贡献。对这一项，$|1-2s/n|$ 的最大值至多为原块上的最小值加 $8d/n$。故

$$
 \|\Phi_1^j(A_1 X A_2)\|_2^2
 \le C_j\left(\|\Phi_1^j(X)\|_2^2+(d/n)^{2j}\|X\|_2^2\right).
$$

这里使用 $\|A_1X_\nu A_2\|_2\le\|X_\nu\|_2$。若 $d=0$ 直接用 (4)。这证明 (5)，可先在正宇称块取 $X$ 后补到全空间。

对 $X=PXP$、$W=PWP$，取 $d\le\sqrt n$，有

$$
 \boxed{\quad
 \left|\left\langle A^\ast X A,\,\Phi_3(B W B^\ast)\right\rangle_{\rm HS}\right|
 \le C n^{-3/2}\|X\|_2\|W\|_2 .
 \quad}
 \tag{6}
$$

事实上

$$
 \Phi_1^3=\left(\tfrac3n-\tfrac2{n^2}\right)\Phi_1+
                   (1-\tfrac1n)(1-\tfrac2n)\Phi_3.
$$

将 $\Phi_1^3$ 的一份 $\Phi_1$ 放到左边，另外两份留在右边，按 (5) 得到 $O(n^{-1/2})$ 和 $O(n^{-1})$。减去的单次项本身另带 $O(1/n)$ 的因子，故也满足此界。

### 两侧算符方差

对任意最高 Clifford 阶不超过 $d$ 的收缩 $D$，有

$$
 \|\Phi_3(D P D^\ast)\|\le C(1+d)^2/n.
 \tag{7}
$$

先由 $\Phi_1\Phi_2=(1-2/n)\Phi_3+(2/n)\Phi_1$ 和 (3) 的第一项得 $\|\Phi_3(P)\|\le C/n$。把 $D$ 按奇偶分开，两部分均为收缩。以模平方和付因子二，以下只需对固定奇偶性 $s=\pm1$ 证明，偶数取正号。令 $C_i=\gamma_iD-sD\gamma_i$。按 [retarded.md (4)–(7)](retarded.md) 的次数算符恒等式，

$$
 \sum_i C_i^\ast C_i
 =2\big(D^\ast\mathcal N D+(\mathcal N D)^\ast D-\mathcal N(D^\ast D)\big).
$$

$\mathcal N$ 乘以 Clifford 次数。因为 $\|\mathcal N D\|\le d^2\|D\|$，右侧范数至多为 $C d^2$。对 $D^\ast$ 用同一式，也有 $\|\sum_i C_i C_i^\ast\|\le C d^2$。按三个位置展开 $L_J=\Gamma_J D-sD\Gamma_J$，每项固定另两根标签后对含 $C_i$ 的标签求和，得

$$
 \left\|\frac1{m_3}\sum_J L_J L_J^\ast\right\|\le C d^2/n .
$$

把 $\Gamma_J D$ 换成 $sD\Gamma_J+L_J$，两项分别估计模平方和即得 (7)。

写

$$
 T_J=m_3^{-1/2} P A\Gamma_J B P,\qquad
 \mathcal A_J=\begin{pmatrix}0&T_J\\T_J^\ast&0\end{pmatrix}.
$$

于是

$$
 \left\|\sum_J\mathcal A_J^2\right\|
 =\max\{\|P A\Phi_3(B P B^\ast)A^\ast P\|,
          \|P B^\ast\Phi_3(A^\ast P A)B P\|\}
 \le C(1+d)^2/n .
 \tag{8}
$$

这一估计同时控制行方差和列方差，未将 $\Phi_3$ 的输入替换成只带一端投影的矩阵。

### 在矩阶的位置之间插值

先取 $d\le\sqrt n$。令 $\mathcal Z=\sum_J z_J\mathcal A_J$，$p=n$，$q=2p-2$，并写

$$
 D_k=\sum_J\operatorname{Tr}\mathcal A_J |\mathcal Z|^k
           \mathcal A_J|\mathcal Z|^{q-k},\qquad 0\le k\le q .
$$

在 $\mathcal Z$ 的本征基中，$D_k$ 是非负权乘两个本征值模的相应次幂之和。高斯分部积分后逐项取绝对值，得

$$
 \mathbb E\operatorname{Tr}\mathcal Z^{2p}\le\sum_{k=0}^q\mathbb E D_k .
$$

由 (8)，$D_0=D_q\le C(1+d)^2 n^{-1}\operatorname{Tr}|\mathcal Z|^q$。中间位置处，$|\mathcal Z|^{q/2}=\operatorname{diag}(X,W)$ 为块对角，且 $X=PXP,W=PWP$。因此

$$
 D_{q/2}=2\operatorname{Tr} A^\ast X A\,\Phi_3(B W B^\ast)
 \le C n^{-3/2}\operatorname{Tr}|\mathcal Z|^q ,
$$

这里用到了 (6) 和 $2\|X\|_2\|W\|_2\le\operatorname{Tr}X^2+\operatorname{Tr}W^2$。对前后各半分别使用非负和的 Hölder 不等式，得到

$$
 D_k\le \frac{C(1+d)^2}{n}\,
 n^{-\min(k,q-k)/q}\operatorname{Tr}|\mathcal Z|^q .
$$

因为 $\sum_{k=0}^q n^{-\min(k,q-k)/q}\le C n/\log n$，使用归一化迹 $\tau$ 后有

$$
 \mathbb E\tau|\mathcal Z|^{2p}
 \le\frac{C(1+d)^2}{\log n}
       \left(\mathbb E\tau|\mathcal Z|^{2p}\right)^{1-1/p}.
$$

由扩充空间维数至多 $2^{n/2+1}$ 和 $\|\mathcal Z\|=\|P A Z B P\|$，得

$$
 \boxed{\quad
 \|P A Z B P\|_{L^{2n}({\rm op})}\le C(1+d)/\sqrt{\log n}.
 \quad}
 \tag{9}
$$

若 $d>\sqrt n$，直接使用 [cubic.md (4)](cubic.md) 的 $\|Z\|_{L^{2n}({\rm op})}\le C$ 即足够。由 Markov 不等式得到对任意 $b$ 的条件概率版本，证明了 (1)。

## 含时间演化的乘子

对无背景模型，允许固定个乘子均为时间演化后的指定阶 Majorana 乘积，时刻可随 $n$ 增长到 $c\log\log n$。例如令 $\alpha_t$ 表示 $h=\sqrt n H/4$ 的演化，$A$ 和 $B$ 都由至多 $r$ 项 $\alpha_t(\Gamma_I)$ 相乘，每项 $|I|\le r$，$r$ 固定。对充分小的 $c=c_r>0$，除概率 $C e^{-c'n}$ 外，

$$
 \sup_{|J|\le n^{-2}e^{-\delta n}}\|P_J A Z B P_J\|
 \le C_{\delta,r}(\log n)^{-1/4}.
 \tag{10}
$$

这里可对上述各时刻及各正交方向一致。由 [retarded.md (5)](retarded.md) 的条带圆盘展开，每根演化的 Majorana 可在算符范数下用次数至多 $C e^{C|t|}\log\log n$ 的多项式逼近到 $O((\log n)^{-2})$。由 [diffusion.md (3)](diffusion.md) 输入，对所有实单位方向可在同一事件上使用此界。乘固定次后，可令两个近似算符的最高次数都至多 $(\log n)^{1/4}$，范数至多二。于是对任一给定的选择用 (1) 即得。若要对所有选择同时成立，先对每个实单位方向取半径固定为 $1/(4r^2+4)$ 的球面网，大小总计为 $\exp(O_r(n))$。即使各方向未正交，直接取有序乘积仍有相同的条带界和次数逼近。对所有时刻各取步长 $(\log n)^{-2}$ 的网。将有限个方向依次替换，由多线性吸收至多一半的真实上确界。最后用条带的一次实时间导数界和 $\|Z\|\le C$ 返回连续时刻。共同的条带坏事件只计一次。

## 一个较弱的条件及其边界

若只知道 $\|P\Phi_4(P)P\|\le C/n^2$，令 $\theta=\|\Phi_1(P)\|$。此前一种思路给出一次方向平均转移 $\theta=o(1)$ 的充分条件。具体地，对原四次模型在无背景下，可由 [matrix.md (6)](matrix.md) 和 [cascade.md (2)](cascade.md) 进一步得到

$$
 \left\|\left(\tfrac12P\{Q_j,Q_k\}P\right)_{jk}\right\|
 \le C_\delta n(\log\log n)^{-1/4},
$$

其中 $Q_j$ 遍历全部坐标二次单项式。证明时按 [matrix.md (9)](matrix.md) 同样先在较宽窗内用 [cascade.md (2)](cascade.md) 控制全部单位二次系数，取 $L_1=\delta n,L_0=L_1/2$，$\alpha=n^{-10} e^{-(L_0+L_1)/2}$。全二次空间的速度可取 $C\alpha n(\log\log n)^{-1/4}/\sqrt{6m_4}$，选 $t_0=n^3/\alpha$ 以支付 $\binom n2$ 的矩阵边长。按 [bootstrap.md (6)](bootstrap.md) 转回目标窗时，误差至多 $C(e^{-(L_1-L_0)/2}+n^{11}e^{-(L_1-L_0)/4})$，足以吸收矩阵范数的多项式因子。

由 [matrix.md (10)](matrix.md) 和 $\Phi_1\Phi_2$ 的恒等式，得 $n\|\Phi_3(P)\|\le C_\delta((\log\log n)^{-1/4}+\theta)$。于是若 $\theta=o(1)$，(8) 中对固定阶还可用更细的反对易子估计直接考察 $A=Y,B=I$ 的情形。将 $[Y,\Gamma_J]=\{Y,\Gamma_J\}-2\Gamma_J Y$ 代入条件方差，前项由 [cubic.md (12)](cubic.md) 及其后的极化证明控制为 $O(1/(n\log n))$，后项由 $P Y\Phi_3(P)Y P$ 控制为 $o(1/n)$。此处的 $\theta=o(1)$ 仍未证明。上面的中间位置方法在 (3) 下直接得到 (1)，完全不需要该条件。

(1) 保留一个与样本及其他乘子独立的探针。若 $Y,Z$ 都从原无序中取出，两者参与生成谱投影 $P$，条件于 $P$ 后的高斯分部积分不再可用。本篇没有把该情形或任何固定局部单项式的最坏对角值作为推论。
