# 反射三点组与四次分裂项

取三维、最近邻、零场、临界无限体积自由态。记 \(G(v)=\langle\sigma_0\sigma_v\rangle\)，\(\chi_R=\sum_{|v|_\infty\le R}G(v)\)，\(a=1/R\)，\(A_R^2=R^3\chi_R\)，\(u_R=\chi_R/A_R\)，\(F_f=A_R^{-1}\sum_y f(ay)\sigma_y\)。Ward 权重是 \((R/2)\sum_x h(ax)\)。保留旧 attempt 的记号 \(d_x=\sigma_{x-e_1}-\sigma_{x+e_1}\)。

## 一个点态双边界

以 \(x=0\) 为中心，\(\theta\) 为第一坐标反射，\(r=e_1,\ r'=-e_1\)。取反射面上两个不同的自旋位置 \(p,q\)，取 \(y_1>0\)，记 \(K(y)=G(y-r)-G(y-r')\)。则
\[
 \delta_{pq}K(y)\ \le\
 \kappa(d_0,\sigma_p,\sigma_q,\sigma_y)\
 \le G(p-q)K(y),\qquad
 \delta_{pq}=
 \frac{\operatorname{Cov}(\sigma_p\sigma_q,\sigma_r\sigma_{r'})}{1-G(2e_1)} .
 \tag{1}
\]
所需的所有 \(p,q\) 均取自 \(\{0,\pm e_2,\pm e_3\}\)，此时 \(\delta_{pq}>0\)。在另一半空间符号反转，在面上响应为零。尤其 \(p=0,q=e_2\) 时，(1) 比较的是旧 attempt 中两个有向直角三点组的真实四点累积量之差。

先在关于该面反射对称的有限自由盒内证明。此时用二变量记号 \(G_\Lambda(u,v)\)；下列有限盒等式中的 \(K\) 指 \(G_\Lambda(r,y)-G_\Lambda(r',y)\)，其余位移记号也在取无限自由盒极限后使用。将正半空间的每对自旋写为 \(D_i=(\sigma_i-\sigma_{\theta i})/2,\ S_i=(\sigma_i+\sigma_{\theta i})/2\)。令 \(J=\{i:D_i\ne0\}\)，面上保留原自旋。给定 \(J\)，\(D\) 的符号在 \(J\) 上形成零场铁磁 Ising 模型，\(S\) 的符号在补集和固定反射面上形成另一个独立的零场铁磁模型。两个内部耦合均为 \(2\beta_c\)，面内耦合为 \(\beta_c\)，面到补集的耦合为 \(2\beta_c\)。非活跃自旋变量 \(D_i\) 或 \(S_i\) 取零。

\(J\) 的权重正比于这两个诱导子图的配分函数之积。每个配分函数的对数关于活跃点集是超模的。具体地，在大、小两个已有点集中同时加入新点，逐条打开它到小点集的边，边耦合的对数导数为二点函数，由第二 Griffiths 不等式，在较大图中更大。新点到额外点的边又有非负导数。可用归一化自旋迹让孤立点贡献一。取点集补保持超模性，故 \(J\) 满足 FKG 格条件，固定某一个点的归属后仍成立。

写 \(\alpha_y(J)=\langle D_r D_y\rangle_J\)，\(b(J)=\langle\sigma_p\sigma_q\rangle_{J^c\cup\mathrm{plane}}\)，内积是各自子图中的自旋期望。前者非负且随 \(J\) 增，后者非负且随 \(J\) 减。原态中 \(d_0=-2D_r\)，它分别与两个面自旋的二点函数都为零。因此
\[
 K(y)=2\mathbb E\alpha_y,\qquad
 \kappa(d_0,\sigma_p,\sigma_q,\sigma_y)=-2\operatorname{Cov}_J(\alpha_y,b).
 \tag{2}
\]
\(\alpha_y=0\) 于 \(r\notin J\)。在 \(r\in J\) 下用 FKG，得到
\(\mathbb E[\alpha_y b]\le\mathbb E[\alpha_y]\mathbb E[b\mid r\in J]\)。
上界则只需 \(\alpha_y b\ge0\)。用
\(\mathbf 1_{\{r\in J\}}=(1-\sigma_r\sigma_{r'})/2\) 展开，恰有
\(\mathbb E b-\mathbb E[b\mid r\in J]=\delta_{pq}\)，即得 (1)。这里的系数取自原态，在所有外部距离上通用。

严格性也可在有限盒中一致验证。记 \(Z_\varnothing\) 为无源电流权重和。Switching 将 (1) 分子写成两电流源集分别为 \(\{p,q,r,r'\},\varnothing\)，且并图中 \(p\) 与 \(q\) 不通的权重，除以 \(Z_\varnothing^2\)。在正半空间用一条路径连 \(p\) 到 \(r\)，在负半空间连 \(q\) 到 \(r'\)。若 \(p=0\) 取单边，否则取 \(p,p+e_1,r\)，负侧同理。两路径顶点互不相交。令第一电流在路径边上取一，其余所有接触路径顶点的边取零，第二电流在全部这些边上取零。剩余两份外部无源电流可自由求和。若路径总长 \(\ell\)，接触的边有 \(k\) 条，删边后的无源配分函数至少为 \(e^{-\beta_c k}Z_\varnothing\)，由归一化自旋迹逐边比较即得。这个事件给分子下界 \(\beta_c^\ell e^{-2\beta_c k}>0\)。取无限自由盒极限得到所述结论。有限能量保证分母正。

## 分裂项的两个符号

取横向集合 \(T=\{\pm e_2,\pm e_3\}\)，记 \(C=\cosh(2\beta_c),\,S=\sinh(2\beta_c)\)。在原态中作累积量 Wick 排序，抽出次数二后，未加平移修正的四次项由以下两族组成。下面的符号均同时包含 \(d_x\) 的两个取向。
\[
 \begin{aligned}
  &\alpha_{ij}:d_x\,\sigma_x\sigma_{x+i}\sigma_{x+j}:,\quad
  \alpha_{ij}=\tfrac12(C^2S^2+S^4G(k-l))>0,
  &&\{k,l\}=T\setminus\{i,j\},\\
  &\gamma_{ijk}:d_x\,\sigma_{x+i}\sigma_{x+j}\sigma_{x+k}:,\quad
  \gamma_{ijk}=\tfrac12(-CS^3+S^4G(l))<0,
  &&\{l\}=T\setminus\{i,j,k\}.
 \end{aligned} \tag{3}
\]
第二个符号用 \(S<C\)。两式都已计入原六次单项式收缩一对自旋的贡献。

给定面上三点 \(P=\{p,q,s\}\)，把 \(F_f,F_g\) 接在各自的累积量上。一个单项式的完整分裂部分为
\[
 \begin{split}
 U_{P,x}(f,g)={}&\langle d_x F_f\rangle\,\kappa(\sigma_{x+P},F_g)\\
 &+\sum_{s\in P}\langle\sigma_{x+s}F_f\rangle\,
       \kappa(d_x,\sigma_{x+(P\setminus\{s\})},F_g)
       +(f\leftrightarrow g).
 \end{split}\tag{4}
\]
集合下标在累积量中代表逐个自旋槽。若 \(f,g\ge0\) 且两个支撑都严格在过 \(x\) 反射面的正侧，(4) 的每项均非负。第一项中的 \(\langle d_x F_f\rangle\le0\)，零场铁磁 Ising 四点累积量由 Lebowitz 不等式非正。后三项用 (1)。这是对微观单点腿位于 \(x+s\) 的实际响应的判断。选用旧 attempt 的标准四次散度修正（四个横向邻点的 Wick 积作中心差分），其三点删除不产生上述两条单位边的直角形状。修正的全部贡献在[完整余项](folded-bulk.md)中另计。

## 固定的宏观检验

存在固定非负光滑紧支撑 \(h,f,g\)，三者两两分离，和无穷多个二进 \(R\)，使
\[
 c\chi_R\le S_+(R)\le C'\chi_R,\qquad
 -C'\chi_R\le S_-(R)\le-c\chi_R . \tag{5}
\]
这里 \(S_+\) 是 (4) 对 (3) 第一族按原系数求和并施加 Ward 权重的结果，\(S_-\) 是第二族的相同读数。上界见[完整余项的局部估计](folded-bulk.md)。给出不使用标度指数或旋转不变切向极限的下界证明。

记 \(q(n)=G(ne_1),\ q_j=q(2^j),\ H_j=\sum_{k=0}^j 8^kq_k\)。MMS 比较给出
\(q(|z|_1)\le G(z)\le q(|z|_\infty)\)，且 \(q\) 递减。按壳求和得 \(\chi_{2^j}\le C H_j\)；原点质量可吸收进常数，因为 \(q(1)>0\)。只需 \(q_j\le C2^{-j}\) 及临界下界 \(H_j\gtrsim 2^{4j/3}\)。前者为红外界与 MMS 的推论，后者由 \(\chi_R\gtrsim R^{4/3}\) 给出。相应输入与推导见 [Duminil-Copin–Panis，定理 1.3 及 MMS 比较](https://arxiv.org/html/2404.05700v2) 和[固定版本的 susceptibility 下界](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/nonsummable-tangent.md)。

无穷多个 \(j\) 满足 \(8^j(q_j-q_{j+1})\ge H_j/32\)。否则令 \(t_j=8^jq_j/H_j\)。若在整个尾部 \(t_j<1/4\)，则 \(H_j/H_{j-1}=(1-t_j)^{-1}<4/3\)，与增长下界矛盾。一旦在尾部 \(t_j\ge1/4\)，假设给 \(q_{j+1}\ge (7/8)q_j\)，且 \(t_{j+1}\ge7t_j/(1+7t_j)>1/4\)。迭代后与 \(q_j\le C2^{-j}\) 矛盾。因此在这些尺度上同时有
\[
 q(R)\ge q(R)-q(2R)\ge c\chi_R/R^3 . \tag{6}
\]

取 \(h\) 为原点边长 \(0.02\) 的小立方体中的非零光滑非负函数，\(f\) 为以 \(0.2e_1\) 为心、半径 \(0.02\) 的非零正 bump。选 \(g\ge0\) 在管道 \([0.55,2.5]\times[-0.075,0.075]^2\) 上等于一，紧支于 \((0.5,2.7)\times(-0.1,0.1)^2\)。对 \(ax\in\operatorname{supp} h\)，所有实际单点偏移 \(s\) 均有 \(\langle\sigma_{x+s}F_f\rangle\ge cR^3q(R)/A_R\ge c u_R\)。这是用 MMS 下界在 \(f\) 的一个固定子球求和。

令 \(v=y-x=(n,w)\)，\(|w|_\infty\le0.02R\)。在 \(0.6R\le n\le2.2R\) 有 \(g(ay)=1\)，全支撑上 \(K(v)\ge0\)。沿每一列求和 \(G(n-1,w)-G(n+1,w)\)，得到两个近端值减两个远端值。近端 \(\ell^1\) 距离小于 \(R\)，远端 \(\ell^\infty\) 距离大于 \(2R\)，故每列至少贡献 \(2[q(R)-q(2R)]\)，取整在大 \(R\) 时不影响比较。用 (1) 在 \(cR^2\) 列求和，得到每个所需面点对的
\[
 \kappa(d_x,\sigma_{x+p},\sigma_{x+q},F_g)
       \ge c_{pq}\,R^2[q(R)-q(2R)]/A_R
       \ge c'_{pq}\,a u_R . \tag{7}
\]
对两族各保留 (4) 中一个这样的分裂项，其他项符号相同。\(R\sum_x h(ax)\asymp R^4\)，\(R^4 a u_R^2=\chi_R\)，(5) 得证。特别地，单独保留 \(p=0,\ q=e_2\) 及一个真实横向 singleton 的直角项已有这个下界。

上述 \(h\) 单独使用时磁接触为零，直接检验源区以外的 Ward 方程。也能使 (5) 与非零的相对平移接触同时成立。取光滑紧支撑的 \(h_0\) 等于一于 \(f\) 的邻域、等于零于 \(g\) 的邻域，令 \(\widehat h=h_0+Mh\)。对 \(h_0\) 的两族读数分别有绝对上界 \(C_{h_0}\chi_R\)，故选一个固定而充分大的 \(M>0\)，(5) 对 \(\widehat h\) 仍成立。由于 \(h\) 在两源上都为零，\(\widehat h\) 的接触恰为 \(\langle F_{D_a f}F_g\rangle\)。将中心差分从 \(f\) 移到 \(G\)，这个接触是
\[
 -\frac{R}{2A_R^2}\sum_{u,y}f(au)g(ay)K(y-u).
\]
对 \(au\in\operatorname{supp}f\)，上面同一批法向列加到 \(u\) 后仍在 \(g=1\) 的管道内。由 (6) 再用一次端点相减，接触绝对值在该列尺度上至少为固定正数；通常的磁两点上界给出 \(O(1)\)。两族的 \(\chi_R\) 量级与有限、非零的接触由同一检验测得。
