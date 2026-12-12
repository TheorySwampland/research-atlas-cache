# 由另一轴的抛物线控制大转移的输出长度

沿用[分环远端 (1)](rim.md)、[磁点型 (1)–(5)](point.md)、02 [模尾 (1)–(2)](../../20261211-ising-c4-02-entropy/domain.md)、[跨楔图 (1)–(3)](../../20261211-ising-c4-02-entropy/review/domain.md)、[抛物线型 (6)](../../20261211-ising-c4-02-entropy/review/internal.md)、[逐纤维二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)和 07 [余弦有限传播 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)及其候选输入。固定一条实际切线。坐标为 $au+bv-ky$，$E=1+a+b$。本页在 $a$ 轴适配标架中作支撑分析，$a$ 是不动的外动量，
$$
      K^2=M^2+k^2=2ab,\qquad Y=i\partial_k,\qquad
      Q=Q^{(a)}=a(Y^2+\Lambda^2).
$$
$H_g^{(a)}=a\,p(g)$，其中 $p$ 为包含 $Y$ 的实际位置概率。$\Lambda$ 表示这一标架的内部长度。

## 结论

$C$ 为有界紧局域 Poincaré 光滑算子，或为固定有限个此类算子各自作推进 Gaussian 卷积后的有序积，允许卷积核作固定虚移。令 $R\ge2$，$A\ge1$ 为法向输出带上界的量级。取任意 $p_0>0$、$\eta>0$。存在 $\gamma_0>0$，使 $0<\gamma<\gamma_0$ 时有下列估计。取
$$
 \begin{gathered}
     R^{2\gamma}\ll A\le R^4,\qquad
     \xi=w_a(a)w_b(b)\, b^l C\Omega,\qquad l=0,1,\ldots,\\
     \operatorname{supp}w_a\subset[0,R^\gamma],\qquad
     \operatorname{supp}w_b\subset[R^{-\gamma},R^\gamma]\quad
                    \text{在正半轴上}.
 \end{gathered}
$$
$w_a$ 只需有界且模至多一。$w_b$ 光滑，各阶至多 $C_j R^{j\gamma}$，支撑带端允许固定倍变化。$l$ 为任一固定整数。记 $\phi_f=\int f(y)\phi(0,0,y)\,dy$，$f$ 实或复，支在固定横盒内。$\theta\in C_c^\infty(\mathbb R)$ 支在 $(-1/2,1/2)$，零附近为一。令
$$
          P_A=\mathbf1_{A\le a\le 2A},\qquad
          W_A=\theta(b R^\gamma)\,P_A\phi_f\,\xi .
$$
若带端改动，仍令 $\theta$ 的正支撑上端低于输入带的下端至少固定比例。则
$$
 \boxed{\begin{aligned}
    \|\mathbf1_{\Lambda>R^\eta/\sqrt A} W_A\|
            &\le C R^{-p_0}\|f\|_1,\\
    \| W_A\| &\le C R^\eta A^{-1/2} g_X(A^{-1/2})\|f\|_2 .
  \end{aligned}}                                                      \tag{1}
$$
固定次数 $l$ 只影响常数，$\gamma_0$ 无需依赖 $l$。所需 $w_b$ 的有限个导数常数可按线性支付。第一式中必须先作光滑低 $b$ 截断，才取长度投影，不假定 $b$ 与 $\Lambda$ 对易。

## 任意次抛物线矩

写 $U_t=e^{it B}$ 为本轴的楔推进，以 $U_t Q U_t^*=e^t Q$ 定正向。对局域光滑 $D$，$v=D\Omega$，有
$$
       v\in\bigcap_{m\ge0}\operatorname{Dom}Q^m,\qquad
         \|Q^m v\|\le C_m(1+L)^{N_m}\,\mathcal N_{N_m}(D).             \tag{2}
$$
$\mathcal N_j$ 为至 $j$ 阶的 Poincaré 共轭微分算子范数之和，$L\ge1$ 覆盖支撑所在的原点菱形半径。对有界局域元的有限乘积也适用。

