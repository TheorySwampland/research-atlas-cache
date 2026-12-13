# 零迹表强迫质心附近每一环带的逆数可和

Lacia，ising-max-02。题定实际切线，采用[对偶二次矩 (1)](dual.md)、[全偶首项 (1)](../tile/even.md)、[正长度 (1)](../balance/zero.md)、[回归二分](alternative.md)、[内部概率](../balance/ward.md)及 t16w [短尺度记录 (2)][record]（cd85af17，Git blob 6e5e84e12857）和各自上游候选。以下对 $G_X=0$ 的一支给出新的必要条件。

## 一份有限长度迹波

若 Comparator C 失败而[迹的尺度谱 (1)](trace.md)中的平均谱为零，则可取伸缩不变概率 $\pi$，几乎每条切线上有
$$
         G_X\equiv0,\qquad\inf_s b(\sigma_s X)\ge\epsilon_*>0 .
$$
这是短尺度记录稿及原格回归测度的结论。也可直接在满足这两个条件的任意不变概率上工作。仍写 $c_X$ 的局部代表为 $\zeta_X$，$Q=\Lambda^2$，$M$ 是质量。取偶实 Schwartz 窗 $\chi$，余弦原像支在 $[-1,1]$，令
$$
      a_X=\tfrac12\int M^2\chi(M)d\rho_{0,X}(M),\qquad
      v_X=J_\ell[M^2\chi(M)]/a_X .
$$
可使 $a_X\ge c>0$ 一致。确实单位距迹二点是固定正倍的 $\int M^4 e^{-M}d\rho_0$，两端用 $\rho_0([0,L])\le C L$ 排除后在某个正紧段有共同下盖，取一枚足够窄的实偶时间窗变换的平方，在该段上保正即可。$\Lambda>1$ 时正长度常波公式给 $v_X=0$，因质量窗在零点的值为零。

对每条适用的切线，有
$$
   \boxed{\begin{aligned}
    \langle\zeta_X,\mu(g)v_X\rangle&=0
                          &&(g\ \text{有界 Borel}),\\
    \|\mathbf1_{\Lambda\le l}(v_X-\zeta_X)\|&\le C l^{1/2+\eta}
                          &&(0<l\le1).
   \end{aligned}}                                                   \tag{1}
$$
第二式由全偶首项的伴随，$\langle U,v_X\rangle=1$，质量分带后用 Schwartz 尾。具体 $M\asymp s\le1/l$ 上的误差为 $C(ls)^{1/2+\eta}$ 乘该带 $v_X$ 的普通范数。更高带用总范数及所扣项的 $\sqrt{ls}$ 代价，快速求和即可。$\eta>0$ 可共同减小。特别 $\mathbf1_{\Lambda=0}v_X=0$。

证第一式。对固定非零实 $q$，令 $\nu(q)=1-\mu(e^{iqx})$，内部概率已居中，故 $|\nu(q)|\le\min(2,q^2\Lambda^2/2)$。由[对偶稿 (1)](dual.md)，对全部 $p>0$，
$$
          c_X(\nu(q)L_p^{\rm tr})=0,\qquad
          L_p^{\rm tr}=J_\ell[M^2/(M^2+p^2)]
                         \quad(\Lambda>0).
$$
用[纵向 (1) 末尾的热积分](longitudinal.md)写成
$\int_0^\infty e^{-p^2t}c_X(\nu(q)V_t)dt$，$V_t=J_\ell[M^2e^{-tM^2}]$。说明绝对换序。把热窗余弦时间侧按宽 $\sqrt t$ 作偶分片，每片写作 $M^2$ 乘对应余弦窗，故仍有真长度上端 $(k+2)\sqrt t$，质量范数至多 $Ct^{-5/4}e^{-c k^2}$。按 $\|\mathbf1_{\Lambda\le l}\zeta_X\|\lesssim\sqrt l$ 和 $\nu$ 上盖，总费用至多 $C\min(t^{-1},q^2)$。先按长度紧环读，再撤环。Laplace 唯一性和连续性得每个 $t>0$ 皆为零。按同样的单位余弦时间分片，$\phi\mapsto c_X(\nu(q)J_\ell[M^2\phi])$ 为偶温和分布。高斯宽度各阶导数及 Hermite 逼近给所有偶 Schwartz 输入均为零。另由低质量定义 $c_X(v_X)=0$，因为 $M^2\chi(M)$ 在零点消失。故离零和零频合起来，有限复测度 $\langle\mathbf1_{\Lambda\le1}\zeta_X,\mu(dx)v_X\rangle$ 的 Fourier 变换恒零，得到 (1)。

