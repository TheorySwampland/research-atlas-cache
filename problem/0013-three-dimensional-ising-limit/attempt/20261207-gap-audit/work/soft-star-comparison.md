# 软星符号与偶费用的两个非负差额

在有限零场铁磁 Ising 图上取两个非负窗 \(X,Y\)，令 \(G=\langle XY\rangle\)、\(M(s,v)=\langle e^{sX+vY}\rangle\)。固定真实剂量 \(t>0\)，置
\[
 \Gamma=\log\frac{M(t,t)}{M(t,0)M(0,t)},\quad
 K=\tfrac12\log\frac{M(t,t)}{M(t,-t)},\quad
 g=\tanh K,\quad
 \pi=\frac{M(t,0)M(0,t)}{[M(t,t)+M(t,-t)]/2}.
\]
\(g\) 是两枚自由软星的符号二点，\(\pi\) 是同一星图及原图双真空的偶标成功率。逐个有限图有
\[
     \Gamma\le K\le t^2G,\qquad
     \pi\ge\sqrt{1-g^2}\ge\operatorname{sech}(t^2G).                 \tag{1}
\]
并且
\[
 t^2G-\Gamma=
     \underbrace{t^2G-\operatorname{artanh}g}_{\ge0}
    +\underbrace{\log\frac{\pi}{\sqrt{1-g^2}}}_{\ge0}.              \tag{2}
\]
设 \(V\) 是原无限图中 \(X+Y\) 的方差，\(a=t\sqrt V\)。原四阶的下界是 (2) 右端乘 \(24/a^4\)。因此固定 \(a\) 时，只须在无界尺度给任一差额独立的正常数下盖。早层的星合并能付多小，与最后两星的实际差额是不同的量。[物理软星和原四阶](soft-star-transport.md)

