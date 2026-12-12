# 二分盒质量给出三次及邻近阶倒根和

采用本端 [首根上盖 (2)](../radius.md)、[四点及虚增强 (1)–(2)](../growth.md) 及所列上游候选输入。原格固定为题定临界零场自由态，$G$ 为二点，$q_j=G(0,2^j e_1)$。距离 $d(x,y)=1\vee\|x-y\|_\infty$，$n(x,y)=\lfloor\log_2 d(x,y)\rfloor$。只使用
$$
   G(x,y)\asymp q_{n(x,y)},\qquad
   c 2^{-2b l}\le q_{j+l}/q_j\le C2^{-2a l}
             \quad(l\ge0,\ b\ge a>0)
$$
和以上两稿的估计。

## 结论

$\mathcal D_j$ 为一套固定嵌套二分网格的边长 $2^j$ 半开盒，最细的 $j=0$ 盒为单站。$\mu$ 为有限支撑非负站权。令 $b_Q=\sqrt{q_j}\mu(Q)$，对任意固定 $2\le p\le4$ 有
$$
 \boxed{\quad
           S_p(\mu)\asymp_p E_p(\mu)
              :=\sum_{j\ge0}\sum_{Q\in\mathcal D_j} b_Q^p .
 \quad}                                                            \tag{1}
$$
$S_p$ 是 $\sigma(\mu)$ 的全部正根倒数 $p$ 次幂和。两侧比较常数不依赖窗、支撑尺度或网格原点。单套网格就够。相应的切线结论见末节。

特别地，$V=G(\mu,\mu)=2 S_2(\mu)$，$b_*=\sup_Q b_Q$ 时，
$$
       c_p\left(\frac{b_*}{\sqrt V}\right)^p
          \le\frac{S_p(\mu)}{V^{p/2}}
          \le C_p\left(\frac{b_*}{\sqrt V}\right)^{p-2}
                   \qquad(2<p\le4).                               \tag{2}
$$
故三次归一读数有正下盖必能在某一枚盒上读到与 $\sqrt V$ 同阶的 $b_Q$。如果两条实际切线的二点核双向可比，所有正窗的 $S_p$ 就有统一的双向比较。尚无常数一。

## 预备

对 $H_j(x)=\mu(B_\infty(x,2^{j+5}))$ 和任意 $p\ge2$，
$$
         E_p\asymp_p
              \sum_{j\ge0} q_j^{p/2}\int H_j(x)^{p-1}\,d\mu(x).     \tag{3}
$$
下盖取 $x$ 所在盒。上盖把球覆盖在同层有界多个邻盒内，对邻盒质量用 $s t^{p-1}\le s^p/p+(p-1)t^p/p$，每盒重数有界。$p=2$ 时按站对交换求和，给 (1)，因为共同包含两点的球半径从两点距离的常数倍开始，后续 $q_j$ 几何求和。

写 $U(x,y,z,w)=-\kappa_4(x,y,z,w)$，$T_{xy}(\mu)=U(x,y,\mu,\mu)/(2G(x,y))$，$\Gamma_{xy}(h)$ 为实场协方差。由 [双流删图的完全单调性](../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性) 及 FKG，
$$
  0\le G(x,y)-\Gamma_{xy}(t\mu)
              \le G(x,y)\min(1,t^2 T_{xy}(\mu)),\qquad t\ge0.       \tag{4}
$$
确实 $\Gamma_{xy}(\sqrt s\mu)$ 关于 $s$ 非增且凸，在零处的导数为 $-G(x,y)T_{xy}(\mu)$。GHS 给 (4) 左侧随 $\mu$ 逐站非减。

