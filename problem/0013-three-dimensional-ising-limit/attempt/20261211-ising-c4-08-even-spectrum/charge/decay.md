# 每簇一次光向微分后联络的底空间上盖

Lacia，ising-c2-08。使用[同楔乘积 (1)–(6)](product.md)、[逆长度 (1)–(4)](../cluster/rate.md)、[真长度联络型](../ward/connection.md)、[图分解 (5)](../cluster/graph.md)和[双簇刚性稿的高片](../cluster/rigidity.md#两簇的高长度片)的候选输入。取伸缩不变直积分，可以是非固定部分上的无穷测度。测试有紧中心支撑并经紧尺度窗磨光。记 $H=\mathsf M^2$，$\Lambda=\sqrt\kappa$，$\lambda$ 为正长度，$D_\lambda=\lambda\partial_\lambda$，$\mathcal N$ 为角空间，$\mathcal V=\operatorname{Dom}\sqrt{1+A}$。本文只加一项假设
$$
    \boxed{\qquad C:\mathcal V\longrightarrow\mathcal N
                            \quad\text{图有界，代表原 Hermitian 型}.\qquad}  \tag{1}
$$
没有用 $i[A,C]$ 的任何上盖，也没有要求 $C$ 自伴。只要 $i[A,C]$ 或其相反数有某一固定的 $-d(1+A)$ 下盖，[单边稿 (3)](side.md#从一侧得到联络的算子代表)即给 (1)。

## 结论

取[逆长度稿的两簇](../cluster/rate.md#两簇的测试)，$X_1$ 在同一右楔或同一反楔内紧局域、经小的 Poincaré 光滑卷积，$X_2$ 还经推进高斯卷积。两枚算子均作紧尺度磨光。允许框内测试的有限线性组合。记
$$
    \partial_b X=[b,X],\qquad
    y_R=(\partial_b X_1)\tau_R(\partial_b X_2)\Omega,\qquad
                         z_R=b y_R .
$$
对每个固定平移多项式 $P=P(a,b,k)$，
$$
 \boxed{\qquad
           \sup_{R\ge1}\|C_{\rm phys} P y_R\|<\infty,\qquad
           \sup_{R\ge1}\|C P z_R\|_{\lambda>0}<\infty .
       \qquad}                                                      \tag{2}
$$
$C_{\rm phys}=\tfrac i2[a,Q]+D_{\rm geom}$ 用[物理定义 (2)](product.md)，第二式的 $C$ 在 $d\lambda$ 坐标按点作用。故在 $\lambda>L$，$\|\Lambda^{-1} C P z_R\|\le C_P/L$。更重要的是，对[双簇刚性稿](../cluster/rigidity.md)使用的**平滑高长度片** $z_{R,h}$，仍有
$$
 \boxed{\qquad
           \sup_{R\ge1}\|\Lambda^{-1} C z_{R,h}\|\le c/L
                               \qquad(L\gg1).
       \qquad}                                                      \tag{3}
$$
常数可依赖原始测试和推进高斯的宽度。这里不把 $C$ 与质量磨光交换。

## 一枚光向导数消去外变量的除法

先取单簇输入 $x=X\Omega$，$z=b x$。所用条件是 $x$ 的所有平移多项式均在 $Q$ 域，带一份零旋转或几何伸缩微分时各固定阶平移图仍有限。对单簇，由[逆长度稿](../cluster/rate.md)给出这些条件。下文还对每个固定 $R$ 的 $x=y_R$ 使用，此时 $Q$ 域由该稿 (1) 逐项得到，群导数逐个 $R$ 展开。此节尚不要求这些图范数对 $R$ 一致。

$D_{\rm geom}$ 为几何伸缩乘去推进后的生成元，见[同楔乘积稿 (6)](product.md#几何伸缩与联络)。在正长度上它是 $-i(k\partial_k-D_\lambda)$。用 $G=ib\partial_k$，则
$$
       k\partial_k z=-i kG x,\qquad
                    \|D_\lambda z\|_{\lambda>0}<\infty .
$$
此处分离两个导数时，先在外部正紧 $b$ 带、紧 $k$ 带和紧正长度带用分布导数，再以所给底空间向量穷尽。$G$ 与 $b,H$ 对易，$kG x$ 是底空间向量。又对每个固定 $j\ge0$，
$$
   \|\kappa H^j z\|\le\|Q H^j x\|,\qquad
   \|bY^2 H^j x\|\le\|Q H^j x\|,\qquad Y=i\partial_k ,
                                                                    \tag{4}
$$
由 $Q=b(Y^2+\kappa)$ 的共同非负谱。这就是预乘一份光向动量的作用。

## 不带逆长度的角图

取 $\chi_{\delta,S}(\lambda)$ 为光滑窗，在 $[2\delta,S]$ 恒一，支在 $[\delta,2S]$，$|D_\lambda^j\chi_{\delta,S}|\le c_j$ 一致。以 $f=\lambda\chi_{\delta,S}$，用[长度乘子的二重对易子 (4)](../ward/connection.md#对数长度上的闭型)，
$$
     \|\mathsf M(fz)\|^2
         =\Re\langle H z,f^2 z\rangle+\|f' z\|^2
         \le \|H z\|\,\|\kappa z\|+c\|z\|^2 .
$$
取窗在 $[0,1]$ 内取值。这里 $f$ 只在正长度紧带上非零，是 $\kappa$ 的光滑紧支函数，无零端问题。对任意正长度紧带支撑的质量型向量 $w$，若 $D_\lambda w$ 也在底空间，则
$$
 \boxed{\quad
      \|\Lambda^{-1}\sqrt A\,w\|
           \le\|\mathsf M w\|+
                     \|\Lambda^{-1}(D_\lambda-\tfrac12)w\| .
       \quad}                                                       \tag{5}
$$
这就是[联络稿 (1)–(2)](../ward/connection.md)的逐频率平方根界，取 $v=\lambda^{-1/2}w$，再用 Plancherel。对 $w=fz$，最后一项受 $c(\|D_\lambda z\|_{\lambda>0}+\|z\|)$ 控制。在每个固定内段 $f=\lambda$，扩大窗即得
$$
                \|\sqrt A\,z\|_{\lambda>0}+\|C z\|_{\lambda>0}<\infty .
                                                                    \tag{6}
$$
最后一步只用 (1)。这给单簇上不带 $\lambda^{-1}$ 的真正角图，不需在原波上假设角算子的二阶域。

## 检查零长度端

现在对 $g$ 为 $\lambda$ 的光滑正紧带窗，有全空间算子式
$$
          H(gz)=gH z-g'' z-2(g'/\lambda)(D_\lambda+i C)z .          \tag{7}
$$
先在正长度带的光滑角图测试上，用[联络型](../ward/connection.md)分部。由 (6) 及 $D_\lambda z$ 的局部二次可积性，可用对数长度小卷积及角图逼近验证这一分部。对另一端的一般质量型域测试，先乘在 $g$ 支撑邻域为一的较大光滑正长度窗，异带型为零。再在对数长度上卷积，卷积在对数闭型图中收敛，卷积后可用 (5) 取得角图正则性，故公式对一般测试也成立。右边为底空间向量，因此是整个 $H$ 的算子式。此处和 (5) 均可带外部重数。

将 $g$ 取为 $\lambda^2\chi_{\delta,S}$。$g''$ 与 $g'/\lambda$ 一致有界，在正半轴逐点分别趋于 $2,2$。由 (4)、(6)，$gz$ 和 (7) 的右侧各在底空间收敛。$H$ 闭性给
$$
       \boxed{\quad
       \kappa z\in\operatorname{Dom}H,\qquad
       [H,\kappa]z=-4\mathbf1_{\{\lambda>0\}}
                              (D_\lambda+\tfrac12+i C)z .
        \quad}                                                      \tag{8}
$$
没有假定 $\ker\Lambda$ 约化 $H$。右侧在零长度子空间为零，是因为带内算子式的两边有刚才的强极限。

## 物理联络确为底空间向量

令 $a=(H+k^2)/(2b)$ 于正 $b$ 部分。此时 $aQ z$ 和 $Q a z$ 均为底空间向量，且
$$
         [a,Q]z=\tfrac12\big([H,\kappa]z+[k^2,Y^2]z\big).            \tag{9}
$$
具体地，$Q a z=Q(H+k^2)x/2$ 由假设存在。$aQ z=(H+k^2)Q x/2$ 中，$Q x=\kappa z+bY^2 x$。前者在 $H$ 域由 (8)，在 $k^2$ 域由 (4) 同时用于 $k^2x$。后者在 $H$ 域由 $H$ 与 $bY^2$ 强对易及 (4)。对 $k^2$ 域用
$$
        k^2 bY^2 x=bY^2 k^2 x+2b x-4i kG x .
$$
在紧外变量测试上该式由 $Y=i\partial_k$ 直接成立，右侧三项均在底空间，故左边也在。这样给出 (9)，同时说明了所有分母的消去。零 $b$ 部分由 $z=bx$ 自动消失。几何伸缩保持 $b$，且 $D_{\rm geom}z$ 存在，所以
$$
       C_{\rm phys}z\in\mathcal H,\qquad
       \mathbf1_{\{\lambda>0\}} C_{\rm phys}z=Cz                    \tag{10}
$$
由 (8)–(9) 和外变量的导数公式立即得到。

对每枚 $\partial_b X_i$ 作用于真空的波，(10) 均已成立。故[同楔乘积 (2)](product.md)的右侧现在在底空间，且范数对 $R$ 一致有界，因为 $X_1$ 和第二簇的对楔代表有界、横移等距。这里实际用原公式中的第一簇为 $\partial_b X_1$，第二簇为 $\partial_b X_2$。对 $P y_R$ 作 Leibniz 展开，所有项仍在各簇各有一次 $\partial_b$，同理给 (2) 第一式。对 $P z_R=b P y_R$ 先用第一式处理 $C_{\rm phys}$，再按每个固定 $R$ 的 (10) 识别正长度部分。证明 (2) 第二式。

## 平滑高片的误差

按[图分解 (5)](../cluster/graph.md#质量平滑与长度截断)，固定 $n$ 及有限传播算子 $F_j=f_j(\mathsf M)$，满足
$$
       I=\sum_{j=0}^n F_j H^j .
$$
这里 $F_j,H F_j$ 以及对内部伸缩微分得到的 $\dot F_j=(t\partial_t f_j)(\mathsf M)$ 都有界且传播距离至多固定 $r$。$\dot F_j$ 的整体符号随共轭方向选取。取 $L>2r+2$，$0\le\chi_L=\chi(\Lambda/L)\le1$，$\chi$ 在 $[0,1]$ 恒零，在 $[2,\infty)$ 恒一，令
$$
   z_{R,h}=\sum_{j=0}^n F_j\chi_L H^j z_R,\qquad
   w=z_{R,h}-\chi_L z_R=\sum_{j=0}^n [F_j,\chi_L]H^j z_R .
$$
关键是 $w$ 有定量的小图上盖。对任一固定有界有限传播算子 $F$，取 $q_L=\chi_L$ 或 $D_\lambda\chi_L$，则
$$
 \begin{aligned}
       \|[F,q_L]u\|&\le c_F L^{-1}\|u\|,\\
       \|(1+\Lambda)^{-1}[F,q_L]u\|
                &\le c_F L^{-1}\|(1+\Lambda)^{-1}u\|.              \tag{11}
 \end{aligned}
$$
将长度轴划为宽 $1+r$ 的带。每个输入带的输出只在固定个邻带。在这组邻带把 $q_L$ 减去输入带左端值，因 Lipschitz 常数 $O(1/L)$，剩余的算子范数为 $O(1/L)$。邻带上 $1+\lambda$ 相互可比，故两式都可平方求和。交换子的输出都支在 $[L-r,2L+r]$，因该区外常数段长度足够。

普通范数及导数有
$$
           \|w\|+\|\Lambda^{-1}D_\lambda w\|\le c/L .               \tag{12}
$$
第一项由 (11) 和 $\|H^j z_R\|=O_j(1)$。第二项将整个内部伸缩的导数移过交换子，依次产生 $[\dot F_j,\chi_L]$、$[F_j,D_\lambda\chi_L]$，以及原交换子作用于输入的伸缩导数。前两者用 (11)，最后一项用[逆长度 (4)](../cluster/rate.md#伸缩微分)及 (11) 的带权式。为避免在零长度空间求径向导数，可先将各交换子的输入乘一枚在 $[L-2r,2L+2r]$ 为一、支于正长度且有一致有界对数导数的光滑窗，等式不变。这样所有输入在固定 $R,L$ 时都在内部伸缩的生成元域。输出支撑仍为 $[L-r,2L+r]$，所以 $1+\lambda$ 可换为 $\lambda$，$D_\lambda+1/2$ 可换为 $D_\lambda$。这证 (12)。

最后
$$
      H w=\sum_{j=0}^n [H F_j,\chi_L]H^j z_R
                                    -[H,\chi_L]z_R .
$$
第一部分为 $O(1/L)$，由 (11)。第二部分用 (7)，因为 $\chi_L$ 可写成正常值为一的大端窗，公式先对紧带窗证明再去大端。确实固定 $R$ 时 $\chi_L z_R$ 的大端截断误差及其 $H$ 像由 (6)–(7) 与支配收敛消失。因 $\chi_L'$ 支在 $[L,2L]$，有
$$
       \|[H,\chi_L]z_R\|
       \le cL^{-2}\|z_R\|+
                cL^{-1}\big(\|(1+\Lambda)^{-1}D_\lambda z_R\|_{\lambda>0}
                                       +L^{-1}\|C z_R\|_{\lambda>0}\big)
       \le c'/L ,
$$
用[逆长度 (4)](../cluster/rate.md#伸缩微分)和 (2)。所以 $\|H w\|\le c/L$，进而 $\|\mathsf M w\|\le c/L$。由 (1)、(5)、(12)，
$$
                 \|\Lambda^{-1} Cw\|\le c/L .
$$
对主项 $\chi_L z_R$ 用 (2) 即得 (3)。

**用途。** 对任何给定 $\epsilon>0$，若高片的压力上盖除[单边稿 (4)](side.md#从一侧得到联络的算子代表)外还含 $c_\epsilon\|\Lambda^{-1}C z_{R,h}\|^2$，在固定 $\epsilon$ 后令 $L\to\infty$ 即可消去。将 (3) 代入高片的不等式时，若使用紧带和质量磨光的逼近，$\Lambda^{-1} C$ 的图收敛由 (1)、(5) 和[双簇刚性稿](../cluster/rigidity.md#两簇的高长度片)的三个图收敛直接给出。本文没有由物理网推出 (1) 或这样的压力上盖。
