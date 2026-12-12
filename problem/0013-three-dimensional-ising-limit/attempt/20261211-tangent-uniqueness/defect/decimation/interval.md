# 面阵列与体阵列的对数次幂改进

沿用[分层网格](net.md)的正规阵列、[先平均标签](marginal.md)的和表与远根。固定 $p=2$ 或 $3$，取 $S\subset Q_R(o)$，$N=|S|\ge2$，在 $p=2$ 时位于同一坐标面，互距至少 $c_0 R/N^{1/p}$。写
$$
             T=N q_R,\qquad \xi=p-2b>0,\qquad
                      L_N=\log(2+N).
$$
上游候选输入另见[容量扩集](shield.md)、[单向热浴](flow.md)与[缓冲区判据](buffer.md)。结论仍有关小量限制，未取得固定正强度的全部上集比较。

## 结论

存在 $\epsilon,c>0$ 和 $k_0<\infty$，使
$$
 \boxed{\quad
     T L_N^{\,2b/p} [\log(2+L_N)]^{\,2\xi/p}\le\epsilon,\qquad
        k\ge k_0
   \quad\Longrightarrow\quad
            \alpha(F)\ge c k^{-b}\beta(F)
                 \quad(F\ \text{任意递增}).
 \quad}                                                             \tag{1}
$$
特别，任取 $\gamma>2b/p$，只需 $T L_N^\gamma$ 为充分小常数。因为 $b<3/4$，体阵列可取 $\gamma=1/2$，面阵列可取 $\gamma=3/4$，均严格好于[先平均标签 (1)](marginal.md)在同一阵列上的 $\gamma=1$。

$\alpha,\beta$ 既可是无穷远磁荷，也可取[有限远根 (2)](hidden.md)。故还有[同号双根随机序](../root.md#单根条件)，根距盒心至少为充分大固定倍数的 $R$。实际证明在有限远根进行，常数一致，最后对每个固定 $S$ 送远即可。

## 只把一部分给值留给典型事件

把 $Z_i=\sigma_i+\tau_{ki}$ 的条件荷差拉回两层全符号表 $x=(s,t)$，写
$$
       J(x)=E[L_X-c_*k^{-b}L_Y\mid Z=Z(x)] .
$$
其中 $L_X,L_Y,c_*$ 同[先平均标签 (2)](marginal.md)。若 $k\ge k_0$，$T$ 充分小，$J$ 翻号奇，由[扩集 (10)](shield.md)具有统一 $d$-Lipschitz 上盖。这里 $d(x,x')=C(A(x,x'))$ 取两层任一站符号变化的位置。

若 $T L_N$ 已为充分小常数，由 $B\le C T$ 及[先平均标签 (1)](marginal.md)完成。以下设 $T L_N\ge c_4>0$。取足够大固定 $H$，令
$$
             r_*= R (H T L_N)^{-1/\xi}\le R .
$$
半径允许实数。记 $M=C(S)\le C/g_R$，$L=K_1\sqrt N\log(2+M/\sqrt N)$ 取自[缓冲区判据](buffer.md)。由 (1) 前件，
$$
 \begin{aligned}
      g_{r_*} L
        &\le C K_1\sqrt T(H T L_N)^{b/\xi}
                                   \log(2+T^{-1/2})\\
        &\le C_{H,K_1}\epsilon^{p/(2\xi)},\qquad
                       N q_{r_*}\le C_{H,K_1}\epsilon^{p/\xi}.
 \end{aligned}                                                      \tag{2}
$$
这里用 $T\ge c_4/L_N$，$1/2+b/\xi=p/(2\xi)$。半径低于一时左侧的 $g,q$ 取半径一的值，同一滑动上盖仍成立；此时 $N q_1$ 与 (2) 矛盾，故取 $\epsilon$ 足够小后 $r_*\ge1$。

固定第一层的远根 $y$。在给出 $\sigma_V$ 后写 $\Gamma_V(i,j)$ 表条件协方差。对 $i\in S$ 取
$$
        V_i=S\setminus Q_{r_*}(i),\qquad
   R_i(s)=\Gamma_{V_i}(i,y)/G(i,y),\qquad
   R'_i(s)=\Gamma_{S\setminus\{i\}}(i,y)/G(i,y).
$$
以下坏事件计算先在真实粗层自旋 $s$ 上做。取 $\mathcal B_0$ 为某个 $R_i<5/8$。另取 $\mathcal B_1$ 为下列任一失败。

* 某个 $|R_i-R'_i|>1/32$。
* 有 $i\ne j\in S$，$|i-j|_\infty\le r_*/D_0$，使 $\Gamma_{S\setminus\{i,j\}}(i,j)<G(i,j)/2$，其中 $D_0$ 为足够大固定数。

则可取 $H$ 使
$$
          \Pr(\mathcal B_1)\le C N^{-10},\qquad
          \Pr(\mathcal B_0)\le C e^{-c/T}+C N^{-10}.              \tag{3}
