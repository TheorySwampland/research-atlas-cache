# 共同强实现的互谱与逐动量缺口

ising-c4-04，Lacia。采用[单行随机微分](row.md)、[单行判据](atom.md)的前提，另用[逆后验谱 (1)、(6)–(7)](../fisher/precision.md)。本页的上盖只对[共同强实现](realize.md)两层使用同一份驱动时证明，允许任意耦合时有不同的[正体积频带上盖](coherence.md)。

令 $I$ 为体积一立方，$Z=X,Y$ 是两枚方差一实际切线，驱动先取同一份 $B$。记 $k_Z$ 为二点谱，$p\ne0$ 时严格正。用 [单行稿](row.md)记号
$$
     A^Z_u(z,p)=e^{-ip\cdot z}S^Z_u(z,p),\qquad
     H_Z(p)(u,z)=\sqrt{v_Z(u)/k_Z(p)}\,A^Z_u(z,p).
$$
把 $H_Z(p)$ 看作 $\mathcal H=L^2(du\,d\Pr\,dz|_I;\mathbb C)$ 中的向量，$du$ 取整个实轴。下文 $\langle \cdot,\cdot\rangle$ 在第一槽取共轭。

## 两侧结果

对任一 $0<d<D<\infty$，若 $X,Y$ 不同律，则在 $d\le |p|\le D$ 的几乎所有位置，
$$
        \boxed{\qquad
            |r_{X,Y}(p)|\le1-\epsilon,\qquad
  r_{X,Y}(p)=\langle H_X(p),H_Y(p)\rangle .\qquad}                   \tag{1}
$$
$r$ 是按两个真实谱几何平均归一化的互谱。$\epsilon>0$ 在一对不交的紧切线族上一致。若两层的驱动噪声改取相关系数 $\rho$，$0<|\rho|\le\rho_0$，则对几乎处处的全部非零动量有
$$
        \boxed{\quad c|\rho|\le \operatorname{sgn}(\rho) r^\rho_{X,Y}(p)
                                              \le|\rho| .\quad}     \tag{2}
$$
$c,\rho_0>0$ 对全部切线和频率一致。尤其在这一较弱耦合下，从第一层全空间线性磁子空间正交投到第二层线性磁子空间已是有界可逆映射。只说明二次几何，不保证保分布。

## 逐动量的鞅系数

记 $B_{Z,t}$ 为平均后验协方差卷积核。对几乎处处 $p\ne0$，
$$
                       \|H_Z(p)\|_{\mathcal H}^2=1 .              \tag{3}
$$
确实，由[逆后验谱 (6)](../fisher/precision.md)中 $\widehat B$ 对精度的微分，$H_Z$ 的时间平方积分恰好是 $k_Z(p)^{-1}$ 乘 $\widehat B_{Z,t}(p)$ 从 $t=0$ 到无穷的减少量。无穷端趋零，零端在几乎处处频率趋于 $k_Z(p)$。也可直接用[单行稿 (2)](row.md)的均值鞅等距。初时为零，末时是原场，因为 $X,Y$ 是各自全份驱动的函数。

将同一等距极化到两份场的紧支测试，得 (1) 的互谱表达。为说明 Fourier 变换的依据，先将 $u$ 限在有限区间。每个时刻的交叉核为
$$
       E\int C_u^X(x,z) C_u^Y(z,y)\,dz .
$$
两份核同时平移不变指分布不变，这由[强实现](realize.md)的等变性及过去过滤的等变性保证。改用 $x-z,y-z$ 作相对变量，在 $z\in I$ 上平均得到相对变量的有穷测度，因两份 $J$ 均有二次界。将此测度按位移 $y-x$ 推前，恰给上式的卷积核。其 Fourier 乘子为 $E\int_I \overline{A^X_u(z,p)} A^Y_u(z,p)dz$。乘上 $\sqrt{v_Xv_Y}$ 并积时间，(3) 与 Cauchy 允许送到两端。欧氏同时反演使互谱为实数。用不同噪声时对应的随机行要改取那份联合律，还多一个交叉括号系数 $\rho$。

## 不能在一枚固定频率上逼近全相关

