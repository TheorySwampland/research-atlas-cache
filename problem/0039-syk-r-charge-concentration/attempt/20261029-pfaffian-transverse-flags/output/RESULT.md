# 本轮结果：深度一 five-shadow 的两套实际方程统一闭合

日期：2026-10-29。状态：下述实际 raw-source 排除已证明，包含全部奇数
\(q\ge11\)，不要求响应秩七。完整二阶 eta compound、第一壁及原始 RC
仍未闭合。

## 1. 主定理及其准确范围

设 \(q=2h+1\ge11\)，\(r=h+1\)，\(\dim U=q\)，
\(Z=E_{2r}\otimes H_2\)。保留实际 body 分解

\[
\Lambda Z=\bigoplus_{a+b\le r}
V_{\operatorname{Sp}(E)}(2^a,1^b)\otimes M_{a,b},
\qquad s=r-a-b.
\tag{1.1}
\]

深度一、\(b=2\) 的 multiplicity module 是 \(M=M_{r-3,2}\)。
临界源为九维 \(M_1\)，二次乘法目标为九维 \(M_3\)。
对同一个实际 ternary net \(\Omega\)，记

\[
T_\Omega^M:\Lambda^2U\otimes M_1
\longrightarrow\Lambda^2U^*\otimes M_3,
\qquad T_\Omega^M=\Lambda^2\Omega.
\tag{1.2}
\]

**定理。** 对每个奇数 \(q\ge11\)，存在非空实际-net 开集，使得对所有
\(\Pi\in\operatorname{Gr}(2,M_1)\)，同时成立

\[
\boxed{
\dim S_2\Pi\le5
\quad\Longrightarrow\quad
\ker\bigl(T_\Omega^M|_{\Lambda^2U\otimes\Pi}\bigr)=0.}
\tag{1.3}
\]

换言之，这一个 module 内的非零系数秩二 raw source，其系数平面的
joint quadratic shadow 至少为六。这个结论**不要求**
\(c(K)=7\)，也不要求辅助 bivectors 的 wedge 为零。

此前已知的 body 五影平面仍然确实存在，其完整参数空间仍是
\(\mathbb P^1\times\mathbb P^2\)。本轮证明的是这些平面不能与
同一实际矩阵的全部 compound 系数同时组成 raw kernel。
证明见 [transverse-incidence.md，§§8--10](../work/transverse-incidence.md)。

### 对原响应秩七剩余的直接推论

若完整 raw source 的系数秩为二，辅助系数平面为 \(K\)，且
\(c(K)=7\)，则其整个深度一 \(b=2\) isotypic projection 为零，
包括全部 symplectic multiplicities。

理由是该层已有精确关系

\[
\dim S_2\mathcal S=5,\qquad D_a=\ker C_K.
\tag{1.4}
\]

对 symplectic 因子任取线性泛函，若投影非零，既有 rank-one raw
排除使它仍为系数秩二；它的二次影至多为五，因而被 (1.3) 排除。
所以所有这类泛函的投影均为零。此处没有假设完整 eta 保持 body 分解。

## 2. 两套完整方程确实都被用到

上一轮的 body 分类及正 second-label rank-three-member 排除，把尚可能
出现的平面化为

\[
\Pi_\epsilon=\langle\beta,\delta+\epsilon\alpha\rangle,
\qquad\epsilon=0,1,
\tag{2.1}
\]

其中

\[
\alpha=xe^2,\qquad
\beta=2ye^2+3xef,\qquad
\delta=\tfrac13ze^2+2yef+xf^2.
\tag{2.2}
\]

写实际源为 \(B\otimes\beta+C\otimes(\delta+\epsilon\alpha)\)，
并保留字面系数

\[
\Lambda^2\Omega=x^2M_{xx}+xyM_{xy}+xzM_{xz}
+y^2M_{yy}+yzM_{yz}+z^2M_{zz}.
\tag{2.3}
\]

其完整五方程为

\[
\begin{aligned}
-4M_{xy}B+(8M_{xx}+\epsilon M_{yy})C&=0,\\
-(4M_{xz}+\tfrac32M_{yy})B+
(\tfrac43M_{xy}+\epsilon M_{yz})C&=0,\\
(\epsilon M_{zz}-\tfrac53M_{xz})C&=0,\\
M_{yz}B-(2M_{xz}+\tfrac13M_{yy})C&=0,\\
M_{zz}B-\tfrac13M_{yz}C&=0.
\end{aligned}
\tag{2.4}
\]

