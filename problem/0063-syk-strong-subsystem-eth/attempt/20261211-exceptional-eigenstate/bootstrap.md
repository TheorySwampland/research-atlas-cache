# 逐次缩窗的二次测试

**结论**　取 [#63](../../problem.md) 的原高斯四次模型，$P_I=\mathbf1_I(H)$ 在正宇称块上。对实反对称矩阵 $B$，记

$$
 Q(B)=i\sum_{a<c}B_{ac}\gamma_a\gamma_c,\qquad
 |B|^2=\sum_{a<c}B_{ac}^2=\tfrac12\|B\|_{\rm F}^2.
$$

任意预先指定一个实反对称矩阵子空间 $\mathcal B$，$\dim\mathcal B\le a N$。对固定 $a,b>0$、$0<\delta\le1$，以至少 $1-e^{-bN}$ 的概率，同时对全部 $B\in\mathcal B$ 及全部 $|I|\le N^{-2}e^{-\delta N}$ 有

$$
 \boxed{\quad \|Q(B)P_I\|\le C_{a,b,\delta}\, |B| . \quad}
 \tag{1}
$$

范数是算符范数，右端的 $|B|$ 是 $Q(B)$ 的归一化 Hilbert–Schmidt 范数。结论控制所有窗内相干叠加，且输出一侧不投影。若 $B$ 的实反对称标准形有 $k$ 个非零二阶块、参数为 $b_1,\ldots,b_k>0$，则全空间 $\|Q(B)\|=\sum b_j$，而 $|B|=(\sum b_j^2)^{1/2}$。特别地，等权叠加在按算符范数归一化后有 $O(k^{-1/2})$ 的上界。固定单个局部二次单项式只得到常数界。

证明先将原样本拆成主体和小的独立四次噪声，在主体的稍宽谱块内应用 [direction.md (3)](direction.md)。这使估计中的算符范数可用前一层的谱块压缩代替。最后再使用原样本的旋转不变性。以下不在给定主体后假设谱块有任何旋转不变性。

## 较宽谱块上的速度

写 $M=\binom N4$，$D=2^{N/2-1}$，$h(L)=N^{-2}e^{-L}$。先固定一个 $|B|=1$ 的矩阵。对坐标子集 $U\subset[N]$，令 $B_U$ 为其主子矩阵，在其余方向上补零。定义

$$
 \Delta_L(H)=\max_{U\subset[N]}\sup_{|I|\le h(L)}
 \|Q(B_U)P_I\|.
$$

确定地有 $\Delta_L(H)\le\sqrt{N/2}$。取任一 $U$，作平衡二分 $[N]=W\sqcup V$。$A=Q(B_U)^2-|B_U|^2 I$ 只有四次分量，因为不同二次项若有一个公共标签则反对易。取 $A$ 中恰有一个 $W$ 标签的部分 $A_{W,V}$。在 $W$ 上仍记 Majorana 为 $\gamma_i$，在 $V$ 上记为 $\eta_c$。置 $Q_V=Q(B_{U\cap V})$，$v_j=((B_U)_{jc})_{c\in V}$，有

$$
 \begin{aligned}
 A_{W,V}&=\sum_{j\in W} Z_{jj},&
 Z_{ij}&=i\gamma_i\{\eta(v_j),Q_V\},\qquad i,j\in W .
 \end{aligned}
 \tag{2}
$$

确实，恰有一个 $W$ 标签的四次项来自一个跨组二次项与一个 $V$ 内二次项的反对易子，含有重复指标的贡献为零。每个 $\{\eta(v_j),Q_V\}$ 是 Hermitian 三次式，三次系数平方和至多为 $4\|v_j\|_2^2|B_{U\cap V}|^2$，这是外积乘单位向量为收缩。因 $\sum_j\|v_j\|_2^2\le1$，这些三次系数排成的矩阵算符范数至多为二。

若 $P_0$ 是某一主体 $H_0$ 的谱块，且 $\|Q_VP_0\|\le K$，其中 $K\ge1$，则

$$
 \sup_{\|C\|_{\rm F}=1}\left\|P_0\sum_{ij}C_{ij}Z_{ij}P_0\right\|\le 2K.
 \tag{3}
$$

事实上，$U_C=i\sum_{ij} C_{ij}\gamma_i\eta(v_j)$ 是跨组二次式，其系数矩阵是 $C$ 乘以行向量为 $v_j$ 的矩阵。此积的核范数至多为两个 Frobenius 范数之积，因而 $\|U_C\|\le1$。由 $\sum C_{ij}Z_{ij}=\{U_C,Q_V\}$ 得到 (3)。这里只使用 $\|Q_VP_0\|$，不要求 $Q_V$ 保持该谱块。

## 一步缩窗

取 $0\le L_0<L_1\le N$，令 $l=L_1-L_0\ge(\log N)^2$，$h_i=h(L_i)$。下面证明，对每个 $b>0$，存在 $C_b$ 与 $N_b$，对 $N\ge N_b$ 及 $1\le K\le\sqrt N$ 有

$$
 \boxed{\quad
 \Pr\!\left\{\Delta_{L_1}(H)^2>1+C_b\frac Nl\,K\right\}
 \le \Pr\{\Delta_{L_0}(H)>K\}+e^{-bN}.
 \quad}
 \tag{4}
$$

关键是右侧前一层的概率没有乘上子集数或网点数。

### 独立的微小噪声

取独立的原系综 $H_0,G$，记

$$
 \alpha=N^{-10}e^{-(L_0+L_1)/2},\qquad
 c_\alpha=\sqrt{1-\alpha^2},\qquad
 H'=c_\alpha H_0+\alpha G .
$$

$H'$ 与 $H$ 同分布。在 $\Delta_{L_0}(H_0)\le K$ 的事件上固定 $H_0$。对 $H_0$ 的所有宽度至多 $h_0$ 的非零谱块 $P_0$，考虑定义在其像内的线性模型

$$
 H_{\rm eff}=P_0 H' P_0 .
$$

对每个给定的 $U,W,V$，按 [direction.md 的高斯分解](direction.md) 可写

$$
 G=G_0+\frac1{2\sqrt M}\sum_{i,j\in W} x_{ij} Z_{ij},
$$

其中标准实高斯 $x_{ij}$ 独立，$G_0$ 是独立的高斯余项。协方差可补齐由 (2) 后的系数矩阵界保证。不同分解仅用于估计各自事件的边际概率，不要求共用一组 $x_{ij}$。

### 预解估计

条件于 $G_0$，用 [resolvent.md (5)–(10)](resolvent.md) 的证明估计 $H_{\rm eff}$。此时高斯导数是 $V_{ij}=\alpha P_0 Z_{ij} P_0/(2\sqrt M)$，由 (3) 可取速度上界 $\Lambda_0=\alpha K/\sqrt M$。设

$$
 R=l/4,\qquad t_j=(N^2/\alpha)\exp(jR/N),\qquad
 a_j=(8\Lambda_0 t_j)^{-1},\qquad 0\le j\le N .
$$

初始权 $a_0=O(1)$，高斯维数至多 $N^2$，故初始成本为 $e^{O(N)}$。又 $a_{j-1}\Lambda_0 t_j\le e/8$ 且 $t_j(a_{j-1}-a_j)\ge R/(8N\Lambda_0)$。因此对固定中心 $E$，记 $R_t=(I-it(H_{\rm eff}-E))^{-1}$，$\mathcal Y_t=R_t^\ast\sum_{ij}(V_{ij}R_t^\ast R_t V_{ij})R_t$，有

$$
 \mathbb E_x\|\mathcal Y_{t_N}\|^{2N}
 \le e^{O(N)}(C N^2\Lambda_0^2/R^2)^{2N}.
$$

在 $\|x\|_{\rm F}\le C_b N$ 上，随机部分的范数至多 $C_b N\Lambda_0$。围绕条件背景的至多 $D$ 个本征值按 $1/t_N$ 盖网，网点数为 $e^{O_b(N)}$，因 $\log t_N=O(N)$。取足够大的常数以控制高斯范数和 Markov 尾部，按 [resolvent.md (10) 后的比较](resolvent.md) 换成区间投影，并乘回 $4M/\alpha^2$，得到

$$
 \left\|\sum_{ij}(P_{\rm eff} Z_{ij}P_{\rm eff})^2\right\|
 \le C_b (N/l)^2 K^2,
 \qquad
 P_{\rm eff}=\mathbf1_J(H_{\rm eff}),\quad |J|\le \alpha N^{-2} e^{-l/4}.
 \tag{5}
$$

$P_{\rm eff}$ 在 $\operatorname{ran}P_0$ 外补零。上述估计对每个 $G_0$ 一致。$U,W,V$ 的选择至多 $4^N$ 种，$P_0$ 的选择至多 $D(D+1)/2$ 种。给定好的 $H_0$，放大 $C_b$ 即可令 (5) 同时成立的失败概率至多 $e^{-(b+2)N}$。同时可取 $\|G\|\le C_b\sqrt N$，同样失败概率足够小，见 [time.md (5)–(6)](time.md)。

### 从有效谱块回到原谱块

令 $P'=\mathbf1_I(H')$，$I$ 的中心为 $E$，$|I|\le h_1$。取 $P_0=\mathbf1_{\{|H_0-E/c_\alpha|\le h_0/2\}}$。在 $P_0$ 的补空间内，$c_\alpha H_0-E$ 的绝对值至少为 $h_0/3$，所以

