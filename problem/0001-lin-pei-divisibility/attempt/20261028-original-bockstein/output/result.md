# 原始 scalar 周期的完整源障碍

第二自然批次，2026-10-29 UTC。

**本批证明：在完整原始 sphere 复形内，存在明确有限二链，使**
\[
\boxed{W_n=\beta_nq_\omega+d_2\mathcal B_n^{\mathrm{sel}}.}
\]
因此任何真实 character 只要满足物理分次 \(\chi(q_\omega)=0\)，就已有 \(\chi(W_n)=0\)，不需要先构造 \(D_2\) 或 higher Hasse endpoint。这一源关系阻止在原来固定的 scalar 周期上实现目标非零 half-value。**二进支线与完整 Lin–Pei 仍未解决；原物理 secondary cap 没有被证明为零。**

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

## 改道保留实际矩阵装饰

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

这些是保留完整 mixed exchange 的计算接口，没有声称某个 contact 非零、已经构造物理 cochain，或与原 secondary cap 已完成比较。完整公式见 [decorated-period.md](../work/decorated-period.md)。原 \(\mathsf K(Y)\)、\(\mathsf A_Y^{\mathrm{full}}\) 的模二／模四条件，\(\operatorname{Tr}(\Phi\rho)-3s\pmod{4R}\) 与固定 \(\alpha\) combined row 均保留在 [交接](../work/construction-handoff.md)。

## 已有结果与未解决事项

第一批的实际 \(D_2\) residual 判据、Gram 必要条件与 finite Hasse window 仍保留，对其他真实 extension 可能有用；它们不再是当前 scalar selected vanishing 的必要前置步骤。第一批 conformal defect packet 的潜在非零通道已被本批的额外实际碰撞关系消除，没有把那些 cycle 人为添加为新 relation。

新证明已进行逐项 source 与符号核查。形式 rank 变量下的整数递推、约数和与平方奇偶公式另核对至 \(n=32\)，仅用于检查系数与指标，不替代一般证明。

**仍未解决：**目标物理 \(c_{\mathrm{phys}}\)、\(f\) 与 half-cap 的合法比较，完整 mixed incoming 的 cap/coherence 条件，普适 \(\mathcal T_2=nD^2/12\) 积分性，以及最终 \(12\mid nD\)。本批未改目标次数、原始物理分次、dual/Gram 或固定清分母。
