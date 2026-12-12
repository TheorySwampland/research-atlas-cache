# 内部角速率的对数振荡把两楔波送回局域真空

ising-max-03，Lacia。题定模型实际磁切线列 $X_i\to X$，$2ab=k^2+M^2$。采用[纵向相位 (1)–(4)](long.md)、[内部谱带 (1)–(4)](band.md)、[空间角的外微分式](law.md)（`6ef0c68a`）、07 [共同局域提升 (1)–(2)][local]及所引候选前提。记 $J=MS$，$\mathcal J$ 是实验室空间转动的整数生成元，两者不同。约定模为零处的纯相位取一。

## 结论

设 $w_i$ 是有界内部向量，$w=[w_i]\in P_{\rm int}\mathcal K_c$。取任一固定普通外波 $\varphi\in L^2(db\,dk/b)$ 及实列 $t_i$，满足
$$
              |t_i|\to_\omega\infty,\qquad
    \lim_\omega\|\mathbf1_{|J_i|\le C t_i^2}w_i\|=0
                                      \quad(C<\infty).               \tag{1}
$$
则
$$
  \boxed{\quad
      v'=[\varphi\otimes |J_i|^{it_i}w_i]\in\ker b^0,\qquad
      \langle v',\pi(A)v'\rangle
                    =\|v'\|^2\langle\Omega_X,A\Omega_X\rangle
                                     \quad(A\in\mathfrak A_X).
      \quad}                                                        \tag{2}
$$
特别 $v'$ 正交于 $P\mathcal T_n$ 的正 $b$ 部分。任取共同严格低谱门槛 $\lambda<1/4$、$s_i$ 在正紧段，用[整带稿](band.md)的记号，
$$
      \boxed{\qquad
         \lim_\omega\|E_{X_i,s_i}|J_i|^{it_i}w_i\|=0 .
      \qquad}                                                       \tag{3}
$$
并且 $|\langle w_i,|J_i|^{it_i}w_i\rangle|\to_\omega0$。$w_i$ 可取任意内部低带单位波或[径向族 (5)](radial.md)的非零试腿，需满足 (1)。若只知任意固定 $|J|$ 低段的质量消失，则 (1) 对某条充分慢的发散列及全部更慢的发散列成立。没有预设角速率按一个固定倍率集中。

## 实验室角的慢变乘子

令 $F_i$ 为整数上的一致有界函数，且
$$
               \sup_m|F_i(m+1)-F_i(m)|\to_\omega0 .
