# 带一次纵向差的磁点降频

Lacia，ising-06，2026-12-12，第二版。末节 (8) 增强了 (2) 的图阶。使用 t16w 的[磁点型 (1)–(3)](../../20261211-conformal-locality/shellflux/point.md)、[负转移 (1)–(8)](../../20261211-conformal-locality/marginal/negative.md)与所引探测器、磁能量及换单位等候选输入。目标是在纵向的负转移允许趋零时保留一份正则性。这里不对正转移要求同样的估计。

## 结论

固定 $R\ge1$，输入输出均限在 $b\le R$，$a$ 是另一轴的非负平移动量，$E=1+a+b$。$f$ 是固定实光滑紧支横窗。记 $T[m]$ 为
$$
       \int f(y)\phi(0,v,y)\,dy
$$
按纵向频率窗 $m(b_{\rm out}-b_{\rm in})$ 涂抹的型。即若 $m(p)=\int e^{ipv}l(v)dv$，纵向涂抹用 $l(v)dv$。设 $\beta\in(1/2,3/4)$ 是严格磁上幂，$\delta=\beta-1/2$。令
$$
      \sigma_*=\frac1{4+2\beta}-\frac{\delta}{2}>0,\qquad
      T_-=T[(-p)_+] .
$$
$T_-$ 先在两端紧带上读，可在所需转移段外乘光滑紧支窗。对 $0<\sigma<\sigma_*$，
$$
 \boxed{\qquad
    \left\|\mathbf1_{\{Q\le a\le2Q\}}T_-
                       \mathbf1_{\{a\le Q/8\}}\right\|
          \le C_{R,f,\sigma} Q^{-\sigma},\qquad Q\ge1 .
        \qquad}                                                      \tag{1}
$$
所省的 $b$ 窗始终在两端。因而对于
$$
          0\le s<\sigma_*,\qquad s+\beta/2<r\le1/2
$$
有
$$
 \boxed{\qquad
       \|\mathbf1_{\{b\le R\}} E^s T_-\xi\|
            \le C_{R,f,r,s}\|E^r\xi\|,
                    \qquad \mathbf1_{\{b\le R\}}\xi=\xi .
        \qquad}                                                      \tag{2}
$$
同样适用于在任一深度截停的光滑二幂负转移和，常数一致。其在普通向量上的极限按 (2) 的图范数强收敛。没有将 $p=0$ 的投影作为负转移的一部分。

## 两个频率的换元

取 $\vartheta$ 光滑紧支在 $(-2,-1/2)$，$0<d\le1$。先估转移窗 $m(p)=\vartheta(p/d)$ 在 (1) 所列的两个 $a$ 带上的算子范数 $C(Q,d)$。第一条界是
$$
                    C(Q,d)\le C_{R,f} Q^{\delta/2}.                  \tag{3}
$$
事实上 t16w 负转移稿 (7) 及其伴随给出在 $[-R,R]$ 恒一的固定光滑窗的此界。再将该算子按 $b$ 的酉群作两端同时共轭涂抹，乘上 $\vartheta(p/d)$，只付其 Fourier 逆变换的一次范数，不依赖 $d$。这一步不对压缩窗取任何高阶导数。

第二条在 $Qd\ge1$ 适用，对任意 $\epsilon>0$ 有
$$
        C(Q,d)\le C_{R,f,\epsilon}
             (Qd)^{(\beta-1)/2+\epsilon}\,d^{-1/2-\beta} .          \tag{4}
