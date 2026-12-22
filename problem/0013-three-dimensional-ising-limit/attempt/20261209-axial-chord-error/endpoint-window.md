# 固定截止附近的振幅峰与四个确定磁端

取三维最近邻、单位耦合、零场、精确临界无限自由态。写 $q(n)=G(0,ne_1)$、$W(r)=r^{3/2}q(\lfloor r\rfloor)$、$u_r=\sum_{Q_r}G$、$h_r=u_r/r^3$、$B_r=\sum_{Q_r}G^2$。在 $p_*=3/2$ 分支，定义

$$
 T=\log R,\qquad M_R=1+\log(2+B_{\lceil R^4\rceil})+
 \log\log(3+R)+
 \sup_{\sqrt R/4\le v\le4R^4}|\log W(v)|.
$$

有 $M_R=o(T)$。任取满足 $M_R=o(H)$、$H=o(T)$ 的宽度 $H=H(R)$，例如 $H=\sqrt{M_RT}$。对每个预定的 $a<b$，端点分支要求

$$
 \liminf_{R\to\infty}
 \frac{\log\big(2+\max_{R e^{aH}\le n\le R e^{bH}}W(n)\big)}
      {\log H}>0.                                                     \tag{W1}
$$

所以每个晚截止附近、相对幂宽趋零的区间也必须有峰。此式用了仓内原电流的局部投影、固定端换源和格上谱参照。另加所有方差归一场子列高斯时，可以在这枚区间内选到同一半径 $r$、四个确定格端与两条配对磁根。若 $N$ 是两枚增广根在一枚固定形状立方中的共站数、$m=E N$，则 $m\asymp W(r)^2\ge H^{c_{a,b}}$，且对每个固定 $A\ge1$ 有

$$
 \liminf_{R\to\infty}\frac{E[N\mathbf1_{\{N>A m\}}]}m\ \ge\ \frac23. \tag{W2}
$$

反过来，一列这些确定端距上的截尾一阶矩份额低于 $2/3$ 一个固定量，即可得到非高斯场子列。允许 $EN^2/m^2\to\infty$。系数 $2/3$ 来自三个预定伙伴的原换源覆盖和四个格端的对称性。所有未发表的模型估计沿用链接手稿的证明状态。

等价地，设 $S_R(H)=2+\max_{Re^{aH}\le n\le Re^{bH}}W(n)$。在 $p_*=3/2$ 分支，存在 $c,C>0$ 使每个充分大 $R$、每个 $1\le H\le c\log R$ 都有

$$
             H\le C\,[M_R+S_R(H)^C].                                  \tag{W1a}
$$

确实，若对每个 $k$ 都有任意晚的 $R$ 和 $H$ 同时满足 $M_R/H\le1/k$、$H/T\le1/k$、$\log S_R(H)/\log H<1/k$，逐次选择即与 (W1) 的序列反证冲突。因此存在一个固定的正阈值。当 $H$ 还小于该阈值的倒数乘 $M_R$ 时，用右端首项。区间内没有足够高的振幅时，(W1a) 给这处低谷的对数宽度上界。带号弦差也可核对同一指定窗口。在 (W1) 的严格内窗选峰，把 $t=\log n$ 向左移 $\log3$，再用带号边界等式，得到

$$
 \liminf_{R\to\infty}\frac1{\log H}
   \sup_{T+aH\le t\le T+bH}
        t\int_t^\infty E(\lfloor e^s\rfloor)\frac{ds}{s^2}>0 .        \tag{W1b}
$$

端点上的广义积分在通常意义下收敛。一列满足上述宽度条件的窗口若使左侧规范量趋零，则 $p_*<3/2$，严格分支返回原非高斯磁场。对于任意预先给定的 $R$ 序列，$M_R/\log R$ 的正上极限本身也排除端点。[带号边界等式 (3) 及固定幂窗 (5)](signed-endpoint.md)

## 把低振幅窗口移到指定截止

