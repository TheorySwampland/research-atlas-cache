# 实际有源分量在局部测试盒中的访问尾界

写 \(\chi_W=\sum_{Q_W}g_\infty,\ h_W=\chi_W/W^3,\ B_L=\sum_{Q_L}g_\infty^2\)，使用三维均匀临界格的磁单位。先在有限零场自由图上，令 \(G_{xy}=g_H(x,y)\)，以非负窗 \(A,p\) 抽真实磁端对，归一为 \(g(A,p)>0\)，再抽该对的有源流及一份独立真空。写 \(K\) 为有源分量在两流正支撑并图中的站集，\(N=|K\cap S|\)，其中 \(S\) 是确定站集，\(D=(G_{xy})_{x,y\in S}\)。取有限立方中足够大的 \(W\)，使
\[
 \begin{split}
 &|S|\le C W^3,\qquad
 \sup_{x\in S}\max\{g(A,x),g(p,x)\}\le C h_W,\qquad g(A,p)\ge c h_W,\\
 &\|D\|_{\rm op}\le C\chi_W,\qquad \operatorname{tr}(D^2)\le C W^3 B_{C'W}.
 \end{split}                                                            \tag{1}
\]
这些是所用图和所选窗的条件。对 \(0\le t\le c'/\chi_W\) 有
\[
            E^{Ap,0}\cosh(tN)\le C'\exp(C't^2 W^3 B_{C'W}).            \tag{2}
\]
它控制积分的访问次数，只需要二点的 Wick 上盖。

为证明 (2)，给双流并图每个分量一个独立公平符号 \(\varepsilon_D\)，\(Y=\sum_D\varepsilon_D |D\cap S|\)。给定分割，\(E_\varepsilon e^{tY}=\prod_D\cosh(t|D\cap S|)\ge\cosh(tN)\)。符号场的任一偶矩由电流换源精确计算。在外端固定为 \(a,i\) 时，给偶数个站标 \(T\)，其符号矩乘 \(g(a,i)\)，等于 \(\langle\sigma_a\sigma_i\sigma_T\rangle\langle\sigma_T\rangle\)。因为待翻的 \(T\) 在每个正分量中须有偶数个标记。重复站按槽计数。奇矩为零。两因子的 Ising 偶矩分别用协方差 \(G\) 的高斯 Wick 配对和上盖；磁端窗非负，故保留系数逐项上盖。

令 \(Z,Z'\) 为两份独立、协方差 \(G\) 的高斯向量，\(Y_*=\sum_{x\in S} Z_x Z'_x\)。先对 \(Z'\) 积分得到二次型，再对 \(Z\) 积分，有
\[
 E_{Z'}e^{tY_*}=\exp(t^2 Z_S^T D Z_S/2),\qquad Z_*(t)=\det(I-t^2 D^2)^{-1/2}.
\]
在 \(t\|D\|_{\rm op}\le1/2\)，\(Z_*(t)\le\exp(Ct^2\operatorname{tr}D^2)\)。带外端插入的高斯积分除以 \(Z_*(t)\) 等于
\[
 g(A,p)+\sum_{j\ge1}t^{2j}\,G_{A,S}D^{\,2j-1}G_{S,p}.
\]
可由完成平方或对高斯外端协方差逐项展开得到，半正定奇异矩阵用连续逼近。由 (1)，第 \(j\) 项绝对值至多 \(C h_W^2 |S|\,t^{2j}\|D\|_{\rm op}^{\,2j-1}\le C h_W(Ct\chi_W)^{2j}\)，最后一步也可直接用 \(\|D\|_{\rm op}\le C\chi_W\)。缩小 \(c'\) 后求和、除以 \(g(A,p)\) 即证 (2)。

因此对任意原根报告上的 \(0\le Z\le1,\ s=E^{Ap,0}Z>0\)，有
\[
 E^{Ap,0}(NZ)\le C\chi_W s
 \left[\sqrt{L\log(2/s)}+\log(2/s)\right],\qquad
 L=1+\frac{W^3 B_{C'W}}{\chi_W^2}.                                     \tag{3}
\]
归一密度 \(Z/s\) 相对原律的熵至多 \(\log(1/s)\)。用熵的指数矩不等式，或在此密度下对 \(e^{tN}\) 用 Jensen，得 \(tE(NZ)/s\le \log(2C'/s)+C't^2W^3 B_{C'W}\)。取 \(t=\min(c'/\chi_W,\sqrt{\log(2/s)/(W^3B_{C'W})})\)，调整绝对常数即得 (3)。

在[移动一个外端的精确式](four-point-port.md)中，\(Z=1-g_{H-K}(q,r)/g_H(q,r)\) 正是由根造成的删域损失。式 (3) 对这种随整份根记录而变的权也成立。根局限在整个宿主时，还可通过垂直耦合两份 Ising 自旋直接估计被删配分和，[由三角图给出指数矩](root-overlap-pressure.md)。
