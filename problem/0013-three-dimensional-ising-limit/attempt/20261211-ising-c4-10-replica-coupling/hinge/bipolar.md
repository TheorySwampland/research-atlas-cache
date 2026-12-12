# 内源同时取正负号时对每一对外记录的比较

对同一个局部非负实源，分别用它本身和全体翻号后的源，取根磁化的算术平均。这个平均仍在任意有序外记录下单调。这里证明它相对于无源根预测少掉一个精确到相对小误差的比例。该比例是原格磁荷的平方乘二点，外记录可只翻一枚站。

采用 t13s [任意非负源的奇偶消息 (1)](../../20261211-tangent-uniqueness/defect/merge.md)、[完整环带相对投影 (3)](../../20261211-tangent-uniqueness/higher/corridor.md)、t13v [有序边界 (1)](../../20261211-ising-kac-fold/extremal/order.md)及相应全尺度输入。沿用它们的候选状态。以下先在同一个最近邻临界原格上证明。

## 逐记录结论

根为 $0$。源 $h\ge0$ 支在 $Q_r(x)$，$r\ge1$，$n=|x|_\infty\gg r$。允许正硬钉。写
$$
         W=\frac{\exp(\sum_i h_i\sigma_i)}
                    {E\exp(\sum_i h_i\sigma_i)},\qquad q=\ell(W),
$$
其中 $E$、$\ell$ 是原零场自由态的期望及远端磁荷。硬钉时用全正事件除以其概率。给定 $\partial Q_S(0)$ 上任意自旋记录 $\xi$，$S\gg n$。内盒只保留原键。以 $m_h(\xi)$、$m_{-h}(\xi)$、$M(\xi)$ 表在这张记录下用 $h,-h,0$ 时的原点均值。定义
$$
                F_h(\xi)=M(\xi)-\frac{m_h(\xi)+m_{-h}(\xi)}{2}.
$$
给任意有序记录 $\xi_1\ge\xi_2$，用 $\Delta$ 表前者减后者，则
$$
 \boxed{\quad
      \Delta F_h=q^2 G(0,x)
       \Big[1+O\big((r/n)^\delta+(n/S)^\delta\big)\Big]\Delta M .
      \quad}
 \tag{1}
$$
$\delta>0$ 和误差常数均与源的形状、个数、强度、两张记录及两记录的差异大小无关。若 $q=0$，非负源为空，按零处理。误差在 $\Delta M$ 以内，故即使外端的变化额外受到屏蔽也适用。

于是 $F_h$ 是外记录的递增奇函数，$M-F_h$ 也如此。对两份正源 $h,k$ 在同一盒内，如 $q_h^2-c q_k^2$ 超过固定大常数乘 $(q_h^2+c q_k^2)[(r/n)^\delta+(n/S)^\delta]$，$c\ge0$，则 $F_h-cF_k$ 对全部外记录递增。这里使用的是两个分别归一化的条件均值。先把正负权相加再归一化会删去所需的主项。

## 条件预测的奇偶分解

令 $E_\xi$ 为无源条件期望。写 $W=1+U+V$，其中 $U$ 翻号奇，$V$ 翻号偶且无场均值为零。设
$$
 \begin{array}{ll}
       P=E_\xi U, & D=E_\xi V,\\
       T=E_\xi[\sigma_0 V], & N=E_\xi[\sigma_0 U],\\
       m=E[\sigma_0 U], & d=qg_n .
 \end{array}
$$
$M,P,T$ 是记录的奇函数，$D,N$ 是偶函数。全正源与全负源的条件均值分别为 $(M+T\pm N)/(1+D\pm P)$。由[完整环带的单端比较](../../20261211-tangent-uniqueness/higher/corridor.md)，
$$
          m=qG(0,x)[1+O((r/n)^\delta)],\qquad
                  d\lesssim g_n/g_r\lesssim(r/n)^a.
 \tag{2}
$$
首式也可将 $U$ 先投到 $Q_{K r}(x)$ 的外壳，取固定大 $K$，上确界 $C q g_r$，再用[远端逼近 (2)](../../20261211-tangent-uniqueness/transport/charge.md)得到相对误差。投影不改变磁荷。

对任一外记录函数 $Z$，若 $|\Delta Z|\le L\Delta M$ 对全部有序记录成立，就写 $\|Z\|_{\mathrm{ord}}\le L$。这是比较有序差的半范数。若 $EZ=0$，其中 $E$ 对记录取原自由态边际，则
$$
           \|Z\|_\infty\le C g_S\|Z\|_{\mathrm{ord}} .
 \tag{3}
$$
确实每张记录都能与全正记录比较，$M$ 的总振幅至多 $C g_S$。先比较两张任意记录，再对其中一张取平均即可。

