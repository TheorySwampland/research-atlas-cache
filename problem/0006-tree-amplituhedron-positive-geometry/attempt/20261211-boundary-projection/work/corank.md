# 余秩一投影的区间秩定理

本次另得的条件定理稿，待专项复核。它对余秩一和下列指定表示适用。[原题反例](../proof.md) 使用余秩二，不依赖本文。它不预设一般 $m=4$ 命题成立。区间可相交、可嵌套，且不限制数目。下述证明在复数域中进行。

## 定理

设 $E=\mathbb C^n$，$1\le k<n$，$\Pi\subset\operatorname{Gr}(k,E)$ 为 positroid 簇。假设以下两种表示至少有一种成立。

* 在某个固定的列排列下，$\Pi$ 是若干**线性次序**区间 $I$ 上列秩上界 $\operatorname{rk}(M_I)\le r_I$ 的全体解。$M$ 是行空间为 $V\in\Pi$ 的满行秩矩阵。
* 对偶簇 $\{V^\perp:V\in\Pi\}\subset\operatorname{Gr}(n-k,E^*)$ 有上述表示，允许另选列排列。

令 $B=\operatorname{Gr}(k+1,E)$，$\Gamma=\{(V,H): V\in\Pi,\ H\in B,\ V\subset H\}$，$X$ 为其约化像，$q:\Gamma\to X$ 为投影。则

$$
\mathcal O_X\xrightarrow{\sim} Rq_*\mathcal O_\Gamma.
$$

因此 $X$ 正规且有有理奇点。对每条所有坐标均非零的直线 $K\subset E$，$\Pi$ 在 $\operatorname{Gr}(k,E/K)$ 中的商映射像闭包也正规且有有理奇点。结论不依赖于该映射是否双有理。

只要求一种线性次序同时容纳所需的秩条件。不能让每个条件分别选择自己的切口，再直接使用本定理。特别地，原始循环区间表示未必满足假设。

## 矩阵分解中的行次数

取 $s=k$ 或 $s=n-k$，$F=\mathbb C^s$。以 $s\times n$ 的通用矩阵为 $F\to E$ 的行标架，对偶情形以 $E^*$ 代 $E$。设 $R$ 为矩阵坐标环，$J$ 为上述每个区间的所有 $(r_I+1)$ 阶子式所生成的理想，略去无效上界。列排列已预先完成。