反设 (1) 的一致缺口失败。取分属于两组不交紧切线族的 $X_j,Y_j$ 及紧环带上的 $p_j$，使 (3) 成立且对某些 $|d_j|=1$，
$$
                 \| H_{X_j}(p_j)-d_jH_{Y_j}(p_j)\|_{\mathcal H}
                                  \longrightarrow0 .
$$
取子列使两律分别趋于 $X,Y$，$p_j\to p\ne0$，$d_j\to d$。由于二点谱比较，两个 $k_{X_j}(p_j),k_{Y_j}(p_j)$ 均在一固定正紧区间中，可分别取极限 $a,b>0$。这里不必将它们识别成 $k_X(p),k_Y(p)$。

在每个有界时间段，将收敛式对紧支空间测试配对，可得
$$
       \sqrt{v_X(u)/a}\, S^X_u(z,p)
            = d\sqrt{v_Y(u)/b}\, S^Y_u(z,p)
                      \quad\text{于几乎处处的 }(u,\omega,z\in I).    \tag{4}
$$
具体地，同一份白噪声下的[强实现连续性](realize.md)使每一固定时间以前的条件一、二阶窗矩按二次范数收敛。$v_{X_j}\to v_X$ 来自定义及窗矩收敛，且在有限区间一致有界。将 $e_{p_j}$ 截在固定大立方后由普通窗逼近即可应用，截断误差由[单行稿 (3)](row.md)的 $J_m$ 上盖，常数在紧时间段和切线中一致。对可数稠密测试及时间积分即可识别 (4)。

取 (4) 成立的一个时刻。此时
$$
       E\int_I e^{-ip\cdot z}S^X_u(z,p)\,dz
                             =\widehat B_{X,t_X(u)}(p)>0
$$
由[逆后验谱的严格正性](../fisher/precision.md#每个有限动量的严格方差)。所以 (4) 给[单行判据 (2)](atom.md)所需的正概率，推出两律相同，矛盾。这一步把频率聚点压到单点，未用相应频率集合的正体积。

## 小相关时的统一正下界

对两层驱动使用相关系数 $\rho$ 时，令 $r_1^{\rm lin}$ 为只保留一次 Wiener 混沌的归一磁配对核。由[配时稿 (10)](clock.md)或均值鞅随机积分的一次投影，
$$
 \begin{split}
 r_1^{\rm lin}(p)&=\int_{\mathbb R}
     \frac{\sqrt{v_X(u)v_Y(u)}
         \widehat B_{X,t_X(u)}(p)\widehat B_{Y,t_Y(u)}(p)}
          {\sqrt{k_X(p)k_Y(p)}}\,du,\\
       |r^\rho_{X,Y}(p)-\rho r_1^{\rm lin}(p)|&\le |\rho|^3,
          \qquad |r^\rho_{X,Y}(p)|\le|\rho| .                       \tag{5}
 \end{split}
$$
确实，联合磁读数仅含奇阶 Wiener 混沌，因翻转驱动恰使强实现样本翻号。扣去一次混沌后由高斯噪声的正交次数得到任意两个读数的交叉二次界，再按同时平移不变性化成乘子上盖。第一行中两个后验行已分别平均。

只须下盖 $r_1^{\rm lin}$。令 $l=e^{-u}$，$b_Z(l)$ 用[强实现](realize.md)的单位，有 $t_Z(u)\asymp v_Z(u)\asymp b_Z(l)^{-2}$。在 $l\in[|p|^{-1},2|p|^{-1}]$ 的整段上，$b_Z(l)^2\asymp k_Z(p)$。由[逆后验谱 (7)](../fisher/precision.md)，
$$
      \widehat B_{Z,t_Z(u)}(p)=
          b_Z(l)^2\,\widehat B_{Z^l,b_Z(l)^2t_Z(u)}(l p)
                                \ge c b_Z(l)^2 ,
$$
因为右边的精度在正紧区间、频率有界。故长度 $\log 2$ 的上述时段对第一行的贡献至少为固定正常数，其余时段非负。取 $\rho_0$ 充分小，由 (5) 得 (2)。

以上是共同强实现下的双侧谱结果。尚缺使 (1) 的上确界趋于一的原格输入。
