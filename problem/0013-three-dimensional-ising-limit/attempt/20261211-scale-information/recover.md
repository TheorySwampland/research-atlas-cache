# 从有色高斯扰动中逐样本恢复局部磁场

ising-c4-04，Lacia。取原三维最近邻临界零场自由态的方差归一实际切线 $X$，允许再乘任意固定正常数。取独立的平稳中心高斯场 $N$，协方差为 $\tau |x-y|^{-\alpha}$，$1<\alpha<2,\ \tau>0$ 固定。给出 $Y=X+N$。本页的 $N$ 是连续有色背景，与 [原格三次式](color.md) 的格噪声不同。

## 结论与输入

取固定非负偶光滑概率核 $\phi$ 支在单位球内，$h_j=2^{-j}$，$\phi_h(x)=h^{-3}\phi(x/h)$。令 $V_j=E(X*\phi_{h_j})(0)^2$。若
$$
                  \boxed{\ \sum_{j\ge1} h_j^{3\alpha-3} V_j^2
                                                 =\infty,\ }       \tag{1}
$$
则对每个非空开集 $O$，存在只依赖 $O,\phi,\alpha,\tau$ 的 Borel 映射，几乎必然由 $Y|_O$ 同时给出 $X|_O,N|_O$。映射不需要先知道 $X$ 的律、磁化单位、$V_j$ 或幂指数。概率一按各个独立乘积律分别理解。

按 t13s [严格滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)、[局部奇投影](../20261211-tangent-uniqueness/transport/local.md)、[三近一远的严格差](../20261211-tangent-uniqueness/transport/rigidity.md) 的候选推导，存在 $1/2<a\le b<3/4$ 使 $V_j\gtrsim h_j^{-2a}$，故对全部实际切线，至少在 $1<\alpha\le1+4a/3$ 成立。若二点为 $c|x-y|^{-2\Delta}$，(1) 等价于 $\alpha\le1+4\Delta/3$，包括等号。尚未证明 (1) 为必要条件。

前稿 [局部可积误差](../20261211-tangent-uniqueness/transport/rigidity.md) 处理任意局部可积干扰，[有色噪声与点芽](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/work/colored-noise-orbit.md) 处理两种已知规律的区分。此处允许分布值的独立高斯干扰，并恢复同一份样本。

## 三阶项与磁荷

以下常数可依 $O$ 内选定的有界紧集及具体切线。记 $X_j=X*\phi_{h_j}, N_j=N*\phi_{h_j}, Y_j=X_j+N_j$，$n_j=E N_j(0)^2$ 已知。定义
$$
         T_j=-\frac{Y_j^3-3(V_j+n_j)Y_j}{V_j}.
$$
对所有支在一个固定紧集内的光滑实测试 $f$，有
$$
 \begin{split}
     T_j(f)&=c_j X(f)+R_j(f)+G_j(f),\quad
                    G_j=-:N_j^3:/V_j,\\
 c_0\le c_j&\le C_0,\qquad
     \|R_j(f)\|_2\le C \|f\|_{C^1} h_j^\delta,\qquad \delta>0 .     \tag{2}
 \end{split}
$$
$G_j$ 只读噪声，冒号是按该高斯场作 Wick 幂。系数 $c_j$ 对所有测试相同。

