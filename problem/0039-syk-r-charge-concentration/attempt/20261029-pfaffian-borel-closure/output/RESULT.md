# 本轮结果：完整 five-shadow 层闭合，rank-two 剩余压到三种接口

日期：2026-10-29。状态：下述统一实际 raw-source 定理已证明并经过独立审核。
完整二阶 \(\eta\)-cohomology 单射、第一壁和原始全奇数 \(q\)、全 \(N\)
generic RC 仍未解决。

## 1. 主结果：所有系数秩的二次影下界提高到六

设 \(q=2h+1\ge9\)，\(r=h+1\)，\(\dim U=q\)，
\(Z=E_{2r}\otimes H_2\)。对同一个实际 ternary net \(\Omega\)，保留

\[
X_\Omega=\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z
\right].
\tag{1.1}
\]

令 \(\mathcal S(a)\) 为源张量的完整 body 系数空间。则在一个非空
实际-net Zariski 开集上，

\[
\boxed{
0\ne a\in X_\Omega
\quad\Longrightarrow\quad
\dim S_2\mathcal S(a)\ge6.}
\tag{1.2}
\]

这里 \(S_2\) 是实际 body 三个二形式的二次乘法。
定理包含任意系数秩、全部 body labels、全部深度、全部 symplectic
multiplicities 及其混合。

上一轮已经排除 \(b=2\) 的所有五影源。本轮补齐了另外两部分：

| 完整投影 | 本轮证明与范围 |
| --- | --- |
| scalar \(b=0\) | 所有 \(s\ge3\) 的小影实际源统一排除，实际见证适用奇数 \(q\ge5\)；与既有 \(s=1,2\) 完整单射相交后，整个 scalar 投影适用奇数 \(q\ge9\) |
| \(b=2\) | 继承上一轮全部深度、全部系数秩的结论，奇数 \(q\ge5\) |
| 更高偶标签 \(b\ge4\) | 本轮统一排除全部小影实际源，奇数 \(q\ge5\)，首个非空情形为 \(q=7\) |

这些非空开集处于同一个不可约实际矩阵参数空间，其有限交非空。
源的偶数 exterior degree 只含偶标签，故三行穷尽完整 body 分解，
得到 (1.2)。不同部分可以用不同见证来证明开集非空；最后取交的每个
net 始终是一套实际矩阵。

主整合证明见 [five-shadow-closure.md](../work/five-shadow-closure.md)。

## 2. 对系数秩二的实质推进

写实际源为

\[
a=A\otimes\alpha+B\otimes\beta,\qquad
K=\langle A,B\rangle,\qquad
\mathcal S=\langle\alpha,\beta\rangle,
\qquad
\sigma=\dim S_2\mathcal S.
\tag{2.1}
\]

记 \(C_K:K\otimes S_2^*\to\Lambda^2U^*\) 为同一 net 的实际响应，
\(c(K)=\operatorname{rank}C_K\)，\(w(B)=\operatorname{rank}C_B\)，
\(\rho(\alpha)=\dim S_2\alpha\)。
完整 body 乘法的转置像始终满足

\[
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K,
\qquad \dim D_a=\sigma.
\tag{2.2}
\]

由 \(\sigma\ge6\) 得

\[
\boxed{c(K)\le6.}
\tag{2.3}
\]

因此此前的 **整个 response-seven 层已经闭合**。

更进一步，把 \(D_a\) 投影到 \(A\) 坐标，其核包含于
\(B\otimes\ker C_B\)，给出

\[
\boxed{\rho(\alpha)\ge\sigma+w(B)-6.}
\tag{2.4}
\]

既有实际响应下界 \(w(B)\ge4\) 对所有非零 \(B\) 同时成立，范围是
奇数 \(q\ge9\)。所以任何 rank-two raw 源的每个非零 body 系数均满足

\[
\boxed{\rho(\alpha)\ge4.}
\tag{2.5}
\]

这个结论没有 joint-shadow 或 response-rank 假设。此前留下的整个
scalar null-power 分支
\(v\otimes(A\otimes L^{s-1}+B\otimes g)\)，因含个体二次秩三的
\(L^{s-1}\)，现已全部排除。这里使用了完整全标签整合；单独的 scalar
小影定理只排除该分支的 shadow 至多五子层。

