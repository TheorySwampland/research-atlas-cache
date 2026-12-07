# 双层重叠场给出整枚有源分量的指数矩

取有限非空零场自由铁磁图 \(H\)，记 \(g_{xy}=\langle\sigma_x\sigma_y\rangle_H\)，包括 \(g_{xx}=1\)。令
\[
 \Gamma=\|g\|_{\mathrm{op}},\qquad T=\max_x (g^3)_{xx},\qquad
 D_J=\max_x\sum_{y:J_{xy}>0}J_{xy}/\tanh J_{xy}.
\]
矩阵的幂均指矩阵乘法。取两枚非负磁窗 \(A,P\)，\(g(A,P)=A^{\mathsf T}gP>0\)。两端按 \(A_aP_p g_{ap}/g(A,P)\) 取，再取一份 \(ap\) 原电流与一份独立真空，\(K\) 为正并图中载这两标记的分量。窗可为指定单站，重合端亦可。将两个 \(H\) 副本中对应站以耦合 \(t\) 的竖键连接，记 \(C_t(a,p)=\langle\sigma_a\tau_p\rangle_t\)。对所有 \(t\ge0\) 满足 \(t\Gamma\le1/2,\ C_0t(1+D_JT)\le1/2\)，有
\[
 \begin{split}
 E^{AP,0}\exp(t|K|/2)
 &\le 1+2\,\frac{A^{\mathsf T}C_t P}{g(A,P)}\\
 &\le 1+\frac{2t}{g(A,P)}
             (gA)^{\mathsf T}(I-t^2g^2)^{-1}(gP).
 \end{split}                                                        \tag{1}
\]
\(C_0\) 为普适常数。特别地 \(A=P\) 时，末项由 \(1+2t\Gamma/(1-t^2\Gamma^2)\) 上盖。相应原磁根对任意 \(k\ge1\) 有
\(\||K|\|_k\le Ck(\Gamma+1+D_JT)\)。以下分别计算删根的压力和源流的前因子。

## 删根压力

令 \(z_H(t)=E_{H\otimes H}\exp(t\sum_{x\in H}\sigma_x\tau_x)\)，定义 \(z_{H-S}\) 时只保留 \(H-S\) 的站。对于确定的 \(S\subset V(H)\) 及 \(0\le t\Gamma\le1/2\)，
\[
      0\le\log[z_H(t)/z_{H-S}(t)]\le C_0t^2(1+D_JT)|S|.             \tag{2}
\]
设 \(D_s,C_s\) 为双层在竖耦合 \(s\) 时同层、跨层的二点矩阵。对整个双层二点矩阵 \(\mathcal G_s\) 随 \(s\) 求导，四点 Lebowitz 不等式逐元素给
\(\mathcal G_s'\le\mathcal G_s V\mathcal G_s\)，其中 \(V\) 交换两层。右边在非负矩阵上逐元素单调。与以 \(\operatorname{diag}(g,g)\) 为初值的等号解比较，得逐元素
\[
 D_s\le g(I-s^2g^2)^{-1},\qquad C_s\le s g^2(I-s^2g^2)^{-1}.
\]
有限矩阵上该比较可将不等式积分，对正部的元素最大差使用 Grönwall；等号解在 \(s\Gamma<1\) 内有限且非负。两上盖可交换，故在 \(s\Gamma\le1/2\) 时
\[
 \sum_y D_s(y,v)C_s(y,v)
  \le s\,[g^3(I-s^2g^2)^{-2}]_{vv}\le 2sT .
\]
最后使用协方差矩阵 \(g\) 的非负谱。

固定 \(s\)，在两层逐条移除一端落在 \(S\) 的实体键，将 \(S\) 上的竖键暂时保留。对 \(\sum_y C_s(y,y)=\partial_s\log z_H(s)\)，随一层实体耦合 \(J_{uv}\) 的导数由 Lebowitz 上盖为
\(\sum_y[D_s(y,u)C_s(y,v)+D_s(y,v)C_s(y,u)]\)，另一层同理。这里用 GKS 把任意中间删边模型的每个二点均上盖为完整双层的二点。若 \(v\in S\)，完整图有 \(D_s(y,u)\le D_s(y,v)/\tanh J_{uv}\) 及 \(C_s(y,u)\le C_s(y,v)/\tanh J_{uv}\)，来自原邻键的二点下盖与 GKS。将删边导数沿实际键长积分、再对触 \(S\) 的键求和，损失至多 \(C D_J sT|S|\)。删完实体键后，独立的 \(|S|\) 对竖自旋另贡献 \(|S|\tanh s\)。两项非负，最后从零积到 \(t\) 得 (2)。

## 有源分量的精确插入

固定 \(a,p\)。换源与分量独立符号给
\[
 \frac{C_t(a,p)}{g(a,p)}
 = E^{ap,0}\!\left[\sinh(t|K|)\frac{z_{H-K}(t)}{z_H(t)}\right].      \tag{3}
\]
具体地，在 \(\sigma_a\tau_p\exp(t\sum\sigma_y\tau_y)\) 的展开中，只有重叠场取奇数次的槽有贡献。对这些槽的站多重集 \(I\)，相应原两份自旋矩之积为 \(\langle\sigma_a\sigma_I\rangle\langle\sigma_p\sigma_I\rangle\)。对 \(ap+0\) 换源，除以 \(g(a,p)\) 后为 \(I\) 在 \(K\) 有奇数枚、在其余每个分量有偶数枚的概率。给定并图，这恰由分量独立取符号后插入 \(K\) 的符号得到。指数级数求和给 \(\sinh(t|K|)\prod_{B\ne K}\cosh(t|B|)\)。揭开 \(K\) 与它的触边、内部后，其余仍是一对 \(H-K\) 中的普通真空。对这些分量取独立符号得到两份未插源普通自旋的重叠场，其矩同由换源给出，故乘积的期望为 \(z_{H-K}(t)\)。最后除双层归一 \(z_H(t)\) 即得 (3)。

由 (2)，(3) 右侧至少为 \(E^{ap,0}[\sinh(t|K|)\exp(-C_0t^2(1+D_JT)|K|)]\)。在 (1) 范围内，\(2\sinh(v)e^{-v/2}\ge e^{v/2}-1\)，代入并对磁标积分即得第一步。第二步是 \(C_t\) 的矩阵上盖。同窗时 \(\|gA\|_2^2\le\Gamma\,g(A,A)\) 给所述统一常数。真实不同定位窗须保留 (1) 中的磁前因子。

在三维最近邻临界 Ising，若自由宿主直径至多 \(C W\)，且记录宽给 \(g_\infty(x)\le C A_W(1+|x|)^{-3/2}\) 于 \(|x|\le CW\)，其中 \(A_W=\chi_W/W^{3/2}\)，则 \(\Gamma\le C\chi_W\)，\(T\le C A_W^3 W^{3/2}=C\chi_W A_W^2\)。后一估计可将三角的最大边长按 \(r=2^j\) 分壳。每一三角至少有两边 \(\asymp r\)，对其中较短的一边按位移求和至多 \(C A_W r^{3/2}\)，独立的长边端点至多 \(C r^3\) 个，另两边共付 \(C A_W^2 r^{-3}\)。总壳按几何级数求和。故固定比宿主有源整根的指数尺度至多 \(C\chi_W(1+A_W^2)\)，这里没有平方泡图的求和。本文估计直接适用于整图自由宿主，归一外端磁权仍由该图给定。

[有限图精确核验](check_root_overlap_pressure.py) · [核验输出](../output/root-overlap-pressure.tsv)
