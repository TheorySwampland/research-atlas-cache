# 独立高斯三次探针的分时 Wick 公式

**结论**　取 [#63](../../problem.md) 的真实四次模型，令 $h=\sqrt N H/4$，$\alpha_t(X)=e^{ith}Xe^{-ith}$。以下 $P,Q$ 独立地遍历 $H$ 的全部宽度至多 $N^{-2}e^{-\delta N}$ 的能窗投影，$0<\delta\le1$ 固定。可以取全空间投影或限制宇称。$P,Q$ 可以来自不同能量，选择时可以看全部探针。取固定个独立实高斯三次探针 $Z_1,\ldots,Z_l$，每个按 [mixed.md](mixed.md) 归一化且共同独立于 $H$。写

$$
 Z_a(t)=\alpha_t(Z_a),\qquad
 X(v,t)=\alpha_t(\gamma(v)),\qquad
 C(t,s)=\frac1N\sum_i X(e_i,t)X(e_i,s).
$$

$C(t,s)$ 是算符。对任意固定长度至多 $r$ 的有序乘积 $W$，每个因子可取 $Z_a(t)$ 或 $X(v,t)$，$v$ 是任意实单位方向，允许重复探针及重复方向。定义 $\mathcal W(W)$ 如下。

* 只把相同编号 $a$ 的三次探针两两配对。若无法配完则结果为零。
* 对每一组配对，把配对位置 $(i,j)$ 按 $i<j$ 写出，各对按 $i$ 递增排列。取将原词位置排列为这些相邻的对、再接上所有单根因子原顺序时的置换符号。
* 依次把每对换成 $C(t_i,t_j)^3$，保留单根因子的原序乘积，乘上述符号，对所有配对求和。空乘积取 $I$。

存在 $c,c_0,C>0$，可以依赖 $\delta,r,l$，使以至少 $1-Ce^{-cN}$ 的概率，对以上全部选择及 $|t_j|\le T\le c_0\log\log N$ 同时有

$$
 \boxed{\quad
 \|P(W-\mathcal W(W))Q\|
 \le C e^{CT}/\sqrt{\log N}.
 \quad}
 \tag{1}
$$

可取 $c_0$ 使右侧至多 $C(\log N)^{-1/4}$。特别地，对固定有界物理时间，误差为 $O(1/\sqrt{\log N})$。不把 $C(t,s)$ 当作标量。第一个例子是

$$
 P Z_a(t) Z_b(s) Q
 =\delta_{ab} P C(t,s)^3 Q+O_{\rm op}(e^{CT}/\sqrt{\log N}).
 \tag{2}
$$

下文还给出只在一侧压缩的反对易子公式。这个结果要求**探针的无序独立于定义能窗的无序**，因而不能将 $Z_a$ 直接替换为 $-i[h,\gamma_a]$。

## 两个窗口

在 [mixed.md (3)](mixed.md) 的共同事件上，$P$ 和 $Q$ 分别满足那里的两条转移界。对给定 $H$ 后选定的最高阶不超过 $d$ 的乘子 $A,B$，若它们不使用待抽取的三次高斯 $Z$，则除条件概率至多 $e^{-bN}$ 外，

$$
 \|P A Z B Q\|
 \le C_{b,\delta}(1+d)(\log N)^{-1/2}\|A\|\,\|B\|.
 \tag{3}
$$

确实，将该文自伴扩张的上右块换成
$\binom N3^{-1/2}P A\Gamma_J B Q$。
两端方差分别用 $Q$ 和 $P$ 的 (7)。中间位置的两个正矩阵分别为 $PXP$ 和 $QYQ$，(5) 对两者分别适用，故 (6) 不变。其余分部积分和矩估计逐项相同。用放大的 $b$ 可以支付所有谱窗对，个数至多 $2^{2N+O(1)}$。

## 独立探针的共同条带

这里需要的是三次随机和本身的有界性，按三次系数的绝对值逐项求和会有随 $N$ 增长的损失。对一个探针 $Z$，存在绝对常数 $\rho,C,c>0$，使

$$
 \Pr\!\left(\sup_{|\operatorname{Im}z|\le \rho}
             \|\alpha_z(Z)\|\le C\right)\ge1-Ce^{-cN}.
 \tag{4}
$$

为证 (4)，在原方向之外加入两根 Majorana $\gamma_a,\gamma_b$，取 $N+2$ 根上的独立四次样本 $\widehat h$，令每个四次系数的标准差为 $1/(2\sqrt{\binom{N-1}3})$，即保留旧的物理归一化。与 $N+2$ 根的物理归一化只差一致有界的倍数。取不含新标号的部分为 $h$，含 $a$ 不含 $b$ 的部分的系数给出 $Z$，再独立补上其他系数。原 Clifford 代数在扩大的表示中仍保范数。对 $d=a,b$ 记 $\sigma_d(A)=\gamma_d A\gamma_d$。在偶数阶上 $(1+\sigma_d)/2$ 删除所有含 $d$ 的分量。因此

$$
 h=\tfrac14(1+\sigma_a)(1+\sigma_b)\widehat h,\qquad
 \pm Z=\tfrac12(1-\sigma_b)\big(-i[\widehat h,\gamma_a]\big).
$$

第二式使用奇数阶上 $\sigma_b$ 对不含 $b$ 的项取负号，统一正负号只取决于坐标顺序及高斯系数的定向。

由 [diffusion.md (3)](diffusion.md) 引用的虚时间界，在一个固定条带内，新系统中每根 Majorana 的演化及其一次导数有常数界，失败概率 $Ce^{-cN}$。这里用的 Jacobian 估计只需偶数个生成元和四次高斯方差的对应界，不用正宇称无简并的模八条件。故在稍小条带上 $\alpha_z^{\widehat h}(Z)$ 和 $\alpha_z^{\widehat h}(\widehat h-h)$ 都有常数界。后一项由
$\widehat h-\sigma_d\widehat h=[\widehat h,\gamma_d]\gamma_d$
和对两个标号作望远镜相减得到。

令 $U(z)=e^{izh}e^{-iz\widehat h}$。有 $U'(z)=-i U(z)\alpha_z^{\widehat h}(\widehat h-h)$。在虚轴上长度至多 $\rho$ 的线段积分，得到 $U$ 与 $U^{-1}$ 的常数范数界。将 $\alpha_z^{\widehat h}(Z)$ 用 $U(z)$ 共轭再作任意实时间平移即得 (4)。有限个探针和独立副本可取一次共同事件。此处未在给定探针的条带事件后再改变其高斯律。

## 条件于原样本的集中

设 $\mathbf Z$ 表示全部探针，$\widetilde{\mathbf Z}$ 是独立副本。取

$$
 \mathbf Z_\theta=\mathbf Z\cos\theta+\widetilde{\mathbf Z}\sin\theta,\qquad
 \dot{\mathbf Z}_\theta=-\mathbf Z\sin\theta+\widetilde{\mathbf Z}\cos\theta .
$$

固定 $\theta$ 时二者独立。对 $P W(\mathbf Z_\theta) Q$ 求一次导数，每一项只有一个位置 $j$ 使用 $\dot Z_{\theta,a}$。把整词作时间平移 $-t_j$，范数不变，因为 $P,Q$ 与 $h$ 对易。导数项的范数因而成为

$$
 \|P A\,\dot Z_{\theta,a}\, B Q\| ,
 \tag{5}
$$

其余因子只使用 $\mathbf Z_\theta$ 与 $H$，各相对时间在 $[-2T,2T]$ 内。

对每个其余因子 $F(s)$，$F$ 是 $X(v,\cdot)$ 或 $Z_{\theta,a}(\cdot)$，由 (4) 和单根条带界，用 $u=\tanh(\pi s/(4\rho))$ 展开

$$
 F(s)=\sum_{k\ge0}u^k F_k,\qquad
 \deg_{\rm Clifford} F_k\le 3+2k,\qquad \|F_k\|\le C.
 \tag{6}
$$

次数界由每次与 $h$ 取交换子最多升二阶得到。先截断到 $k\le N$。对所有乘积系数用 (3)，取网时固定 $\theta$ 而不条件于 $\dot{\mathbf Z}_\theta$ 的任何事件。累计的失败概率可以取 $Ce^{-cN}$，因为每个角只用一次 $\mathbf Z_\theta$ 的条带事件，至多 $(N+1)^r$ 组次数。若要允许任意单根方向，对各个位置独立取半径 $1/(4r+4)$ 的欧氏球面网，大小总计 $\exp(O_r(N))$。每个乘积系数关于这些方向多线性，逐次替换吸收小于一半的全局上确界即可。

因此对所有相对时间，(5) 受下式控制，

$$
 \frac{C_r}{\sqrt{\log N}}\sum_{k_1,\ldots,k_f\ge0}
       (1+k_1+\cdots+k_f)\,\xi^{k_1+\cdots+k_f}
 + O(N^{-3})
 \le\frac{C_r e^{C_r T}}{\sqrt{\log N}},
 \qquad \xi=\tanh(\pi T/(2\rho)),\quad f\le r-1.
 \tag{7}
$$

因 $1-\xi\ge c e^{-C T}$，超过 $N$ 的展开尾项连同 $\|\dot Z_{\theta,a}\|\le C$ 的乘积可由几何和界为 $O(N^{-3})$。这里同时取 [cubic.md (4)](cubic.md) 的范数界。整个导数在 $\theta$ 上是次数至多 $r$ 的三角多项式，故只需在 $2r+1$ 个等距角上用上述证明，离散 Fourier 反演使全圆上界至多再乘 $2r+1$。积分得到

$$
 \sup_{P,Q,W}
 \|P(W(\mathbf Z)-W(\widetilde{\mathbf Z}))Q\|
 \le C_r e^{C_r T}/\sqrt{\log N}
 \tag{8}
$$

以联合概率至少 $1-Ce^{-cN}$ 成立。这里和下文的同时性可将右侧每个时间配置取 $T=\max_j |t_j|$，因为 (6) 的系数事件与时间无关。

在坏事件上，左侧可由 $C_r(1+\sum_a\|Z_a\|+\sum_a\|\widetilde Z_a\|)^r$ 控制，后者有一致有界二阶矩，仍由 [cubic.md (4)](cubic.md)。以 Cauchy–Schwarz 和 Markov 不等式，除 $H,\mathbf Z$ 的概率 $Ce^{-c'N}$ 外，给定这两者后坏事件对副本积分的贡献为 $O(e^{-c'N})$。所以 (8) 右侧也控制

