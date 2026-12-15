# 固定端点表时的等压读数与全剂量增键

正外场的剂量和位置同时变化时，[有限图的猜想](budget.md)要求每一总端点数处的磁压都随增键上升。本篇沿整条端点射线积分，给任意有环图一个确实单调的量，再将它分解到每个固定压强水平。下一篇[原格伸缩与反演](order-price-scale.md)只保留一档。

## 等压读数

取零场有限铁磁图或无限自由态的有限站际分布。在固定有限站集上加非负场，记
$$
    P(h)=\log E_0 e^{\sum h_i\sigma_i},\qquad m_i(h)=\partial_{h_i}P .
$$
$q$ 为站点上的概率表，零项对应 $h_i=0$。按[端点逆映射](endpoint.md#正定性和逆映射)解出
$$
   h_i(\lambda)m_i(h(\lambda))=\lambda q_i,\qquad
   K_q(\lambda)=P(h(\lambda)) .
$$
所有和默认只取活动站，$\lambda>0$。$K_q$ 严格递增且 $\lambda/2\le K_q(\lambda)\le\lambda$。后一个比较由沿原点射线积分 GHS 得到。前一条也可用点表示 $\partial_{\log\lambda}$，以 $D=\operatorname{diag}(\lambda q)$、$B_{ij}=h_i h_j\operatorname{Cov}_h(\sigma_i,\sigma_j)$ 写
$$
 \dot K_q=(\lambda q)^\top(D+B)^{-1}(\lambda q)\in[\lambda/2,\lambda] .
$$
因为 $0\preceq B\preceq D$。对 $c>0$，取 $\lambda_c$ 使 $K_q(\lambda_c)=c$，简记 $h^*=h(\lambda_c)$。定义
$$
 \begin{aligned}
 J_c(q)&=\int_0^\infty [(\lambda-c)_+-(K_q(\lambda)-c)_+]
                                            \,\frac{d\lambda}{\lambda^2},\\
 B_c(q)&=\exp(-J_c(q)).
 \end{aligned}                                                     \tag{1}
$$
该 $J_c$ 是对数读数，与端点稿中固定总端点数一的 $J(V)$ 不同。三种表达完全相同：
$$
 \boxed{\quad
 J_c(q)=\sum_i q_i\log\frac{h_i^*}{c q_i}
       =\log\frac{\lambda_c}c-\sum_i q_i\log m_i(h^*)
       =\sup_{\substack{h\ge0\\ P(h)\le c}}
                          \sum_i q_i\log\frac{h_i}{c q_i} .
 \quad}                                                            \tag{2}
$$
只在 $q_i>0$ 的站点计分母与对数。第一式的证明是分部积分。因 $K_q'=\lambda\sum q_i(\log h_i)'$，有
$$
   \int_{\lambda_c}^L(K_q-c)\frac{d\lambda}{\lambda^2}
       =\frac{c-K_q(L)}{L}+\sum_iq_i\log\frac{h_i(L)}{h_i^*}.
$$
每个活动站上 $h_i(L)\ge Lq_i$，因而 $m_i(h(L))\to1$，$h_i(L)/L\to q_i$。另外 $\lambda-K_q(\lambda)$ 是倾斜态相对零场的熵，不超过负对数的活动站全正概率。确实密度比至多为该概率的倒数。故 $K_q(L)/L\to1$，与基准项相减给 (2)。最后的最优化式来自 $P$ 的凸性，若 $P(h)\le c$ 则 $\sum_i m_i(h^*)h_i\le\lambda_c$，在 $q$ 下用对数 Jensen。取 $h=h^*$ 达到。即使允许在活动站之外也施加非负场，最大值仍然不变。

这还给出任意两份概率表的切平面上界。在连通图正耦合分支内 $m_i(h^*)$ 处处正，任一 $q'$ 有
$$
       J_c(q')-J_c(q)\le-\sum_i(q'_i-q_i)\log m_i(h^*) .           \tag{3}
$$
直接对 $q'$ 用同一线性约束和 Jensen 即得。故 $J_c$ 关于概率表凹。沿有限张表的可微曲线，在支撑不变处由 (3) 双向使用得
$$
                    dJ_c=-\sum_i (dq_i)\log m_i(h^*) .
$$
若有零项但同一连通正耦合分支有其它活动站，仍成立。方程 $h_i m_i=\lambda q_i,\ P(h)=c$ 的 Jacobi 阵在零项处有单个正对角元 $m_i$，消去后由活动块正定性和 $\dot K_q>0$ 可逆。由隐函数定理磁化连续，再用 (3)。

## 每一档和积分的增键方向

在任意有限图，取任一边或待增键 $e=st$，记 $r_e(h)=\langle\sigma_s\sigma_t\rangle_h-\langle\sigma_s\sigma_t\rangle_0\ge0$。固定 $q,c$，由 (2) 的第一式及 $P(h^*)=c$，
$$
      \boxed{\qquad -\partial_{J_e}J_c(q)
                       =\frac{r_e(h^*)}{\lambda_c}\ge0 .\qquad}    \tag{4}
$$
所以 $B_c$ 在逐边增强时单调增加。若 $q$ 支在新键两侧的独立分支中并在两边均有正磁化，则在初始处即为严格号。单键不接触任何有场分支时可以取等。

与[半次幂稿](half.md)的 $K_U(t)$ 沿固定源方向不同，这里沿固定**端点分配**改变总端点数。置
$$
 \Theta(q)=\int_0^\infty [\lambda^{3/2}-K_q(\lambda)^{3/2}]
                                     \,\frac{d\lambda}{\lambda^2}.
$$
积分有限，低端用 $\lambda^{3/2}$，高端用 $\lambda-K_q$ 一致有界。按正部函数积分并用 (4)，得
$$
 \boxed{\quad
 \Theta(q)=\frac34\int_0^\infty J_c(q)\frac{dc}{\sqrt c},\qquad
 -\partial_{J_e}\Theta(q)
       =\frac34\int_0^\infty
          \frac{r_e(h(\lambda))\dot K_q(\lambda)}{\sqrt{K_q(\lambda)}}
                        \frac{d\lambda}{\lambda^2}\ \ge0.
 \quad}                                                            \tag{5}
$$
对 (4) 积分时，小 $\lambda$ 处 $h_i\lesssim\sqrt\lambda$，由 $m_i\ge\tanh h_i$ 即得。翻号对称与有限图解析性给 $r_e=O(\lambda)$，大端则用 $r_e\le1$，故导数可交换。对任意 $1<\alpha<2$，将 $3/2$ 换成 $\alpha$，两处系数换成 $\alpha(\alpha-1)$，相应权为 $c^{\alpha-2}$ 和 $K_q^{\alpha-2}$，也成立。若用总质量非一的 $\nu$，则取 $q=\nu/\|\nu\|_1$，在积分中将基准 $\lambda$ 改为 $\lambda\|\nu\|_1$，沿 $\lambda\nu$ 取场，积分值即乘 $\|\nu\|_1$。

每档的增键比较 (4) 与[单剂量符号](budget.md#从一条边的-gks-到配额比较)有严格的区分。后者还要求 $r_e(h(\lambda))/\lambda$ 非增，即要求 (4) 的非负量随压强门槛 $c$ 非增。这里的证明没有作这个假定。也不把 (5) 的整个积分当作已经获得非退化的临界单位。

## 原格上的端点与磁化

回到[题定模型](../../../problem.md)。写 $G(x)=E_0\sigma_0\sigma_x$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，$s_R=(\chi_R/R^3)^{1/2}$。固定 $M,c$，取 $q_i$ 支在 $[-MR,MR]^3$，且 $0\le q_i\le M/R^3$。在 $h=h^*$、$m_i=m_i(h)$ 时有
$$
    \boxed{\quad
    B_c(q)\asymp s_R,\qquad
    \sum_i h_i\asymp s_R^{-1},\qquad
    m_i\le (Gh)_i\le C s_R\quad (|i|_\infty\le 2MR).
    \quad}                                                         \tag{6}
$$
常数依赖 $M,c$。用到[频率稿](../../20261211-critical-magnetic-path/paper/scale.tex)的 MMS、固定倍率易感率比较。**不需要**全尺度平方泡或易感率的严格滑动下幂。

先注意
$$
             e^{-c}(Gh)_i\le m_i\le(Gh)_i .
$$
下界将正源指数分子只保留一次项，其余由 GKS 非负。上界用 GHS。于是对任一边长 $l\in[1,CR]$ 的格盒 $D$，
$$
 E_0\left(\sum_{i\in D}h_i\sigma_i\right)^2
    \le e^c\sum_{i\in D}h_i m_i\lesssim l^3/R^3 .
$$
与包围 $D$ 且各面留宽 $l$ 的格盒总和作 Cauchy，每站交叉行和至少是 $\chi_l$，故
$$
                  \sum_{i\in D}h_i
                    \lesssim \frac{l^3}{R^{3/2}\sqrt{\chi_l}}.   \tag{7}
$$
这给出 $\sum h_i$ 的上界。反向在 (2) 中试 $h_i'=\eta q_i/s_R$，由 Wick 和 $q$ 有界，足够小的固定 $\eta>0$ 使 $P(h')\le c$。所以
$$
       \log(\eta/(c s_R))\le J_c(q)\le\log\big(\textstyle\sum h_i/c\big),
$$
后一步为 Jensen。这证明 (6) 的前两项。

为证逐站估计，取 MMS 保证的非增包络 $G(x)\le g_{|x|_\infty}$，可取 $g_l=G(le_1)$，并有 $\sum_{j=0}^l (1+j)^2g_j\le C\chi_l$。确实内半径 $j/3$ 的格点二点至少是轴上第 $j$ 项，按层并用固定倍率比较即可。若 $L$ 是包含所有相关位移的整数半径，取 $\chi_0=1$。层析 (7) 后，
$$
 (Gh)_i\lesssim R^{-3/2}\sum_{l=0}^L\frac{a_l}{\sqrt{\chi_l}},
 \qquad a_l=(1+l)^3(g_l-g_{l+1})\ (l<L),\quad
 a_L=(1+L)^3g_L .
$$
分部求和得 $\sum_{l=0}^j a_l\lesssim\chi_j$。再对非增权 $1/\sqrt{\chi_l}$ 分部求和，右侧的和至多为
$C\sum_{l=0}^L(\chi_l-\chi_{l-1})/\sqrt{\chi_l}\le 2C\sqrt{\chi_L}$，约定 $\chi_{-1}=0$。取 $L=O_M(R)$ 即得 (6)。直接将 $\sqrt{\chi_l}$ 按二幂层相加会在增长不明显的区间浪费因子。

特别若 $q_i\gtrsim R^{-3}$ 在一个边长与 $R$ 可比的格盒内成立，则其中 $h_i\gtrsim 1/(R^3s_R)$。再对盒内各站用八分体行和下盖，得此盒内 $m_i\asymp s_R$，从而 $h_i\asymp 1/(R^3s_R)$。
