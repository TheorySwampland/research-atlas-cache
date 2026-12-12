# 带权列的正交匹配

ising-04，Lacia。接 [径向 Gram (1)–(2)](gram.md)。先给任意有限列的确定性引理，再转到盒中连续的频率积分。一次只处理一个时刻。

## 权的较小者

设 $U,V:\mathbb R^m\to\mathcal H$，$\mathcal H$ 为无限维可分实 Hilbert 空间，$V^*V=I$。给定权 $f_i\ge0$，可按输入可测地选 $\mathcal H$ 上的正交变换 $Q$，使
$$
 \boxed{\quad
      \sum_i f_i\|(U-QV)e_i\|^2
          \le 2\sum_{i,j}\min(f_i,f_j)
                                  |(U^*U-I)_{ij}|^2 .\quad}        \tag{1}
$$
这里 $e_i$ 是标准基。复算子若保共轭，且权在共轭换位下相同，结论也成立，$Q$ 可取保持共轭。

只留正权，记 $B=\operatorname{diag}(f_i)$，$C=B^{1/2} U^*U B^{1/2}$，$D=C-B$。在 $0\le u<1$ 令
$$
        X=(1-u)^2 B+(2u-u^2) C,\qquad
        \mathcal L_X(Y)=XY+YX,\qquad
        L=\mathcal L_X^{-1}(X').
$$
这是正定 $X$ 上有限维的 Sylvester 方程，$L$ 自伴。以 $R(0)=B^{1/2}$ 解 $R'=RL$，则 $R^*R=X$，因为两者满足同一线性初值问题。用矩阵 Hilbert–Schmidt 内积，
$$
      \|R'\|_{\rm HS}^2
       =\tfrac12\langle X',\mathcal L_X^{-1} X'\rangle
       \le2\langle D,\mathcal L_B^{-1}D\rangle
       =2\sum_{i,j}\frac{f_i f_j}{f_i+f_j}|(U^*U-I)_{ij}|^2 .
$$
这里 $\mathcal L_X\succeq(1-u)^2\mathcal L_B$，且 $X'=2(1-u)D$。故 $R$ 连续延到 $u=1$，$R(1)^*R(1)=C$。把 $R(1)$ 的列同时等距送到 $UB^{1/2}$ 的列，再把 $V$ 的列送到同一等距嵌入的标准基，补全为 $Q$。这样 (1) 左端即为 $\|R(1)-R(0)\|_{\rm HS}^2$，由上式积分得证。各秩下补基均可用 [正交校正](../intertwine/rotation.md#一步) 的可测选择。保共轭情形先在实子空间作同一论证，最后的双和在复坐标中仍由 $B$ 的对角形式得到。

## 连续的频率测试

取 [Gram 稿](gram.md) 的一个实际切线与精度 $t$，$D_L$、$U$、$\Omega$、$H_t$ 记号不变。另取 $V$ 的列为 $L^{-3/2}e^{ip\cdot z}$ 在 $D_L$ 中的限制，$p\in\Gamma_L\cap\Omega$。取任一连续非负径向权 $f$ 紧支于频环内部，按 $f_i=f(p_i)$ 选择 (1) 中的 $Q=Q_{t,L}$。对 $p$ 不限于网格，定义
$$
     d_{t,L}(p)=L^{-3} E\left\|e^{ip\cdot z}H_t(z,p)-
                                    Q e^{ip\cdot z}\right\|_{L^2(D_L)}^2.
$$
$d_{t,L}\le4$。由 (1)、[Gram (2)](gram.md) 有
$$
 \boxed{\qquad
     \limsup_{L\to\infty}(1+t)^{-2}
                  \int f(p)d_{t,L}(p)\,dp_*
       \le 2J(t)\int_0^\infty m\{f>s\}^2\,ds .\qquad}             \tag{2}
$$

先在离散列上用 (1)，把 $\min(f_i,f_j)$ 写成 $s$ 在两权之下的指示积分。两边除以 $L^3$，右端就是 $2\int_0^\infty \Sigma_{t,L}(\{f>s\})ds$。几乎每个 $s>0$ 满足 $m\{f=s\}=0$，故可用 [Gram (2)](gram.md) 及该稿固定 $t$ 的全环上界，取上极限。

为将左端转成连续积分，对全部 $\nu\in\Gamma_L$ 用
$$
     b_\nu(p)=L^{-3/2}\int_{D_L} e^{i(p-\nu)\cdot z}dz .
$$
这些函数在 $dp_*$ 下正交归一，且 $\sum_\nu |b_\nu(p)|^2=L^3$。把
$\sqrt{f(p)}e^{ip\cdot z}H_t(z,p)$ 换成 $\sum_\nu b_\nu(p)\sqrt{f(\nu)}(U e_\nu)(z)$，环带外列取零。对确定列 $V$ 作同一替换，再施加 $Q$。替换后的两者之差在 $dp_*$、$D_L$ 及概率上取平方积分，除以 $L^3$ 恰为离散左端。$Q$ 的随机性不影响正交性。

最后核对每次替换在频环内的误差是 $o(1)$。写 $a(z,p)=\sqrt{f(p)}H_t(z,p)$，环外补零，在确定列的情形用 $\sqrt f$。将 $Q$ 移到范数外后，仅需比较原来两组列各自的替换。由 $a$ 在 $z$ 上的平稳性，固定 $p$ 时预期平方误差除以体积恰是
$$
       L^{-3} \sum_{\nu\in\Gamma_L}|b_\nu(p)|^2
                          E|a(z,p)-a(z,\nu)|^2 .
$$
确实，所有这些行的同点联合分布不依赖 $z$，可先取一份共同的同点分布再用盒中 Fourier 级数 Parseval。$p\mapsto a(\cdot,p)$ 在概率二次范数中有界一致连续。距 $p$ 大于任意固定正数的 $\nu$ 在上述权中总质量一致趋零，由三个一维 $\operatorname{sinc}$ 平方尾和即得。故频环内的连续误差趋零。替换后的平方积分可从频环上盖到全频率，已足够证明 (2)。

**可测性。** 若在固定正紧时间内对每个 $t$ 使用 (2)，[单行连续性 (4)](../intertwine/row.md) 在 $L^2(D_L\times\Pr)$ 给出适应且二次连续的每枚离散列。其左端分片逼近给可预测版本。因 (1) 中的选择为 Borel，正交变换作用在每个固定向量上也可预测。在平移后的盒中，用相对于盒中心的列相位与同一局部基，整个构造随空间平移交换。
