# 固定增幅的任意终深与两个时间之间的过渡

沿用[高斯校正 (1)](cutoff.md)、[费率稿](rate.md)、[形状曲率 (1)–(4)](coefficient.md)和[早时损失](early.md)的候选输入。仍在固定倍率的同一共同聚点列上。本文去掉 $j\delta^{m+2}\le c_1$ 的终深限制，并计算在 $j\delta^2$ 已发散、$j\delta^{m+1}$ 仍趋零时的第一项损失。

## 结论

设 $m\ge2$ 和 $\rho>0$ 满足[磁荷匹配 (1)](ratio.md)，置
$$
              \eta=\delta^{m-1},\qquad
              S=j\delta^2,\qquad t=j\delta^{m+1}=\eta S .
$$
从一对真站或一对固定正强度的二值叶起，先按 $\delta$ 复制一次，再按 $1+\delta$ 复制 $j$ 次，所得表记为 $E$。两层微分费用按[分层稿 (1)](separate.md)归一，$\lambda_0=\lambda\theta_Y/\theta_X$。取 $\theta_X=\theta_Y=1$ 即原站单位。对所有充分小的 $\delta>0$ 和任意有限 $j$，可选择实际原格表使
$$
 \boxed{\qquad
               \mathfrak J_E^0(1,1)\ge c\exp(-Ct) .
 \qquad}                                                            \tag{1}
$$
首个未匹配阶无需有差异。若 $2m+1$ 阶有首差，采用[系数稿 (1)](coefficient.md)中的 $\kappa,\zeta,\Lambda_*=\sqrt{\kappa\zeta}/(2\pi)$，则每个终深可同时取表满足下面两种结论。

* $\delta\downarrow0$、$t\to\infty$，允许任意发散速度，有
$$
   \frac{-\log\mathfrak J_E^0(1,1)}{t}\longrightarrow \Lambda_* .
                                                                    \tag{2}
