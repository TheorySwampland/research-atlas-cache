# 有低秩测量记录的位置截断

在固定 $m>0$ 的秩 $p$ 取任意物理态，能量 $\le C_0 p^2$。先加九个玻色中心振子基态，记新态为 $\rho$。在下面的构造中所有矩阵为完整 Hermitian，物理态对 $U(p)$ 共轭逐向量不变。记 $X$ 为九个位置，$R\ge 10$。令 $f_R$ 为把实数截到 $[-R,R]$ 的函数，$B_i=X_i-f_R(X_i)$。定义
$$
 k_*(X)=\sum_i \operatorname{Tr}\mathbf 1_{\{|X_i|>R/3\}},
 \qquad u_R=R^2\,\mathbb E_\rho k_*(X)/p,\qquad
 V_R=p^{-1}\mathbb E_\rho\sum_i\operatorname{Tr}
                (X_i^2-f_R(X_i)^2).
$$
$|X_i|$ 在谱投影中表示绝对值矩阵。总半径二阶矩至多 $C_m p$，故 $u_R$ 有界，沿二进制半径还有可求和性。使用与 $R$ 不同的量 $0<\delta\ll1$ 作记录精度。以下给出**环境态** $\omega$，令 $Y$ 为其位置，满足
$$
 \begin{aligned}
 \max_i\|Y_i\|&\le R+C\delta\qquad\text{在支撑上},\\
 p^{-2}\big(\langle H_{p,m}^{\rm amb}\rangle_\omega
                         -\langle H_{p,m}^{\rm amb}\rangle_\rho\big)
   &\le -\tfrac{m^2}2 V_R+C_m(\delta+1/R+\delta^{-2}R^{-2})+o_p(1),\\
 p^{-2}\langle\mathsf j_p\rangle_\omega
   &\le C_m(\sqrt{u_R}+\delta^2+R^{-2})+o_p(1),\\
 p^{-2}(S(\rho)-S(\omega))
   &\le C_m\left[
       R^{-2}\log(e+R^2/\delta^2)
       +(\delta^2+R^{-2})\log\!\frac{e}{\delta^2+R^{-2}}\right]+o_p(1).
 \end{aligned}
\tag{1}
$$
保持 $\delta R\ge1$，$p\to\infty$ 时 $\delta,R$ 固定。常数允许依赖 $C_0$。最后两式的用途在于归一化电荷和熵可以同时趋零，即使有一部分原半径二阶矩逃向任意大特征值。证明不给 $\langle\mathcal C_p\rangle_\omega=o(p^3)$。

## 测量后平移

令 $M$ 为九个 Hermitian 记录矩阵，$\epsilon=\delta/\sqrt p$。使用实正的径向高斯波函数
$$
 g(Z)\propto \exp(-|Z|^2/(4\epsilon^2)).
$$
另乘色不变偶函数，在 $\max_i\|Z_i\|\le C_1\delta$ 取一、到 $2C_1\delta$ 为零，取 $C_1$ 为足够大的绝对常数。归一化后记为 $\varphi$。由定精度球面网，改变的概率为 $O(e^{-c p})$，截断乘子的梯度平方积分为 $O(\delta^{-2}e^{-c p})$。令原波函数为 $\psi$，定义
$$
 \Psi(Y,M)=\psi(X)\varphi(Z),\qquad
 X=Y+M,\qquad Z=M-B(X).
\tag{2}
$$
先取 $X,M$ 再以 $Y=X-M$ 平移，体积不变，故为等距。$X,Z$ 的位置分布为原边缘乘独立的 $\varphi^2$。有
$$
  Y=f_R(X)-Z,\qquad M=B(X)+Z .
$$
这给出 (1) 第一式。所有步骤保持系统与记录的**联合**规范不变性，未将系统的单独不变性作为假设。对 $\rho$ 施该等距后取系统边缘为 $\omega$，记录边缘为 $\omega_M$。

## 能量

在 $X_i$ 的本征基上，$dB_i$ 按一阶差商逐项相乘。该差商的模至多一，两个本征值都在截断区间内时为零。因此几乎处处有
$$
  \|dB\|_{2\to2}\le1,\qquad
  \|dB\|_{\mathrm{HS}}^2\le 2p\, k_*(X) .
\tag{3}
$$
此处第二项是微分作为实线性算子的 HS 范数。对 (2) 在固定 $M$ 下微分 $Y$，原动能精确保留，其与 $\varphi$ 导数的交叉项由 $\int\varphi\nabla\varphi=0$ 消失。由高斯协方差，新增梯度平方积分至多
$$
 C\epsilon^{-2}\mathbb E\|dB\|_{\rm HS}^2
             + C\delta^{-2} e^{-cp}
 \le C_m p^3\delta^{-2}R^{-2}+o_p(1).
\tag{4}
$$
这给出动能代价及 $\|\nabla_Y\Psi\|^2\le C_m p^3$。固定秩下平移为线性变元，$B$ 为 Lipschitz，弱微分及上述恒等式可经光滑逼近验证。

