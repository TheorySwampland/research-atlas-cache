# 质量平方的逐次增益

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[动量多项式 (1)–(8)](symbol.md)的实际磁切线、记号及全部上游。这里的 $M$ 为物理质量，$M^2=E^2-|\mathbf p|^2$。

## 结论

若齐次多项式 $q=M^{2j}q_0$，$j\ge0$ 为整数，则对每个固定 $a>0$ 有
$$
 \boxed{\quad
      \mathcal I_S\|w_{s,q}^{a}\|^2
             \le C_{a,q,j} S^{4\beta-2-j}\ell_S^{C_{q,j}} .
       \quad}                                                       \tag{1}
$$
任一固定 $P$ 幂可放在左边，减小 $a$ 即可。特别对纯质量偶幂，
$$
 \mathcal I_S
    \|s^{-1}e^{(s-a)P}(M/s^{7/4})^{2j}\psi_{1/s}\|^2
          \le C_{a,j} S^{4\beta-2}\ell_S^{C_j} .
$$
此处质量作用在原输入上，未将 $M$ 移过 $P$。这不是加权后质量谱的 $s^{7/4}$ 紧性。

## 由平均上盖重取热段

设对含 $M^{2j}$ 的全部固定齐次多项式及每个 $a>0$ 已有
$$
        \mathcal I_S\|w_{s,q}^a\|^2
                        \le C S^\kappa \ell_S^{C_1} .              \tag{2}
$$
以下常数和对数的有限幂可随固定多项式和阻尼变化。起始 $\kappa=4\beta-2$ 由动量稿 (3) 即得。将证明
$$
 \begin{split}
   \mathcal I_S\!\left(\|\sqrt E w_{s,q}^a\|^2+
                  \sum_i\|K_i w_{s,q}^a\|^2\right)
                   &\le C S^{\kappa+1}\ell_S^{C_2},\\
   \mathcal I_S\|\sqrt{P(1-4V_0)}w_{s,q}^a\|^2
                   &\le C S^{\kappa-1}\ell_S^{C_2}.               \tag{3}
 \end{split}
$$
照动量稿 (6)，以 $c=a/(16S^2)$，$\sigma(t)=1/(t+c)$。令新的起点 $\tau$ 满足 $s_0=1/\tau\in[2S,4S]$。对 $S$ 充分大，$s_0-\sigma(\tau)\ge a/8$，而目标区间 $s=1/t\in[S,2S]$ 上 $s-\sigma(t)\le a/4$。由 (2) 对 $a/8$、尺度 $2S$，可取某个 $s_0$ 使
$$
         \|e^{\sigma(\tau)P}q\psi_\tau\|^2
                       \le C S^{4m+2+\kappa}\ell_S^{C_1},
                     \qquad m=\deg q .
$$
用[热磁波 (3)](heat.md#有界权的微分)于 $q\psi_t$，先从 $\tau$ 积到 $1/S$ 再只留所求段，由 $ds/S=s^2|dt|/S$ 及 $s^{-4m-2}$ 即得两份型估计。$K_i$ 的两项先减半阻尼，再照动量稿 (7) 后的谱分片用 t16x 推进上盖。这里没有对加权热波本身另假单调的 $s$ 导数。

## 保留增益的倒热时微分

把 (2) 与动量稿 (4) 结合可得
$$
       \mathcal I_S\|\partial_s w_{s,q}^{a}\|^2
                    \le C S^{\kappa-1}\ell_S^{C_3}.                 \tag{4}
$$
为证此式，取固定光滑紧窗 $\theta$，在 $[1,2]$ 为一，支在 $(1/2,3)$。令 $u(x)=\theta(x)w_{Sx,q}^a$。在 $L^2(dx)$，$\|u\|^2\le C S^\kappa\ell_S^{C_1}$，且对任意固定 $l$，
$\|\partial_x^l u\|^2\le C_l S^{4\beta-2}\ell_S^{2m+2l}$。以 Plancherel 在 $0,l$ 间作一次 Hölder，得到 $S^{\kappa+(4\beta-2-\kappa)/l}$ 乘一份固定对数幂。取 $l>4\beta-2-\kappa$ 后换回 $s$，即为 (4)。

对 (5)、(7) 两份原式分别用 (4)、(3)。由于 $B_n(M^2)=0$，旧次数的 $B_nq$ 仍带有 $M^{2j}$，所以适用 (2)。于是
$$
 \mathcal I_S\!\left(\|w_{s,Eq}^a+P w_{s,q}^a\|^2+
          \sum_i\|w_{s,p_iq}^a+P D_i w_{s,q}^a\|^2\right)
                       \le C S^{\kappa-1}\ell_S^{C_4}.             \tag{5}
$$
再对 $Eq,p_iq$ 各用一次，合并时有界的 $D_i$ 不花幂，$P$ 用稍小阻尼支付。得到
$$
     \mathcal I_S\|w_{s,M^2q}^a-P^2(1-|D|^2)w_{s,q}^a\|^2
                       \le C S^{\kappa-1}\ell_S^{C_5}.
$$
第二项本身也有此上盖，因为 $0\le (1-|D|^2)^2\le6(1-4V_0)$，由 (3) 次行配以 $P^3 e^{-aP}$ 的有界性即可。故 (2) 在 $j+1$ 时可将 $\kappa$ 减一，证毕。

**范围。** 未对 $j\to\infty$ 控制常数，也没有从这个四分之一次幂的质量尺度改进得到 $M\asymp s$ 上的反向估计。
