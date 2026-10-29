# 本批结果：完整 Grassmann-pencil 分支已闭合

日期：2026-10-28。本批沿上一尝试的实际 Pfaffian 路线继续，新增统一证明，
没有进行有限 $(q,N)$ 外代数验秩。完整二阶 compound 单射、第一壁
$H_C^{q+1}=0$ 和完整 generic RC 均仍未解决。

## 1. 最重要的新结论

令 $q=2h+1\ge9$、$r=h+1$，$\dim U=q$，
$Z=E_{2r}\otimes\mathbb C^2$。在同一实际 ternary alternating net
$\Omega$ 的一个非空 Zariski 开集上，定义完整剩余 raw source

\[
X_\Omega=\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right].
\]

本批证明：$X_\Omega$ 中不存在系数秩二、且辅助铅笔全部由 decomposable
bivectors 构成的非零向量。等价地，不存在

\[
u\wedge v\otimes\alpha+u\wedge w\otimes\beta\in X_\Omega,
\]

其中 $u,v,w$ 线性无关，$\alpha,\beta$ 线性无关。

这是 **全部 Grassmann auxiliary pencils** 的排除，允许铅笔随 $\Omega$
变化；覆盖 common vector 在 Pfaffian 曲面上、曲面外，以及曲面参数点
位于 body conic 上或曲线外的情形；覆盖所有 body channels 及其混合。因此
第一壁目标中的 $q=11,13$ 也在本定理范围内。

完整证明见 [common-pfaffian-pencil.md](../work/common-pfaffian-pencil.md)。
它将上一批仅对 conic first-interior scalar channel 的排除，推进为整个
全可分解辅助铅笔分支的统一排除。

## 2. 关键补链：从真实 body 关系到 binary compound

这个推进依赖三个相互衔接的新结果，而不是把辅助维数当成系数空间维数。

### 2.1 最小 body 线性 shadow 的精确分类

对任意实际 body 二平面 $\mathcal S\subset\Lambda^{2r-2}Z$，令
$S=\mathbb C[x_+,x_0,x_-]$ 表示三个真实 body forms 的作用。证明了

\[
\dim(S_1\mathcal S)\ge3.
\]

若等号成立，则整个 $\mathcal S$ 被同一个 singular body form $L$ 消灭，
且其所有 scalar body-type 投影均为零。证明使用实际 symplectic Lefschetz、
完整 first relation 和常秩矩阵铅笔的 adjugate；没有替换实际 body 模块。

其中一个独立有用的引理是：任何非共线长度三 scheme 的 quadratic ideal，
在临界次数的全部 $b>0$ body channels 上都具有零 annihilator，包含非约化
scheme、全部 symplectic multiplicities 及其混合。其证明只对完整 body
presentation 取 cokernel，并保留真实关系。

同时给出了正 body ideal 内的统一 sharpness 例子：在
$(a,b)=(r-4,4)$ 通道中，线性 shadow 确实可以只有三维。所以一个纯 body
命题不能把下界直接提高到四。该例仅是 body 例子，不是实际 raw kernel。

详细证明见 [body-rank-three.md](../work/body-rank-three.md)。

### 2.2 每条系数直线上的精确 compound 次数缺口

将同一个实际 net 限制到任意系数直线。由于其最大 Pfaffians 无共同
projective 零点，得到的 binary alternating pencil 在整条 $\mathbb P^1$
上恒有 corank one。Pfaffian 核线束为 $K=\mathcal O(-h)$；商束
$Q=\mathcal O^q/K$ 是 globally generated，且真实交替形式给出
$Q\simeq Q^*\otimes\mathcal O(1)$。从而

\[
Q\simeq\mathcal O(1)^h\oplus\mathcal O^h,
\qquad
\ker\Lambda^2\Omega
\simeq\mathcal O(1-h)^h\oplus\mathcal O(-h)^h.
\]

因此 $h\ge3$ 时，不存在非零线性多项式二阶 compound kernel。
更一般地，证明了全部 ordinary exterior compounds 的精确线束分裂及
多项式 kernel 维数公式。

这里的“每条直线”对同一个 net 同时成立，不需要另加一个随直线变化的
genericity 假设。详细证明见
[binary-compound-gap.md](../work/binary-compound-gap.md)。

### 2.3 真正 raw source 的线性 shadow 至少四维

继承的 adjacent-primitive 定理已把完整 raw kernel 放入三个 body forms
共同生成的正 ideal；继承的 body rank-at-most-two 定理说明该 ideal 中
每个非零系数的 quadratic image 至少三维。

如果实际 rank-two raw source 的线性 shadow 只有三维，2.1 给出共同
annihilator $L$。模去 $L$ 后，唯一线性关系可写成 $z\alpha=y\beta$。
完整 quadratic shadow 此时**恰为四维**：如果二元 cubic presentation
还有额外关系，将该 cubic 分解出一个 linear factor，就会得到某个
非零系数的 quadratic image 至多二维，与上述继承定理矛盾。

因此实际 raw 方程精确变成

\[
\bigl(\Lambda^2\Omega|_{L=0}\bigr)(yA+zB)=0.
\]

2.2 的真实 binary compound gap 排除此方程。于是对任意实际
rank-two raw source，不论其辅助铅笔是否可分解，都有

\[
\boxed{\dim(S_1\mathcal S)\ge4.}
\]

这没有否定 2.1 的 sharpness 例子；排除成立是因为这里进一步保留了同一
实际辅助矩阵的 compound 方程。

