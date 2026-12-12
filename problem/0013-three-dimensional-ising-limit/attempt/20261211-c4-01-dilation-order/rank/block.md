# 两窗的行列式表示和任意多窗的倒根误差

本端 ising-c4-01。候选。固定有限零场二体铁磁图，或其自由耗尽及题定三维临界磁化场的实际切线。只用 Lee–Yang 近似、二元实稳定多项式表示及谱计算。所有窗非负，允许重叠。格上先用有限支撑，实际切线可用光滑紧支体窗，或按二点方差范数逼近的正窗。无需尺度律。有限图以 $X(f)=\sum_i f_i\sigma_i$，记
$$
              M(w)=E e^{i X(w)},\qquad G(f,g)=E X(f) X(g).
$$
正根倒数 $\lambda_j$ 按非增排列，计重数，不足时补零。$F=\lambda_1$，$V(f)=G(f,f)$。

## 主结论

设 $f=\sum_{i=1}^m f_i$，令 $\rho$ 为把所有 $\lambda_j(f_i)$ 合并重排的序列。则
$$
 \boxed{\begin{aligned}
        \sum_{j\le k}\lambda_j(f)&\ge \sum_{j\le k}\rho_j
                                               &&(k\ge1),\\
        \sum_{j\ge1}(\lambda_j(f)-\rho_j)^2
                      &\le\sum_{i<l}G(f_i,f_l).
 \end{aligned}}                                                     \tag{1}
$$
对任一 $p\ge2$ 亦有
$$
       \sum_j|\lambda_j(f)-\rho_j|^p
                    \le S_p(f)-\sum_i S_p(f_i),\qquad
                S_p(w)=\sum_j\lambda_j(w)^p.                       \tag{2}
$$
任意 $p\ge1$ 的幂和均超可加，容许无穷。特别是 $F(f)$ 在 $\max_i F(f_i)$ 与此最大值加上全交叉协方差平方根之间，与各块自身方差无关。两窗 $f,g$ 有加强
$$
  \boxed{\qquad
      (F(f+g)-F(f))(F(f+g)-F(g))\le G(f,g).
  \qquad}                                                          \tag{3}
$$
另有相位法，见[交叉项 (1)](../audit/split.md)。式 (1) 包含**全部根**的同时估计，不需要首根或高排名简单性。

## 二元实稳定近似

有限图上取两窗 $f,g$，并令
$$
      P_N(t,s)= E\prod_j
          (1+i t f_j\sigma_j/N)^N (1+i s g_j\sigma_j/N)^N.
$$
在复紧集上一致趋于 $M(t f+s g)$。由全局翻号，$P_N$ 有实系数，且 $P_N(-t,-s)=P_N(t,s)$。若 $t,s$ 的虚部都正，提出全负自旋项的相应因子，在每站留下活动量
$$
             \left(\frac{1+i t f_j/N}{1-i t f_j/N}
                   \frac{1+i s g_j/N}{1-i s g_j/N}\right)^N .
$$
只要至少一个权正，模就小于一。零权站的活动量先以小于一的常数逼近，再用 Hurwitz，极限不恒零由 $P_N(0,0)=1$ 保证。Lee–Yang 说明 $P_N$ 是二元实稳定多项式。逐站把两个括号分开，可以精确保留
$$
                -\partial_t\partial_s\log P_N(0,0)=G(f,g).
                                                                    \tag{4}
$$
纯二次导数对应的方差则分别少 $\sum_j f_j^2/N$ 与 $\sum_j g_j^2/N$。

