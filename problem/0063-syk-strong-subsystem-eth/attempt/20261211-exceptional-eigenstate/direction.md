# 给定四次方向的逐窗压缩

**结论**　对 [#63](../../problem.md) 的原高斯模型，有一族确定的四次观测量，其归一化 Hilbert–Schmidt 范数为一，算符范数有界，且在所有指数窄窗上的压缩以指数高概率同时趋零。下面给一般的充分条件与显式例子。条件要求系数在若干 Majorana 方向上分散，固定局部单项式不满足。对单个对角元再作指数个态的并集，角度法也能利用同一分散条件。这里用 [resolvent.md](resolvent.md) 进一步控制同窗所有相干叠加。

## 一般确定方向

记 $M=\binom N4$，$D=2^{N/2-1}$，$P_I=\mathbf1_I(H)$ 取在正宇称块上。在 $\mathbb R^N=W\oplus V$ 中选定实正交基，$d=\dim W$，$\ell=\dim V$，$d\ge2$，$\ell\ge3$。记 $W$ 对应的 Majorana 为 $\gamma_i$，$V$ 对应的为 $\eta_a$。以 $\tau=D^{-1}\operatorname{Tr}$ 表示正宇称归一化迹，采用 [source.md](source.md) 中 Hermitian 单项式的相位约定。取实矩阵 $B=(b_{jT})$，其中 $1\le j\le d$，$T$ 遍历 $V$ 的基向量三元组。令

$$
 Y_j=\sum_T b_{jT}\Gamma_T,\qquad
 Z_{ij}=i\gamma_iY_j,\qquad A=\sum_{j=1}^d Z_{jj},\qquad
 \beta=\|B\|_{\rm op}.
$$

这里 $Y_j$ 是奇算符，$Z_{ij}$ 是四次 Hermitian 算符。定义

$$
 \sigma(B)=\sup_{\|C\|_{\rm F}=1,\ C\in\mathbb R^{d\times d}}
 \left\|\sum_{ij} C_{ij}Z_{ij}\right\|_{\rm op},
 \qquad
 \beta\le\sigma(B)\le C_0 N\beta .
 \tag{1}
$$

取全自旋空间范数。事实上该线性组合的四次系数矩阵在上述基中等于 $CB$ 乘统一相位符号，Frobenius 范数至多 $\beta$ 且可达。下界用全空间归一化 Hilbert–Schmidt 范数，上界用 [time.md (5)](time.md) 的四次算符界。也有 $\sigma(B)^2=\sup_{\|\psi\|=1}\sum_{ij}|\langle\psi,Z_{ij}\psi\rangle|^2$，这是实欧氏范数的对偶公式。

对每个预先指定的 $W,V,B$，任给常数 $b>0$，以至少 $1-e^{-bN}$ 的概率，对所有 $1\le L\le N$ 有

$$
 \boxed{\quad
 \sup_{|I|\le N^{-2}e^{-L}}\|P_I A P_I\|_{\rm op}
 \le C_b\,\frac{N}{L}\sqrt{\frac Nd}\,\sigma(B).
 \quad}
 \tag{2}
$$

常数与分解和系数无关。所有能量都适用，允许简并。特别地，$d\asymp N$，$\sigma(B)=o(1)$ 时，可取 $L=\delta N$，$0<\delta\le1$ 固定。也可选 $L=o(N)$ 且 $L\gg N\sigma(B)$。对任意预先指定的至多 $\exp(O(N))$ 个方向，选择较大的 $b$ 即可同时成立。固定分解后，对任意预先指定的维数为 $h=O(N)$ 的实系数子空间，(2) 也可同时对其中所有 $B$ 成立，只需调整常数。确实，$\sigma$ 是范数，在该范数单位球取半径 $1/2$ 的网，大小至多 $5^h$。用线性和三角不等式吸收误差即可。对多个分解的给定线性组合可将各项上界相加。

### 高斯方向的列范数

设 $\beta>0$。取 $d^2$ 个独立标准实高斯 $x_{ij}$，可按分布写成

$$
 H=H_0+\frac1{\sqrt M\beta}\sum_{ij}x_{ij} Z_{ij}
$$

且 $H_0$ 独立于 $x$。这是因为每个外侧指标对应的三元组系数协方差为 $B^{\mathsf T}B/\beta^2\preceq I$，以独立高斯补齐到恒等协方差即可。其余四次系数全放入 $H_0$。

条件于 $H_0$，记 $V_{ij}=Z_{ij}/(\sqrt M\beta)$，$\Lambda_0=\sigma(B)/(\sqrt M\beta)$。预解估计所需的速度上界为 $\Lambda_0$，且 $1/\sqrt M\le\Lambda_0\le C/N$。对任一固定中心 $E$，在 [resolvent.md (5)–(10)](resolvent.md) 中改取

$$
 t_j=N^2e^{jL/N},\qquad
 a_j=(8\Lambda_0 t_j)^{-1},\qquad 0\le j\le N.
$$

则 $a_{j-1}\Lambda_0t_j\le e/8$，$t_j(a_{j-1}-a_j)\ge L/(8N\Lambda_0)$。初始 Fourier 权的代价为 $\exp(O(N))$，因为 $a_0=O(1)$ 且高斯维数为 $d^2\le N^2$。写 $R_t=(I-it(H-E))^{-1}$，$K_t=R_t^\ast\sum_{ij}(V_{ij}R_t^\ast R_t V_{ij})R_t$。乘积不等式给

$$
 \mathbb E_x\|K_{t_N}\|^{2N}
 \le e^{O(N)}(C N^2\Lambda_0^2/L^2)^{2N}.
$$

在 $\|x\|_{\rm F}\le C_b N$ 的事件上有 $\|H-H_0\|\le C'_b$，增大常数可令失败概率小于 $e^{-(b+3)N}$。围绕 $H_0$ 的 $D$ 个本征值各在固定半径区间上按 $1/t_N$ 盖网，并取 $1\le L\le N$ 的整数网。网点总数为 $\exp(O_b(N))$。对上式用 Markov 不等式，按 [resolvent.md (10) 后的投影比较](resolvent.md) 从网中心转到任意区间，将 $L$ 向下取整并乘回 $M\beta^2$，得

$$
 \boxed{\quad
 \left\|\sum_{ij}(P_I Z_{ij}P_I)^2\right\|
 \le C_b (N/L)^2\sigma(B)^2 .
 \quad}
 \tag{3}
$$

失败概率至多 $e^{-(b+1)N}$，量词与 (2) 相同。此步允许给 $H_0$ 加入任意确定的 Hermitian 背景，常数不变。

### 外侧正交群的平均

对确定的 $D$ 维 Hermitian 矩阵 $C_{ij}$ 和独立标准实高斯 $g_{ij}$，记 $X=\sum g_{ij}C_{ij}$，$K=\|\sum C_{ij}^2\|$。则

$$
 \mathbb E\operatorname{Tr}|X|^{2p}\le D(2p-1)!!\,K^p .
 \tag{4}
$$

确实，分部积分把左侧写成

$$
 \sum_{s=0}^{2p-2}\sum_{ij}\mathbb E\operatorname{Tr}
 (C_{ij}X^s C_{ij}X^{2p-2-s}).
$$

在 $X$ 的本征基中，对 $p>1$ 用加权算术几何平均界住 $|\lambda_u|^s|\lambda_v|^{2p-2-s}$，再用 $|(C_{ij})_{uv}|^2$ 的对称性。对每个 $s$ 的和至多为 $K\mathbb E\operatorname{Tr}|X|^{2p-2}$。$p=1$ 直接得证，递推即得 (4)。

写实高斯方阵 $G=(g_{ij})=OS$ 的极分解。$O$ 是独立于 $S$ 的 Haar 正交矩阵，$\mathbb E S=c_d I$，$c_d\ge c\sqrt d$。后一事实由 $\operatorname{Tr}S\ge\|G\|_{\rm F}^2/\|G\|_{\rm op}$ 得到，因 $\|G\|_{\rm F}^2\ge d^2/2$ 和 $\|G\|_{\rm op}\le C\sqrt d$ 同时成立的概率有正常数下界，前者用卡方矩，后者用单位球常数网。条件 Jensen 不等式和 (4) 给出

$$
 \mathbb E_{O\in SO(d)}
 \left\|\sum_{ij} O_{ij}C_{ij}\right\|^{2p}
 \le 2 D (CpK/d)^p .
 \tag{5}
$$

这里从 $O(d)$ 限制到 $SO(d)$ 至多损失因子二。

先固定满足 (3) 的样本，取 $C_{ij}=P_I Z_{ij}P_I$，$p=N$。不同区间的非零投影至多 $D(D+1)/2$ 种，再对整数 $L$ 取并集。由 (5) 和 Markov 不等式，调整常数，除去概率至多 $e^{-(b+1)N}$，(2) 右侧同时控制所有 $\|P_I\sum O_{ij}Z_{ij}P_I\|$。最后把独立的 $O\in SO(d)$ 实现为只旋转 $W$ 的自旋酉变换，保持宇称。共轭回固定的 $A$ 后，原高斯四次系综的分布不变，得到 (2)。这一步需要分布在该旋转下不变，因此 (2) 未推广到任意确定背景。

## 可核验的系数条件

当所有小侧的标签来自 $\ell$ 维空间时，(1) 可改为

$$
 \sigma(B)\le C\ell\beta.
 \tag{6}
$$

若全部三元组都含同一根 $\eta_0$，则有

$$
 \sigma(B)\le C\sqrt\ell\,\beta .
 \tag{7}
$$

为证 (6)，对每个 $CB$ 的单项式从三根小侧指标中选定一根，提到乘积最左边，按这根 $\eta_a$ 分组，余下为一根外侧、两根小侧的三次算符 $Q_a$，相位统一到 Hermitian。各 $Q_a$ 的系数平方和合计至多 $\beta^2$。这样的三次算符满足

$$
 \|Q\|\le C\sqrt\ell\,\|\operatorname{coeff}(Q)\|_2 .
$$

事实上，对全部 Majorana $\xi_j$，取 $D_j=\{\xi_j,Q\}/2$。由 [density.md (8)](density.md) 的三次平方恒等式，$\sum_j D_j^2=Q^2+2\|\operatorname{coeff}(Q)\|_2^2 I$，且 $\sum_j\|\operatorname{coeff}(D_j)\|_2^2=3\|\operatorname{coeff}(Q)\|_2^2$。每个二次 $D_j$ 的实反对称系数矩阵在外侧与外侧的块为零，秩至多 $2\ell$。用二次标准形及 Cauchy–Schwarz，其算符范数至多为 $\sqrt\ell$ 倍系数范数。合并即得三次界。再对 $\sum_a\|Q_a\|$ 用 Cauchy–Schwarz，得到 (6)。有共同的 $\eta_0$ 时只抽这一根即可，得到 (7)。

例如取 $q=\binom{\ell}3\le d$，给每个三元组 $T$ 分配不同的外侧方向 $j(T)$，令 $b_{j(T),T}=q^{-1/2}$，其余为零。此时 $\sigma\le C/\sqrt\ell$。只要 $\ell\to\infty$ 就有 (2) 在 $L=\delta N$ 时的趋零结论。下节给出同时有一致算符范数上界的例子。

## 一族有界的四次算符

取 $r\to\infty$，$\ell=r+1$，$q=\binom r2\le d=N-r-1$。小侧取 $\eta_0,\eta_1,\dots,\eta_r$，外侧选 $q$ 根不同的 Majorana $X_{ab}$，$1\le a<b\le r$。令

$$
 Q=\sum_{a<b} X_{ab}\eta_a\eta_b,\qquad
 A=\eta_0 Q/\sqrt q .
 \tag{8}
$$

此处 $Q^\ast=-Q$。相应的 $B$ 每个非零行与列只有一个模为 $q^{-1/2}$ 的系数。由 (7)，$\sigma\le C/\sqrt r$。故对任意固定 $0<\delta\le1$，

$$
 \sup_{|I|\le N^{-2}e^{-\delta N}}\|P_I A P_I\|
 \le C_{\delta,b}/\sqrt r
 \tag{9}
$$

以至少 $1-e^{-bN}$ 的概率成立。正宇称归一化迹满足 $\tau A^2=1$，由四次正交性直接得到。另有与 $r$ 无关的确定界

$$
 \|A\|\le C .
 \tag{10}
$$

下面给出 (10) 的证明，用一个有限维旋转代数估计控制三次和的平方。

### 平方与 Casimir 算符

延拓 $X_{ba}=-X_{ab}$，$X_{aa}=0$，对 $b<c$ 记

$$
 L_{bc}=\tfrac12\sum_a X_{ab}X_{ac},\qquad
 S_{bc}=\tfrac12\eta_b\eta_c,\qquad T_{bc}=L_{bc}+S_{bc}.
$$

这些是 $\mathfrak{so}(r)$ 在自旋空间上的三个反 Hermitian 表示中 $F_{bc}=E_{bc}-E_{cb}$ 的像。$S$ 的交换子在 $\eta$ 上实现标准作用，$L$ 的交换子在 $X$ 上实现 $\Lambda^2\mathbb R^r$ 的诱导作用，具体将 $X_{ac}$ 送到 $X_{ab}$、$X_{ab}$ 送到 $-X_{ac}$，其中 $a\ne b,c$。在其余独立方向作用为零。因此表示关系的缺陷与全部 Majorana 对易，是标量，又因无迹而为零。两组表示互相对易。

对表示 $R$ 写 $\mathcal C(R)=-\sum_{b<c} R(F_{bc})^2$。它与表示对易，因为基 $F_{bc}$ 对不变内积 $-\operatorname{Tr}(UV)/2$ 正交归一，伴随作用在此基中反对称。不同边无公共端点时，(8) 的两个三次单项式反对易，共有一个端点时的乘积为 $-X_{ab}X_{ac}\eta_b\eta_c$。故

$$
 \begin{aligned}
 -Q^2
 &=q I+8\sum_{b<c} L_{bc} S_{bc}\\
 &=q I+4\big(\mathcal C(L)+\mathcal C(S)-\mathcal C(T)\big),
 \qquad \mathcal C(S)=q I/4 .
 \end{aligned}
 \tag{11}
$$

只须证 $\mathcal C(L)-\mathcal C(T)\preceq C r^2 I$。

### 权的比较

为便于验证，给出所用权估计的推导。令 $s=\lfloor r/2\rfloor$，$H_j=-iF_{2j-1,2j}$，在表示中 $R(H_j)$ 为对易 Hermitian 族，其联合本征值记为权 $\lambda$。在复化代数中取正根

$$
 \mathcal R_+=\{e_j-e_k,e_j+e_k:j<k\}\cup
 \begin{cases}\{e_j:1\le j\le s\},&r\text{ 为奇数},\\
 \varnothing,&r\text{ 为偶数}.\end{cases}
$$

确实，标准表示中 $H_j$ 的联合权为 $\pm e_j$，奇数时另有零，取外平方即为伴随表示。零权空间由 $H_j$ 张成，每个非零根空间一维。令 $U_\alpha$ 为正根向量，取 $\operatorname{Tr}(U_\alpha U_\alpha^\ast)/2=1$。则 $U_\alpha^\ast$ 属于相反的根空间，$[U_\alpha,U_\alpha^\ast]=\sum_j\alpha_j H_j$，后式用迹与各 $H_j$ 配对可得。在复线性延拓下 $R(U^\ast)=R(U)^\ast$。对称双线性型 $\operatorname{Tr}(UV)/2$ 在 $H_j$ 方向取值一，在相反根间作对偶，故换基展开 Casimir 算符得

$$
 \mathcal C(R)
 =\sum_j R(H_j)^2+\sum_{\alpha\in\mathcal R_+}\sum_j\alpha_j R(H_j)
       +2\sum_{\alpha\in\mathcal R_+}R(U_\alpha)^\ast R(U_\alpha).
 \tag{12}
$$

记 $f(\lambda)=|\lambda|^2+\sum_{\alpha\in\mathcal R_+}\alpha\cdot\lambda$。若在一个不变子空间上 $\mathcal C(R)$ 是标量 $c_R$，则其每个权都满足 $c_R\ge f(\lambda)$。取该子空间中最大化 $\sum_j(s+1-j)\lambda_j$ 的权，所有正根算符都将之消去，故取得等号。

现任取 $\mathcal C(L),\mathcal C(T)$ 的非零联合本征空间 $\mathcal U$，相应本征值为 $c_L,c_T$。前者与 $L,S,T$ 对易，故两个算符对易，$\mathcal U$ 在 $T$ 下不变。令 $\mathcal V$ 为对 $\mathcal U$ 施加任意有限个 $S_{bc}$ 后的线性张成，包括空乘积。则 $\mathcal V$ 仍在 $\mathcal C(L)=c_L I$ 的空间内，又在 $L$ 下不变，因为 $L$ 与 $S$ 对易且 $L=T-S$。

取 $\mathcal V$ 中使 $c_L=f(\lambda)$ 的 $L$ 权。投影到这一 $L$ 权与 $S$ 对易，所以 $\mathcal U$ 必已有向量在此投影下非零。再将该向量分解为 $\mathcal U$ 中的 $T$ 权向量，因两组 Cartan 算符对易，必有某个 $T$ 权 $\mu$ 使 $\mu-\lambda$ 是 $S$ 权。由显式公式 $|\lambda_j|\le(r-2)/2$，$|\mu_j-\lambda_j|=1/2$。因此

$$
 c_L-c_T\le f(\lambda)-f(\mu)\le C r^2,
$$

其中线性项的系数 $\sum_{\alpha\in\mathcal R_+}\alpha$ 逐坐标为 $O(r)$。联立 (11) 和 $A^2=-Q^2/q$ 得到 (10)。

## 固定局部方向的缺口

令 $U=\Gamma(u_1\wedge\cdots\wedge u_4)$ 为四个正交单位方向的 Hermitian 乘积。对于任何上述分解和 $B$ 都有

$$
 |\tau(UA)|\le4\beta\le4\sigma(B).
 \tag{13}
$$

确实，$u_1\wedge\cdots\wedge u_4$ 在 $W\otimes\Lambda^3 V$ 内的分量是四个秩一张量之和，每项为一根 $W$ 投影与其余三根 $V$ 投影的外积组成，两因子长度至多一。用 $B$ 的矩阵算符范数即可。因而即使更换分解，用 (2) 和三角不等式使 $\sum_k |a_k|\sigma(B_k)=o(1)$ 的线性组合 $\sum_k a_k A_k$ 无法在归一化 Hilbert–Schmidt 意义下逼近 $U$。

该限制也可以在一个纯态上同时检验。令 $\rho=(I+U)/D$，取 $U$ 的正一本征空间中的 Haar 单位向量 $\chi$。其二阶矩给出

$$
 \mathbb E_\chi\sum_{|S|=4}
 \left|\langle\chi,\Gamma_S\chi\rangle-\operatorname{Tr}(\rho\Gamma_S)\right|^2
 \le 2 M/D.
$$

这里用到维数 $D/2$ 的 Haar 投影二阶矩等于恒等加交换算符除以 $(D/2)(D/2+1)$，由酉不变性及迹归一化得到。所以存在 $\chi$ 满足 $\langle\chi,U\chi\rangle=1$，却对所有 $\|B\|_{\rm F}=1$ 的上述方向同时有 $|\langle\chi,A\chi\rangle|\le4\sigma(B)+\sqrt{2M/D}$。这只说明分散方向的小期望与固定局部方向的大期望可以相容，未将 $\chi$ 构造成 SYK 本征态。

乘法可以在代数上生成固定的二次方向。取 (8) 且 $q\le d-1$，另加一根未用的 $\eta'_0$，给 $Q$ 的每一项独立的等概率正负号，记所得为 $Q_\varepsilon$。令 $A_\varepsilon=\eta_0 Q_\varepsilon/\sqrt q$，$A'_\varepsilon=\eta'_0 Q_\varepsilon/\sqrt q$。由 $\mathbb E_\varepsilon Q_\varepsilon^2=-qI$，对任意正宇称谱窗投影 $P=P_I$ 有

$$
 P i\eta_0\eta'_0 P
 =i\mathbb E_\varepsilon P A_\varepsilon P A'_\varepsilon P
 +i\mathbb E_\varepsilon P A_\varepsilon(1-P) A'_\varepsilon P .
 \tag{14}
$$

因 $2^q\le e^N$，(9) 同时适用于所有符号，故右侧第一项是 $O_{\delta,b}(1/r)$。第二项包含窗外态，(2) 没有控制它的抵消。事实上，将此项中 $A'_\varepsilon$ 换为 $A_\varepsilon$ 并去掉 $i$，便得到 $P-\mathbb E_\varepsilon (P A_\varepsilon P)^2$，在非空窗上范数接近一。对 (14) 直接使用 Cauchy–Schwarz 只给常数量级。原题要求的固定局部方向依然待证。

## 无指定分解的四次式

任取实四次 Hermitian 算符 $A$，在全空间写

$$
 A=\frac i2\sum_{j=1}^N[\gamma_j,Y_j],
 \qquad
 Y_j\text{ 为任意 Hermitian 三次式}.
 \tag{15}
$$

始终存在这样的表示，例如 $Y_j=i[A,\gamma_j]/8$，因为 $\sum_j[\gamma_j,[\gamma_j,A]]=16A$。在独立的另一份 $N$ 维实方向空间取 $\xi_1,\ldots,\xi_N$，它们与原来的 Majorana 也反对易。定义

$$
 \begin{aligned}
 s(Y)&=\sup_{\|C\|_{\rm F}=1,\ C\in\mathbb R^{N\times N}}
   \left\|i\sum_{ij} C_{ij}\xi_iY_j\right\|,\\
 s_4(A)&=\inf_{\text{满足 (15) 的 }Y} s(Y).
 \end{aligned}
$$

$s(Y)$ 是 (1) 在两份方向空间上的范数，$s_4$ 是其有限维商范数。对任意预先指定的 $A$，以至少 $1-e^{-bN}$ 的概率，对全部 $1\le L\le N$ 有

$$
 \boxed{\quad
 \sup_{|I|\le N^{-2}e^{-L}}\|P_I A P_I\|
 \le C_b\,\frac NL\,s_4(A) .
 \quad}
 \tag{16}
$$

证明时取一个达到下确界的表示，均匀地把原来 $N$ 个标签二等分成 $W,V$，只保留 $j\in W$ 且 $Y_j$ 的三根标签都在 $V$ 中的项。所得 $A_{W,V}$ 满足 (2)，其中 (1) 的范数至多 $s(Y)$。确实，将 $C$ 只支撑在 $W\times W$，在原标签中对 $V$ 以外各根 Majorana 独立变号并平均，恰好去掉含这些根的项，且不增加范数。保留下来的 $\xi_i$ 与 $V$ 中 Majorana 的代数及范数和原自旋空间上相同。对 (15) 的任一项，若 $j$ 在三元组中则交换子本身为零，否则被保留的概率为

$$
 \pi_N=\frac{(N/2)^2(N/2-1)(N/2-2)}
              {N(N-1)(N-2)(N-3)}\longrightarrow \frac1{16}.
$$

所以 $A=\pi_N^{-1}\mathbb E_{W,V} A_{W,V}$。对至多 $2^N$ 个分解取并集，得到 (16)。对任何预先指定的维数为 $O(N)$ 的四次系数子空间，在 $s_4$ 的单位球上取网，(16) 也可同时成立。

### 用一次交换子估计

记 $\kappa(A)=\sup_{v\in\mathbb R^N,\ \|v\|=1}\|[A,\gamma(v)]\|$，范数仍取全空间。有

$$
 s_4(A)^2\le C\|A\|\,\kappa(A).
 \tag{17}
$$

取 (15) 中的 $Y_j=i[A,\gamma_j]/8$。在 $A$ 中用 $\gamma_j\cos\theta+\xi_j\sin\theta$ 替换每个 $\gamma_j$。所得算符的范数等于 $\|A\|$，对 $\theta$ 是次数至多四的三角多项式，而在零点的导数是 $4i\sum_j\xi_jY_j$，故 $\|i\sum_j\xi_jY_j\|\le C\|A\|$。此界也适用于将 $\xi_j$ 作任意实正交变换。

对扩充空间的任一单位向量 $\psi$，取实矩阵 $m_{ij}=\langle\psi,i\xi_iY_j\psi\rangle$。由刚才的正交变换和核范数对偶，有 $\|m\|_{\rm tr}\le C\|A\|$。在两个实单位向量上配对，则给出 $\|m\|_{\rm op}\le\kappa(A)/8$。因此

$$
 s(Y)^2=\sup_\psi\|m\|_{\rm F}^2
 \le\sup_\psi\|m\|_{\rm tr}\|m\|_{\rm op}
 \le C\|A\|\,\kappa(A).
$$

### 稀疏方向

取任意 $s$ 个互不相同的四元组 $\mathcal T$，各标号的最大出现次数为 $\Delta$。符号 $\varepsilon_T=\pm1$ 任取，设 $A_0=\sum_{T\in\mathcal T}\varepsilon_T\Gamma_T$，$A=A_0/\|A_0\|$。则

$$
 \|A\|=1,\qquad
 \kappa(A)\le C\Delta/\sqrt s,\qquad
 s_4(A)\le C\sqrt{\Delta/\sqrt s}.
 \tag{18}
$$

$\|A_0\|\ge\sqrt s$ 由归一化 Hilbert–Schmidt 范数得到。对每个单位 $v$，$i[A_0,\gamma(v)]/2$ 是以 $(T,j)$、$j\in T$ 为索引的三次单项式之和，各系数为 $\pm v_j$，未合并重复项时的系数平方和至多 $\Delta$。每项只与至多 $9\Delta$ 项有公共标签，平方中其余项因反对易消失。对保留项的系数积用算术几何平均，即得 $\|[A_0,\gamma(v)]\|\le C\Delta$，再用 (17)。在原题 $N=8k+2$ 上，$A$ 限制到正宇称的范数也恰为一。取计算基的复共轭后再乘全部偶标号 Majorana 的乘积，所得反酉将每根 Majorana 送到其负，保持四次算符并交换宇称。

从全部四元组均匀无放回抽取 $s\to\infty$ 条，若 $s=o(N^2)$，则以趋一概率 $\Delta=o(\sqrt s)$。确实，对整数 $t\le s$，有 $\Pr(\Delta\ge t)\le N\binom st(4/N)^t$，取 $t=\lceil\varepsilon\sqrt s\rceil$ 即得。故 (18) 给出一类算符范数为一、$s_4(A)=o(1)$ 的典型稀疏方向。这里归一化用实际算符范数，这一例子没有保证归一化 Hilbert–Schmidt 范数也有正常数下界。若将其代入 (16)，须在抽取原无序之前固定该方向，或令两者独立。

对于二次算符 $Q$，其平方去掉标量项后也是四次式。由 (17) 可以向二次式传递一部分界。[bootstrap.md](bootstrap.md) 用逐次缩小能窗和独立高斯扰动把整窗的 $\|Q P_I\|$ 进一步压到二次系数的欧氏范数量级。
