# 能量对角映射的秩判据

**状态**　这是[异常态多重性](multiplicity.md)的有限维后果。它把固定坐标的题目转化为不依赖坐标选择的奇异值问题。下文给出充分条件及失败时的必要结构，尚未对真实四次模型建立所需的奇异值上界。

## 可统一丢弃的部分

固定 $d=2p$，记 $V=\Lambda^d\mathbb R^N$，以递增坐标外积作标准正交基，$n_d=\binom Nd$。对每个正宇称本征态 $\psi_j$，记 $b_j\in V$ 的坐标为 $\langle\psi_j,\Gamma_S\psi_j\rangle$。对单位标架 $U$ 写 $\xi(U)=u_1\wedge\cdots\wedge u_d$。则 $f_j(U)=\langle \xi(U),b_j\rangle$，其中采用[角度估计](angular.md)的相位，因为 $i^{d(d-1)/2}=i^{d/2}$。

有两个无需本征态假设的估计，

$$
 \|b_j\|^2\le \sqrt{\mathrm e}\,N^p,\qquad
 \mathbb E_U[\xi(U)\xi(U)^{\mathsf T}]=I_V/n_d.
 \tag{1}
$$

前者由[两份态估计 (23)](purity.md)对完整 $N$ 个方向取 $t_i=N^{-1/2}$ 得到。后者用标架的坐标反射、置换对称性和 $\|\xi\|=1$ 即得。

给定样本后可任选 $V$ 的子空间 $W$，即使依赖全部本征态也可以。在独立抽取标架之前将它固定。若 $P_W$ 是其正交投影，则

$$
 \mathbb E_U\max_j|\langle\xi(U),P_W b_j\rangle|^2
 \le \sqrt{\mathrm e}\frac{N^p\dim W}{n_d}.
 \tag{2}
$$

这是 (1) 和 Cauchy–Schwarz 的直接推论。只要 $\dim W=o(N^p)$，就可对所有标签同时忽略该项。例如可用任意 $o(N^p)$ 个谱窗的平均张量、任意选取的高权重方向，或取 $\sum_j b_j b_j^{\mathsf T}$ 的前若干个主方向。若 $W$ 不协变，必须始终在加独立标架后的表示中使用 (2)，不能无条件移回已看过的固定坐标。

## 指数窄窗的必要结构

对任意能量区间 $I$，写

$$
 B_I:V\longrightarrow\mathbb R^{\# I},\qquad
 (B_I u)_j=\langle b_j,u\rangle\quad (E_j\in I),
 \qquad G_I=B_I^{\mathsf T} B_I .
$$

这里 $\# I$ 指该带正宇称本征值个数。$G_I$ 没有按带维数归一化。若原题失败，则存在某个固定 $d=2p$、常数 $\alpha,\beta,\delta>0$ 和无穷子列，使以下事件的概率有正下界：

$$
 \boxed{\text{某个长度至多 } e^{-\alpha N}\text{ 的固定网格能窗 } I
 \subseteq[-1,1]\text{ 满足 }
 \lambda_{\lceil\delta N^p\rceil}(G_I)\ge e^{\beta N}.}
 \tag{3}
$$

本征值按降序排列。可以同时将每个区间按 [multiplicity.md](multiplicity.md) 所述再分桶，$B_I$ 只取其中某一桶的行。

**证明**　沿用多重性证明，在固定的正概率样本集上，存在一桶，使对独立均匀 $U$，除概率指数小的集合外，至少 $e^{\beta_0 N}$ 个指标有 $|f_j(U)|>\varepsilon_0$。这里将该文的阈值略减即可。取 $W$ 为该桶 $G_I$ 的前 $\lceil\delta N^p\rceil-1$ 个本征向量的张成空间。由于 $n_d\sim N^{2p}/(2p)!$，对充分小的固定 $\delta>0$，(2) 和 Markov 不等式保证至少一半标架有 $\max_j|\langle\xi,P_W b_j\rangle|\le\varepsilon_0/2$。所以存在同时满足两项要求的标架。这时

$$
 \lambda_{\lceil\delta N^p\rceil}(G_I)
 \ge \|B_I(I_V-P_W)\xi(U)\|^2
 \ge \tfrac14\varepsilon_0^2 e^{\beta_0 N}.
$$

取 $0<\beta<\beta_0$ 即得 (3)。全带 $G_{[-1,1]}$ 大于等于 $G_I$，也有相同结论。若有谱简并可在零测集上任意补定义。

尤其是对每个固定 $d=2p$ 和每个 $\delta>0$，若能证

$$
 \frac1N\log\!\left(1+\lambda_{\lceil\delta N^p\rceil}(G_{[-1,1]})\right)
 \xrightarrow{\Pr}0,
 \tag{4}
$$

即得原题。也可用各个固定指数网格上所有窗口相应量的最大值趋零，网格指数只需取一个趋零的正数列中的每个固定值。对 $d=4$，$B_I$ 恰为谱序本征值对全部四次高斯变量的 Jacobian 乘以 $\sqrt M$，这是简单本征值的求导公式。因此此阶失败要求同一窄窗内有至少常数倍 $N^2$ 个指数大的奇异值，缩小指数可吸收 $\sqrt M$。仅有一条大的能量趋势或少数独立的趋势都不够。

(4) 是充分条件。逐态值全部按某个逆幂衰减，仍可能在求和后产生指数大的奇异值，故没有将它当作必要条件。

## 与精确对易代数的关系

令 $\mathcal J:V\to\operatorname{Herm}(\mathcal H_+)$ 把坐标基映成 $\Gamma_S$ 在正宇称块的限制。使用正宇称归一化迹内积，固定 $d$ 且 $2d<N$ 时这是等距映射。令

$$
 \mathcal P_I(X)=\sum_{j:E_j\in I}P_j X P_j .
$$

简单谱时 $\mathcal P_I$ 是到支撑在 $I$ 的精确能量对角矩阵的正交投影，且

$$
 G_I=D\,\mathcal J^\ast\mathcal P_I\mathcal J,\qquad D=2^{N/2-1}.
 \tag{5}
$$

因而 (4) 要求在丢掉少数方向后，把此压缩的谱压到 $D^{-1}\exp(o(N))$。这说明固定次数的转移矩或只得到多项式衰减的迹估计与所需尺度还有多大距离。
