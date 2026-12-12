# 变化起点和可能发散的历史

用[局域元远尾](local.md)、[双楔初值](initial.md)、[全内部质量](rest.md)、10 [更换起点 (2)–(3)][moving]、[入口 (2)–(8)][inlet]和[径向比较 (4)][green]及各自候选上游。与 10 讨论后把起点与历史同时改动。本页不预先假设存在满足任何共同上盖的检测列。

## 相对初值

采用双楔初值稿的几何，允许 $X_j\to X$，$Y_j=(X_j)_{[r_j]}$，$r_j\to\infty$，$R_j=r_j^2$。略去 $j$，写
$$
    J_Y(p)=K_Y(1/\sqrt p)/\sqrt p,\quad
    D_Y(p)=J_Y(p)m_Y(p),\quad
    h_X(t)=\sqrt{K_X(1/t)/t}.
$$
$m_Y$ 为无穷远源密度。取 $N_j\ge1$，$1/N_j\to n$，取 $0\le\kappa\le1/4$。只要
$$
        \sup_{3/R\le x\le1} x^\kappa D_Y(Rx)
                                    \le C_0 N_j^2 ,                 \tag{1}
$$
便对 $H_\epsilon(sP_Y Z_s/(GN_j))$ 有弱预紧性，取任一弱极限，其形为
$$
         Z'(b,k)=e^{-b-k^2/(2b)} b^{1/2} e^{-b\Lambda^2/2} C .
$$
初值 $C$ 属于 $X$ 的内部负长度图，并有
$$
 \boxed{\begin{aligned}
     \cos(tM) C &= C\qquad(t\in\mathbb R),\\
     \langle IF,C\rangle
          &=\frac{n}{2\sqrt{2\pi}}\,\overline{F(0)}
                            &&(F\text{ 为偶 Schwartz 窗}),\\
     h_X(1/L)^2\|\mathbf1_{\Lambda\le L} C\|^2
          &\le \frac{e}{2\pi}
                         \liminf_j \frac{D_{Y_j}(R_j/L^2)}{N_j^2}
             \le C' L^{2\kappa} &&(L\ge1).
 \end{aligned}}                                                      \tag{2}
$$
下极限取于已得此弱极限的子列。如果 $N_j\to\infty$，标定磁配对消失，弱极限可以为零。相对归一自身没有提供下界。

### 入口中的更改

由精确换元
$J_Y(Rx)=J_Y(R)h_{X_j}(\sqrt x)^2$、$J_Y(R)=1/(rG^2)$，用 (1)、滑动磁上幂及 $m_Y$ 非增，有
$$
     J_Y(R)m_Y(Rx)/N_j^2\le C\max(1,x^{-\tau}),\qquad
     \tau=\beta-1/2+\kappa<1/2,\quad Rx\ge3 .
$$
10 入口 (2) 以后的上盖只用此式及低段的 $N_j\ge1$。具体地，(3) 两个向量同除 $N_j$，能量积分在零端仍由 $x^{-1/2-\tau}$ 支配，右边低频源项与推进余项只减小。(4)–(5) 的极限方程齐次，最后一项仍为 $2Z'$。在该稿 (6) 用 $W_*/N_j$，初段磁读数的首项乘 $1/N_j$，其余项同样用 (7) 的相对界，积分仍有 $1/4-\tau/2>0$。故 (8) 给本页第二行。10 径向比较 (4) 两边按平方归一，取 $q=1/L^2$，用 $e^{-q\Lambda^2}\ge e^{-1}$ 于 $\Lambda\le L$ 及 $h_{X_j}(1/L)\to h_X(1/L)$，给末行。特别 $\|\mathbf1_{\Lambda\le L} C\|\le C(1+L)^\tau$。

### 变化切线上的双楔槽

取 10 更换起点稿的固定共同词表，包括紧含在右楔的小菱形中的有界自伴词、小 Poincaré 卷积和固定平移。取所有所需阶导数后也可用，因为导数落在光滑核上。每份固定词表有共同的局域半径、算子范数和各阶导数上盖。对[局域元 (1)](local.md)在每条 $X_j$ 内先送窗宽趋零，得到的远尾上盖一致。无需令平方标定极限对 $j$ 一致。故局域元 (4) 的两份常数也一致。

[双楔初值 (3)](initial.md#测试图)所用的推进二次型上盖对共同词及其固定阶导数由 10 更换起点稿的共同尾给出。确实如不一致，可抽 $h_j\to\infty$，对 $\epsilon'=1/h_j$ 用该稿的固定截断和二次尾，得到有界性。$h$ 在紧段时直接由局域元远尾和总量控制。把 $\phi$ 换成 $\phi_j$，把 $I_r(h)$ 除以 $N_j$，双楔初值 (5)–(9) 原证无其他需变动的常数。对固定 $\rho>0$、离零光动量截断，$H_\rho\phi_j$ 强收敛，乘 $sP_Y=b-\epsilon^2 a$ 的有界截断函数后仍强收敛。先在这里取极限，再在 $X$ 中撤光动量截断和取 $k=0$ 的迹。故双楔初值 (2) 对共同词的极限成立。该族允许固定右楔内的单向平移，且 Gaussian 磨光后在所需图稠密，由 10 更换起点稿图核一节。于是[全重数 (1)](rest.md)适用，得 (2) 首行。这个论证并不需要变化切线的内部向量之间有给定的逐点同构。

## 有界与无界的两种选点

(1) 在 $N_j=1$ 时的直接充分条件是以 $x^\kappa$ 作权的历史积分有界，取 $x/2$ 至 $x$ 的固定倍带，用 $m_Y$ 单调和 $J_Y$ 的固定倍比较即可，靠近 $3/R$ 的小段用 $m_Y$ 共同上盖。若权换成 $(1+|\log x|)^{-2}$，则任意正 $\kappa$ 都可用，且 (2) 末行的平方上盖可换为 $C(1+\log L)^2$。若 $D_Y(R)$ 为 $3\le p\le R$ 间的一次新高，则 (1) 可取 $N_j^2=\max(1,D_Y(R))$、$\kappa=0$。

更一般地，若某 $0\le\sigma\le\beta-1/2$ 有纪录
$$
    D_{Y_j}(R_j)\to\infty,\qquad
    D_{Y_j}(p)\le C_1(p/R_j)^\sigma D_{Y_j}(R_j)
                                      \quad(3\le p\le R_j),
$$
则用上述新高归一，得一份与所有 $IF$ 正交的初值，且
$$
             \|\mathbf1_{\Lambda\le L} C\|
                     \le C L^{-\sigma}/h_X(1/L)\quad(L\ge1).       \tag{3}
$$
若右边沿无穷列有界，$C$ 就在普通二次空间，由 (2) 与 07 [无零质量][zero]可知 $C=0$。这种纪录只要同一切线上 $p^{-\sigma}D_Y(p)$ 向上无界便可取，允许变化 $Y$ 时也只需其上确界无界。由此看到，纵使有径向新高，也仍需另外控制经过推进后的弱极限丢失。

[moving]: ../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[inlet]: ../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[zero]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
