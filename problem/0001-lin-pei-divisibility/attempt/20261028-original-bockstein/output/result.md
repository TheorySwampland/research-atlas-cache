# 原始 skew cap、四阶 exchange 迹与零模 transport

第三自然批次，2026-10-29 UTC。延续同一原始 Bockstein 尝试。

**本批推进三处具体障碍：实际 skew creator-kernel 的二次模四条件不再独立；完整 selected exchange 化为一个指定的四阶物理迹；一个／两个实际零模装饰分别约化到 stress／stress 加明确 translation 泛函。** 原 Gram、dual、incoming、unit、物理分次及固定清分母全部保留。剩余线性与四阶条件尚未证明，所求物理 Bockstein 未构造；二进分支和完整 Lin–Pei 均未解决。

## 实际 skew 域只剩一个线性 cap 障碍

令 \(P=S_n\)、\(E=\operatorname{End}_R(P)\)，以原始物理 adjoint 定义
\[
\mathfrak o=E\cap\{Y:Y^\star=-Y\},\qquad
\mathfrak k=\mathfrak o\cap\ker\Phi.
\]
对任意 dyadic DVR 上的原始整、generically nondegenerate 对称 Gram，包括非完美与 ramified 情形，证明
\[
\boxed{\operatorname{Tr}(YZ)\in2R\quad(Y,Z\in\mathfrak o).}
\]
证明在原格上做整正交块分解，每块秩一或二；对角块的 alternating trace 与两个 off-diagonal 块的成对 trace 都实际为偶数。没有把原 Gram 改成完美形式，也没有假设 skew 算子来自 primal wedge。

完整原始 cap 已知为
\[
\delta_{22}\mathcal L(X,Y)
=2\operatorname{Tr}(XA_Y)+\operatorname{Tr}(YA_Y),\qquad
A_Y=Y-\mathsf K(Y),\quad Y\in\mathfrak k.
\]
原 \(\mathsf K\) 保持物理 skew 性。若 \(A_Y\in2E\)，则 \(Z_Y=A_Y/2\) 是实际整 skew 算子；新引理给出 \(\operatorname{Tr}(YA_Y)\in4R\)。因此准确结论是
\[
\boxed{
\delta_{22}\mathcal L(X,Y)\in4R\quad\forall X\in E
\iff Y-\mathsf K(Y)\in2\mathfrak o.
}
\]
这只消除实际 skew 域上的独立二次检验，**没有证明右侧成立**。一般非 skew kernel 和 selected full creator \(G\) 的条件仍独立。

若原 Gram 块为 \(\pi^{a_i}U_i\)、秩 \(r_i\in\{1,2\}\)，新整 pairing \(b_{\rm sk}(Y,Z)=-\operatorname{Tr}(YZ)/2\) 的 conductor 为
\[
\mathfrak o^\#/\mathfrak o
\cong\bigoplus_{i<j}
(R/\pi^{|a_i-a_j|}R)^{r_ir_j}.
\]
仅用整 skew pairing 检查线性条件会漏掉相应的 \(\min(|a_i-a_j|,v_\pi2)\) 商；必须保留全部原始矩阵 decoration，或使用这个准确 dual。primal wedge 到实际 skew 格的商也已算出。完整证明与 cap 证书见 [skew-conductor.md](../work/skew-conductor.md)。

## 实际 kernel 与合法 current 修正

新引理使下式成为原始整映射：
\[
\mathfrak m(Y)(x)=-\tfrac12\operatorname{Tr}_{P}(Yx_0),
\qquad \mathfrak m:\mathfrak o\to S_1^\vee.
\]
保留完整 positive-\(L_1\) adjoint 后，实际计算得到
\[
\boxed{\Phi Y=T\beta_1^{-1}\mathfrak m(Y),\qquad
\mathfrak k=\ker\mathfrak m.}
\]
\(\beta_1^{-1}\) 是原 current physical dual 映射，没有把 dual 变为 primal。令
\[
A_n=\sum_{m=1}^n\sigma_1(m)d_{n-m},\qquad d_j=\dim V_j.
\]
完整 current trace 给出
\[
b_{\rm sk}(x_0,y_0)=(D/24-A_n)B(x,y).
\]
在 \(D=2d\)、\(d\) 奇的分支，这等于
\[
u_nh_1(x,y),\qquad
u_n=(d-12A_n)/3\in R^\times,\quad h_1=B|_{S_1}/4.
\]
因此一个指定实际 skew \(Y\) 能否通过实际 current \(v\in S_1\) 修成 \(Y-v_0\in\mathfrak k\)，恰好取决于
\[
\mathfrak m(Y)\in u_n\beta_{h_1}(S_1).
\]
只有在实际 \(h_1\) 已验证 unimodular 时才得到整正交 projector；否则保留此像障碍。\(\mathsf K\) 是否混入 current 分量仍须计算。

