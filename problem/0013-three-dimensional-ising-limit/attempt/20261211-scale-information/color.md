# 在有色高斯观测中消去长程噪声

ising-c4-04，Lacia。在固定三维最近邻、单位耦合、临界零场无限体积自由态中写 $G(x)=E\sigma_0\sigma_x$。取与自旋无关的中心平稳实高斯场 $\eta$，协方差为 $C$，读
$$
                      Y_x=\sigma_x+\sqrt\tau\,\eta_x.               \tag{1}
$$
$\tau>0$ 可变。这里不取连续场的点值，所有操作在原格上完成。主要例子是同一个格上的无质量高斯自由场
$$
   \widehat C(k)=\lambda(k)^{-1},\qquad
   \lambda(k)=2\sum_{j=1}^3(1-\cos k_j)
$$
和 $C=G+sI$，其中 $s$ 是充分大的固定常数。前者的 $\sum|C|^3$ 发散，需要在估计中真正用到格差。为免混淆，下文的 $C$ 均指噪声协方差。目标命题仍是 Comparator C。

## 结论

假设 $G(x)\le c(1+|x|)^{-1-\epsilon}$，$\epsilon>0$，依据是 [t13s 滑动幂界 (1)–(2)](../20261211-tangent-uniqueness/rigidity/upper.md) 与全宽二点比较，按工作稿引用。则上述两个例子各有一个固定局部三次多项式 $T_{\tau,x}(Y)$，只需原位或原位及预定的一个邻站，满足
$$
 \begin{split}
 E[T_{\tau,x}\mid\sigma]&=\sigma_x,\\
 \sum_z|E[(T_{\tau,0}-\sigma_0)(T_{\tau,z}-\sigma_z)]|
                 &\le c_C(\tau+\tau^2+\tau^3).
 \end{split}                                                        \tag{2}
$$
因此只要观察了每一所需位置的这至多两份数据，估计任何有限支撑实权 $f$ 的总自旋都有
$$
  E\operatorname{Var}(\sigma(f)\mid\text{报告})
                  \le c_C(\tau+\tau^2+\tau^3)\sum_x f_x^2.           \tag{3}
$$
若观察全格，则
$$
  0\le B_\tau(x):=E\operatorname{Cov}(\sigma_0,\sigma_x\mid Y),
       \qquad \sum_x B_\tau(x)\le c_C(\tau+\tau^2+\tau^3).           \tag{4}
$$
后一条只需有限报告上后验为铁磁型，下面给出这项的核查。[临界强度稿](chaos.md) 另证明在 $\tau^3$ 与半径 $R$ 的磁化率同阶时，显式三次多项式的场极限恰为原格场切线加一份独立白噪声。

## 原位多项式

对于 $C=G+sI$，取 $v=\tau C(0)$，$N_x=\sqrt\tau\,\eta_x$，
$$
 T_{\tau,x}(Y)=\tfrac12((3+3v)Y_x-Y_x^3).
$$
用相对于噪声的 Wick 幂得
$$
 T_{\tau,x}-\sigma_x=-\tfrac32\sigma_x :N_x^2:-\tfrac12 :N_x^3: .
$$
误差均值给定自旋为零，协方差为
$$
     \tfrac92\tau^2 G(z) C(z)^2+\tfrac32\tau^3 C(z)^3 .             \tag{5}
$$
由严格幂界绝对可和。事实上只需 $\sum |C|^3+\sum G C^2<\infty$。对无质量高斯自由场不能直接用 (5)。

## 只多用一站

令 $e$ 为第一坐标方向，$g=G(e)<1$，$a=-1/(2(1-g))$，其中严格不等号由有限能量。置
$$
 \begin{split}
 p_x(y)&=y_x+a(y_x^2-1)(y_x-y_{x+e}),\\
 T_{\tau,x}(y)&=p_x(y)
   -a\tau\{C(0)(y_x-y_{x+e})+2(C(0)-C(e))y_x\}.
 \end{split}                                                        \tag{6}