$$
 \|(1-P_0)P'\|
 \le 3(h_1+\alpha\|G\|)/h_0
 \le C_b e^{-l/2}.
$$

若 $P_0=0$，则 $P'=0$。否则利用 $P_0 H_0(1-P_0)=0$，

$$
 \|(H_{\rm eff}-E)P_0P'\|
 \le h_1+\alpha\|G\|\,\|(1-P_0)P'\|
 \le 2h_1 .
$$

最后一步可直接代入第一式中含 $h_0$ 的精确上界，$\alpha^2 N/h_0=N^{-15} h_1$ 且 $\alpha\sqrt N/h_0=o(1)$。以 $E$ 为中心、长度 $\alpha N^{-2} e^{-l/4}$ 取 (5) 中的 $J$，得到

$$
 \|(1-P_{\rm eff})P'\|
 \le C_b(e^{-l/2}+N^{10}e^{-l/4}).
 \tag{6}
$$

这是子空间之间的算符范数估计，无需累加单个本征向量误差。按 (2)，$\|Z_{ij}\|\le C\sqrt N$。将 $P'Z_{ij}P'$ 换成 $P'P_{\rm eff} Z_{ij}P_{\rm eff}P'$，所有至多 $N^2$ 项组成的列算符的误差范数为 $o(1)$，由 $l\ge(\log N)^2$ 和 (6) 即知。因而 (5) 推出