原 \(B(S_2,S_2)\subset4R\) 与奇 \(n\) 还允许在原格内整正交分出 conformal 直线，但没有使 \(TL_1/2\) 整。由此
\[
\mathsf K(Y)=\tfrac n{12}Y+\mathsf K_U(Y),\qquad
C_\Phi=\tfrac{nD}{12}+C_U.
\]
primitive skew 方向需要原非 conformal dual 的四分之一分母参与抵消；selected cap 所需的 \(C_U\) 在硬分支上具有指定的二分之一剩余值。把这些量擅自宣布为整会丢失原来的比较。证明与准确 mixing 条件见 [current-kernel.md](../work/current-kernel.md)。

## 完整 exchange 化为一个指定的四阶 physical trace

以原始 weight-two coevaluation \(\sum_a e_a\otimes e^a\) 定义实际 rational state
\[
\boxed{
\Xi_4=\sum_a\left[
(e_a)_{-1}\bigl((2I-TL_1)e^a\bigr)
-L_{-2}\bigl((e_a)_1e^a\bigr)\right].
}
\]
它由同一个原 coevaluation 经整 mode 与 \(TL_1\) 产生，没有新 projection denominator。任何已指定且确实清掉该 coevaluation 的原 scalar 也清掉 \(\Xi_4\)；没有加深它，亦没有把它与 holomorphic \(\alpha\) 等同。证明还给出 \(L_1\Xi_4=0\)，但没有把它称为 Virasoro primary 或整状态。

令 \(Z_n(v)=\operatorname{Tr}_{V_n}o(v)\)。完整 normal product、两族 positive-mode return 和 Virasoro Ward 计算给出
\[
\boxed{
C_\Phi
=\tfrac12Z_n(\Xi_4)
+\frac{nD(d_2-d_1)}{12}
+d_1A_n-\frac{d_1D}{24}.
}
\]
其中显式的一半保留。原 selected full creator 的条件 \(C_\Phi-3s\in4R\)、\(s=nD^2/12\)，现在准确等价于
\[
\boxed{
\tfrac12Z_n(\Xi_4)
+\frac{nD(d_2-d_1)}{12}
+d_1A_n-\frac{d_1D}{24}
-\frac{nD^2}{4}\in4R.
}
\]
这是原 \(K/4R\) 中的条件；未证明其成立，也未假定 \(Z_n(\Xi_4)\) 整或偶整。完整备选公式还保留了各较低 grade 的 \(\nu_2\) 迹与原 \(d_2+2d_1\) positive-\(L_1\) contact，见 [exchange-trace.md](../work/exchange-trace.md)。

## 零模装饰的原始源归约

对实际 primal \(a\in S_2\)，完整 commutator 是
\[
[a_1,T]=a_0,\qquad
[a_1,L_{-r}]=r a_{1-r}-\binom r2(L_1a)_{-r}.
\]
常数核 coevaluation 二链填平第一项；第二项的周期精确汇成原始 \(2q_a+q_{L_1a}\) boundary 的整数倍。因此单个 \(a_1\) 的 conformal decoration 仍只有 stress 类，任何物理分次 character 均取零。无需 current-free 或 endpoint 假设。

两个实际零模的有序乘积则给出
\[
\boxed{
e^{a_1b_1}_{\omega;r,m}
\equiv-(r-1)C_{r,m}[t_{ab}]q_\omega
+Q(\omega,0;R^{a,b}_{r,m}),
\quad t_{ab}(k)=\operatorname{Tr}_{S_k}(a_1b_1).
}
\]
所有系数与 \(R^{a,b}_{r,m}\in S_1^\vee\) 都由原始实际 modes、完整 current contact 和严格下降的 grade 递推算出。\(\equiv\) 仅表示明确有限原始二链的 boundary。真正 character 的剩余值是这个泛函作用于实际 \(t_1=L_{-1}e\)，没有被指定为目标值或宣布为零。