$$
真站时再作一次常权复制，真实 $J_f(E')/(M'b_{R'})$ 的负对数除以 $t$ 也趋于 $\Lambda_*$，体窗要求如[费率稿 (1)](rate.md)。一对真站可以换成[两标种子](ratio.md#两枚真标就可得到正定初始矩阵)，结论不变。
* 若 $\lambda_0=\rho$，只需 $\delta\downarrow0$、$S\to\infty$，则对任意固定有界的 $z$ 一致有
$$
 \boxed{\qquad
     \frac{-\log\mathfrak J_E^0(1+\eta z,1-\eta z)}{t}
                                \longrightarrow\Lambda_* .
 \qquad}                                                            \tag{3}
$$
特别当 $t\downarrow0$ 时，分子换成 $1-\mathfrak J_E^0(1+\eta z,1-\eta z)$ 结论相同。这给出与[早时曲线 (1)](early.md)长期斜率相同的过渡。这里若 $\lambda=\rho$，直接读真站即可。

## 任意终深的纯乘积下盖

将[分层替换](separate.md)用于每一步。单对种子在两份完整报告下给正定起点，输入矩阵 $H_i=\operatorname{diag}(\alpha_X^2,\alpha_Y^2)$ 满足 $c\delta I\preceq H_i\preceq C\delta I$，经过 $l_0=O(\delta^{-1}\log(1/\delta))$ 步后 $H_i/\delta=\operatorname{diag}(1/d_X,1/d_Y)+o(1)$，其中 $d_i$ 为常窗方差。两标种子用各自完整表，起始矩阵也正定。由[二阶矩阵展开](../skeleton/gram.md)和[实际表迭代](../skeleton/gram-table.md)，对给定有限终深，这些界在选择实际半径时仍能保持。

令 $u=\lambda_0a,\ v=\rho b,\ x=(u-v)/(u+v)$。先只证明 $1/3\le u/v\le3$ 上的比较。在此区间，[高斯校正 (1)](cutoff.md)的两份真正密度满足
$$
     \|\widehat p_i-1\|_p\le C_p\delta,\qquad
     \|\widehat p_X-\widehat p_Y\|_p
                           \le C_p\delta(|x|+\eta) .
$$
第二式如[比值稿 (3)](ratio.md)，因为校正后的切向比值为 $r=\rho(1+x)/(1-x)$，低阶各核在 $x=0$ 为零。取 $V=(u+v)f_{\eta/4}(x)$，$f$ 用[比值稿 (4)](ratio.md)的磨平函数。该稿同一估计给
$$
       E V(a\widehat p_X,b\widehat p_Y)
                         \ge(1-C\delta^{m+1}) V(a,b).
$$
传入本步的旧费用下盖在全权域成立，故密度改变后的权也在其覆盖内。本步只须在上述区间用高斯校正，区间外减小过大的权直到端点，$V$ 不变，费用不增。这样新下盖仍在全域成立。

若旧表费用至少为 $c_i V$，则取下一半径充分大后，可在全权域取新系数
$$
                   c_{i+1}= c_i(1-C\delta^{m+1}-\delta^{m+2}).
                                                                    \tag{4}
$$
确实，按一次齐次性只需在 $a+b=1$ 和截后区间考察，其中 $V$ 有固定正下盖。先给定正的 $c_i$，再把网格极限误差取到 $c_i\delta^{m+2}\inf V$ 以内。由新费用一致 Lipschitz 性及 $V$ 的连续性，用有限网即可。这里即使 $c_i$ 已任意小，也只改变下一半径所需的下限。按[高斯校正 (1)](cutoff.md)第一行，取极限后本来就没有与 $c_i$ 无关的裁负损失。起点有正系数，迭代 (4) 即得 (1)。

## 把磨平的宽度缩至固定倍 $\eta$

在首差成立时，取任一充分大的固定数 $K$，把[系数稿 (3)–(4)](coefficient.md)的拼接点从 $\sqrt\eta$ 改为 $r_0=K\eta$，定义
$$
    A(x)=\kappa x^2+\zeta\eta^2/4,\qquad
      B_{\eta,K}=\left(\int_0^{K\eta}\frac{dy}{A(y)}\right)^{-1}
               =2\eta\Lambda_K,\qquad
      \Lambda_K=\left(2\int_0^K
                 \frac{dy}{\kappa y^2+\zeta/4}\right)^{-1}.
$$
则 $\Lambda_K\downarrow\Lambda_*$。偶函数 $F$ 在区间外取 $1-|x|$，在区间内取 $-F''=B_{\eta,K}/A$ 及 $F'(0)=0$，连续拼接。它满足
$$
      (1-K\eta)(1-|x|)\le F(x)\le1-|x|.
$$
令 $V=(u+v)F(x)$。对给定 $K$，经过 $l_0$ 步后，在 $|x|\le2K\eta$ 上由[系数稿 (3)](coefficient.md)的正交混沌计算，
$$
      \tfrac14 E(\widehat p_X-\widehat p_Y)^2
                      =(1+o(1))\delta^2 A(x).
$$
校正稿 (1) 的误差取到 $O_{L^p}(\delta^{m+1})$ 即够。平衡前用 $C\delta^2 A(x)$ 上盖。由[系数稿 (4)](coefficient.md)同一凹函数估计，平衡后的 (4) 可取 $C=\Lambda_K+o(1)$，平衡前取 $C=C_K$。具体地，在 $|x|\le2K\eta$，高概率跳步线段上 $A$ 的相对变化为 $O(\sqrt\delta)$，且 $F=1+O_K(\eta)$。在 $|x|>2K\eta$，跨过拼接点的相对损失为 $o(\delta^{m+1})$，因 $\eta\le |x|/(2K)$。过大的费用权仍按上一节截断。

平衡前的总对数损失至多
$$
                 C_K(l_0+1)\delta^{m+1}
                        = O_K(\eta\delta\log(1/\delta)).
$$
对任意固定正叶强度，起点下盖系数可取固定正数，故 $t\to\infty$ 时得到 (2) 的上极限至多 $\Lambda_K$。对于 $\lambda_0=\rho$ 的单对种子，起点恰为 $\min(a,b)$，所以可取起始系数 $1/(2\rho)$。代入 $a=b=1$ 得
$$
     -\log\mathfrak J_E^0(1,1)
                 \le O_K(\eta)+(\Lambda_K+o(1))t .
                                                                    \tag{5}
$$
$t/\eta=S\to\infty$ 即可忽略首项。先固定 $K$ 再取极限，送 $K\to\infty$，得 (3) 在 $z=0$ 时的上极限。这里若用 $\sqrt\eta$ 的原拼接点和原先的粗初值估计，在 $S$ 很慢发散时会损失第一项的精度。

## 反向由根节点的精确质量给出

用[费率稿 (2)–(4)](rate.md)的分段上盖，起点改成一对叶的平均。该稿跟踪的两份实际原站磁荷为 $\ell_X$ 和 $\lambda\ell_Y$，根质量 $M_0=\rho\theta_X+\lambda\theta_Y$，根比值 $x_0=(\lambda\theta_Y-\rho\theta_X)/M_0$，首步按[早时稿](early.md#任意短的临界预热)保持分投影方差预算。真实叶表也可用于每个分裂，私有辅助数与叶本身分开。因两叶强度固定为正，终端较小归一磁荷仍至多为 $C M(1-|x|)$，故 (2) 的下极限由该稿直接给出。

若 $\lambda_0=\rho$，则 $M_0=2\rho\theta_X$ 且 $x_0=0$。每个终端节点较小归一磁荷**恰为** $M(1-|x|)/M_0$。按质量份额抽取路径，令 $P$ 为费率稿的补偿函数。$P(0)=1$，故对每个固定 $0<\varepsilon<\Lambda_*/2$，
$$
    \mathfrak J_E^0(1,1)
       \le E(1-|x_{\rm end}|)\le E P(|x_{\rm end}|)
       \le \exp[-(\Lambda_*-\varepsilon)t+C_\varepsilon\eta] .
                                                                    \tag{6}
$$
末尾未完成的一段至多损 $C_\varepsilon\delta^{-2}$ 次，解释了最后一项。真实表实现时可在右侧再乘 $1+o(\eta)$，因为先定终深后才选物理半径。于是 $S\to\infty$ 时有相应的下极限。对有界 $z$，由单调性和正齐次性，
$$
  (1-\eta|z|)\mathfrak J_E^0(1,1)
      \le\mathfrak J_E^0(1+\eta z,1-\eta z)
      \le(1+\eta|z|)\mathfrak J_E^0(1,1).
$$
两端对数差为 $O_z(\eta)=o(t)$，结合 (5)、(6) 即得 (3)。上述下盖和分裂上盖可在各次有限终深同取物理半径，参见[费率稿最后一节](rate.md#不同分支可在不同深度完成一段)。真站时[一次复制 (3)](../skeleton/decision.md)给 (2) 的实际体窗版本。

(3) 不把 $O(\sqrt\delta)$ 的末次复制误差当作 $o(t)$。本页的过渡针对配准的微分费用。所有结论仍允许在一条实际倍率聚点列上有首差，尚未推出 Comparator C。
