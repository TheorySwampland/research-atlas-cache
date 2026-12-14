# 正熵强迫真实移动紫外分支

## 结果

采用前次[有限维性][dim]、[自治分块 (1)、(10)、第 5 节][flow]、[临界集的一阶几何 (1)][crit]和[对称装置第 1 节][sym]的候选输入。$K$ 为题定临界原格的全部实际磁切线，按参考窗 $p$ 的方差归一，$d$ 为有限维稿 (2)。$T=\sigma_{\log b}$ 放大观测长度，$q(TX)=\mathcal R(q(X))$。写 $Q=q(X)$，$A_Q=D\mathcal R(Q)$。在翻号偶、立方不变的实空间上取
$$
 C_X=A_Q(I-v_*\ell_Q),\qquad \ell_Q(v_*)=1 .
$$
这里在[热方向 (7)][heat]构造 $v_*$ 时可取两张互离的立方不变非负窗，例如同心内球与外环带中的径向窗，关于块心取样。也可将该构造的全部立方像先平均再作热泛函归一化，每一像在 (7) 都有正下界。由[热方向 (1)、(12)][heat]，$C$ 的非零乘子只来自热核中的导数，即从第一步起值域就在下一热核内，往后按 $A$ 原样传递。

令 $\pi$ 为任一 $T$ 遍历不变概率，$h=h_\pi(T)$，自然对数每步计。设
$$
 D_q=\overline{\dim}_{\rm B}\, q(K),\qquad
 p_r=\sum_{\lambda_i(C)>r}m_i,\qquad
 \Lambda=\max(0,\lambda_1(C)).
$$
盒维在条件比强范数中取。写 $c(Q)$ 为规范热乘数，由热方向 (12) 和遍历定理还有 $\lambda_1(C)\le\int\log c(q(X))\,d\pi(X)-\delta\log b$，其中 $\delta>0$。设 $L>1$ 为 $T$ 对 $d$ 的 Lipschitz 常数。以下是纸面候选推论。

**若 $h>0$，则对几乎每个 $X$，有不可数多个与它不同的真实切线，其整个短距端同它按幂次渐近。** 更精确地，取 $r>0$ 不在 $C$ 的 Lyapunov 谱上，$0<H<h-rD_q$。则 $p_r\ge1$，且对 $\pi$ 几乎每个 $X$ 存在紧集 $Y\subset\operatorname{supp}\pi$，可全取双向 Birkhoff 典型点，满足下列性质。

* 存在 $u>r$ 与 $M<\infty$ 使
$$
   \sup_{Z\in Y}\|q(T^{-n}Z)-q(T^{-n}X)\|\le M e^{-un}
                               \qquad(n\ge0).                     \tag{1}
$$
  $Y$ 不可数，任意两点相对也有这一致上界，常数至多加倍。
* 在某个有限过去时刻 $-j$，$q(T^{-j}Y)$ 同 $\mathbb R^{p_r}$ 的一个子集双 Lipschitz 等价，且 $Z\mapsto q(T^{-j}Z)$ 在 $Y$ 上单射。用上盒维，
$$
 \dim_{\rm B}^{\rm up}(Y,d)\ge H/\log L,\qquad
   H/\Lambda\le \dim_{\rm B}^{\rm up} q(T^{-j}Y)\le p_r .        \tag{2}
$$
  因而 $h\le rD_q+p_r\Lambda$。可让 $r\downarrow0$，这时 (1) 中的 $u$ 仍可固定成任一小于最小正指数的正数，$M$ 无需一致。
* 写 $a_Z(t)=\|Z(e^t\cdot)(p)\|_2$。有 $\omega>0$ 和 $0<c_Z<\infty$，使在 $t\to-\infty$ 时一致于 $Z\in Y$，
$$
 d(\sigma_t Z,\sigma_t X)+
 \left|\log\frac{a_Z(t)}{a_X(t)}-\log c_Z\right|
                   =O(e^{\omega t}).                              \tag{3}
