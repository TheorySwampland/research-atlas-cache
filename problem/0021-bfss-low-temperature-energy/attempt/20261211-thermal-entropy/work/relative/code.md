# 用有限组辅助块分离矩形交织

这里把辅助块写成 $B$，与[检测矩阵](scale.md)的局部记号无关。设 $p,q,\theta,s$ 如该文，且
$$
 L=\lceil 4\log_2(e/\theta)\rceil,\qquad q=L m_0 .
$$
可要求 $p$ 足够大。证明存在至多 $2^L$ 个 Hermitian 三元组 $B^\alpha$，每个作用在 $\mathbb C^q$，满足
$$
 \max_i\|B_i^\alpha\|\le C s^{10},\qquad
 \left(\sum_{i=1}^3\|[B_i^\alpha,T]\|_2^2\right)^{1/2}
 \ge 4s^4\|T\|_2\quad(\operatorname{Tr}T=0).
\tag{1}
$$
对任何 $p$ 阶 Hermitian 三元组 $X$，至少半数的 $\alpha$ 满足
$$
 \delta_\alpha(X)=\inf_{\|Z\|_2=1}
 \left(\sum_{i=1}^3\|X_i Z-ZB_i^\alpha\|_2^2\right)^{1/2}
 \ \ge\ 4s^4,\qquad Z\in M_{p,q}(\mathbb C).
\tag{2}
$$
这里 $X$ 的范数可以任意大。结论的用途是用前三方向给辅助块定位，并在这三个方向留下两个完整的矩形法向自由度。

## 固定维数的一组扩张矩阵

对 $m_0$ 阶矩阵有四个 Hermitian 收缩 $H_1,\ldots,H_4$ 和绝对常数 $c>0$ 使
$$
 \sum_{i=1}^4\|[H_i,T]\|_2^2\ge c\|T\|_2^2
 \qquad(\operatorname{Tr}T=0).
