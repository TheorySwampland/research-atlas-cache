# 单轴梯度的精确交换子

[规范截断图界](jet.md) 使用了至多三阶导数和一个秩多项式。对只依赖一条轴的标量，下面用十六个超荷同时构造原像，消去整个三阶导数。这使代价直接按 Hessian 的核范数计。该界也适用于旋转后的轴。

## 恒等式

取轴为九，$\phi$ 是只依赖 $X_9$ 的光滑实规范不变函数。令 $F_a=\partial_{x_9^a}\phi$，$H_{ab}=\partial_{x_9^a}\partial_{x_9^b}\phi$。取实单位旋量 $v$，用
\[
 Q'_\delta=Q(\gamma^9 e_\delta),\qquad
 C=\sum_a F_a\,\theta^a(v)=i[Q(\gamma^9v),\phi].
\]
对横向两指标及三指标集 $I\subset\{1,\ldots,8\}$，以升序记 $\gamma^I$，取 $\epsilon_I=+1$（二指标）、$-1$（三指标）。定义
\[
 T_{\rho\sigma\delta}=\tfrac1{28}\sum_I\epsilon_I
            \gamma^I_{\rho\sigma}(\gamma^I v)_\delta,\qquad
 B_\delta=\tfrac12\sum_{a,b,\rho,\sigma} H_{ab}
               T_{\rho\sigma\delta}\theta_\rho^a\theta_\sigma^b .
\]
则 $B_\delta$ 反自伴，在物理核心上
\[
 \boxed{\qquad i[h_N,C]=\sum_{\delta=1}^{16}[B_\delta,Q'_\delta].
 \qquad} \tag{1}
\]
右边的形式只需 $H$，没有 $\nabla H$。

为证明 (1)，在两侧对动量采用对称次序。左边按[规范协变的梯度微分](jet.md#梯度插入与规范性) 直接得
\[
  i[h_N,C]=\sum_{a,b}\left(
  \theta^a(v)\tfrac12\{H_{ab},p_9^b\}+
  \sum_{i\le8}\theta^a(\gamma^i v) H_{ab}[x_i,x_9]^b_{\mathfrak k}
                      \right). \tag{2}
\]
$Q'$ 中 $p_9,p_i,[x_i,x_9],[x_i,x_j]$ 的旋量系数依次为 $I,\gamma^{i9},-\gamma^i,-\gamma^{ij9}$。对这些矩阵 $L$，收缩 $T$ 得
\[
 \sum_{\sigma,\delta}T_{\rho\sigma\delta} L_{\sigma\delta}
 =\tfrac1{28}\sum_I\epsilon_I(\gamma^I L\gamma^I v)_\rho
 =\begin{cases}
 v_\rho,&L=I,\\
 (\gamma^i v)_\rho,& L=-\gamma^i,\\
 0,& L=\gamma^{i9},-\gamma^{ij9}.
 \end{cases} \tag{3}
\]
逐个计算，二、三指标未经相减的两系数在 $I,\gamma^i$ 上为 $(-28,-56)$、$(-14,14)$。另两个斜矩阵的消失也可由下一段的循环式得到。由 CAR，右边交换子的动量对称项及所有零阶势项已由 (3) 给出，正好是 (2)。

还需处理动量经过 $H$ 的余项。对称次序使它正比于
\[
 \sum_{a,b,c,\rho,\sigma,\delta}
  \partial_{x_9^c} H_{ab}\ T_{\rho\sigma\delta}
                \{\theta_\rho^a\theta_\sigma^b,\theta_\delta^c\}.
\]
因 $T$ 在前两指标反对称且 $H$ 对称，乘积中只余完全反对称的三费米项。三阶导数对 $a,b,c$ 完全对称，故只需
\[
 T_{\rho\sigma\delta}+T_{\sigma\delta\rho}
       +T_{\delta\rho\sigma}=0 . \tag{4}
\]
将各实斜矩阵视为二形式，(4) 即
$\sum_{|I|=2}\gamma^I\wedge\gamma^I=
  \sum_{|I|=3}\gamma^I\wedge\gamma^I$
在横向指标上成立。确实，[九维旋转的四级消失](rotation.md#算符与空间) 给左边等于 $-\sum_{i\le8}\gamma^{i9}\wedge\gamma^{i9}$。相对 $\gamma^9$ 正负空间的非对角斜矩阵有两组等长正交基的选法。其一是 $8+56$ 个 $\gamma^{i9},\gamma^{ijk}$，由 Clifford 迹正交和维数即得。其二是标准的正负空间之间单平面旋转乘归一化因子，逐项外平方为零。基不变性给出右边的同一值。最后 $\gamma^{i9},\gamma^{ij9}$ 对所有横向二、三伽马均迹正交，故 (4) 使 $T$ 后两指标与它们的收缩为零，亦核对 (3)。这就完成 (1)。

## 图界

在每一点 $H$ 可实正交对角化，其每个本征方向只给一个颜色的二费米项。因此
\[
 \|B_\delta(x)\|\le C_0\|H(x)\|_1,\qquad
 \|h_N^{1/2} C u\|
 \le C_1\left(\|F\|_\infty\|h_N^{1/2}u\|
                  +\|\|H\|_1\|_\infty\|u\|\right)
 \tag{5}
\]
常数只来自固定的旋量维数，$\|\cdot\|_1$ 为矩阵核范数。证明用 $C^2=|F|^2/2$ 和
\[
 \|h_N^{1/2} C u\|^2
 =\operatorname{Re}\langle Q'(v)(C^2 u),Q'(v)u\rangle
    +\operatorname{Re}\langle C u,[h_N,C]u\rangle .
\]
将 (1) 里的超荷分别移向两侧，$|\nabla |F|^2|\le2\|H\|_1 |F|$，吸收 $\|h_N^{1/2}Cu\|$ 的一次项即可。若各导数只在输入支撑附近有界，先将 $u$ 截在该区域内。式 (1) 用光滑输入验证后，式 (5) 由物理形式域逼近成立。$[h_N,\phi]=-i\{Q'(v),C\}$ 有同一上界。对于一般的矩阵谱函数，$\|H\|_1$ 仍可能有颜色维数损失。

## 在大半径壳上去掉非对角色的核范数

对单轴谱函数，有比 (5) 更有用的**低能输出**版本。其代价只数 $N$ 个本征值方向上的 Hessian，剩下的颜色方向付一个随半径衰减的误差。以下 $P_N=C N^C$ 中常数可依赖事先固定的多项式次数。

取 $R\ge (CN)^C$、$a=R/(C_2N^{C_2})$，其中 $C_2\ge4$ 固定。设 $\lambda_1\ge\cdots\ge\lambda_N$ 为 $X_9$ 本征值，$\phi(X_9)=f(\lambda)$，其中 $f$ 为无迹超平面上的光滑对称实函数。设
\[
 \|Df\|_\infty\le L/R,\qquad
 \sup_\lambda\|D^2 f(\lambda)\|_1\le K/R^2,\qquad
 L,K\le P_N .
\]
另要求 $f$ 在 $|\lambda_i-\lambda_j|\le 4a$ 时对第 $i,j$ 两坐标的偏导数相等。偏导一律可取沿去迹投影的延拓。在下文只需满足这些要求的 $f$，末节给出构造方法。

对支撑在 $R/2\le r\le 2R$ 的 $u\in D(h_N)$，令 $m=\|u\|$，$b=\|h_N^{1/2}u\|$，$d=\|h_Nu\|$，$\Pi_1=\mathbf1_{[0,1]}(h_N)$。有
\[
 \boxed{\quad
 \|\Pi_1[h_N,\phi]u\|\le
 C\left(\frac L R\sqrt{m d}+\frac K{R^2} m\right)
                 +P_N R^{-5/2}(m+d) .
 \quad} \tag{6}
\]
在该式的第一项中 $C$ 为绝对常数。对于矩阵全空间的 Hessian，通常还有 $\sum_{i\ne j}|(\partial_i f-\partial_j f)/(\lambda_i-\lambda_j)|$ 的代价，(6) 将它移到了后一项。$R$ 的多项式下限不能由此忽略。

### 先压缩原像

在 $X_9$ 的对角标架中，实颜色空间的 $H$ 在对角部分正是 $D^2 f$，在每对非对角实根平面上是标量 $(\partial_i f-\partial_j f)/(\lambda_i-\lambda_j)$。直接对互异谱的本征值方程微分两次即可，重根邻域 $f$ 只依赖相应组内的和。后一事实也说明 $\phi$ 是光滑矩阵函数，可用各个相离谱组的投影迹作局部坐标。这里不需要全局光滑对角标架。全部 $H$ 的核范数至多 $P_N/R^2$，由梯度、最小活跃隙和维数给出。

用[有序切片](slice.md#分解和局部量)，只沿第九轴以 $a/N$ 和 $2a/N$ 为阈值切开所有相邻隙，允许不切。掩码按平方和一，梯度平方和开根至多 $P_N/R$。同一块内任意两本征值距离至多 $2a$。故慢颜色上的 Hessian 只在各块中心有作用，核范数至多 $K/R^2$，快颜色上逐根为标量，没有慢快交项。不切的标号也满足这个结论，此时整个 Hessian 为零。

在真分拆标号上对 $B_\delta$ 的快部分取快线均值时要注意如下细节。$B_\delta$ 中的颜色矩阵 $H$ 固定在该配置，在 $X_9$ 标架中虽为逐根标量，慢变量的其它分量未必对角。可以保持第九轴逐根分解，用最近的对易组的快线代替。该对易组的根基未必等于第九轴当前的标架；但快协方差的**颜色部分为斜矩阵**，其与任一实对称颜色矩阵的收缩在每个旋量分量上均为零。对称协方差部分则与 $T_{\rho\sigma\delta}$ 的斜对称性相消。因此，按照[线性消失引理](linear.md#线性消失引理)，在保持 $H$ 不动时可得
\[
  \|J^*(B_\delta)_{\rm fast}J\|\le
                 P_N R^{-2}\Delta_y/R^2 .
\]
更直接地，对每一对固定的快颜色、旋量指标取快海协方差的颜色对称、旋量反对称部分。它在对易组上消失，固定二阶导数在无量纲坐标有 $P_N$ 界，故可先应用引理，再与 $H$ 收缩。这里所有有序胞估计中的 $R/N^{3/2}$ 隙可以换为 $a/N$，因为证明只用到了 $R/g$ 是秩多项式，参考标量组的模仍为 $O(R)$。$X_9$ 本身不必是最长分量。

于是对任意形式域列 $v,w$，若 $w$ 支撑在给定壳中，
\[
 |\langle v,B_\delta w\rangle|
 \le C K R^{-2}\|v\|\|w\|+
       P_N R^{-5/2}
       (\|v\|+\|h_N^{1/2}v\|)(\|w\|+\|h_N^{1/2}w\|). \tag{7}
\]
为见此，给 $v$ 先乘稍宽壳截断。平方分割下各项的 $L^2$ 范数平方和开根不放大，超荷图代价至多额外 $P_N/R$ 倍原范数。慢颜色部分用核范数和 (5) 的单色证明。快部分的快正交补代价由[胞估计 (2)](cell.md#结论) 至多 $P_N R^{-1/2}$ 乘形式图范数，另乘 $P_N/R^2$。快线内用 $\|\Delta_y U\|\le P_N(B_w+\sqrt R\|w\|)$，见[线性误差 (4)](linear.md#用于选定线)。各界按标号求和用 Cauchy 不等式。这些导数及范数都不按标号个数放大。

### 低能测试

置 $X=\|h_N^{1/2}\Pi_1 C u\|$，$v=\Pi_1 C u$。由 (1)，
\[
 X^2=\operatorname{Re}\langle v,C h_N u\rangle
             +\operatorname{Re}\langle v,[h_N,C]u\rangle .
\]
第一项至多 $L^2 m d/R^2$。第二项分别用 (7) 配对 $(Q'_\delta v,u)$ 和 $(v,Q'_\delta u)$。由于 $v$ 与其超荷像均在 $\Pi_1$ 中，$\|v\|\le Lm/R$、$\|Q'_\delta v\|=X$。在 $u$ 侧用 $\|Q'_\delta u\|=b,\ \|h_N^{1/2} Q'_\delta u\|=d$，后者仍有相同支撑。得到
\[
 X^2\le L^2 m d/R^2+
       C K R^{-2}(X m+L m b/R)
       +P_N R^{-5/2}(X+L m/R)(m+b+d).
\]
末项中的 $L m/R$ 实际可以配上 $b+d$，因为只来自 $(v,Q'_\delta u)$。提取平方根时，这一区别至关重要。令 $b\le\sqrt{m d}$，则
\[
 (L m/R)(b+d)\le (L/R)\sqrt{m d}\,(m+\sqrt{m d}).
\]
用这个较精确的末项和 Young 不等式，得
$X\le C(L\sqrt{m d}/R+K m/R^2)+P_N R^{-5/2}(m+d)$。
最后 $\Pi_1$ 与 $Q'(v)$ 对易，这里 $Q'(v)$ 的 $v$ 指开头的单位旋量。另一项 $C Q'(v)u$ 由梯度界直接估计，得到 (6)。紧支撑域上的计算由核心逼近延拓。

## 实际的软谱隙开关

任给 $1\le j<N$，记 $k=\min(j,N-j)$，$0<\tau\le1$，$\tau^{-1}\le C N^C$。在给定壳尺度 $R$ 可以构造一个满足 (6) 的光滑开关，在 $\lambda_j-\lambda_{j+1}\le \tau R$ 时为零，在 $\lambda_j-\lambda_{j+1}\ge2\tau R$ 时为一。其代价可以取
\[
 L\le C\sqrt{k+1}/\tau,\qquad
 K\le C(k+1)^2(1+\log N)/\tau^2 . \tag{8}
\]
正弦、余弦式的平方开关也适用。

先把 $\lambda$ 除以 $R$。只需处理 $j=k$，另一端换号逆序。对 $0\le l\le k+1$ 置
\[
 f_l(\lambda)=\frac1t\log\sum_{|I|=l}
                   \exp\left(t\sum_{i\in I}\lambda_i\right),
 \qquad t=C_3(k+1)(1+\log N)/\tau .
\]
它与前 $l$ 个本征值之和相差至多 $l\log N/t$，梯度范数至多 $\sqrt l$，Hessian 是子集指示向量在相应概率下的协方差乘 $t$，故核范数至多 $lt$。限制在无迹空间不增大这些界。取 $2f_k-f_{k-1}-f_{k+1}$ 逼近所需谱隙，$C_3$ 足够大时误差至多 $\tau/32$。

为使相近的本征值在导数中获得**精确相等**的权重，取 $0<\eta\ll\tau/N^3$，可取固定逆多项式，定义
\[
 U(\lambda)=\arg\min_z\left(
         \tfrac12|z-\lambda|^2+
                   \eta\sum_{i<j}|z_i-z_j|\right).
\]
这是对称的不扩张映射，保持总和，各坐标改动至多 $N\eta$，由最优性条件即得。若两坐标在输出中不等，较大坐标的次梯度分量至少比较小者大 $2\eta$，故对应原本征值之差大于 $2\eta$。在固定排序和固定等值组的区域中，每组值等于原组平均减去常数，其导数是到组内常数子空间的正交投影。各区域为有限多面体，边界上连续。可将 $f_l$ 改为 $f_l\circ U$。它的一阶导数在每个开胞上为 $\nabla f_l(U(\lambda))$，因为该梯度本来就在投影的像中。此公式连续延至全空间，沿线段积分可见复合为 $C^1$。其二阶弱导数在几乎处处为原 Hessian 两侧加组投影，核范数界不变。再在无迹特征值空间以对称光滑核卷积，半径小于 $\eta/4$。保持原两阶界，当坐标差至多 $\eta$ 时两偏导数相等。所有逼近误差之和可使小于 $\tau/8$。取 $a$ 使 $4a/R\le\eta$。将所得软谱隙再复合宽度为固定倍数 $\tau$ 的光滑开关即可，由链式法则得 (8)。卷积不必在矩阵的全环境维数中执行。

(6) 与 (8) 使小 $k$ 标签的这部分导数代价只依赖于 $k,\tau$ 及对数因子。不过，完整平方分割还要选择空间轴和半径尺度，也要处理同一区域上其它开关的导数。若 $\tau$ 是按总秩选的很小幂，比值代价仍会变大。单用 (8) 尚不能删除[全图域递推](graph.md) 的逐层秩损失。
