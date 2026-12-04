# 跨面接合怎样传递块磁化

取零场，块内最近邻耦合均为 \(\beta_c\)。把 \(\mathbb Z^3\) 分成边长 \(\ell\) 的不交立方块。只在相邻块之间删键。每个公共面在其中央一半区域选择 \(b\) 个分散站位，保留穿过这些站位的原键。两侧一一对应，同一块中各键端点互异。可以先在有限个块的自由并图中工作。以下常数对外盒、块数及块长一致。

## 自由块的传输矩阵

以 \(T_i\) 记块 \(i\) 的所有接合端点，以 \(\Gamma_i=(G_i^{\rm f}(p,q))_{p,q\in T_i}\) 记该孤立块的零场二点矩阵。令 \(\Gamma=\bigoplus_i\Gamma_i\)，令 \(P\) 把每个端点换到其跨面键另一端，\(t=\tanh\beta_c\)。假设有固定 \(\rho<1\) 使
\[
                        t\|\Gamma\|_{2\to2}\le\rho.                    \tag{1}
\]
对块内非负磁化 \(M_i=\sum_{x\in i}w_x\sigma_x\)，写 \(v_i=E_i^{\rm f} M_i^2\)，\(a_i(p)=E_i^{\rm f}M_i\sigma_p\)，在别的块补零。任意系数 \(z\) 满足
\[
       |z^\top a_i|^2\le v_i z^\top\Gamma z,\qquad
       \|a_i\|_2^2\le v_i\|\Gamma\| .
\]
设 \(C_{ij}=E_{\rm cut} M_iM_j\) 为接合图上的二点量，\(d(i,j)\) 为粗立方格的 \(\ell^1\) 距离。则
\[
  C_{ij}\le {\bf1}_{i=j}v_i+
       t\sum_{n\ge0} a_i^\top P(t\Gamma P)^n a_j
       \le C_\rho\sqrt{v_i v_j}\,\rho^{d(i,j)} .                    \tag{2}
\]

