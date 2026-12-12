# 固定输入下的横窗紧性与低阶点数消去

取[严格降频 (5)–(6)](negative.md)与[点数消去 (1)–(4)](drop.md)的候选输入，仍在单枚实际切线上。简记 $D=(1+2ab)^{1/2}$、$\delta=\beta-1/2$。本页把 [点数条件](drop.md#结论)所需的输入图从一阶降到任意严格高于 $\delta$ 的阶。

## 紧性

给定 $0<d<C$，$h$ 为 Schwartz 函数，$\widehat h_+$ 支在 $[-C,-d]$。$T_f=\iint f(y)h(v)\phi(0,v,y)\,dy\,dv$。输入 $\psi$ 支在正紧 $b$ 带。若
$$
      0\le t<1-\beta,\qquad s>t+\delta,\qquad
                 \psi\in\operatorname{Dom}D^s ,
$$
则在任一固定有界区间 $I$，
$$
 \boxed{\quad
     f\longmapsto D^t T_f\psi:\quad L^2(I)\longrightarrow\mathcal H
                       \quad\text{是紧算子}.
 \quad}                                                             \tag{1}
$$
在给定 $b$ 带上 $D^s$ 与 $E^{s/2}$ 等价，输出 $D^t\le C E^{t/2}$，故有界性由[负窗估计 (5)–(6)](negative.md#横向只付二次范数)给出。先将输入投到通常有界能量带，所得算子在原算子范数逼近。再对这份固定能量输入限制输出的 $a$，高端尾由 (6) 中 $t+\delta<1/2$ 严格趋零。剩下的映射为对 $y$ 的二次可积向量值核积分，因为两端有界能带的磁点有统一上盖，横平移和纵向涂抹给强可测性。因此是 Hilbert–Schmidt 算子，证明 (1)。

## 低阶输入

有
$$
 \boxed{\quad
    s>\delta,\quad \psi\in\operatorname{Dom}D^s,\quad
    \mathbf1_{\{\#p\le n\}}\psi=\psi
       \quad\Longrightarrow\quad
          \mathbf1_{\{b>0,\ \#p\ge n\}}T_f\psi=0 .
 \quad}                                                             \tag{2}
$$
$t=0$ 即够。证明先取 $f$ 光滑紧支，按位置紧盒分成 $O(1/r)$ 枚长度 $r$ 的小格 $I_\nu$，$f_\nu=\mathbf1_{I_\nu}f$。由 (1)，
$$
                    \sup_\nu\|T_{f_\nu}\psi\|=o(\sqrt r).
                                                                    \tag{3}
$$
因为 $f_\nu/\sqrt r$ 一致有界并对任一固定测试一致弱趋零，后者由该测试平方积分的绝对连续性给出。

输入和正输出的 $b$ 带仍按[点数消去 (2)](drop.md#一枚固定磁点)严格分离，沿用该处的 $P=\prod H_{g_j}$ 及 $P_r$，但在每格以格心代 $y$，$\chi_r$ 在全格及邻域恒一，$\widetilde\chi_r$ 在其支撑恒一，记相应乘积为 $P_{r,\nu}$。则
$$
                P_{r,\nu} T_{f_\nu}\psi=0
                        \quad\text{于所取输出带}.
                                                                    \tag{4}
$$
确实在两带间以 $S(L_r)$ 及 $P_{r,\nu}$ 从输出移到输入，仍是[点数消去 (3)](drop.md#一枚固定磁点)。先对一阶图输入及支在相同平顶段的光滑 $f_\nu$ 计算移槽恒等式，此阶段不施加点数假设。各乘子固定 $r$ 后有界且保持一阶图，从而保持 $s$ 阶图，可先将 $s$ 降至 $(\delta,1)$。由 (1) 的有界性把恒等式传到所需输入及二次横窗。最后才用原 $\psi$ 的点数消去 $P_{r,\nu}S(L_r)\psi$。

于是对任一一阶图输出测试 $\xi$，由[点数消去 (4)](drop.md#两槽的窄窗价格)的普通范数部分及 (3)，
$$
       |\langle P\xi,T_f\psi\rangle|
         \le \sum_\nu\|(P-P_{r,\nu})\xi\|\,
                              \|T_{f_\nu}\psi\|
                     \le C r^{-1}\sqrt r\,o(\sqrt r)\to0.
$$
再用稠密性消去测试图、按可数窗表恢复点数和穷尽纵频，最后对 $f$ 二次逼近，证 (2)。

## 按真实磁幂计的临界域

在所取切线上置
$$
          m(h)=\sqrt{hK_X(h)},\qquad
          \|v\|_{\mathcal B}
              =\sum_{A=1,2,4,\ldots}m(1/A)
                            \|\mathbf1_{\{A\le D<2A\}}v\| .
$$
图域只在输入正紧 $b$ 带上使用。在此域，(1) 的 $t=0$ 和 (2) 仍成立。并有
$$
  \boxed{\quad
        \|v\|_{\mathcal B}\le C m(h)(\|v\|+h\|Dv\|),
                        \qquad 0<h<1.
  \quad}                                                            \tag{5}
$$

确实，[滑动磁幂](../midpoint/tube.md#双磁波各频带)给
$$
     c(k/h)^{\alpha-1/2}
            \le m(h)/m(k)\le C(k/h)^{\beta-1/2}
                           \qquad (0<h\le k\le1).
$$
在 $A\le1/h$ 与 $A>1/h$ 上分别按普通范数和 $A^{-1}\|Dv\|$ 求和即得 (5)。对单个 $D$ 带，[严格降频 (5)–(6)](negative.md#横向只付二次范数)给
$$
            \|T_f\mathbf1_{\{A\le D<2A\}}\|
                          \le C\, m(1/A)\|f\|_2 .
$$
具体在 $a_{\rm out}\lesssim A^2$ 部分，用该稿 (5) 的证明在 $1/A$ 换长度单位，保留 $\sqrt{K_X(1/A)}$，另有横窗的 $A^{-1/2}$。在 $a_{\rm out}\asymp B^2\gg A^2$ 时用 (6) 的证明，保留 $m(1/B)(A/B)^{1/2-2\lambda}$，取 $\lambda>0$ 使 $1/2-2\lambda>\beta-1/2$，再按滑动上幂求和。$b$ 的带端固定，只改变常数。于是 $T_f$ 在 $\mathcal B$ 上有界，截断输入按此域范数收敛，横窗紧性同样成立。

为核对 (4) 的传递，固定 $r$ 后每枚所用的乘子 $R$ 在普通空间和 $D$ 图上都有界。将输入先限在 $D\asymp A$，$R$ 的输出在 $D\asymp B$ 上的普通范数至多为 $C_R\min(1,A/B)$ 乘输入范数。对 $B$ 的加权和至多 $C_R' m(1/A)$，故保持 $\mathcal B$。这就容许用输入截断恢复移槽等式。没有在 $r\to0$ 时要求这些图常数有共同上界。
