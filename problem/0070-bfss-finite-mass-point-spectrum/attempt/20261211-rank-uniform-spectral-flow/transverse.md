# 伴随低能谱上的横向对易子

沿用[伴随表示](adjoint.md#八超荷实现)和[惯性估计](inertia.md#颜色收缩)的算符实现。以下为本次纸面推导，待独立复核。结论直接作用在带线性项的 $K_n=H_{\rm ad}-L(n)$ 上，$n\in S^8$ 为任意实单位向量，$L(e)=[X_e,\cdot]$。每个常数 $C$ 均可独立于秩、轴、能量和位置。两个符号由反转 $n$ 互换。

## 适用范围

* [式 (16)](#固定轴的强化) 对每条轴给出横向低谱估计。在质量窗中，$N=o(R)$ 时可以在费米插入和辅助能量投影之后两处删去横向乘子高于任一固定正阈值的部分。
* [式 (19)](#角分层与平滑谱截断合用) 对全惯性 $\mathcal I=\sum_i L_i^2$ 给出轴平均结论。在费米插入之后、辅助能量投影之前可删去 $\mathcal I\ge4R^2$ 的颜色，$R\ge N^{19/12+\delta}$，$\delta>0$ 任意固定。两条结论均保留[原子所需的响应](fermion.md)。
* [式 (7)](#物理低能态的加权对易子) 与[式 (11)](#加权对易子的高阶矩) 在原始物理空间成立。它们用于从实际矩阵构造可测的终端块并控制删去项，不需要假设矩阵已经接近对易。

上述低惯性颜色包括任意远分离簇的内部，不能直接从结论得到位置半径的上界。

## 低谱估计

取正交基使 $n=e_9$，写 $L_i=L(e_i)$。对 $R>0$、$0<a\le1$，令
\[
 L=(L_1,\ldots,L_8,aL_9)^t,\qquad
 S=(L^*L+R^2)^{-1/2},\qquad
 P=\mathbf1_{[0,\varepsilon]}(K_n),\qquad \varepsilon\ge0 .
\]
这里 $S$ 只作用在外部颜色上，$SL_i$ 按有界乘子理解。对每个横向 $i\le8$，有
\[
 \boxed{\quad
 \| S L_i P\|^2
 \le C\left(\frac{\varepsilon}{aR}
       +\frac{\sqrt N}{\sqrt a\,R^{3/2}}
       +\frac{N}{R^3}\right).
 \quad} \tag{1}
\]
取 $a=1$，当 $\varepsilon=O(N^{-1/3})$ 且 $R/N^{5/3}\to\infty$ 时，右边为 $o(N^{-2})$。这足以处理未归一化的费米插入。式 (1) 不要求任何半径矩或壳层支撑。乘子的顺序必须保留，通常 $SL_i\ne L_i S$。

## 乘子与定义域

固定实单位 $w\in S_-$，写 $A=Q(\gamma^i w)$、$B=Q(w)$。在共同物理核心上有
\[
 A^2=K_n,\qquad B^2=A^2+2L_9,\qquad
 \{A,B\}=-2L_i,\qquad
 \|[A,L]\|,\ \|[B,L]\|\le6\sqrt N .
\]
末式来自 $[Q(v),L_j]=-i\Theta(\gamma^jv)$ 与[颜色收缩界 (3)](inertia.md#颜色收缩)。这些超荷在核心上本质自伴。对任一乘子 $C_0$，若 $C_0$ 光滑有界、保持规范等变且 $[A,C_0]$ 有界，则 $C_0$ 保持 $D(A)$，由核心逼近即得。

令 $C_i=S^2L_i$。由 $|aL_9|\le S^{-1}$ 和 $\|LS\|\le1$，
\[
 \|SL_i\|,\ \|L_iS\|\le1,\qquad
 \|C_i\|\le R^{-1},\qquad
 \|S^{-1/2} C_i u\|\le R^{-1/2}\|SL_i u\| .
\]
第一条算子序关系用到平方根的单调性。所需导数界为
\[
 \|[A,S]\|+\|[B,S]\|\le C\sqrt N/R^2,\qquad
 \|S^{-1}[A,C_i]\|\le C\sqrt N/R . \tag{2}
\]
对前者，将 $S$ 写成
\[
 \frac1\pi\int_0^\infty t^{-1/2}(L^*L+R^2+t)^{-1}\,dt .
\]
预解式与任一所列超荷的交换子范数至多 $12\sqrt N(R^2+t)^{-3/2}$，按逆矩阵求导即可。后者直接展开为
\[
 S^{-1}[A,C_i]
 =S[A,L_i]-S\big([A,L^*]L+L^*[A,L]\big)S^2L_i .
\]
这给出 (2)。以上均是点态矩阵乘子的导数，超荷的零阶势与它们对易。

对 $v=Su$ 或 $v=C_i u$，先在核心上用
\[
 \|Bv\|^2\le\|Av\|^2+(2/a)\|S^{-1/2}v\|^2 . \tag{3}
\]
由于 $S^{-1/2} S$、$S^{-1/2} C_i$ 有界，核心按 $A$ 图范数逼近 $u$ 时，$Bv$ 也收敛。于是这两个 $v$ 对一切 $u\in D(A)$ 都属于 $D(B)$。无须 $u\in D(B)$，可定义
\[
 U(u)=BSu-[B,S]u,\qquad
 V(u)=SL_i Au+S^{-1}[A,C_i]u .
\]
它们都从 $D(A)$ 连续映到原 Hilbert 空间，在核心上分别为 $SBu$、$S^{-1}AC_i u$。

## 两个超荷的配对

由核心反对易式与 $C_i u$ 配对，逐项分部积分，得到
\[
 2\|SL_i u\|^2
 \le\|Au\|\,\|BC_i u\|+\|U(u)\|\,\|V(u)\| . \tag{4}
\]
左侧使用 $\langle L_i u,C_i u\rangle=\|SL_i u\|^2$。右侧的原始第二项为 $|\langle Bu,AC_i u\rangle|$，将 $S$、$S^{-1}$ 分别置于两侧。上述图连续性把 (4) 延拓到 $D(A)$。

令 $M=\|SL_i P\|\le1$，取 $u=Pu$，$\|u\|=1$。因 $P$ 为 $A^2$ 的低谱投影，$Au$ 仍在 $P$ 的像中，故
\[
 \|Au\|\le\sqrt\varepsilon,\qquad
 \|SL_i Au\|\le M\sqrt\varepsilon .
\]
第二个估计保留了 $M$，从而能在最后吸收该项。置
$\sigma=\sqrt\varepsilon/R+\sqrt N/R^2$、$\rho=(aR)^{-1/2}$，由 (2)、(3) 得
\[
 \|U(u)\|\le C(\sigma+\rho),\qquad
 \|BC_i u\|\le C(\sigma+\rho M),\qquad
 \|V(u)\|\le M\sqrt\varepsilon+C\sqrt N/R .
\]
代回 (4) 并在单位向量上取上确界，
\[
 M^2\le C\left(
 \frac{\varepsilon}{R}
 +\frac{\sqrt{N\varepsilon}}{R^2}
 +\frac N{R^3}
 +\frac{\sqrt N}{\sqrt a\,R^{3/2}}
 +M\sqrt{\frac{\varepsilon}{aR}}\right).
\]
混合项由前后两项的算术平均控制，末项用 Young 不等式吸收，得到 (1)。若 $P=0$ 则结论直接成立。

## 排除远离的颜色对

现在取 $a=1$。给定随配置可测、规范等变的九个两两对易 Hermitian 矩阵 $Y_j(X)$，其选择与 $n$ 无关。设
\[
 \mathcal D=\left\{X:\left(\sum_j\|X_j-Y_j\|_{\rm op}^2\right)^{1/2}\le D\right\},
 \qquad
 T=\mathbf1_{\mathcal D}\mathbf1_{[R^2,\infty)}
             \left(\sum_j [Y_j,\cdot]^2\right).
\]
$T$ 是外部颜色的正交投影。在 $\mathcal D$ 内，它保留 $Y$ 联合本征值距离至少 $R$ 的颜色对，包括这两个颜色方向的实 Hermitian 线性组合。允许有重根。在该区域以外可直接置 $T=0$。

对任意归一化物理列 $W$，用[费米插入](fermion.md)的符号写
$N_w=(\theta^b(w)W)_b$，$w=w(n)$ 为任意可测实单位旋量。以 $dn$ 表示归一化球面测度，$P_n=\mathbf1_{[0,\varepsilon]}(K_n)$。则
\[
 \boxed{\quad
 \int_{S^8}\|P_n T N_{w(n)}\|_\tau^2\,dn
 \le C(N^2-1)
 \left(\frac{\varepsilon}{R}+\frac{\sqrt N}{R^{3/2}}
                   +\frac N{R^3}+\frac{D^2}{R^2}\right).
 \quad} \tag{5}
\]
这里 $\|\cdot\|_\tau$ 为归一化列范数。源可以没有确定能量。证明只对投影前的源限制位置，无需对投影后的向量作支撑假设。

具体地，令 $\widetilde L,\widetilde S$ 是 $L,S$ 中把 $X$ 换为 $Y$ 的乘子。由于支撑内 $\|L-\widetilde L\|\le 2D$，有
\[
 \|\mathbf1_{\mathcal D}(S L_i-\widetilde S\widetilde L_i)\|
 \le 2D/R .
\]
为核对对非交换矩阵的适用性，取
$\mathbb D=\left(\begin{smallmatrix}0&L^*\\ L&0\end{smallmatrix}\right)$。
$\mathbb D(\mathbb D^2+R^2)^{-1/2}$ 的右上块含所有 $SL_i$。将此函数写成
\[
 \frac2\pi\int_0^\infty
           \mathbb D(\mathbb D^2+R^2+t^2)^{-1}\,dt .
\]
每个被积项是两个虚参数预解式的平均，代换的差范数至多 $2D/(R^2+t^2)$。积分给出所需界。这个证明对每个有限矩阵逐点进行。

定义正乘子 $Z_n=\sum_{i\perp n}(\widetilde S\widetilde L_i)^*
(\widetilde S\widetilde L_i)$，求和取横向正交基。在联合特征坐标的任意非零差向量 $v$ 上，其本征值为
\[
 z_n(v)=\frac{|v|^2}{|v|^2+R^2}\left(1-\frac{(n\cdot v)^2}{|v|^2}\right).
\]
由 (1) 和上述扰动估计，
\[
 \|Z_n^{1/2}TP_n\|^2\le C\left(\frac{\varepsilon}{R}
       +\frac{\sqrt N}{R^{3/2}}+\frac N{R^3}+\frac{D^2}{R^2}\right). \tag{6}
\]
对每个固定 $X$ 和 $|v|\ge R$，除零测度方向外，$z_n(v)>0$，且
\[
 \int_{S^8} z_n(v)^{-1}\,dn
 \le 2\,\frac{\int_{-1}^1(1-t^2)^2\,dt}{\int_{-1}^1(1-t^2)^3\,dt}
 =\frac73 .
\]
$T Z_n^{-1} T$ 在 Hermitian 实颜色空间上是实对称乘子，逆仅在所选非零本征值上取。逐点对实正交本征基应用 CAR，每个单位实颜色的费米插入平方为 $1/2$，与 $w(n)$ 无关。故由非负积分换序，
\[
 \int_{S^8}\|Z_n^{-1/2}T N_{w(n)}\|_\tau^2\,dn
 \le\frac76(N^2-1).
\]
$P_n$ 的可测性也可由可测选择旋转到 $n$ 的空间旋转及其酉作用得到。由 Fubini，在几乎每个 $n$ 上可在配对中把 $T$ 写成 $T Z_n^{1/2} Z_n^{-1/2} T$。结合 (6) 即得 (5)。特别地，方向与色对连线平行时的退化不产生秩损失。

## 在原子上的应用

若 $E\le B/N$ 是实际正点能量，取其完整多重态，令 $w(n)$ 属于 $\gamma(n)$ 的负手性空间。用
$\varepsilon=3(N^2-1)^{1/3}E$、
$P_n'=\mathbf1_{[0,\varepsilon]\setminus\{E\}}(K_n)$。
当
\[
 N^{5/3}=o(R),\qquad ND=o(R),
\]
式 (5) 右侧为 $o(1)$。由[费米插入下界 (1)](fermion.md) 及相应 $L^2$ 空间中的三角不等式，
\[
 \int_{S^8}\|P_n'(1-T)N_{w(n)}\|_\tau^2\,dn\ \ge\ 7/108-o(1).
\]
该条件允许中心随位置变化，且无需统一控制整个状态的半径。例如，若各簇在矩阵算子范数下可同时用误差 $O(N^{5/6})$ 的标量中心描述，则可删去中心距离远大于 $N^{11/6}$ 的跨簇插入。结论仍保留各簇内部、外部颜色的对角部分和 $\mathcal D$ 外的源，尚未排除这些部分承担全部低能响应。

## 物理低能态的加权对易子

还可以从原始物理算符导出 (5) 所需的对易比较。写
\[
 \mathcal I=\sum_{j=1}^9L_j^2,\qquad
 F_{ij}=[X_i,X_j]/i,\qquad
 S_D=(\mathcal I+D^2)^{-1/2},\qquad
 u_D(X)^2=\sum_{i<j}\|S_D F_{ij}\|_{\rm HS}^2 ,
\]
此处 $D>0$ 为一个尺度，$F_{ij}$ 分母的 $i$ 表示虚数单位。对任意原始物理形式域单位列 $W$，有
\[
 \boxed{\quad
 \langle u_D^2\rangle_W
 \le C\left(\frac{N^2}{D}+\frac{N^3}{D^4}
                     +\frac{\langle h_N\rangle_W}{D^2}\right).
 \quad} \tag{7}
\]
这是在外部颜色方向对原始对易子作正则化。无论 $X$ 的半径多大，右侧不含位置项。下文继续用 $\mathcal I$ 表示外部惯性，算符作用于 $F$ 时把它看作颜色列。

先取紧支撑光滑物理核。置 $J_{ij}=S_D^2 F_{ij}$，以
\[
 M_\alpha(J)=-\sum_{i<j,b} J_{ij}^b(\theta^b)^t\gamma^{ij} e_\alpha
\]
替代超荷中的二次项，故 $\|M_\alpha(J)\|_{\rm op}\le C u_D/D$。将 $\{Q_\alpha,M_\alpha(J)\}$ 对十六个标签平均。动量项的系数由一、二伽马的迹正交消失，二次乘子贡献恰为 $\sum F_{ij}\cdot J_{ij}=u_D^2$。余项来自动量对 $J$ 求导。对任意实颜色矩阵 $G$ 和两个实单位旋量 $v_1,v_2$，
\[
 \left\|\sum_{b,c} G_{bc}\theta^b(v_1)\theta^c(v_2)\right\|
 \le\tfrac12\|G\|_1 ,
\]
由实奇异值分解和 CAR 即得，$\|\cdot\|_1$ 为核范数。故余项的算子范数至多是有限个 $\|\partial_{x_l}J_{ij}\|_1$ 之和乘绝对常数。

以下 $L$ 取 $a=1$。每个方向上的导数为
\[
 dJ=S_D^2\,dF-S_D^2\big((dL)^*L+L^*dL\big)S_D^2 F .
\]
第一项的导数矩阵算子范数至多 $C/D$，因为 $dF$ 是 $L_i,L_j$ 作用于变化量的线性组合，且 $\|S_D^2L_i\|\le1/D$。因此其核范数至多 $CN^2/D$。后两项用
\[
 \sum_b\|[t^b,Z]\|_{\rm HS}^2=2N\|Z\|_{\rm HS}^2
\]
估计，其中 $t^b$ 为迹正交归一的实颜色基，$Z$ 为任意复无迹矩阵。这就是伴随 Casimir，也可对矩阵单位求和再去掉标量方向。对每个 $F_{ij}$ 有 $\|LS_D^2 F_{ij}\|\le u_D$、$\|S_D^2 F_{ij}\|\le u_D/D$。故后两项的导数矩阵 Hilbert–Schmidt 范数各至多 $C\sqrt N\, u_D/D^2$，核范数各至多 $C N^{3/2} u_D/D^2$。用超荷作用在 $W$ 上估计反对易式的期望，得到
\[
 \langle u_D^2\rangle_W
 \le C\left[
 \frac{N^2}{D}+
 \left(\frac{\langle h_N\rangle_W^{1/2}}D
      +\frac{N^{3/2}}{D^2}\right)\langle u_D^2\rangle_W^{1/2}\right].
\]
吸收最后一项便得到 (7)。按形式图范数逼近，左侧用非负乘子形式的下半连续性即可延拓。

## 逐块构造对易中心

令 $\ell_N=1+\log N$。有绝对常数 $c_0>0$，使
\[
 u_D(X)\le\frac{c_0D}{N\ell_N^2}
 \quad\Longrightarrow\quad
 \left(\sum_j\|X_j-Y_j\|_{\rm op}^2\right)^{1/2}\le4D \tag{8}
\]
对如下可测且规范等变的对易中心 $Y$ 成立。构造只切分 $N$ 维颜色空间，不对量子态作切片或谱转移。

从一个块开始。在任何当前的块内，以 $H$ 表示九个压缩矩阵的最大谱跨度。若 $H\le D$，停止处理该块。否则取达到 $H$ 的一个分量，按下文的规则选择一个正谱隙作二分。并列时按分量序号和谱序号取第一项，儿子按谱序号排列，递归处理。使用谱投影即可，不需要在简并本征空间内选基。最后将每个矩阵在终端块上替为其压缩的迹均值，得 $Y$。它保持无迹性，且整个过程可测、规范等变。

在任一步令 $\Delta$ 表示 $X$ 迄今已删掉的全部跨块部分的合计 Hilbert–Schmidt 范数。对将要切开的块投影 $p$ 及任意支撑在此块上、Hilbert–Schmidt 范数为一的矩阵 $Z$，有
\[
 \left(D^2+\sum_j\|[X_j,Z]\|_{\rm HS}^2\right)^{1/2}
 \le C(D+H+\Delta).
\]
事实上当前块对角部分的作用只涉及这一块，其每个分量减去适当标量后算子范数至多为 $H$，删掉部分用 $\Delta$ 控制。将 $S_D$ 延拓到标量颜色上取值 $1/D$，上式左边等于 $\|S_D^{-1}Z\|_{\rm HS}$。所以由对偶性
$\|pF_{ij}p\|_{\rm HS}\le C(D+H+\Delta)u_D$。压缩后两个分量的对易子与原对易子的压缩相差两个跨当前块的部分的乘积之差，其范数至多 $2\Delta^2$。

设该块大小为 $m$，取到跨度 $H$ 的压缩分量的相邻隙为 $g_j$，$1\le j<m$。切在第 $j$ 个正隙时新增跨块部分的合计 Hilbert–Schmidt 范数记为 $\delta_j$。当 $\Delta\le D$、$\Delta^2\le D u_D$ 时，因 $H>D$，有
\[
 \sum_{j:g_j>0}g_j^2\delta_j^2\le C H^2u_D^2,\qquad
 \sum_j g_j^2 j(m-j)\ge\frac{m H^2}{2\ell_N}.
\]
第一式中每个矩阵元只被其两端所跨越的各隙的平方和计权，此和不超过总隙的平方，故可用压缩后的对易子估计。第二式是对 $H=\sum_jg_j$ 用 Cauchy 不等式，利用 $\sum_j1/(j(m-j))\le2\ell_N/m$。在正隙中取 $\delta_j^2/(j(m-j))$ 最小的切口，以第二式的求和项为权，得
\[
 \delta_j^2\le C\ell_N u_D^2\frac{j(m-j)}m .
\]
各次新删去的部分正交，故 $\Delta^2$ 按 $\delta_j^2$ 相加。对树中任意一段已处理的节点，$\sum j(m-j)/m\le\sum\min(j,m-j)\le N\log_2 N$，因为每个颜色维数在落入较小的一边时所在块的大小至少减半。也可按叶子所含的维数沿路径计数。因此 $\Delta^2\le C_1N\ell_N^2 u_D^2$。在 (8) 的小量条件下取充分小的 $c_0$，这个上界保证前述两个假设在下一步成立，由初始 $\Delta=0$ 即得全程估计。最终替换迹均值对每个分量在算子范数下代价至多 $D$，合并 $\Delta\le D$ 就得 (8)。

## 一次加权估计删去大惯性部分

现令 $\Pi_R=\mathbf1_{[4R^2,\infty)}(\mathcal I)$。若 $\langle h_N\rangle_W\le1$，则
\[
 \boxed{\quad
 \int_{S^8}\|P_n\Pi_R N_{w(n)}\|_\tau^2\,dn
 \le C N^2\left(\frac{\varepsilon}{R}
 +\frac{\sqrt N}{R^{3/2}}+\frac N{R^3}
 +\frac{N^{8/3}\ell_N^{8/3}}{R^2}\right).
 \quad} \tag{9}
\]
这里没有对易近似前提。取 $D=N^{4/3}\ell_N^{4/3}$。在每个配置上以
\[
 D_*(X)=\max\{D,c_0^{-1}N\ell_N^2 u_D(X)\}
\]
为尺度应用 (8)。这是可行的，因为 $u_{D_*}\le u_D$。于是得到一个与轴无关的 $Y$，近似误差至多 $4D_*$，并由 (7) 得
\[
 \langle D_*^2\rangle_W\le D^2+
 C N^2\ell_N^4\left(N^2/D+N^3/D^4+1/D^2\right)
 \le C N^{8/3}\ell_N^{8/3}.
\]

先在 (5) 中去掉位置限制，用 $T$ 表示 $Y$ 的全部远色对投影。对 $P_n T\Pi_R N_{w(n)}$ 要用误差的均方版本，不能在 (6) 中直接替换算子范数。把 $Z_n^{-1/2} T\Pi_R N_{w(n)}$ 记为 $V_n$。对 $u=P_nu$，设 $G_n$ 是八个横向算符 $S L_i$ 堆成的列，$\widetilde G_n$ 表示相应的 $Y$ 算符。$\widetilde G_n^*\widetilde G_n=Z_n$。写 $\widetilde G_n=J_n Z_n^{1/2}$ 的点态极分解，得
\[
 \begin{aligned}
 |\langle u,T\Pi_R N_{w(n)}\rangle_\tau|
 &=|\langle\widetilde G_n u,J_n V_n\rangle_\tau|\\
 &\le \|u\|_\tau\left(\|G_nP_n\|\,\|V_n\|_\tau
       +C R^{-1}\|D_*V_n\|_\tau\right).
 \end{aligned}
\]
此式对几乎每个方向成立，使用的是被积乘子的逐点扰动界。原先用于源的实矩阵 $T Z_n^{-1}T$ 现在两侧各压缩一个 $\Pi_R$，其非负迹只会下降。故对 $b=1,D_*$ 均有
$\int\|b V_n\|_\tau^2\,dn\le(7/6)(N^2-1)\langle b^2\rangle_W$。这同时证明了所需的可积性。配合 (1)，上式给出 (9) 右边对远色对投影部分的估计。

还需估计 $(1-T)\Pi_R$。在上文的自伴块矩阵 $\mathbb D_X,\mathbb D_Y$ 上，逐点有 $\|\mathbb D_X-\mathbb D_Y\|\le8D_*$，而 $\mathbb D_X^2$ 左上块即 $\mathcal I$。记 $p=\mathbf1_{(-R,R)}(\mathbb D_Y)$、$q_+=\mathbf1_{[2R,\infty)}(\mathbb D_X)$。对
$e^{s\mathbb D_Y}p q_+e^{-s\mathbb D_X}$ 在 $s\ge0$ 上积分其导数，被积项范数至多 $8D_*e^{-sR}$，故 $\|p q_+\|\le8D_*/R$。对负侧同时反号即可。回到左上块得到 $\|(1-T)\Pi_R\|\le16D_*/R$ 的点态界。将它用于插入列，平方积分后至多 $C N^2\langle D_*^2\rangle_W/R^2$。合并两部分便得 (9)。

取 $\varepsilon=O(N^{-1/3})$。只要 $N^{7/3}\ell_N^{4/3}=o(R)$，式 (9) 右侧即趋零。特别地，对上文质量窗的原子及其 $P_n'$，有
\[
 \int_{S^8}\|P_n'(1-\Pi_R)N_{w(n)}\|_\tau^2\,dn
 \ \ge\ 7/108-o(1).
\]
这个收缩发生在插入之后、辅助能量投影之前。即使在任意大的半径上，近对易矩阵的对角颜色也可能具有很小的惯性。因而最后的结论仍未把响应限制在有界半径内。

## 保留块内作用时的尺度

用加权对易子的高阶矩能把 (9) 降到 (1) 的尺度。设 $W$ 为归一化的物理形式域列，$\langle h_N\rangle_W\le1$。取 $R\ge N^{5/3}$，$\Pi_R$ 沿用 (9) 的原始惯性投影。则
\[
 \boxed{\quad
 \int_{S^8}\|P_n\Pi_R N_{w(n)}\|_\tau^2\,dn
 \le C N^2\left(\frac{\varepsilon}{R}+
             \frac{\sqrt N}{R^{3/2}}+\frac{N}{R^3}\right)+o(1).
 \quad} \tag{10}
\]
余项一致于这些 $R$、$W$、$\varepsilon$ 及实单位旋量的选择。改进来自保留终端块内部的整个矩阵，以及对删去项使用颜色 Hilbert–Schmidt 范数。这里只用一次切分树。

### 加权对易子的高阶矩

先证 $W$ 支撑在 $[0,N^3]$ 谱带时的估计，允许 $\|W\|_\tau\le1$。对每个固定整数 $k\ge0$，$D\ge N$ 时有
\[
M_k^2:=\|u_D^k\mathbf1_{[0,N^3]}(h_N)\|^2
 \le C_k (N^2/D)^k . \tag{11}
\]
$k=0,1$ 由定义和 (7) 成立，因为 $N^3/D^2\le N^2/D$。由 $u_D^2=\sum\langle F_{ij},S_D^2 F_{ij}\rangle$ 求导得到
\[
 |\nabla u_D|\le C(1+u_D/D).
\]
确实，对任意单位变化量，$\|S_D\,dF\|\le C$、$\|dL\|\le2$。逆矩阵导数的贡献至多 $2\|LS_D^2 F\|\,\|dL\|\,\|S_D^2 F\|\le4u_D^2/D$。零点可先将 $u_D$ 换成 $(u_D^2+\eta^2)^{1/2}$ 再取极限。

对 $k\ge2$ 令 $f=\min(u_D,K)^{k-1}$，它是有界规范不变 Lipschitz 乘子。对 $W$ 的每一列有
\[
 \|h_N^{1/2}(fW)\|^2
 =\operatorname{Re}\langle fW,f h_N W\rangle
       +\tfrac12\||\nabla f|W\|^2 .
\]
这由超荷乘积法则及符号平方得到，有界 Lipschitz 乘子先在核心上逼近即可。右边至多为 $C_k(N^3M_{k-1}^2+M_{k-2}^2)$ 乘该列的平方范数，因为 $h_N W$ 仍在同一谱带且其列范数至多乘 $N^3$。将 (7) 用于 $fW$，按齐次性补上范数，送 $K\to\infty$，得到
\[
 M_k^2\le C_k\big((N^2/D)M_{k-1}^2+D^{-2}M_{k-2}^2\big).
\]
归纳即得 (11)。使用谱带条件是为了控制 $f h_N W$，最后再去掉谱带外的部分。

### 从原始矩阵到块对角矩阵

现在固定 $D=N^{11/8}$，用 (8) 的条件定义好区 $\mathcal B$。由 (11) 及 Markov 不等式，
\[
 \Pr_W(\mathcal B^c)\le
 C_{18}\left(\frac{N^4\ell_N^4}{D^3}\right)^{18}=o(N^{-2}).
\]
因此坏区的整个费米插入平方范数为 $o(1)$。在好区写 $X^\flat$ 为上述切分的终端块对角矩阵，保留每块的原始压缩。把删去的部分的合计 Hilbert–Schmidt 范数仍记作 $\Delta$，在坏区置零。由 (8) 证明中的累计估计及 (7)，
\[
 \langle \Delta^2\rangle_W\le C N\ell_N^2\langle u_D^2\rangle_W
                     \le C N^3\ell_N^2/D . \tag{12}
\]
式 (12) 在大谱带上用的是 (11) 的 $k=1$ 情形。各终端块内的 $X^\flat$ 与其迹均值中心 $Y$ 的每个分量的算子范数相差至多 $D$。各块间的颜色矩阵子空间在 $L_i^\flat$ 下保持不变，其中 $L_i^\flat=[X_i^\flat,\cdot]$。同一块内部连同块标量的空间也保持不变，取无迹条件没有影响。

用 $G_n^\flat$ 表示 (9) 证明中 $G_n$ 的相应块对角版本。它与 $G_n$ 的扰动满足两种界，
\[
 \|G_n^\flat-G_n\|\le C\Delta/R,\qquad
 \|G_n^\flat-G_n\|_{\rm HS}\le C\sqrt N\,\Delta/R . \tag{13}
\]
这里的范数逐点取在外部颜色矩阵上。第二式在 (5) 证明的预解式差中对中间的 $\mathbb D_{X^\flat}-\mathbb D_X$ 取 Hilbert–Schmidt 范数，两侧取算子范数。由伴随 Casimir，中间量的 Hilbert–Schmidt 平方为 $4N\Delta^2$。八个块堆成列时 Hilbert–Schmidt 平方直接相加。

先处理中心距离 $|v|<R$ 的块对，含块内部。在这些子空间上 $\|L^\flat\|\le R+6D<3R/2$，最后一个不等式对充分大 $N$ 成立。故相应颜色投影 $T_<$ 满足
$\|T_<\Pi_R\|\le C\Delta/R$，证明同 (9) 中的指数积分，谱隙改为 $R/2$。这部分源的平方范数至多为
\[
 C N^2\langle\Delta^2\rangle_W/R^2
 \le C N^5\ell_N^2/(DR^2).
\]
仅用这个估计时，所取幂次尚不足够。改在同一指数积分中对 $\mathbb D_X-\mathbb D_{X^\flat}$ 取 Hilbert–Schmidt 范数，就有
$\|T_<\Pi_R\|_{\rm HS}\le C\sqrt N\,\Delta/R$。点态地，对任意从外部颜色出发的矩阵 $B_0$，
\[
 \|B_0 N_{w(n)}(X)\|_\tau^2
 \le \|B_0\|_{\rm HS}^2\,\|W(X)\|_\tau^2 . \tag{14}
\]
对实矩阵有右侧的一半，由逐行 CAR 成立。对复矩阵分开实部、虚部再用平方和不等式即得 (14)。于是 $T_<$ 部分实际至多 $C N^4\ell_N^2/(DR^2)=o(1)$。

### 远块对的角积分

余下各对均有 $|v|\ge R$，记 $b=|\operatorname{proj}_{n^\perp}v|/|v|$。当 $b<C_0D/R$ 时，任意一对的轴测度至多 $C(C_0D/R)^8$，其中 $C_0$ 是稍后选定的绝对常数。选中这些对的投影记作 $T_{\rm cone}$，始终限制在好区。因 $\|T_{\rm cone}\Pi_R\|_{\rm HS}^2\le\operatorname{rank}T_{\rm cone}$，由 (14) 逐对求和，其源的平方范数平均至多
$C N^2(D/R)^8=O(N^{-1/3})$。这里投影乘积的次序与 (10) 一致。

在其余远块对上，按 $s/2<b\le s$ 作二进分层，$s=1,1/2,\ldots$，每层的颜色投影记为 $T_s$。由 (5) 证明中的乘子扰动界，$G_n^\flat$ 与仅保留中心 $Y$ 的横向列相差至多 $CD/R$。在每个所选块对上，中心横向列的最小奇异值至少为 $b/\sqrt2$。故选足够大的 $C_0$ 后，$G_n^\flat$ 在每个所选对上有最小奇异值至少 $c s$。而且其像也在同一对的八份直和内。取点态矩阵 $J_s$，使
\[
 (G_n^\flat)^* J_s=T_s,\qquad
 J_s=J_s T_s,\qquad \|J_s\|\le C/s.
\]
可在各块对上用有限矩阵的广义逆，故等变且可测。在坏区置零。

令 $V_s=J_s\Pi_R N_{w(n)}$。由 $T_s\Pi_R N_{w(n)}=(G_n^\flat)^*V_s$，
\[
 \|P_n T_s\Pi_R N_{w(n)}\|_\tau
 \le\|G_nP_n\|\,\|V_s\|_\tau+
             \|(G_n^\flat-G_n)^* V_s\|_\tau . \tag{15}
\]
对每个固定配置，$T_s$ 在轴上的平均秩至多 $C N^2s^8$。因此由 (14)，
$\int\|V_s\|_\tau^2\,dn\le C N^2s^6$。对第二项，(13) 的算子范数界和同一秩估计给出
\[
 \int\|(G_n^\flat-G_n)^* V_s\|_\tau^2\,dn
 \le \frac{C\langle\Delta^2\rangle_W}{R^2} N^2 s^6 .
\]
另将 (14) 用于 $(G_n^\flat-G_n)^*J_s\Pi_R$，以 (13) 的 Hilbert–Schmidt 界估计第一因子，得到同一右侧中把 $N^2s^6$ 换成 $N s^{-2}$ 的界。取两者的几何平均，可换成 $N^{3/2}s^2$。两项在 $L^2(dn)$ 的范数分别带有 $s^3$ 和 $s$，按三角不等式求和没有层数损失。由 (1)、(12)、(15)，所有这些层的总平方范数平均至多
\[
 C N^2\left(\frac{\varepsilon}{R}+\frac{\sqrt N}{R^{3/2}}
                              +\frac{N}{R^3}\right)
       +\frac{C N^{9/2}\ell_N^2}{D R^2}.
\]
末项为 $O(N^{-5/24}\ell_N^2)$。连同坏区、近块对和窄锥的估计，这就证明了 $[0,N^3]$ 谱带上的 (10)。对一般的 $\langle h_N\rangle_W\le1$，谱带外部分 $W_>$ 的列范数至多为 $N^{-3/2}$，其整个费米插入列的范数至多为 $\sqrt{(N^2-1)/2}\,N^{-3/2}=O(N^{-1/2})$。由三角不等式即得完整的 (10)。

特别地，若 $N^{5/3}=o(R)$，对 $E\le B/N$ 的实际正能多重态，仍有
\[
 \int_{S^8}\|P_n'(1-\Pi_R) N_{w(n)}\|_\tau^2\,dn\ge7/108-o(1).
\]
这个尺度无需对易近似或半径假设。谱投影仍取自辅助算符，未将低惯性外部颜色识别为原始物理空间的一条新本征支。

## 固定轴的强化

对单轴可以直接用真实 $X$ 的横向乘子，得到更低的尺度。置 $a=1$，定义
\[
 Z=G_n^*G_n=\sum_{i\perp n}(SL_i)^*SL_i,\qquad
 \gamma=\sqrt{\varepsilon/R},\qquad \beta=\sqrt N/R^{3/2}.
\]
此处 $Z$ 与 (5) 中用对易中心定义的 $Z_n$ 有别。无须 $X$ 对易，$0\le Z\le8$。对任意固定 $0<t<8$，有常数 $c_t,C_t>0$，使
\[
 \boxed{\quad
 \varepsilon\le c_t R
 \quad\Longrightarrow\quad
 \|\mathbf1_{[t,\infty)}(Z)P_n\|^2\le C_t N/R^3 .
 \quad} \tag{16}
\]
另有不取固定截断的估计
\[
 \|Z^{3/2}P_n\|^2\le C(\gamma^3+\beta^{3/2}). \tag{17}
\]
(16) 中小能量相对条件只用于吸收，不需让 $\varepsilon$ 本身趋零。

先核对超荷对 $Z$ 的导数。对每个横向 $i$ 取前述 $A_i=Q(\gamma^i w)$。在自伴块矩阵 $\mathbb D$ 的各份上让 $A_i$ 同样作用，由 $[A_i,L]$ 界得 $\|[A_i,\mathbb D]\|\le C\sqrt N$。用 (5) 证明中的预解式积分对 $\mathbb D(\mathbb D^2+R^2)^{-1/2}$ 求交换子，得到每个 $SL_j$ 与 $A_i$ 的交换子范数至多 $C\sqrt N/R$，故
\[
 \|[A_i,Z]\|\le C\sqrt N/R,\qquad
 \|[A_i,f(Z)]\|\le C_f\sqrt N/R \quad(f\in C_c^\infty(\mathbb R)).
\]
后者由傅里叶表示与 Duhamel 公式即得。也可在每一点对矩阵导数使用该公式，因为 $Z$ 只作用在外部颜色上。这些乘子保持各 $D(A_i)$。

对任意在共同域内的 $v$，记 $m=\|v\|$、$\alpha=\max_i\|A_i v\|/\sqrt R$。由 (2)–(4) 和 $\|SL_i\|\le1$，有
\[
 \langle v,Zv\rangle\le C(\alpha+\beta m)
                                      (\alpha+(1+\beta)m). \tag{18}
\]
具体地，(4) 中 $\sqrt R\|BC_i v\|$ 和 $\sqrt R\|U(v)\|$ 均至多 $C(\alpha+(1+\beta)m)$，而 $\|V(v)\|/\sqrt R\le C(\alpha+\beta m)$，逐方向相加即可。

取 $f\in C_c^\infty$ 在 $[t,8]$ 上为一，在 $(-\infty,t/2]$ 上为零，$0\le f\le1$。令 $M=\|f(Z)P_n\|$。对任意单位 $u=P_nu$，取 $v=f(Z)u$，则
\[
 \langle v,Zv\rangle\ge(t/2)m^2,\qquad
 m\le M,\qquad \alpha\le\gamma M+C_t\beta .
\]
最后一条再次用到 $A_i u=P_n A_i u$。若 $\beta\ge1$，(16) 直接成立。对 $\beta,\gamma\le1$，代入 (18) 并取上确界，得
\[
 (t/2)M^2\le C\gamma M^2+C_t(\beta M+\beta^2).
\]
令 $\gamma$ 足够小后吸收，得到 $M^2\le C_t\beta^2$，故有 (16)。

为证 (17)，可假设 $\beta,\gamma\le1$。令 $T_3=\|Z^{3/2}P_n\|$，则谱测度 Hölder 不等式给 $\|ZP_n\|\le T_3^{2/3}$。取 $v=Zu$，同样得到 $m\le T_3^{2/3}$、$\alpha\le\gamma T_3^{2/3}+C\beta$。代入 (18) 并取上确界，
\[
 T_3^2\le C\big((\gamma+\beta)T_3^{4/3}
                         +\beta T_3^{2/3}+\beta^2\big).
\]
Young 不等式即给 (17)。

因此若 $N=o(R)$、$\varepsilon=O(N^{-1/3})$，置 $C_n=\mathbf1_{[0,t)}(Z)$，对上述实际多重态及相应 $P_n'$，每条轴上都有
\[
 \|C_nP_n'C_n N_{w(n)}\|_\tau^2\ge7/108-o(1).
\]
确实，$(1-C_n)P_n'$ 和 $P_n'(1-C_n)$ 的范数均至多 $C_t\sqrt N/R^{3/2}$，而插入列的范数至多 $N$。该界对轴一致。它限制的量是相对总惯性正则化的横向对易子。即使矩阵对易，与轴近乎平行的远色对也可给出小 $Z$，所以 (16) 单独不推出 (10) 中的全惯性结论。

## 角分层与平滑谱截断合用

对 $\varepsilon=O(N^{-1/3})$，可再降低 (10) 的全惯性尺度。对任意固定 $\delta>0$，若 $\langle h_N\rangle_W\le1$ 且 $R\ge N^{19/12+\delta}$，则
\[
 \boxed{\qquad
 \int_{S^8}\|P_n\Pi_R N_{w(n)}\|_\tau^2\,dn=o(1).
 \qquad} \tag{19}
\]
只需考虑 $0<\delta<1/12$。在 (10) 的证明中改用 $D=N^{4/3+\delta/2}$。此时 $N^4\ell_N^4/D^3=N^{-3\delta/2}\ell_N^4$，故在 (11) 取足够大的固定 $k$ 仍使坏区概率为 $o(N^{-2})$。式 (12)–(14) 不变。近块对的误差仍为 $O(N^4\ell_N^2/(D R^2))=o(1)$。将窄锥阈值改为 $s_*=N^{-1/4-\delta/4}$，则 $D/R=o(s_*)$ 且 $N^2s_*^8=o(1)$。

考虑其余角层 $s\ge s_*$。令
\[
 \mathbb G=\begin{pmatrix}0&G_n^*\\G_n&0\end{pmatrix},
 \qquad F_s=f(\sqrt Z/s),
\]
其中 $f$ 为固定实偶光滑函数，取值在 $[0,1]$，在零附近为零，在 $|x|\ge c$ 时为一，$c$ 为 (15) 前最小奇异值下界中的常数。于是 $F_s$ 是 $f(\mathbb G/s)$ 的左上块。对 $1-f$ 用傅里叶表示及 Duhamel 公式，得
\[
 \|[A_i,F_s]\|\le C\sqrt N/(R s),\qquad
 \|F_s-F_s^\flat\|\le C\Delta/(R s),\qquad
 \|F_s-F_s^\flat\|_{\rm HS}\le C\sqrt N\,\Delta/(R s).
\]
末两式分别在 Duhamel 公式中使用 (13) 的两种范数，均为点态界。

重复 (16) 的证明，取 $v=F_s u$、$M=\|F_sP_n\|$。这时有
$\langle v,Zv\rangle\ge c' s^2 m^2$、$\alpha\le\gamma M+C\beta/s$。在 (18) 取上确界，
\[
 c's^2M^2\le C\big((\gamma+\beta)M^2+(\beta/s) M+\beta^2/s^2\big).
\]
由于 $\gamma+\beta=o(s_*^2)$，吸收得到 $M\le C\beta/s^3$。又因 $G_n^\flat$ 保持各块对且在所选对上有最小奇异值下界，$F_s^\flat T_s=T_s$。于是
\[
 \|P_n T_s\Pi_R N_{w(n)}\|_\tau
 \le (C\beta/s^3)\|T_s\Pi_R N_{w(n)}\|_\tau
      +\|(F_s^\flat-F_s)T_s\Pi_R N_{w(n)}\|_\tau .
\]
第一项的平方对轴平均至多 $C N^2\beta^2 s^2$。第二项由 (14) 和两种扰动界，平方平均至多
\[
 \frac{C\langle\Delta^2\rangle_W}{R^2}
       \min(N^2s^6,N s^{-2})
 \le\frac{C\langle\Delta^2\rangle_W}{R^2}N^{3/2}s^2 .
\]
两者取平方根均带因子 $s$，可按三角不等式求和。总平方平均至多
$C N^2\beta^2+C N^{9/2}\ell_N^2/(D R^2)=o(1)$。其余谱带按 (10) 末段处理，这就证明了 (19)。

故对原子而言，源端保留 $\mathcal I<4R^2$ 后的轴平均下界 $7/108-o(1)$ 在 (19) 的尺度仍成立。截断没有移过 $P_n$，未假设它们对易。