若实际 \(t_1=0\)，或 \(S_1=0\)，这个渠道也消失。一般情形尚未证明消失；任意矩阵 decoration 也未被擅自写成两个 primal 零模。原 inverse-Gram 收缩须另过实际积分域与 conductor 检验。完整 primitive、低模修正和泛函递推见 [zero-mode-transport.md](../work/zero-mode-transport.md)。

## 第二批的 scalar 源障碍仍然成立

此前已在完整原始 sphere 复形内构造明确有限二链，使
\[
\boxed{W_n=\beta_nq_\omega+d_2\mathcal B_n^{\mathrm{sel}}.}
\]
因此任何真实 character 只要满足物理分次 \(\chi(q_\omega)=0\)，就已有 \(\chi(W_n)=0\)，不需要先构造 \(D_2\) 或 higher Hasse endpoint。这一源关系阻止在原来固定的 scalar 周期上实现目标非零 half-value，仍约束本批的所有候选。以下保留该主定理、系数和证明范围。

## 主定理来自实际二链

对每个实际 \(a\in S_2\)，保留
\[
q_a=Q(a,1;\varphi_0),\qquad
\Theta_{k,a}=\sum_iQ(a_{-1}v_i,1;\eta_i),
\]
其中 \(v_i,\eta_i\) 是原始 \(S_k\) 的完整 literal dual frame。取原始整状态 \(a^{(r)}=T^{[r-2]}a\)，定义
\[
\mathcal B_{a;r,k}
=\sum_i\frac{z_2^{r-1}}{z_1-z_2}
\,a^{(r)}\otimes v_i\otimes\eta_i\otimes\mathbf1.
\]
完整 collision 和两个 endpoint sum 给出
\[
\boxed{
d_2\mathcal B_{a;r,k}
=-\mathfrak e_{a;r,k+r}
+\sum_{s=r}^{k}\binom{s-2}{r-2}\mathfrak e_{a;s,k}
+(-1)^r(r-1)d_kq_a,
}
\]
其中
\[
\mathfrak e_{a;r,m}
=\sum_jQ(w_j,r-1;\psi_j a_{1-r}),
\qquad d_k=\operatorname{rank}_R S_k.
\]
另一完整 current endpoint 是 \(Q(a,0;\kappa_k)\)，其中 \(\kappa_k(x)=\operatorname{Tr}_{S_k}(v\mapsto v_0x)\)。保留全部 skew 与 Hasse 项后，原始 current trace 递推证明 \(\kappa_k=0\)；没有人为删除这个 endpoint。unit 给出的 base case 也保留。

右侧所有 return 的实际 coevaluation grade 都严格下降。由此构造整数递推和有限原始二链 \(\mathcal L_{a,k}\)，得到
\[
\boxed{\Theta_{k,a}=\lambda_kq_a+d_2\mathcal L_{a,k}.}
\]
证明不需要 generic rationality、integral Ext comparison、原 Gram 的完美性、current-free 假设或有限 endpoint action。一般原始框架仍按参考证明的既定假设使用。完整二链、递推和 current trace 证明见 [source-relation.md](../work/source-relation.md)。

## 系数由源递推唯一算出

令 \(P(q)=\sum_{j\ge0}d_jq^j\)。实际同调恒等式为
\[
\sum_{k\ge0}[\Theta_{k,a}]q^k
=P(q)(1-q)^2
\left(\sum_{r\ge1}\frac{q^{2r-2}}{(1-q^r)^2}\right)q_a.
\]
所有分母的常数项为一。因此这是一条整形式幂级数等式，没有除以 residue prime、阶乘或固定清分母。

对原始指定权重 \(W_n=(D/6)\sum_{k=0}^{n-2}(n-k-1)\Theta_{k,\omega}\)，精确系数是
\[
\boxed{
\beta_n=\frac D6\sum_{m=2}^{n}
\bigl(\sigma_1(m)-\mathrm d(m)\bigr)d_{n-m}.
}
\]
这里 \(\mathrm d(m)\) 是正约数个数，\(\sigma_1(m)\) 是正约数之和，\(d_j\) 仍表示原始 grade 的秩。该系数是完整源的实际计算结果，不是为获得目标值而指定。

