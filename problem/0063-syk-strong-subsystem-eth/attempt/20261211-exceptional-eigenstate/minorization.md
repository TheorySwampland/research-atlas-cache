# 确定 Majorana 子空间的保留质量

**结论**　对 [#63](../../problem.md) 的每个正宇称中心带本征态，给定少数确定 Majorana 方向，其实对称能量转移矩阵都保留全部方向均值的一部分。最弱方向至少保留一半，且各方向的损失满足同一个行列式约束。这里的对称化同时包括频率反号与矩阵转置。保留质量的结论不直接限制同一时刻两根不同 Majorana 的有序乘积。

以下使用 [retarded.md](retarded.md)、[response.md](response.md) 的约定 $h=\sqrt N H/4$。取一个正宇称单位本征态 $\psi$，$h\psi=e\psi$。对实有界连续偶函数 $f$ 定义 $N$ 阶实对称矩阵

$$
 M_\psi(f)_{ij}=\operatorname{Re}\langle\gamma_i\psi,f(h-e)\gamma_j\psi\rangle,
 \qquad \bar m_\psi(f)=N^{-1}\operatorname{Tr}M_\psi(f).
$$

也允许连续偶函数有固定多项式增长。$M_\psi(1)=I$，$f\ge0$ 时 $M_\psi(f)\succeq0$，且 $M_\psi(f)$ 的最小和最大特征值都可在实单位方向上测试。传播算符使用全空间，$\gamma_i$ 会交换宇称。

## 逐态下界

令 $U$ 为任意预选的 $N$ 行 $\ell$ 列实正交标架，$\ell$ 固定。给定任意有限族非负连续偶函数 $f$，各有至多多项式增长。以趋一概率，对所有上述本征态同时存在实对称矩阵 $D_\psi$，使

$$
 \begin{aligned}
 &0\preceq D_\psi\preceq I_\ell,\qquad
       \det D_\psi\ge 1/2-o(1),\\
 &U^{\mathsf T}M_\psi(f)U
       \succeq \bar m_\psi(f)D_\psi-o(1)I_\ell
           \qquad\text{对该族每个 }f .
 \end{aligned}
 \tag{1}
$$

$o(1)$ 可取为相同的确定序列。这里甚至不必限制中心带。因 $D_\psi$ 每个特征值都至多为一，最小特征值至少为 $1/2-o(1)$。还有
$\operatorname{Tr}(I-D_\psi)\le-\log\det D_\psi\le\log2+o(1)$。
例如任给 $0\le u<1$，以趋一概率对所有实单位 $v\in\operatorname{ran}U$ 和中心带精确本征态同时有

$$
 \begin{aligned}
 \|(h-e)\gamma(v)\psi\|^2 &\ge 1/2-o(1),\\
 \|\mathbf1_{\{|h-e|>u\}}\gamma(v)\psi\|^2
    &\ge\frac{(1-u^2)^2}{2(4-2u^2+u^4)}-o(1).
 \end{aligned}
 \tag{2}
$$

首式若用 $V(v)=\sqrt N[H,\gamma(v)]/2$，则给 $\|V(v)\psi\|^2\ge 2-o(1)$。

## 标号空间里的例外方向

先证明对任意一个上述测试有

$$
 \sup_\psi N^{-1}
       \|M_\psi(f)-\bar m_\psi(f)I\|_{\rm tr}=o_{\Pr}(1) .
 \tag{3}
$$

此处 $\|\cdot\|_{\rm tr}$ 为未归一化迹范数。对 $f(x)=\cos(tx)$，精确本征方程给

$$
 M_\psi(f)_{ij}
 =\tfrac14\langle\psi,
   (\{X_i(t),\gamma_j\}_++\{X_j(t),\gamma_i\}_+)
      \,\psi\rangle,\qquad
 X_i(t)=e^{ith}\gamma_i e^{-ith}.
$$

括号作用于右侧 $\psi$。这正是 [response.md (3)](response.md) 的实矩阵取对称部，标量为 $\langle\psi,R(t,0)\psi\rangle$。故 (3) 对每个固定 $t$ 成立。由 [diffusion.md (3)](diffusion.md) 的单根条带估计，存在常数 $b>0$，以指数高概率，对所有实单位 $v$ 和所有 $\psi$ 同时有

$$
 \langle\gamma(v)\psi,e^{b|h-e|}\gamma(v)\psi\rangle\le C .
 \tag{4}
$$

先取偶的光滑紧支撑测试并用余弦反演。固定紧时间段内的 (3) 一致，尾部用 $|\cos|\le1$ 与 Fourier 变换可积。再对一般 $f$ 在紧区间上一致逼近，取截断时用 (4) 同时控制实方向上的谱尾，故在算符范数上近似，再用归一化迹范数不超过算符范数。这样证明 (3)，也说明了 $\bar m_\psi(f)$ 一致有界。

由 (3) 可取确定序列 $\delta_N\downarrow0$，使以趋一概率，所有本征态、所有所用测试的归一化迹范数误差均至多 $\delta_N^2$。令 $B_\psi$ 为各个偏差矩阵的绝对值大于 $\delta_N$ 的谱子空间之和上的正交投影。则 $r=\max_\psi\operatorname{rank}B_\psi=o(N)$。逐个作谱分解，利用 $M_\psi(f)\succeq0$ 及其各自的例外子空间均在 $B_\psi$ 内，得到

$$
 M_\psi(f)\succeq \bar m_\psi(f)(I-B_\psi)-\delta_N I .
 \tag{5}
$$

这里没有假设 $B_\psi$ 与全部测试矩阵对易。

## 行列式代价

先固定样本，用独立 Haar 标架 $U$。对任一秩至多 $r=o(N)$ 的预选投影 $B$，$U^{\mathsf T}(I-B)U$ 的行列式等于投影列的 Gram–Schmidt 长度平方之积。给定前 $j-1$ 列，第 $j$ 个长度为这一列到
$\operatorname{ran}B+\operatorname{span}(u_1,\ldots,u_{j-1})$
的距离。故长度平方为 $1-t_j^2$，其中 $t_j$ 为 $N-j+1$ 维单位球面上均匀向量在秩至多 $r$ 子空间中的投影长度。对每个固定 $c<1$，按 [fidelity.md (4)](fidelity.md) 的 Beta 积分，取秩的向上偶数取整，得到

$$
 \mathbb E_U\big[\det(U^{\mathsf T}(I-B)U)^{-cN/2}\big]
 \le \exp(O_{c,\ell}(r+1)).
$$

所以对每个固定 $b<1/2$，在全部 $2^{N/2-1}$ 个本征态上作并集，失败概率至多为
$\exp(N(\log 2+c\log b)/2+o(N))$，先把 $c$ 取到充分接近一即可。$B_\psi$ 由能谱和各测试矩阵协变确定，简单谱以概率一成立，因而可把 Haar 旋转移到样本并返回预定 $U$。以 $D_\psi=U^{\mathsf T}(I-B_\psi)U$ 代入 (5)，再使 $b$ 逐步增大到 $1/2$，即得 (1)。任何有限个实多项式增长连续偶测试均可共用这个矩阵。若要概率容差固定的指数尾，取固定的 $b<1/2$ 和固定的测试误差即可。

## 基础矩与下截断

记 $R_j=\partial_t^j R(t,0)|_{t=0}$、$C_j=\partial_t^j C(t,0)|_{t=0}$。由 [retarded.md (1)](retarded.md) 在固定时间上的算符界，可在 $t=s=0$ 比较任意固定阶的导数，所得误差 $o(1)$。确切地，在 $s=0$ 用前向有限差分，固定阶数 $k$ 时取步长 $N^{-a/(2k+2)}$。函数值误差放大至多 $C_k N^{-a} N^{ka/(2k+2)}$，截断误差是步长乘固定常数。所需的高阶导数在一个固定实邻域一致有界，因为条带估计允许对 $X_i$ 的任意固定次时间导数用 Cauchy 公式，也适用于两时间的乘积和积分。

有 $R_0=I$，$C_1=8\mathrm i h/N$，$R_1=0$，且 $C_2=R_2$。第二式来自每个四次单项式与其中四个标号反对易，最后一式来自 $C(t,0)^\ast=C(0,t)=e^{ith}C(-t,0)e^{-ith}$ 和 $[h,C_1]=0$。方程立即给 $R_2=-I+o(1)$。写 $K(t,w)=\operatorname{Re} C(t,w)^3$。沿对角 $K(w,w)=I$，且 $\partial_1K(w,w)=0$。故

$$
 K(t,w)= I+\tfrac12 (t-w)^2(3 R_2+6 C_1^2)+O((|t|+|w|)^3)
$$

在原点邻域成立，误差按算符范数。将此式与 $R(w,0)=I+w^2R_2/2+O(w^3)$ 代回 Volterra 方程，比较 $t^3$ 系数，得

$$
 R_4=-4R_2-6 C_1^2+o(1).
$$

在 $|E|\le1$ 的题面带内，$C_1$ 在本征态上范数至多 $2/\sqrt N$。因此
$\bar m_\psi(x^2)=1+o(1)$、$\bar m_\psi(x^4)=4+o(1)$，对该带一致。由 (1) 的 $x^2$ 测试得 (2) 第一式。再对全部方向平均的谱测度，以 $(x^2-u^2)_+$ 的一次矩下界 $1-u^2-o(1)$ 和二次矩上界 $4-2u^2+u^4+o(1)$ 作 Cauchy–Schwarz，得到频率模长大于 $u$ 的质量下界。为了转到 (1) 的连续测试，可先将 $u$ 换为固定的 $u'>u$，在两者之间作偶的线性截断，再取 $u'\downarrow u$。这就给出 (2) 第二式。

(3) 还给出旧单元所用实对称二阶矩阵的各向同性。在 $M_\psi(x^2)$ 的记号下有 $N^{-1}\operatorname{Tr}(M_\psi(x^2)-I)^2=o_{\Pr}(1)$，对全部中心带本征态同时成立，因为算符范数由 (4) 一致有界。若改用 $V$ 的实 Gram 矩阵，归一化迹平方因此趋于 $16$。在[旧单元的多项式 Gram 充分条件](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/transfer-christoffel-criterion.md)中，除实部外还要控制有序乘积的虚部，并对给定方向有充分的上界。(1) 给出保留质量，仍允许在这些方面存在偏差。
