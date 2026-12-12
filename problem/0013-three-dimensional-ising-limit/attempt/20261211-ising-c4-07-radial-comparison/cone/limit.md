# 正距平面片的完整量子互信息极限

沿一列实际磁场收敛到 $X$，取[双面实现](lift.md)的输入。$I_n$ 为原格平方根态中所选格站的完整量子互信息，$I_X$ 为切线的重采样网的 Araki 互信息。平面上取有正距的有界开集 $P,Q$，也允许 $Q$ 为有界闭集之外部。$P_n,Q_n$ 在格上从内外逼近它们，即每个内紧集最终全含，每个固定正宽的外邻域最终包含相应的格片。对外部片另要求这两项在无穷远处也成立，或先在有界片上穷尽。记 $P^\delta,Q^\delta$ 为各自的开 $\delta$ 邻域。则
$$
  \boxed{\quad
     I_X(P:Q)\le\liminf_n I_n(P_n:Q_n)
        \le\limsup_n I_n(P_n:Q_n)
        \le\inf_{\delta>0} I_X(P^\delta:Q^\delta)<\infty .
      \quad}                                                       \tag{1}
$$
右端只须取保持正距的 $\delta$。这里假定各片内网由紧含矩形的乘法及重采样生成，边界取法因此不涉单独的边场。在任何递增的两片族 $P_s,Q_s$ 中，若 $s<t$ 时可以同时容纳两片的某个正宽外邻域，则除可数个 $s$ 外，上式各项等于 $I_X(P_s:Q_s)$。不假设切线尺度协变。

## 略扩区域的交换子局部化

对有界开直角多边形并 $D$、略大的这类区域 $D'$，$\overline D\subset D'$，有
$$
            \mathcal M(\mathbb R^2\setminus\overline D)'
                                         \subset\mathcal M(D').      \tag{2}
$$
取 $\overline D\subset D_1\Subset D_2\Subset D'$，三个记录区域为 $u=D_1$、$e=D_2\setminus\overline{D_1}$、$v=\mathbb R^2\setminus\overline{D_2}$。用 t13v [楔交稿 (5)](../../20261211-ising-kac-fold/modular/wedge.md)的纤维证明。左边元与 $e,v$ 乘法及 $v$ 的全部紧含小矩形更新对易。在[条件乘积表示 (2)](slice.md#平面可加性)中，其矩阵元可逐片忽略 $v$，再同时删除固定大框内的正距退缩片。框内边缘是有限线段，额外窄带的信息上盖如[补缝证明](slice.md#平面可加性)，框外由 t13s [远区比较 (3)](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)消去。只依赖 $e$ 的首因子算子都由 $u,e$ 乘法与 $D_1$ 在 $D_2$ 中的更新投影生成，按[中间因子 (2)](../../20261211-ising-kac-fold/modular/factor.md#交换子局部化) 的矩阵单位证明，故得 (2)。直角多边形并允许分离的多个分支，先用[平面可加性](slice.md#平面可加性)或同一矩阵元删除法即可把其整体更新放进 $\mathcal M(D')$。

若 $D,D'$ 为闭直角多边形并的外部，$\overline D\subset D'$ 且边缘间隔正，用其有界补片的 (2) 取交换子即可。以下选直角多边形时可令区域是自身闭包的内部，并把边界间距留为正。不要求 (2) 在两片边界相接时成立。

## 任意联合测量的弱极限

固定充分小的 $\delta$，取嵌套的直角片
$$
     \overline P\subset D\Subset U\Subset P^\delta,\qquad
     \overline Q\subset G\Subset V\Subset Q^\delta,
$$
无界情形用有界补片逆序嵌套，$\Subset$ 在该处只指有正距离的嵌套。$D,G$ 包含所需的固定正宽邻域，$U,V$ 仍有正距。由[双面实现 (1)](lift.md) 对 $U,V$ 取得 $\Phi_n,\Phi$。另用独立真空向量 $\Omega_n\otimes\Omega_n$ 给出乘积态 $\sigma_n$，极限为 $\sigma$。以下把格上两个片表示在双面空间的各自一份上。

取任意正压缩 $Z_n\in\mathcal N_n(P_n)\bar\otimes\mathcal N_n(Q_n)$。在可数个稠密磁柱向量的所有配对上取子列，使之弱收敛到正压缩 $Z$。向量强收敛即按共同磁耦合的二次范数解释，因此范数上盖给[双面实现 (1)](lift.md)所用的全部弱收敛。对 $D$ 闭包外部紧含矩形上的任一生成元，格上对应元与 $Z_n$ 在第一份面上对易。由该元及其伴随的强收敛，极限中仍对易。第二份用 $G$ 同理。故 (2) 和空间张量积的交换定理给
$$
                  Z\in\mathcal M(U)\bar\otimes\mathcal M(V).       \tag{3}
$$
具体可先得 $Z$ 对易于第一份整面的整个外部网以及第二份整面的整个外部网，再取两代数张量积的交换子。此处只用略扩区域，未对精确边界作 Haag 对偶假设。由双面实现的 (1) 有
$$
               \Phi_n(Z_n)\to\Phi(Z),\qquad
               \sigma_n(Z_n)\to\sigma(Z).
$$

