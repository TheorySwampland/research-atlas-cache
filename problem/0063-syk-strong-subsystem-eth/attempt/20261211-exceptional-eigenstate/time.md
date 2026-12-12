# 复高斯延拓与任意时间的转移估计

**结论**　对真实独立高斯四次 SYK，在物理频率 $\sqrt N(\lambda_j-\lambda_i)$ 下，四次方向平均的跃迁测度在任意半宽 $\eta>0$ 的窗口内，取位置上确界后的期望至多为 $C(\eta+N^{-2})$。时间或频率宽度可以依赖 $N$，允许任意确定的 Hermitian 背景。下文给出纸面证明及其他固定阶的推论。此处平均了初态，尚未控制 [#63](../../problem.md) 中最坏的本征态。

## 设定与主估计

按[题面](source.md)取 $M=\binom N4$，$H(J)=\sum_\alpha J_\alpha V_\alpha$，$V_\alpha=\Gamma_\alpha/\sqrt M$，其中 $\alpha$ 遍历四元组。可在正宇称空间上计算，或取整个自旋空间。记所用维数为 $D$，$\tau=D^{-1}\operatorname{Tr}$。固定同一空间上的 Hermitian 矩阵 $B$，令

$$
 K(J)=\sqrt N(B+H(J)),\qquad U_t(J)=e^{itK(J)} .
$$

以 $\lambda_i$ 表示 $B+H(J)$ 的本征值，取任意正交归一本征基，记 $\omega_{ij}=\sqrt N(\lambda_j-\lambda_i)$。固定整数 $s\ge1$，在宇称块中要求 $s$ 为偶数。置

$$
 T^{(s)}_{ij}=\binom Ns^{-1}\sum_{|S|=s}|(\Gamma_S)_{ij}|^2,\qquad
 \sigma_s=\frac1D\sum_{i,j}T^{(s)}_{ij}\delta_{\omega_{ij}},\qquad
 F_s(t)=\int e^{it\omega}\,d\sigma_s(\omega).
$$

$\sigma_s$ 是样本依赖的对称概率测度。按相同能量分组即可见它与简并处的基底选择无关。记 $a_s=\min(1,s/4)$，则

$$
 \boxed{\quad
 \mathbb E_J\sup_{x\in\mathbb R}\sigma_s([x-\eta,x+\eta])
 \le C_s(\eta+N^{-2})^{a_s},\qquad \eta>0 .
 \quad}
\tag{1}
$$

同时

$$
 \boxed{\quad
 \mathbb E_J\int_{-T}^T |F_4(t)|\,dt\le C(1+T/N^2),\qquad T>0 .
 \quad}
\tag{2}
$$

常数与背景 $B$ 无关。固定一个四次坐标单项式 $A$，当 $B=0$ 时，由四元组置换对称性，(1) 也控制 $D^{-1}\sum_{|\omega_{ij}-x|\le\eta}|A_{ij}|^2$ 的期望，其中 $x$ 可确定或由能谱决定。推广至其余允许阶同理。对单个坐标，此论证没有把位置上确界移进期望。

## 延拓的增长

令 $\Pi_k$ 为实标准高斯空间中总 Hermite 阶数 $k$ 的正交投影，逐矩阵元作用。写

$$
 p_k(t)=\mathbb E\,\tau|(\Pi_k U_t)(J)|^2,\qquad |X|^2=X^\ast X.
$$

由实轴酉性 $\sum_k p_k(t)=1$。取独立同分布的实高斯向量 $g$ 和任意 $b>0$，置
$Z=\sqrt{1+b^2}\,J+i b g$。其不带共轭的协方差为单位阵，带共轭的协方差为 $(1+2b^2)I$。由此得到

$$
 \boxed{\quad
 \sum_{k\ge0}(1+2b^2)^k p_k(t)=\mathbb E\,\tau|U_t(Z)|^2 .
 \quad}
\tag{3}
$$

具体地，概率论归一化的多元 Hermite 多项式 $\mathrm{He}_\alpha$ 满足

$$
 \mathbb E\,\overline{\mathrm{He}_\alpha(Z)}\,\mathrm{He}_\beta(Z)
 =\mathbf1_{\alpha=\beta}\alpha!(1+2b^2)^{|\alpha|}.
$$

对两份生成函数 $\exp(u\cdot\overline Z-u\cdot u/2)$ 和 $\exp(v\cdot Z-v\cdot v/2)$ 的积取期望，得 $\exp((1+2b^2)u\cdot v)$，比较系数即证。先对指数矩阵的 Taylor 多项式使用此式。固定 $N,t,b,B$，这些多项式在实、复两种输入下均在平方均值中收敛，因算符范数受 $\exp(C(1+\|J\|+\|g\|))$ 控制。将同一恒等式用于多项式之差可知，加权 Hermite 系数在相应平方和空间中为 Cauchy 列，逐阶极限由实输入收敛确定。这证明 (3)。

沿指数演化求向量模平方的导数，实 Hermitian 部分消失，于是

$$
 \|U_t(Z)\|_{\rm op}\le
 \exp\left(b|t|\sqrt N\,\|H(g)\|_{\rm op}\right).
\tag{4}
$$

这个估计不要求背景、实部和虚部互相对易。

## 四次范数的指数矩

令 $L(g)=\|H(g)\|_{\rm op}$。由 Wick 配对和酉单项式乘积的迹界，对任意 $r\ge1$，

$$
 \mathbb E\operatorname{Tr}H(g)^{2r}\le D(2r-1)!! .
$$

每个配对有 $M^r$ 种赋值，抵消系数 $M^{-r}$。取 $r=N$ 得 $\mathbb E L\le C\sqrt N$。更重要的是，有统一的欧氏 Lipschitz 界

$$
 |L(g)-L(g')|\le C N^{-1}\|g-g'\|_2 .
\tag{5}
$$

事实上 [purity.md (23)](purity.md) 中取全部 $N$ 个方向和 $t_i=N^{-1/2}$，得到每个单位向量 $\psi$ 都有
$\sum_{|S|=4}|\langle\psi,\Gamma_S\psi\rangle|^2\le\sqrt{\mathrm e}\,N^2$。若在全空间上，先做宇称平均不改变这些量。代入 Hermitian 算符范数的变分式和 Cauchy–Schwarz 即得 (5)。

因此对 $u\ge0$，

$$
 \mathbb E e^{uL}\le\exp(Cu\sqrt N+C u^2/N^2).
\tag{6}
$$

可直接用独立副本 $\widetilde g$ 验证。由 Jensen 不等式，中心化的指数矩至多是 $L(g)-L(\widetilde g)$ 的指数矩。沿 $g_\theta=g\cos\theta+\widetilde g\sin\theta$ 在 $[0,\pi/2]$ 上积分导数，再把指数用 Jensen 移到平均内。给定 $g_\theta$，速度仍为独立标准高斯，用 (5) 控制导数的条件指数矩即可。对非光滑范数可先卷积平滑，保持同一 Lipschitz 常数再取极限。

由 (3)、(4)、(6) 得

$$
 \sum_{k\ge0}(1+2b^2)^k p_k(t)
 \le\exp(C b N|t|+C b^2 t^2/N).
\tag{7}
$$

特别取 $b=1$，对概率权 $p_k$ 用 Jensen 不等式，得到

$$
 \sum_k k p_k(t)\le C(N|t|+t^2/N).
\tag{8}
$$

## 从高斯导数到频率

高斯 Hermite 导数公式给 $\sum_k k p_k(t)=\sum_\alpha\mathbb E\tau|\partial_\alpha U_t(J)|^2$。也可对 Taylor 多项式逐项验证，导数列在平方均值中收敛，理由同 (3)。Duhamel 公式在本征基中为

$$
 (\partial_\alpha U_t)_{ij}
 =it\sqrt N\,e^{it\sqrt N\lambda_i}(V_\alpha)_{ij}
   \int_0^1 e^{it u\omega_{ij}}\,du .
$$

记 $\operatorname{sinc}x=\sin(x)/x$，在零点取一。于是

$$
 \sum_k k p_k(t)=Nt^2\,
  \mathbb E\int\operatorname{sinc}^2(t\omega/2)\,d\sigma_4(\omega).
$$

结合 (8)，对所有 $T>0$，

$$
 \mathbb E\int\operatorname{sinc}^2(T\omega/2)\,d\sigma_4(\omega)
 \le C(T^{-1}+N^{-2}).
\tag{9}
$$

这一步对角和非对角都保留。特别是令 $T\to\infty$，由有界收敛只能得到 $\mathbb E\sigma_4(\{0\})\le C/N^2$。

## 任意频率中心

由 [compression.md](compression.md) 的对易对合表示，置 $\mathsf K=\sum_i\gamma_i\otimes\overline{\gamma_i}$，$P_s(x)=e_s(x)/\binom Ns$ 用 [projection.md](projection.md) 的初等对称式。以 $U_t/\sqrt D$ 向量化后的单位向量在 $\mathsf K$ 上的谱测度记为 $\rho_t$，宇称块矩阵先在另一块补零。则

$$
 F_s(t)=\tau\left(U_t^\ast\binom Ns^{-1}
              \sum_{|S|=s}\Gamma_S U_t\Gamma_S\right)
       =\int P_s(x)\,d\rho_t(x).
$$

由四次式及固定阶递推界，在 $|x|\le N$ 上有

$$
 P_4(x)+C_0/N^2\ge c\big((x/N)^4+N^{-2}\big),\qquad
 |P_s(x)|\le C_s\big(P_4(x)+C_0/N^2\big)^{a_s}.
$$

第一式把负的 $x^2/N^3$ 项用任意小常数倍的 $x^4/N^4$ 加常数倍的 $N^{-2}$ 吸收即可。第二式用 $|P_s(x)|\le C_s((|x|+\sqrt N)/N)^s$，且 $|x|/N\le1$。故逐样本

$$
 |F_s(t)|\le C_s(F_4(t)+C_0/N^2)^{a_s}.
\tag{10}
$$

取三角概率核 $q_T(t)=T^{-1}(1-|t|/T)_+$，其傅里叶变换为 $\operatorname{sinc}^2(T\omega/2)$。由 (9)、(10) 和凹性，

$$
 \mathbb E\sup_x\int\operatorname{sinc}^2(T(\omega-x)/2)\,d\sigma_s(\omega)
 \le\mathbb E\int q_T(t)|F_s(t)|\,dt
 \le C_s(T^{-1}+N^{-2})^{a_s}.
$$

取 $T=1/\eta$，在半宽 $\eta$ 的窗口中核有绝对正常数下界，得到 (1)。取 $s=4$ 并用 $q_{2T}\ge1/(4T)$ 于 $[-T,T]$，得到 (2)。

## 背景一致估计的限制

若允许任意确定的背景，(9) 中 $N^{-2}$ 的阶一般不能改小。例如取正宇称计算基下对角的 $B$，相邻对角值间隔 $N^4$。在 $\|H\|\le N^2$ 上各本征值离相应对角值至多 $N^2$，把本征方程投向其余计算基方向得到相应本征向量的正交分量范数至多 $N^2/(N^4-N^2)$。这事件的概率趋一。全部 $\binom{N/2}{2}$ 个 $Z_aZ_b$ 类型的四次单项式在这些本征向量上的对角元绝对值均为 $1-o(1)$。所以 $\sigma_4(\{0\})$ 至少为 $(1-o(1))\binom{N/2}{2}/M$。此例只说明需要用到无偏置模型的额外结构，并未给出 $B=0$ 情形的反例。
