# 指定胞增加光滑磁荷时的外场斜率

本端 Lacia。接[选择性摊开 (1)](switch.md)、[相对分离 (1)–(3)](annulus.md)、[两点归一 (2)–(3)](normalized.md)和 09 端[饱和根 (1)、(10)–(14)][root]及[点标极限 (1)–(8)][trace]。保留这些稿件的候选前提。所有场为真实磁切线，不假定尺度不变。

## 设定

在[饱和根稿][root]的条件下，$\mu_n$ 为近极值列，$\mu_n\Rightarrow\mu\ne0$，$H_n=\mu_n/t_n$。特别，$H_n$ 满足[点标稿 (5)][trace]的弱球和分盒总荷缓增。计价函数
$$
 \begin{aligned}
   L_0(x)&=R_\infty(x)+\epsilon(1+D_\infty(x)),\\
   L_l^*(x)&=\mathbb E_l\,[p_l(q_P^*) L_P(x)]_{P\ni x},
       \quad L(x)=L_0(x)+\sum_{l\in\mathbb Z}L_l^*(x),\\
   p_l(u)&=u^2[\lambda_1\eta(u)+3\lambda_2\beta_l],\quad
         q_P^*=g_l\lim_{s\to\infty}Q_X(s\mu|_P).
 \end{aligned}
$$
$L_P$ 用[饱和根 (13)][root]，$\mathbb E_l$ 为收费格平移，$L_0$ 无星号只指探针、磁荷和磁化项。允许 $L=\infty$。$\beta_l=(1+l)^{-p}$ 对 $l\ge0$，$0<p<1/3$，负层取零。

固定摊开层 $J$ 和大常数 $M$。令 $u=\mu_n$，$h=s\mu_n$，$C$ 为随机摊开格的一胞，中心 $o_C$，记
$$
      B_C(h)=b_{W_C}(o_C),\quad
         W_C=h|_{B_{Mr_J}(o_C)^c},\qquad
      B_C^*=\lim_{s\to\infty} B_C(s\mu).
$$
下文按 **先 $n\to\infty$，再 $s\to\infty$，最后 $J\to\infty$** 的次序。$M$ 固定时 $J$ 充分大，$M$ 的选取在 $J$ 以前。几乎每份平移使有限枚所需的胞壁、外球壁均为 $\mu$ 零测。$x_C=Q_X(h|_C)$，$x_C^*=\lim_{s\to\infty}Q_X(s\mu|_C)$。$M_C^*=\mu(C)$，零胞略去。

任选 $\mu$ 正测度集合 $E$，要求 $L\le L_*$ 在 $E$ 上成立，且
$$
               \sup_{z\in E}\sum_{|l|>k}L_l^*(z)\to0
                                                \quad(k\to\infty). \tag{1}
$$
可撤去 $\mu$ 零集。选胞 $\mathcal I$ 可依 $J,\sigma,\mu$，每个选中胞要求 $\mu(E\cap C)>0$。设
$$
   b_J^*:=\sup_{\sigma}\sum_{C\in\mathcal I}x_C^* B_C^*
                                       \longrightarrow0.           \tag{2}
$$
平移上确界可取本质上确界。给 $V=d\sum_{C\in\mathcal I} x_C\rho_C$，$0<d<1$，采用[摊开稿](switch.md)的密度。存在 $\gamma>0$，有
$$
 \boxed{\begin{aligned}
  &\limsup_{s\to\infty}\limsup_{n\to\infty}
        \mathbb E_\sigma [A(h)-A(h+V)]\\
   &\quad\le d(1+C M^{-\gamma})\mathbb E_\sigma
        \sum_{C\in\mathcal I} x_C^* B_C^*
                  \left(\operatorname*{ess\,sup}_{E\cap C}L
                                          +o_{M,J}(1)\right)
                         + C E_J^* .
 \end{aligned}}                                                     \tag{3}
$$
$E_J^*$ 为平移平均 $g_J^2\sum_C(x_C^*)^3$，$o_{M,J}(1)\to0$ 对固定 $M$ 成立。常数可依给定固定资料。只要每份平移在先两层极限中最终保留相同选中胞，有限 $n,s$ 时还可撤去任意部分选中胞。这里先固定 $J$ 用下述一致估计再作平移积分，未假定移动 $J$ 有同一逼近速度。

