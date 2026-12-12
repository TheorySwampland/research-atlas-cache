# 磁荷一阶导数的外壳预测

本页为[严格 GHS 估计](curvature.md)准备一个相对误差界。原格、$g_R$ 及远端磁荷沿用[加厚稿](saturation.md)，$q_R=g_R^2$。非负场 $h$ 支在 $Q_R$ 中，所有近站 $i$ 亦在该盒。可先取有限剂量。写
$$
     L=L(h),\quad b_i=\partial_i L(h),\quad
     m_i=E_h\sigma_i,\quad \Gamma(i,j)=\operatorname{Cov}_h(\sigma_i,\sigma_j).
$$
在固定有限支撑上，远端差商的各阶导数可用全部局部自旋图样的有限求和直接送远。于是 $b_i=\lim_{|y|\to\infty}\Gamma(i,y)/G(0,y)\ge0$。

采用 ising-c4-05 的[任意背景中转 (1)、(2)、(5)](../../../20261211-ising-c4-05/relay.md)、t13v 的[相对投影 (1)](../../../20261211-ising-kac-fold/extremal/order.md)、本端[有号磁首项](../../higher/signed.md)、[远端逼近 (2)](../../transport/charge.md)、[DSS 场差比较的用法](../../box/posterior.md)及各自的上游候选输入。没有尺度律前提。

## 近端响应的远侧读数

取固定大整数 $K$，$x=KR e_1$，$S=\partial Q_{3R}$，先写 $R$ 为正整数。条件于 $S$ 取值 $s$，记 $m_i^h(s)=E_h[\sigma_i\mid s]$。有
$$
 \boxed{\quad
       \Gamma(i,x)\asymp q_R b_i,\qquad
       \sup_s|m_i^h(s)-m_i|\le C g_R b_i,\qquad
       m_x\asymp q_R L .
       \quad}                                                       \tag{1}
$$
常数允许依赖固定的 $K$，不依赖 $h,R,i$。另有
$$
                  \Gamma(x,y)\asymp G(0,y)\quad(|y|\gg KR).         \tag{2}
$$

先证 (2)。由有号磁首项及远端逼近，对 $|z|\gg R$ 有 $0\le m_z\le C G(0,z)/g_R$，因为局部权的无场均值和一次范数均为一。故 $m_x m_y\le C(q_{KR}/q_R)G(0,y)$。取 $K$ 足够大，用 GKS 补场、GHS 和二点比较，
$$
            G(x,y)-m_xm_y\le \Gamma(x,y)\le G(x,y).
$$
这就给 (2)。再在 $x$ 周围一枚半宽 $R$ 的无场盒用[中转 (1)](../../../20261211-ising-c4-05/relay.md)，有
$$
             \Gamma(i,y)\ge c\,\Gamma(i,x)\Gamma(x,y)/q_R .
$$
除以 $G(0,y)$ 后送远得 $\Gamma(i,x)\le Cq_R b_i$。

在 $i$ 与 $S$ 之间取分隔层 $J=\partial Q_{2R}$。由分块交叉比，$S$ 记录给定 $J$ 后的密度相对自身边际一致有界。$J$ 可用固定个数半宽 $cR$ 的小盒覆盖，$c$ 足够小使各盒有大倍干净缓冲。各盒心由盒外无场区中的固定步数 Harnack 链接到 $x$，链中的无场盒均不含 $i$。用[中转稿 (2)、(5)](../../../20261211-ising-c4-05/relay.md)，
$$
           \operatorname{osc}_s m_i^h(s)\le C\,\Gamma(i,x)/g_R .     \tag{3}
$$
这证明 (1) 的振幅项。反过来，在 $S$ 上分隔 $i,y$，外侧对 $\sigma_y$ 的预测恰是原零场给定 $S$ 后的预测，在上确界范数下至多 $C G(0,y)/g_R$。于是 (3) 乘此上盖给 $\Gamma(i,y)\le C\Gamma(i,x)G(0,y)/q_R$，送远得另一个方向。最后把 $\Gamma_{th}(i,x)\asymp q_R b_i(th)$ 乘 $h_i$ 求和，在 $0\le t\le1$ 上积分，得 $m_x\asymp q_R L$。

