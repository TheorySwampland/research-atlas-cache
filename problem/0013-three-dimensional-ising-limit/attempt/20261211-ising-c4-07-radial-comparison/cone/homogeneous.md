# 给标记加回一次动量

将[标记空间](module.md)、[解析密度](density.md)及[楔和剖面的模反射](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)作为候选输入。$J,\Delta,B_0,U_s,\beta_s$ 均按[一次荷转换稿](charge.md)。特别 $J$ 作为反酉保持各实际 $l_y$ 的联合正谱与位置，$U_s$ 对这些算子共轭为 $l_y\mapsto e^s l_y$，位置不变。前者可先对连续位置读数用 $JH_gJ=H_g$，再在生成的交换代数中取可测原子。以下构造总计数导数的协变实现。

## 权为实际动量

以有界半开区间可数分割位置轴，动量上取光滑紧支非负的局部有限单位分解再乘 $l$，即 $\sum_j\varphi_j(l)=l$。对每个位置区间和每枚 $\varphi_j$ 取[标记空间](module.md)的实现，作可数直和。令 $\delta$ 为各导数的直和，在 $\operatorname{Dom}\sqrt b$ 上有
$$
        \|\delta\xi\|^2=\langle\xi,Q_{\rm a}\xi\rangle,\qquad
        Q_{\rm a}=\sum_y l_y\le b .
$$
有界 Borel 标签乘子记作 $h_*=h(Y_*,L_*)$。保留由所有 $h_*\delta\xi$ 在两侧表示下生成的最小闭子空间 $\mathcal K$，允许它小于原来的直和。$\pi,\pi'$ 是限制后的正规幺表示。此时
$$
 \begin{gathered}
        \langle\delta\xi,h_*\delta\eta\rangle
             =\left\langle \xi,\sum_y l_y h(y,l_y)\eta\right\rangle,\\
        \delta(AC\Omega)=\pi(A)\delta(C\Omega)+\pi'(C)\delta(A\Omega)
                       \quad(A\in\mathcal N,\ C\in\mathcal N'
                                          \text{ 均光滑}).
 \end{gathered}                                                       \tag{1}