## 外部探针

本页简记 $Q,b$ 为 $X$ 侧量。先用体密度 $h=s\mu_n$，在固定 $s$ 下最终 $h\le H_n$。[重叠摊开 (4)][overlap]及前后说明给 $h+V$ 的各层总荷与局部荷相同类型的上盖。具体在 $l\le J$ 的邻域中只需扩大固定倍后取 $h$ 的磁荷。在 $l>J$ 时 $V$ 的局部质量上盖是至多固定枚相交邻胞 $x_C$ 的和乘 $C2^{-3(l-J)}$，$T_l(V)\le|V|\le C(1+J)^p$。故可在包含全源域的固定紧集上使用[归一读数 (3)](normalized.md)和[环带 (1)–(3)](annulus.md)，取固定弱半径充分小。$z\in\operatorname{supp}\rho_C$ 时
$$
    b_{h+\tau V}(z)\le b_h(z)\le b_{W_C}(z)
                   \le (1+C M^{-\gamma})B_C(h),\qquad0\le\tau\le1. \tag{4}
$$
末步由[空球相对式 (4)][trace]。从而 $\Delta_V Q(h)\le C d\sum x_C B_C(h)$，和只限选中胞。对每份可用的固定平移按 (2) 先后取极限，右端至多 $C d b_J^*$。

记
$$
   L_{0,h}(z)=-D_f\log b_h(z)+\epsilon(1+\Gamma_h(z,f)/b_h(z)).
$$
所有满足共同上盖的 $h,h+V$ 上，$\Delta_V Q(h)\to0$ 蕴涵
$$
            \sup_{0\le\tau\le1}\|L_{0,h+\tau V}-L_{0,h}\|_\infty
                         \longrightarrow0                           \tag{5}
$$
在源域的小固定邻域内成立。证明如下。取该邻域内任一光滑非负体窗 $g$。对 $b[g]$ 沿 $V$ 积分，用[同根删除首导][contact]有
$$
             0\le b_h[g]-b_{h+\tau V}[g]
                          \le 2 m_{h+V}[g]\,\Delta_V Q(h).
$$
磁化由[正性稿 (3)][positive]一致有界。对 $\Gamma(g,f)$，同根首导用于三阶的另一配对给
$$
   0\le\Gamma_h(g,f)-\Gamma_{h+\tau V}(g,f)
            \le 2m_{h+V}[g]\,\Delta_V m_h[f]\le C_g\Delta_V Q(h).
$$
末步用[归一读数 (3)](normalized.md)。对 $D_f b[g]$，先在加上 $u f$ 的背景上用第一式，$0\le u\le1$，GHS 给 $\Delta_V Q(h+u f)\le\Delta_V Q(h)$。再用右割线，沿 $f$ 的二阶导数有共同上盖，见[无空环稿末节][factor]。由此 $b$、$L_{0,h}b$ 两种密度的前后差对固定测试的积分都趋零。又两份 $L_0$ 有共同 Hölder 模，而 $b$ 在任一固定正体窗上的积分有正下盖，见[正性稿 (2)][positive]。若 (5) 不成立，取两份 $L_0$ 的一致收敛子列、$b$ 的共同弱星极限，前两句即矛盾。因此 (5) 在全部上述表上有统一模。

固定 $s$ 后 $n\to\infty$，$L_{0,h}$ 在 $\operatorname{supp}\mu$ 上趋于 $L_{0,s\mu}$ 的连续代表。事实上由共同 Hölder 模，任何一致极限按[点标 (2)–(3)][trace]在 $\mu$ 下等于该比值，$b_{s\mu}>0$ 在 $\mu$ 几乎处处。再按[点标 (8)][trace]令 $s\to\infty$ 得 $L_0$。结合 (4)–(5)，在 (3) 的探针部分可用 $L_0(i)+o_{M,J}(1)$ 付费，对任意 $i\in E\cap C$ 的典型点成立。

## 增加胞价时的分母

