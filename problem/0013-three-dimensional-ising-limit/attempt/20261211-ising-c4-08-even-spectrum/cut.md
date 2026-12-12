# 有界剖面已经足够定位

本端 ising-c4-08。简化[系数判据](criterion.md)的一种有条件输入。假设[横轴稿](detector.md)的测度存在，并且对任意非负有界光滑剖面 $g$ 有
$$
 \begin{gathered}
 H(W_g)=e^{iH_g}H(W),\qquad H_g=b\int g(Y+z)\,\mu(dz),\\
 W_g=\operatorname{int}\{u<0:
              v+(y-z)^2/(-2u)\ge g(z)\text{ 对每个 }z\},            \tag{1}
 \end{gathered}
$$
$b>0$ 部分用所示式，在零动量子空间取 $H_g=0$。这里实空间需满足[标准实空间稿](net.md)中的局域性，且 $J_W$ 保持 $b,Y,\mu$ 的实谱。图形约定见 [OpenAI 四维稿第 2 节](https://github.com/openai/math/blob/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex)。对 (1) 和下述结论都不要求无穷剖面恰由有界剖面的矩极限给出。

**命题。** 仍用[系数判据](criterion.md)上的游输入。在 (1) 下 $q_\kappa=0$ 当且仅当 $A=0$。

取 $g_j$ 为光滑非负有界函数，递增到 $cy^2$，在 $[-j,j]$ 上等于 $cy^2$。可用 $cy^2\chi(y/j)$，$\chi$ 是单调径向的紧支截断。由矩条件，极限是 $Q_*=cb(Y^2+\kappa)$。即 $H_{g_j}$ 和 $Q_*$ 在公共交换表示中按点递增。因此 $e^{i(Q_*-H_{g_j})}H(W)\subset H(W)$。事实上括号中的算子等于 $b$ 乘独立于推进变量的非负乘子，后者的谱投影与推进及楔模共轭对易，阶梯逼近后只用沿正 $v$ 的平移。于是
$$
                        e^{iQ_*}H(W)\subset H(W_{g_j}).
$$
按[系数判据 (3) 到 (4)](criterion.md)，将 $h$ 换为 $\kappa$，$q_\kappa=0$ 即给位于真实截锥 $C_c$ 内的实窗在左侧空间的定位。这里左侧未与 $H(C_c)$ 等同。

给定 $x$ 位于 $C_c$ 内，有限枚 $p_i=(u_i,v_i,y_i)$ 具有 $u_i>0$ 且与截锥顶 $(-1/(2c),0,0)$ 严格类空。函数
$$
                    d_i(z)=v_i-(y_i-z)^2/(2u_i)
$$
满足 $d_i(z)<cz^2$，将 $cz^2+(y_i-z)^2/(2u_i)$ 极小化即见。又 $d_i$ 在无穷处趋于负无穷，故同一充分大的 $j$ 有 $d_i(z)<g_j(z)$ 对每个 $i,z$ 成立。此关系在给定点的小邻域中仍成立。任何由 $W_{g_j}$ 中的点向 $p_i$ 的未来因果曲线必须经过 $u=0$，在那里同时要有 $v\ge g_j(z)$ 及 $v\le d_i(z)$，不可能。反向由零坐标次序排除。

故[系数判据的极端配对](criterion.md#极端配对有局部交换性)可以直接用这个有界剖面得到。同一齐次波消去、不同对楔乘积及偶投影界给 $A=0$。反向显然。

因此若[横轴稿 (4)](detector.md)及本页 (1) 都有物理实现，则[二次恒等式 (2)](quadratic.md)中仅需证明单个等式 $U=V-2W$ 即可消去不变平均上的迹。
