# 规范不变截断的二阶图估计

取题面的原物理空间，$Q_\alpha$ 为实单位超荷，$h=Q_\alpha^2$。本节证明任一光滑实规范不变标量 $\phi$ 的截断可以同时保留低能量的一阶和二阶图界。特别地，角区、不同块的谱隙以及径向函数可以用相同的估计，不要求 $\phi$ 为膨胀的生成函数。以下 $P_N=C N^C$ 表示可增大的绝对多项式。

## 结论

假设 $|\phi|\le1$，$1\le j\le3$ 时 $\|\nabla^j\phi\|_\infty\le P_N R^{-j}$，$R>0$。对物理域向量，有
\[
 \boxed{\quad
 \begin{aligned}
 \|h^{1/2}[Q_\alpha,\phi]u\|
    +\|[h,\phi]u\|
      &\le P_N\big(R^{-1}\|h^{1/2}u\|+R^{-2}\|u\|\big),\\
 \|h(\phi u)\|&\le\|hu\|+
       P_N\big(R^{-1}\|h^{1/2}u\|+R^{-2}\|u\|\big) .
 \end{aligned}
 \quad} \tag{1}
\]
第一行在形式域上理解，第二行在算符域上理解。若输出为有限维实欧氏空间，取导数张量的平方和范数，则第一行同样控制输出的全部平方和开根，常数不依赖输出维数。导数界的绝对次数可以预先选定，结论的多项式允许依赖该次数。若导数按每个坐标分别给界，至多多付 $N$ 的固定次幂。

## 有限维线性代数

记 $S=\mathbb R^{16}$，实矩阵空间 $\mathcal L=\operatorname{span}\{\gamma^i,\gamma^{ij}:i<j\}$，带 Euclidean 内积。关键事实是
\[
 (S\otimes\mathcal L)\cap\{T:T_{\alpha\beta\delta}
                =\pm T_{\beta\alpha\delta}\}=\{0\}. \tag{2}
\]
两种符号各自成立。这里将 $\mathcal L$ 的两个指标依次置于第二、第三位。因此，将第一、第二指标上任一指定对称性的三阶张量投影到 $S\otimes\mathcal L$ 都是满射。确实，其伴随为在前两个指标上作相应对称化，核由另一种对称性给出。

下面直接证明 (2)。写
\[
 T_{\alpha\beta\delta}=\sum_i(Y_i)_\alpha\gamma^i_{\beta\delta}
       +\sum_{i<j}(Z_{ij})_\alpha\gamma^{ij}_{\beta\delta},
 \quad Z_{ji}=-Z_{ij},\quad
 A=\sum_i\gamma^iY_i,\quad B=\sum_{i<j}\gamma^{ij} Z_{ij},
 \quad V_i=\sum_j\gamma^j Z_{ij}.
\]
范数 $\|Z\|^2$ 只计 $i<j$。则 $\|T\|^2=16(\|Y\|^2+\|Z\|^2)$，而
\[
 \begin{aligned}
 \langle T,T^{(12)}\rangle
 ={}&2\|Y\|^2-|A|^2+4\|Z\|^2+|B|^2-2\|V\|^2\\
   &+2\langle A,B\rangle-4\langle Y,V\rangle . \tag{3}
 \end{aligned}
\]
为核对，两个单指标相乘用 $\gamma^j\gamma^i=2\delta_{ij}-\gamma^i\gamma^j$。两个二指标相乘，在 $|B|^2$ 的符号上只改变恰有一个公共指标的项。这些项之和为 $\|V\|^2-2\|Z\|^2$。混合项用
$\gamma^{jk}\gamma^i=\gamma^i\gamma^{jk}-2\delta_{ij}\gamma^k+2\delta_{ik}\gamma^j$。

作正交分解
\[
 Y_i=\gamma^i A/9+Y'_i,\qquad
 Z_{ij}=-\gamma^{ij}B/36+Z'_{ij},\qquad
 V_i=2\gamma^i B/9+V'_i .
\]
有 $\sum_i\gamma^iY'_i=\sum_i\gamma^iV'_i=0$。写 $\mathcal C Z=V$，则 $(\mathcal C^*V)_{ij}=\gamma^j V_i-\gamma^i V_j$，
$(\mathcal C\mathcal C^*V)_i=7V_i+\gamma^i\sum_j\gamma^j V_j$，因此 $\|V'\|^2\le7\|Z'\|^2$。

对 $\|T\|^2-\langle T,T^{(12)}\rangle$，$A,B$ 部分为
\[
 \tfrac19(23|A|^2+2|B|^2-10\langle A,B\rangle),
\]
余部为 $14\|Y'\|^2+12\|Z'\|^2+2\|V'\|^2+4\langle Y',V'\rangle$。两者合计正定。改用加号时 $A,B$ 部分为
$|A|^2+\tfrac23|B|^2+\tfrac{10}9\langle A,B\rangle$，
余部为 $18\|Y'\|^2+20\|Z'\|^2-2\|V'\|^2-4\langle Y',V'\rangle$。代入 $\|V'\|\le\sqrt7\|Z'\|$ 后仍正定。由此得 (2)。