\tag{3}
$$
给出存在性证明。先取四个独立的 Hermitian 高斯，实 HS 坐标方差 $1/m_0$。球面网和单个二次型的高斯尾给四者的算符范数同时 $\le C$ 的概率至少 $3/4$。对固定秩 $1\le k\le m_0/2$ 的投影 $P$，四个矩形块 $(I-P)H_iP$ 共含 $8k(m_0-k)$ 个独立实高斯坐标，方差 $1/(2m_0)$。其总 HS 范数小于 $2\epsilon\sqrt{k}$ 的概率至多 $(C'\epsilon)^{8k(m_0-k)}$，由最大密度乘球体积得出。在先前算符范数界下，把 $k$ 标架以算符范数网格 $c'\epsilon$ 替换，总 HS 误差至多 $\epsilon\sqrt{k}$，因为投影差秩至多 $2k$。网大小至多 $(C''/\epsilon)^{2k m_0}$。选绝对小的 $\epsilon$，对所有 $k$ 求和后仍留下正概率。再统一缩放为收缩。

在任意 Hermitian $T$ 的本征基上取 $w_{ab}=\sum_i |(H_i)_{ab}|^2$，行和至多四，每个半数以下的割外流至少为其大小的固定正倍。由[层集证明](../bulk-mixing.md#谱隙的剩余问题)，将 $w/4$ 的对角元补到行和一，即得 (3)。一般复 $T$ 取 Hermitian 实部、虚部，两者的能量相加。$m_0=1$ 的断言自然成立。

## 时钟和符号

在 $\mathbb C^L\otimes\mathbb C^{m_0}$ 上，以 $S$ 表示只在第一个因子上的向前循环移位，以 $D$ 表示对角相位 $e^{2\pi i j/L}$，$1\le j\le L$。取 Hermitian 对数 $e^{\mathrm i A_1}=S,\ e^{\mathrm i A_2}=D$，范数至多 $\pi$。对所有 $\alpha\in\{-1,1\}^L$ 定义第三个矩阵
$$
 A_3^\alpha=\bigoplus_{j=1}^L(\alpha_j I+H_j/4),
 \qquad H_j=0\quad(j>4).
$$
以下简写 $A^\alpha=(A_1,A_2,A_3^\alpha)$。若 $T$ 无迹，三个对易子总 HS 范数为 $\epsilon$，则
$$
 \|T\|_2\le C L^{3/2}\epsilon.
\tag{4}
$$
确实 Duhamel 公式先把 $[S,T],[D,T]$ 控制在 $\epsilon$，再对 $S^aD^b$，$0\le a,b<L$ 的共轭平均。它恰为 $I_L\otimes T_0$，$T_0$ 无迹，差在 HS 中至多 $2L\epsilon$。于是第三对易子换成这个平均后至多 $CL\epsilon$，按 (3) 得 $\|T_0\|_2\le CL\epsilon$，给出 (4)。

## 读取符号的维数限制

先不缩放。固定任意 Hermitian 三元组 $X$。若存在 $\|Z\|_2=1$ 使三对矩形误差的总 HS 范数不超过 $\epsilon$，便有
$$
 \left\||Z|-I_q/\sqrt q\right\|_2\le C L^{3/2}\epsilon.
\tag{5}
$$
对 $Z$ 取自伴膨胀 $\begin{pmatrix}0&Z\\Z^*&0\end{pmatrix}$，与 $\operatorname{diag}(X_i,A_i^\alpha)$ 取对易子。前者作标量绝对值函数不会增大对易子的 HS 范数，在其本征基上直接比较。压到第二块并用 (4)，得 $|Z|$ 距其标量均值 $\le C L^{3/2}\epsilon$。由 $\||Z|\|_2=1$ 和迹非负，把该均值换成 $I_q/\sqrt q$ 至多再花同一误差。因 $p\ge q$，可将极分解补为等距 $V$，所以 $\|Z-V/\sqrt q\|_2$ 也有该界。

令 $P_+$、$P_-$ 分别为 $X_3$ 非负谱、负谱的投影，$U=e^{\mathrm i X_1}$。对应 $A_3^\alpha$ 的符号投影记为 $Q_\pm^\alpha$。有
$$
 \|UZ-Z S\|_2\le\epsilon,\qquad
 \|P_\pm Z-ZQ_\pm^\alpha\|_2\le 2\epsilon .
$$
第一式用 Duhamel。第二式在左右各自的本征基上观察，符号不同时两个本征值至少相距 $3/4$。令 $E_1$ 为首时钟格嵌入，置
$$
 M_\alpha=P_{\alpha_L}U P_{\alpha_{L-1}}U\cdots U P_{\alpha_1}.
$$
右边时钟从第一格逐次移位，每个符号投影恰好保留当前格。用上述两式望远镜并用所有因子的收缩性，有
$$
 \|M_\alpha Z E_1-Z S^{L-1}E_1\|_2\le 3 L\epsilon .
$$
由 (5) 在两端换成 $V/\sqrt q$，可知当 $\epsilon\le c_0 L^{-3}$ 时，
$$
 \|M_\alpha V E_1\|_2\ge \sqrt{m_0}/2,\qquad
 \operatorname{Tr}(M_\alpha^* M_\alpha)\ge m_0/4 .
$$
此处 $V$ 可随 $\alpha$ 变，$M_\alpha$ 的定义只用同一 $X$。另一方面 $\sum_\alpha M_\alpha^* M_\alpha=I_p$，逐次求和即得。因此有近交织的符号串至多 $4p/m_0\le8L/\theta$ 个，少于 $2^{L-1}$。

取 $B^\alpha=s^{10} A^\alpha$。将以上结论作用于 $X/s^{10}$ 后放大，由 $L=O(s^{1/4})$ 得到 (1) 和 (2)，只需取 $\theta$ 足够小。

## 分割

$\delta_\alpha(X)$ 在 HS 度量中为一阶 Lipschitz 函数，常数一。取 $u_\alpha$ 在 $\delta_\alpha\le 2s^4$ 为零、在 $\delta_\alpha\ge4s^4$ 为一，之间线性，定义
$$
 a_\alpha(X)=u_\alpha\left(\sum_\zeta u_\zeta^2\right)^{-1/2}.
$$
这些标量共轭不变，$\sum a_\alpha^2=1$，由分母下界有 $\sum|\nabla a_\alpha|^2\le C s^{-8}$ 几乎处处。其支撑上前三矩阵的矩形最小奇异值至少 $2s^4$。补上六个零矩阵作为辅助块其余方向只会增加矩形与伴随能量。各分支最终允许在相同物理空间相交，保留一个离散标签即可，熵损失至多 $L\log 2$。

## 不足整格的余数

本端内部复核给出的扩展允许任意 $q=L m_0+r$，$0<r<L$。固定 $\theta$ 后 $p$ 足够大时 $m_0\ge L$。将 $S,D$ 分别扩为 $S\oplus I_r,D\oplus e^{\mathrm i\pi/L}I_r$，取块对角 Hermitian 对数。取 $J:\mathbb C^r\to\mathbb C^{Lm_0}$ 等距且像在第一格中，将第三矩阵扩为
$$
 \begin{pmatrix}A_3^\alpha&J/4\\J^*/4&\alpha_1 I_r\end{pmatrix}.
$$
首格和余块同号，第三矩阵的绝对值至少 $1/2$，首格的符号判读不变。

若总对易子 HS 范数为 $\epsilon$，新相位与 $D$ 的谱距离至少 $c/L$。由指数微分，两个跨余块的 HS 范数 $\le CL\epsilon$。去掉它们后写成 $T_0\oplus T_r$，正块的三个对易子总范数至多 $CL\epsilon$。由 (4)，$T_0$ 与其标量均值 $a I$ 的 HS 距离至多 $CL^{5/2}\epsilon$。第三矩阵的矩形对易子块给 $\|T_0J-JT_r\|_2\le CL\epsilon$，故 $T_r$ 离 $a I$ 也至多 $CL^{5/2}\epsilon$。全矩阵去迹时即得 (4) 中 $L^{3/2}$ 改为 $L^{5/2}$ 的界。(5) 同样改动，取 $\epsilon\le c_0 L^{-4}$ 后判读首格的估计保持，例外计数至多 $4p/m_0\le16L/\theta$。缩放 $s^{10}$ 后仍得 (1)、(2) 及相同的分割。因此[嵌入](lift.md)也适用于余数非零的 $q$。
