# 任意格 VOA 上的 Klein 四群

本次推导。**定理。** 设 $L$ 为秩 $24n$ 的正定偶幺模格，$G\le\operatorname{Aut}V_L$ 同构于 $C_2^2$。每个 $V_L^G$ 的同共形强有理全纯扩张 $X$ 都满足
\[
 \boxed{6\mid D(X),\qquad 12\mid nD(X).}\tag{1}
\]
在 $n\ne2$ 时还有 $12\mid D(X)$。不要求 $G$ 在格上无不动向量，也不要求显式给出相互协调的标准提升。下面给出整套归约及秩七十二处的剩余论证。用到的附属引理见各链接。

## 格作用和横截条件

可以同时共轭，使 $G$ 保持标准 Heisenberg 空间。事实上权一李代数是约化的，标准 Heisenberg 空间为 Cartan 子代数。对其半单部分，任意交换对合群都稳定某个 Cartan 子代数。各联合特征空间对 Killing 型相互正交，在非零空间中取自配对非零的向量。它有非零的 Jordan 半单部分，且该部分仍属于同一个联合特征空间。其中心化子是秩不变、维数严格降低的稳定约化子代数。对半单部分归纳，再加上整个中心即可。最后用内自同构共轭到标准 Cartan 子代数，李代数内自同构能通过权一零模指数提升到 VOA。标准格与权一结构也见[本题先前的正规形证明](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/lattice-normal-form.md)。

由[特征标公式](orbifold-character.md)，若 $X$ 不是横截扩张，则可换成真子群的横截扩张。平凡群由格定理，对合由[格对合的临界迹](klein-residue.md)得 (1)。以下假定横截。三整除由[逐素数归约式 (4)](orbifold-local.md)和 $24\mid D(V_L)$ 给出。

若有非单位 $g\in G$ 在格上平凡，它是非平凡格特征。其二阶 orbifold $Y$ 仍是格 VOA。具体地，令 $F$ 为该特征的核，则 $V_L^g=V_F$，$Y$ 为沿阶二全奇异陪集的简单流扩张，故由唯一性就是相应偶幺模叠格的 VOA。按[无扭中心标号](orbifold-character.md)把 $V_L^G$ 的简单流写成 $G\oplus G^\vee$，$V_L$ 支撑在电荷平面，$X$ 支撑在 $G\oplus0$。$Y$ 的支撑是
\[
 \langle g\rangle\oplus\operatorname{Ann}(g).
\]
事实上它在 $V_L^g$ 上的支撑是磁荷轴，按子群限制公式展开即得。因此 $X,Y$ 同时含有沿 $\langle g\rangle\oplus0$ 的同一简单流扩张，固定支撑唯一性保证该识别。它是 $Y$ 上相应符号对合的不动代数。故由[格对合结论](klein-residue.md)已得 (1)，对这个新对合也可以先共轭至保持 Cartan 子代数。

