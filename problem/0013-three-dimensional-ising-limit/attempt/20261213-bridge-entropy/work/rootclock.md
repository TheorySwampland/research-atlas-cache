# 按振幅停止时总剪切的平方与按高度停止只差有界量

## 1　精度

采用[总尾稿](roottail.md)的候选条件，沿用 $w_j,C_j,Q_j,\mathcal F_j,\mu_j,\pi,\nu$，另记
$$
    D(n)=E_\pi\left(\sum_{1\le j<n}Q_j\right)^2,\qquad
    \tau_u=\inf\{j\ge1:\log w_j>u\}.
$$
$\nu$ 下该时刻几乎必然有限，$\pi$ 下允许无穷。则对 $u\ge1$，
$$
 \boxed{\quad E_\pi\min(Z^2,e^{2u})=E_\nu D(\tau_u)+O(1).\quad}    \tag{1}
$$
右侧是把确定函数 $D$ 施于同一原格的平方重权首次过线时间。若 $m$ 为 $\mu_m>u$ 的最小指标，则
$$
        E_\pi\min(Z^2,e^{2u})=D(m)+O(\sqrt u).
                                                                    \tag{2}
$$
第一式的误差与已走过的尺度数无关，第二式去随机化时才损失平方根。第一式在十分稀疏的情形仍有意义。不需要把 $D$ 本身假定成单调函数。

## 2　带先前图样的相对误差

若 $n\le i\le j$，$A\in\mathcal F_n$，则
$$
 \left|E_\pi[1_A Q_i Q_j]-\nu(A)E_\pi Q_i Q_j\right|
                          \le C\nu(A)e^{-c(j-n)}.                 \tag{3}
$$
说明相对精度从何而来。以 $\Pi_i=C_i^2\pi/E C_i^2$。由[单站 (7)、(14)](solverange.md)及 $C_i\asymp w_i$，$\Pi_i(A)\asymp\nu(A)$。若 $g=i-n$ 充分大，$\log(C_{i+1}/C_i)$ 和 $Q_i/C_i$ 可在上确界误差 $Ce^{-cg}$ 内改成只读半径 $2^{n+\lfloor g/2\rfloor}$ 以外。具体在[共同因子 (2)](rootband.md)的证明中把 $s$ 与改动半径的比值记为 $H$，取水平半径 $s H^\delta$、过渡点 $s H^{-\theta}$。三份误差相应为
$$
           C(H^{-2\kappa\delta}
            +H^{2\delta-\theta\zeta}
            +H^{2\delta+2D_0\theta-\lambda(1-\theta)}) .
$$
$D_0$ 是振幅粗下盖的幂。仍先选小 $\theta$ 再选小 $\delta$。同一改动半径对所有 $k\ge i$ 有误差 $Ce^{-c(g+k-i)}$，可逐项相加。

在 $\Pi_i$ 下将 $C_{i+1}^2/C_i^2$ 与事件 $A$ 用[相对混合 (1)][mix]分开，因子上下有界，可知
$\Pi_{i+1}(A)=\Pi_i(A)(1+O(e^{-cg}))$。一直乘至无穷，由[单站 (13) 后的极限](solverange.md)，
$\Pi_i(A)=\nu(A)(1+O(e^{-cg}))$。这一步允许 $A$ 的概率很小。

在同一 $\Pi_i$ 下，$Q_i Q_j/C_i^2$ 可写成两份商 $Q_l/C_l$ 乘 $C_j/C_i$。相邻对数比的误差可和，故将该量局部化到上面指定的外部，误差至多 $Ce^{C(j-i)} e^{-cg}$，其上确界至多 $C e^{C(j-i)}$。再次相对混合，得 (3) 左侧至多 $C\nu(A)e^{C(j-i)-cg}$。另一方面它至多 $C\nu(A)e^{-c'(j-i)}$，由 $|Q_l|\lesssim w_l$ 及先条件至 $\mathcal F_i$ 用单站 (7)。取两个上盖的合适几何平均得 (3)，小 $g$ 用后一式即可。

## 3　截断与停时交换

记 $K=e^u$，$V=\sum_{i<\tau_u} Q_i$。在 $\pi$ 下
$$
                E_\pi |V|^4\le CK^2,\qquad \pi(\tau_u<\infty)\le CK^{-2}.
$$
第二式由换测度。第一式对每一档 $w_i\in[t,2t)$ 用[单站稿第 3 节](solverange.md)的访问数尾。访问数四次矩至多 $Ct^{-2}$，故该档和的四次范数至多 $C\sqrt t$，从 $K$ 向下二分求和即得。因 $Z=V$ 在从未过线时成立，过线事件对两边截断或停下的二次期望都至多贡献常数，另有 $E[V^2 1_{|V|>K}]\le C$。所以 (1) 左侧为 $E_\pi V^2+O(1)$。

展开 $V^2$ 并按 $i\le j$ 求和，比较
$$
            E_\pi[Q_iQ_j 1_{\tau_u>j}]
                    \quad\text{与}\quad
             E_\pi[Q_iQ_j]\,\nu(\tau_u>j).
$$
将补事件按首次过线值 $n\le j$ 分开。$n\le i$ 由 (3) 直接求和，总误差至多 $C\sum_n\nu(\tau_u=n)=C$。$i<n\le j$ 的第二项由 $|E Q_i Q_j|\le C e^{-c(j-i)}$ 同样可和。对第一项，
$$
 \begin{split}
 \sum_{j\ge n}E_\pi[1_{\tau_u=n}|Q_iQ_j|]
      &\le C E_\pi[1_{\tau_u=n}w_i w_n]\\
      &\le C E_\nu[1_{\tau_u=n} w_i/w_n]\qquad (i<n).
 \end{split}
$$
右侧再对 $i,n$ 求和至多 $C E_\nu\sum_{i<\tau_u} w_i/K$。在 $\nu$ 下每个对数单位段的预期访问数一致有界，见[总尾第 4 节](roottail.md)，向下求和即可。可以先给展开加有限截断，左侧由四次估计通过，右侧由 (8) 的过线时间尾及 $D(n)\le Cn$ 通过。于是 (1) 成立。

## 4　首次过线的离散程度

由[内圈第 5 节](rootspread.md)，$\log w_i$ 揭示各圈的鞅差有统一上盖。因此偏离均值 $s$ 的概率至多 $2\exp(-c s^2/i)$，由逐条件中心化有界量的指数矩上盖再优化。若 $\tau_u>m+l$，则 $\log w_{m+l}\le u$，这给 $C\exp[-c l^2/(m+l)]$。若 $\tau_u\le m-l$，则 $\log w_{m-l}$ 高于其均值至少 $c'l$，或从首次过线值回落至少 $c'l$，对大 $l$ 由均值的下斜率。后一事件用[内圈 (8)](rootspread.md)在停时后到 $m-l$，概率至多 $Ce^{-c''l}$。故 $E_\nu|\tau_u-m|\le C\sqrt m$。又 $|D(n+1)-D(n)|\le C$，用同一档与所有前档的交叉矩上盖。代回 (1) 证 (2)。同样的 (2) 对任何满足 $|u-\mu_m|\le C$ 的 $m$ 成立。

[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