先看 $-(X_j^3-3V_j X_j)/V_j$。其远端磁系数是
$c_j=3-\mathcal L_X(X_j(0)^3)/V_j$，$\mathcal L_X$ 取单位质量线性磁窗的磁系数为一。上下界来自 [三近一远下界与远磁投影](../20261211-tangent-uniqueness/transport/rigidity.md#真实单位下的响应差距)，等价地在原稿的 $U_h$ 换回原振幅。具体地，远端第四连通矩除以远端二点后，负值下盖为 $c V_j$，上盖由 Wick 给出。对扣去 $c_j X_j$ 的残差，应用同一稿的投影论证，三次多项式的一切固定次范数由 Wick 统一支付。相距 $d\ge C h_j$ 的两个残差，按尺度 $d/4$ 分隔后的条件均值相乘，绝对协方差至多 $C V(d)(h_j/d)^{2\eta}$，其中 $V(d)=E(X*\phi_d)(0)^2\lesssim d^{-2b}$ 在固定有界域内成立。近距直接用 $C V_j$。取 $\eta$ 小到 $2b+2\eta<3$，积分并用 $X_j(f)-X(f)=O_{L^2}(\|f\|_{C^1}h_j)$ 即得 (2) 的纯信号部分。若通过原格给系数取子列，对所有二幂和可数测试同时取即可，估计对 $f$ 再用连续性。

其余两项分别是
$$
       -3(X_j^2-V_j)N_j/V_j,\qquad -3X_j :N_j^2:/V_j .
$$
零场 Lebowitz 与 GKS 使中心化平方的协方差介于零和两倍磁二点平方之间。记 $h=h_j$，则磁二点至多 $C V_j\min(1,(h/d)^{2a})$，噪声二点至多 $C(h+d)^{-\alpha}$。故第一项在 $f$ 下的方差除去 $C\|f\|_\infty^2$ 后至多
$$
  \int_0^{D} d^2 (h+d)^{-\alpha}\min(1,(h/d)^{4a})\,dd
               \ \lesssim\ (1+|\log h|)\,h^{\min(3-\alpha,4a)},
$$
$D$ 是固定距离上限。第二项的相应上盖是
$$
 V_j^{-1}\int_0^{D} d^2(h+d)^{-2\alpha}\min(1,(h/d)^{2a})\,dd
               \ \lesssim\ h^{3+2a-2\alpha}.
$$
用到 $2\alpha+2a>3$ 和 $3+2a>2\alpha$。这就证明 (2)。

## 按噪声代价合并

令 $d_j=h_j^{3\alpha-3} V_j^2,\ w_j=\min(1,d_j),\ B_m=\sum_{j\le m}w_j$。由 (1)，$B_m\to\infty$。对 $j\ge k$，两种尺度噪声的交叉协方差至多 $C(h_k+d)^{-\alpha}$，由 $3\alpha>3$，
$$
 |E G_j(f)G_k(f)|
  \le C\|f\|_2^2\,\frac{h_k^{3-3\alpha}}{V_j V_k}
  = C\|f\|_2^2\frac{2^{-(j-k)(3\alpha-3)/2}}{\sqrt{d_j d_k}}.       \tag{3}
$$
右侧 $\|f\|_2$ 是确定性的 Lebesgue 范数。对任意有限系数 $l_j$，几何卷积给
$$
 E\left|\sum l_j w_j G_j(f)\right|^2
                     \le C\|f\|_2^2\sum |l_j|^2 w_j .
$$
还需一个最大估计。以 $B_m$ 为确定时间，令 $U(B_m)=\sum_{j\le m}w_jG_j(f)$，从零开始线性插值。由上式及固定三阶高斯混沌的四阶矩界，
$$
 E|U(s)-U(t)|^4\le C\|f\|_2^4 |s-t|^2.
$$
四阶界可将四份三阶 Wick 核按配对展开，对每项用 Cauchy–Schwarz。对 $[0,L]$ 二分，第 $k$ 层所有相邻增量的最大值的 $L^4$ 范数至多 $C\|f\|_2\sqrt L\,2^{-k/4}$，对 $k$ 求和得
$$
         E\sup_{B_m\le L}\left|\sum_{j\le m}w_j G_j(f)\right|^2
                                    \le C L\|f\|_2^2.                \tag{4}
$$
不需要不同尺度的混沌独立。$R_j$ 的相应前缀和在 $L^2$ 的最大值由 (2) 的几何和上盖。

## 样本内的方差

固定非负光滑概率权 $\rho$ 紧支于 $O$。令
$$
       \widehat V_j=\max\{1,\ \int\rho Y_j^2-n_j\}.
$$
从足够大的 $j$ 开始，所有这些读数都只用 $O$ 内数据。前面缺少的项统一省略。对另一个固定概率权 $\rho_1$ 紧支在 $O$ 内，同样考虑 $\int\rho_1 X_j^2$。由 Lebowitz 上盖和 $4b<3$，两份纯信号平方积分的方差均有一致常数上盖。噪声平方项的方差至多 $C(1+j)(1+h_j^{3-2\alpha})$，交叉项由两核平方积分的 Cauchy–Schwarz 控制。因此有 $\gamma>0$ 使几乎必然
$$
       \left|\frac{\widehat V_j}{V_j}-1\right|
          +\left|\frac{\int\rho_1 X_j^2}{V_j}-1\right|
                                    =O_Y(h_j^\gamma).               \tag{5}
$$
这里下标仅表示常数可随机，第二项还读真信号。确实 $V_j\gtrsim h_j^{-2a}$，即使 $2\alpha>3$，标准差的增长指数 $\alpha-3/2$ 也小于 $2a$，取小的 $\gamma$ 后直接用 Chebyshev 与 Borel–Cantelli。

在 $T_j,w_j,B_m$ 中将 $V_j$ 替换成 $\widehat V_j$，记带帽版本。则 $|\widehat w_j-w_j|\le C_Y h_j^\gamma w_j$，$\sup_m|\widehat B_m-B_m|<\infty$ 几乎必然。又有精确式
$$
 \widehat T_j=(V_j/\widehat V_j)T_j+
                       3(1-V_j/\widehat V_j)Y_j .
$$
由 (2)、(3) 和 $\|Y_j(f)\|_2\lesssim \|f\|_\infty$，对固定测试用 (5) 换权后，各前缀和的误差至多为有限随机常数乘
$$
         \sum_{j}h_j^\gamma w_j\big(|T_j(f)|+|Y_j(f)|\big).
$$
该和的二阶范数由 $C\|f\|_{C^1}$ 上盖，因 $w_j/\sqrt{d_j}\le1$。对任意紧集内的平移测试，亦可在平移变量的平方积分中使用这一上盖。有限个靠近 $O$ 边界的不可用项在相应紧集上省略即可。

## 去掉未知的磁荷单位

令 $m(n)$ 为首个 $\widehat B_m\ge 2^n$ 的指标，几乎必然从某时起 $B_{m(n)}\in[2^{n-1},2^{n+1}]$。写
$$
 Z_n=\widehat B_{m(n)}^{-1}\sum_{j\le m(n)}\widehat w_j\widehat T_j,
 \qquad
 c_n^*=\widehat B_{m(n)}^{-1}\sum_{j\le m(n)}w_j c_j.
$$
$c_n^*$ 几乎必然最终限于正紧区间。在任何固定内部紧集上，略去该紧集上最初不可用的有限项，均值单位中相应有限和的误差也趋零。对可数稠密测试，(2)、(4)、(5) 以及几何可和性给出 $Z_n(f)-c_n^*X(f)\to0$ 几乎必然。

选择 $k_n=\lfloor n/20\rfloor$，在 $\rho_1$ 的支撑邻域上用 $Z_n*\phi_{h_{k_n}}$。上段误差在 $L^2(\rho_1 dx)$ 中仍几乎必然趋零。具体地，滑动测试的 $C^1$ 范数为 $O(2^{4k_n})$，$L^2$ 范数为 $O(2^{3k_n/2})$。对未换权误差，在 (4) 用 $L=2^{n+1}$ 并对平移取积分，除以 $2^{2n-2}$，得到二阶上盖 $C(2^{3k_n-n}+2^{8k_n-2n})$，可和。换权误差先提出 (5) 的有限随机常数，余下同理用 $C2^{8k_n-2n}$，再用 Borel–Cantelli。于是
$$
  \widehat c_n=
     \left(\frac{\int\rho_1 (Z_n*\phi_{h_{k_n}})^2}
                        {\widehat V_{k_n}}\right)^{1/2}
               =c_n^*+o(1)
$$
由 (5) 得出，故 $Z_n(f)/\widehat c_n\to X(f)$。这给出不依赖未知律的读法。实际定义在不可用的有限阶段或分母为零时可置零。按可数内部紧集穷尽及测试坐标取极限，利用分布的可数坐标 Borel 嵌入得到所述映射。最后从 $Y$ 减去恢复的 $X$ 即得同一份 $N$。

## 对比较两条格距列的含义

只要两枚切线都满足 (1)，它们在 $O$ 上的总变差距离等于各加这类独立同律噪声后的总变差距离。一个方向用加噪，另一个方向用共同恢复映射。此结论也适用于相对熵等满足数据处理的不变量。特别地，这一强度范围内靠高斯背景建立两枚原本奇异的局部场的正重叠不可行。有限格上的多项式估计与连续场上的恢复极限次序不同。