若要包括上面的小盒覆盖不足一格的有限个 $R$，可固定较大的 $R_0$，将 $R$ 换成 $R\vee R_0$ 后再选 $x,S$。$g_R$ 与 $g_{R\vee R_0}$ 可比。

## 对称部分多得一次磁荷

以 $E_0$ 表无场期望，令
$$
  w(s)=\frac{E_0[e^{h\cdot\sigma}\mid s]}{E_0 e^{h\cdot\sigma}},
           \qquad d_i(s)=\partial_i w(s)=w(s)(m_i^h(s)-m_i).
$$
对任一壳函数 $f$，写 $f_\pm(s)=(f(s)\pm f(-s))/2$。则
$$
 \boxed{\begin{aligned}
       c\le w\le C,\qquad &\|w-1\|_\infty\le C g_R L,\\
       \|d_i\|_\infty\le C g_R b_i,\qquad&
                         E_0|(d_i)_+|\le C q_R L b_i .
       \end{aligned}}                                               \tag{4}
$$
这里下标 $+$ 表偶部，并非正部。固定界来自内外相对混合。由 (1) 得 $d_i$ 上盖，再沿 $th$ 积分即得 $w-1$ 上盖。

关键是对**每一份有号记录** $s$ 都有
$$
                      m_i^h(s)+m_i^h(-s)\le2m_i .                   \tag{5}
$$
确实，在壳的自由内图中记记录 $s$ 造成的场为 $v$，$M_i$ 为内图磁化。左边恰是 $M_i(v+h)-M_i(v-h)$，由 DSS 至多 $2M_i(h)$。因 $h\ge0$，补回完整图由 GKS 给 $M_i(h)\le m_i$。于是
$$
 (d_i)_+(s)
   =w_+(s)\left(\frac{m_i^h(s)+m_i^h(-s)}2-m_i\right)
       + w_-(s)\frac{m_i^h(s)-m_i^h(-s)}2
   \le C q_R L b_i .
$$
该偶部在无场下均值为零。乘二上盖其绝对一阶矩，得 (4)。当 $g_R L$ 很小时，单独用 (1) 的振幅界不足以得到这一项。

## 两副本的投影

取 $E_h$ 下独立的 $\sigma,\tau$，$s,t$ 为各自的 $S$ 记录。对远在 $S$ 外的任意重叠符号表 $\mathcal Q=(\sigma_z\tau_z)_z$，令 $V_i=(\sigma_i+\tau_i)/2$。有一枚只读 $s,t$ 的中心化变量 $B_i$ 满足
$$
    E_h[(V_i-m_i)H(\mathcal Q)]=E_h[B_i H(\mathcal Q)],\qquad
                     E_h|B_i|\le C q_R L b_i                       \tag{6}
$$
对所有有界实 $H$ 成立。这里及下文 $E_h$ 也表两副本乘积期望。

将两份内区积分掉，左边等于无场双样本中
$$
             \tfrac12 [d_i(s) w(t)+w(s) d_i(t)]H(\mathcal Q)
$$
的期望。因同时翻号不改变 $\mathcal Q$，方括号内只须保留同时翻号的偶部。取
$$
 B_i=\frac{\displaystyle
       \sum_{\epsilon\in\{+,-\}}
       [(d_i)_\epsilon(s) w_\epsilon(t)+w_\epsilon(s)(d_i)_\epsilon(t)]}
                 {2 w(s)w(t)} .
$$
代回即得 (6) 第一式，取 $H=1$ 即中心化。求绝对一阶矩时分母由壳记录密度精确支付。偶偶项用 (4) 最后一项，奇奇项用 $\|w_-\|_\infty\le Cg_R L$ 和 $\|d_i\|_\infty$。故有第二式。
