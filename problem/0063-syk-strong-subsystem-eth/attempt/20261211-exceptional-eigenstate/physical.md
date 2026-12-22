# 物理时间的定量极限与局部谱律

**结论**　对 [#63](../../problem.md) 的无偏置四次模型，固定阶退火动力学在物理时间 $|t|\le c_\epsilon\log N$ 上有 $O_\epsilon(N^{-1+\epsilon})$ 的误差。由此给出全位置的高斯局部谱律。带限平滑可取宽度 $C/(\sqrt N\log N)$，硬窗口允许任何满足 $h\sqrt N\log N\to\infty$ 的宽度。证明使用两个不同的平均。动力学中的行误差是对全部初态的平均平方，谱律中的平均是能窗计数。均未对所有单个本征态建立强 ETH。

## 记号

按[题面](source.md)取 $D=2^{N/2-1}$、$M=\binom N4$，$\tau=D^{-1}\operatorname{Tr}$ 在正宇称块计算，$\lambda_i$ 是 $H$ 的本征值。记 $\rho_N=D^{-1}\sum_i\delta_{\lambda_i}$，$\phi,\Phi$ 分别为标准正态密度、分布函数，$F_N$ 为 $\rho_N$ 的分布函数。把 $\sqrt N$ 放入频率，写

$$
 U_t=e^{it\sqrt N H},\qquad
 a_{N,s}(t)=\mathbb E\tau(\Gamma_S U_t\Gamma_S U_t^\ast),\qquad |S|=s .
$$

这里 $s$ 为固定正偶数，$\Gamma_S$ 为 Hermitian Clifford 单项式。复时间时用 $U_{-t}$ 代替 $U_t^\ast$。设 $\mu$ 为[旧单元的单根极限律](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/dynamical-limit.md)。按[曲率证明的动力学输入](curvature.md)，实时间上 $a_{N,s}(t)\to a_s(t)=\widehat\mu(t)^s$，其中 $\widehat\mu(t)=\int e^{itx}\,d\mu(x)$。

## 以维数插值延长动力学估计

对任意固定 $\epsilon>0$，存在 $c_\epsilon,C_\epsilon>0$，使

$$
 \boxed{\quad
 \sup_{|t|\le c_\epsilon\log N}|a_{N,s}(t)-a_s(t)|
 \le C_\epsilon N^{-1+\epsilon} .
 \quad}
\tag{1}
$$

常数也可依赖 $s$。关键是只对消去了许多阶 $1/N$ 误差的线性组合做解析延拓。

### 小时间上的全阶展开

令 $m_{N,2r}$ 为 $a_{N,s}$ 对应的频率偶矩。奇矩为零。旧稿的 Wick 路径界给出

$$
 \frac{m_{N,2r}}{(2r)!}\le
 \frac{[8(s+2r)]^r}{r!}\le C_s^r .
\tag{2}
$$

下面还要控制每个矩在维数倒数上的 Taylor 系数。展开 $2r$ 重对易子并作 Wick 配对。首次出现某个配对时，四元组必须碰到一个活跃指标，因而至多带来三个从未出现的指标。旧指标从起始的 $s$ 个和此前出现的所有指标中选，重复遇到同一配对时没有新选择。可先把每个四元组当作有序四元组，每对除以 $4!$。把新指标依首次出现次序编号，就得到与 $N$ 无关的有限模式。每对出现同一单项式两次，所得迹的相位只由交集模式决定，所有自由指标的赋值都给出同一符号。因此对 $N\ge s$，

$$
 m_{N,2r}=
 \left(\frac{24}{(N-1)(N-2)(N-3)}\right)^r
 \sum_{k=0}^{3r} c_{r,k}\,(N-s)_{\underline k},
\tag{3}
$$

其中下降阶乘计数新指标的单射赋值。即使把 $c_{r,k}$ 改成各模式贡献的绝对值之和，(2) 仍成立。事实上每次首次选取最多有 $(s+2r)4\binom N4/N$ 种无序四元组，因活跃支撑每步变动二、最终回到初始支撑。每个配对再付两个对易子的系数 $4$，配对数为 $(2r-1)!!$，得到 (2)。

对 $r\ge1$ 将 (3) 除以 $(2r)!$ 并写成 $z=1/N$ 的函数 $b_r(z)$。其分子各项含因子
$z^{3r-k}\prod_{l=0}^{k-1}(1-(s+l)z)$，分母的非恒定部分为 $\prod_{j=1}^3(1-jz)^r$。取 $R$ 为不小于 $8(s+3r)^2$ 的最小 $8k+2$ 型整数。在 $|z|=1/R$ 上，每个分子项的模与 $z=1/R$ 时之比至多 $\exp(C\sum_{l<k}(s+l)/R)\le C$，分母的模不小于正实点的值。故由 (2) 的绝对版本与 Cauchy 估计，

$$
 \sup_{|z|\le 1/R}|b_r(z)|\le C_s^r,\qquad
 |[z^j]b_r(z)|\le C_s^r(C_s r^2)^j .
$$

取前 $K$ 阶（次数 $0$ 到 $K-1$）代入 $z=1/N$ 时，余项至多
$C_s^r(C_s r^2/N)^K$。若 $R/N\le1/2$，直接估计几何尾。否则用 (2) 估计真实值，加上前 $K$ 项的绝对值并把 $K2^K$ 吸收到常数的 $K$ 次幂中。由此对充分小的固定 $\rho>0$，存在仅依赖于 $s$ 和阶数的解析函数 $A_j$，使任意 $K\ge1$ 有

$$
 \sup_{|t|\le\rho}
 \left|a_{N,s}(t)-\sum_{j=0}^{K-1}N^{-j}A_j(t)\right|
 \le(C_s K^2/N)^K .
\tag{4}
$$

这里在 $t$ 的复圆盘上使用 $a_{N,s}(t)=\sum_r(-1)^r b_r(1/N)t^{2r}$，$b_0=1$，并用 $\sum_{r\ge1}2^{-r}r^{2K}\le(CK^2)^K$。在此圆盘上 $A_0=a_s$。由 (2) 对正双曲余弦级数求和，所有 $a_{N,s}$ 及 $a_s$ 在固定复条带 $|\operatorname{Im}t|\le 4\rho$ 内有统一界，必要时再缩小 $\rho$。

### 插值节点与延拓

只需处理 $0<\epsilon<1$。取 $\alpha=\epsilon/2$，$\kappa=\alpha/6$，$K=\lfloor N^\kappa\rfloor$，$a=N^{-\alpha}$。用 $K$ 个辅助维数 $N_j$，各为离 $(aj^2)^{-1}$ 最近的 $8k+2$ 型整数，$1\le j\le K$。它们都趋于无穷且充分大时互异。令 $z_j=1/N_j$，$L_j$ 为这组节点的 Lagrange 基函数。则

$$
 \max_j|L_j(0)|\le C,\qquad
 \sum_j|L_j(1/N)-L_j(0)|\le \frac{CK}{Na}.
\tag{5}
$$

事实上，未取整的 $aj^2$ 节点在零点的权重绝对值为
$2(K!)^2/((K-j)!(K+j)!)\le2$。取整后 $|z_j-aj^2|\le C a^2j^4$。分母中两点差的相对误差至多 $Ca K^3/|j-l|$，故乘积的对数误差为 $O(aK^3\log(2K))=o(1)$，分子同样成立。最后
$L_j(1/N)/L_j(0)=\prod_{l\ne j}(1-1/(Nz_l))$ 与一相差至多 $C/(Na)$。

记 $P(z,t)=\sum_j L_j(z)a_{N_j,s}(t)$。在 $|t|\le\rho$，两个差
$P(0,t)-a_s(t)$ 及 $P(1/N,t)-a_{N,s}(t)$ 的模都至多为
$CK(C_s K^4 a)^K\le\exp(-c K\log N)$。这是因为 (4) 的前 $K$ 阶能由插值精确重建，且 $\max z_j\le 2aK^2$。在整个条带中两个差的模均至多为 $CK$。

对每个差沿实轴移动半径 $\rho$ 的圆盘，每步移动 $\rho$。以当前中心用半径 $\rho,2\rho,4\rho$ 的三圆定理，归一到全条带上界后，每步只把小量的指数减半。因此经过 $m$ 步，仍有
$CK\exp(-c\,2^{-m}K\log N)$ 的界。取 $c_\epsilon>0$ 使到 $c_\epsilon\log N$ 所需的步数满足 $2^m\le C N^{\kappa/2}$。由 (5)，两次插值在实轴上的差至多为 $CK/(Na)$，从而得到 (1)。

## 频率转移与局部平均

取
$T_{ij}=M^{-1}\sum_{|S|=4}|(\Gamma_S)_{ij}|^2$，
$\nu_i=\sum_j T_{ij}\delta_{\sqrt N(\lambda_j-\lambda_i)}$，$\nu=\mu^{*4}$。按 [curvature.md (3)](curvature.md) 前的迹恒等式，$G_t=M^{-1}\sum_S\Gamma_S U_t\Gamma_S U_t^\ast$ 的能量对角元等于 $\widehat\nu_i(t)$，而 $\mathbb E\tau(G_tG_t^\ast)=a_{N,8}(t)+O(N^{-1})$，误差只来自两个四元组相交。因此 $a_8=|a_4|^2$ 与 (1) 给出

$$
 \boxed{\quad
 \sup_{|t|\le c_\epsilon\log N}
 \mathbb E\,D^{-1}\sum_i
 |\widehat\nu_i(t)-a_4(t)|^2\le C_\epsilon N^{-1+\epsilon}.
 \quad}
\tag{6}
$$

这是平均行结果。由于 $T$ 的列和也为一，有精确关系

$$
 (1-a_4(t))\,\tau U_t
   =D^{-1}\sum_i e^{it\sqrt N\lambda_i}
                (\widehat\nu_i(t)-a_4(t)).
\tag{7}
$$

对固定 $b>0$，$1-a_4(t)$ 在 $|t|\ge b$ 上有正常数下界。由 [time.md (1)](time.md) 及 $\mathbb E\sigma_4\Rightarrow\nu$，$\nu$ 的区间质量至多为常数乘长度，故有有界密度，特别地其特征函数在无穷远趋零。非零点处若 $a_4=1$ 则该律支撑在离散格上，矛盾。由 (2) 的矩界，$a_4$ 的任意固定阶导数有界。

### 带限核

设 $K_0$ 是傅里叶变换光滑紧支撑的 Schwartz 函数，$K_h(x)=K_0(x/h)/h$。对任意固定 $0<\epsilon<1/4$，存在常数 $C$，使

$$
 \left\|\sup_{\substack{E\in\mathbb R\\h\ge C/(\sqrt N\log N)}}
 \left|\int K_h(E-x)\,(d\rho_N(x)-\phi(x)\,dx)\right|\right\|_{L^2(J)}
 \le C N^{-1/4+\epsilon}.
\tag{8}
$$

证明中可对 (6) 使用任意更小的正指数。傅里叶反演使用物理变量 $t$，谱的特征函数为 $\tau U_t$，高斯比较项为 $e^{-Nt^2/2}$，外因子为 $\sqrt N/(2\pi)$。取光滑截断 $\chi$，在 $|t|\le b/2$ 为零，在 $|t|\ge b$ 为一，$b$ 用 [window.md (1)](window.md) 的标量范围。低频部分 $1-\chi$ 由该估计和积分三角不等式给出 $O_{L^2}(N^{-1})$。高频中的高斯比较项指数小。

高频部分用 (7)，记
$$
 B_h(t)=\chi(t)\widehat K_0(h\sqrt N t)/(1-a_4(t)).
$$
傅里叶符号取使反演中出现 $e^{-it\sqrt N E}\tau U_t$ 的约定。$C$ 取足够大后，$B_h$ 支撑于 $|t|\le c_{\epsilon/2}\log N$，且若不恒为零，则 $h\sqrt N$ 有固定上界。故各固定阶导数有统一上界。问题归结为估计

$$
 \frac{\sqrt N}{D}\sum_i\int B_h(t)e^{it\sqrt N(\lambda_i-E)}
                        (\widehat\nu_i(t)-a_4(t))\,dt .
\tag{9}
$$

写 $L=N^{\epsilon/2}$。在 [density.md (3)](density.md) 的共同事件上，$|\sqrt N(\lambda_i-E)|\le L$ 的指标比例至多为 $C L/\sqrt N$，对所有 $E$ 同时成立。记
$Z(t)=D^{-1}\sum_i|\widehat\nu_i(t)-a_4(t)|^2$。
近端的绝对值对 $h,E$ 取上确界后仍至多为

$$
 C\sqrt N\sqrt{L/\sqrt N}
     \int_{|t|\le c_{\epsilon/2}\log N}\sqrt{Z(t)}\,dt .
$$

由 (6)，其 $L^2$ 范数至多为 $C N^{-1/4+\epsilon/2}\log N$。在坏事件上可用 $O(\sqrt N\log N)$ 的粗界。

远端使用 $|\int B_h(t)e^{ity}dt|\le C_m\log N\,(1+|y|)^{-m}$，由分部积分得到。将 $\widehat\nu_i-a_4$ 展开成两份测度的傅里叶变换，当转移频率模长不超过 $L/2$ 时，积分后的频率变量模长至少为 $L/2$。因此远端上确界至多是

$$
 C_m\sqrt N\log N
 \left[L^{-m}+D^{-1}\sum_i\nu_i\{|u|>L/2\}
                       +\nu\{|u|>L/2\}\right].
$$

后两项在期望中指数小于 $L$ 的任意逆幂，因 (2) 给统一的指数矩；它们又在 $[0,1]$ 内。取足够大的固定 $m$ 即证 (8)。

### 硬窗口

取 $K_0\ge0$、$\int K_0=1$，例如带限 Schwartz 函数的模平方归一化。取 $h_*=C/(\sqrt N\log N)$。在 [density.md (3)](density.md) 的粗窗界下还不足以直接恢复硬窗口，这里使用 [density.md (2)](density.md)。将区间指示函数与 $K_{h_*}$ 卷积时，两个端点分别在位移 $u$ 下改变的计数由半宽 $|u|$ 的区间质量控制。积分后误差至多 $C'(h_*+(\log N)N^{-5/2})$。高斯密度同样有 $O(h_*)$ 的误差。因此以趋一概率，对所有有界区间 $I$ 同时有

$$
 \boxed{\quad
 \left|\rho_N(I)-\int_I\phi(y)\,dy\right|
 \le \frac{C'}{\sqrt N\log N}+O_{\Pr}(N^{-1/4+\epsilon})|I|.
 \quad}
\tag{10}
$$

这里随机常数对所有区间共用。这个结论仍有能量平均，窗口内单个本征态的子系统误差没有由此估出。

## 分布函数与正曲率的定量推论

对分布函数也有

$$
 \left\|\sup_y |F_N(y)-\Phi(y)|\right\|_{L^2(J)}
 \le C/(\sqrt N\log N).
\tag{11}
$$

证明时先估 $(F_N-\Phi)*K_{h_*}$。这在 (8) 的傅里叶反演中多出因子 $1/(\pm\mathrm i t\sqrt N)$。低频部分的 $O(N^{-1})$ 估计仍成立，因为 [window.md (1)](window.md) 的误差至少含一次时间因子。高频部分离开零点，故在 (9) 的证明里可把 $B_h(t)$ 换成 $B_h(t)/(\pm\mathrm i t)$，并在结果中多得因子 $N^{-1/2}$。卷积后的上确界在平方均值中为 $O(N^{-3/4+\epsilon})$。用 [curvature.md (4)](curvature.md) 的单调性论证撤掉卷积，得到 (11)。

对 [curvature.md (2)](curvature.md) 的正测度
$\mathcal K_N=D^{-2}\sum_{i<j}(j-i)T_{ij}(\lambda_j-\lambda_i)^{-1}\delta_{\sqrt N(\lambda_j-\lambda_i)}$
有

$$
 \boxed{\quad
 \mathbb E\sup_{x\in\mathbb R}\mathcal K_N([x-\eta,x+\eta])
 \le C(\eta+1/\log N),\qquad \eta>0 .
 \quad}
\tag{12}
$$

先取 $1\le T\le c_\epsilon\log N$。考虑整个测试族
$f(u)=\int_{-T}^T b(t)(1-\cos(tu))\,dt$，
其中 $b$ 为实可积函数，$|b(t)|\le2q_T(t)$，$q_T(t)=T^{-1}(1-|t|/T)_+$。$f$ 是偶函数且 $f(0)=0$。设 $g_f(u)=f(u)/u$，连续补零。由 $g_f(u)=\int b(t)\int_0^t\sin(vu)\,dv\,dt$ 和 (6)，

$$
 \mathbb E D^{-1}\sum_i\sup_f|\nu_i(g_f)|^2
 \le C T^2 N^{-1+\epsilon}.
$$

确实，可统一以上界 $2\int_{-T}^T|\widehat\nu_i(v)-a_4(v)|\,dv$ 控制每个绝对值。用 $F_N(\lambda_j)-F_N(\lambda_i)=(j-i)/D$，以 $\Phi$ 取代 $F_N$ 时，$\mathcal K_N(f)$ 中的误差由指标交换恰为

$$
 -\frac{\sqrt N}{D}\sum_i (F_N-\Phi)(\lambda_i)\,\nu_i(g_f).
$$

所以由 (11) 和 Cauchy–Schwarz，误差上确界的期望为 $O(T N^{-1/2+\epsilon/2}/\log N)$。将 $\Phi$ 的分差换成 $\phi(\lambda_i)$，误差至多为 $C D^{-1}\sum_{ij}T_{ij}|\lambda_j-\lambda_i|$，其期望由 (2) 的二阶矩界控制在 $O(N^{-1/2})$。剩余项为 $(2D)^{-1}\sum_i\phi(\lambda_i)\nu_i(f)$。以 $2\int q_T(t)|\widehat\nu_i(t)-a_4(t)|\,dt$ 同时控制全族 $|\nu_i(f)-\nu(f)|$，再用 (6)、(11) 处理行平均和 $\phi$ 的平均，得

$$
 \mathbb E\sup_f\left|\mathcal K_N(f)-\frac{\nu(f)}{4\sqrt\pi}\right|
 \le C_\epsilon N^{-1/2+\epsilon}.
\tag{13}
$$

这里对 $b$ 的上确界可限制到可数稠密子集。另有
$\mathbb E\mathcal K_N(1)=1/(4\sqrt\pi)+O(N^{-1/4})$。
在 [curvature.md (6)](curvature.md) 中先把能量截到 $[-N^{1/4},N^{1/4}]$，用 (11) 控制截断后的绝对差积分，截尾误差由二阶矩控制即可。

取 $k_T(u)=\operatorname{sinc}^2(Tu/2)$，其傅里叶表示用三角概率核 $q_T(t)=T^{-1}(1-|t|/T)_+$。由于 $1-k_T$ 属于上述测试族且 $\nu$ 有有界密度，(13) 给
$\mathbb E\mathcal K_N(k_T)\le C/T$。
对任意 $x$，函数

$$
 f_x(u)=\tfrac12(k_T(u-x)+k_T(u+x))-k_T(x)k_T(u)
$$

也在该族内，取 $b(t)=q_T(t)(k_T(x)-\cos(tx))$ 即可。由 $\sup_x|\nu(f_x)|\le C/T$，得到 $\mathbb E\sup_x\mathcal K_N(k_T(\cdot-x))\le C/T$。取 $T=\min(c_\epsilon\log N,1/\eta)$ 就得 (12)，$\eta>1$ 直接用总质量。

特别地，在 [projection.md (4)](projection.md) 中可允许 $\delta_N D^2=o(N^2\log N)$。事实上用 (12) 取 $\eta=\sqrt N\,\delta_N$，该文 (5) 左边的期望至多 $C\delta_N D^2/\log N=o(N^2)$，其余论证不变。秩差 $j-i$ 和归一化 $D^{-2}$ 仍然存在，这没有证明 [bending.md (6)](bending.md) 的目标。
