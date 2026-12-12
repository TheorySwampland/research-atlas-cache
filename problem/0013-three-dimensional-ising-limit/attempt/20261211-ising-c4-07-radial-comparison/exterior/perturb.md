# 从任意初态启动的条件热浴对深处边界的灵敏度

Lacia，ising-07。采用[条件格热核 (1)–(5)](thermal.md)、[底面赔率 (2)](background.md)、05 [两端贴壁 (2)](../../20261211-ising-c4-05/wall.md)和[底面两站对数差](../../20261211-ising-c4-05/second.md#平面边际对数的二站差)，沿用各自候选输入。仍在题定的原格。取 $O=Q_M\setminus Q_R$，$M\ge2R$，$w_j=|j|_\infty^2/R$，$1<p<3/2$ 为严格自由壁幂，$\alpha>1/2$ 为滑动磁幂下端。给定 $O$ 外两套图样 $\eta,\eta'$。两链均只更新 $O$，以同一确定图样 $x$ 为初态。

## 结论

设两份外图样只在 $Q_s$ 内不同，$1\le s\le R/2$。取 $\sigma=(s/R)^\alpha$。若只改变一站 $i\in Q_{R/2}$，可改取 $\sigma=a_i(R)$，它只读已给内片。把从 $0$ 到时刻 $T$ 的路径律记为 $\mathbf P^\eta_{x,T}$。则
$$
 \boxed{\begin{aligned}
    D_{\rm KL}(\mathbf P^\eta_{x,T}\Vert\mathbf P^{\eta'}_{x,T})
                   &\le C\sigma^2 T^{2p-2}
                                           &&(0<T\le1),\\
    \|T_t^\eta-T_t^{\eta'}\|_{\infty\to\infty}
                   &\le C\sigma\,\min(1,t^{p-1})
                                           &&(t>0),\\
    \|(T_t^\eta-\Pi_\eta)-(T_t^{\eta'}-\Pi_{\eta'})\|_{\infty\to\infty}
                   &\le C\sigma e^{-ct}
                                           &&(t>0).
 \end{aligned}}                                                     \tag{1}
$$
$D_{\rm KL}$ 表相对熵。第一行还允许路径记录每次单站尝试更新的时刻、位置及更新后的符号，包括没有改动符号的尝试。首行换两份图样也成立。常数对 $M,R$、初态及图样一致。对 $O=Q_R$ 和 $w_j=R$ 的内片热浴同样成立，此时改动块半宽 $s\le R/2$，与 $Q_R$ 距离至少 $R/2$；单站版也要求该距离。

相应地，去掉常数后的 Poisson 算子
$$
      \mathscr G_\eta F=\int_0^\infty (T_t^\eta-\Pi_\eta)F\,dt
$$
满足
$$
          \|\mathscr G_\eta\|_{\infty\to\infty}\le C,\qquad
          \|\mathscr G_\eta-\mathscr G_{\eta'}\|_{\infty\to\infty}
                                                        \le C\sigma.
                                                                    \tag{2}
$$
它给 $L_\eta U=F-\Pi_\eta F$ 的中心化解。比较使用同一 $O$ 内函数 $F$。此处不主张同时放开 $O$ 内和已给区域的更新后仍有同一估计。

## 固定当前状态下的一站

将外环分为 $S\le |j|_\infty<2S$，$S=2^kR$，$k\ge0$，与 $O$ 取交。每档记为 $A_S$，最后一层可能只有部分格站。对 $j\in A_S$，在 $O$ 内固定同一当前状态，记以两套外图样重抽 $j$ 时的正率为 $q_j,\tilde q_j$。有
$$
         |q_j-\tilde q_j|
               \le C\,a_j(S)\,\sigma(R/S)^\alpha .                 \tag{3}
$$
这里 $a_j(S)$ 在当前状态和第一套外图样组成的整面上计算。它的侧顶半盒不碰改动区，故两套计算相同。

对于一整块改动，去掉 $j$，在其两竖邻居上作有界场插值，如[底面赔率 (2)](background.md)。半宽 $\lfloor S/32\rfloor$ 的侧顶表上，每份读数因改变 $Q_s$ 的对数密度变化至多 $C(s/S)^\alpha$，按共同场赔率的**小端取改动块**。该侧顶表给出的根条件均值振幅至多 $C a_j(S)$。给出该表后它与改动块条件独立，故得到 (3)。若只改变站 $i$，由[两站对数差](../../20261211-ising-c4-05/second.md#平面边际对数的二站差)和[逐图样贴壁两端](../../20261211-ising-c4-05/wall.md)，对数赔率变化至多 $C a_j(S)a_i(S)$。按[两段比较](background.md#局部振幅与平方和)，$a_i(S)\le C(R/S)^p a_i(R)$。因 $p>\alpha$，得到 (3)，此时其中的指数 $\alpha$ 甚至可换成 $p$。所有小档由单站有限能及小档约定补齐。

内片热浴只有 $S=R$ 一档；远块更远时只需上述半径 $R/32$ 的分离。单站只须控制根-根协方差至多 $C a_j(R)a_i(R)$，分别给出两个半盒的侧顶，内部条件独立，取各自振幅即可。

## 从路径相对熵到半群

每个站由独立速率 $w_j$ 的时钟启动，时钟与图样无关。因此按时间、位置和更新符号的条件熵链式分解，加上单站概率的统一正下盖，
$$
 \begin{aligned}
  D_{\rm KL}(\mathbf P^\eta_{x,T}\Vert\mathbf P^{\eta'}_{x,T})
     &\le C E^\eta_x\int_0^T
                         \sum_j w_j |q_j(X_t)-\tilde q_j(X_t)|^2dt\\
     &\le C\sigma^2\sum_{S}
         (R/S)^{2\alpha-1}\int_0^T E^\eta_x Y_S(X_t)\,dt ,
      \qquad
       Y_S=S\sum_{j\in A_S}a_j(S)^2 .
 \end{aligned}                                                       \tag{4}
$$
第一行亦可先给定有限时段所有的时钟资料，再对符号序列用相对熵链式，最后取期望，按时钟的确定强度积分。各有限环的总尝试率有限，积分时取更新前状态。第二行用 $w_j\lesssim S^2/R$。由[任意初值的积分 (5)](thermal.md)，每份时间积分至多 $C T^{1-a}$，$a=3-2p$，$T\le1$。而 $2\alpha-1>0$，二幂和有界。这给 (1) 首行。取路径末端边际用 Pinsker，得第二行在 $t\le1$ 时成立。

两套平衡条件律之差的总变差至多 $C\sigma$，整块用共同实场赔率，单站用[底面赔率 (2)](background.md)。记 $S_\eta(t)=T_t^\eta-\Pi_\eta$，则 $S_\eta(t+s)=S_\eta(t)S_\eta(s)$，且对一切 $t\ge0$ 有 $\|S_\eta(t)\|_{\infty\to\infty}\le C e^{-ct}$，由[条件格热核 (1)](thermal.md)及小时间的压缩性。对 $t=n+r$，$n$ 非负整数，$0\le r<1$，逐个比较 $n$ 份时间一的因子及一份余段，得
$$
     \|S_\eta(t)-S_{\eta'}(t)\|_{\infty\to\infty}
                       \le C(1+t)e^{-ct}\sigma .
$$
缩小指数即证第三行，补上平衡项得第二行在 $t>1$ 的结果。积分即得 (2)。