$$
这是对 $p_x$ 作高斯去卷积。用 $\nabla_e u_x=u_x-u_{x+e}$，按噪声的 Wick 次数展开
$$
 \begin{split}
 T_{\tau,x}(Y)-\sigma_x
   &=\sqrt\tau\,H_1(x)+\tau H_2(x)+\tau^{3/2}H_3(x),\\
 H_1(x)&=\frac{\sigma_x\sigma_{x+e}-g}{1-g}\eta_x,\\
 H_2(x)&=a\{(\nabla_e\sigma_x):\eta_x^2:
                   +2\sigma_x:\eta_x\nabla_e\eta_x:\},\\
 H_3(x)&=a:\eta_x^2\nabla_e\eta_x: .
 \end{split}                                                        \tag{7}
$$
确实 $p_x(\sigma)=\sigma_x$，在任一自旋构形上它沿第二站的导数为零，沿首站的导数为 $(\sigma_x\sigma_{x+e}-g)/(1-g)$。故一次项在自旋下平均也消失。不同次数的误差在给定自旋后互相正交。

用 $r=1+|x|$。格 Green 函数满足 $|C(x)|\lesssim r^{-1}$ 和 $|\nabla_e C(x)|\lesssim r^{-2}$。例如取原点附近 $|k|\asymp l$ 的光滑二幂分解，$\lambda^{-1}$ 和 $(1-e^{ik\cdot e})\lambda^{-1}$ 在该片的 $j$ 阶导数分别至多 $C_j l^{-2-j},C_j l^{-1-j}$。分部积分再求和即得，远离零的部分光滑。各次误差的协方差满足
$$
 \begin{aligned}
 |E H_1(0)H_1(x)|&\lesssim r^{-3-2\epsilon},\\
 |E H_2(0)H_2(x)|&\lesssim r^{-3-\epsilon},\\
 |E H_3(0)H_3(x)|&\lesssim r^{-4}.
 \end{aligned}                                                       \tag{8}
$$
第一行用 Lebowitz 四点上盖，将两枚中心化近邻自旋积的协方差以两项交叉二点乘积控制，再乘一份 $C(x)$。第二行用零场二点与两个高斯配对，格差直接展开。第三行每项都含一条有差分的高斯配对，其余两条按 $O(r^{-1})$ 估计即可。于是 (2) 成立。用卷积的二次范数上盖与条件均值的最小方差性得 (3)。

## 后验协方差的符号

对任意有限报告集 $A$，$C_{AA}^{-1}$ 的非对角元非正。无质量高斯自由场情形，$C$ 是暂留最近邻游走 Green 核的常数倍。$C=G+sI$ 情形用 [t13s 的精确游走表示 (1)–(2)](../20261211-tangent-uniqueness/rigidity/walk.md) 在 $s\ge t_0$ 的结论。两者都可写成 $c\sum_{n\ge0}P^n$。每次访问 $A$ 后，记录下一次在严格较晚时间访问 $A$ 的落点，未回返给缺失质量。该转移矩阵 $P_A$ 次随机，$C_{AA}=c\sum_{n\ge0}P_A^n$，即得断言。

报告把先验乘以
$$
 \exp\{(\sigma_A^\top C_{AA}^{-1}Y_A
             -\sigma_A^\top C_{AA}^{-1}\sigma_A/2)/\tau\}
$$
再归一。因此保留铁磁性，实场任意。可先在有限自由宿主上用 FKG，再取极限。让 $A$ 递增穷尽，用有界鞅收敛得到全报告的条件协方差逐项非负。取 $f$ 为大立方的归一化指示使 $\sum_x f_x^2=1$，由 (3) 与 Fatou 得 (4)。

## 范围

(2)–(4) 是对任意 $R$ 的原格估计。令 $A_R^2=\operatorname{Var}\sum_x \psi(x/R)\sigma_x$，$\psi(x)=e^{-|x|^2}$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$。由 $A_R^2\asymp R^3\chi_R$，在 $\tau^3=o(\chi_R)$ 时用 $T_{\tau,x}$ 替换 $\sigma_x$，归一化后在任一固定 Schwartz 窗的均方误差趋零。不能只据此推出不同 $R$ 的场律相同。

此前 [有色噪声与点芽](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/work/colored-noise-orbit.md) 处理连续场中有色背景下的区分。这里在原格使用 $\sigma_x^2=1$，允许增长噪声；两者的观测和极限次序不同。