$$
 \left\|\sum_{ij}(P' Z_{ij}P')^2\right\|\le C'_b(N/l)^2 K^2 .
 \tag{7}
$$

记 $\mathcal G_{U,W,V}$ 为原模型中全部宽度至多 $h_1$ 的窗都满足 (7) 的事件。由 $H'$ 与 $H$ 同分布和上述共同的条件估计，

$$
 \Pr_H\left(\bigcup_{U,W,V}\mathcal G_{U,W,V}^{\,c}\right)
 \le \Pr_H\{\Delta_{L_0}(H)>K\}+2e^{-(b+2)N}.
 \tag{8}
$$

### 只在无条件模型中旋转

对固定的 $U,W,V$，事件 $\mathcal G_{U,W,V}$ 在 $W$ 的自旋旋转下不变。确实，共轭后的谱投影可共轭回去，而每个 $j$ 对应的 $Z_{ij}$ 列只在 $i$ 指标上作正交变换，平方和不变。不要求全部分解的共同事件也有此不变性。

记 $\mathcal F_{U,W,V}$ 为有某个宽度至多 $h_1$ 的窗使 $\|P_I A_{W,V} P_I\|>C''_b (N/l)K$ 的事件。条件于一个满足该分解的 $\mathcal G_{U,W,V}$ 的样本，对独立的 Haar $O\in SO(W)$ 应用 [direction.md (5)](direction.md)，取 $p=N$，$C_{ij}=P_I Z_{ij}P_I$。因 $\dim W=N/2$，(7) 与 Markov 不等式给出

$$
 \Pr_O\left\{\sup_{|I|\le h_1}
   \left\|P_I\sum_{ij}O_{ij} Z_{ij}P_I\right\|
     > C''_b (N/l)K\right\}\le e^{-(b+3)N}.
$$

这里已吸收至多 $D(D+1)/2$ 个不同非零投影。对样本积分，利用原模型和该分解的 $\mathcal G_{U,W,V}$ 的旋转不变性，得到
$\Pr_H(\mathcal F_{U,W,V}\cap\mathcal G_{U,W,V})\le e^{-(b+3)N}$。所以

$$
 \Pr_H\left(\bigcup_{U,W,V}\mathcal F_{U,W,V}\right)
 \le \Pr_H\left(\bigcup_{U,W,V}\mathcal G_{U,W,V}^{\,c}\right)
       +4^N e^{-(b+3)N}.
$$