对 $2<p<4$，由 [压力积分 (3)](fraction.md#正窗上四阶以内的凸性)，
$$
    D^2 S_p(\mu)_{xy}
       =\frac{p|\sin(\pi p/2)|}{\pi}
                  \int_0^\infty[G(x,y)-\Gamma_{xy}(t\mu)]t^{1-p}dt .
                                                                    \tag{5}
$$
小强度用 (4) 一致可积，大强度用 $G$。允许零权，坐标偏导按非负方向的右导数读取。$p=4$ 时 $D^2S_4(\mu)_{xy}=U(x,y,\mu,\mu)$。故 $2<p\le4$ 时均有
$$
    0\le D^2 S_p(\mu)_{xy}
              \le C_p G(x,y)T_{xy}(\mu)^{(p-2)/2},                 \tag{6}
$$
且左边中间项随 $\mu$ 逐站非减。可先在有限图上作这些计算，再取原格自由耗尽。以下按测度写积分，即对站求和。

## 上盖

记 $j=n(x,y)$。四点上盖给
$$
 \begin{aligned}
   T_{xy}(\mu)
    &\le C\sum_{k\le j} q_k (H_k(x)^2+H_k(y)^2)\\
    &\quad +\frac C{q_j}\left(\sum_{k>j} q_k H_k(x)\right)^2 .
 \end{aligned}                                                     \tag{7}
$$
说明其几何分组。先把 $z,w$ 到 $x$ 的距离都不超过 $2^{j+3}$ 的部分按两者到 $\{x,y\}$ 的近端距离的较大者分类，层号 $k$ 截到 $j$。使较远的输入与一个端点相配，另一输入总能选到距离至少 $d(x,y)/2$ 的端点，配对积至多 $C q_k q_j$。两输入均在两枚 $H_k$ 球的并中。若仅有一个输入远离，远者所在层 $l>j$ 给 $C q_l q_j$，近者仍分给其较远端点。该和除以 $q_j$ 后用 $H_j(x)\sum_{l>j}q_l H_l(x)$ 的两项平方上盖。两者都远离时直接用远层二点乘积。这给 (7)。

令 $\beta=p/(2(p-1))$，$A_j(x)=q_j^\beta H_j(x)$。$p>2$ 时 $\beta<1$。将 (7) 中的 $H_k=q_k^{-\beta} A_k$ 代入，近段用 $1-2\beta=-1/(p-1)$，远段用 $1-\beta>0$ 和加权 Cauchy，得到某个 $c_p>0$ 使
$$
 T_{xy}(\mu)
   \le C_p q_j^{-1/(p-1)}
        \sum_{k\ge0}2^{-c_p|k-j|}
                    ( A_k(x)^2+A_k(y)^2 ).
$$
代入 (6)，$q_j$ 的指数正好变成 $\beta$。分开 $x,y$ 两项后按对称性只需估一项。用 Euler 式和对 $y$ 的壳质量上盖，
$$
 \begin{aligned}
  p(p-1) S_p(\mu)
      &\le C_p\int \sum_j A_j(x)
            \left(\sum_k 2^{-c_p|k-j|} A_k(x)^2
                                      \right)^{(p-2)/2}d\mu(x)\\
      &\le C'_p\int\sum_j A_j(x)^{p-1}\,d\mu(x).
 \end{aligned}
$$
末步因 $0<(p-2)/2\le1$，先将幂次分进和内，再用 $s t^{p-2}\le C_p(s^{p-1}+t^{p-1})$ 与几何求和。由 (3) 完成上盖。

## 一枚截断盒

取 $0<\eta<a/(p-1)$，先固定大数 $M>1$。称边长 $2^j$ 的正质量盒 $Q$ 可用，若能找到 $0\le\nu\le\mu\mathbf1_Q$，使 $\nu(Q)\ge\mu(Q)/2$ 且对每个第 $k$ 层子盒 $P\subseteq Q$，
$$
          \sqrt{q_k}\,\nu(P)\le M b_Q 2^{-\eta(j-k)}
                                  \qquad(0\le k\le j).              \tag{8}
$$
这里 $M$ 固定后常数可以依赖于它。对可用盒内任意 $x,y$，包括同点，有
$$
                 D^2 S_p(\mu)_{xy}
                          \ge c_{p,M} q_j b_Q^{p-2}.              \tag{9}
$$

先说明 $\nu$ 的几项估计。每层球由有界多个同层盒覆盖。因此
$$
            \sup_z\sum_{k\ge0} q_k H_k(z;\nu)^2\le C_M b_Q^2 .
$$
在 $k\le j$ 用 (8)，在 $k>j$ 用总质量。这给 $F(\nu)\le C_M b_Q$，因为 [首根上盖 (2)](../radius.md) 中每个子权的三点直径能量都可由上式乘子权质量控制。对 (7) 的远段再用 $\sum_{k>n} q_k\lesssim q_n$ 及 Cauchy，得 $T_{xy}(\nu)\le C_M b_Q^2$。另一方面全几何四点下盖给
$$
            G(x,y) T_{xy}(\nu)
                         \ge c q_j^2\mu(Q)^2=c q_j b_Q^2 ,
$$
因所有四点都在同一盒内。$p=4$ 已得 (9)。

取 $t_0=c_M/b_Q$，小到 [虚增强 (1)](../growth.md#结论) 可用，且 $t_0^2 T_{xy}(\nu)\le1$。$\Gamma_{xy}(\mathrm i t\nu)/G(x,y)$ 在 $t_0$ 处收敛，系数为非负偶次，二次项为 $t^2 T_{xy}(\nu)$，整份去掉常数项后的值至多 $C t_0^2 T_{xy}(\nu)$。故在 $0<t\le\epsilon t_0$，四次以上的绝对和至多 $C\epsilon^2 t^2 T_{xy}(\nu)$。换为实场，取充分小的固定 $\epsilon$，即有
$$
   G(x,y)-\Gamma_{xy}(t\nu)\ge \tfrac12 t^2 G(x,y) T_{xy}(\nu).
$$
由 (5) 积到 $\epsilon t_0$ 给 (9)，从 $\nu$ 换为 $\mu$ 利用单调性。

## 分开的站对

不可用盒必有质量至少一半被违反 (8) 的 $\mu$ 子盒覆盖。否则删掉这些子盒的并即可。取其中包含极大的互不相交子盒 $P$。若 $P$ 的层号为 $k$，则
$$
   b_P^p=b_P^{p-1}\sqrt{q_k}\mu(P)
       \ge c M^{p-1}2^{(a-\eta(p-1))(j-k)}
                     b_Q^p\,\frac{\mu(P)}{\mu(Q)} .
$$
故所有不可用盒的 $b_Q^p$ 之和至多 $C_p M^{1-p}E_p$。确实每个 $P$ 在给定层至多有一个祖先，按层差几何求和。固定 $M$ 使此项至多 $E_p/4$。

再固定充分大的整数 $L$。若 $j\ge L$ 且某个第 $j-L$ 层子盒 $P$ 有质量大于 $\mu(Q)/2$，则 $b_Q^p\le C_p 2^{-paL} b_P^p$。每个 $P$ 只对应一个这样的祖先。取 $L$ 使这一类贡献至多 $E_p/4$。因此至少一半的和来自可用盒，且其中 $j\ge L$ 时没有质量过半的第 $j-L$ 层子盒。

对剩余的 $j\ge L$ 盒，用 (9) 积分，只取落在不同第 $j-L$ 层子盒的 $x,y\in Q$。这类站对有 $\mu\otimes\mu$ 质量至少 $\mu(Q)^2/2$，故该积分至少 $c_{p,M} b_Q^p$。每一站对至多在 $L$ 层被取到，因为需先同盒再于 $L$ 步内分开。对 $j<L$ 的可用盒取全部站对，重数另至多 $L$。于是
$$
  E_p\lesssim_p\iint D^2 S_p(\mu)_{xy}\,d\mu(x)d\mu(y)
                                  =p(p-1) S_p(\mu).
$$
这完成 (1)，再用 $\sum b_Q^p\le b_*^{p-2}\sum b_Q^2$ 得 (2)。

## 实际切线

对固定实际切线 $X$，将层号取为全部整数，令 $q_j=K_X(2^j)$，$K_X$ 为该场的二点核。对紧支非负光滑窗 $f$，把 $\mu(Q)$ 取为 $\int_Q f$，(1)–(2) 仍成立。说明一种避免二分网格对齐问题的传递法。由 (3)，格上能量等价于
$$
    \int\!\!\int_0^\infty
       \big[q(1\vee r)^{p/2}\mu(B_\infty(x,r))^{p-1}\big]\,
                                   \frac{dr}{1\vee r}\,d\mu(x),
$$
其中 $q(s)=G(0,\lfloor s\rfloor e_1)$。按二分区间求和及滑动幂即可双向比较。用格胞概率质量及场单位 $U_R$，把 $r=R s$。按固定 $s>0$ 的分离二点收敛与格胞质量收敛，球质量和单位化的 $q$ 收敛到切线对应量。大 $s$ 的尾由滑动幂及总质量控制。小 $s\ge R^{-1}$ 时，用 $\mu(B)/U_R\le C_f s^3$ 和 $U_R^2 q(Rs)\le C s^{-2b}$，可积因为可取 $b<3/2$，从而 $3(p-1)-pb>0$。$s<R^{-1}$ 的部分至多 $C R^{-3(p-1)+pb}$。这给连续积分版本，再按连续版 (3) 回到任一固定二分网格。固定窗 $S_p$ 的传递用 [倒根幂和](root.md#传递与远隔相加)。同一结果可由非负紧支光滑逼近延至有限二点能量的非负紧支测度，以格胞或切线均方完备化理解。具体地，卷积磨光下的二点核在非对角收敛并由原核常数倍控制，故场值在二次均方收敛。对上面连续积分的球质量项，半径超过磨光尺度时只须扩大三倍，半径更小时以球体积比控制，微小尺度尾由 $E_2$ 尾及 (2) 中上盖使用的序列幂比较消掉。