$$
 \|P(W(\mathbf Z)-\mathbb E_{\mathbf Z} W(\mathbf Z))Q\|
$$

至多增加指数小项。期望只对探针取，原四次样本、方向、时刻及词的模式均固定。

## 配对和算符顺序

给定 $H$，按实高斯 Wick 公式计算 $\mathbb E_{\mathbf Z} W$。对每个配对，令一对位置共用一个均匀三元组 $J$，不同对的三元组独立。每处探针由相应的 $\Gamma_J(t)$ 替代。这正是高斯协方差 $\delta_{ab}\delta_{JK}/\binom N3$ 的求和。不同三元组有交的概率至多 $C_r/N$，实时间各因子保范数，故可以先在所有自由标号互异的条件下计算。

把一对三元组移到一起时，每跨过另一个三元组或一根指定方向，主项改一次符号。误差按 [retarded.md (7)–(8)](retarded.md) 的换序估计为 $O_r(e^{C_r T}/\sqrt N)$。具体地，跨过指定方向时用 [response.md (4)](response.md)，只对被交换的三元组中的一根自由标号作平均。该标号出现两次，交换处是首次时左侧因子不依赖它，是末次时右侧不依赖它，行或列 Cauchy–Schwarz 即得。相邻三元组对的平均为 $C(t_i,t_j)^3+O(e^{CT}/\sqrt N)$，这是 [retarded.md (8)](retarded.md) 的三次式。用回独立标号只需再付 $C_r/N$。由配对数只依赖 $r$，有