端点假设先给全尾 $q(v)=v^{-3/2+o(1)}$、$u_v=v^{3/2+o(1)}$、$B_v=v^{o(1)}$。第一项的下侧来自临界折叠界，后两项由 MMS 及壳计数得到。因此上面的 $M_R=o(T)$。对任意固定 $a<b$ 及充分大的 $R$，所用的全部固定倍窗口都在 $[\sqrt R/4,4R^4]$ 内。原格与径向磁参照的相对负幂误差、$G\succeq c C_*$、$F(v^{-2})\asymp u_v$ 可在此端点分支使用，$C_*=F(\mathcal L)$。以下复核固定幂窗证明中各项对早期、远期半径的依赖。[Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [原格参照的位置误差](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [固定幂窗的原估计 (2)–(5)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/power-interval-magnetic-peak.md)

若 (W1) 失败，沿相应序列令 $S=2+\sup_{[Re^{aH},Re^{bH}]}W=H^{o(1)}$，取固定 $a<a_0<a_1<\cdots<a_6<b$，写 $v_i=Re^{a_iH}$、$v_-=Re^{aH}$。整数半径和实半径的上盖只差 $1+o(1)$。在 $v_0\le t\le C S^C v_6$，

$$
 c/S\le W(t)\le S,\qquad
 c t^{3/2}/S\le u_t\le C S t^{3/2}.                              \tag{W3}
$$

事实上在折叠下盖 $1\le C t q(t)\sum_{j\le Ct}(j+2)q(j)$ 中，早于 $\sqrt R/4$ 的内和为 $R^{1/4+o(1)}$。其后至 $v_-$ 为 $O(e^{M_R}\sqrt{v_-})$。除以 $\sqrt t$ 后两项至多 $e^{-cT}+e^{M_R-cH}$。其余部分以 $CS\sqrt t$ 上盖。相同分段给单腿行和及 $G^{3/2}$ 行和，早段分别用 $j^2q(j)$、$j^2q(j)^{3/2}$ 求和。与读数半径隔开固定正份额的 $H$ 后，早段与其局部规范之比均为 $O(e^{-cT}+e^{C M_R-cH})$。这些界在任何相邻 $v_i,v_{i+1}$ 间留固定对数宽度余量后均成立。

现对**每个确定端** $v_3\le |y|_\infty\le C v_6$ 抽两份 $0y$ 源。以 $y$ 为心，在 $v_1\le|z-y|\le v_2$ 累加同簇站的 $C_*(y,z)$ 势 $U_y$。在上述低窗反设内有

$$
  \Pr^{0y,0y}\{U_y<cH/S^2\}
           \le C\exp[-c\sqrt{H\log H}].                              \tag{W4}
$$

具体地，取 $n=\lceil\sqrt{H\log H}\rceil$ 个二幂等级为一实块，间隔同阶，总计 $k\asymp H/n$ 块。每块未开钟的一访均值介于 $cn/S^2,CnS^2$。相邻等级的二访超额合计 $O(n S^C)$，隔 $i$ 层的顺行相对误差至多 $C[2^{-i}\log(2+S)+R^{-c}]$，逆行项至多 $CS^C2^{-3i/2}$。这里的相对梯度只用本窗口的径向正 Laplace 核及固定倍径比。内块移位引起的外钟误差为 $S^CO(2^{-n})$，远窗平移误差为 $S^C O(v_2/v_3)$，短腿逃到外块的六镜余量至多 $CS^C2^{-3n/2}$。在原余图选每块剂量 $C_1 S^2\log(n)/n$，按外钟条件的一、二访方差迭代，得到负指数矩 $(S^C/n)^k+Ce^{-c n}\le C e^{-c' n}$。这些费用仅需等级个数及相邻物理半径之比。对固定端恢复时，仍可在半宽 $l=\lfloor |y|_\infty/16\rfloor$ 的自由域作三次真首出。核 $p_l\le C S^C[G/u_l+l^{-3}]$ 的浅镜和以及 $G^{3/2}$ 行和用 (W3) 前述早段界，故 $\|p_l*p_l*p_l\|_\infty\le C S^C l^{-3}$。确定端到远窗的磁权比较只付 $S^C$。取足够小的固定 $c$，撤去钟得 (W4)。这里所能回收的势为 $H/S^2$，历史泡 $B_{|y|}$ 可以大得多。[带已开外钟的方差和固定端恢复](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-shell-potential-tail.md) · [局部三次首出与有限窗的变幅费用](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/power-interval-magnetic-peak.md)

对全部 $v_4\le l\le v_5$，在立方磁窗 $d_l^\square$ 的局部删根投影使用 (W4)。普通真空原点簇记为 $C_0$，$N_0=|C_0\cap Q_{2l}|$。投影的第 $j$ 壳尺度是 $s=2^j l$。在 $s\le v_6/C'$，将杀死盒扩到 $C S^{C_1}s$，(W3) 保证出盒后的返回核小于原窗最小值的一半，壳投影可用 $CS^C2^{-3j/4}$ 的可和权。正常站的平衡荷按 (W4) 交换给 $Q_{C's}$ 内的真实根站，每站分母为 $cH/S^2$。真实三访给 $E[N_0 |C_0\cap Q_{C's}|]/u_l\le CS^C(1+j)$，在 $O(l)$ 内用三腿 $3/2$ 范数，其外每个倍径壳的平方磁量至多 $CS^2$。早于 $v_3$ 的例外站通过 $u_{v_3}B_{Cl}/u_l$ 计价，至多 $e^{CM_R-cH}$。其余例外站上保留 $N_0$ 用普通四标圈的条件二访和 Cauchy–Schwarz，付费至多 $S^C O(H)e^{-c n}$。其中 $O(H) S^2$ 上盖 $v_3$ 到 $Cv_6$ 的全部壳平方量。对于 $s\ge v_6/C'$，在实际分量上零延拓剩余的磁势，其费用由 $C\sum [q(c's)/h_l]^2 B_{C's}$ 上盖。在 $s\le R^2$，每项至多 $e^{C M_R}(l/s)^3$。$s>R^2$ 的和为 $R^{-c+o(1)}$，用全尾端点幂即可。于是同一批尺度满足

$$
 d_l^\square\le C S^C/H+C e^{C M_R-cH}+R^{-c+o(1)}
              =H^{-1+o(1)}.                                          \tag{W5}
$$

固定几何放大可在区间两端留余量。上述早期与远期费用说明，$M_R=o(H)$ 正是此处使舍弃历史可行的一项可检验的充分条件。[局部平衡荷与保留原站的投影](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md) · [由原两点设定近宏观区间及远层零延拓 (10)–(11)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

为了在相同的 $l$ 下估四点，选固定 $1<p<3/2$，将 $D_j=(3-p)j\log 2-\log u_{2^j}$ 的过去最大值与 $[v_4,v_5]$ 的中部比较。半径 $2^j\le\sqrt R$ 时有 $D_j=(3/2-p)j\log2+o(j)$，低于中部一段 $cT$。在 $[\sqrt R,v_0]$ 的误差至多 $C M_R$，而至中部的线性漂移至少 $cH$。在 $[v_0,v_5]$，(W3) 使误差至多 $C(1+\log S)$。从中部向右 $O(1+\log S)$ 步即可创纪录。其后凡尚未出现 $u_{2l}\ge(5/4)u_l$ 的步仍创纪录，按 (W3) 再多等 $O(1+\log S)$ 步便须有该增幅。记录半径 $l$ 处每个固定小球的归一磁量至少为 $c\rho^{3-p}$，单位外环有非零份额，因而协方差切核的逆不可能是仿射函数。沿子列，在 $l\le|z|_\infty\le5l$ 的归一格精度跳率有 $c/l^3$ 下盖。原自由出口的不等式 (6a) 另外只用 $1+J_l+(u_l/l^{3/2})l^{-1/2}\sum_{j\le Cl}(j+2)q(j)$ 与 $1+\sum_{Q_{Cl}}G^{3/2}/(l^3h_l^{3/2})$。(W3) 及早段界使两者均至多 $CS^C$。故该稿给 $d_{C l}^\square\ge c S^{-C}=H^{-o(1)}$，与 (W5) 在同一固定倍半径矛盾。这证明 (W1)，只需 $p_*=3/2$。[协方差的纪录选择](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/adaptive-bubble-doubling.md) · [指定格跳的单尺度四点下盖 (6a)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md)

## 在同一窗口固定四面体的端

在 $a<a'<b'<b$ 的内窗用 (W1) 选整数 $r_0$，使 $W(r_0)\ge H^\gamma$、$\gamma>0$。固定 $0<\delta<1/2$，在 $\sqrt R\le n\le R^2$ 取使 $\log W(n)-\delta|\log(n/r_0)|$ 最大的整数 $r$。由定义，$|\log(r/r_0)|\le 2M_R/\delta=o(H)$，$W(r)\ge W(r_0)$，并且

$$
 W(n)\le W(r)\exp\{\delta|\log(n/r)|\}
        \quad(\sqrt R\le n\le R^2).                                \tag{W6}
$$

这给 $u_r\le C r^{3/2}W(r)$，其中 $n<\sqrt R$ 的旧磁量仅为 $R^{3/4+o(1)}$。MMS 在 $Q_r$ 的内接小盒给反向比较。在 $n\in[r/4,r]$，$q(n)\ge q(r)$ 和 (W6) 给 $q(n)\asymp q(r)\asymp h_r$。为使所需全部磁腿都在这段的常数倍内，取 $s=\lfloor r/8\rfloor$，四端为 $(s,s,s),(s,-s,-s),(-s,s,-s),(-s,-s,s)$，共同站在 $Q=Q_{\lfloor s/4\rfloor}$ 计数。每条端点之间或端到 $Q$ 的磁腿由 MMS 夹在常数倍 $q(r)$ 之间，下界用所有 $\ell^1$ 距离小于 $r$，上界用 (W6) 及所有最大范数距离至少 $c r$。于是归一尺度始终是这枚 $r$。端距 $s$ 亦处于原指定移动窗，其 $W(s)\asymp W(r)$。

固定上述四端的一个预定配对 $12\mid34$。每一对各自独立抽取有源电流和一份真空，$K_1,K_2$ 表含本对磁端的完整分量，$N=|K_1\cap K_2\cap Q|$。用 $P=G(a_1,a_2)G(a_3,a_4)$，真一访恒等式给

$$
      m=EN=P^{-1}\sum_{x\in Q}\prod_{i=1}^4 G(a_i,x)
          \asymp r^3q(r)^2=W(r)^2 .                                 \tag{W7}
$$

写 $p$ 为只保留两份有源色时四端在并图同通的概率，$\mathcal A$ 为第一套的本色根碰到第二套完整根的事件。未偏原律有 $\Pr(\mathcal A)\le2p$。固定 $x\in Q$ 后，三个伙伴 $j=2,3,4$ 共用四份独立 $x a_i$ 电流的输入律。各给后三份取一条实路 $\Gamma_i$。在第一份上从 $a_1$ 依固定边序沿奇边行走。对于预定伙伴 $j$，碰到另两路的并就停车。除至多一条严格最早被碰的路外，余下的 $\Gamma_j$ 都保留在尚未查询的键上，至少两种伙伴可在 $x a_j$ 路上翻色。对每个伙伴分别作可逆的单位翻色，保留第一枚本色根到目标的前缀。这给定 $x$ 时三种配对的条件命中率之和至少二，四个实端可以事先各自固定。按 (W7) 加权再标一枚共站时，三个 $x$ 律都正比于 $\prod_i G(x,a_i)\mathbf1_Q(x)$。积分后，坐标置换固定 $a_1$、容许任意置换其余三端，并保持 $Q$ 和这份权，三种配对的偏置命中率因而相等。对任何 $A\ge1$ 分割 $N$，得到

$$
 \frac23\le\frac{E[N\mathbf1_{\mathcal A}]}m
     \le\frac{E[N\mathbf1_{\{N>A m\}}]}m+2A p .                     \tag{W8}
$$

这里 $p$ 包含本色并图内的真实连接，$N$ 计的是各自另有真空时的共站。有限图可先选关于四面体坐标置换对称的自由盒，再作原自由耗尽。[三个预定伙伴的单位翻色与首触覆盖 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#L18-L28) · [确定四端逐伙伴换源及共同标点的密度](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L190-L202)

同一实验中，给定 $x\in K_1\cap K_2$，其所在公共键分量的半径也有统一指数尾。对经过 $x$ 的 $k$ 步简单路钉住全部路站后，若 $k\le c r$ 且 $c$ 足够小，每枚固定外端的条件磁化除以 $G(x,a_i)$ 至多为 $C(k+1)$，由 GHS 的逐钉点和、(W6) 与 MMS 得到。若 $k>c r$，每端直接用 $1/G(x,a_i)\le C r^2$。四端的额外因子至多 $C(k+1)^8$，由同一条路上两色重叠号的 $\rho^k$ 吸收，$\rho<1$。于是核心站数 $n_C=|C\cap Q|$ 满足 $E\sum_C n_C^2\le C_0m$。若 $M$ 数碰到核心的公共键分量，再用 $N^2\le M\sum_C n_C^2$ 得 $\Pr^\#(\mathcal A, M\le Dm)\le C\sqrt{Dp}$，其中 $\Pr^\#$ 为同一 $N/m$ 偏置，$D>0$。这将下文的固定端相遇率与同一峰上许多不同的小分量联系起来。[公共键路的格上阶乘矩及指数裕量 (C3)–(C6)](endpoint-current.md)

最后把确定格端的 $p$ 连回同一个宽磁窗。换源给 $-U_4=2Pp$，(W6) 给 $P\asymp h_r^2$。将四端共同平移，再把其余三个相对位置分别移动不超过 $\eta r$。正四阶的宽窗积分上盖此平均的归一值于 $C d_r^\square\eta^{-9}$。固定分离构形的格反射模量另付 $C(\eta+r^{-1})^{1/8}$，取 $\eta=\max((d_r^\square)^{8/73},r^{-1})$，当 $\eta$ 太大时直接取常数上盖。于是同一半径有

$$
 p\le C\big((d_r^\square)^{1/73}+r^{-1/8}\big).                    \tag{W9}
$$

所以全高斯的额外要求 $d_r^\square\to0$ 从 (W8) 直接给 (W2)。还可取 $A=c[(d_r^\square)^{1/73}+r^{-1/8}]^{-1}$，固定 $c>0$ 充分小，便使至少 $1/2$ 的有标共点落在该同尺度的发散阈值之上。若某个固定 $A$ 的尾份额沿一列至多 $2/3-\epsilon$，则确定端 $p\ge\epsilon/(2A)$，(W9) 迫出同列宽窗的正常数缺口，紧性与四阶矩传递即给非高斯子列。实际最近邻模型在这些峰上是否达到所需的截尾一阶矩上盖仍待估计。[离对角原四点模量与相对位置平均 (2)–(4)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-four-point-modulus.md) · [原场的紧性与矩传递](../20261205-four-source-bubble/four-point.md)

慢变检验可取 $q(r)\asymp r^{-3/2}(\log r)^\alpha$，例如 $\alpha=1$。此时 $M_R\asymp\log T$，$H=\sqrt{M_RT}$ 的移动窗上 $W\asymp T^\alpha$，通过 (W1)。$m\asymp T^{2\alpha}$、$B_r\asymp T^{2\alpha+1}$ 的数量级本身也容许 (W2)。例如只核对非负计数的一、二阶量，取其以 $1/T$ 的概率等于约 $Tm$，其余为零，则归一截尾一阶矩趋于一、二阶量为 $O(m B_r)$。这是对估计精度的标量检验。固定端原电流的真实尾份额才是 (W8) 所需的模型读数。
