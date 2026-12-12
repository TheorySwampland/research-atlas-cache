# 有限个磁系数与每个充分大频率

ising-max-03，Lacia。沿用[排全一 (2)](exclude.md)（`df1aa95e`）的实际切线紧空间 $\mathcal K$、固定最近邻临界模型及相应系数。另用 06 [严格异点 (1)–(2)][pairs]（Git blob `c1c1003c7dbb`）及其逐切线候选前提。$\sigma_s$ 为长度倍率 $e^s$ 的单位变换，$X^{[q]}=\sigma_{-\log q}X$。

## 任意大阶数集合

给定任意无限子集 $J\subset\{1,2,\ldots\}$，存在有限个 $j_l\in J$、$r_l\ge1$、$\epsilon>0$，使得
$$
    \boxed{\qquad
       \max_l |1-c_{j_l}(X^{[r_l q]})|\ge\epsilon
                       \qquad(X\in\mathcal K,\ 0<q<\infty).
           \qquad}                                                  \tag{1}
$$
也可将 $r_l$ 限为 $[1,\infty)$ 的给定稠密表，例如 $e^{\mathbb Q_{\ge0}}$。实质上只需表上的对数在每个充分大的位置都可作任意精度的邻近逼近，因此正整数也可用。

确实若有一枚 $X$ 在所有 $r\ge1$ 和所有 $j\in J$ 上都给一，取 $r\to\infty$ 的极限集即得非空双向紧不变集，按每阶连续性在该集上全部这些阶恒一，违反排全一。只给正整数时，$n=\lfloor r\rfloor$ 满足 $\log(r/n)\to0$，用紧空间上连续流的统一连续性，极限集上的结论不变。故每个 $X$ 至少有一项离一，以严格正余量取开覆盖，再取有限子覆盖。把所得结论用在 $X^{[q]}$ 即证。没有用系数关于阶数的共同上盖。

## 线段内段不为零的代价

现在固定一枚实际切线 $X$，假设 06 稿中的线段内段 $D_X$ 不恒零。设 $m_q^2=K_X(1/q)/q$。$\tau$ 是实时间应力迹的正长度调和波 $Z$ 给位置概率 $\mu$ 的平方测度。取任意固定非空开段 $L\Subset (0,\infty)$、$U\Subset(0,1)$、$I\Subset(0,\infty)$，只需某个 $(\lambda,t)\in L\times U$ 有 $\lambda\sqrt{(1-t)/t}\in I$。用
$$
 \begin{aligned}
     \rho&=(x\mapsto x/\Lambda)_*\mu,\qquad
     \rho_t=(1-t)\delta_{-\sqrt{t/(1-t)}}+
                                   t\delta_{\sqrt{(1-t)/t}},\\
     d(\mu)&=\inf_{t\in U} W_2(\rho,\rho_t),\qquad
     k(u)=u^2/(1+u^2)^2,\qquad
     H_q(\mu)=\int_{I^2}k(q(x-y))\,d\mu(x)d\mu(y).
 \end{aligned}
$$
那么存在 $a,c>0,\ q_0<\infty$，依赖 $X$ 和所选开段，使
$$
       \boxed{\quad
          m_q^4\int_{\Lambda\in L}
                   e^{-a q d(\mu)} H_q(\mu)\,d\tau(\mu)\ge c
                                      \qquad(q\ge q_0).
              \quad}                                                \tag{2}
$$
在负半轴取反射段同样成立。尤其是**所有充分大的实频率**，无须依赖短距端已经存在伸缩协变切线。

确实对 (1) 的每一份固定阶使用 06 稿 (2)，给出的频率为 $r_l q$。取 $a$ 不大于有限组中每个指数常数乘 $r_l$。$k(r_l u)\le r_l^2 k(u)$，而 $m_{r_l q}/m_q$ 有共同上盖，由滑动幂或紧性即可。把有限组的常数合并得 (2)。

再令 $L,U,I$ 满足更紧的几何要求，即 $\lambda\sqrt{(1-t)/t}\in I$ 于整个 $\bar L\times\bar U$，且 $I$ 与负半轴有正距。可先在任一可用的盒中缩小到这种情形。(2) 还给
$$
   \boxed{\quad
     \int_{\Lambda\in L,\ d(\mu)>0}
         e^{-a q d(\mu)}\min\{1,(q d(\mu))^2\}\,d\tau(\mu)
                               \ \ge\ c' m_q^{-4}.                 \quad} \tag{3}
$$
取二次最优耦合将 $\mu$ 配到 $\Lambda\rho_t$ 的两点上。落在 $I$ 却配给负位置的质量至多 $C W_2(\rho,\rho_t)^2$。其余在 $I$ 的样本都配给同一点，故两枚这样的样本之间的均方距离积分至多 $4\Lambda^2 W_2(\rho,\rho_t)^2$。用 $k(u)\le\min(1,u^2)$ 并对 $t$ 取下确界得 (3)。$d=0$ 时两点律可对应 $U$ 的端点，仍只有一个正位置。

这些结论对 $X$ 的常数未给统一下盖。它们允许在距两位置族 $O(1/q)$ 处持续分布质量 $m_q^{-4}$。单靠 $\tau$ 在固定长度段有限不能反驳 (2)–(3)，因为按二幂频率求和时 $m_{2^n}^{-4}$ 可和。反过来，对每条内段有缺陷的切线，只要某个合法盒在每个 $a>0$ 下都有 (2) 左端的下极限为零，便排除这种切线，随后按 t16w [整场选择 (1)][select]接 Comparator C。

[pairs]: ../../20261211-c4-06-exterior-response/invariant/annulus.md
[select]: ../../20261211-conformal-locality/light/selection.md
