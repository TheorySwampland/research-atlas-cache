# 抽象三点实现与逐质量等式的二阶域冲突

**结论。** [全剖面取等的例子](exact.md)不满足[全输出范数式 (2)](../norm.md)的逐质量版本。这一冲突不依赖总范数的数值。下面允许调节两点块，使不加质量权的总范数等式精确成立。即使这样，逐质量版本仍然不成立。此页只排除一类抽象模型。

## 可调的两点块

在[原例](exact.md)中保持主三点块不变。设 $l=4$ 或 $5$。在两点剩余矩阵 $B(\theta)$ 的 $vv,ww$ 两个对角元各减 $l-4$，正性仍成立。最后两个缩放块的标签常数换成 $\sqrt{l+1}$，$a=\sin\zeta$ 的概率、$\theta$ 的概率分别换成
$$
        (l-1)a^{l-2}da,\qquad
            \left(1-\frac{3\cos(4\theta)}{l^2-1}\right)\frac{2d\theta}{\pi}.
$$
角能量仍为该新概率下的 $\partial_\zeta$ 导数平方。缩放后 $|r|^k$ 矩除以 $\beta$ 的同一矩，得
$$
          \frac{l-1}{l-1+k}\left(1+\frac{k(2-k)}{l^2-1}\right)
                       =\frac{l+1-k}{l+1}.
$$
故补回的系数正是 $l+2u$，总矩阵不变。所有[核验](identity.md)及[全剖面速度 (1)](exact.md)保持成立。$\mathsf M$ 的零空间为零，由其闭型的 $\lambda$ 导数项即见。

[三点检验](../norm-test.md)中的小长度估计对这两个 $l$ 都适用。具体在缩放块，$\Lambda=\lambda\sin\zeta$，角测度在 $\zeta\downarrow0$ 时与 $\zeta^{l-2}d\zeta$ 可比。因 $l>3$，对 $\zeta$ 的加权 Hardy 估计有
$$
       \|f/\sin\zeta\|^2\le C_l\big(\|f\|^2+\|\partial_\zeta f\|^2\big).
$$
可将 $f$ 截到小角区间，在下端先从 $\epsilon$ 起积，以 $(\zeta^{l-3})'=(l-3)\zeta^{l-4}$ 分部积分，丢掉下端的负项再用 Cauchy。补集用 $\sin\zeta$ 的下界。在 $\lambda\le\delta$ 先用 $\lambda$ 方向的向量值 $H^1$ 上确界，在 $\lambda>\delta$ 用 $\mathbf1_{\Lambda\le\delta}\le\delta^2/(\lambda^2\sin^2\zeta)$ 和上述估计。由[质量闭型 (2)](continuous.md)得
$$
       \|\mathbf1_{\Lambda\le\delta} f\|^2
               \le C_l\delta(\|f\|^2+\|\mathsf M f\|^2),\quad 0<\delta<1 .
$$
其余块 $\Lambda=\lambda$，直接用同一 $H^1$ 上确界。

## 总范数可调到一致

沿用[范数稿](../norm.md)的 $Y,N,V,B$，这里 $D=C+1$，$K$ 表每个标量剖面的方差。按[反例 (4)](example.md)的变换，
$$
 \begin{aligned}
      Z&=\sqrt{\pi/2}\ d/\lambda,\\
      Z_1&=\sqrt{\pi/2}\,e^{-\lambda}
                     \big((\lambda^{-1}+1)d+v+i w\big),\\
      Y&=\lambda^2 K Z_1,\qquad N=(I-\mu(1))Z .
 \end{aligned}                                                       \tag{1}
$$
最后的 $\mu(1)$ 是频率一的特征函数。对每个 $l$，主三点块中按 $d^2$ 平均的标架仍均匀，所以 $B=\pi/2,\ \|N\|^2/B=7/8$。后一比值也可直接由[范数 (4)](../norm.md)检查。对 $X$ 的绝对一阶矩是 $2/\pi$，两次条件独立采样的绝对差矩为
$$
      6\mathbb E |n_1 n_2(n\times f)_3|
            =6\cdot\frac2\pi\,\mathbb E |n_1 n_2|\sqrt{1-n_3^2}
            =\frac9{4\pi}.