第三方程给出完整 polarized binary kernel。上一轮用最后两个方程得到
必要的 sandwich identity，但这没有闭合 (2.4)。本轮的关键是把
**第一、第二方程的实际矩阵块**加入，同时保留此前矩形块的端点条件。

## 3. 支撑分类：完整 Hankel 核与端点层

取 \(Z=\Omega_z\)，\(E=\epsilon Z/2-5\Omega_x/3\)。
二元 pencil 的 Pfaffian span 为 \(F\)，\(\dim F=m=h+1\)。
在其固定端点基 \(f_0,\ldots,f_h\) 中，第三方程的整个核有基

\[
C_j=\sum_{i=\max(0,2j+1-h)}^j
(-1)^i f_i\wedge f_{2j+1-i},\qquad0\le j<h.
\tag{3.1}
\]

本轮将 \(C=\sum a_jC_j\) 精确写为奇偶分块

\[
C=\begin{pmatrix}0&H\\-H^{\mathsf T}&0\end{pmatrix},
\qquad H_{ij}=a_{i+j}.
\tag{3.2}
\]

通过一个直接证明的二元 apolar 引理，非满秩 middle Hankel 层由唯一
长度方案控制，包含重复点。端点 \(u=f_h\) 属于支撑，当且仅当该
方案包含 \(\infty\)。具体参数预算为：

| 辅助 alternating rank | 所有 projective 系数的维数 | 端点在支撑中的维数 |
| --- | ---: | ---: |
| 2 | 1 | 0：唯一端点 tangent |
| 4 | 3 | 2 |
| 6，\(h\ge7\) | 5 | 4 |

在 \(h=5\) 的 rank-six 层，Hankel 矩阵是满秩三阶矩阵，不能断言
唯一长度三支撑方案；该层直接是四维 projective 参数族，支撑为整个
\(F\)，这已单独计入。证明与全部重复点公式见
[polarized-support.md](../work/polarized-support.md)。

## 4. 被完整方程固定的自由度

保留 \(U=F\oplus G\) 下的全部实际 skew blocks：

\[
Z=\begin{pmatrix}0&-D_0^{\mathsf T}\\D_0&K_0\end{pmatrix},
\quad E=\begin{pmatrix}0&-D_1^{\mathsf T}\\D_1&K_1\end{pmatrix},
\quad Y=\Omega_y=\begin{pmatrix}M&-T^{\mathsf T}\\T&K\end{pmatrix}.
\tag{4.1}
\]

这里 \(K_0,K_1,K\) 均未被置零。固定 binary pencil 后，
\(M,T,K\) 是同一个实际横向矩阵的自由块。
令 \(a=Mu\ne0\)、\(R=\ker M\)、\(N=MCM^{\mathsf T}\)。

最后两方程使 \(B_{GG}=0\)，并给出

\[
Q=D_0^{\mathsf T}b^{\mathsf T}
=\tfrac13MC+vu^{\mathsf T},\qquad N=3a\wedge v.
\tag{4.2}
\]

\(Q\) 的最后一行必须为零，因此还有精确端点条件

\[
\boxed{Ca=-3(u^{\mathsf T}v)u.}
\tag{4.3}
\]

令 \(S\) 是该 Pfaffian 基中的 regular nilpotent shift。
第一方程进一步强制

\[
\boxed{
v=\lambda(S+\tfrac{3\epsilon}{4}I)a,
\qquad N=3\lambda a\wedge Sa.}
\tag{4.4}
\]

因为 \(a_h=0\) 且 \(a\ne0\)，\(a,Sa\) 线性无关。
所以固定 \((M,C)\) 后，\(\lambda,v,b\) 全部唯一确定；不能再把
\(v\mapsto v+ta\) 当作未计入的自由参数。

最后方程与第二方程的 \(F^*\wedge F^*\) 块，把 \(B_{FF}\)
的全部剩余歧义压到 \(u\wedge R\)。在第二方程的
\(F^*\otimes G^*\) 块中，模去第一输出因子 \(\mathbb Ca\)，
该歧义消失，而实际自由 skew block \(K\) 的线性部分是