将原点自旋和源分别投到互离的半宽 $\lfloor n/8\rfloor$ 的盒壁。原点预测的上确界至多 $C g_n$，源的两份预测由[奇偶消息 (1)](../../20261211-tangent-uniqueness/defect/merge.md)分别至多
$$
                        C d,\qquad C d^2(r/n)^\delta .
$$
因此对两盒乘积应用[有序边界 (1)](../../20261211-ising-kac-fold/extremal/order.md)，用包含两盒的半径 $O(n)$ 的共同盒，有
$$
 \begin{aligned}
     \|P-qM\|_{\mathrm{ord}}&\le C q(n/S)^\delta,\\
     \|D\|_{\mathrm{ord}}&\le C d^2(r/n)^\delta/g_n,\\
     \|T\|_{\mathrm{ord}}&\le C d^2(r/n)^\delta,\\
     \|N-m\|_{\mathrm{ord}}&\le C d .
 \end{aligned}
 \tag{4}
$$
第一行保留 $\ell(U)=q$，其余各行只需相应局部磁荷范数至多 $C/g_n$。$D,N$ 为偶量时该磁荷还恰为零。特别地，(3) 对 (4) 各个左端都适用。每次替换保持条件期望，由最近邻性和两盒不交保证。

## 求商并保留平方项

为避免逐项比较两个很接近的分式，写
$$
       Z=\frac P{1+D},\qquad
       Y=\frac N{1+D},\qquad
       R=\frac{T-MD}{1+D}.
$$
则精确有
$$
                F_h=\frac{ ZY-MZ^2-R }{1-Z^2}.
 \tag{5}
$$
设 $\varepsilon=(r/n)^\delta+(n/S)^\delta$，允许缩小 $\delta$。下面使用普通乘积差界
$$
       \|AB\|_{\mathrm{ord}}\le
             \|A\|_\infty\|B\|_{\mathrm{ord}}+
             \|B\|_\infty\|A\|_{\mathrm{ord}},
$$
及有统一正下盖时的倒数差界。由 (3)–(4)，
$$
 \begin{aligned}
  \|Z-qM\|_{\mathrm{ord}}&\lesssim q\varepsilon,
      &\|Z\|_\infty&\lesssim q g_S,\\
  \|Y-m\|_{\mathrm{ord}}&\lesssim d,
      &\|Y-m\|_\infty&\lesssim d g_S,\\
  \|R\|_{\mathrm{ord}}&\lesssim d^2\varepsilon,
      &\|R\|_\infty&\lesssim d^2\varepsilon g_S .
 \end{aligned}
$$
$Y-m$ 这行的上确界由 $N-m$ 和 $mD$ 分别估计，不要求除过 $1+D$ 后还中心化。$qg_S=d(g_S/g_n)$，而 $g_S/g_n\lesssim(n/S)^a$。因此
$$
 \begin{aligned}
    \|ZY-qm M\|_{\mathrm{ord}}
         &\lesssim q m\varepsilon+q d g_S\lesssim d^2\varepsilon,\\
    \|M Z^2\|_{\mathrm{ord}}&\lesssim(qg_S)^2
                                       \lesssim d^2\varepsilon.
 \end{aligned}
$$
分母 $1-Z^2$ 与一的上确界距离为 $O((qg_S)^2)$，倒数的有序差半范数至多 $C q^2 g_S$。分子上确界至多 $C d^2 g_S$，故由 (5) 得
$$
                     \|F_h-qm M\|_{\mathrm{ord}}
                                      \lesssim d^2\varepsilon .
$$
用 (2) 和 $G(0,x)\asymp g_n^2$ 即得 (1)。

## 同一外壳上的比较

任意非负加权的有序记录对都可以同时平均 (1)。若 $H$ 是原格这枚外壳上的递增函数，在其边际上有
$$
             \operatorname{Cov}(F_h,H)
                 =q^2G(0,x)[1+O(\varepsilon)]
                              \operatorname{Cov}(M,H).
 \tag{6}
$$
因为 $F_h-q^2G(0,x)(1-C\varepsilon)M$ 及相反方向的相应差都是递增函数，可直接用 FKG。有限原格里的任意单站正翻号亦可在 (1) 中取用。式 (6) 仍只是同一原格的比较，没有将两种格距的边际耦合起来。

若两张外记录取为全正与全负，$F_h(+)$ 正好是全正外壁下相对于无源的损失，内源的两种符号各占一半。与[正源两项式](relative.md)相比，外场强度的一次项已被消去，留下的是磁荷平方。这样能在任意远的外端检出两种图样的磁荷比，而不依赖该外端最初是强正、弱正还是有号记录。