证明时对块内 \(x\) 与任意目标 \(y\) 用 Simon–Lieb 切割不等式。直接项是 \({\bf1}_{y\in i}G_i^{\rm f}(x,y)\)，从端点 \(p\) 离开的项是 \(tG_i^{\rm f}(x,p)G_{\rm cut}(Pp,y)\)。当 \(y\) 也在该块，给 \(y\) 外接一枚叶站，把目标移到叶站，再除去叶键的 \(\tanh J\)，便得到含直接项的同一个不等式。对 \(M_j\) 求和后，端点响应 \(h(p)=E_{\rm cut}[\sigma_p M_j]\) 逐项满足 \(h\le a_j+t\Gamma P h\)。在有限图迭代，用 (1) 消去余项。对出发块的 \(M_i\) 再用一次切割便得级数。第 \(n\) 项穿过 \(n+1\) 条跨面键，在 \(n+1<d(i,j)\) 时为零。几何级数和上面的协方差范数界证明 (2)。这个估计允许反复走过同一条键。[Duminil-Copin，Cours Peccot，§5.3 Lemma 3.5 及其有限图证明](https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf#page=88)

## 四阶缺口

令 \(M=\sum_iM_i\)，\(D=-\kappa_4(M)=3(EM^2)^2-EM^4\)。铁磁 Ising 的四源恒等式给出，对每一种标签配对均有
\[
  0\le -\kappa(M_i,M_j,M_h,M_l)\le 2 C_{ij}C_{hl}.
\]
这一步在原格站标签上实施，再乘非负系数求和，允许重复标签。选取含有粗格距离最大的一对的配对。式 (2) 使该四块项至多为 \(C_\rho\rho^{\mathrm{diam}(i,j,h,l)}
\sqrt{v_i v_j v_h v_l}\)。最后一个因子以四个 \(v_s^2\) 的算术平均上盖。固定其一，其余三个粗格点在直径 \(n\) 内只有多项式数量，指数尾可和。另一方面 GKS 给接合方差 \(V_{\rm cut}\ge\sum_i v_i\)。所以
\[
       D_{\rm cut}\le C_\rho\sum_i v_i^2,\qquad
       \frac{D_{\rm cut}}{V_{\rm cut}^2}
          \le C_\rho\frac{\sum_i v_i^2}{(\sum_i v_i)^2}.             \tag{3}
\]
所有系数非负，(2) 还给 \(V_{\rm cut}\le C_\rho\sum_i v_i\)，只需用 \(2\sqrt{v_iv_j}\le v_i+v_j\) 求和。对有限支撑的 \(M\) 取自由耗尽即得无限接合图的结论。[Aizenman–Duminil-Copin，四点换源恒等式](https://arxiv.org/abs/1912.07973)

固定非零 \(\varphi\in C_c^\infty(\mathbb R^3)\)，\(\varphi\ge0\)，在一个开立方内有正下界。取 \(w_x=\varphi(x/R)\)，\(k=R/\ell\to\infty\)。至多 \(O(k^3)\) 个块与支撑相交，至少 \(c_\varphi k^3\) 个块在正平台内。用自由块整个磁化的方差作同一把尺，(3) 右端是 \(O_\varphi(k^{-3})\)。完整原格方差 \(V_*\ge V_{\rm cut}\)，故 \(D_{\rm cut}/V_*^2\) 也有这个上界。另一方面，用接合图**自身的标准差**归一后，\(M\) 趋于标准正态。具体地，对归一变量 \(X\)，Lee–Yang 虚零乘积中每对零点 \(\pm i y\) 贡献 \(\log(1+s^2/y^2)\)，允许另有高斯二次项。因此 \(0\le s^2/2-\log E e^{sX}\le[-\kappa_4(X)]s^4/24\) 对实数 \(s\) 成立。可先在有限图证明再耗尽。这是接合图上一枚宽窗的结论。

## 每个面可保留多少条键

在每面的中央方片上选近方形网格，间隔 \(\asymp\ell/\sqrt b\)；不同面的中央方片相距 \(\gtrsim\ell\)。若完整格的 \(G_c(x)\le C_p(1+|x|)^{-p}\)，\(0<p<2\)，GKS 允许用它上盖自由块二点。固定一枚端点，同一面第 \(j\) 圈至多 \(Cj\) 站，别的面合计 \(O(b)\) 站。于是
\[
 \sum_{q\ne p_0}\Gamma_i(p_0,q)
 \le C_p\!\left[
       (\sqrt b/\ell)^p\sum_{j\le C\sqrt b}j^{1-p}
             + b\ell^{-p}\right]\le C'_p b\ell^{-p}.                \tag{4}
\]
对角元为一；取 \(b\le c_p\ell^p\)，充分小的固定 \(c_p>0\) 使 (1) 成立。稀疏站位可以在上述较密网格上取子集。三维逐点红外界给无条件的 \(p=1\)。在已有四源路线留下的 \(G_c(x)=|x|^{-3/2+o(1)}\) 情形，对每个固定 \(0<\epsilon<3/2\) 可保留 \(\lfloor\ell^{3/2-\epsilon}\rfloor\) 条，例如在 (4) 中取 \(p=3/2-\epsilon/2\)。该幂边际没有被当作原模型的无条件临界指数。[三维逐点红外界与 MMS，式 (1.6)](https://arxiv.org/html/2404.05700v2#S1.SS1) · [既有严格幂分支](../20261205-four-source-bubble/four-point.md)

保留这些键后，每对相邻块都已相接，粗格上的闭环全部存在。切除的键在原格中密度仅 \(O(1/\ell)\)。当 \(\ell\to\infty\)，深居块内的任意固定自旋组的矩被自由块与完整原格的相应偶自旋矩夹住，两端具有同一个极限。式 (3) 表明，这种局部收敛与宏观宽窗的高斯涨落可以同时出现。完整原格的其余贡献由[逐键恢复](bond-restoration.md)计算。