使用 [Borcea–Brändén, *Multivariate Pólya–Schur classification problems in the Weyl algebra*, Corollary 6.7, p. 28](https://arxiv.org/pdf/math/0606360#page=28)。对每个这样的非常数多项式有实对称矩阵 $A,B,C$，$A,B\succeq0$，满足
$$
                P_N(t,s)=\det(C+t A+s B)/\det C .
$$
这里**不要求** $C$ 正定，因原点处取值一，$C$ 可逆即可。常数情形用空矩阵。定义
$$
 \begin{aligned}
   L&=(A^{1/2}\quad B^{1/2}),\\
   T&=-L^*C^{-1}L=
                   \begin{pmatrix}D&Q\\Q^*&E\end{pmatrix},\\
   D&=-A^{1/2}C^{-1}A^{1/2},\qquad E=-B^{1/2}C^{-1}B^{1/2}.
 \end{aligned}
$$
矩形矩阵相乘的行列式恒等式给
$$
 \boxed{\quad
       P_N(t,s)=\det\left(I-T
                                 \begin{pmatrix}tI&0\\0&sI\end{pmatrix}\right),
                 \qquad \operatorname{Tr}Q^*Q=G(f,g).
       \quad}                                                       \tag{5}
$$
后一式用 (4) 或直接对原来的行列式求混合导数。令 $t=s$，或分别令一者为零，知 $T,D,E$ 的非零特征值就是合窗、第一窗、第二窗的相应多项式根的倒数。三个谱分别正负成对，因各一元多项式皆偶。

## 前缀与总平方代价

在 $D,E$ 的特征基中，选取两表合并的前 $k$ 个正特征值对应的坐标向量。$T$ 在这些正交向量上的二次型之和恰为相应合并前缀。另一方面 $T$ 在任意至多 $k$ 个正交单位向量上的二次型之和不超过其前 $k$ 个正特征值之和。因为在 $T$ 的特征基中，这是以 $[0,1]$ 中、和至多为 $k$ 的权加权特征值。故得 (1) 第一式的两窗多项式版本。

对每个固定正排名，$P_N$ 沿三条射线的正倒根趋于对应 $M$ 的正倒根，按实根性、局部一致收敛和小圆计数。于是任一固定前缀传递到有限图、无限体积自由态及切线。这里不需要各个 $N$ 之间的矩阵相容。任意有限份数由归纳，因为两表并集的前缀是把名额分给两表后单独前缀和的最大值，保持各自的前缀序。**无需**三变量或更高维的线性行列式表示。

记 $a_j=\lambda_j(f)$。对任意非负非增表 $b_j$，有限截断后分部求和，
$$
                       \sum_{j\le k} b_j(a_j-\rho_j)\ge0 .
$$
取 $b_j=\rho_j$，得
$$
           \sum_{j\le k}(a_j-\rho_j)^2
                      \le\sum_{j\le k}(a_j^2-\rho_j^2).
$$
令 $k\to\infty$，由 $2\sum_j\lambda_j(w)^2=V(w)$，右端正好为 $\sum_{i<l} G(f_i,f_l)$。有限图及有限支撑原格用有界读数排除高斯因子，实际切线用 t13s [严格次二次增长 (5)][ray]。面窗可用[热迹稿的增长界](../walk/strain.md#平面窗的乘积)，有限二点能量测度用[方差逼近](../terminal/measure.md#由平滑源逼近)。也可在格上先取任意有限项的不等式再取极限，末步只需交叉协方差收敛。

同理取 $b_j=p\rho_j^{p-1}$。对 $p\ge1$，凸性给每个前缀的幂和序。对 $p\ge2$ 还有
$$
                 x^p-y^p-py^{p-1}(x-y)\ge |x-y|^p
                                 \qquad(x,y\ge0).
$$
当 $x\ge y$，对 $p[(y+t)^{p-1}-y^{p-1}]\ge p t^{p-1}$ 积分。当 $x\le y$，对 $p[y^{p-1}-(y-t)^{p-1}]\ge p t^{p-1}$ 积分。即得 (2)。

## 两窗的额外结论

对 $T$ 的单位向量 $(u,v)$，二次型上盖为
$$
     F_N(f)\|u\|^2+F_N(g)\|v\|^2+
                            2\sqrt{G(f,g)}\|u\|\|v\|,
$$
因 $\|Q\|_{\rm op}\le\sqrt{\operatorname{Tr}Q^*Q}$。这里 $F_N$ 表相应多项式的首根倒数。取右端二阶矩阵的最大特征值，再按固定排名取极限即得 (3)。

同一论证可分别去掉 $D,E$ 中的前 $j-1,k-1$ 个正特征向量。所余子空间余维至多 $j+k-2$，故
$$
 \begin{aligned}
    \lambda_{j+k-1}(f+g)
      &\le\frac{\lambda_j(f)+\lambda_k(g)
                +\sqrt{(\lambda_j(f)-\lambda_k(g))^2+4G(f,g)}}2.
 \end{aligned}                                                      \tag{6}
$$
若 $\lambda_j(f)$ 大于 $\lambda_k(g)$，右端还至多为 $\lambda_j(f)+G(f,g)/(\lambda_j(f)-\lambda_k(g))$。这在有间隙时把平方根误差换成一次误差。按固定排名传递同上。另有 $\lambda_j(f+g)\ge\max(\lambda_j(f),\lambda_j(g))$，因为取 $D$ 或 $E$ 的相应正谱子空间即可。

## 二次估计的局限

(1) 的无量纲代价只含不同块的二点配对，块数不限。在把全排名比较的最优比列重标度到目标根一时，小交叉代价可使两边的宏观谱与各自小块的并集同近。若组间交叉不小，该式仍须付实际协方差。二元表示没有直接给出比较两条格距列的同基算子序。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