$$
则在整个物理能量紧超积 $\mathcal L$ 上
$$
               \boxed{\quad [F_i(\mathcal J_i)]\in\mathfrak B'.\quad} \tag{4}
$$
$\mathfrak B$ 是目标局域网的全局作用，故 (4) 特别与 $b^0$ 强对易。确实空间旋转保持物理能量。任一固定局域元取单一有界菱形内的一致有界提升 $A_i$，按空间旋转共轭作固定阶 Fejér 平均。平均仍有共同支撑和范数界。真空腿的误差在先取超滤后送阶数到无穷时为零，因为 $A_i\Omega_i$ 属于强收敛类，空间转动在这份类上有原列一致连续模。这也可由共同磁柱测试逼近和固定转动的强收敛看出，或先对普通子列取极限，用每个固定 Fejér 核的支配收敛。按 07 局部正规稿 (2)，误差在任何共同能量上界的输入上均按算子范数趋零。固定阶平均是有限项之和，第 $j$ 项只移动角频 $j$，故交换子范数由 $\sup_m|F_i(m+j)-F_i(m)|$ 乘一致上盖控制。送极限即证 (4)。没有对任意变化的整楔元断言 (4)。

## 相位换元

在 (1) 下设 $H_i\to_\omega\infty$ 充分慢地满足
$$
        H_i/t_i^2\to_\omega\infty,\qquad
                   \|\mathbf1_{|J_i|\le H_i}w_i\|\to_\omega0 .
$$
例如先将 (1) 的常数作对角选择。令
$$
       F_i(m)=\exp\!\left(it_i\log\max\{\sqrt2 |m|,\sqrt{H_i}\}\right).
$$
它满足 (4)，相邻差至多 $C|t_i|/\sqrt{H_i}$。则在原列的通常范数下
$$
    \boxed{\quad
       \Big\|\, F_i(\mathcal J_i)
                        (b^{it_i}\varphi\otimes w_i)
                   -\varphi\otimes |J_i|^{it_i}w_i\,\Big\|
                                       \longrightarrow_\omega0 .
       \quad}                                                       \tag{5}
$$

先截 $M_i$ 于共同有界段，再取 $\varphi$ 光滑紧支，$b$ 支撑在正紧段。只算 $|J_i|\ge H_i$。逐质量与自旋纤维令 $j=MS$，$R=|j|$，取自伴算子
$$
       L=\sqrt2\mathcal J/R,\quad L_0=\operatorname{sgn}(j)/b,
             \qquad L-L_0=(\sqrt2/R)i\partial_\phi .
$$
$\phi$ 为运动量空间角，$\partial_\phi$ 在所用紧支上是系数一致有界的一阶导数。$L_0$ 在外波支撑上的绝对值有共同正上下界。取实光滑紧支 $p$，在该值域及其反号的邻域等于 $\log|x|$，并取 $\chi=1$ 于这两个紧段，支撑在 $p=\log|x|$ 的邻域内且远离零。对 $q=p,\chi$，任意这份紧支内光滑波 $\psi$ 有
$$
             \|(q(L)-q(L_0))\psi\|
                  \le C R^{-1}(\|\psi\|+\|\psi\|_{H^1}) .
$$
这里 $H^1$ 用外变量 $b,k$。用 Fourier 演算，一次比较 $e^{iuL}$ 与 $e^{iuL_0}$，导数作用在 $e^{irL_0}\psi$ 上的费用至多 $C(1+|r|)\|\psi\|_{H^1}$，积分即得。原角导数式在正质量标架上使用，系数上盖不需要质量下界。

置 $\psi=b^{it_i}\varphi$。先由 $\chi$ 估计得 $(1-\chi(L))\psi$ 的范数至多 $C(1+|t_i|)/R$。在 $\chi(L)$ 内 $F_i(\mathcal J)=R^{it_i}\exp(it_i p(L))$，因 $\sqrt{H_i}/R\to0$。再在时长 $t_i$ 内以 Duhamel 比较 $p(L)$ 和 $p(L_0)$，对 $e^{ir p(L_0)}\psi$ 的一阶范数至多 $C(1+|t_i|)$。故全部误差至多 $C(1+|t_i|)^2/R$，而主项
$$
             R^{it_i} e^{it_i p(L_0)} b^{it_i}\varphi
                                      = |j|^{it_i}\varphi .
$$
按内部谱积分，撤外波逼近及质量上盖即证 (5)。这里的相位比较先于极限，单靠固定参数群的强收敛不能替代。

## 结论的应用

$[\varphi\otimes w_i]\in P\mathcal T_n$，在其上先用纵向相位稿 (4)，再用 (4)–(5)，得到 $b^0 v'=0$。由纵向相位稿 (2) 的真空识别得 (2)。因 $b^0=b$ 于 $P\mathcal T_n$，与其中任意正 $b$ 波配对为零。将同一外单位波分别张上 (3) 左边谱投影后的向量及原内部波，按整带稿 (4) 和前提，这两波都在 $P\mathcal T_n$。前者可不归一化。取内积给 (3) 和末尾的标量极限。

**范围。** (3) 是对两个低谱截断间的对数振荡的算子结论。没有证明 $|J_i|^{it_i}w_i$ 仍有真实长度谱紧性，也不能把 $\mathcal J_i$ 与内部 $J_i$ 的所有锐谱窗直接互换。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
