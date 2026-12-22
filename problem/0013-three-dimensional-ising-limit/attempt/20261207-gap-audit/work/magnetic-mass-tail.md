# 原磁四阶若保留正缺口，质量谱须延伸到多高

取零场三维最近邻临界 Ising 无限自由态，用固定非零非负光滑磁窗的实际方差归一。写任一场子极限的二点位移测度为
\[
 b\,\delta_0+C(x)\,dx,\qquad
 4\pi r C(re_1)=Q(r)=\int_{[0,\infty)}e^{-mr}\rho(dm),\quad r>0.
\]
这里 \(m\) 是物理质量，动量传播子的分母为 \(|k|^2+m^2\)，\(\int(1+m^2)^{-1}\rho(dm)<\infty\)。接触系数 \(b\ge0\) 任意。

**结论。** 若这枚磁场子极限非高斯，则
\[
                  \int e^{a m}\rho(dm)=\infty
                     \qquad\hbox{对每个 }a>0.                         \tag{1}
\]
特别地，非接触的质量谱支撑无界。单就 (1) 而言，总质量仍可有限。等价地说，若径向函数 \(rC(re_1)\) 能实解析地延到 \(r=0\)，整场即为高斯。确实其各阶导数从右趋近零点时给交替带号的质量矩；解析性与正测度的单调收敛给某个正指数矩有限。在原模型上，若某些宽度的归一负四阶 \(d_R\ge d_0>0\)，在预先指定的任一正半径薄壳中测一组有限个**原二点和**，即可在同一批宽度见证下述任意给定阶数以后的增长。所需阶数依赖 \(d_0\)，没有给出其显式价格。

## 从 Wightman 二点回到原磁场