记 $E_t(\rho,\sigma)=\sup_{0\le Z\le1}(\rho(Z)-t\sigma(Z))$，下标 $n$ 表在 $P_n,Q_n$ 的张量积上取上确界，下标 $X,U,V$ 表在 (3) 的代数上取。对任一 $t\ge1$，选近似最优测量，得到
$$
        \limsup_n E_{t,n}(\Phi_n,\sigma_n)
                          \le E_{t,X,U,V}(\Phi,\sigma).            \tag{4}
$$
反向交换两态也成立。这里没有把所有测量预先约化成固定秩。

## 积分尾的一致控制

对格上两片可以选与 $n$ 无关的常数 $C$ 和各自态 $\tau_1,\tau_2$，使格上联合态 $\rho$ 受 $C\tau_1\otimes\tau_2$ 支配。只需在稍大的固定几何的 $U,V$ 上证明，再限制到 $P_n,Q_n$。两片有界时，各取厚度为间隔小固定倍数的三维邻壳，沿用[两壳 (8)](ray.md#两个有限头部和延长的经典缓冲)中无需延长缓冲的情形，各端和壳只有有界多个正距分片。$V$ 为有界闭片外部时，可先取一张远处大方框，$U$ 及两端的过渡带都在框内。在三维中用靠近各自面片的两个互不相交厚邻壳。针对无界面片只让邻壳在靠近框的地方封闭如下。

具体地，对无界侧 $V$ 取有界孔 $K=\mathbb R^2\setminus V$，$U$ 紧含于 $K$ 的内部。令 $\eta$ 为远小于各片间隔的正常数。第一片用距 $U$ 的三维距离在 $(\eta,2\eta)$ 的壳，面缓冲宽 $3\eta$。第二片用
$$
       \eta<\min\big(\operatorname{dist}(x,V),\ H-|z|\big)<2\eta ,
                  \qquad H>10\eta
$$
且 $\operatorname{dist}(x,V)>\eta,\ |z|<H-\eta$ 的壳，$x$ 是面内坐标，$z$ 为法向。它围绕有界孔的内缩部分，故把面上 $V$ 同孔中远离 $V$ 的记录隔开。第二片的面缓冲为 $K$ 中距 $V$ 小于 $3\eta$ 的部分。两个上半壳都在有界区域内，离同侧头部、另一壳及未被同侧缓冲覆盖的其余面站有正距。比较涉及无界头部时，把有界的相反一侧分片即可。按 t13v [两半壳 (4)–(10)](../../20261211-ising-kac-fold/modular/split.md#分开的两层壳) 的原格版给同一支配。也可在大有限自由盒先做，外片一直取到盒边，壳和分片不随盒变。对固定的有限格片测量先取盒极限，见[原格配对](plane.md#原格的输入)，最后穷尽外片。以下只需有限片上一致的支配常数，可按有限片分别选 $\tau_i$。

对有限片给出积分尾的直接估计。设 $\sigma=\rho_1\otimes\rho_2$ 是真实边际积态，$0<\epsilon<1/2$。置
$$
          \chi=\big((1-\epsilon)\rho_1+\epsilon\tau_1\big)
                   \otimes\big((1-\epsilon)\rho_2+\epsilon\tau_2\big).
$$
有 $D(\rho\Vert\sigma)\le D(\rho\Vert\chi)$，$\|\chi-\sigma\|_1\le4\epsilon$，且 $E_t(\rho,\chi)=0$ 对 $t\ge C\epsilon^{-2}$ 成立。按[相对熵积分公式 (1.5)、定理 3.19](https://arxiv.org/pdf/2607.05195#page=37)，对 $T=C\epsilon^{-2}$ 得
$$
 \begin{split}
       D(\rho\Vert\sigma)
        &\le\int_1^T
           \left(\frac{E_t(\rho,\sigma)}t+
                      \frac{E_t(\sigma,\rho)}{t^2}\right)\,dt
                     +8\epsilon\log T+1/T .                      \tag{5}
 \end{split}
$$
确实在有限段第一被积项误差上盖为 $4\epsilon/t$，第二项也如此，尾段仅余反向项。$V$ 无界时，取实际两片中有界格站的穷尽，完整代数的 $E_t$ 只会更大，(5) 也成立。这里用完整代数的正规相对熵从下收敛，亦由上述积分式和正压缩的强稠密性得到。该证明不需要乘积支配的参照态恰好是边际积态。

## 传回互信息

(5) 的固定积分段用 (4) 和反向 Fatou，令 $\epsilon\to0$，再用相同积分式，得到 $\limsup_n I_n\le I_X(U:V)$。对下极限，在 $\mathcal M(P)\bar\otimes\mathcal M(Q)$ 内的正压缩用生成元有限和词的连续范数截断强逼近，再把固定词按[投影稿 (2)](../../20261211-tangent-uniqueness/fk/projection.md) 强星传回，必要时在格上作同一连续截断。联合与乘积两份配对均收敛，由此 $E_t$ 的下极限不小于相应极限值，积分用 Fatou 即可。对略扩区域用同一下界及上节的统一支配得到有限性。由 $\delta$ 任意得到 (1)。

最后，前言中的族有单调非降的 $I_X(P_s:Q_s)$，且在每个内参数 $s$ 邻域内有界。右不连续点至多可数。对其余位置，把 $s$ 的外邻域放入 $t>s$ 的区域，再令 $t\downarrow s$，上下界合并。这是沿每一条既定磁切线的数值传递，没有比较不同切线的值。
