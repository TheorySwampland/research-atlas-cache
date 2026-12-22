# 边际指数处实际共站属于多少个公共键分量

固定 $p_*=3/2$。令 $G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f}$、$u_R=\sum_{Q_R}G$、$B_R=\sum_{Q_R}G^2$、$J_R=u_R^2/R^3$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。取同一枚光滑非负紧支窗 $f_R(x)=f(x/R)$，$f$ 在 $[-2,2]^3$ 等于一。记 $V_R=\langle M_{f_R}^2\rangle$、$M_{f_R}=\sum_z f_R(z)\sigma_z$、$d_R=-\kappa_4(M_{f_R})/V_R^2$。这次直接估计 $d_R$，全篇无需给带号弦差 $E$ 设上盖。

独立抽两组真实电流。每组按 $f_R(a)f_R(b)G(a-b)/V_R$ 抽端，取一份 $ab$ 有源流及一份独立真空。$S_i$ 是只用本色的磁根，$K_i$ 是加入本组真空后的完整磁根。图 $K_1\cap K_2$ 以全部共有格站为顶点、全部两组都实际占据的格键为边，孤立共站也构成一分量。$N$ 数在核心 $Q_R$ 中的共站，$M$ 数整张交图中碰到核心的不同分量，$n_C=|C\cap Q_R|$。按 $N$ 将报告加权，再在核心共站中均匀选 $x$，记其律为 $\mathbb P^\#_R$。这一选站可以等价地用四份从 $x$ 起步的真实磁源开局。令 $\mathcal H=\{S_1\cap K_2\ne\varnothing\}$。

有只依赖窗与原模型的 $C<\infty$，对每个充分大的 $R$ 及任意 $m>0$，

$$
 \mathbb P^\#_R(\mathcal H)\ge\frac23,\qquad
 \mathbb P^\#_R(\mathcal H,\ M\le m)
      \le C\sqrt{\frac{m\,d_R}{J_R}} .                              \tag{C1}
$$

特别地，若某列 $R\to\infty$ 有固定 $A,\epsilon>0$ 使 $\mathbb P^\#_R(M>A J_R,\mathcal H)\le2/3-\epsilon$，则该列有 $d_R\ge c\epsilon^2/A$，从而取得方差归一原磁场的非高斯子列。在全高斯反设下，给定 $\mathcal H$ 的标站报告中 $M/J_R\to\infty$ 依概率成立。实际四端、两份额外真空、原工作窗以及各分量全部保留在同一次试验。该结论使用仓内的原根重拆引理。下面给公共键分量的正半径指数尾，消去按最大分量粗估时会多付的 $(\log R)^3$。[原四点换源、标站保色及去偏 (2)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [十二月五日原源的几何与非高斯传递](../20261205-four-source-bubble/four-point.md)

## 给定真实共站的公共键路

记 $F_z=G(z,f_R)$。有 $\sup_z F_z\le C u_R$、$c u_R\le F_x\le Cu_R$ 于 $x\in Q_R$，$V_R\asymp R^3u_R$。下盖用窗内以 $x$ 为心的 $Q_R$。上盖在距窗为 $O(R)$ 处用扩大立方行和，较远处用 MMS 及 $R^3 q(R)\lesssim u_R$。MMS 的固定倍率比较给 $u_{CR}\le C' u_R$。单组的一访为 $\Pr(x\in K_i)=F_x^2/V_R$，故

$$
 \mu_R:=E N=\sum_{x\in Q_R}F_x^4/V_R^2\asymp J_R .                \tag{C2}
$$

