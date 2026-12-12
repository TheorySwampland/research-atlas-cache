# 任意外部正场下小磁荷胞的共同替换

采用[小组线性式 (3)](packet.md)、[05 端清洁中转 (2)、(4)–(5)][relay]、[有序外壁 (1)][order]及[分配的单向比较 (3)](worst.md)。本页只需固定比例的空隙，费用按**当前外场下的真实边际**计算。荷很小的胞也允许内部全部硬钉。

## 一枚胞

令 $C$ 为边长 $r\to\infty$ 的立方，$u$ 为 $C$ 内的非负场，$w$ 为距整个 $C$ 至少 $\eta r$ 的任意有限支撑非负外场，$0<\eta<1$ 固定。$u,w$ 都可有硬钉。记 $x$ 为胞心最近站，$g(r)^2=G(0,\lfloor r\rfloor e_1)$。若 $\theta=g(r)Q(u)\to0$，则
$$
     \boxed{\quad
      Q(w+u)-Q(w)=\sum_i \mu_u(i)b_i(w)+
                                      o_\eta(1)Q(u)b_x(w).
     \quad}                                                        \tag{1}
$$
余项一致于外场，主项可比 $Q(u)b_x(w)$。$b_x(w)=0$ 时各项均零。

在 $C$ 外扩 $\eta r/4$ 的界面 $S$ 取零场条件期望 $\pi$。对任一仅读 $S$ 的实函数 $f$ 及远站 $z$，
$$
      |\Gamma_w(f,\sigma_z)|\le C_\eta\|f\|_\infty
                                      \Gamma_w(\sigma_x,\sigma_z)/g(r).
                                                                    \tag{2}
$$
事实上在再外扩 $\eta r/4$ 的一层分隔 $S$ 和 $z$，按[中转稿 (4)–(5)][relay]以固定数目的小盒覆盖分隔层。各盒有固定大倍完整无场缓冲，盒心由有限步清洁路径接至 $x$，故给定任意 $S$ 图样后的 $z$ 磁化变化都不超过右边去掉 $\|f\|_\infty$ 后的量。对 $f$ 配对即得。

另有 $b_i(w)\asymp_\eta b_x(w)$ 于 $C$ 外扩 $\eta r/8$ 内，且若 $i,j$ 均在此区域，有
$$
       |b_i(w)-b_j(w)|\le C_\eta (|i-j|_\infty/r)^\gamma b_x(w).
                                                                    \tag{3}
$$
可比性由[清洁路径 (2)][relay]。小位移时，在以 $i$ 为心半径 $\eta r/2$ 的盒中对 $\sigma_j$ 使用[有序外壁][order]，先把它投到以 $j$ 为心、半径 $1\vee |i-j|_\infty$ 的盒壁，预测上盖 $C g(1\vee |i-j|_\infty)$，磁荷一。对 $z$ 使用 FKG 配对有序变化并送远，即有 (3)。

$W_u$ 为相对于零场的归一指数权。给定 $S$，胞内外分离，故
$$
        Q(w+u)-Q(w)=
          \lim_{|z|\to\infty}\frac{\Gamma_w(\pi W_u,\sigma_z)}
                                  {G(0,z)E_w\pi W_u}.
$$
分母中的期望是 $1+O_\eta(\theta)$，按[小组 (3)、(5)](packet.md)，$\pi W_u-1$ 与 $\sum\mu_u(i)\pi\sigma_i$ 之差的上确界为 $o_\eta(\theta)$。误差用 (2)，主项去掉投影并用 (3)，即 (1)。

## 两张表共用一枚脉冲

固定 $k>1$ 为整数，在 $kC$ 的对应站另有非负场 $u'$。给定 $1\le a\le C_*$，假定
$$
          Q(u'\mathbf1_{kA})\le a Q(u\mathbf1_A)
                   \qquad(A\subset C\cap\mathbb Z^3),              \tag{4}
$$
且 $u'$ 只在 $k$ 倍站上。令 $w'$ 为距 $kC$ 至少 $k\eta r$ 的任意非负外场，不要求来自 $w$。固定 $0<\lambda<1/4$，可先取 $0<\sigma<\eta/16$，再取 $\theta_*>0$ 足够小和 $r_*$ 足够大，依赖 $\eta,\lambda,k,C_*$。对 $r\ge r_*$，$\theta\le\theta_*$，令 $v$ 是将 $\mu_u$ 各站质量用半宽 $\sigma r$ 的同形光滑非负概率窗摊开所得站场，按格胞积分取权。则
$$
 \begin{aligned}
       Q(w+(1-\lambda)v)&\le Q(w+u),\\
       Q(w'+(1+\lambda)a k_*v)&\ge Q(w'+u').
 \end{aligned}                                                      \tag{5}
$$
两份脉冲均位于对应胞的 $\eta/16$ 倍胞宽邻域内。$Q(u)=0$ 时 (4) 给 $u'=0$，结论平凡。

证明。按[分配比较 (3)](worst.md)同一论证，$r\to\infty$、$\theta\to0$ 时，把 $\mu_u$ 和映回原坐标的 $\mu_{u'}$ 都除以 $Q(u)$，在单位胞上的任意共同弱极限 $\nu,\xi$ 满足 $\xi\le a\nu$，若 $a$ 变化则用其子列极限。这里只需胞中相隔固定比例的两个子组及 (4)，不需要观察站离开胞的特定形状。由 (3)，$b_{ki}(w')/b_{kx}(w')$ 可按格胞视为一致有界、极限连续的测试，任取序列可抽取一致极限。于是
$$
           \sum_i\mu_{u'}(ki)b_{ki}(w')
              \le a\sum_i\mu_u(i)b_{ki}(w')
                         +o_\eta(1)Q(u)b_{kx}(w').
$$
分母为零时直接用 (1)、(3)。用 (1) 读出两份原增量。

另对 $v$ 乘任意有界正常数 $l$，有
$$
                     |\mu_{lv}-l v|\le C_{\sigma,l}\theta^2 Q(u).
$$
这里左边是站点质量绝对和。确实 $0\le\mu_{lv}\le lv$，GKS 给 $1-b_i(l v)\le m_{lv}(i)Q(l v)$；由二点行和，$m_{lv}(i)\le C_{\sigma,l}g(r)^2 Q(u)$，再沿线积分。映后稀疏格胞同理，因固定倍率膨胀后二点行和保持上盖。对两份脉冲用 (1) 时可稍放大原胞并减小 $\eta$，再由 (3) 把摊开误差控制为 $C_{\eta,C_*,k}\sigma^\gamma Q(u)$ 乘对应参考梯度。主项有 (3) 的可比下盖。故先选 $\sigma$，再选 $\theta_*,r_*$，即得 (5)。只要不同胞间有足够的空隙，每次替换都可以在当时的其余非负背景下使用。

[relay]: ../../20261211-ising-c4-05/relay.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
