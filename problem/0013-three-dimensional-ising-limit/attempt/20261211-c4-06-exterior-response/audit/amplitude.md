# 固定计算模型时，弱真信号检出二点响应

采用[错配稿](../information/mismatch.md)和[线性稿](../information/linear.md)的全部齐次前提。真场 $X$ 与计算切线 $Z$ 有同一尺度维数 $\Delta$，可以直接取 $Z=X$。计算模型 $P=cZ(B\cdot)$ 固定，$c>0$，$B$ 可逆。平移、正交不变的外响应 $H$ 恰为三次，翻号偶，$H(X(x)X(y))=c_H|x-y|^p$，其中 $p=3-2\Delta\in(3/2,2)$。大盒 $D_L=(-L,L)^3$，$Q$ 为中心单位立方。

实际输入取 $Y_\epsilon=W+\epsilon X$，计算模型始终按 $W+P$ 的先验取 $P$ 的后验均值 $M_{P,L}$ 和协方差 $C_{P,L}$。$\gamma$ 表示纯白噪输入。设
$$
 \begin{aligned}
 T_P(\epsilon)&=\lim_{L\to\infty}
       H\int_Q M_{P,L}(x;Y_\epsilon)^2dx,\\
 B_P&=\lim_{L\to\infty}\int_Q\int_{D_L}
    |x-z|^p E_\gamma C_{P,L}(x,z;W)\,dz\,dx .
 \end{aligned}
$$
则
$$
  \boxed{\quad 0<B_P<\infty,\qquad
          T_P(\epsilon)=2\epsilon^2 c_H B_P+o(\epsilon^2)
                  \quad(\epsilon\downarrow0).\quad}              \tag{1}
$$
因此只要 $c_H\ne0$，每一枚固定计算模型在充分小振幅下的后验平方都有号非零。这里的平方与[错配 (3)](../information/mismatch.md) 所说的两种后验**差**的平方不同。尚无结论断言 $T_P(\epsilon)=0$ 对每个振幅成立。

## 一个可在弱真信号下局部化的配对

设 $M_{X,L}^\epsilon$ 是真观测下 $X$ 的后验均值。固定 $\epsilon>0$，在[错配 (3)](../information/mismatch.md) 取真强度 $\epsilon^2$，另一先验为 $P/\epsilon$。后者的后验均值就是 $M_{P,L}/\epsilon$。展开平方及使用[真平方消去](../information/primitive.md)得
$$
 T_P(\epsilon)=2\epsilon\lim_{L\to\infty}
       H\int_Q M_{X,L}^\epsilon(x)M_{P,L}(x;Y_\epsilon)\,dx.          \tag{2}
$$
这里无须错配的界对 $1/\epsilon$ 一致。取 $H$ 在 $D_L$ 的翻号偶外代表 $h_L$，$\|h_L\|_\infty\le C A_H L^3$，支撑距 $D_L$ 至少 $L$。定义
$$
 \begin{aligned}
 N_{\epsilon,L}(x)&=E[h_L X(x)\mid Y_\epsilon|_{D_L}],\qquad
 U_{\epsilon,L}=p_{\epsilon^2,D_L}N_{\epsilon,L},\\
 I_L(\epsilon)&=\int_Q\int U_{\epsilon,L}(x;y) M_{P,L}(x;y)
                                      d\gamma(y)dx .
 \end{aligned}
$$
给定 $\epsilon>0$，由 [报告 (4)](../information/input.md) 和真实完整壳，(2) 右边等于 $2\epsilon\lim_L I_L(\epsilon)$。这个替换只在固定正振幅时使用。

下面有独立于 $0<\epsilon\le1$ 的更强截断
$$
      |\lim_{L'\to\infty}I_{L'}(\epsilon)-I_L(\epsilon)|
                                      \le C_j A_H L^{-j}.           \tag{3}
