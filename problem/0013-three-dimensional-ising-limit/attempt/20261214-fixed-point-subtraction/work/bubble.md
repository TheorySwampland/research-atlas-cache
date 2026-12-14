# 把三种配对并列后留下四个自由端点

**结论**　只用[本地 v3][v3] 的有限图引理与二点估计，就能在该稿自己选出的记录半径上给 [Huang 定理 1.2][huang] 的逐点及四窗下界。再用[全尺度平方泡 (1)][full]，可在任意尺度、任意形状得到
$$
 \boxed{\quad J(x_1,x_2,x_3,x_4)\asymp
       \min_{ij|kl}G(x_i,x_j)G(x_k,x_l).\quad}                       \tag{1}
$$
这里 $G$ 为题定临界二点，$J=-\kappa_4/2$。这给[全形状稿 (1) 首行与 (2)][shape]的短证明，绕开热通道、切线与应力。该稿关于热余量的另外几行不在此推导之内。依赖各原稿的候选结果，新增拼接未作 Lean 核验。

## 1　有限图中不先平均端点

在有限零场铁磁图上固定四个带编号的站，允许重合。对三个配对 $\pi=ij|kl$ 都取 $i=1$，记 $T_\pi$ 为两次独立试验的乘积权。第一次为源 $x_i x_j$ 和一份真空，第二次为源 $x_k x_l$ 和一份真空。源电流未归一，试验总质量分别为 $G_{ij},G_{kl}$。记 $V_z$ 为两试验的标记簇都访问 $z$，$H$ 为第一份有源电流中 $x_1$ 的簇遇到第二次试验的标记簇。定义
$$
 \begin{aligned}
 L_{ij}(z,w)&=[z,w\in K_{x_i}]_{x_i x_j,\varnothing},\\
 a_i(z)&=G(x_i,z),\qquad
 H_{ij}(z,w)=a_i(z)a_j(w)+a_i(w)a_j(z).
 \end{aligned}
$$
$H_{ij}$ 与事件 $H$ 分开使用。由 v3 的[双访问、增添真空与两个可选伙伴][switch]三条引理，
$$
 \begin{aligned}
 0\le L_{ij}(z,w)&\le G(z,w)H_{ij}(z,w),\\
 T_\pi(H)&\le 2J(x_1,x_2,x_3,x_4),\\
 2\prod_i a_i(z)&\le\sum_\pi T_\pi(H\cap V_z).
 \end{aligned}                                                       \tag{2}
$$
重点在最后一行。保证有两个可选伙伴时，端点逐个保持不动就行。取三份试验空间的不交并，配重 $T_\pi$，对 $b_z\ge0$ 写 $N=\sum_z b_z1_{V_z}$。于是
$$
 \begin{aligned}
 4\left(\sum_z b_z\prod_i a_i(z)\right)^2
 &\le \left(\sum_\pi T_\pi(H)\right)\left(\sum_\pi T_\pi(N^2)\right)\\
 &\le 6J\sum_{ij|kl}\sum_{z,w}b_z b_w L_{ij}(z,w)L_{kl}(z,w).
 \end{aligned}                                                       \tag{3}
$$
代入 (2) 首行得到
$$
 \boxed{\quad
 \left(\sum_z b_z\prod_i a_i(z)\right)^2
 \le \tfrac32 J
 \sum_{ij|kl}\sum_{z,w}b_z b_w G(z,w)^2 H_{ij}(z,w)H_{kl}(z,w).
 \quad}                                                               \tag{4}
$$
系数 $3/2$ 大于 Huang 式 (15) 的 $(1+1/\sqrt 3)/3$。两式都有三个配对。把四端换成任意四份非负有限权的自旋和也成立，对 (4) 开方求和再用 Cauchy–Schwarz 即可。取固定有限支撑后可由自由耗尽传到无限体积。全过程不需要无限图连通事件收敛。

**另一条核对**　只要下文的量级，可从 Huang 式 (13) 独立推出。取 $b(u,v)=b_u1_{u=v}$，用 $J(x_2,u,x_3,u)=a_2(u)a_3(u)$，即得系数一、只含 $12|34,13|24$ 的 (4)。在指定的 [Lean 版本][lean] 对应任意站的声明为 **transport_sites_inf**。这里不把该声明扩充成对临界模型的无条件闭合证明。

## 2　记录半径上直接得到所有四窗

