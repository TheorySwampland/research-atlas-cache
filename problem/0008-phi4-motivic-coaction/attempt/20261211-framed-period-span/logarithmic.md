# 从最高对数形式到正单纯形的最小商

本节给出检测物理周期中纯成分的工具。关键在于先把**有正链的整个周期**写到较低维，然后只在确认 Hodge 标架时使用稠密开集。后一次限制不要求把原正链送到新开集。

## 顶形式

令 $X$ 是光滑射影 $n$ 维簇，$A,B$ 是无共同分支的约化除子，其并简单正规交叉。写
\[
 M=H^n(X\setminus A,B\setminus A\cap B).
\]
由 [Brown–Dupont，命题 4.14 与推论 4.15](https://arxiv.org/pdf/1810.07682#page=34)，有
\[
 H^0(X,K_X(A))\ \simeq\ F^n M_{\rm dR}.
 \tag{1}
\]
使用的类是实际的有理形式，边界分量为零。确实，绝对结论来自对数 Hodge 谱序列在首项退化。$B\setminus A\cap B$ 的维数小于 $n$，其各次 $F^n$ 均为零。相对对数复形的顶项是 $K_X(A)$。比较给出的映射在有理 de Rham 上定义。

给一个稠密光滑开集 $O\subset X\setminus A$，先忘相对边界再限制到 $O$ 得
\[
 \iota:M\longrightarrow H^n(O).
\]
则 $F^n\ker\iota=0$，因为 (1) 的形式可在进一步解消上限制，而一个有理顶形式若在稠密开集为零便处处为零。这里也可直接用支撑的 Gysin 过滤，删去余维 $c\ge1$ 的光滑层时，核来自 $H^{n-2c}(-c)$，其 Hodge 上标至多 $n-c$。

若同一函数域在另一光滑射影模型 $X'$ 上有一个对数顶形式 $\alpha'$，它在 $X$ 上按函数域识别为 $\alpha$，并且已知 $\alpha$ 在 $X\setminus A$ 正则，则 $\alpha$ 在 $X$ 上也只有对数极点。取两模型的共同解消，再解消两侧边界之并。对数微分拉回为对数微分，在共同解消上仍是对数顶形式。每个 $A$ 的分支可在其严格变换一般点读出阶数，于是 $\alpha\in H^0(X,K_X(A))$。若一开始 $A$ 不正规交叉，先在 $A$ 上解消即可。这个论证只涉及有理微分的阶。

## 纯成分引理

设有限个 $M_i$ 如上，维数同为 $n$，各有 $\alpha_i\in F^n(M_i)_{\rm dR}$ 和 Betti 泛函 $\sigma_i$。记
\[
 e=\sum_i[M_i,\sigma_i,\alpha_i]^{\mathfrak m}.
\]
对每个 $i$ 假定存在稠密开集 $O_i$ 和同一简单纯几何实现 $S$ 到 $H^n(O_i)$ 的映射，使 $\iota_i\alpha_i$ 非零且在 $S$ 的像中。设 $S$ 权 $w$。则
\[
 \begin{split}
 &e\in W_w\mathcal P^{\mathfrak m}\cap F^n\mathcal P^{\mathfrak m},\\
 &e\ne0\quad\Longrightarrow\quad
 [e]_w\ne0,\qquad
 \langle G^{\mathcal H}_{\rm dR}\,[e]_w\rangle\simeq S^{\oplus r}
 \quad(r\ge1).
 \end{split}
 \tag{2}
\]
最后一行在几何的极化纯分次中使用。若 $F^n S_{\rm dR}$ 一维，则 $r=1$。

**证明。** 把 $S$ 识别为相应像，并取 $N_i=\iota_i^{-1}(S)$。$\alpha_i$ 在 $N_i$ 中，$N_i\to S$ 满射且核 $K_i$ 满足 $F^n K_i=0$。所有映射都对两过滤严格。特别地，$F^n W_{w-1}N_i=0$。因 $\operatorname{gr}_w^W N_i\to S$ 满射，$W_wN_i\to S$ 也满射，且 $F^n W_wN_i$ 映满 $F^nS$。$F^n K_i=0$ 强制 $\alpha_i$ 本身就是这个提升。

对权 $w$ 分次可取实现中的极化正交补，得到
\[
 \operatorname{gr}^W_w N_i=\operatorname{gr}^W_w K_i\oplus S.
\]
这里分裂只用几何纯分次。正规交叉对的权谱序列把它们写成光滑射影层纯上同调 Tate 扭转之和的子商。射影上同调的极化可用有理 ample 类、Lefschetz 分解及交形式构造，均为实现态射。任一子对象上的限制因 Hodge 极化仍非退化，故正交补是实现子对象，子商也继承此性质。于是 $\alpha_i$ 的权 $w$ 像在 $S$ 中。这个分裂不需要选择混合对象的权分裂。

以 $\sigma=(\sigma_i)$ 定义从 $\bigoplus_i N_i$ 的 de Rham 实现到周期环的映射 $v\mapsto[\bigoplus_i N_i,\sigma,v]^{\mathfrak m}$，泛函均取限制。这是完整 de Rham 群的表示态射。按 Tannaka 等价，像及核为实现，对 $W,F$ 严格。可只在有限维像上工作，周期环作为表示的并使用。因此 $e$ 属于式 (2) 的交，若其权 $w$ 像为零，则 $e$ 属于像的 $F^n W_{w-1}$，后者为零。剩下的权 $w$ 向量在 $S^{\oplus \#i}$ 的像中，故非零时生成正重数的 $S$。若 $F^nS$ 一维，选定共同的有理基向量，所有输入都是它的有理数倍，故已在一条对角拷贝中。∎

此处的 $F$ 作用在周期的 de Rham 槽上。若 $e$ 也是题面图振幅，则 (2) 直接对[常数系数空间](source.md)所给出的轨道成立。特别地，$e\ne0$ 只需一次非零的普通积分。例如原图测度为正且收敛即足够。无须由普通积分比较推断任何两个动机标架相等。

## 易核对的假设

设 $U'$ 是另一光滑模型的开补，$S\subseteq H^n(U')$ 简单纯，$\alpha'$ 是其非零最高 Hodge 向量的对数顶形式。若 $O$ 为两模型的共同稠密开集，限制 $S\to H^n(O)$ 在最高 Hodge 线上单射，因此在整个 $S$ 上单射。只要在函数域中 $\alpha$ 与 $\alpha'$ 相同，即可用 (2)。标架 $\sigma$ 仍留在原模型上。若只掌握原模型到 $H^n(O)$ 的非零映射而**不知道** $\alpha\in F^n$，则不能用这个引理排除原像中低层分量的干扰。