现在 $G$ 在格上忠实。由[临界投影](klein-projection.md)，总有 $2\mid D(X)$。这对偶数 $n$ 已足够。当 $n\ge4$ 时，[二进八维块](klein-block.md)给出四整除。当 $n=1$ 时，由 [van Ekeren–Lam–Möller–Shimakura，定理 6.3](https://arxiv.org/html/2005.12248v2#S6.Thmthm3) 和[表 2](https://arxiv.org/html/2005.12248v2#A1.T2) 给出的权一维数即可。只余 $n=3$。

## 秩七十二的混合迹

假定 $n=3$ 且 $4\nmid D(X)$。沿用[二进八维块](klein-block.md)的分解
\[
 L_2=P\perp J,\qquad
 P\text{ 为秩 }t\text{ 的自由 }\mathbb Z_2[G]\text{ 模},\qquad
 J_i=U_i\perp 2V_i,\qquad b_i=\operatorname{rk}J_i .
\]
$J_i$ 是 $J$ 的第 $i$ 个特征格，$U_i$ 为偶幺模格，$V_i$ 为整幺模格。数字乘格表示缩放双线性型。取 $\chi_0=1$，对 $i=1,2,3$ 记 $\ker\chi_i=\{1,g_i\}$。写 $K=L^G$，$r=\operatorname{rk}K=t+b_0$，$F_i=L^{g_i}$。用[正则部分的补充排除](klein-block.md#正则部分的范数模二)，得
\[
 7\le t\le10,\qquad b_0\le4,\qquad b_i\le14,\qquad
 \sum_{i=0}^3 b_i=72-4t.\tag{2}
\]
记 $r_i=\operatorname{rk}F_i=2t+b_0+b_i$。按[格对合的下一位](klein-residue.md)给每个 $g_i$ 取 $a_i,z_i,d_i,m(g_i)$。则
\[
 z_i=r_i-a_i,\qquad d_i=36-r_i+z_i/2,\qquad
 \sum_{i=1}^3r_i=72+2r\le100 .
\]
特别地有某个 $r_i\le33$，故 $d_i\ge3$。

断言[混合迹](klein-projection.md#混合迹的二进因子) $c_{g_i}$ 在这一级被八整除。取 $h\notin\langle g_i\rangle$，按 $F_i$ 方向的 Heisenberg 动量 $\lambda$ 分解 $V_L(g_i)_3$。只有 $h$ 固定的动量能对迹有贡献。对每个此类动量，迹都被 $2^{\lceil d_i/2\rceil}$ 整除。因为有限群代数的算子不改变固定方向动量，前文的同一证明可在该动量上施行。若 $\lambda\ne0$，相反动量的贡献相等。这一点也可不选格扭模的双线性型直接看。每个 $G\oplus G^\vee$ 的简单标号自对偶，因而有非退化不变型。在一个给定的 $g_i$ 行内，按 $h$ 取符号正好是按这些标号标量作用。对 $h$ 固定的 $\lambda$，它属于共同不动空间，按 $K$ 电荷即可区分它与其他 $h$ 固定动量。$K$ 电流零模斜自伴，故相反电荷的带符号迹相等。不被 $h$ 固定的动量均已成对给零。这样所有非零动量的总贡献都有因子八。

若动量零出现，移动秩 $72-r_i$ 的振子最低能为 $(72-r_i)/16$。振子能量增量属于 $\frac12\mathbb Z_{\ge0}$，所以 $r_i\le33$ 时只有 $r_i=24,32$ 可能在权三出现。前者 $d_i\ge12$ 已足够。后者恰需半单位振子，故贡献是零动量最低空间上的迹乘以 $h$ 在 $40$ 维移动空间上的迹。第一项由同样的有限群代数论证被四整除，第二项为偶。这里用到了唯一的半单位振子次数，整数振子不能出现。于是 $8\mid c_{g_i}$，由[三尖点同余](klein-projection.md#三个尖点的常数项)，对全部 $i$ 都有此整除。

## 剩余的对合

由[临界余数公式 (5)](klein-residue.md#klein-四群)，必有某个 $m(g_i)$ 不是八的倍数。该文 (1) 要求 $z_i=0$。所以也可应用[正则重数为十时的排除](klein-block.md#正则重数为十)，结合奇重数排除，得 $t\le8$。

对任何 $z_i=0$，$F_i$ 的配对全偶，所以 $U_0=U_i=0$，且 $g_i$ 在 $F_i$ 的格态上必按 $w\mapsto(-1)^{(w,w)/2}$ 作用。于是
\[
 b_i\le10,\qquad d_i=36-r_i\ge36-16-4-10=6.\tag{3}
\]
为证第一项，若 $b_i\ge11$，由[局部双曲分裂](klein-block.md#剩余的特征格)，$V_i$ 至少含四个双曲平面，因为剩余秩至多四。故 $J_i$ 中有缩放二的 $E_8$ 的二进嵌入，且嵌入上的平方长被四整除，格态符号自动为正。由同文的全局比较和[单个八维块定理](eight.md)得 $4\mid D(X)$，矛盾。

因此对每个 $z_i=0$，有 $2m(g_i)\equiv P_L(0)\bmod16$，而 $z_i>0$ 时 $8\mid m(g_i)$。原假设迫使 $P_L(0)\equiv8\bmod16$，且 $z_i=0$ 的指标个数为奇数。三个指标都为零不可能，因为 (3) 将使 $72=4t+\sum b_i\le32+4+30=66$。

只余一个 $z_i=0$，设另两个指标为 $j,k$。因为 $z_j,z_k>0$，由[格对合的下一位](klein-residue.md)必须 $d_j,d_k\le3$，否则 $16\mid P_L(0)$。于是
\[
 34\le r_j,\ r_k\le2\cdot8+4+14=34 .
\]
故 $t=8$，$b_0=4$，$b_j=b_k=14$，$z_j=z_k=2$。令 $\Sigma\subseteq G^\vee$ 为共同不动格 $K$ 上格态符号的像。其核在 $J_0$ 的交中配对全被四整除，而 $J_0=2V_0$ 秩四。行列式比较给 $8\le4+2\dim\Sigma$，故 $\dim\Sigma=2$。

若 $U_j=0$，则 $V_j$ 的秩为十四，含有五个双曲平面，删去一个平面可使符号平凡，仍由单个八维块定理得矛盾。否则 $U_j$ 的秩至少二。它是 $(F_j)_2$ 的幺模正交直和项，而 $z_j=2$，所以正好占满其模二配对的全部非退化部分。$K$ 与此项正交，故 $K\subseteq2F_j^*$。于是 $g_j$ 在 $K$ 上的格态符号也必为 $w\mapsto(-1)^{(w,w)/2}$，与 $g_i$ 给出的相同。这使 $\Sigma$ 的维数至多一，和前段矛盾。因而秩七十二处有 $4\mid D(X)$，定理得证。