为证，抽同一原图的两份独立自旋，令 \(S\) 为其同号域，补集为分歧域。给定 \(S\)，跨域能量抵消，两域各自独立，耦合为原来的两倍。用归一自旋迹，\(S\) 的权正比于 \(Z_{2J}(S)Z_{2J}(S^c)\)。\(\log Z_{2J}(S)\) 对站集超模。事实上把所有站保留，只开启诱导子图的内部键；在两嵌套站集各加同一个站，较大图多开启若干正键，已有键的开启收益也因 GKS 增大。补集因子同样超模，故 \(S\) 的律满足 FKG。写 \(A(S)=\langle e^{2tX_S}\rangle_{S,2J}\)、\(B(S^c)=\langle e^{2tY_{S^c}}\rangle_{S^c,2J}\)。各自对所属站集递增，由正场 GKS 或逐项非负场展开。精确地，
\[
 M(t,t)M(t,-t)=E[A(S)B(S^c)]
   \le E[A(S)]E[B(S^c)]=M(t,0)^2M(0,t)^2.
\]
这给 \(\Gamma\le K\)。另一方面，\(2K\) 是 \(\operatorname{Cov}_{uX+vY}(X,Y)\) 在 \(0\le u\le t,-t\le v\le t\) 上的积分。Ding–Song–Sun 任意场协方差比较把每项上盖为 \(G\)，因此 \(K\le t^2G\)。从 \(\Gamma=\log(1+g)-\log\pi\) 得 (1)–(2)。第一差额还等于上述矩形上 \(G-\operatorname{Cov}_{uX+vY}(X,Y)\) 积分的一半。[任意场协方差比较](https://arxiv.org/abs/2107.09243)

## 先造很多枚局部右星

把 \(Y=\sum_{i=1}^nY_i\) 按空间小胞拆开，\(W_P=\prod_i\cosh(tY_i)\)。给这些胞逐一接上独立右星，只在左边固定实际场 \(tX\)，则右星产生的偶费用
\[
 D_P=\log\frac{\langle e^{tX}W_P\rangle}
                     {\langle e^{tX}\rangle\langle W_P\rangle}
  \le\frac{t^4}{2}\big\|(I-t^2 C)^{-1} b\big\|_2^2 ,
 \quad C_{ij}=\langle Y_iY_j\rangle_0,\quad b_i=\langle XY_i\rangle_0, \tag{3}
\]
其中 \(t^2\|C\|_{2\to2}<1\)。第 \(i\) 次的基底是包括之前各独立星的真实零场图。在该图用 (1) 得
\[
 \log\frac{\langle e^{tX}\cosh(tY_i)\rangle_{i-1}}
                 {\langle e^{tX}\rangle_{i-1}\langle\cosh(tY_i)\rangle_{i-1}}
          \le\log\cosh\big(t^2\langle XY_i\rangle_{i-1}\big).
\]
左侧逐步望远镜，各项非负。为比较实际已经增强的二点，把所有将用的星键写成对称邻接矩阵 \(B\)（星到体站的项为 \(t\) 乘相应窗系数）。同时把星键强度从 \(s=0\) 开到 1。原零场全二点矩阵 \(T(s)\) 满足逐项 \(T'\le TBT\)，这是对各物理键导数使用 Lebowitz 四点上界。初值为 \(T_0=\operatorname{diag}(G_0,I)\)。在所有元素非负的锥内比较这个合作型微分不等式与准确矩阵方程，得到 \(T(s)\le(I-sT_0B)^{-1}T_0\) 逐项。所给条件使此 Neumann 级数全程收敛，因为 \(\rho(T_0B)=t\sqrt{\rho(C)}\)。已有星只是总星图的铁磁子图，故 \(\langle XY_i\rangle_{i-1}\le[(I-t^2C)^{-1}b]_i\)。再用 \(\log\cosh z\le z^2/2\) 得 (3)。

## 全部早期费用为零也能饱和

取 \(N\) 个独立铁磁二联体，每对 \((\sigma_i,\tau_i)\) 的真实相关均为 \(r\in(0,1)\)。令 \(X=N^{-1/2}\sum_i\sigma_i\)、\(Y=N^{-1/2}\sum_i\tau_i\)。此模型只检验上述比较所能推出的内容，未施加三维临界几何。取 \(v=r\tanh^2(t/\sqrt N)\)，直接配分得到
\[
 G=r,\qquad \Gamma_N=N\log(1+v),\qquad K_N=N\operatorname{artanh}v.
\]
两项都趋于 \(rt^2\)，而归一磁窗的四阶缺口为 \(O(1/N)\)。若最初每枚右星只接一站，则 \(C=I/N\)、\(b_i=r/N\)，且 \(W_P=\cosh(t/\sqrt N)^N\) 是确定常数，故真实早期费用严格等于零。把右端合成各含 \(n_j\) 站的独立星后，
\[
 D_P=\sum_j\log\frac{(1+v)^{n_j}+(1-v)^{n_j}}{2}.
\]
若 \(n_j/N\to\alpha_j\)，固定个块的极限为 \(\sum_j\log\cosh(\alpha_jrt^2)\)。最终合为一星时偶费用为 \(\log\cosh(rt^2)\)，另一符号项 \(\log[1+\tanh(rt^2)]\) 恰补成 \(rt^2\)。(2) 的两项都趋零。要从实际三维获得正常数四阶，尚需用该模型自己的几何或场响应，让至少一项在无界尺度上严格偏离这一饱和值。

同样的饱和可保留三维光滑体窗和固定最近邻耦合。在 \(\mathbb Z^3\) 的各水平面置临界二维最近邻 Ising，面与面之间不连键。在水平方向取分离的非负平面窗 \(A_R,B_R\)，两枚三维窗都乘同一个非零非负纵向光滑剖面 \(\psi(z/R)\)。取 \(s_R^2=\operatorname{Var}_{2d}(A_R+B_R)\)。平面二点的 \(|x-y|^{-1/4}\) 渐近及其可积性给 \(\langle A_R B_R\rangle/s_R^2\to c>0\)。用 \(s_R\sqrt{\sum_z\psi(z/R)^2}\) 归一两个体窗。每层的标准化 \(A_R,B_R\) 由零场高斯母函数上盖有统一指数矩，\(A_R\pm B_R\) 也由 Cauchy–Schwarz 有相应界。各层独立，每层剂量为 \(O(R^{-1/2})\)。把每层对数母函数在零点展开到二阶，翻号对称使余项为 \(O(R^{-2})\)，加 \(O(R)\) 层仍趋零。因此固定归一剂量 \(a\) 下 \(K,\Gamma\to a^2 c\)，总体归一四阶为 \(O(R^{-1})\)。若早期每枚右星接一整个水平窗，(3) 中 \(C\) 是对角阵且每个对角元及 \(b_i\) 均为 \(O(R^{-1})\)，早期费用趋零。这个三维嵌入模型处在平面临界温度，纵向键为零。原各向均有键的三维格需要额外使用不同层之间的真实联结。[二维全平面临界二点渐近](https://arxiv.org/abs/2104.12858)
