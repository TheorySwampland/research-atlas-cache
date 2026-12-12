# 光向原函数排除最高静止自旋

后续[平面观测](observe.md)及[阵列改进](third.md)已在同一候选体系内覆盖三阶。以下保留原先较弱的充分条件和独立证明。

接[点型原函数](primitive.md)及[整线积分 (2)](ray.md)，全沿用其前提和记号。取 $j\ge2$，额外设 $V$ 是对称无迹张量，关于一个空间镜面对称或带统一的额外负号，真空期望为零。用 07 [无零质量扇区][massless]，取实际纯磁切线，不容许附加未由磁场生成的 Hilbert 空间。未独立复核这些输入。

## 降一阶

<!-- dag
id: mirror-helicity-lowering
claim: 在光向原函数的全部前提下，再设原场为中心化的对称无迹张量，容许空间反射下的统一赝符号。原张量必为低一秩局域同型张量的对称无迹导数，后者能带上界的阶数同步降低一。由此秩至少四的低阶张量均可降至秩三，无须标度齐性或共形假设。
use: [mirror-primitive-local, ../../20261211-ising-c4-07-radial-comparison/massless/energy.md#同时排除两个翻号扇区]
-->

候选证明。存在秩 $j-1$ 的局域 Hermitian 对称无迹张量 $Y$，与原场有相同的磁翻号、空间反射附加符号和 Poincaré 协变性质，满足
$$
         V=\operatorname{STF} \nabla Y,\qquad
         \|\Pi(L)Y(0)\Pi(L)\|\le C(1+L)^{j-1+\beta}.
                                                                     \tag{1}
$$
这里 $\operatorname{STF}$ 在全部指标上取对称无迹部分。若 $j\ge4$，可无条件使用[整线稿的图阶充分式](ray.md#一个足够的图阶)，迭代得到 $V=\operatorname{STF}\nabla^{j-3}Y_3$。三阶只在相应整线结论成立时能继续此法。未断言所有三阶场都来自磁导数。

## 静止谱

记 $V_n=V(n,\ldots,n)$，取未来零向量 $n,n'$，$b=p\cdot n$，$b'=p\cdot n'$。点型在真空侧的谱测度在有界能带上有定义，约定内积右线性，省略场点 $0$。除真空外，按 [07][massless] 可只看 $m^2=p^2>0,\ D=p^0$。有
$$
 \langle V_n\Omega,dP(p)V_{n'}\Omega\rangle
   =(bb')^j \sum_{s=0}^j
       T_s\!\left(1-\frac{m^2 n\cdot n'}{bb'}\right)
       \,d\nu_s(m)\,\frac{d^2\mathbf p}{D},\qquad \nu_s\ge0 ,
                                                                     \tag{2}
$$
其中 $T_s(\cos\theta)=\cos(s\theta)$。

具体地，在所有张量分量上取矩阵谱测度。在每个 $p$ 取将 $(m,0,0)$ 送到 $p$ 的平滑真正时向 Lorentz 变换 $L_p$。将 $(m,p)$ 上测度用独立的 Haar 均匀旋转 $R$ 提升至 $(m,L_pR)$，同时在两个张量指标组中都拉回至 $L_pR$ 静止架，即代入 $n=L_pR\tilde n$。协变性给出所得正矩阵测度对群变量的左不变性。对紧质量区间内的任意连续权重积分后由 Haar 唯一性，它是常矩阵乘 Haar 测度。于是分解为质量正矩阵测度乘群测度。旋转右移表明质量矩阵在静止旋转下不变，空间反射给出正负角频率权重相同。轨道测度是 $d^2\mathbf p/D$，只依质量的因子并入质量测度。静止架上 $L_p^{-1}n=(b/m)(1,\cos\theta,\sin\theta)$，次数 $j$ 的多项式只有 $|s|\le j$ 的 Fourier 模。旋转不变性使不同模正交，合并 $s$ 与 $-s$，吸收 $m^{-2j}$ 即得 (2)。赝符号在双线性式中抵消。

对角取 $n=n'$，积分 $2L<D<3L$，$0<m\le L$，只留 $b\asymp L$ 的固定角区。由带内点型上盖可得
$$
        \sum_s\nu_s((0,L])\lesssim
                    L^{-2j-1}(1+L)^{2j+2\beta},\qquad L\ge1 .
                                                                     \tag{3}
$$
特别是近零有限。结论不需要质量密度。

## 类空管内的接触项

因 $i b\, Z_n\Omega=V_n\Omega$，且 $Z_n$ 仍中心化，$Z_n$ 在左、$V_{n'}$ 在右的混合谱等于 (2) 乘 $i/b$。将 $T_s$ 按 $m^2 n\cdot n'/(bb')$ 的幂展开，除 $s=j$ 的最高次外，均是 $i$ 乘 $p$ 的实奇多项式，系数含 $m$。这些项在真空对易子中给出定质量 Pauli–Jordan 分布的常系数导数，支在因果锥内。这也直接由 Klein–Gordon 方程的初始数据支在原点和有限传播得到。唯一余项是
$$
       i(-1)^j 2^{j-1} (n\cdot n')^j\, \frac{m^{2j}}{b}
                       \,d\nu_j(m)\frac{d^2\mathbf p}{D} .
                                                                     \tag{4}
$$
因 $m^2/b\le C_n D$ 和 (3)，逐项分解并配 Schwartz 测试后在质量两端均可积分。

取 $n=\partial_v$，$n'$ 不平行。对固定 $m>0$，(4) 中的有理因子给出如下对易子分布，省略非零常数和 $m^{2j}$，
$$
        C_m(x)=i\int \frac{e^{ipx}+e^{-ipx}}{b}\,
                              \frac{d^2\mathbf p}{D} .
$$
其 $\partial_v$ 导数是因果分布，故在类空管 $|u|,|v|<|y|/3$ 内，$C_m$ 与 $v$ 无关。可在 $t=(u+v)/\sqrt2=0$ 读取它。此限制亦可直接由空间 Fourier 公式作出，因为定质量下对空间测试是时间光滑函数。记 $x_\parallel$ 沿光线的空间投影方向，横动量为 $k$。在第二项换 $\mathbf p\mapsto-\mathbf p$ 后，
$$
        \frac1{b(\mathbf p)}+\frac1{b(-\mathbf p)}
                       =\frac{2\sqrt2\,D}{m^2+k^2} .
$$
故等时值是 $i c\,\delta(x_\parallel)e^{-m|y|}/m$，$c>0$，在上述管内即 $i c'\delta(u)e^{-m|y|}/m$，$c'>0$。只在求完定质量分布后再积分，管内紧支使大质量端还多指数衰减。于是混合对易子在此管内是非零常数乘
$$
          \delta(u)\int_0^\infty m^{2j-1}e^{-m|y|}\,d\nu_j(m).
                                                                     \tag{5}
$$
[原函数的真菱形从属](primitive.md#从磁场分布到局域闭算子)保证它为零，正性迫使 $\nu_j=0$。

## 从真空多项式到算子多项式

对任意实的有限线性关系 $\sum_\lambda c_\lambda n_\lambda^{\otimes(j-1)}=0$，由 (2) 两侧各除一个对应的 $b$ 可见
$$
                  \sum_\lambda c_\lambda Z_{n_\lambda}(f)\Omega=0 .
$$
实际在每个静止架中只余 $b^{j-1}e^{is\theta}$，$|s|\le j-1$，是 $n$ 的 $j-1$ 次齐次多项式在零锥上的限制。故上述关系使真空范数的每个正谱项都消失。对实光滑紧支 $f$，和式在公共光滑域上的闭包仍从属于任一稍大真菱形，可按[原函数稿](primitive.md#从磁场分布到局域闭算子)对和式直接操作。真空分离，故闭算子为零，例如对极分解作有界截断即可。

未来零幂张成对称无迹张量空间。确实齐次多项式若在未来零锥上为零，由齐性在两支上皆零，按时间变量除以 $n^2$ 后的一次余式必恒零。于是可取有限个零向量为基作线性插值，在算子点型意义有唯一 $Y$ 满足 $Y(n,\ldots,n)=Z_n$。它继承全部协变性、闭图局域性和[降一阶上盖](primitive.md#陈述)，又因 $\partial_n Z_n=V_n$ 即得 (1)。连续取无迹对称导数时中间的迹项在最终投影中全消失。

[massless]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md#同时排除两个翻号扇区