给定 $x\in K_i$，换源后本组的总整数正好是两份独立的 $xb$ 源之和，各 $b$ 的律为 $f_R(b)G(x-b)/F_x$。该陈述包括 $b=x$，标记仍留在这个站。因此给定 $x\in K_1\cap K_2$ 时有两组独立的上述总整数。[给定一访后的可辨整数换源](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

给定一条从 $x=x_0$ 出发的长 $k$ 简单最近邻格路 $\gamma=(x_0,\ldots,x_k)$，顶点集为 $D$。写本组两份换源电流为 $n,\widetilde n$。逐边移去一个带编号单位并对其所属颜色求和，给下列阶乘矩

$$
 E\!\prod_{e\in\gamma}(n_e+\widetilde n_e)
 =\frac{(2\beta_c)^k}{F_x^2}
 E_{\sigma,\tau}\!\left[
   \sigma_x M_{f_R}(\sigma)\,\tau_x M_{f_R}(\tau)\,
   \sigma_{x_0}\sigma_{x_k}\,
   \mathbf1_{\{\sigma_z\tau_z\ {\rm 在}\ D\ {\rm 上相同}\}}\right].  \tag{C3}
$$

右侧取两份独立的零场自旋。确实一枚 $ij$ 键的两种去色给 $\beta_c(\sigma_i\sigma_j+\tau_i\tau_j)=2\beta_c\sigma_i\sigma_j\mathbf1_{\{\sigma_i\tau_i=\sigma_j\tau_j\}}$。边互异，乘积只在两路端留下自旋因子。式 (C3) 左侧上盖本组实际支撑含 $\gamma$ 的概率。

对 $D$ 上任意指定自旋，均有

$$
 \big|E[M_{f_R}(\sigma)\mid\sigma_D]\big|
       \le \sum_{z\in D}F_z\le C(k+1)F_x .                           \tag{C4}
$$

铁磁单调性和整体翻号将左端上盖为全正钉住 $D$ 后的磁化。对有限非负场，用 GHS 的三阶累积量符号逐个加场，得到 $m_y(\sum_{z\in D} h\delta_z)\le\sum_{z\in D}m_y(h\delta_z)$。单站精确值是 $m_y(h\delta_z)=\tanh(h)G(y-z)$。取 $h\to\infty$ 并对 $y$ 按 $f_R$ 求和即证。两色给定各自的 $D$ 后仍独立，因而在 (C3) 可对两个条件磁化分别用 (C4)。[Griffiths–Hurst–Sherman，正场原不等式](https://doi.org/10.1063/1.1665211)

设 $c_\beta=\tanh(6\beta_c)$、$p_0=(1+c_\beta^2)/2$。沿路奇指标的顶点全属同一格子子晶格。在两份原自旋中给定这些站外的所有自旋，它们的成对重叠号在各站条件独立，任一指定号的条件率最多是 $p_0$。路初站仍在已知部分中，故 (C3) 的重叠号事件概率至多 $p_0^{\lceil k/2\rceil}$。两组电流在给定共站后独立，一条共同支撑格路的概率遂至多 $C(k+1)^4(2\beta_c)^{2k}p_0^{2\lceil k/2\rceil}$。利用 Qiu 预印本定理 1.1 的有理上界 $\beta_c<23/100$，得 $c_\beta<8/9$ 及

$$
 \rho=5(2\beta_c)^2p_0
   <5(46/100)^2(145/162)=15341/16200<1 .                             \tag{C5}
$$

从 $x$ 出发长 $k$ 的简单路至多 $6\cdot5^{k-1}$ 条。$C_x$ 记共站 $x$ 所在的整张公共键分量，$r_x=\sup_{y\in C_x}|y-x|_\infty$。由 (C3)–(C5) 逐路相加，存在 $a>0,C'<\infty$ 使

$$
 \Pr(r_x\ge k\mid x\in K_1\cap K_2)
       \le C(k+1)^4\rho^k\le C'e^{-a k}
       \quad(x\in Q_R,\ k\ge1).                                      \tag{C6}
$$

任一固定阶 $E[|C_x|^j\mid x\in K_1\cap K_2]$ 随即一致有界，因 $|C_x|\le(2r_x+1)^3$。有限自由宿主中的换源及自旋恒等式先在给定 $R,x,\gamma$ 时使用。耗尽时 $F_x$ 收敛到正数，所有 $F_z$ 受全格行和上盖。每个固定 $k$ 的路径表有限，可以先取耗尽极限再令 $k$ 增大。[Qiu，临界点上盖定理 1.1](https://arxiv.org/abs/2611.31872v1) · [先前针对两条本色根的普通格路界及混色圈空间 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/interior-cell-contact.md)

## 实际碰撞与跨分量的回访

置 $Z=\sum_C n_C^2$，(C6) 按共同一访积分得 $E Z\le C\mu_R$。相同加权给 $E\sum_C n_C^j\le C_j\mu_R$ 于每个固定整数 $j\ge1$。原反泡图的标站三伙伴换色给 $\Pr(\mathcal H\mid x\in K_1\cap K_2)\ge2/3$，去掉一份额外真空的条件 Jensen 另给 $\Pr(\mathcal H)\le 2\Pr(\text{两本色流的四端同通})=d_R$。由 $N\le\sqrt{MZ}$，

$$
 E[N\mathbf1_{\mathcal H,\ M\le m}]
       \le\sqrt{m\,\Pr(\mathcal H)\,E Z}
       \le C\sqrt{m\,d_R\,\mu_R}.
$$

除以 (C2) 得 (C1)。这里 $\mathcal H$ 只要求一个本色源磁根在某处接到另一组完整磁根。所计 $M$ 是两组完整磁根在核心留下的真实公共键分量数，每个分量上的共站都能沿各自正重数格边回到本组磁端。若在两组完整根的并图计算二元圈空间，其模去各单根圈空间后的维数至少为 $M-1$。可取每个入选分量的一站，在两根中分别连接它与第一个站，两路相加为圈。对任一这些圈的线性组合若等于两单根圈之和，则在交图上有一条一链的边界等于其所选代表站之和，故每个交分量各自须有偶数个边界点。这给所称线性独立性，亦适用于只取有限多条路径的情形。

还可按实际分量的站数截断。置 $\lambda=m d_R/J_R$、$N_{>k}=\sum_C n_C\mathbf1_{\{n_C>k\}}$。由 (C6)，$E N_{>k}/\mu_R\le C e^{-c k^{1/3}}$。在 $\mathcal H,\ M\le m$ 上有 $N-N_{>k}\le km$。将小分量部分乘普通概率 $\Pr(\mathcal H)\le d_R$，大分量部分以其全部原均值支付，得 $C[k\lambda+e^{-c k^{1/3}}]$ 的标站概率上盖。取 $k$ 为 $C'[1+\log_+(1/\lambda)]^3$ 向上取整，与 (C1) 合用即有

$$
 \mathbb P^\#_R(\mathcal H,\ M\le m)
       \le C\min\{1,\sqrt{\lambda},
                   \lambda[1+\log_+(1/\lambda)]^3\}.                 \tag{C1a}
$$

另一方面，在 $M/N\le\delta\le1/2$ 的标站报告上，取 $k=1/(2\delta)$，小分量的核心站数最多 $kM\le N/2$。其余至少半数共站均计入 $N_{>k}$。因此整个标站律都满足

$$
 \mathbb P^\#_R(M/N\le\delta)
       \le 2E N_{>k}/\mu_R\le C e^{-c\delta^{-1/3}} .               \tag{C1b}
$$

这条界对整个标站律成立，定量控制极少数公共键分量反复计入大量核心共站的概率。

同一试验可把整个 $B_R$ 的来源定位。单组的两访满足

$$
 \frac{F_x F_yG(x-y)}{V_R}
 \le \Pr(x,y\in K_i)
 \le \frac{2F_x F_yG(x-y)}{V_R}.
$$

事实上双真空的 $y$ 簇记为 $C_y^0$，置 $F'_x=G_{H-C_y^0}(x,f_R)$。准确两访为 $E(F_x^2-F_x'^2)/V_R$，$E(F_x-F'_x)=G(x-y)F_y$，又 $0\le F'_x\le F_x$，即得两侧。[两访的准确删簇式](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/current-encounter.md)

为免核心边缘截断，以下标站 $x$ 只在 $Q_{\lfloor R/2\rfloor}$ 按相同一访取权，共站 $y$ 仍在 $Q_R$，记此标站律为 $\mathbb P^\circ_R$。对 $1\le s<t\le R/2$，读同一报告中 $s<|y-x|_\infty\le t$ 且 $y$ 属于另一公共键分量的共站个数 $N_{\rm 外}(s,t)$。将两访下上界平方，除以相应的 $x$ 一访，再用 (C6) 扣同分量的 $E[|C_x|\mathbf1_{r_x>s}]\le C e^{-a's}$，给

$$
 c(B_t-B_s)-C e^{-a's}
      \le E_R^\circ N_{\rm 外}(s,t)
      \le C(B_t-B_s).                                                  \tag{C7}
$$

取 $t=\lfloor R/2\rfloor$，固定 $s$ 后，仓内的 $B_t/\log t\to\infty$ 使跨分量共站的 Palm 均值除以 $\log R$ 也趋于无穷。更强的原泡历史下盖可直接用于同一式，包含振幅已经由前缀峰值回落的截止。式 (C7) 的 $y$ 按站计数，允许一枚外分量贡献多个共站。[原格平方泡的超对数下界](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 振幅历史要求的稀有报告

普通抽样也有直接判据。写 $Y_R=M/J_R$，则 $c\le E Y_R\le C$ 且 $E[Y_R\mathbf1_{\mathcal H}]\ge c$ 在每个充分大 $R$ 成立。上界来自 $M\le N$。下界用 $N\le\sqrt{MZ}$、$E Z\le C\mu_R$ 及 $E[N\mathbf1_{\mathcal H}]\ge2\mu_R/3$ 在同一事件上作 Cauchy–Schwarz。因此只要 $Y_R$ 在普通的两组电流上沿任一无界尺度列一致可积，就有该列的 $d_R$ 一致严格为正。具体地，取固定 $a$ 使全列 $E[Y_R\mathbf1_{\{Y_R>a\}}]\le c/2$，得 $a\,d_R\ge a\Pr(\mathcal H)\ge c/2$。对任意固定 $p>1$，这个结论还有完全逐半径的必要成本

$$
 E Y_R^p\ge c_p d_R^{\,1-p},\qquad
 E[Y_R\log(1+Y_R)]\ge c\log(1/d_R)-C .                             \tag{C8a}
$$

前式用 Hölder。后式在 $\mathcal H$ 上对凸函数 $y\log(1+y)$ 作条件 Jensen，两式均用 $\Pr(\mathcal H)\le d_R$。因而 $\sup E[Y_R\log(1+Y_R)]<\infty$ 的任何无界列也已有非高斯子列。这些测试只需普通原磁根的公共键分量计数和确定的磁量规范。

若所有磁场切线均为高斯，固定窗的 $d_R\to0$。对任意固定 $A>0$，(C1) 给 $\Pr_R^\#(\mathcal H,\ M>A J_R)\ge 2/3-o(1)$。未偏置的 $\Pr(\mathcal H,M>A J_R)\le d_R\to0$。令 $F_R=\{\mathcal H,M>A J_R\}$。则

$$
 E[M\mathbf1_{F_R}]\ge\frac{E[N\mathbf1_{F_R}]^2}{E Z}
      \ge c J_R\qquad(R\text{ 充分大}).                               \tag{C8}
$$

MMS 和壳求和给 $\sum_{j\le n}J_{2^j}\asymp B_{2^n}$。具体地，每枚倍径壳平方增量 $\lesssim J_{2^j}$，反向以壳内 Cauchy–Schwarz 将 $\sqrt{J_{2^j}}$ 上盖为过去平方增量平方根与 $2^{-3k/2}$ 的卷积，再用 $\ell^2$ Young 不等式。这使 (C8) 在所有幂宽上的期望和至少为 $c B_{2^n}$。特别，每个尺度发生率趋零的一批报告，仍须提供超过 $\log R$ 的累计物理分量数。如果另有 $E(N)\le C\log\log N$ 的端点上盖，同一累计下界进一步至少为 $c(\log R)^{284/195}(\log\log R)^{-10}$。[倍径磁量与立方泡的双侧比较 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md) · [带号假设下的实际振幅和平方泡](signed-block.md)

取 $A_\sigma(R)=R^{3/2}q(R)$。在原格壳比较 $u_R\asymp R^3q(R)$ 下，(C1) 中单个峰或谷的当下单位是 $J_R\asymp A_\sigma(R)^2$，(C7) 所用的 $B_t-B_s$ 则含该段的全部历史。二者尚无矛盾。全高斯容许一次稀有的真实接触报告含有远大于 $J_R$ 枚相互分开的微小公共键分量，其余报告贡献很少。要由这条线在 $p_*=3/2$ 取得非高斯子列，仍需在某列真实标站样本压低 (C1) 的超额分量概率，或从原模型排除 (C8) 要求的稀有总量。仅控制通过一枚共站的共同键路长度已由 (C6) 实现。在 $q(r)\asymp r^{-3/2}\ell(r)$ 的正慢变包络上，十二月五日的原四点上盖反而给 $d_R\to0$。因此这项缺失的估计必须也足以排除真实原格进入该分支。[真实有序壳访问与慢变端点 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

对这枚固定体窗，实际事件 $\mathcal H$ 还给缺口的双侧读数。上引去偏证明在冻结第一枚本色根后，将两有源电流并图避免四端同通的概率写成 $rE_J\vartheta_J$，将 $\mathcal H$ 的避免概率写成 $rE_J\vartheta_J^2$，其中 $0\le r,\vartheta_J\le1$。由 $\vartheta_J^2\le\vartheta_J$ 及 Jensen 的 $rE_J\vartheta_J^2\ge(rE_J\vartheta_J)^2$，再对整根平均，得 $d_R/2\le\Pr(\mathcal H)\le d_R-d_R^2/4$。真正需要截尾的量也可仅限这些报告。对任意固定 $L>0$，

$$
 d_R\ \ge\ L^{-1}E[Y_R\mathbf1_{\mathcal H,\,Y_R\le L}]
       \ \ge\ L^{-1}\{c-E[Y_R\mathbf1_{\mathcal H,\,Y_R>L}]\}_+ .     \tag{C9}
$$

这里 $c$ 是 (C8a) 推导中 $E[Y_R\mathbf1_{\mathcal H}]$ 的统一下盖。故只须在振幅记录的一列上把正常数的普通分量均值留在 $\mathcal H$ 内一个固定的 $Y_R$ 截断以下，即可直接取得非高斯子列。其它报告的尾部任意。$d_R/2$ 读的是两份有源电流的整个并图，包括各自脱离源的分量。仅数两条本色源分量直接碰站会漏计。[补真空前后的两种避免概率](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [有限图精确枚举](check_contact.py)