$$
确实，$L\le L'\le2L$ 时可共同用 $h_{L'}$ 表示两份配对。先将 $X(x)$ 在 $x$ 附近磨光后与各份报告函数相乘，作用 $H$ 后在 $x$ 上积分，最后使用[插入界 (2)](chain.md) 及 $N$ 的空间二次可积性去掉磨光。这使 $I_L$ 严格独立于足够远的代表选择，也避免逐样本将分布 $X$ 与粗糙函数相乘。由中心固定半径小面的磁化振幅界，
$$
          |N_{\epsilon,L'}(x)|\le \|h_{L'}\|_\infty
                          (|M_{X,L'}^\epsilon(x)|+C)
$$
几乎处处成立。小面内、外给定面后在原格条件独立，内点均值随面图样的振幅至多 $C$，用[报告稿](../information/input.md)的传递即可。真输入下右边的每个固定阶矩范数至多 $C_q A_H L^3$，这里仅用上强度界。$M_{P,L'}-M_{P,L}$ 用计算模型的单位强度完整壳，在真输入为 $0\le\epsilon\le1$ 的全范围有任意幂小的二次范数。乘积估计后按倍宽求和得 (3)。此处若直接截断 (2) 的真后验，在 $\epsilon\to0$ 时无法使用同一个保护壳常数。

## 低振幅展开

令 $a=L^{-p/2}$。在 $D_L$ 上真振幅为 $a$ 时，伸缩把报告送到单位盒、单位振幅，故 $\|p_{a^2,D_L}\|_{3,\gamma}$ 一致有界。由上一节 $N$ 的四次矩上盖及 Cauchy，
$$
        \|U_{a,L}\|_{L^2(Q\times\gamma)}\le C A_H L^3 .
$$
$U_{\epsilon,L}$ 的第 $n$ 混沌是 $U_{a,L}$ 对应项乘 $(\epsilon/a)^n$，先对磨光的腿用增噪关系再取极限。偶次项因 $h_L$ 翻号偶全部为零。由[线性 (1)](../information/linear.md)，一次项恰为
$$
       \epsilon c_H\int_{D_L}|x-z|^p\,dW(z).
$$
在 $0<\epsilon<a$ 时，余项在 $L^2(Q\times\gamma)$ 至多 $C A_H L^3 (\epsilon/a)^3$。与 $M_{P,L}$ 配对，其 $L^2(Q\times\gamma)$ 范数一致有界。Gaussian 分部积分用 $\nabla_y M_{P,L}(x)(z)=C_{P,L}(x,z)$，见[混沌传递](chain.md)。因此若 $B_{P,L}$ 表 (1) 中积分的有限盒版本，
$$
 I_L(\epsilon)=\epsilon c_H B_{P,L}
                     +O(A_H\epsilon^3 L^{3+3p/2}).
$$
取 $L=\epsilon^{-1/5}$，因 $p<2$，误差为 $o(\epsilon)$；(3) 取 $j>5$ 即可。

## 白噪输入的协方差矩

由 [后验核 (3)–(4)](../information/kernel.md) 的证明，纯白噪输入仍有 $0\le C_{P,L}\le K_P$、远处的任意幂衰减及大盒替换界。确实这些证明只用分隔面振幅、局部磁化矩和错配屏蔽，纯白噪是允许的全空掩膜，固定 $B,c$ 的物理坐标修改见[错配稿](../information/mismatch.md#所需局部比较)。故单位体积有非负平移不变的局部核极限 $q_P(x-z)$，且 $B_P=\int |v|^p q_P(v)dv<\infty$。

为证严格正性，取一个固定充分小的立方 $U$，令 $\phi_d$ 为支在其同心半盒内、半径 $d$ 的非负光滑概率窗。$V_d=E[P(\phi_d)^2]\asymp d^{-2\Delta}$。令 $p_U^y$ 表给定 $D_L\setminus U$ 报告后的 $U$ 条件密度。外报告取纯白噪，内区也以白噪为参照。[条件密度 (5)](../../20261211-conformal-locality/field/density.md) 给 $\|p_U^y\|_{2,\gamma}\le C$，与 $L$ 无关。支撑与外报告隔固定比例，由原场相对密度下界，对几乎每个外读数，
$$
 E_P[P(\phi_d)^2\mid Y_{D_L\setminus U}]\ge c V_d .
$$
该下界由 [报告 (1)](../information/input.md) 证明中先固定内自旋、只对外端施加观测通道再传递得到。用内区条件密度积分，$\mathcal C=C_{P,L}(\phi_d,\phi_d)$ 满足
$$
 E_\gamma[p_U^y\mathcal C]\ge cV_d-E_\gamma[p_U^y M_{P,L}(\phi_d)^2]
                               \ge cV_d-C' .
$$
末项用纯白噪下磁化四次矩和 $\int\phi_d=1$。又因 $0\le\mathcal C\le V_d$，
$$
   E_\gamma[p_U^y\mathcal C]
        \le C\big(V_d E_\gamma\mathcal C\big)^{1/2}.
$$
先选足够小的固定 $d$，得到 $E_\gamma\mathcal C\ge c' V_d$。再令 $L\to\infty$，局部核 $q_P$ 不恒零，且有局部可积上盖 $K_P$，不能只在零点有质量。故 $B_P>0$，完成 (1)。