$$
最后一步在固定 $n_3$ 的圆上先积 $n_1,n_2$，再用 $n_3$ 在 $[-1,1]$ 均匀。

按 $K=a^2$ 的两块，$\|Kv\|^2=C-4(l+1)/(l+3)$，$\|Kw\|^2=D-4(l+1)/(l+3)$，其余块 $K=1$。于是
$$
 \frac{\|Y\|^2}{B}=\frac32 D+1-\frac{6(l+1)}{l+3},
 \quad \frac{\|V\|^2}{B}=\frac{3D}8,\quad
               \frac{\Re\langle V,N\rangle}{B}=\frac78 .
$$
第三式见[三点检验](../norm-test.md)，只用单次测度矩阵，与 $l$ 无关。也可由[02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)得到 $\langle v_1-v'_1,N\rangle$ 的实部为 $B$，再用 $2V=v_1-v'_1+J_t(1+M^2)^{-1}$。最后一项与 $N$ 配对除以 $B$ 给 $3/4$，因为写 $b(\lambda)=1-(1+\lambda)e^{-\lambda}$，则该比值为
$$
        \int_0^\infty \left(b(\lambda)^2/\lambda^2+
                                  \lambda^2 e^{-2\lambda}\right)d\lambda.
$$
这里在 $d,v$ 的交叉角元中使用 $3c\,d\beta$ 的 Fourier 变换 $\lambda^3e^{-\lambda}$。

因此不加权的 $\|Y\|^2/4=\|N-V\|^2$ 要求
$$
             \frac{\|N\|^2}{B}=\frac12+\frac3{l+3}.
$$
$l=4$ 时为 $13/14$，$l=5$ 时恰为 $7/8$。

## 逐质量等式要求更高的域

令 $P$ 是径向拷贝 $J_d=d\mathcal H$ 的像投影。它与 $\mathsf M$ 强对易。将 $P$ 的像以 $J_d$ 识别为质量半轴，直接积分 (1) 及[标架边缘律 (6)](exact.md)得
$$
 \begin{aligned}
     J_d^* N&=(1+M^2)^{-1},\qquad J_d^* V=(1+M^2)^{-2},\\
     J_d^*Y/2&=M^2(M^2+5)/(1+M^2)^3 .
 \end{aligned}                                                       \tag{2}
$$
第一项用 $\int e^{i\lambda r}\,d\beta=(1+\lambda)e^{-\lambda}$ 和
$\mathcal H(1+M^2)^{-1}=\sqrt{\pi/2}\,b(\lambda)/\lambda$。最后一项是对 $\sqrt{\pi/2}\,\lambda(1+\lambda)e^{-\lambda}/2$ 做三半阶变换。

假设[范数式 (2)](../norm.md)对所有质量带成立。对 $0<\mathsf M<R$ 加权 $\mathsf M^4$，分离 $P$ 和 $I-P$，得
$$
 \begin{aligned}
 &\|\mathbf1_{\mathsf M<R}\mathsf M^2(I-P)(N-V)\|^2\\
 &\quad=\tfrac14\|\mathbf1_{\mathsf M<R}\mathsf M^2(I-P)Y\|^2
    +\int_0^R M^4\big(|J_d^*Y/2|^2-|J_d^*(N-V)|^2\big)\,dM .
 \end{aligned}
$$
最后一项绝对一致有界。由 (2)，两个实振幅各为 $O(M^{-2})$，差是 $4M^2/(1+M^2)^3$。又 $V\in\operatorname{Dom}\mathsf M^2$，只需看两枚质量波。$(I-P)Y$ 同样属于该域，因为它在辅助坐标中为常数乘 $\lambda^2 e^{-\lambda}K(v+i w)$。$K$ 在角能量算子 $A$ 的常数块上取一，缩放块上
$$
             A\sin^2\zeta=2(l+1)\sin^2\zeta-2(l-1).