对于当前目标的全部奇数 \(q\ge11\)，再使用已证明的
\(w=4\Rightarrow\) decomposable 分类及完整 Grassmann-pencil 排除，
得到 \(c(K)\ge5\)。于是 rank-two 剩余只有以下三种**必要可能性**：

| \((c(K),\sigma)\) | 保留同一源基后的精确关系 |
| --- | --- |
| \((6,6)\) | \(D_a=\ker C_K\)，\(\rho(\alpha)=w(B)\in\{4,5,6\}\) |
| \((5,6)\) | \(\dim(\ker C_K/D_a)=1\)，\(w(B)\le\rho(\alpha)\le w(B)+1\) |
| \((5,7)\) | \(D_a=\ker C_K\)，\(\rho(\alpha)=w(B)+1\in\{5,6\}\) |

没有证明这些可能性确实存在，也没有将严格包含情形误换成相等。

在 \((6,6)\) 中，若某个 \(B\) 有六个响应，则两个六维 pencil 还有
完整的实际关联：

\[
\boxed{
C_{uA+vB}
=-C_B\,m_{u\beta-v\alpha}^{\mathsf T}
(m_\alpha^{\mathsf T})^{-1}.}
\tag{2.6}
\]

因此辅助响应 pencil 与互补 body 乘法 pencil 的转置严格等价，
包括重根和局部 elementary divisors。若没有可逆成员，determinant
恒零的 singular-pencil 分支仍须另行处理。

## 3. Scalar 分支：定位特殊见证失败并修复

完整 scalar 模是
\(A_s=S/\operatorname{Ann}(Q^s)\)，临界源与目标为

\[
(A_s)_{s-1}=S_{s-1},\qquad
(A_s)_{s+1}=S_{s+1}/\mathcal H_{s+1}.
\tag{3.1}
\]

本轮证明，其 Borel-fixed、shadow 至多五的系数空间只有：

\[
\mathbb Cx^{s-1},\qquad
\Pi_s=\langle x^{s-1},x^{s-2}y\rangle,
\tag{3.2}
\]

以及仅在 \(s=3\) 出现的完整三空间

\[
G_x^{\rm sc}=\langle x^2,xy,xz+6y^2\rangle.
\tag{3.3}
\]

对 \(s\ge4\)，\(\Pi_s\) 五维二次目标的完整逆像就是 \(\Pi_s\)；
对 \(s=3\)，完整逆像正好是 (3.3)。这只分类需要的 Borel 固定点，
不假设一般系数平面都属于单一 orbit。

原来的不可约 net
\(\Omega_*=xF-yH-zE\) 在 \(U=\operatorname{Sym}^{2h}\mathbb C^2\)
上确实失败：每个 \(h\ge4\) 的 scalar 深度 \(s=h-1\)，都有非零
rank-one、shadow 三的 raw 核，其决定性系数为

\[
4h(h-s-1)=0.
\tag{3.4}
\]

这是特殊见证的精确障碍，不是 generic 反例。

本轮改用实际正交表示

\[
U=R_j\oplus(T\otimes K),\qquad
R_j=\operatorname{Sym}^{2j}\mathbb C^2,\quad
T=\operatorname{Sym}^1\mathbb C^2,
\tag{3.5}
\]

其中 \(h\) 偶时 \(j=2\)，\(h\) 奇时 \(j=3\)，
\(\dim K=h-j\) 为偶数，给 \(K\) 不退化交替形式。
\(T\) 的交替形式与之相乘成为对称形式，故同一
\(\Omega=xF-yH-zE\) 是真实的 alternating net，且 \(\dim U=q\)。

完整 \(\Lambda^2U\) 分解只有三类算子块：
\(\Lambda^2R_j\)、\(R_j\otimes T\)、\(T\otimes T\)，
所有 multiplicities 都保留。
对 (3.2) 和 (3.3) 的全部实际方程，逐块最高权计算给出非零障碍，
包括混合块的

\[
-2j(2s+1),\qquad
-\tfrac72(2j+3),\qquad
-\tfrac12(18j^2+59j+28),
\tag{3.6}
\]