## 3. 如何闭合整个 Grassmann-pencil 分支

对尚未由旧证明排除的 common vector $u=P(t)$，有
$F=\Omega u=f_1L_1+f_2L_2$。raw 方程为
$F\wedge\Omega(v\alpha+w\beta)=0$，其中每一项来自同一 net。

本批计算了任意 body 两形式平面的完整 quotient：在通道
$M_{a,b}$、$s=r-a-b$ 中，

\[
M_{a,b}/(L_1,L_2)M_{a,b}
\simeq\operatorname{Sym}^bH\otimes
\mathbb C[L_3]/(L_3^{s+1}).
\]

中间 common annihilator 在 $b=0$ 时是一条 multiplicity line，在 $b>0$
时为零；这对 conic 和 nonisotropic 两类平面都成立。

在 scalar 通道，利用这一条 line 和多项式二元线性 syzygy 至多一维，
迫使三个原始矩阵把同一个辅助三空间送入某个至多四维空间。
在非 scalar 通道，中间 annihilator 为零，而 2.3 已将系数二平面的
线性 relation space 限制为至多二维，同样迫使真实 $3\to4$ 压缩。

完整 flag incidence 的最坏余维为 $2q-17>0$，所以 generic 实际 net
不存在这种压缩。这完成第 1 节定理。

这里没有将两生成元 cochain 复形错误地视为正合。事实上本批还计算出

\[
H_1(K(L_1,L_2;M_{a,b}))
\simeq
\bigl(\mathbb C[L_3]/L_3^{b+1}\bigr)(-s-1)^{2(s+1)}.
\]

在所需中间 cochain 次数，它具有恰好 $2(s+1)$ 个 multiplicity 维度。
这些非零 obstruction 均被保留；真正排除来源是实际矩阵压缩。
详见 [two-form-koszul.md](../work/two-form-koszul.md)。

## 4. 一类非可分解辅助铅笔也已排除

对每个奇数 $q\ge11$，还证明了 generic actual net 对所有
$t\in\mathbb P^2$ 同时满足

\[
\dim\sum_{i=1}^3\Omega_iR_t=6,
\]

其中 $R_t$ 是 Pfaffian 曲面的切三维向量空间。证明直接使用同一原始
skew matrices 的自由 cross blocks；固定点失败集余维至少 $q-7$，加入
二维的 $t$ 后仍为正。

取 $R_t=\langle u,v,w\rangle$，$u=P(t)$，则全部铅笔

\[
K=\langle u\wedge v,\ v\wedge w+u\wedge s\rangle,
\qquad s\in U,
\]

满足实际响应界

\[
w(u\wedge v)=4,\qquad8\le c(K)\le9.
\]

当 $s\notin R_t$ 时第二个成员秩为四，因此这确实包含非全可分解铅笔。
继承的真实 raw-source 条件要求 $c(K)\le3+\min w\le7$，故整个家族
被排除。证明保留了目标系数之间的实际关联，允许 $t,s$ 随 net 变化。

上界九同时精确否定了“所有非可分解辅助铅笔都具有至少十个响应”的
捷径。这个低响应家族本身并不产生 raw kernel，更不构成 RC 反例。
详见 [nondecomposable-pencil.md](../work/nondecomposable-pencil.md)。

## 5. 与实际 eta-cohomology 和第一壁的关系

以上均是 literal raw-kernel 排除。继承的完整 cubic-primitive 定理在
奇数 $q\ge9$ 对 generic full $\eta$ 排除

\[
(\Lambda^2\Omega)x=\eta\gamma,\qquad\deg\gamma=3
\]

中的全部 primitive；继承的 spectator open 则将完整剩余 raw source
确认为所用的 $Z$ 部分。因而本批排除也适用于实际 eta-cohomology 的
相应秩二辅助铅笔层。源次数 $q-1<q$ 没有 incoming eta boundary；目标
的完整 $\eta\Lambda^3W$ 仍由所引用的 primitive 定理处理。

这并不是完整二阶 compound 单射。一般非可分解辅助铅笔和系数秩至少三
仍然存在未解决的源空间；其真实 coefficient-span incidence 尚未得到
充分维数界。一个典型不能删除的 body 层是 scalar first-interior：
其 source 为 $S_1$，任意系数二平面的线性 shadow 可以为五维，而全部
quadratic shadow 仍只有三维。因此不能仅从本批线性增长下界推出
$c(K)=9$ 层自动消失。

完整 corrected differential 的处理仍以
[上一批 transfer 定理](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
为准：全部所需实际 compounds 同时单射足以经同一参数 dilation 推出
第一壁；只闭合二阶仍须保留精确 Schur residual 和全部高阶 primitive
repairs。本批没有删除任何这些项，也没有开始依赖未完成第一壁的更大
$N$ 归纳。

## 6. 本批交付与复核

所有新证明均写在本尝试目录内。独立复核了最小 shadow 分类中的有限
scheme、Jordan 和 adjugate 步骤，二元线束的全部次数及 every-line 范围，
以及完整两生成元 Koszul homology。主代理核查了原始矩阵压缩计数和
非可分解家族的系数公式；没有将样本验秩作为任何证明的依据。

输入固定提交和准确继承范围见 [来源审计](../source-audit.md)。
下一批应从 [交接](../work/HANDOFF.md) 的一般非可分解辅助铅笔与实际
coefficient-span 剩余继续，避免重做已经闭合的 Grassmann 分支。
