# 四次 SYK 的局部谱计数

**结论**　以下是对 [#63](../../problem.md) 原四次系综的纸面证明。使用 [time.md](time.md) 的复高斯延拓，背景取零，谱按题面的方差一归一化。写 $M=\binom N4$，$D=2^{N/2-1}$，$H=\sum_\alpha J_\alpha V_\alpha$，$V_\alpha=\Gamma_\alpha/\sqrt M$，$\tau=D^{-1}\operatorname{Tr}$。记 $\rho_N=D^{-1}\sum_i\delta_{\lambda_i}$。存在绝对常数 $C,c>0$，对每个确定的 $E\in\mathbb R$、$0<h\le N^{-1/2}$ 和整数 $q\ge1$，

$$
 \boxed{\quad
 \|\rho_N([E-h,E+h])\|_{L^{q+1}(J)}
 \le C\left(h+\frac q{N^{5/2}}+e^{-cN/(q+1)}\right).
 \quad}
\tag{1}
$$

特别地，对任意固定 $A>0$，以至少 $1-O_A(N^{-A})$ 的概率，同时对所有实 $E$ 及 $h>0$ 有

$$
 \rho_N([E-h,E+h])\le C_A\left(h+\frac{\log N}{N^{5/2}}\right).
\tag{2}
$$

这是密度上界，尚未将高斯密度的局部渐近式延至这一尺度。

## 预备粗窗

在能量本征基中记 $T^{(4)}_{ij}=\sum_\alpha|(V_\alpha)_{ij}|^2$。以下 $g$ 表示 $J$ 的独立副本。下列两式在概率至少 $1-Ce^{-cN}$ 的共同事件 $\mathcal G$ 上成立，第一式的 $L$ 是大于一的任意固定常数，第二式的常数不依赖 $L$。

$$
 \sup_y\rho_N([y-L/\sqrt N,y+L/\sqrt N])\le C_L/\sqrt N,\qquad
 \max_i\sum_j T^{(4)}_{ij}(\lambda_j-\lambda_i)^2\le C/N .
\tag{3}
$$

第一式可由 [curvature.md (4)](curvature.md) 及高斯集中得到。用一个斜率至多 $\sqrt N$ 的分段线性函数覆盖该区间，左右各在额外的 $N^{-1/2}$ 宽度内线性降至零。其谱平均的期望为 $O_L(N^{-1/2})$。对这样的 Lipschitz 函数 $f$，$\tau f(H)$ 的欧氏 Lipschitz 常数至多 $\operatorname{Lip}(f)/\sqrt M$。事实上，先取光滑函数，用 $\partial_\alpha\tau f(H)=\tau(f'(H)V_\alpha)$ 和四次 Clifford 正交性作 Bessel 估计，再取一致逼近。于是偏离期望 $N^{-1/2}$ 的概率为 $O(e^{-cN^2})$。将 $L$ 增一，在 $[-N,N]$ 上用间隔 $N^{-1/2}$ 的网格，区间外借助 $\|H\|\le N/2$ 即可。该范数事件的失败概率由 [time.md (5)、(6)](time.md) 的集中证明控制。这里以正宇称计算，充分大 $N$ 下四次单项式在该块上正交。

第二式给一个直接的证明。记 $\mathcal P(X)=\sum_\alpha V_\alpha X V_\alpha$，按 Clifford 次数写 $H^2=X_0+X_4+X_8$。这是因为重合奇数根 Majorana 的两项反对易。对次数为 $a$ 的单项式，$\mathcal P$ 乘以 $c_a=P_4(N-2a)$，见 [compression.md](compression.md)。由四元组与固定 $a$ 个指标恰交一个的概率为 $4a/N+O_a(N^{-2})$，

$$
 c_a=1-8a/N+O_a(N^{-2}).
$$

于是第二式左边的各行值是下列矩阵的本征基对角元，

$$
 \mathcal P(H^2)-2c_4 H^2+H^2
 =(1-c_8)X_0+(c_4-c_8)X_4+(1+c_8-2c_4)H^2.
$$

只需 $\|H\|\le C\sqrt N$ 和 $\|X_4\|\le C$，因为 $X_0=\tau(H^2)I$ 也以指数高概率有界，具体为 $\sum_\alpha J_\alpha^2/M$。第一项范数要求由前述 Wick 矩给出。

为证 $X_4$ 的界，令
$Q(x,y)=M^{-1}\sum_{|I\cap J'|=2}x_I y_{J'}\Gamma_I\Gamma_{J'}$，这里 $I,J'$ 都是四元组。$Q$ 是对称双线性式且 $X_4=Q(J,J)$。对独立副本 $g$，先减去条件均值为零的 $Q(g,g)$，再对 $(J+g,J-g)/\sqrt2$ 作高斯旋转，得到

$$
 \big\|\|X_4\|\big\|_{L^{2N}}\le2\big\|\|Q(J,g)\|\big\|_{L^{2N}}.
$$

对确定的 $D$ 维 Hermitian 矩阵 $C_i$，直接 Wick 配对并以算符范数界每项，得
$\|\|\sum_i g_i C_i\|\|_{L^{2N}}\le C\sqrt N(\sum_i\|C_i\|^2)^{1/2}$。
固定 $I$，矩阵
$Y_I=M^{-1/2}\sum_{|I\cap J'|=2}g_{J'}\Gamma_I\Gamma_{J'}$
只有 $O(N^2)$ 项，所以 $\|\|Y_I\|\|_{L^{2N}}\le C/\sqrt N$。再给定 $g$，对 $Q(J,g)=M^{-1/2}\sum_I J_I Y_I$ 使用同一估计，以 $L^N$ 三角不等式控制 $M^{-1}\sum_I\|Y_I\|^2$，得到所需常数界。用 Markov 不等式即得指数尾。

## 局部的正下界

取长度不超过 $N^{-1/2}$ 的任意区间 $I$，用 $P_I$ 表示谱投影。把 $I$ 的两侧各放宽 $L_0/\sqrt N$ 得 $I'$。由 (3) 第二式，固定 $L_0$ 充分大时，在 $\mathcal G$ 上每个 $\lambda_i\in I$ 都有 $\sum_{\lambda_j\in I'}T^{(4)}_{ij}\ge1/2$。取 (3) 第一式中的 $L=L_0+1$。由 [time.md (10)](time.md) 前的多项式下界，$\mathcal P_+=\mathcal P+C_0N^{-2}\mathrm{Id}$ 是 Hilbert–Schmidt 空间上的半正定算符。因而

$$
 \tfrac14\rho_N(I)^2\le |\tau P_I\mathcal P_+(P_{I'})|^2
 \le \tau P_I\mathcal P_+(P_I)\ \tau P_{I'}\mathcal P_+(P_{I'}).
$$

最后一因子至多为 $(1+C_0/N^2)\rho_N(I')\le C/\sqrt N$。得到

$$
 \tau P_I\mathcal P(P_I)\ge c\sqrt N\,\rho_N(I)^2-CN^{-2}\rho_N(I)
 \quad\text{在 }\mathcal G\text{ 上}.
\tag{4}
$$

## 整函数的局部导数

取
$k(u)=\tfrac12[\operatorname{sinc}^2u+\operatorname{sinc}^2(u+\pi/2)]$
和实轴上的向量函数
$F(u)=(k(u)\cos u,k(u)\sin u)$。
两个分量都作整函数延拓。实轴上有 $0<k\le1$ 及 $k(u)\asymp(1+u^2)^{-1}$，这是由 $\sin^2u+\cos^2u=1$ 及紧区间上无共同零点得到的。写
$\mathcal F(J)=F((H(J)-EI)/h)$，
其中 $I$ 在此表示恒等矩阵。对矩阵向量用各分量归一化 Hilbert–Schmidt 平方和，记

$$
 p=\|\mathcal F\|^2=\tau k((H-EI)/h)^2,\qquad
 Z_{\mathcal F}=\sum_\alpha\|\partial_\alpha\mathcal F\|^2.
$$

于是 $0<p\le1$ 且 $\rho_N([E-h,E+h])\le C p$。令 $I_l=[E+lh,E+(l+1)h)$，$b_l=(1+l^2)^{-2}$，$l\in\mathbb Z$。则 $p\asymp\sum_l b_l\rho_N(I_l)$。对 $u,v\in[l,l+1]$ 有

$$
 \|F(u)-F(v)\|_{\mathbb R^2}^2
 =(k(u)-k(v))^2+4k(u)k(v)\sin^2((u-v)/2)
 \ge c b_l (u-v)^2.
$$

对矩阵函数求导，在本征基中的乘子为对应的一阶分差，重合处取导数。这由幂级数逐项微分可证。只保留同一区间内的指标对，并使用 (4) 和 $\sum_l b_l<\infty$，得到

$$
 h^2 Z_{\mathcal F}\ge c\sum_l b_l\tau P_{I_l}\mathcal P(P_{I_l})
 \ge c'\sqrt N\,p^2-CN^{-2}p
 \quad\text{在 }\mathcal G\text{ 上}.
\tag{5}
$$

## 张量幂与递推

对 $\mathcal F^{\otimes q}$ 使用 Hilbert 空间张量范数，其平方为 $p^q$。微分后对全部高斯坐标求平方和，至少得到 $q p^{q-1}Z_{\mathcal F}$，因为不同位置间的交叉项为非负的内积模平方乘 $p^{q-2}$。记 $m_q=\mathbb E p^q$。

取 $Z=\sqrt2J+i g$。两个 $F$ 分量都是支撑于 $[-3,3]$ 的有限复测度的傅里叶变换。由 [time.md (4)](time.md) 的指数演化估计，有 $\|\mathcal F(Z)\|\le C\exp(3\|H(g)\|/h)$，其中实位移 $E$ 不产生增长。于是 [time.md (6)](time.md) 给出

$$
 \log\mathbb E\|\mathcal F(Z)^{\otimes q}\|^2
 \le C(q+q\sqrt N/h+q^2/(N^2 h^2)).
$$

[time.md (3)](time.md) 的 Taylor 论证同样适用。将各阶 Hermite 平方质量除以 $m_q$ 再用 Jensen，得到

$$
 q\,\mathbb E[p^{q-1}Z_{\mathcal F}]
 \le\frac{m_q}{\log3}
   \left[C(q+q\sqrt N/h+q^2/(N^2h^2))+\log(1/m_q)\right].
$$

由 (5) 及坏事件概率，推出

$$
 m_{q+1}\le C m_q
 \left(h+\frac q{N^{5/2}}+
          \frac{h^2}{q\sqrt N}\log(1/m_q)\right)+Ce^{-cN}.
$$

置 $x=m_{q+1}^{1/(q+1)}$。由 $x^{q+1}\le m_q\le x^q$，当 $x\ge h$ 时，最后一个括号内的对数项至多 $2h^2\log(1/h)/\sqrt N\le C h$。当 $x<h$ 时无需另估。把指数小的加项与左边一半比较即得 (1)。

最后取 $q$ 为充分大的常数倍 $\log N$，用 Markov 不等式同时控制 $[-N,N]$ 上间隔 $h_0=(\log N)N^{-5/2}$ 的网格、每个网点半宽 $h_0$ 的区间。所需网格只有多项式大。由 $\|H\|\le N/2$ 的高概率界，将任意区间用这些小区间覆盖，得到 (2)。

## 远离零的均值密度

设 $\bar\rho_N=\mathbb E\rho_N$。在 $x\ne0$ 处它有密度，且有绝对常数 $C$ 使

$$
 \frac{d\bar\rho_N}{dx}(x)\le C\left(1+\frac1{\sqrt N|x|}\right).
\tag{6}
$$

写 $R=\|J\|/\sqrt M$。给定球面方向 $J/\|J\|$ 后，本征值全都由固定实数乘独立的 $R$ 得到。$u=\log R$ 的密度为 $p_M(u)=C_M\exp(Mu-Me^{2u}/2)$。它在零点取峰值，在 $|u|\le M^{-1/2}$ 内不低于峰值的常数倍。因此

$$
 p_M(u)\le C\sqrt M\int_{u-1/\sqrt M}^{u+1/\sqrt M}p_M(v)\,dv .
$$

当 $|u|>M^{-1/2}$ 时只需取朝峰值的一半区间。分别对正、负本征值用上式，再平均方向，得到

$$
 \frac{d\bar\rho_N}{dx}(x)
 \le \frac{C\sqrt M}{|x|}
 \bar\rho_N\big([x-2|x|/\sqrt M,x+2|x|/\sqrt M]\big).
$$

以 (1) 取 $q=1$ 得 (6)，当所用半宽大于 $N^{-1/2}$ 时用多个粗窗覆盖即可。另因存在无零特征值的四次例子，行列式不恒为零，故零点也无原子。这里没有给出均值密度在零点附近的一致常数上界。

## 围绕均值的谱计数偏差

记 $F_N,\bar F_N$ 分别为 $\rho_N,\bar\rho_N$ 的分布函数。对每个固定 $A>0$，以至少 $1-O_A(N^{-A})$ 的概率，

$$
 \boxed{\quad
 \sup_{x\in\mathbb R}|F_N(x)-\bar F_N(x)|
 \le C_A\,\frac{(\log N)^{3/2}}{N^2}.
 \quad}
\tag{7}
$$

中心是有限维系综的真实均值。下文先证明任意四次方向的迹矩估计，再把矩阵差的少量大奇异值与谱计数比较。

### 确定方向的高阶矩

这一段在整个自旋空间上用归一化迹 $\tau_0$ 和规范化范数 $\|Y\|_{p,\tau_0}=(\tau_0|Y|^p)^{1/p}$。对任意实系数和整数 $l\ge1$，

$$
 \left\|\sum_{|S|=4}a_S\Gamma_S\right\|_{2l,\tau_0}
 \le C l\left(\sum_S a_S^2\right)^{1/2}.
\tag{8}
$$

对实系数二次式，右边的 $l$ 可换成 $\sqrt l$。事实上用实斜矩阵的正交标准形，二次式在规范化迹下服从独立等概率符号的线性组合，其系数平方和等于原系数平方和。直接把偶数次出现的指标配对即得所述界。

对实系数 Hermitian 三次式 $Y=\sum_{|S|=3}b_S\Gamma_S$，令 $Q_i=\{\gamma_i,Y\}/2$，这是 Hermitian 二次式。利用只含 $i$ 的项才有贡献以及这些项与 $\gamma_i$ 对易，有

$$
 \sum_i Q_i^2=Y^2+2\left(\sum_S b_S^2\right)I .
$$

确实，交集为零或二的两三次项反对易，交集为一时权重一，相同项权重三。又 $\sum_i\tau_0 Q_i^2=3\sum_S b_S^2$。由二次矩估计及 Schatten 范数三角不等式，

$$
 \|Y\|_{2l,\tau_0}^2\le\sum_i\|Q_i\|_{2l,\tau_0}^2\le C l\sum_S b_S^2.
$$

最后独立等概率将各指标染红或蓝，四次式只保留一红三蓝的项。保留概率为 $1/4$。固定着色后所得矩阵可写成 $\mathrm i\sum_{i\text{ 红}}\gamma_i Y_i$，其中 $Y_i$ 是蓝指标上的实系数 Hermitian 三次式，相位符号已并入系数。展开 $2l$ 次幂，每个红指标必须出现偶数次，否则这一项的全空间迹为零。对每项用迹 Hölder 不等式以相应 $\|Y_i\|_{2l,\tau_0}$ 的乘积控制。按红指标配对求和得到

$$
 \tau_0\left|\mathrm i\sum_i\gamma_iY_i\right|^{2l}
 \le (2l-1)!!\left(\sum_i\|Y_i\|_{2l,\tau_0}^2\right)^l.
$$

代入三次估计，按着色平均并乘四即得 (8)。在正宇称上用规范化迹只需再付 $2^{1/(2l)}$。这里不要求四次方向与样本独立。

### 计数比较与集中

固定大常数 $B>A+10$。取 $l=\lceil C_B\log N\rceil$。对任意两个系数向量 $J,J'$，由 (8) 得 $H(J')-H(J)$ 中绝对值超过
$s=C_B'(\log N)\|J'-J\|_2/N^2$
的特征值数至多为 $DN^{-B}$。将其余部分作为范数至多 $s$ 的扰动，使用极小极大原理及秩扰动界，得到对每个 $x$，

$$
 F_{N,J}(x-s)-N^{-B}\le F_{N,J'}(x)
                \le F_{N,J}(x+s)+N^{-B}.
$$

两样本都满足 (2) 的 $B$ 版本时，这给出
$|F_{N,J'}(x)-F_{N,J}(x)|\le L\|J'-J\|_2+\epsilon$，
其中 $L=C_B''(\log N)/N^2$，$\epsilon=C_B''(\log N)N^{-5/2}$。在这个优良集上对 $F_{N,J}(x)+L\|J'-J\|_2$ 取 $J$ 的下确界并截到 $[0,1]$，得到全空间的 $L$-Lipschitz 函数，其在优良集上与 $F_{N,J'}(x)$ 相差至多 $\epsilon$。两者均值之差至多 $\epsilon+O_B(N^{-B})$。

对延拓后的函数应用 [time.md (6)](time.md) 的高斯集中论证，在 $[-N,N]$ 上间隔 $N^{-3}$ 的网格同时控制偏差为 $O_B(L\sqrt{\log N})$。由 (1) 或 (2) 的期望形式，均值分布函数在相邻网点间的增量为 $O((\log N)N^{-5/2})$。两分布函数的单调性及 $\|H\|\le N/2$ 的高概率界给出 (7)。