以及双 half-spin 块的 \(-(2s+1)\) 与 \(-31\)。
这是适用于任意 multiplicities 的统一表示分解，不是抽取有限
物理参数验秩。

由完整张量的闭射影 shadow incidence，固定点排除推广为所有系数空间、
所有系数秩的实际排除。详见
[scalar-shadow.md](../work/scalar-shadow.md) 和
[scalar-spin.md](../work/scalar-spin.md)。

## 4. 更高标签：统一二次同构与固定空间二分

本轮还有一个覆盖所有偶标签的新完整模结论。对
\(b=2c\)、\(d=s+c-1\ge0\)，

\[
\boxed{
\Delta=xz-y^2:
(M_{s,b})_d\xrightarrow{\sim}(M_{s,b})_{d+2}.}
\tag{4.1}
\]

在 \(\Delta=0\) 上取 \(x=u^2,y=uv,z=v^2\)，完整 Cartan
关系变为精确极化。设 \(m=2s+b+2\)、\(\ell=2s+2\)，关系箭头是

\[
V_b(u,v)\otimes V_m(e,f)
\xrightarrow{\ \frac{b!}{m!}(u\partial_e+v\partial_f)^\ell\ }
V_m(u,v)\otimes V_b(e,f).
\tag{4.2}
\]

它是 transfer-\(\operatorname{SL}_2\) 从权 \(-\ell\) 到
\(+\ell\) 的 raising power，故为同构。独立的最高权系数计算给出
每个分量的非零标量
\(\binom bj/\binom mj\)。这是完整源关系已存在时的证明，未将
\(b\ge4\) 的源错当成自由模。

对 \(b\ge4\)，本轮还证明 middle degree 的每个非零系数有二次影至少三。
因而任何 shadow 至多五的系数空间一旦与 \(\operatorname{Ann}_x\)
相交，就完全包含于该零化子。

结合 (4.1) 和精确五维 target 的 Borel 作用，得到全部固定空间二分：

\[
\boxed{
x\mathcal S=0
\quad\text{或}\quad
\mathcal S=\mathbb C\gamma,\ 
\operatorname{Ann}_2(\gamma)=\mathbb Cx^2.}
\tag{4.3}
\]

它包括所有高标签、深度和 symplectic multiplicities 的混合。

不可约 spin net 本身在每个 coefficient point 都恰有 corank one。
于是 (4.3) 第一类由完整 null window 和实际 binary compound gap 排除；
第二类由实际最高权上的 \(EE\)、\(HH\) 方程排除。闭射影
coefficient-shadow incidence 再处理任意秩下降，给出整个高标签投影
的 generic 排除。详见
[higher-label-shadow.md](../work/higher-label-shadow.md) 和
[higher-label-actual.md](../work/higher-label-actual.md)。

## 5. 到原题的准确缺口

本轮完成的是完整五影层；新的最小剩余 shadow 是六。接下来应从
三种 rank-two 接口 \((6,6),(5,6),(5,7)\) 及更高系数秩推进，
保留 regular 和 singular pencils、全部 body 乘法关联及实际矩阵约束。
不应重新处理已排除的 response-seven 或 rank-two scalar null-power 分支。

完整 eta incidence 仍要求实际 image-stratum 维数界，且评估秩为

\[
R(\mathcal S)=
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\tag{5.1}
\]

它不能用 (1.2) 的 body 二次影代替。既有 \(k=1\) 单射准确范围仍是
奇数 \(q\ge7\)、body degree 至多 \(q\)；进入 literal raw 方程前，
仍要使用奇数 \(q\ge9\) 的完整 cubic-primitive 消去。

全部 incoming image、eta-boundaries、spectator 和 primitive repairs
继续保留。二阶整体完成后，还须处理同一矩阵的高阶 compounds 或完整
corrected Schur residual，才能得到当前第一壁

\[
\ker(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V,
\qquad \dim V=3q+3.
\tag{5.2}
\]

更大 \(N\) 的统一归纳也仍待完成。

完整独立审核见 [independent-review.md](../work/independent-review.md)，
来源范围见 [source-audit.md](../source-audit.md)，下一轮入口见
[HANDOFF.md](../work/HANDOFF.md)。