## 任意颜色收缩

考虑紧支撑核上的一阶表达式
\[
 T=\sum_{a,b,\rho}\theta_\rho^a
 \left(\sum_i Y_{i,\rho}^{ab}(x)p_i^b+
          \sum_{i<j} Z_{ij,\rho}^{ab}(x)[x_i,x_j]^b_{\mathfrak k}\right),
 \tag{4}
\]
其系数光滑并对两颜色指标协变。允许复系数。记全体系数为 $K$。有
\[
 |\langle v,T u\rangle|\le P_N\left[
 \|K\|_\infty\big(\|h^{1/2}v\|\|u\|+\|v\|\|h^{1/2}u\|\big)
             +\|\nabla K\|_\infty\|u\|\|v\|\right]. \tag{5}
\]
事实上存在规范不变的二费米乘子
\[
 B_\delta=\tfrac12\sum_{a,b,\rho,\sigma}
       C^{ab}_{\rho\sigma\delta}\theta_\rho^a\theta_\sigma^b,\qquad
       C^{ab}_{\rho\sigma\delta}=-C^{ba}_{\sigma\rho\delta},
\]
使得 $\sum_\delta[B_\delta,Q_\delta]=T$ 加一个乘法余项。按 CAR，未对系数微分的部分正是
\[
 \sum_{a,b,\rho,\sigma,\delta}\theta_\rho^a C^{ab}_{\rho\sigma\delta}
 \left(\sum_i\gamma^i_{\sigma\delta} p_i^b
       -\sum_{i<j}\gamma^{ij}_{\sigma\delta}[x_i,x_j]^b_{\mathfrak k}\right).
\]
将 $K$ 按两个颜色对称和反对称分开，分别用 (2) 的反对称及对称原像，计入 $Z$ 的负号和伽马基的迹范数归一。右逆固定为自旋指标上的线性映射，因此保留颜色协变，与空间导数可交换。$\|B_\delta\|_\infty\le P_N\|K\|_\infty$，余项是一次系数导数乘三个费米子，其范数至多 $P_N\|\nabla K\|_\infty$。于是由物理超荷图范数即得 (5)。若 $T$ 有额外的输出指标，右逆对这些指标取恒等，按输出列范数使用 Cauchy 不等式即可得到同一结论。

## 梯度插入与规范性

令 $C_\alpha=i[Q_\alpha,\phi]=C_\alpha(\nabla\phi)$，$C_\alpha^2=|\nabla\phi|^2/2$。在核心上
\[
 [h,C_\alpha]= T + T_0,\qquad
 |K|\le P_N|\nabla^2\phi|,\qquad
 |\nabla K|+\|T_0\|\le P_N|\nabla^3\phi|
 \tag{6}
\]
其中 $T$ 为 (4)。动能换序直接给二阶导数乘动量和三阶导数，四次标量势对易。Yukawa 项与单个费米子的交换子对颜色为 $\operatorname{ad}(x_j)$ 作用于 $\nabla_i\phi$，乘固定旋量矩阵。由于梯度随规范变换协变，对常颜色 $w$ 的一参数作用求导，并在每个点取 $w=x_j$，得
\[
 [x_j,\nabla_i\phi]_{\mathfrak k}
       =\sum_l(\nabla_l\nabla_i\phi)[[x_j,x_l]_{\mathfrak k}] .
\]
右边的双层括号是 Hessian 块作用在颜色向量上。这里没有对 $w=x_j$ 的选择再求导。故所有项均由 (6) 覆盖。

对欧氏值输出按分量相加，令 $X=\|h^{1/2}(C_\alpha u)\|$、$b=\|h^{1/2}u\|,\ m=\|u\|$。由
\[
 X^2 = \operatorname{Re}\langle Q_\alpha(\tfrac12|\nabla\phi|^2u),Q_\alpha u\rangle
       +\operatorname{Re}\langle C_\alpha u,[h,C_\alpha]u\rangle
\]
及 (5)、(6)，得到
\[
 X^2\le P_N\left(R^{-2} b^2+R^{-3}mb+R^{-2}Xm+R^{-4}m^2\right).
\]
吸收即得 (1) 第一行的第一项。再由
$[h,\phi]=-i\{Q_\alpha,C_\alpha\}$ 得其余项。物理核心按形式或算符图范数逼近，所有新项按相应的差估计收敛。若导数仅在某壳非零，可在 (1) 第一行右侧把 $u$ 先乘支撑在稍大壳层的光滑截断，因为左边的微分表达式只取该处的值。

### 直接推论

在 $\phi$ 为 $G_{ii}/(2R^2)$ 的局部截断时得到
\[
 \|D_i u\|\le P_N(R\|h^{1/2}u\|+\|u\|),\qquad
 \operatorname{supp}u\subset\{r\le R\}.
\]
这里 $D_i$ 是[剪切生成元](shear.md#单方向估计)。同理对任意实对称空间矩阵的线性剪切都有此界。关键改进在于零阶项不再随 $R$ 增长。对一般 $\phi$，同一图界还适用于多个颜色和空间指标耦合的光滑截断。