[Seccia，Knutson ideals of generic matrices，v1，定理 2.1 和推论 2.4](https://arxiv.org/pdf/2101.06496v1) 的假设为通用矩阵、连续列组或行组、每组给定子式阶数，可用同一个对角项序。此处 $s<n$，所有组均取全行及连续列。在每组内取标准的对角子式 Gröbner 基，其并就是 $J$ 的 Gröbner 基。$r_I=0$ 时只需把对应列变量置零，删列后其它区间仍为区间，必要时可在最右侧增添未参与条件的自由列以保证行数小于列数。因此初始理想的生成单项式均在每一行次数至多一，且平方自由。特别地 $J$ 根性成立，满秩标架开集上定义的正是所需约化原像。低秩处是否有额外分支不影响论证。

令 $\mathrm{GL}(F)$ 按 $g\cdot M=M\circ g^{-1}$ 作用于线性映射，所以坐标一次式为 $F\otimes E^*$。在特征零可取等变极小分次自由分解，方法是逐次等变分裂各次最小生成元到其模中的提升。第 $j$ 项去掉次数移位后形如

$$
R\otimes\bigoplus_\lambda (\mathbb S_\lambda F)^{\oplus m_{j,\lambda}},
\qquad m_{j,\lambda}>0\ \Longrightarrow\ \lambda_1\le j.
\tag{1}
$$

为证明不等式，按行次数多分次。初始理想商环的 Taylor 分解在第 $j$ 项以 $j$ 个生成单项式的最小公倍式为次数标记，所以每一行的次数至多 $j$。特别地对应的 $\operatorname{Tor}_j(-,\mathbb C)$ 具有同一界。到初始理想的 Gröbner 平坦退化保持行分次。将各行多次数的 Koszul 复形单独取出，所得有限自由复形的同调维数在特殊纤维只会增加，故同一界对 $R/J$ 成立。极小生成元空间就是这些 Tor 空间，且为多项式表示。每个不可约分量包含最高权 $\lambda$ 本身作为行权，给出 (1)。第零项是 $R$，以后各项无平凡权。

限制到满秩标架开集，通过主 $\mathrm{GL}(F)$ 丛下降，得到 $\mathcal O_\Pi$ 在 Grassmannian 上的局部自由分解。令 $S$ 为 $\operatorname{Gr}(k,E)$ 的万有子丛，$Q=E/S$。原表示中 $\mathbb S_\lambda F$ 下降为 $\mathbb S_\lambda S$，对偶表示中为 $\mathbb S_\lambda Q^*$。这是因为标架 $M$ 将向量 $v$ 送到 $M(v)$，而 $M\circ g^{-1}$ 与 $gv$ 有同样的像。分次移位不额外引入行列式扭转，行作用已计入 (1)。

## 旗映射

在部分旗关联空间 $P=\operatorname{Fl}(k,k+1;E)$ 上记两投影为 $p:P\to\operatorname{Gr}(k,E)$ 和 $q_0:P\to B$。由于 $p$ 是射影丛，刚取得的分解拉回仍正合，分解的是 $\mathcal O_\Gamma$。这里先在可变 $H$ 的关联空间上做这一步，避免了固定 $K$ 的非平坦性问题。

$q_0$ 的纤维为 $\mathbb P(H^*)$，参数是超平面 $V\subset H$。对每个 $j>0$ 和 (1) 中的 $\lambda$，纤维上相应丛的上同调在所有 $h\ge j$ 消失。

* 原表示中 $S$ 在纤维上是 $\Omega^1(1)$。Borel–Weil–Bott 权为 $(-\lambda_k,\ldots,-\lambda_1,0)$，补零到 $k$ 部。加阶梯后，前块逆序列出为 $i-\lambda_i$，$1\le i\le k$，末项为零。出现零则全消失，否则唯一可能的度是 $h=\#\{i:\lambda_i>i\}\le\lambda_1-1<j$。
* 对偶表示中有正合列 $0\to H^\perp\to V^\perp\to(H/V)^*\to0$，末项为 $\mathcal O(-1)$。Schur 函子分层的线丛扭转为 $\mathcal O(-t)$，其中 $0\le t\le\lambda_1$，因为分给单个线丛的方格组成水平条。除度零外仅在 $t\ge k+1$ 时可有第 $k$ 次上同调，此时 $k<t\le j$。逐层使用长正合列即得断言。

射影丛局部平凡，上述计算也给出相应高阶直像消失。于是推前分解的谱序列中，第 $j>0$ 项只有总度 $h-j<0$ 的贡献。总度零只来自第零项的 $\mathcal O_B$。故所有正阶直像为零，且自然映射 $\mathcal O_B\to(q_0)_*\mathcal O_\Gamma$ 满射。源 $\Gamma$ 为整簇，这个商就是约化像的结构层，证明导出同构。

$\Pi$ 的正规性及有理奇点由 [Knutson–Lam–Speyer](https://arxiv.org/abs/1111.3660) 保证，$\Gamma$ 为其上的射影丛，故同样满足。导出同构与 [Kovács，Singularities of stable varieties，定理 10.2 及注 10.3](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__Singularities_of_stable_varieties.pdf) 即得 $X$ 的有理奇点，毋需假设 $q$ 双有理。正规性也可在仿射开集上从 $q_*\mathcal O_\Gamma=\mathcal O_X$ 直接得到。

## 固定核线

取 $T\subset\mathbb P(E)$ 为所有坐标非零的直线开集。令 $J_X=\{(H,K):H\in X, K\in T, K\subset H\}$。这是 $X$ 上射影丛的开集，正规且有有理奇点。对角环面保持 $\Pi$，从而保持 $X$。将 $K$ 的首坐标归一为一，以各坐标作对角矩阵，就得到 $J_X\simeq T\times X_{K_0}$，其中 $K_0=\mathbb C(1,\ldots,1)$，$X_{K_0}$ 是关联映射在 $K_0$ 的纤维。因此每个 $X_K$ 都正规且有有理奇点。

为确认该纤维正是商像闭包，在 $\Gamma$ 上再取 $K\subset H$ 的直线丛，限制 $K\in T$。$K\not\subset V$ 为非空稠密开条件，因为存在所有坐标非零而不在任给 $V$ 内的向量，可取 $H=V+K$。其像在 $J_X$ 中稠密，且上述对角乘积分解同时平凡化这部分像，因而在每个固定 $K$ 的纤维中也稠密。识别 $H\mapsto H/K$ 即完成证明。

## 范围和例子

例如 $k=4,n=9$ 时秩条件 $r(34)\le1,\ r(567)\le2,\ r(789)\le2,\ r(56789)\le3$ 包含交叉区间，原有层状子集定理不能直接容纳，本定理无需另构目标坐标。适用条件仅涉及复簇表示，未将重排列视为保持实定向的操作。

在一般余秩 $c>1$ 时，原表示对应中心 Grassmannian 的 Bott 次数可为 $cp$，其中 $p$ 是跨过末尾整块的行数。$\lambda_1\le j$ 不足以推出 $cp<j$。例如 $c=2$，$j=4$，$\lambda=(4,4)$ 允许 $p=2$。本证明也未把一般的循环区间条件约化到线性次序的区间条件。复制相交的列后再相等化时，重复的秩约束可能导致超额交，不能未经检查将分解按该对角线拉回。