$$

此外，第 5 节证明每一对不同分支在 $q$ 中的逼近率极限属于去热的正 Lyapunov 谱，真实差的首项是一条精确线性解，见 (11)–(13)。

这里两条比较的真实轨道本身都可以一直不趋于任何固定场。若 $\pi$ 有正熵，典型轨道的负向极限集是整个支撑，故必然如此。第一个结论加强了仅有中性方向的必要条件。第二个结论把同一短距端上的自由度限制在去掉温度、去掉非立方扇区后的**正**指数内。证明不假定有限维光滑流形或 $q$ 的可逆性。

## 1　去热的割线递推

由临界集的一阶几何，对 $Q'=q(X')$，$v=Q'-Q$，
$$
  q(TX')-q(TX)= C_Xv+O(\|v\|^{1+\nu}),\qquad 0<\nu\le1 .        \tag{4}
$$
同一公式若以 $Q_1,Q_2$ 作差，在第三点 $Q$ 处线性化，则误差至多
$$
  C\max_i\|Q_i-Q\|^\nu\cdot\|Q_1-Q_2\| .
$$
这是先在 $Q_1$ 应用 (4)，再用 $\ell$ 的对偶 Hölder 界和解析性。以下所有余项均只作用在真实割线上。

$D_q<\infty$。事实上 $\mathcal R$ 在紧集 $q(K)$ 上满射，导数连续且紧。单位球在全体导数下的像之并全有界，取固定的 $1/8$ 网。每个以集合内点为心的充分小 $s$ 球在集合内部分的像可用固定数目的 $s/4$ 球覆盖，再把球心搬回集合。反复二分即得。相同理由给 $\mathcal R$ 在 $q(K)$ 上的统一 Lipschitz 常数 $L_q\ge1$。

采用自治稿第 5 节的半可逆乘法遍历定理，应用于 $C$。选择常数
$$
 0\le \max(0,\sup_{\lambda_i<r}\lambda_i)<a_0<a<r
        <u<d_1<d_2<\inf_{\lambda_i>r}\lambda_i ,
$$
空侧取相应无穷界。分裂成 $S$ 与 $U$ 两部，$\dim U=p_r$。沿几乎每条双向轨道有可测范数 $|\cdot|_X$，为两部分范数之最大，且
$$
 \|v\|\le |v|_X\le B(X)\|v\|,\qquad
 |C_Xv_s|_{TX}\le e^{a_0}|v_s|_X,\qquad
 |C_Xv_u|_{TX}\ge e^{d_2}|v_u|_X .                                 \tag{5}
$$
$B$ 可取 $\log B(T^i X)=o(|i|)$。具体在慢部用正向 $k$ 步乘积乘 $e^{-a_0 k}$ 的向量范数上确界，快部用逆向 $k$ 步乘 $e^{d_2 k}$，最后共同乘二。温和性照自治稿 (12) 的证明，将乘积先乘 $e^{-r k}$ 即可。还可令
$$
 |C_X v|_{TX}\le e^{\Lambda+\epsilon}|v|_X                           \tag{6}
$$
用于独立的正向估计，必要时另取一套范数，只用全空间的正向上确界。

取充分小 $\kappa>0$。当一步余项在下一适配范数中不超过 $\kappa |v|_X$ 时，若 $|v_u|_X\ge |v_s|_X$，下一步仍在此锥内，且最大范数至少乘 $e^{d_1}$。若出发和到达都在锥外，则至多乘 $e^a$。这是 (5) 逐分量三角不等式。由 (4)，只要 $\|v\|\le\rho(X)$ 即够，其中 $0<\rho\le1$ 可取常数乘 $B(TX)^{-1/\nu}$ 再截断。可令 $\rho(T^i X)\ge\rho(X)e^{-\epsilon |i|}$，把原半径换成 $\inf_i e^{\epsilon |i|}\rho(T^iX)$ 即可。以下 $\epsilon$ 可任意小。

## 2　只花有限熵就能在整段上使用小锥

选有限分割 $\beta$，只看 $q$，使 $h_\pi(T,\beta)>H+rD_q$。这是自治稿 (10) 后的自然扩张结论。可取 $q(K)$ 中边界零测的有限分割拉回，因为此种分割以条件熵距离稠密。选 $c>r$ 仍使
$$
                       h_\pi(T,\beta)-cD_q>H.                     \tag{7}
$$

构造细化 $\beta$ 的可数分割 $\alpha$，$H_\pi(\alpha)<\infty$。取正测度集 $E$ 使 $\rho\ge\rho_0>0$ 于 $E$，记自 $E$ 首次回到 $E$ 的时间为 $k$。在 $E$ 上记录 $k$ 和 $q$ 的精度
$$
           \rho_0 e^{-(1+\epsilon+\log L_q)k}
$$
的网格编号，网格直径不超过所写精度。在 $E$ 外只记录不在 $E$，最后并入 $\beta$。网格对数个数 $O(1+k)$。因 $\int_E k\,d\pi=1$（由首次回归塔逐层求和），$k$ 的分布也有有限熵，与几何分布比较即可。所以 $\alpha$ 的熵有限。自两份相同 $\alpha$ 名字首次同时落在 $E$ 开始，至名字的末尾，任一时刻两份 $q$ 的距离均不超过第一份的 $\rho$。每个回归块从该块首项用 $L_q$ 推进即得，末块可以不完整。这避免了假定 $\log B$ 可积。

## 3　保留未来的信息，逼出同一短距端

在时间零再记一次 $q$ 的直径 $e^{-cN}$ 网格 $\gamma_N$，花费至多 $(cD_q+o(1))N$ 熵。对 $0\le j<N$，按
$$
        \gamma_N\vee \alpha_0^{j-1},\qquad
        \alpha_i^k=\bigvee_{l=i}^k T^{-l}\alpha
$$
对 $\pi$ 条件化，把每个条件概率用 $T^j$ 推到当前。按原原子概率抽取一份这样的条件律 $\eta$，再对 $j$ 均匀混合，得 $\mathcal P(K)$ 上的概率 $\nu_N$。各自重心就是 $\pi$。沿子列弱收敛到 $\nu_*$，重心仍为 $\pi$。

**支撑。** 在原起点条件原子内独立抽两点，记沿轨道的条件比差为 $v_i$。第一点无条件服从 $\pi$，其到 $E$ 首次命中时间 $l$ 几乎必有限，与 $N$ 无关。对 $j>l$，
$$
      |v_l|_{T^lX_0}\le B(T^l X_0)L_q^l e^{-cN}.
$$
从 $l$ 至 $j-1$ 可用第 1 节的锥估计。任何尚未进入快锥的时刻，范数至多为上式乘 $e^{aN}$。进锥之后，从 $j-1$ 反推，时刻 $j-n$ 的范数至多为
$$
             e^{-d_1(n-1)} B(T^{j-1}X_0)\operatorname{diam}q(K)
                       \qquad (1\le n\le j-l).
$$
后一随机系数不必有统一常数。在构造 $\alpha$ 前就把 $\rho$ 再缩到不超过 $1/B(X)$，再作温和化。于是 $|v_{j-1}|_{T^{j-1}X_0}\le1$，上式随机系数直接换成一。对每个固定 $n\ge1$，$j-l\ge n$ 的概率趋一，慢锥项趋零。靠连续性取极限，得到对 $\nu_*$ 几乎每个 $\eta$，
$$
 \|q(T^{-n}Z)-q(T^{-n}Z')\|\le e^{-d_1(n-1)}
                \quad(n\ge1,\ Z,Z'\in\operatorname{supp}\eta).     \tag{8}
$$
严格说，双样本律为 $\int \eta\otimes\eta\,d\nu_N$，弱极限仍为同式。先对每个 $n$ 取任意正松量，再用可数交和支撑闭性。(8) 对 $n=0$ 只须再付 $L_q$。

**信息。** 对每个固定 $m$，链式法则给
$$
 \begin{aligned}
 \int H_\eta(\alpha_0^{m-1})\,d\nu_N
 &=N^{-1}\sum_{j=0}^{N-1} H_\pi(\alpha_j^{j+m-1}\mid
                                   \gamma_N\vee\alpha_0^{j-1})\\
 &\ge \frac mN\big[H_\pi(\alpha_0^{N-1})-H_\pi(\gamma_N)\big]
                                -\frac{m^2}N H_\pi(\alpha).
 \end{aligned}
$$
每一内部时间项恰被计 $m$ 次，舍弃右端之外的项，补足左端即得。由重心和条件熵凹性，左边换成 $\beta$ 至多损失 $H_\pi(\alpha_0^{m-1})-H_\pi(\beta_0^{m-1})$。$\beta$ 的有限名字边界对 $\pi$ 零测，因而对 $\nu_*$ 几乎处处的 $\eta$ 也零测，有限熵函数可传弱极限。先送 $N$ 再送 $m$ 得
$$
 \liminf_m m^{-1}\int H_\eta(\beta_0^{m-1})\,d\nu_*
                  \ge h_\pi(T,\beta)-cD_q>H .                     \tag{9}
$$
(8) 与 (9) 的同时成立是关键。只有 (8) 时，所有条件律仍可能都是单点。

## 4　维数和实际正指数

令 $H<H'<h_\pi(T,\beta)-cD_q$。缩小 $\epsilon$ 使 $H'/(\Lambda+3\epsilon)>H/\Lambda$（$\Lambda>0$ 时）。在 $\beta$ 每个字母的 $q$ 区域内取紧核，非空紧核两两有正距，总共弃去小于 $\delta$ 的 $\pi$ 质量。取 $G\subset K$ 紧，$\pi(G)>1-\delta$，全是支撑中的双向典型点，且下列成立。

1. 对一切充分大的 $m$，从 $G$ 出发的每个 $m$ 步名字在各字母紧核外的总次数至多 $2\delta m$。
2. 对 (6) 的范数上界有 $B(T^i Z)\le B_0 e^{\epsilon' i}$，$Z\in G$，$i\ge0$，取 $0<\epsilon'<\nu\epsilon/2$。

这是遍历定理、温和性、逐项截断和内正则性。记 $\eta_G$ 为限制到 $G$ 后的归一化，质量为零时相关加权项作零。按是否落在 $G$ 拆分熵，(9) 的积分换成
$$
             \int \eta(G) H_{\eta_G}(\beta_0^{m-1})\,d\nu_*
$$
至多损失 $\log 2+\delta m\log |\beta|$。故对 $\delta$ 充分小，有正 $\nu_*$ 测度的一族 $\eta$，满足 $\eta(G)>0$ 且
$$
 \limsup_m m^{-1}H_{\eta_G}(\beta_0^{m-1})
               >H'+ H_2(4\delta)+4\delta\log|\beta|,              \tag{10}
$$
这里 $H_2$ 为两项熵。用有界函数的反 Fatou 不等式即可。取 $Y_0=\operatorname{supp}\eta_G$。它是不可数的，因为纯原子概率在有限字母下即使不平稳也有零熵率上极限，截去任意小尾质量后剩下有限多点即可。

在 $Y_0$ 中，每对 $m$ 步 $q$ 轨道若各时刻距离都小于紧核间距，名字的 Hamming 距离至多 $4\delta m$。以任一名字为心的这种名字球包含至多
$$
        \exp\{m(H_2(4\delta)+4\delta\log |\beta|)+o(m)\}
$$
个名字，按改动位置求和即得。由 (10)，沿无穷多个 $m$ 可在 $Y_0$ 中取至少 $e^{mH'}$ 个点，任意两点的 $q$ 轨道在前 $m$ 步总有一次距离达到同一正常数。由 $q$ 的一致连续性，这也是 $d$ 轨道的一致分离。用 $L$ 倒推，得 $Y_0$ 的第一项维数下界。

同样的分离点在**初始** $q$ 空间中两两距离至少 $e^{-(\Lambda+3\epsilon)m}$，当 $m$ 充分大。否则，取第一点作基点，在 (6) 的范数中由 (4) 逐步前推，第 $i$ 步的距离至多
$$
        B_0\exp\{-(\Lambda+3\epsilon)m+(\Lambda+2\epsilon)i\}
                    \quad(0\le i\le m).
$$
归纳时非线性余项除以当前适配距离至多为常数乘 $e^{\epsilon' m-\nu\epsilon m}$，可吸收。这与某一步的一致分离矛盾。故 $q(Y_0)$ 的上盒维至少为 $H'/(\Lambda+3\epsilon)$。若 $\Lambda=0$ 可先取 $\epsilon$ 极小，已与 $D_q<\infty$ 矛盾。

现在对上述 $\eta$ 抽取一枚 $X\sim\eta$ 满足 (5) 的双向温和性。这对几乎每份 $\eta$ 的几乎每点成立，因重心是 $\pi$。对任意 $Z_1,Z_2\in\operatorname{supp}\eta$，以 $T^{-n}X$ 为基点线性化。由 (8) 和 (4) 的三点版本，误差在适配范数中的相对值至多
$$
                    C B(T^{-n+1}X)e^{-\nu d_1 n}.
$$
所以从某个 $n_0(X)$ 起统一适用锥估计。每一时刻 $-j\le-n_0$ 的非零割线都在快锥中。否则按锥的正不变性，从无限过去直到该时刻都在慢部占优的区域，从 $-n$ 前推到 $-j$ 的上界为
$$
            C e^{a(n-j)} B(T^{-n}X)e^{-d_1 n}\longrightarrow 0 .
$$
于是 $P^u_{T^{-j}X}$ 在 $q(T^{-j}Y_0)$ 上有 Lipschitz 逆，像在 $p_r$ 维空间。且若两个 $q$ 值在这一时刻相同，则前一时刻必相同，否则快锥中有严格扩张。逐步倒推再用自治稿 (10) 得 $Z_1=Z_2$。$q(Y_0)$ 是 $q(T^{-j}Y_0)$ 的 Lipschitz 像，故维数下界保留，特别 $p_r>0$。

最后说明“几乎每个”的量词。取满足 (8)、(10) 且 $\eta(G)>0$ 的上述一族，对其中的 $\eta$ 抽取典型 $X$。这些 $X$ 包含一个正 $\pi$ 测度集。例如在联合律 $d\nu_*(\eta)\,d\eta(X)$ 中，以上条件连同 $X\in\operatorname{supp}\eta$ 都可测，在该事件中取一正测度紧集再投影。按遍历性其所有整数平移覆盖满测度集。在 $T^kX$ 用 $Y=T^kY_0$，(1) 改常数即可，$d$ 维数由定倍率双 Lipschitz 保持，所需 $-j$ 可任取足够早的相应时刻。(2) 得证。对 $H$ 取可数逼近，$r$ 可在谱隙内用有理数从上逼近，所有结论也可在同一满测度集上取用。

## 5　每对真实分支都有精确首项

还可以在 (1) 中逐对给出**真正的线性解**。取上节满足双向乘法遍历定理的 $X$，在所有有理无谱阈值处及有限个正指数块上同时取温和性。令 $Z_1\ne Z_2\in Y\cup\{X\}$，
$$
        v_i=q(T^i Z_1)-q(T^i Z_2),\qquad X_i=T^iX .
$$
则
$$
 \boxed{\quad
    \lambda=\lim_{n\to\infty}-n^{-1}\log\|v_{-n}\|
                        \in\{\lambda_i(C):\lambda_i(C)\ge u\}.
                 \quad}                                            \tag{11}
$$
所以整族真实割线共用一个有限的速率表。这里 $u$ 可按第 1 节选取。若 $P_\lambda$ 为该指数块的投影，则
$$
 \boxed{\quad
 w_X(Z_1,Z_2)=\lim_{n\to\infty}
        C_{X_{-n}}^{(n)} P_\lambda(X_{-n})v_{-n}
                 \ \in E_\lambda(X)\setminus\{0\}.
                 \quad}                                            \tag{12}
$$
取 $w_0=w_X(Z_1,Z_2)$，由 $w_{i+1}=C_{X_i}w_i$ 在该块上双向延拓，有某个 $\xi>0$ 使
$$
                    v_{-n}=w_{-n}+O(e^{-(\lambda+\xi)n}).          \tag{13}
$$
由于 $E_\lambda$ 落在热核内，此处的线性解也逐步服从原 $A$。这把去热导数中的正指数同真实磁切线对的首项直接相认。不是说所有线性正指数都得到实现。

**率的二分。** 充分大的 $n$ 时 $v_{-n}\ne0$，否则任意远过去的相同条件比前推读回给 $Z_1=Z_2$。$L_q$ 同时给衰减率有限上界。固定任一正有理无谱阈值 $s$，把第 1 节的 $r$ 换为 $s$，得到 $a<s<d_1$ 的相应锥。由 (1) 和三点余项，充分远的过去均满足锥估计，哪怕 $s$ 大于 (1) 的速率。若任意远过去都有进锥时刻，则正向不变性给充分远的过去处处在快锥，由右向左推，衰减率下极限至少 $d_1$。否则充分远过去全在慢部占优的区域，固定一个右端点，从左向右推得到
$$
               0<|v_{-m}|_{X_{-m}}
                       \le e^{a(n-m)} B(X_{-n})\|v_{-n}\|.
$$
上极限至多 $a$。若上下极限不同可取夹在中间的有理无谱阈值，矛盾。若共同值不在谱上，同一论证可把两侧常数 $a,d_1$ 分别取在它的严格两侧，矛盾。得 (11)。

**首项。** 固定 $0<\rho<\nu u/2$。由 (11)、(1) 与三点余项，记
$$
 e_i=v_{i+1}-C_{X_i}v_i,\qquad
                     \|e_{-n}\|=O(e^{-(\lambda+\rho)n}).
$$
在 $E_\lambda$ 上的正向和逆向估计分别为
$B_\epsilon(X_i)e^{(\lambda+\epsilon)k}$ 和
$B_\epsilon(X_i)e^{(-\lambda+\epsilon)k}$，由出发时刻 $i$ 计 $k$ 步，含出发投影，$B_\epsilon$ 温和。可照 (5) 对单个指数块应用。取 $\epsilon$ 任意充分小。(12) 右边相邻两项之差正是把 $e_{-n}$ 投影后从 $-n+1$ 推回零时刻（按指标顺序取差），范数至多 $C e^{-(\rho-2\epsilon)n}$。故极限存在。再把尾差在该块中从零反推 $n$ 步，得
$$
         \|P_\lambda(X_{-n})v_{-n}-w_{-n}\|
                      \le C e^{-(\lambda+\rho-3\epsilon)n}.
$$

其余部分也严格更小。选 $0<\tau<\rho/4$ 使慢侧其余指数小于 $\lambda-2\tau$、快侧大于 $\lambda+2\tau$。令 $\epsilon<\tau/4$。慢侧从过去 $-N$ 推到 $-n$，初值项至多
$$
    B_\epsilon(X_{-N}) e^{(\lambda-\tau)(N-n)}
                                      e^{-\lambda N+o(N)}\to0 .
$$
各误差项的和由
$$
  C\sum_{k>n} e^{(\lambda-\tau)(k-n)}e^{-(\lambda+\rho-\epsilon)k}
$$
控制。快侧从零反推，初值与误差的和至多
$$
 C e^{-(\lambda+\tau)n}
 + C\sum_{1\le k\le n} e^{-(\lambda+\tau)(n-k)}
                                    e^{-(\lambda+\rho-\epsilon)k}.
$$
两者均为 $O(e^{-(\lambda+\tau)n})$，得 (13)。若 $w_0=0$，则与 (11) 矛盾。

同一 $\lambda$ 下 (12) 还有加法性质。把速率严格大于 $\lambda$ 的对赋值零，相同点亦赋零。在任一两两速率至少 $\lambda$ 的子族中，任取三点有
$$
           w_X(Z_1,Z_2)+w_X(Z_2,Z_3)=w_X(Z_1,Z_3),
$$
因为极限前就是同一个线性算子作用于差。故在这样的子族内，以“严格更快逼近”作等价关系，商集可直接注入移动的 $E_\lambda(X)$。这比单独知道有几个正指数多给出了实际首项的相容关系。

## 6　回到磁单位和单源

自治稿 (10) 给某些 $w,\zeta>0$，
$$
 \|q(Z)-q(X)\|_\infty\le b^{-wm}
             \quad\Longrightarrow\quad d(T^m Z,T^m X)\le Cb^{-\zeta m}.
$$
在 (1) 中从 $-(n+m)$ 层读回 $-n$ 层，$m=\lfloor\theta n\rfloor$，取 $0<\theta<u/(w\log b)$。这给 $d$ 的指数估计。定长紧区间内伸缩一致 Lipschitz，故得到 (3) 的第一项。对 $|s|\le\log b$，$\log a_Z(s)$ 关于 $Z$ 一致 Lipschitz，且
$$
         \log a_Z(t+s)-\log a_Z(t)=\log a_{\sigma_tZ}(s).
$$
对两份轨道作差向负无穷求和，尾和几何收敛，得到 (3) 的第二项。

若另用[单磁源稿][src]与[有限次观测 (2)][dyn]的条件，换成该稿的高斯参考窗，(3) 仍成立。固定该稿一张合规磁窗，记一次剂量压力为 $A$。$Y$ 中任意两点的 $A(\sigma_t Z)$ 向负无穷按同一幂次趋近，但每两点都能在预定任意短时间窗内用同一张有限时刻表分开。事实上两枚不同点不能在同一伸缩轨道上。若 $Z'=\sigma_s Z$，由负向回归可择 $T^{-n_i}Z\to Z$，(3) 给 $\sigma_s Z=Z$。这里典型点负向轨道稠密于支撑，取各个开集内非负连续函数的遍历平均即可。同理 $X$ 与每个不同的 $Z$ 也来自不同轨道。

**界限。** 上述幂次渐近只涉及统一磁窗距离。它不能直接给出一张实际样本在开盒内的绝对连续性，也未达到[短距端分辨][phase]中使用的体积统计精度。正熵会要求同一移动紫外端容纳整族可区分的真实临界场，因此若能用原格局域性排除这种分支，所有伸缩不变概率就只有零熵。周期运动、零熵回归和仅有无穷回归测度的情形依然存在逻辑空间。C 未证。

[dim]: ../../20261213-single-source-dynamics/work/dimension.md
[flow]: ../../20261213-single-source-dynamics/work/flow.md
[crit]: ../../20261213-single-source-dynamics/work/critical.md
[sym]: ../../20261213-single-source-dynamics/work/shear.md
[heat]: ../../20261213-single-source-dynamics/work/thermal.md
[src]: ../../20261213-single-source-dynamics/work/source.md
[dyn]: ../../20261213-single-source-dynamics/work/dynamics.md
[phase]: ../../20261213-single-source-dynamics/work/phase.md
