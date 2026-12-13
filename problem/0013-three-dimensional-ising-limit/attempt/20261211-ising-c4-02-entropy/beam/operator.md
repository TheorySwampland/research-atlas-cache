# 细光线上的局域算子只留真空和一份磁场

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限体积自由态全部实际磁切线，采用[光线 (1)–(5)](line.md)、[零频 (1)–(4)](zero.md)、[阵列 (1)–(2)](charge.md)、[余项 (1)–(5)](residue.md)、[偶部 (1)](../vertex/twist.md)（42a580d0）的候选前提。用增广网，平移相位 $au+bv-ky$，$2ab=M^2+k^2$。本页在真正的双能带之间取**算子范数**，包含零纵转移和非真空两槽。不是只在两份真空腿上取局域极限。

## 公式

对单位菱形局域元 $A$，令 $A_{\rm o}$ 为翻号奇部，$\lambda_A=\lambda_{A_{\rm o}}$ 为光线稿的分布，$f_A$ 为其 Fourier 变换。记 $P(L,E)=\mathbf1_{\{a\le E/L^2,b\le E\}}$，$w_X(L)=\sqrt{K_X(L)}$，$K_X(1)=1$。有固定 $\delta>0$ 及 $m<\infty$，使对所有 $L,E\ge1$，
$$
 \boxed{\quad
       \|P(L,E)
             \{ A-\omega(A)I - f_A(\operatorname{ad}_b)\phi_X(0)\}
                                             P(L,E)\|
                \le C(1+E)^m L^{-\delta} w_X(L)\|A\|.
      \quad}                                                       \tag{1}
$$
$\phi_X(0)$ 是原点的磁点型。$f_A(\operatorname{ad}_b)\phi_X(0)$ 是沿 $u=y=0$ 的磁场以 $\lambda_A$ 测试，支撑只在原局域区的纵坐标闭段，能带上按有号转移读。其块范数至多 $C(1+E)^m w_X(L)\|A\|$。若 $A$ 是有界元族中任意变动的一枚，估计仍按其自身的 $f_A$ 使用，常数不变。

等价地，在单位 $U=\sigma_{\log L}X$ 中把坐标写作 $(u/L^2,v,y/L)$。记对应元为 $A'$，则对 $P_E=\mathbf1_{a'+b'\le E}$ 有
$$
 \boxed{\quad
    \left\|P_E\left\{
      \frac{A'-\omega(A)I}{\sqrt{K_X(L)}}
          -\int\phi_U(0,v,0)\lambda_A(dv)\right\}P_E\right\|
                        \lesssim (1+E)^m L^{-\delta}\|A\| .
      \quad}                                                        \tag{2}
$$
这是将原菱形压到长度为常量、横宽 $L^{-1}$、法向宽 $L^{-2}$ 的区域，保持原来的光向动量。$U$ 可随 $X,L$ 变化。真空数和分布从同一枚输入 $A$ 得来；分布的总系数是该元的欧氏代表的远磁荷。

## 零附近的迭代

只须做奇收缩 $A$。设 $\mathscr R=\mathscr R_X(A)$，按[余项 (1)](residue.md)。先假定有
$$
       \|P(L,E)\mathscr R P(L,E)\|
             \le C(1+E)^m L^\theta w_X(L),\qquad
                           -\epsilon_3\le\theta\le\beta .            \tag{3}
$$
起步取 $\theta=\beta$，因滑动下盖 $w_X(L)\gtrsim L^{-\beta}$。$\epsilon_3$ 为余项稿 (2) 的幂，先取小到 $\beta+\epsilon_3<1$。

分 $b$ 转移：取 $\tau$ 实偶光滑紧支、零附近恒一，$e=L^{-2\sigma}$，$0<\sigma<1/4$。在 $P(L,E)$ 上，补项 $1-\tau(\operatorname{ad}_b/e)$ 用余项稿 (2)，只付 $e^{-m'}$ 及 $1+E$ 的固定多项式。故固定充分小的 $\sigma$，补项为
$$
                      O((1+E)^{m''} L^{-\epsilon_3/2} w_X(L)).
                                                                    \tag{4}
$$
这里的 $m'$ 在用到完整估计 (3) 之前已经固定，以下迭代不改变 $\sigma$。

对剩余项取 $l=L^{1-\sigma}$，在 $(a',b',k')=(l^2a,b,lk)$ 的中间单位 $V=\sigma_{\log l}X$ 上给余项乘三个紧转移平台，各在 $[-C E,C E]$ 内为一。按[余项稿 (4)–(5)](residue.md)及当前的 (3)，取 $T=L^\xi$，$\xi>0$ 可任意小。可将所得元在固定新能带上换为半径 $O(T)$ 内的有界奇元 $\widetilde Y$，任意所需次幂误差（代价至多为 $1+E$ 的固定多项式），且
$$
           \|\widetilde Y\|\lesssim T l^\theta w_X(l),
              \qquad |f_{\widetilde Y,V}(0)|
                      \lesssim_j(1+E)^{m_j} L^{-j}.
$$
这里 $l^\theta w_X(l)$ 在 $l^{-1}$ 和 $l$ 的固定倍数之间，所用的谱截断误差可作任意高次。这一步用零频识别，若只用 $\|\widetilde Y\|$ 控制其远磁荷，将得不到下一行的严格幂。

按 $b'$ 分宽 $e$ 的格子。每个所需输入输出带在新单位均有 $a'\le E e$，故空间动量 $p'=(b'-a')/\sqrt2$ 的宽度至多 $C(1+E)e$。用[去远磁荷的窄带 (2)](charge.md)于每对格，恢复 $\tau(\operatorname{ad}_{b'}/e)$ 只用 Fourier 一次范数，各行列只有有界项。该稿的 $g_V(1/\sqrt e)$ 恰为 $w_X(L)/w_X(l)$，若带宽多了 $C(1+E)$，倍率和 $(1+E)e>1$ 的平凡上盖可付 $1+E$ 的固定多项式。因而零附近项至多
$$
        C_\xi(1+E)^{m_1}
                 L^{C_1\xi}\frac{w_X(L)}{w_X(l)}
                      L^{-\sigma\epsilon_2} l^\theta w_X(l)
          = C_\xi(1+E)^{m_1}
                  w_X(L)L^{(1-\sigma)\theta-\sigma\epsilon_2+C_1\xi}.
                                                                    \tag{5}
$$
$C_1$ 只需覆盖阵列稿对局域半径的多项式和一次谱截断高度，不随误差次数增大；首项误差先取 $j$ 足够大。$\epsilon_2>0$ 是该稿的幂。取 $C_1\xi\le\sigma\epsilon_2/4$。由 (4)–(5)，当 $\theta\ge0$ 时每步至少降低 $3\sigma\epsilon_2/4$ 或直接到达 $-\epsilon_3/2$。一旦到达 $0\le\theta<\sigma\epsilon_2/4$，再一步即有严格负幂；若先到达较小负幂，可降格用 $\theta=0$。故有限步证 (1) 的奇部。

偶部用[全带估计 (1)](../vertex/twist.md)，取 $\beta<s<3/4$，缩小 $\delta$ 即可。(2) 是单位换算。这里的严格增益是相对于**实际**磁二点的平方根，不要求极限指数或正则变化。

## 直接限制

(1) 在每条实际切线都消去高于首项的局域元影响，仍准许 $w_X(L)$ 与 $f_{A,X}$ 随切线改变。对不同尺度送到同一输出单位，需要同时跟踪被送入的局域元。仅用 (1) 还未构造从两个不同切线的内区资料出发的同一远磁荷，或证明任一条切线必伸缩固定。