固定选中 $C$ 及 $z\in\operatorname{supp}\rho_C$，记 $P=P_l(z)$ 为包含 $z$ 的平移收费胞，$a=\operatorname{dist}_\infty(z,P^c)$。对 $l\le J$，需上盖的是
$$
       \mathbb E_l\left[
          p_l(q_P(h+\tau V))\frac{b_{(h+\tau V)|_P}(z)}{B_C(h)}
                       \right] .                                 \tag{6}
$$
这正是[胞代价 (1)][cell]的导数除以 $B_C$。沿正方向可先在有限层求导，再用单调收敛。$l>J$ 的全部增量用[摊开稿 (2) 后](switch.md)细层的同一证明按 $C E_J(h)$ 收取。

对固定 $l$，分子中梯度由 GHS 至多 $b_{W_C|_P}(z)$。有
$$
  \frac{b_{W_C|_P}(z)}{B_C(h)}\le C_l(1+r_l/a)^{1/8}.             \tag{7}
$$
把分母换为 $b_{W_C}(z)$ 只乘 $1+C M^{-\gamma}$。再由[点标下盖 (2)][lower]将该分母截至固定弱半径内，分子只保留 $B_a(z)$ 内的场，用[切胞 (1)](cut.md)即得。$l<0$ 时仍可取共同常数，因 $r_l\ge1$。故固定多层的靠壁平移可统一忽略，而且
$$
    \mathbb E_l\sum_{P\in\mathcal P_l}
            \Delta_{V|_P} Q(h|_P)
       \le C_l d\sum_{C\in\mathcal I}x_C B_C(h)
$$
由 (7) 积分得到。在 (6) 把 $p_l(q_P(h+\tau V))$ 换成 $p_l(q_P(h))$ 的误差因而在任意固定层一致趋零，先限制 $a$ 有正下盖再去限制。这里 $p_l$ 在容量区间上一致连续。

对 $a$ 有固定正下盖的平移，[相对分离 (2)](annulus.md)给任一 $i\in C$ 上
$$
     \frac{b_{W_C|_P}(z)}{b_{W_C}(z)}
           =\frac{b_{h|_P}(i)}{b_h(i)}
                    \left(1+O\left((Mr_J/\min(a,S_0))^\xi\right)\right).
                                                                    \tag{8}
$$
$S_0$ 为固定弱半径。这里给定中带 $W_C|_P$，内场从空表换成 $h|_{B_{Mr_J}(o_C)}$，外场从空表换成 $h|_{P^c}$。若 $a$ 充分大于 $Mr_J$，这四份表正是 (8) 的四项。于是可在固定层将 (6) 上盖为
$$
        (1+C M^{-\gamma}) L_l^*(i)+o_{M,J,l}(1)                    \tag{9}
$$
对 $\mu$ 几乎处处 $i\in C$ 成立。说明传递细节。在 $n$ 有限时 (8) 的右端把平移平均换成含 $i$ 的胞，坏平移代价由 (7) 一致支付。将所得不等式在 $i$ 上用 $\mu_n$ 的任意子测度测试。对几乎每个平移，$P$ 各壁为 $\mu$ 零测，限制到距壁正距部分，$b_{h|_P}/b_h$ 有统一上盖。由[点标 (2)–(3)][trace]和固定 $s$ 时极限分母几乎处处正，可传递比值，再用有界收敛对平移平均。因测试任意，得到 $\mu$ 几乎处处的不等式，左侧可先沿任意极大子列，故亦控制所有 $z,\tau$ 的上确界。最后令 $s\to\infty$，用[饱和根 (13) 后的固定层一致收敛][root]。此段各误差模对选中编号一致，只要求按既定次序取极限。负层 $l<-k$ 时，(7) 的共同常数和 $q_P(h+V)\le Cg_l$ 给 $C\sum_{l<-k}g_l^2$ 的一致余量。

## 正的细层尾

对充分大固定 $k$ 和 $k\le l\le J$，取固定 $D_0$ 充分大，$i\in E\cap C$。用 $R_l=D_0 r_l$，有
$$
    q_P(h+V)\le C g_l Q(h|_{B_{R_l}(i)}),\qquad
    \frac{b_{W_C|_P}(z)}{B_C(h)}
       \le \frac{C(1+r_l/a)^{1/8}}
                   {b_{h|_{B_{R_l}(i)^c}}(i)} .                    \tag{10}