$$
单侧生成[式 (5)](module.md#单侧生成和酉限制)在此仍成立，取 $\mathcal K_0$ 为上述标记向量的闭线性张成。具体只须用 $b$ 平移光滑的 $C\Omega$ 在 $\sqrt b$ 图上稠密，Leibniz 式把 $\pi'(C)\delta A\Omega$ 移到左表示生成的闭空间。交换左右同样成立。与全部物理标签对易的向内酉的提升也保留在 $\mathcal K$，按[提升式 (2)](module.md#固定权及目标)和两侧生成即可。其与标签乘子对易。

按 $L_*$ 单独分解时，$\pi,\pi'$ 在几乎处处的纤维上各自都是正规表示。每个直和项由[动量分解 (4)](density.md#按选中动量的单独分解)得到此结论。可数直和仍然正规，限制到与 $L_*$ 及两侧表示对易的投影时，先在可数强星稠密表上取共同满测集，再使用纤维正规性，故结论保留。

## 模反射

在[物理超积 (4)](module.md#把单个-stinespring-空间放进物理空间超积)的第一层坐标中，设所用的向内酉为 $V_j$。它们是实物理标记函数的指数 $e^{iK_j}$，$J V_j J=V_j^*$。逐坐标用反酉对合 $-V_j J$。它把 $V_j A V_j^*$ 共轭到 $J A J$，并满足
$$
                   -V_j J(V_j-1)=(V_j-1)J .
$$
所以沿全文各层超积、直和及最小空间限制，得到反酉对合 $J_*$，有
$$
            J_*\pi(A)J_*=\pi'(J A J),\qquad
            J_*\delta\xi=\delta J\xi,\qquad
            J_* h_* J_*=\bar h_* .                                \tag{2}
$$
在第一层无需预先假定算子保持某个给定的 Stinespring 子空间，在[标记稿](module.md) 的较大空间中先作，再取生成空间即可。

## 推进

对[解析密度稿](density.md#光滑输入)的右楔光滑整解析算子 $C,D$ 和任意 $A\in\mathcal N$，由该稿 (2)–(3)，
$$
           \langle\delta C\Omega,h_*\pi(A)\delta D\Omega\rangle
                 =\int_0^\infty
                    \lambda\,J_\lambda^{h(\cdot,\lambda)}
                                       (C,D;A)\,d\lambda .         \tag{3}
$$
上标是位置方向的线性积分，即先按 $J_\lambda^I$ 定义的复测度给出，对复权按整个 (2) 的值作线性延拓。对有界位置窗及紧动量带先逐直和项验证，再由 (1) 和 $\pi(A)$ 与标签对易作 Cauchy 估计，取带穷尽。积分对有界标记绝对收敛，按上述矩阵元的总变差估计。不要将 (2) 的三个单项各自在全动量轴上积分，它们可以分别不绝对收敛。

对固定 $I$，解析密度中的乘子满足
$$
                U_s^* R_\lambda(I) U_s=e^s R_{e^s\lambda}(I) .
$$
因此
$$
         J_\lambda^I(\beta_s C,\beta_s D;\beta_s A)
                        =e^s J_{e^s\lambda}^I(C,D;A).
$$
确实 $U_s$ 固定真空且与 $\Delta^{1/4}$ 交换，实推进与 $C,D$ 的虚推进也可换序。按 (3) 换元和内积极化，得到稠密测试上的等距映射
$$
  W_s\big(\pi(A)h(Y_*,L_*)\delta C\Omega\big)
       = e^{s/2}\pi(\beta_s A)\,
                     h(Y_*,e^s L_*)\delta(\beta_s C)\Omega .        \tag{4}
$$
单侧生成和光滑整解析 $C\Omega$ 的图稠密性保证此测试族稠密。逆映射用 $-s$，且有群律。对连续紧支 $h$，(4) 的强连续性由原推进在 $\sqrt b$ 图上的连续性、标签函数的一致连续性及表示正规性得到。故有强连续群。它满足
$$
       W_s\delta\xi=e^{s/2}\delta U_s\xi,\qquad
       W_s\pi(A)W_s^*=\pi(\beta_s A),\qquad
       W_s h(Y_*,L_*)W_s^*=h(Y_*,e^s L_*).
$$
第一式取连续标记穷尽后再用图稠密。对光滑 $A,C$，用 (1) 将 $\pi'(C)\delta A\Omega$ 写成 $\delta(AC\Omega)-\pi(A)\delta C\Omega$。因此 $W_s\pi'(C)W_s^*=\pi'(\beta_s C)$ 在 $\mathcal K_0$ 上成立，再由与左表示对易推广到全部空间。由 (2) 及 $J U_s=U_sJ$，在同一生成族上还得到 $J_* W_s=W_s J_*$。这样[一次荷转换 (1)–(2)](charge.md#假设与结论) 所需的协变关系全部成立。

## 可以选取的额外标记

设 $Z$ 是 $\mathcal K$ 上的正压缩，和 $\pi,\pi'$、$J_*,W_s$ 全部对易，在 $\mathcal K_0$ 上成为有界实标记乘子。此处后一表述允许标记依赖整份物理谱点及选中的那个原子。确切地，若 $z(\omega,y)$ 满足
$$
      \langle\delta\xi,h_* Z\delta\eta\rangle
             =\left\langle\xi,\left(\sum_y l_y h(y,l_y)
                                             z(\omega,y)\right)\eta\right\rangle
                                                                    \tag{5}
$$
且 $Z$ 也与标签乘子对易，则任一非负有界 Borel 函数 $g$ 所给的
$$
                         Q=\sum_y l_y g(y) z(\omega,y)
$$
在 $0\le z\le1$ 时是向内荷。只需 $0\le g\le1$，其它乘正数。用 $(g(Y_*)Z)^{1/2}\delta$ 代 $\delta$，(1)–(2)、(4) 给[一次荷转换引理](charge.md)的全部假设。这个步骤需要在整个表示上对易，只在 $\mathcal K_0$ 有读数并不能自动使用。