\[
-15\overline v(Kd)^{\mathsf T},\qquad d=D_0a\ne0.
\tag{4.5}
\]

当 \(N\ne0\) 时，\(\overline v\ne0\)，且
\(K\mapsto Kd\) 的秩恰为 \(h-1=m-2\)。因此完整系统在
这一自由块上增加至少 \(h-1\) 个独立条件。这是来自同一矩阵
实际系数的条件，不是独立 compound 的验秩。
完整推导见 [full-depth-one-system.md](../work/full-depth-one-system.md)。

## 5. 全部退化层的余维足够

继承的同时开集给出：\(m\) 奇数时 \(\dim R=1\)，
\(m\) 偶数时 \(\dim R=0\) 或 \(2\)，并且所有所需端点
都有 \(Mu\ne0\)。sandwich identity 使
\(\operatorname{rank}C\le2+2\dim R\)。

对非可分解 \(C\)，计入支撑、radical 的全部位置、projective
系数参数及完整三维 body-plane 参数后，\(N\ne0\) 的坏网余维下界为

| 横向维数与辅助层 | 完整方程给出的余维下界 |
| --- | ---: |
| \(m\) 奇数、rank four | \(2m-9\) |
| \(m\) 偶数、rank four、\(u\in\operatorname{supp}C\) | \(2m-9\) |
| \(m\) 偶数、rank four、\(u\notin\operatorname{supp}C\) | \(3m-14\) |
| \(m\) 偶数、rank six | \(3m-15\) |

\(N=0\) 时，非可分解的可能性只有 rank four，radical 是其支撑内的
Lagrangian 二平面。端点条件变为 \(M(u,\operatorname{supp}C)=0\)；
完整计数仍给出余维至少 \(2m-10>0\)。

最后，本轮直接处理 rank-two 辅助 bivectors，因而去掉了响应秩七
假设。\(N\ne0\) 时，用唯一端点 tangent 与其它一维系数族分别计数；
\(N=0\) 时，计入所有 \(R\cap\operatorname{supp}C\ne0\)
的退化位置，尤其保留
\(u\in\operatorname{supp}C+R\) 的特殊层。最小剩余余维为

\[
\boxed{m-5=\frac{q-9}{2}>0.}
\tag{5.1}
\]

这个下界针对继承的共同实际-net 开集内、新的 normal-form 坏集；
没有声称全部旧坏集的补集也具有这一余维。

所有条件均在实际矩阵空间内先按固定 binary pencil 计算，再加入
body 平面参数。完整 coefficient line 始终在 dual coefficient plane
中变化，未被替换为有限个方向。详见
[transverse-incidence.md](../work/transverse-incidence.md)。

## 6. 对原题的意义与仍然存在的缺口

上一轮交接列为首项的两套完整深度一、rank-two、five-shadow 方程，
本轮已统一排除；最小参数 \(q=11,13\) 也包含在证明中。

仍需解决的实际二阶层包括：

- 深度一但 quadratic shadow 至少六的 rank-two 源；
- 系数秩三的完整 \(G_L\)，其 body shadow 仍为五；
- \(b=2\) 的更高深度，以及更高 positive second labels；
- scalar null-power 分支与其它 scalar 平面；
- 更低响应层与一般更高系数秩，以及完整 coefficient-span-image
  incidence。

eta 的正确评估秩仍为

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\tag{6.1}
\]

本轮的 raw 排除可以在完整 cubic-primitive theorem 之后使用。
它没有把 eta-boundary 方程直接换成 raw 方程，也没有丢掉 incoming
image。二阶整体完成后，仍要处理同一实际矩阵的高阶 compounds，
或直接证明完整 corrected Schur residual 单射。第一壁

\[
\ker(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V
\]

尚未得到；更大 \(N\) 的归纳也尚未因此成立。

## 7. 核验与交接

本轮主证明经过独立解析交叉审核：完整 block 符号、自由参数、所有
radical 退化层、Hankel 非约化支撑方案、\(h=5\) 满秩例外和全部参数预算
均已检查。没有用有限 \(q,N\) 验秩替代统一证明。

- [审核记录](../work/review-block-incidence.md)
- [来源及既有结果范围](../source-audit.md)
- [当前交接](../work/HANDOFF.md)