记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$q(R)=G(0,Re_1)$，$\chi_R=\sum_{Q_R}G(0,x)$，$B_R=\sum_{Q_R}G(0,x)^2$。使用最大范数。在有限观测盒 $U$ 上若各 $a_i(z)\asymp u_i>0$，取 $b=1_U$，(4) 直接给出
$$
 J\gtrsim\frac{|U|^2\prod_i u_i}{\sum_{z,w\in U}G(z,w)^2}.             \tag{5}
$$
只需 v3 的[二半径比较][scale]和[记录泡界 (33)][record]。前者给同倍率可比、$G(0,x)\asymp q(|x|)$ 与 $\chi_R\asymp R^3q(R)$，后者在 $\lambda=3+\delta$ 记录处给 $B_R\lesssim R^3q(R)^2$。若四个标记的直径至多 $KR$，取
$$
 U=x_1+\lceil(K+3)R\rceil e_1+Q_{\lfloor R/4\rfloor}.
$$
到四标的距离都与 $R$ 可比，常数可依赖 $K$。分母至多 $|U|B_R$，所以
$$
                 J\gtrsim_K q(R)^2\asymp(\chi_R/R^3)^2 .             \tag{6}
$$
这里 $R$ 可取 v3 的每枚上述记录。若需要二进半径，把 $R$ 向下取到相邻二幂，二点比较和 $B$ 单调性保留泡界，也直接保留 (6)。不要求两篇原稿挑中同一条列。

任取四个固定的非零、非负连续紧支撑测试 $f_i$，$F_i(x)=f_i(x/R)$。每个 $\sum_x F_i(x)\gtrsim_{f_i}R^3$。合并支撑只有固定直径，因而
$$
             \frac{2J(F_1,F_2,F_3,F_4)}{(R^3\chi_R)^2}
             \gtrsim_{f_1,\ldots,f_4}1.                              \tag{7}
$$
允许相交，特别有分离窗。还可对四个非负 Schwartz 窗各截取一小块，再用 $J\ge0$。由 v3 的[参考单位 (34)][unit]，其归一化只差有统一上下界的因子。沿 v3 已抽出的同一条场律与混合矩收敛列，极限中所有这些四窗同时有严格负的联合第四累积量。这里加强的是 v3 比较段落所说的分离窗量词。该推论在稿中需要另加上面的推导。

## 3　另加全尺度泡界得到 (1)

若调用[全尺度平方泡 (1)][full]，(6)–(7) 对每个充分大的 $R$ 都成立。实半径先取整，直径常数稍放宽，测试仍在固定小盒有下盖。也可用[滑动幂 (1)][slide]，由 $q(s)/q(R)\lesssim(R/s)^{2\gamma}$，$\gamma<3/4$，分二进壳求和，公比为 $2^{-(3-4\gamma)}$。

在四标互异时选最近一对为 $1,2$，令
$$
 |x_1-x_2|\le a=|x_1-x_3|\le b=|x_1-x_4|.
$$
取 $U=x_1\pm4ae_1+Q_{\lfloor a/4\rfloor}$，符号与 $x_4-x_1$ 的第一坐标相反，零时任选。到前三标的距离皆与 $a$ 可比。到第四标的距离至少 $4a-\lfloor a/4\rfloor$，当 $b\ge 10a$ 时再用三角不等式下盖，总与 $b$ 可比。将 (5) 的分母上盖为 $|U|B_a$，得
$$
       J\gtrsim q(a)q(b).
$$
另一方面，若 $|x_1-x_2|\le b/2$，则 $|x_2-x_4|\ge b/2$。否则由最近对的选取，同样有 $|x_2-x_4|\ge b/2$。因此由换源
$$
 J\le\min_{ij|kl}G_{ij}G_{kl}\le G_{13}G_{24}\lesssim q(a)q(b).
$$
重根时 $J(x,z,y,z)=G(x,z)G(y,z)$，右侧本身是一个配对乘积，再用换源上盖即有等号。故 (1) 成立。

**量词**　这里没有声称 v3 已包含全尺度平方泡，也没有用这一论证得到一般有限磁化率模型的 Huang 显式常数。即使 (1) 在每一个尺度成立，它仍允许四点无量纲比在两个正常数之间随尺度变化。

[v3]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex
[switch]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L381-L494
[scale]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L755-L766
[record]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L1386-L1404
[unit]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L1411-L1429
[shape]: ../../20261213-bridge-entropy/work/jlshape.md
[full]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[slide]: ../../20261211-conformal-locality/field/base.md
[huang]: https://hexagonmath.org/2612.01421v1
[lean]: https://github.com/tzu-chen/ising-fourth-cumulant/blob/96841832012377d913a7efc64ff3b40469050c57/lean/HigherVoa/Ising/SpinSums.lean#L136-L146