用[任意原切线的全场 Euclidean 不变性、反射正性、聚类和质量表示](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/input/foundation.md)及其中的[旋转结论复核](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md)。重构所需的阶数增长可直接由原 Ising 矩核核对。奇矩为零，\(n\) 为偶数时，\(S_n\) 是正测度，上盖为二点测度的所有 Wick 配对之和，包含对角接触项。令 \(w(x)=(1+|x|)^{-k}\)，固定足够大的 \(k\)，\(M=\iint w(x)w(y)S_2(dx,dy)<\infty\)。这来自二点的局部可积性及远处 \(O(1/|x-y|)\) 的上盖，也可直接用正 tempered 测度。故
\[
 |S_n(f)|\le(n-1)!!\,M^{n/2}
       \sup_{\mathbf x}|f(\mathbf x)|\prod_i(1+|x_i|)^k .
\]
右边的 Schwartz 半范数只需 \(kn\) 阶多项式权，转成坐标单项式半范数至多再付阶乘的固定幂。这给 Osterwalder–Schrader II 的 \(E0'\) 线性增长条件。用 \(E1\)–\(E4\) 及矩的置换对称性重构带聚类真空的局域标量 Wightman 场；严格排序的欧氏时间处其 Schwinger 矩就是原矩。接触部分不进入重构的两点谱。[OS II，§IV.1 的 \(E'\to R'\) 定理](https://doi.org/10.1007/BF01608978)

在 \(2+1\) 维，重构的零均值场有正频谱
\[
  \widehat W_2(dp)=c\int\rho(dm)\,
        \frac{d^2\mathbf p}{2E_m(\mathbf p)}\,
        \delta_{E_m(\mathbf p)}(dp^0),\qquad
        E_m(\mathbf p)=\sqrt{|\mathbf p|^2+m^2}.
\]
这是正欧氏时间上每枚 Yukawa 核的 Fourier–Laplace 表示，\(c>0\) 只随 Fourier 约定变化。若某个 \(a>0\) 使 \(\int e^{am}d\rho<\infty\)，则 \(e^{a\sqrt{p^2}}\widehat W_2\) 是正 tempered 测度，\(p^2=(p^0)^2-|\mathbf p|^2\)。确实每张质量壳上的 \((1+p^0)^{-N}\) 积分在 \(N>1\) 时等于 \(\pi(1+m)^{1-N}/(N-1)\)，包括 \(m=0\)。Baumann 定理 1 （i）遂给广义自由的全部 Wightman 矩。该定理的指数中常数倍可吸收进 \(a>0\)；适用维数是时空维数 \(d\ge3\)，无需质量隙。原证明处理光锥支撑时使用额外的横向空间坐标，在 \(2+1\) 维已有此坐标。[Baumann，*On the two-point functions of interacting Wightman fields*，JMP 27 (1986), 828–831](https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Mathematical%20Physics/PDF/V27/JMP1986V27N03.pdf#page=168) · [Fernández–Fröhlich–Sokal，命题 15.14 对维数与谱权的明确表述](https://webspace.science.uu.nl/~ferna107/papers/root.pdf#page=408)

所以原负四阶在严格排序的欧氏时间处为零。置换后这些区域的并在四点配置空间中具有全 Lebesgue 测度。[原格四阶的绝对连续性](even-magnetic-port.md)排除了复原原场时额外的四阶接触质量；原参考窗的四阶为零，Lee–Yang 混合矩判据即给整场为高斯。这一步允许 \(b>0\)，也覆盖纯接触 \(\rho=0\)。所得高斯律由 \(b\,\delta_0+C\,dx\) 决定，因而可实现为独立的白噪声与非接触广义自由场之和。原仓已有[单质量 Yukawa、白噪声及 Coulomb 的判定](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md)，(1) 同时覆盖质量连续分布的指数尾情形。

## 在固定正半径薄壳检验高阶增长

取固定 \(0\le\psi\in C_c^\infty((0,\infty))\)，非零，\(s_0=\inf\operatorname{supp}\psi>0\)。记 \(V_R\) 为原格参考窗未除体积的方差。对每个整数 \(j\ge0\)，只用原零场二点 \(g(x)\) 定义
\[
        D_{j,R}=\frac{R^3}{V_R}\sum_{x\ne0}
                 g(x)\frac{\psi^{(j)}(|x|_2/R)}{|x|_2/R}.
\]
测试可以有号，每个 \(j\) 用同一薄壳。沿上述场极限列，原位移二点测度的弱收敛给
\[
 D_j=\lim_R D_{j,R}
   =\int m^j\widehat\psi_L(m)\rho(dm),\qquad
       \widehat\psi_L(m)=\int e^{-mr}\psi(r)\,dr .
\]
这是在 \(Q(r)\) 上作径向积分，分部积分 \(j\) 次；\(r=0\) 与壳支撑分离。位移测度的归一可直接从原窗配对求和得到：以 \(R^{-3}\sum_y f(y/R)h((x+y)/R)\) 的 Riemann 和逼近连续窗卷积，固定紧集内的误差用盒行和一致控制；等价地可在两点测试上另乘一枚积分一的平滑质心窗并取格和。

非高斯子极限对每枚这样的 \(\psi\) 满足
\[
                 \limsup_{j\to\infty}
                 (D_j/j!)^{1/j}=\frac1{s_0}.                           \tag{2}
\]
由非负项和 Tonelli，\(\sum D_j t^j/j!=\int e^{tm}\widehat\psi_L(m)\rho(dm)\)，\(t\ge0\)。若 \(t<s_0\)，指数衰减及 \(\int(1+m^2)^{-1}\rho(dm)<\infty\) 给有限值。若 \(t>s_0\)，取 \(0<\epsilon<t-s_0\)，有 \(\widehat\psi_L(m)\ge c_{\psi,\epsilon}e^{-(s_0+\epsilon)m}\)。由 (1) 右侧为无穷。幂级数半径恰为 \(s_0\)，从而得到 (2)。对一条仅知道 \(d_R\ge d_0\) 的列，仍有逐宽的有限阶检验：对每个 \(0<\lambda<1/s_0\) 和正整数 \(J\)，有有限 \(K=K(d_0,\psi,\lambda,J,f)\)，使每个充分大的这类原宽至少有一枚 \(J\le j\le K\) 满足 \(D_{j,R}>j!\lambda^j\)。若失败，逐渐增加 \(K\) 抽反例宽，取场矩收敛子列后其四阶至少 \(d_0\)，却在所有 \(j\ge J\) 上违反 (2)。此检验先固定有限的阶数范围，再取原格宽，并未在增长阶数上预设格点矩收敛率。

也有全用正权二点和的判据。固定 \(h>0\)，上式把 \(\psi(r)\) 换成 \(\psi(r-jh)\) 并去掉导数，所得原宽和记为 \(M_{j,R}\)。极限 \(M_j=\int e^{-jhm}\widehat\psi_L(m)\rho(dm)\)。对每个 \(n\ge1\)，非高斯极限有
\[
                     \det[M_{i+j}]_{0\le i,j<n}>0 .                     \tag{3}
\]
以 \(z=e^{-hm}\) 作变量，此矩阵是 \(1,z,\ldots,z^{n-1}\) 的 Gram 矩阵。(1) 及正质量谱的局部有限性给无界支撑，任何非零多项式都无法在其全部推前支撑上消失。给定 \(n,\psi,h,d_0\)，同一紧性反证给 (3) 在所有充分大的 \(d_R\ge d_0\) 原宽上的统一正下盖。反之，若某条原宽列上有一个固定阶数的该行列式趋零，则同列 \(d_R\to0\)。无界支撑或 (2)、(3) 可以出现在广义自由场上；原题仍须给一条实际四阶正常数子列。

在剩余分支 \(p_*=3/2\)，(1) 还把[两张平面的实际磁预测估计](recurrent-plane-spectrum.md)送到每个有给定缺口的原宽。固定 \(N,a>0\)（\(N\) 为整数），取该文的 \(N\) 个不同深度体窗，对本面取原条件期望并扣除所有单站的最佳线性预测。按原方差归一，这组非线性面观测与其平移至相距 \(\lfloor aR\rfloor\) 的第二面的互相关矩阵，在所有充分大的 \(d_R\ge d_0\) 宽度均有统一的正最小特征值。实际上该文二次型的证明只须极限的非接触谱支撑无界：对每个非零系数组，在 \(\sqrt{|k|^2+m^2}\) 的无界支撑上，正深度窗的 Laplace 变换乘一个非零指数多项式不可能恒为常数。相距严格正的两面消去接触项，允许本面的线性预测系数任取常数已给下界。若所称一致性失败，从反例宽抽一条场矩收敛子列，(1) 及该正定性即矛盾。比较时分母 \(R^3F(R^{-2})\) 与基准窗实际方差一致可比。

在[先前的端点混合尺度判据](white-width-gap.md)中，两种端点协方差都选定相应的整场高斯律。特别是在其 (6) 的第二组高磁化率宽度上，可把谱邻域缩小到使所有选中宽度的整场同时趋于无质量高斯自由场；按该区间总宽计，下比例仍至少 \(1/2\)。这是将原仓 Coulomb 刚性接回本单元的端点比例，未对实际模型预设端点混合发生。