$$
这由加权一维分部积分得到，通量在两端为零。径向二次零点使上述波及径向导数在零边界为零，两个二阶项均平方可积。故由单调极限必须有
$$
                  \boxed{\quad (I-P)N\in\operatorname{Dom}\mathsf M^2.\quad}     \tag{3}
$$

## 三点测度在小辅助长度上的矛盾

只用[三点块](exact.md)中 $k=2$ 的一份。按每个标架 $(n,j)$，在第一重数上投影到 $\cos(2\varphi)$ 的一维空间，记这个直积分投影为 $P_2$。它与 $\mathsf M$ 强对易，因为这些方向的角特征值均为二，零长度迹自动为零。此处径向质量平方均为
$$
                     H_2=-\partial_\lambda^2+2/\lambda^2 .
$$
故 (3) 必使 $\lambda^{-2}P_2(I-P)N$ 平方可积。确实
$$
                  \|H_2 z\|\ge\tfrac54\|\lambda^{-2}z\| .
$$
先对质量正半轴上紧含的光滑波经 $\mathcal H$ 所得的 $z$，用分部积分
$\Re\langle H_2 z,\lambda^{-2}z\rangle=\int\lambda^{-2}|z'|^2-\int\lambda^{-4}|z|^2$
及 $\int\lambda^{-2}|z'|^2\ge(9/4)\int\lambda^{-4}|z|^2$，后一式由展开 $\int\lambda^{-2}|z'-(3/2)z/\lambda|^2$ 即得。这些波是图核，故可延拓到算子域。

反之，在小 $\lambda$ 处看 $|n_1|\le\lambda/8$ 的标架。写 $\alpha=\cos(2\varphi)$，以角概率 $m_2 d\varphi$ 取平均。由 (1)、(2)，$P_2(I-P)N$ 的实系数除以 $\sqrt{\pi/2}/(\lambda\|\alpha\|^2)$ 为
$$
          \int\alpha^2\left(\sum_i n_i^2
            (1-\cos(\lambda f_i/n_i))-b(\lambda)\right)m_2d\varphi .
$$
用 $1-\cos t\le t^2/2$ 和 $\sum f_i^2=1$，若将 $b(\lambda)$ 先换为 $\lambda^2/2$，每个位置给非正项。第一个位置的负量至少为
$$
     \frac{\lambda^2}2\int \alpha^2 f_1^2m_2d\varphi
                -2n_1^2\int\alpha^2 m_2d\varphi
       =\frac{\lambda^2(1-n_1^2)}6-\frac43n_1^2 .
$$
因为 $\alpha^2 m_2$ 有周期 $\pi/2$，而 $f_1$ 是振幅 $\sqrt{1-n_1^2}$ 的一次谐波。上式至少为固定正常数乘 $\lambda^2$。换回 $b(\lambda)=\lambda^2/2+O(\lambda^3)$ 不影响这一点。故投影系数绝对值至少为 $c\lambda$。这些标架的概率为 $\lambda/8$，因此
$$
        \int_0^\epsilon \lambda^{-4}
                \|P_2(I-P)N(\lambda)\|^2\,d\lambda
                 \ \ge\ c'\int_0^\epsilon\frac{d\lambda}\lambda=\infty .
$$
与 (3) 矛盾。这里用的是整个三点块上的单角模，未对连续的标架指标设置任何额外正则性。也不要求 $\mathsf M^2N$ 或 $\mathsf M^2Y$ 各自存在。

**适用范围。** 得到的是满足三个应力标签的方程、全部内部速度等式、无零位置原子和小长度估计的模型，仍未满足全部输出自旋的逐质量范数等式。推导没有排除一般内部谱模型。