在 \(n\) 奇、\(D=2d\)、\(d\) 奇的分支，原 \(D/6=d/3\) 是 dyadic 单位，原始 stress boundary 给出 \(2q_\omega=0\)。约数配对进一步给出
\[
\boxed{
[W_n]=\left(\sum_{\substack{a\ge1\\2a^2\le n}}
d_{n-2a^2}\right)q_\omega.
}
\]
这也适用于 ramified dyadic DVR，不假设 \(R/2R\) 是域；没有把 \(q_\omega\) 宣布为 boundary。闭式及奇偶证明见 [vacuum-defect.md](../work/vacuum-defect.md)。

## 对所求 Bockstein 的准确限制

若实际构造满足
\[
c_{\mathrm{phys}}:C_2\to R,\qquad
f:C_1\to K,\qquad fd_2=c_{\mathrm{phys}},
\qquad f(q_\omega)\in R,
\]
那么新算出的原始二链直接强迫
\[
f(W_n)=\beta_nf(q_\omega)
+c_{\mathrm{phys}}(\mathcal B_n^{\mathrm{sel}})\in R.
\]
但本分支的目标物理值为
\[
\frac{n^2D^2}{24}
=\frac{n^2d^2/3}{2}\notin R.
\]
因此这两个值不能同时属于一个尊重完整原始源、满足物理分次的 ordinary-sphere character。这里约束的是固定 \(W_n\) 的值，**不是证明所有 character 归零**。增加 character conductor、改用非 inner 的正模 vacuum defect，或补上 endpoint action，都不能改变该原始等式。

真正的 secondary cap 仍是参考仓库中已算出的不同源 datum。没有把它重新定义为这个普通同调 character 的值。若后续能从真实物理输入独立推出所要求的比较，该比较与本原始二链将直接形成二进分支的矛盾证明；目前缺失的正是那个物理比较，不能由指定 half-value 代替。

## 第二批保留的实际矩阵接口

对原始 \(Y\in\operatorname{End}_R(S_k)\)，完整 decorated collision 不再可以删除
\[
\kappa_{k,Y}(x)=\operatorname{Tr}_{S_k}(Y W_0(x)).
\]
给定实际 grade endomorphism \(J_m\)，原始 coevaluation 的跨 grade 传递还产生
\[
\mathcal C_{a;r,k}(J)
=J_{k+r}a_{1-r}-a_{1-r}J_k.
\]
这些项已有明确原始一周期和二链表达。对 conformal 输入，current 项又由一个实际 constant-kernel 二链化为 translation transport：
\[
Q(\omega,0;\kappa_{k,J_k})
=\mathcal Q_{1,k-1}(J_kT-TJ_{k-1})-d_2\mathcal A_{k,J}.
\]
因此剩余具体输入是原始 \(T\) 与 \(L_{-r}\) 的 transport/current contact。全 mode 等变的 grade endomorphism 必为 scalar，所以不能令它们自动为零后仍宣称保留了非平凡 matrix decoration。对实际 primal quasiprimary wedge，相关 current evaluation 还精确为零；把一般 skew matrix 化为该 wedge 则必须核验原 Gram conductor。

这些是保留完整 mixed exchange 的计算接口，没有声称某个 contact 非零、已经构造物理 cochain，或与原 secondary cap 已完成比较。完整公式见 [decorated-period.md](../work/decorated-period.md)。本批在该接口上完成了上述单／双零模计算；一般非 skew \(\mathsf A_Y^{\mathrm{full}}\) 条件、selected \(C_\Phi-3s\) 与固定 \(\alpha\) combined row 继续保留在 [交接](../work/construction-handoff.md)。

## 已有结果与未解决事项

第一批的实际 \(D_2\) residual 判据、Gram 必要条件与 finite Hasse window 仍保留，对其他真实 extension 可能有用；它们不再是当前 scalar selected vanishing 的必要前置步骤。第一批 conformal defect packet 的潜在非零通道已被本批的额外实际碰撞关系消除，没有把那些 cycle 人为添加为新 relation。

第三批的原始 Gram 块、conductor 商、完整 normal product／Ward 与 polynomial-kernel primitive 均已按其证明逐项核查；没有用 VOA 例族或有限试算替代普适证明。第二批形式 rank 变量下的整数递推与平方奇偶公式曾核对至 \(n=32\)，本批没有重复该项验证。

**仍未解决：**目标物理 \(c_{\mathrm{phys}}\)、\(f\) 与 half-cap 的合法比较，完整 mixed incoming 的 cap/coherence 条件，普适 \(\mathcal T_2=nD^2/12\) 积分性，以及最终 \(12\mid nD\)。本批未改目标次数、原始物理分次、dual/Gram 或固定清分母。