$$
事实上，固定 $i$ 后先给出 $V_i$，再给出 $Q_{r_*}(i)$ 内除端点外的全部站。每次报告的归一协方差漂移与中心增量的上盖平方之和，按[分层网格 (4)](net.md)的证明，总计至多
$$
                 C T(r_*/R)^\xi=C/(H L_N).
$$
对近二站，开始时由[分层网格 (3)](net.md)归一协方差至少为 $7/8$，其它报告点到较近端的距离至多为 $2r_*$。故 Azuma 与并界给第一项。对全部远根响应，网格证明在所有末端 $R'_i$ 上同时给 $7/8-1/16-1/8=11/16$ 的下盖，失败概率至多 $C e^{-c/T}$。于是对 $\mathcal B_0$ 也有 (3)。这里的远根是预先选定的一枚，不取关于所有远根的并。

## 一批有号改动下的前段稳定性

对任意 $s,s'$，令 $A=\{l:s_l\ne s'_l\}$，则
$$
                     \max_i|R_i(s)-R_i(s')|
                            \le C g_{r_*} C(A).                   \tag{4}
$$
先考虑单向改动，再经坐标最小值作两次。把给定图样表示成删去 $V_i$ 后的相邻点实场。由 09 端[三阶的积分式 (3)](../../../20261211-ising-c4-09/third.md)，两份条件协方差之差至多
$$
             2\sqrt{G(i,y)}\sqrt{|\delta m_i|\,|\delta m_y|}.
$$
具体先对删图无场二点减条件二点的平方根使用所引式，再乘两个平方根之和并用完整原格上盖。共同实场差及正负夹逼给
$$
           |\delta m_i|\le C q_{r_*} C(A),\qquad
           |\delta m_y|\le C G(i,y) C(A).
$$
前者只改 $V_i$ 内的站，用[逐站硬翻的分环上盖](profile.md#细层上盖)，每环容量至多为 $C(A)$，从半径 $r_*/2$ 求和。后者用[有限远根上盖](hidden.md#全部单站响应同时良好)。代入即得 (4)。这些界先可在有限宿主证明后自由耗尽。

## 构造缓冲区

以 $p_0$ 表[隐号条件率](hidden.md#给定和表后耦合隐藏符号)的固定正下盖。取原双层表上的集合
$$
 \begin{aligned}
   \mathcal E&=\{x:\Pr(\mathcal B_1\mid Z=Z(x))>N^{-2}\},\\
   \mathcal G&=\{x:\Pr(\mathcal B_0\mid Z=Z(x))\le p_0/8\}
                                               \setminus\mathcal E .
 \end{aligned}
$$
两集均翻号对称，由 (3)，$\mu(\mathcal E)\le C N^{-8}$，$\mu(\mathcal G)\ge3/4$。在本分支 $T L_N\ge c_4$，可以预设 $N$ 任意充分大，因为对任何有界 $N$，(1) 前件在 $\epsilon$ 充分小时已经给 $T L_N<c_4$。从而 $\mu(\mathcal E)\le c_2/M$。

设 $x\notin\mathcal E$ 且有 $w\in\mathcal G$ 使 $d(x,w)\le K_2 L$，$K_2$ 同[缓冲区判据](buffer.md)。给定这两表各自的和表，用[扩集 (9)](shield.md)耦合两份完整图样。第一层实际改动集的**期望容量**至多 $C d(x,w)$。由 (4)，在耦合中
$$
      E\max_i|R_i(s_x)-R_i(s_w)|\le C K_2 g_{r_*} L .
$$
先固定缓冲区判据中所需常数，再由 (2) 选 $\epsilon$ 使该上盖足够小。于是以至少 $1-p_0/2$ 的条件概率，粗层所有 $R'_i(s_x)$ 均至少 $1/2$。确实，$w$ 端支付 $p_0/8$，前段改变量超过 $1/16$ 的概率由 Markov 支付，$x$ 端再付 $N^{-2}$，并用 $5/8-1/16-1/32>1/2$。这足够给[先平均标签 (2)](marginal.md)的远根良好事件。

对 $x'\ge x$，令 $A=\{i:Z_i(x')>Z_i(x)\}$，恰为 $A(x,x')$。在同一公式的二站项里，$2r\le r_*/D_0$ 时，整个环的条件坏率至多为 $N^{-2}$。故这些近环至多支付
$$
                 C k^{b-2a} N^{-2} B\, |A|
                       \le C N^{-1} C(A).
$$
余环坏率可全部估成一。每份 $C(A_{jr})\le C(A)$，故代价至多为
$$
                 C k^{b-2a} N q_{r_*} C(A).
$$
由 (2) 足够小。因此 $J(x')-J(x)\ge c_1 d(x,x')$，其中 $c_1>0$ 可先固定为[先平均标签 (2)](marginal.md)主项系数的一半，不依赖缓冲区常数。这样无常数选择的循环依赖。

应用[缓冲区 (2)](buffer.md)，再将上集取成和表上集的原像。每个上集得到按较小一侧概率计的严格余量，层集积分即得 (1)。本页在 $r_*$ 以上使用容量振幅，在其以下仍用了并界。因而 $T$ 为小固定正数的情形尚未包括在内。