## 要数的量

写
$$
      I_j=\{2^{-j-1}<\Lambda\le2^{-j}\},\qquad
      P_n=\mu(\mathbf1_{\{2^{-n-1}<|x|\le2^{-n}\}}),
                   \qquad j,n\in\mathbb Z .
$$
$P_n$ 是给定内部位置概率后，**抽取一次**落入质心附近指定环的概率乘子。记 $\mathbb E$ 为 $\pi$ 平均。取任意一列数 $w_j\ge1$，$j\ge0$，满足
$\sum w_j^{-1}<\infty$ 和 $\sum w_j2^{-(1+2\eta)j}<\infty$，例如 $w_j=(1+j)^2$。数
$$
      B_n=2^n\mathbb E\sum_{j\ge0} w_j
              \|P_n^{1/2}\mathbf1_{I_j}(v_X-\zeta_X)\|^2 .
$$
则
$$
           \boxed{\qquad
                 \sum_{n\ge n_0}\frac1{B_n}<\infty .
                 \qquad}                                          \tag{2}
$$
特别不允许 $B_n\le C(1+n)\log(2+n)$ 对全部大 $n$ 成立。也不允许在正上密度的整数集上 $B_n\le C(1+n)$。后一个结论因该整数集含无穷多个互不相交的正比例环段，每个环段中的调和和有共同正下盖。本式不要求各环有密度函数。

## 证明与最优化

设
$$
    d_k=2^k\mathbb E\|P_k^{1/2}\mathbf1_{I_0}\zeta_X\|^2,\qquad
    S_n=\sum_{k\le n} d_k .
$$
每个 $S_n$ 有限。真长度单位变换给
$$
       2^n\mathbb E\|P_n^{1/2}\mathbf1_{I_j}\zeta_X\|^2=d_{n-j}.
$$
确实换成 $2^{-j}$ 的长度单位时，位置和真长度同乘 $2^j$，局部代表的范数平方另乘 $2^j$，用 $\pi$ 不变。$S_{n_0}>0$ 对某个 $n_0$。否则在 $I_0$ 上代表支在 $\mu(\mathbb R^\times)=0$ 的部分，违反 $\mu(x^2)=\Lambda^2$，再用换元得 $\zeta$ 全零，违反系数定标。

以 $P_n$ 测试 (1)，将 $\Lambda\le1$ 分片，得
$$
 \begin{split}
   S_n&=-2^n\mathbb E\sum_{j\ge0}
             \langle\mathbf1_{I_j}\zeta_X,
                       P_n\mathbf1_{I_j}(v_X-\zeta_X)\rangle ,\\
   S_n^2&\le B_n \sum_{j\ge0}w_j^{-1}d_{n-j}.
 \end{split}                                                       \tag{3}
$$
故 $B_n>0$ 对 $n\ge n_0$，并由 (1) 有限。对每个 $j$ 固定，有
$$
   \sum_{n\ge n_0}\frac{d_{n-j}}{S_n^2}
       \le \frac{S_{n_0}}{S_{n_0}^2}
                   +\sum_{k> n_0}\frac{S_k-S_{k-1}}{S_k^2}
       \le \frac2{S_{n_0}} .
$$
先用单调性再望远镜。代回 (3) 即得 (2)，常数不依赖 $v$。

实际上每个 $n$ 可以重新选任意满足 (1) 首行、支在 $\Lambda\le1$ 的可测波，只须 $B_n$ 有限。特别可对所有归一化的紧余弦时间迹窗逐 $n$ 取下确界，仍有 (2)，因为右边的 $d_k,S_n$ 都不变。若在这些假设下有
$\sup_n B_n/(1+n)<\infty$，或仅有足够多环使逆数发散，便可排除平均谱为零的反例支。当前缺的是去掉远端权的质心上盖。已知带有 $\mu(\min(1,x^2))$ 因子的概率界会遗漏大部分抽样极靠中心、少数远样本承担二阶矩的情形。这里不能丢掉 (3) 中的相消，也不能把短长度近似直接换成点态正性。

[record]: ../../20261211-conformal-locality/ray/record.md