这一步把前一层的共同坏事件只计了一次。按 [direction.md (16) 的均匀二分](direction.md)，$A=(4\pi_N)^{-1}\mathbb E_{W,V} A_{W,V}$。这里没有预先标出哪一根属于 $W$，所以每一项有四种互斥的保留情形，$4\pi_N$ 有正常数下界。用 $\|Q(B_U)P_I\|^2=\|P_I Q(B_U)^2 P_I\|$，加回标量 $|B_U|^2\le1$，结合 (8) 就得到 (4)。

## 反向分配各层的宽度

固定 $\sqrt N\le L\le N$。令 $m=\lceil\log_2\log N\rceil$，$L_0=0$，$L_j-L_{j-1}=L\,2^{j-m-1}$，$1\le j\le m$。则 $L_m<L$ 且最小增量也超过 $(\log N)^2$。取 $K_0=\sqrt N$，按 (4) 用参数 $b+2$ 递推

$$
 K_j=\min\left(\sqrt N,\sqrt{1+C_{b+2}(N/L)2^{m+1-j} K_{j-1}}\right).
$$

取最小值只用确定上界。因 $\Delta_L$ 随 $L$ 递减，$\Pr(\Delta_L>K_m)\le m e^{-(b+2)N}$。又

$$
 \log K_m\le 2^{-m}\log K_0+
 \sum_{k=0}^{m-1}2^{-k-1}\big(\log(C'_b N/L)+(k+1)\log2\big)
 \le \log(C''_b N/L).
$$

所以 $K_m\le C''_b N/L$。对 $1\le L<\sqrt N$ 直接用确定上界。取 $L$ 的整数网向下取整，再在 $\mathcal B$ 的 $|B|$ 单位球上取半径 $1/2$ 的网，大小至多 $5^{aN}$。调整 $b$ 吸收这些集合，再以线性吸收网格误差，得到以至少 $1-e^{-bN}$ 的概率同时成立的加强式

$$
 \boxed{\quad
 \sup_{|I|\le N^{-2}e^{-L}}\|Q(B)P_I\|
 \le C_{a,b}\frac NL\,|B|,
 \qquad B\in\mathcal B,\quad 1\le L\le N .
 \quad}
 \tag{9}
$$

取 $L=\delta N$ 即为 (1)。对预选至多 $e^{O(N)}$ 个这样的子空间也可以同时成立。子空间本身若在看到样本后选择，不能直接使用此并集结论。

## 对三次测试的推论

若 $Y$ 是任意预选的三次 Hermitian 算符，定义二次式 $D_j=\{\gamma_j,Y\}/2$。由 [response.md (8) 的三次平方恒等式](response.md)，

$$
 \sum_j D_j^2=Y^2+2\|\operatorname{coeff}(Y)\|_2^2 I,\qquad
 \sum_j\|\operatorname{coeff}(D_j)\|_2^2=3\|\operatorname{coeff}(Y)\|_2^2.
$$

所以 (9) 同时给出

$$
 \sup_{|I|\le N^{-2}e^{-L}}\|Y P_I\|
 \le C_{a,b}\frac NL\,\|\operatorname{coeff}(Y)\|_2.
 \tag{10}
$$

此处 $Y$ 输出到负宇称。对任意预先指定的维数至多 $aN$ 的三次系数子空间，固定 $j$ 后的 $D_j$ 子空间维数也至多 $aN$。对 $N$ 个 $j$ 取并集，就能使 (10) 在该三次子空间上同时成立。

## 固定局部与增长秩

例如选取 $r$ 对互不相交的确定坐标，记 $Z_j=i\gamma_{u_j}\gamma_{v_j}$。对所有 $r\le N/2$ 和全部实数 $z_j$，同时有

$$
 \left\|\sum_{j=1}^r z_j Z_j P_I\right\|
 \le C_{b,\delta}\left(\sum_{j=1}^r z_j^2\right)^{1/2}
$$

对 $|I|\le N^{-2}e^{-\delta N}$ 成立。于是对窗内任意单位向量 $\psi$，每个这类确定配对的偏差平方和 $\sum_j |\langle\psi,Z_j\psi\rangle|^2$ 有常数上界。在窗口大到仍含指数多个态的情形，这也控制跨态矩阵元的同一平方和。可以在观测样本后选择 $z$，而配对须预选或属于所给的有限族。

这允许有限个方向有正常数偏差，尚不能处理原题中任一固定坐标的单态最坏偏差。另一个限制是 (1) 控制二次测试的均方根量级，未证明 $\|P_I (Q(B)^2-|B|^2 I)P_I\|=o(|B|^2)$。后者是更强的中心化结论。