按[跨楔二次域](../../20261211-ising-c4-02-entropy/review/domain.md#跨楔的二次域)取 $c=c_0/L$，$c_0$ 固定充分小，对截锥模生成元 $K_c$ 有
$$
            B-K_c=cQ\quad\text{于 }\operatorname{Dom}B
                                            \cap\operatorname{Dom}K_c .
$$
该共同域包含于 $\operatorname{Dom}Q$。反向也可用 $\operatorname{Dom}B\cap\operatorname{Dom}Q\subset\operatorname{Dom}K_c$，因实群的公式是 $e^{itK_c}$ 为已知 $Q$ 位移乘 $e^{it B}$，在两域的交上直接求强导数。按模尾稿和跨楔稿，$\|K_c^m B^j v\|$ 有 (2) 右侧形式的上盖，整数 $m,j$ 任意固定。具体 $B^j v$ 是局域算子共轭导数作用于真空，半径可稍大。把 $1-(1-e^{-sD_0})^k$ 用于该向量，$D_0$ 为普通能量，取 $s=L\,T^{-1/6}$，则模谱 $|K_c|>T$ 上的尾由 $C_k e^{-c'\sqrt T}$ 和 $C_k L^k T^{-k/6}$ 支付，另乘固定阶导数范数。取 $k$ 充分大即得各次矩。几何常数按 $L$ 的单位固定。

归纳同时对每个 $B^j v$ 证明 (2)。若已知 $Q^m B^j v$ 对所有 $j$ 有定义，则这些向量都在 $\operatorname{Dom}B$。确实由协变性，$U_t Q^m B^j v=e^{mt} Q^m U_t B^j v$，而 $U_t B^j v$ 在 $Q^m$ 图中可微。将 $U_t B^j v-B^j v$ 写成 $iU_s B^{j+1}v$ 的积分即可，后一向量在该图连续。因此 $B$ 作用给同型两项。对 $w=B^j v$ 展开
$$
        K_c^m w=(-c)^m Q^m w+
               \sum_{r<m} c^r Q^r P_{m,r}(B) w
$$
其中多项式只依赖整数指标。展开用到较低阶 $Q$ 和上述 $B$ 作用，均已合法。左侧在 $\operatorname{Dom}K_c$，每个 $r<m$ 项在 $\operatorname{Dom}B\cap\operatorname{Dom}Q$，故 $Q^m w\in\operatorname{Dom}K_c$。再用其在 $\operatorname{Dom}B$ 及共同域等式即得 $Q^{m+1}w$，上盖只多 $1/c$ 的固定次幂。这也给下一步所需的展开，起点 $m=0$。这证明 (2)。

对 Gaussian 积，先按所有实推进参数展开，$1+L$ 及有限阶导数的代价至多为参数绝对值的指数。乘 $b^l$ 即实平移微分，可对每个固定实参数先作，支撑不变。把 $w_b(b)$ 写成纵向平移积分，$1+L$ 及导数费用再多平移量的固定幂。上盖所需的幂只依赖 (2) 的 $m$，因先将 $b^l C\Omega$ 当作新局域光滑测试的真空波。最后用 $a$ 与 $Q$ 对易，得到
$$
                \|Q^m\xi\|\le C_{m,l} R^{c_m\gamma}.                 \tag{3}
$$
这里用 $w_b$ 的固定阶导数控制逆变换的加权一次范数，$c_m$ 与 $l$ 无关。

## 在磁点之前截断

设 $H=R^\eta$，$\vartheta$ 实光滑紧支，零附近为一，支在 $[-2,2]$。令 $\xi_H=\vartheta(Q/H)\xi$。由 (3)，
$$
     \|\xi_H-\xi\|\le C_{m,l}R^{-m\eta+c_m\gamma}.
$$
对 $\sqrt b$ 图，按[抛物线型 (6)](../../20261211-ising-c4-02-entropy/review/internal.md)换轴后使用，得到
$$
       \|\sqrt b\, e^{itQ/H}\xi\|
                  \le\|\sqrt b\,\xi\|+\sqrt2 |t|H^{-1}\|\sqrt Q\,\xi\| .
$$
对 $\vartheta$ 作 Fourier 积分，故 $\xi_H-\xi$ 在该图至多按 $R$ 的固定幂增长。两者的 $a$ 仍至多 $R^\gamma$。在此 $a$ 带内，由[磁点型 (3)](point.md)按 $b$ 频带求和，取 $\beta/2<s<1/2$，有
$$
   \|(1+b)^{-s}P_A\phi_f w\|
       \le C R^{m_0}\|f\|_1\|(1+b)^s w\|,\qquad
                       \mathbf1_{a\le R^\gamma}w=w .                \tag{4}
$$
$m_0$ 可在 $0<\gamma\le1,\ A\le R^4$ 统一取定。插值后先选 $m$ 再选小 $\gamma$，可将 $\xi$ 换为 $\xi_H$，在 (4) 左侧误差小于任意预定 $C R^{-p_0}\|f\|_1$。在长度支撑证明中使用 (4)，不要求 $\xi_H$ 保持严格降频的输入带。

## 先保位置再磨光

对固定 $y$，取任一实光滑有界函数 $h$，$h(y)=0,\ |h'|\le1$。令 $P_h=a p(h^2)$。点共轭给出 $e^{itP_h}$ 与 $\phi(0,0,y)$ 在型意义对易。$\xi_H$ 的 $P_h$ 谱支在 $[0,C H]$，因为
$$
       a p(h^2)\le a p((x-y)^2)\le 2Q+2ay^2 .
$$
$y$ 在固定盒，$\gamma<\eta$。取光滑紧支窗在该段为一，支在 $[-C'H,C'H]$。这个窗作用于 $P_h$ 后可经 Fourier 反演移到 $P_A\phi(0,0,y)\xi_H$，在 (4) 的负图中给出相同向量。所用图有界性先在固定有界 $a$ 带按剖面位移保 $\sqrt b$ 图，再插值，增长对群参数至多多项式。

在 $a\in[A,2A]$，令 $\Theta$ 为一枚偶 Schwartz 函数，Fourier 原像支在 $[-1,1]$，$\zeta>0$。由[余弦传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)，
$$
      \Theta(\zeta K)P_A\phi(0,0,y)\xi_H
             \quad\text{支在}\quad
           \sqrt{p(h^2)}\le\sqrt{C'H/A}+\zeta .
$$
确实先以普通向量在负图逼近磁点输出，再作用上一段的光滑窗，得普通向量的支撑条件。对 $\sqrt{p(h^2)+e}-\sqrt e$ 用速度一，送 $e\downarrow0$，再以 $\Theta(\zeta K)$ 从负图到普通空间的有界性取极限。这里在固定 $A$ 带 $b$ 图与 $K$ 图等价。令 $h$ 逐点趋向 $x-y$，用 Fatou，得到
$$
       \Lambda\le\sqrt{p((x-y)^2)}
                       \le \sqrt{C'H/A}+\zeta .                     \tag{5}
$$
同法适用依 $a$ 的余弦窗，只要每个 $a$ 的传播宽度至多 $\zeta$，并在所需的图中有共同上盖。这是因为 $a$ 同全部位置乘子及 $K$ 对易，普通向量时可逐纤维应用。

在 $A$ 带上 $\theta(bR^\gamma)=\theta(R^\gamma K^2/(2a))$。它在 $K/\sqrt{A R^{-\gamma}}$ 上为统一偶光滑紧支族。把这一变量的 Fourier 原像截到使传播宽度至多 $\zeta=R^\eta/(2\sqrt A)$。截断半径是 $R^{\eta-\gamma/2}/2$，故余项在 (4) 的负图到普通空间范数为任意逆幂。式 (5) 现能逐 $y$ 积分，因 $C'H= C' R^\eta$，输出在 $\Lambda\le R^\eta/\sqrt A$。这证明 (1) 首行。

## 读出普通范数

回到**未截断**的输入 $\xi$，输出的 $b$ 至多为 $R^{-\gamma}/2$，故严格降低至少 $R^{-\gamma}/2$。可以在转移窗上乘一枚从 $-2R^\gamma$ 到 $-R^{-\gamma}/4$ 的光滑平顶窗，保持所需段。用[严格降频 (6)](../marginal/negative.md#横向只付二次范数)，高 $a$ 输出与低 $a$ 输入间有
$$
    \|W_A\|\le C_\lambda R^{m_\lambda\gamma}
              A^{-1/2+\lambda}g_X(A^{-1/2})\,\|f\|_2,\qquad\lambda>0 .
$$
这里保留真实磁倍率，换到 $(a/A,b,k/\sqrt A)$ 后，探测器的输入带上界、降频间隔倒数和时空窗有限阶半范数都至多为 $R^\gamma$ 的固定次幂。归纳只相加，远区交换子只需固定可积阶，故常数确为多项式。带内输入横频宽 $O(R^\gamma/\sqrt A)$ 的收益与所引稿一致。按 $A\le R^4$ 先取小 $\lambda$ 再减 $\gamma$，给 (1) 次行。此处没有把 $\Lambda$ 的投影插到 $b$ 限制以前。

**用途**　配到[远端稿 (1)](rim.md)中的尾波时，可把普通范数的估价保留在负转移磁窗一侧，在另一槽只估计尾波投到 $\Lambda\lesssim R^\eta/\sqrt A$ 的范数。该长度投影仍需额外上盖。