$$
 \|\mathbb E_{\mathbf Z} W-\mathcal W(W)\|
 \le C_r e^{C_r T}/\sqrt N .
 \tag{9}
$$

这一估计在整个物理空间成立。与 (8) 的条件期望版本合并即得 (1)。

## 只在输入侧限制能窗

记 $K(t,s)=(C(t,s)^3+C(s,t)^3)/2$。对任意上述有限长度的词 $W_0$，允许使用相同探针和方向，有

$$
 \boxed{\quad
 \left\|\big(\{Z_a(t),Z_b(s)\}
       -2\delta_{ab} K(t,s)\big)W_0 P\right\|
 \le C_r e^{C_r T}(\log N)^{-1/4}.
 \quad}
 \tag{10}
$$

同样有 $\|\{Z_a(t),X(v,s)\}W_0 P\|\le C_r e^{C_r T}(\log N)^{-1/4}$。尤其 $t=s=0$ 时，

$$
 \|(Z_a^2-I)W_0P\|\le C_r e^{C_r T}(\log N)^{-1/4}.
 \tag{11}
$$

说明 (10) 的平方展开。允许在 (1) 中插入有限个 $C(u,v)$，将它写成两个单根因子的平均即可。主项中可以把这些 $C$ 移到任何位置，每交换一次的范数误差为 $O_r(e^{C_r T}/\sqrt N)$。这是因为 $C$ 中两次出现的自由标号跨过单根时总符号为正，误差仍用上节的行列估计。跨过另一个 $C$ 也可直接用 [retarded.md (8)](retarded.md)。这里仅在计算 $\mathcal W$ 时需要移动它们，所有未配对的三次探针都已经消去。

现在对 (10) 左边算符取伴随乘本身，使用长度上界扩大到足以包括平方展开的 (1)。处理右侧相邻两个探针的反对易子时，若两者不配成一对，两种次序下将所有原配对保留，符号相反，所得因子只可能因各对先后排列而不同，按上述交换估计相消。若它们互相配对，则 $a=b$ 且两种次序给出 $C(t,s)^3+C(s,t)^3$。这正与显式减去的项抵消。故平方的范数至多为 $C_r e^{C_r T}/\sqrt{\log N}$，开方即得 (10)。对一个单根和一个探针，只有不互配的情形，得到后一结论。令 $a=b$、$t=s=0$ 得 (11)。

在 (10) 中，压缩只出现在输入侧，$W_0$ 可以包含原探针的其他时间值。若把 $H$ 改为也含这些探针耦合的扩大系统，(4) 的证明依然给出动力学条带，但 (3) 对其谱投影的条件独立性已经丢失。这里尚未把原系统的窄窗估计转给该扩大系统的精确本征态。