质量项的下降是 $m^2p^2 V_R/2$，另加独立噪声的 $O_m(p^2\delta^2)$。四次项对两个变量分别用 $f_R$ 的差商收缩，得到
$\|[f_R(X_i),f_R(X_j)]\|_2\le\|[X_i,X_j]\|_2$。加入 $Z$ 后的对易子差的平方均值至多 $C_m p\delta^2$，因为 $\max_i\|Z_i\|\le C\delta$。原对易子总平方均值为 $O_m(p)$，故四次能交叉项代价 $O_m(p^2\delta)$。线性 Yukawa 中 $Z$ 的均值为零。高谱部分用
$$
 \|F_i(B_i)\|\le Cp\operatorname{Tr}|B_i|,
 \qquad\operatorname{Tr}|B_i|\le R^{-1}\operatorname{Tr}X_i^2
$$
即可。前式将色矩阵对角化，逐对特征值用差的绝对值之和估计 Majorana 二次型，中心差自动消失。合并得到 (1) 的能量界。

同时，系统的 Casimir 虽未必小，仍有上界
$$
 \operatorname{Tr}\omega\mathcal C_p\le C_m R^2 p^3.
\tag{5}
$$
因为支撑上 $\xi\mapsto([\xi,Y_i])_i$ 的 HS 映射范数至多 $C R$，与位置梯度复合后对生成元求平方和不多付维数因子。用 (4) 和费米全 Casimir 界 $Cp^3$ 即得。

## 记录振子的谱分割

在记录上用
$$
 a=\frac{M}{2\epsilon}+\epsilon\nabla_M
$$
表示九组实振子湮灭算符，微分在固定 $Y$ 下作。总数算符 $\mathcal N=\sum a^*a$，频率精确匹配未截断的 $g$。特别地，对 (2) 按分量作用有
$$
 a\Psi=
 \frac{B(X)}{2\epsilon}\Psi
 +\epsilon(\nabla_X\psi)(X)\varphi(Z)
 +\frac{dB(X)^* Z}{2\epsilon}\Psi +E .
\tag{6}
$$
因为 $d_M Z=1-dB$，高斯微分与 $M$ 中的 $Z$ 主项抵消。$E$ 为截断导数项，平方积分至多 $C\epsilon^2\delta^{-2} e^{-c p}$。由 (3) 和 $\|\nabla_X\psi\|^2\le C_m p^3$，
$$
 \left\|a\Psi-\frac{B}{2\epsilon}\Psi\right\|^2
        \le C_m p^2(\delta^2+R^{-2})+o_p(1),
 \qquad
 \langle\mathcal N\rangle\le C_m p^2/\delta^2 .
\tag{7}
$$
这里 $B$ 很大时不能只用总占据数来估计熵或电荷。

给定 $Y$，令 $P_i=\mathbf1_{\{|Y_i|\ge R/2\}}$，$k_i=\operatorname{rank}P_i$，$K=\sum_i k_i$，$Q_i=I-P_i$。取 $\delta/R$ 足够小。由谱扰动 $\max_i\|Z_i\|\le C\delta$，有 $K\le k_*(X)$。另有
$$
 \|Q_i B_i Q_i\|_2\le C(\delta/R)^2\|B_i\|_2.
\tag{8}
$$
确实 $B_i$ 的正、负高谱部分支撑于 $f_R(X_i)$ 的 $+R,-R$ 本征空间，在这些空间 $P_\pm'$ 上有
$(\pm R-Y_i)Q_iP_\pm'=Q_i Z_iP_\pm'$。在 $Q_i$ 内求逆给 $\|Q_iP_\pm'\|\le C\delta/R$，两侧各用一次。关键是 $Q_i$ 的定义**只有 $Y$**，与记录振子算符对易。$A\mapsto Q_i A Q_i$ 是 Hermitian 实模的正交投影，在复化后仍为正交投影，其二次量子化恰是下面的占据数。故 (7)、(8) 给
$$
 \left\langle\sum_i\|Q_i a_i Q_i\|_{\rm HS}^2\right\rangle
       \le C_m p^2(\delta^2+R^{-2})+o_p(1).
\tag{9}
$$
左侧平方按湮灭算符作用后的各分量范数解释。

## 从低秩支撑到表示标签

复化每个 Hermitian 模空间为 $M_p(\mathbb C)$。独立左右作用仅用于分解振子空间，真实色作用是其对角限制。由 Schur–Weyl 对偶，
$$
 \operatorname{Sym}^\bullet(M_p)
 =\bigoplus_{\ell(\mu)\le p}
       S_\mu(\mathbb C^p)\otimes S_\mu(\overline{\mathbb C^p}).
\tag{10}
$$
$\mu_i$ 为第 $i$ 个矩阵的配分。给定 $Y$，置
$$
 r_i=\min(2k_i,p),\qquad h_i=\sum_{a>r_i}(\mu_i)_a,\qquad h=\sum_i h_i .
$$
则
$$
 \mathbb E h\le C_m p^2(\delta^2+R^{-2})+o_p(1).