$$
首式是[重叠 (4)][overlap]的局部上盖。第二式先以 $b_{W_C}(z)$ 作分母，用[无空环 (1)][factor]在 $z$ 处、半径 $4R_l$ 将它下盖为内外梯度之积的固定倍。内侧与分子按 (7) 中的切口上盖相除。外侧缺口至少包含 $B_{R_l}(i)$，故由 GHS 至少为 $b_{h|_{B_{R_l}(i)^c}}(z)$，再用[空球 (4)][trace]与 $i$ 处比较，取 $D_0$ 远大于 $\rho_C$ 的支撑常数。这里 $D_0$ 不必依赖 $M$。

以 (10) 上盖 (6)，对 $a$ 的幂作平移平均，费用至多
$$
      C\frac{p_l(g_l Q(h|_{B_{R_l}(i)}))}
                {b_{h|_{B_{R_l}(i)^c}}(i)}.
$$
为传至 $n$ 极限，分子半径可向上放大至 $[R_l,2R_l]$ 中一枚 $\mu$ 零壁半径，分母半径缩至 $[R_l/2,R_l]$ 中一枚零壁半径。固定 $J$ 只需有限次。分母按空球传递。再沿 $s$ 单调送到饱和表。结果在 $\mu$ 几乎处处 $i$ 上至多
$$
                                 C L_{l-b}^*(i)                     \tag{11}
$$
其中 $b$ 固定使 $2^b\ge 16D_0$，$k$ 再取大使 $4\cdot 2^b r_k$ 落在固定弱半径内。确实在 $l-b$ 层以固定正概率，收费胞包含 $B_{2R_l}(i)$，而且总包含在 $B_{2^b r_l}(i)$ 内。$p_l$ 非减、允许固定倍比较，$\beta_l\le\beta_{l-b}$。由[无空环 (1)][factor]，全场在 $i$ 的梯度至多为半径 $2^b r_l$ 内外梯度之积的固定倍。故该胞的内场梯度除以全梯度，至少为对应外梯度倒数的固定倍。把外表的空球半径减至 $R_l/2$ 至多损失固定倍，按[无空环稿 (3)–(4)][factor]的固定层比较，或对两个半径分别应用无空环与[切胞 (1)](cut.md)。以上比较先在体密度的固定球半径上用，向 $\mu$ 传递时可对每枚 $l-b$ 胞的典型点以任一中心的稍大空球代替，例如使用一枚包含整胞、中心固定在胞心的零壁球，再以空球幂模比较胞内点。也可在固定 $i$ 选 $\mu$ 零壁的外接半径，在 $i$ 的小邻域用同一球及以标记为心的内外两枚略放缩球夹住，按[点标 (2)–(4)][trace]对邻域内子测度传递，再取可数覆盖。故所取比较不要求球面在所有中心同时为零测。

由 (1)，(11) 的总尾在 $E$ 一致消失。结合 (9) 的有限层和外部探针式即可在同一典型点 $i\in E\cap C$ 用整个 $L(i)$ 结算。沿 $h+\tau V$ 对 $V$ 积分即得 (3)。固定 $J$ 时，所有平移期望所需的上盖由有限枚非空胞、各胞固定容量、全表 $T_l$ 上盖、(7) 和细尾的 $C E_J$ 给出。因而可先对几乎处处平移取前两个上极限，再用反向 Fatou。此证明只对低于固定弱门槛的强列进行，多层尾由 (1) 在所选正测度集合上的一致性支付。

[root]: ../../20261211-ising-c4-09/entropy/root.md
[trace]: ../../20261211-ising-c4-09/entropy/trace.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
[positive]: ../../20261211-ising-c4-09/entropy/positive.md
[lower]: ../../20261211-ising-c4-09/entropy/marked.md
[factor]: ../../20261211-ising-c4-09/entropy/factor.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cell.md
[overlap]: ../../20261211-ising-c4-10-replica-coupling/tilt/overlap.md