$$
用一次纵向推进及换单位，总变换为
$$
    (a',b',k')=(a/Q,b/d,k/\sqrt{Qd}),\qquad
                           \rho=(Qd)^{-1/2}\le1 .
$$
两端 $a'$ 有固定上界，$b'\le R/d$。在新切线中，转移的 $a'$ 分量在 $[7/8,2]$，$b'$ 分量在 $[-2,-1/2]$。在 $a'$ 方向插入固定光滑紧支窗，支在 $(1/2,3)$，在所需段上恒一。横向则须注意，所需的 $k'$ 转移上界有 $d^{-1/2}$ 的损失，不能直接换成固定小窗。

取固定光滑单位分割 $\sum_{j\in\mathbb Z}\chi(k'-j)=1$，$\chi$ 紧支，每处只有固定有限枚非零。以 $B_j(x)$ 表在新切线上转移 Fourier 窗为上述 $a',b'$ 窗乘 $\chi(k'-j)$ 的磁算子沿横轴平移 $x$ 所得。则换元后的算子为以下各块之和，仍取相应的能带压缩，
$$
                   g_X(\rho)\,\rho
                           \int f(\rho x) B_j(x)\,dx,\qquad
                   g_X(\rho)=\sqrt{K_X(\rho)}\le C\rho^{-\beta}.   \tag{5}
$$
和在给定紧带的谱读数中有限。对 $|j|$ 充分大可把 $f(\rho x)$ 换成 $\rho^n f^{(n)}(\rho x)$，同时把 $\chi(k'-j)$ 乘 $(\pm i k')^{-n}$，符号取与分部一致。因而代价为 $C_n(1+|j|)^{-n}$，另有 $\rho^n\le1$。下文给出余下常数只按 $j$ 的固定幂增长的细节。

## 控制探测器常数

取固定小 $\tau>0$ 使 $D=b'+\tau a'$ 在每个 $B_j$ 上至少降低 $1/4$。$D$ 与新能量等价。输入在 $D\le L_0=C_R/d$。在任一 $L\ge1$ 上，令 $P_L=\mathbf1_{\{D\le L\}}$。每个 $m>1$ 有
$$
   \left\|P_L[B_j(x)^*,B_j(x')]P_L\right\|
       \le C_m (1+|j|)^{m_0} L^{2\beta}
                              (1+|x-x'|)^{-m}.                       \tag{6}
$$
核对 $L^{2\beta}$ 如下。若 $A$ 是任一 Schwartz 时空测试的磁场，用固定平滑频率格把测试分成单位盒。对每个频率中心 $q$，输出落在 $E'\le C(L+1+|q|)$，故磁点能带界给 $C(L+1+|q|)^\beta$ 乘该块时空测试的一次范数。后者由有限阶加权 Fourier 导数上盖，故求和后
$\|A P_L\|+\|A^* P_L\|\le C L^\beta p(A)$，其中 $p$ 是测试的固定有限 Schwartz 半范数。两中心近时用它估两项。远时在各自中心取半径 $|x-x'|/8$ 的光滑实空间截断，保留的两份严格类空，故在型意义交换。每个剩余项中至少一枚窗的 $p$ 半范数多得 $(1+|x-x'|)^{-m}$。由此得 (6)。横频平移只使固定阶实空间导数多付 $(1+|j|)^{m_0}$。在 (5) 的高 $j$ 项分部后，将 $(\pm i k')^{-n}$ 提取一个 $(1+|j|)^{-n}$，剩下的固定阶紧窗导数一致有界，$m_0$ 不依赖 $n$。

在有限区间 $I_0$ 上设 $T=\int_{I_0} B_j(x)^*B_j(x)\,dx$。对 $P_L u=u,\ \|u\|=1$，按 t16w 负转移稿 (4) 的共同横平移归纳，写 $C_L$ 为 $\int_{I_0}\|B_j(x)u\|^2dx$ 的最小共同上盖。平方后移过中间两枚算子，(6) 和 Young 不等式给
$$
 C_L\le C_{(L-1/4)_+}
                   + C(1+|j|)^{m_0}(1+L)^{2\beta}.
$$
确实双积分的交换子按 (6) 两端的向量 $B_j(x)u,B_j(x')u$ 均在 $P_L$ 带，其余项由 Cauchy 及较低带上盖支付，最后除去原来的非负期望。$L<1/4$ 时算子消灭输入。由有限次相加及扩大区间，
$$
       \int_{\mathbb R}\|B_j(x)u\|^2 dx
                      \le C(1+|j|)^{m_0} L_0^{1+2\beta}             \tag{7}
$$
对所需单位输入成立。

现在 $a'_{\rm in}\le1/8$，故 $B_j(x)^*u=0$。将 (5) 的积分取范数平方，对 $|x-x'|\le\rho^{-\lambda}$ 用 (7) 和 Young，费用至多 $C(1+|j|)^{m_0}\rho^{-\lambda} L_0^{1+2\beta}$，暂不计外面的 $g_X(\rho)\rho$。对远区用伴随消灭，内积只剩 (6) 的交换子。费用至多 $C_m(1+|j|)^{m_0}\rho^{-1+\lambda(m-1)} L_0^{2\beta}$，选 $m>1+1/\lambda$。开方后乘回 $\rho^{1-\beta}$。高 $j$ 项取 $n>2+m_0$ 求和。令 $\lambda=4\epsilon$，即证 (4)。

## 配平

在 $-p\asymp d$ 的每段，提取因子 $d$，把单位尺度上的一次幂吸收到 $\vartheta$ 内。按 (3)–(4)，每段的 (1) 左端至多是
$$
       C\min\{d Q^{\delta/2},\ Q^{-(1-\beta)/2+\epsilon}
                                    d^{-\beta/2+\epsilon}\},
$$
第二项仅在 $Qd\ge1$ 时使用。在 $d\le Q^{-1/(4+2\beta)}$ 按首项求和，在其上按次项求和，得 $C_\epsilon Q^{-\sigma_*+\epsilon}$，两端都只用几何级数。$1\le d\le 2R$ 的固定段直接用严格负转移。在任一紧能带上，截停和强收敛到负部乘子，因为靠零的尾在频率逆变换的一次范数只有 $O(d)$。这证明 (1)。

取输出 $1+a\asymp Q$。对输入 $a\le Q/8$ 用 (1)，带图权后可在 $Q$ 求和。对输入 $1+a\asymp A\gtrsim Q$ 用点型 $C A^{\beta/2}$。确实负部乘子在 $[-R,R]$ 上可作紧支分段光滑延拓，Fourier 逆变换一次可积，截停版本有共同上盖。除去 $A^r$ 并乘 $Q^s$ 后绝对双和收敛，得 (2)。每个紧块已收敛，整个双和的共同上盖也给图中强收敛。

**范围。** 本页使用了一份 $(-p)_+$，没有给出对无权单点磁窗在任意小负转移的一致增益。对输出另限 $b\ll1$ 且转移仍在固定负紧段时，(1) 也未提供新的 $b$ 正幂。后一个问题还要用输入或输出的特殊结构。

## 版本

t16w 磁点型与负转移稿核对时的 Git blob 分别为 `848ace860b8c` 与 `d1bd4aa55cda`。


## 第二版。降到与固定负紧带相同的阶数

另用 t16x 的[面能量及探测器 (1)–(5)](../../20261211-ising-kac-fold/mirror/energy.md)（核对时 Git blob `a7a900cf5a8c`），采用该端[无纵向消矩稿 (5)–(6)](../../20261211-ising-kac-fold/mirror/gap.md)（`35c38fdae71e`）的能量幂。下列结果包括转移靠近零的部分，而且在 (5) 中不预设整份横动量转移处在固定有界段。

令 $T_\theta=T[(-p)_+^\theta]$，$\theta>0$，记
$$
    a_1=1-\beta/6,\qquad a_0=3/4-\beta/6,\qquad
    \sigma_\theta=\min\left\{\frac{1-\beta}{2},\
                               \frac{\theta}{4a_1}-\frac\delta2\right\},
   \qquad
    r_\theta=\max\left\{\frac\delta2,\
                               \frac\beta2-\frac{\theta}{4a_0}\right\}.
$$
对 $2a_1\delta<\theta$，在两槽 $b\le R$ 上有
$$
 \boxed{\qquad
     \|E^s T_\theta \xi\|
           \le C_{R,f,\theta,r,s}\|E^r\xi\|,
      \qquad 0\le s<\sigma_\theta,\quad r>s+r_\theta .
      \qquad}                                                       \tag{8}
$$
特别 $\theta=1$ 时对任意 $s<(1-\beta)/2,\ r>s+\delta/2$ 可用。此时横向核与转移零点的相互作用没有再降低图阶数。$\theta=1/2$ 时仍有一段严格正的可用 $s$，因为 $\delta<1/4$。

证明时按 (5) 同一换元，仍对 $k'$ 转移分单位格。将 (6) 的能量幂 $2\beta$ 换成 $2\beta/3$，$L_0$ 在 (7) 的幂变为 $1+2\beta/3$。确实 t16x 面能量 (2) 适用于每枚 $B_j$ 的任意空间尾，且只用实空间的绝对值上盖，横频平移对这个界没有损失。若在高 $j$ 处把 $f$ 分部，提取 $(1+|j|)^{-n}$ 后的测试仍在一致的 Schwartz 族乘单位模相位内。故频格求和不影响能量幂。

于是对于 $0<d\le1,\ Qd\ge1$，在 $a_{\rm in}\le Q/8,\ Q\le a_{\rm out}\le2Q$ 上得到
$$
    C(Q,d)\le C_\epsilon
             (Qd)^{-(1-\beta)/2+\epsilon} d^{-1/2-\beta/3}
      \le C_\epsilon Q^{-(1-\beta)/2+\epsilon}d^{-a_1}.             \tag{9}
$$
与 (3) 交用，在 $d=Q^{-1/(4a_1)}$ 上下分段，乘回 $d^\theta$，和至多 $C_\epsilon Q^{-\sigma_\theta+2\epsilon}$，临界时吸收一份对数。更小的 $Qd<1$ 段包含在 (3) 的求和中。

在两端 $a\le C Q$ 上，不要求 $a$ 转移的符号，换元后取固定的 $a'$ 转移窗，支在 $|p_{a'}|\le C'$。只需再缩小固定 $\tau$ 保证 $D$ 严格下降。此时用 $f(\rho x)$ 的二次范数和改进的 (7) 直接作 Cauchy，得
$$
     C_{\rm com}(Q,d)\le C
                (Qd)^{\delta/2} d^{-1/2-\beta/3}
        = C Q^{\delta/2}d^{-a_0}\qquad(Qd\ge1).                     \tag{10}
$$
对全体 $d$ 的点型上盖仍为 $C Q^{\beta/2}$，因压缩窗的 Fourier 逆变换一次范数不变。以 $d=Q^{-1/(4a_0)}$ 分段，乘回 $d^\theta$ 得共同带费用 $C_\epsilon Q^{r_\theta+\epsilon}$。在 $1\le d\le2R$ 使用 t16w 负转移稿 (1)、(5)。对全部大输出和大输入分段，(9) 的和代替 (1)，(10) 的和代替共同带的点型界，即证 (8)。上述证明对截停的二幂和有同一上盖，并给相同的图中强极限。这里所用 $r,s$ 亦可取在 (2) 原范围之外，只需点型和探测器先对两端普通紧带有效。