\tag{11}
$$
证明以下一般事实。在单个矩阵的振子空间中，若投影 $P$ 秩为 $k$，$Q=I-P$，则 $\sum_{a>2k}\mu_a$ 这一配分算符在二次型意义下小于等于 $Q M_p Q$ 子空间的总占据数。固定总次数，按该子空间的粒子数 $l$ 分解。其正交补 $\{A:QAQ=0\}$ 中每个矩阵秩至多 $2k$。仅在补空间的对称幂中出现的向量，其 (10) 级分量只能有 $\ell(\mu)\le2k$。因为对称幂由 $A^{\otimes d}$ 张成，$A$ 的左空间维数至多 $2k$，超过这一高度的交错列为零。再乘 $l$ 个任意矩阵，按左侧基本表示逐格张量，每个新增格至多给第 $2k$ 行以下增加一格。故低于等于 $l$ 个该类粒子的整个子空间都落在 $\sum_{a>2k}\mu_a\le l$ 的谱空间内。投影的包含关系逐层求和即为所需算符不等式，两数算符无须交换。逐个 $Y$ 应用 (9) 即得 (11)。

在每个固定配分组上，真实记录色群的任一最高权 $\lambda$ 满足
$$
 j_\lambda\le \tfrac12\sqrt{4 K\,\mathcal C_\lambda}+h .
\tag{12}
$$
为证明，先从每个配分取前 $r_i$ 行，其余 $h_i$ 格可按合法顺序逐格补回。取前 $r_i$ 行的 Schur 模可嵌入这 $r_i$ 行各自对称幂的张量积。在正指标中用每个对称幂张量，由水平条 Pieri 规则使正权行数至多增加一，故正指标最高权至多有 $\sum r_i$ 个正分量。负指标的对称幂按对偶规则逐个乘入，每次只会减少各分量，负分量数至多增一。这也适用于一般带负整数的最高权，先乘行列式平移到配分再平移回来即可。故在加回尾格前，非零分量总数至多 $2\sum r_i\le4K$。加回的正、负基本表示共 $2h$ 次，每次改变一个分量一单位。在先前至多 $4K$ 个分量外，最终一范数至多 $2h$，其内按 Cauchy–Schwarz 并用 $\sum \lambda_i^2\le\mathcal C_\lambda$ 即得 (12)。

$\mu_i$、记录的总色表示标签及位置 $Y$ 可联合测量。联合 singlet 条件在未测量 $Y$ 的状态上保证记录和系统的总色表示互为对偶，特别是两侧 $\mathcal C$ 和 $\mathsf j$ 的边缘分布相同。于是 (5)、$\mathbb E K\le p u_R/R^2$、(11)、(12) 得到
$$
 \mathbb E\mathsf j_p\le
           \sqrt{\mathbb E K\ \mathbb E\mathcal C_p}+\mathbb E h ,
$$
即 (1) 第三式。此步没有将依赖 $Y$ 的投影当成与系统生成元对易的投影。

## 记录熵

只按九个配分标签作正交分块。标签熵至多 $9p\log(e(1+C_m p/\delta^2))$，因有 $9p$ 个非负整数，均值总和由 (7) 控制。分块内熵至多 $\sum_i 2\log\dim S_{\mu_i}(\mathbb C^p)$。此量只依赖配分，所以可在与 $Y$ 的联合分布下估计，毋须量子地再对记录测量 $Y$。

将配分分为前 $r$ 行及余下部分，格数分别为 $d,h$。半标准表分别限制到两部分是单射，故维数至多两部分的维数之积。用对称幂的二项式上界，
$$
 \log\dim S_\mu(\mathbb C^p)
 \le pr\log\!\left(e(1+d/(pr))\right)
           + h\log\!\left(e(1+p^2/h)\right).
$$
空部分取零。利用透视函数凹性求和平均，$\mathbb E\sum_i r_i\le C_m p/R^2$，$\mathbb E\sum_i d_i\le C_m p^2/\delta^2$，以及 (11)，给出 (1) 末行对 $S(\omega_M)$ 的上界。由 (2) 的等距性和次可加性，$S(\omega)\ge S(\rho)-S(\omega_M)$，证完 (1)。

## 一个选择规则

给定 $R_0$ 大和整数 $J$，在 $R=2^j R_0$，$1\le j\le J$ 中有某一个
$$
 u_R\le C_m/J .
\tag{13}
$$
只需逐特征值用 $\sum_{R<3|x|}R^2\le12x^2$ 再取平均。于是取 $R_0\ge J^2$、$\delta=1/J$，可使 (1) 中的电荷密度 $\le C_m J^{-1/2}+o_p(1)$，熵损失密度 $\le C_m J^{-2}\log(eJ)+o_p(1)$，能量增量密度 $\le -m^2 V_R/2+C_m/J+o_p(1)$。这一选择允许依赖输入，但所有支撑上界统一用 $2^J R_0+C\delta$。它将位置截断化为[一次电荷恢复](result.md)可以处理的情形。
