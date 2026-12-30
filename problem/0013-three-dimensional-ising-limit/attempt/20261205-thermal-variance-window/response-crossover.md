# 高温磁化差分首次下降的场强

取三维最近邻 Ising 模型的无限体积均匀磁化 $m_\beta(h)$，$h$ 是进入 Gibbs 指数的正场。固定 $\beta<\beta_c$，定义
$$
 f(h)=m_\beta(h)/h,\qquad \Delta(h)=f(h)-f(2h),\qquad
 Q(h)=\Delta(2h)/\Delta(h),\qquad H_q=\inf\{h>0:Q(h)\le q\}.
$$

特别地，$H_1$ 是后一次磁化率差分首次不大于前一次时的场强。写 $t=\beta_c-\beta$、$r=\lceil\xi_{\exp}\rceil$、$\chi=m'_\beta(0)$、$u_r=\sum_{Q_r}G_c$、$D=-m_\beta'''(0)$、$D_6=m_\beta^{(5)}(0)$。沿用 $z=\chi/u_r$、$g=D/(r^3\chi^2)$、$A=gz^2$、$h_0=\sqrt\chi/(r^{3/2}u_r)$、$\ell(x)=1+\log_+(1/x)$。$z,g$ 在近临界区间有共同上界。[符号和六点积分的估计](cubic-response.md)

**结论。** 在尚待排除的 $p_*=\liminf_{n\to\infty}[-\log G_c(ne_1)/\log n]=3/2$ 分支上，对每个固定 $2^{-2/3}<q<4$ 有
$$
                         H_q=t^{3/2+o(1)}.                            \tag{1}
$$
取 $q=1$，$\liminf H_1/h_0<\infty$ 与 $\limsup A>0$ 等价，从而足以推出临界非高斯子列。若 $q_c(n)\asymp n^{-3/2}(\log n)^a$、$a\ge0$，则在**每个**充分近临界的高温态，$H_1/h_0\le C(\log r)^{18a+3}$。在这个分支内，原模型一定有差分从增大转为减小的读数。还需把首次出现的场强压到 $h_0$ 的固定倍数。

## 从固定场强开始逐次加倍

$1/2\le Q(h)\le4$。上界和 $\Delta(h)>0$ 由 Lee–Yang 乘积给出。下界等价于 $3m_\beta(2h)\ge2m_\beta(h)+m_\beta(4h)$，正是 GHS 凹性。又 $Q(0+)=4$，$Q(+\infty)=1/2$，分别用高温零场展开和 $m_\beta(+\infty)=1$。因此 $1/2<q<4$ 时 $H_q$ 有限，连续性给 $Q(H_q)=q$。这里无需假定 $Q$ 单调。

记 $B=1+\sum_xG_\beta(x)^2$。Aizenman–Fernández 的原模型微分不等式给
$$
 f(h)\le CB h^{-2/3}\quad(0<h\le1).
                                                                    \tag{2}
$$
为确定适用区间，若 $f(h)\le C_0 B$ 则结论直接成立。否则由 GHS，$f(s)\ge f(h)>C_0B$ 对所有 $0<s\le h$ 成立。此时原文 (1.15) 中 $Q_{\rm AF}\bar B_0$ 由 $C B\tanh(s)/m_\beta(s)\le C/C_0$ 上盖。取 $C_0$ 足够大，得到 $-\partial_s m'_\beta(s)\ge c s\,m'_\beta(s)^4/B^3$。第一次积分给 $m'_\beta(s)\le CBs^{-2/3}$，第二次给 (2)。常数对 $\beta$ 在临界左邻域一致。[Aizenman–Fernández，式 (1.15)、(2.2)–(2.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=8)

在 $h_0$ 处，前文三场强证明的第一次差分满足 $\Delta(h_0)\ge c\chi A$。取 $N\ge1$，$2^N h_0\le1$。真实磁化在整段场强上有
$$
 \prod_{j=0}^{N-1}Q(2^j h_0)
   =\frac{\Delta(2^N h_0)}{\Delta(h_0)}
   \le K_\beta 2^{-2N/3},\qquad
 K_\beta=\max\{2,CBh_0^{-2/3}/(\chi A)\}.                           \tag{3}
$$
分子用 $\Delta\le f$ 和 (2)。于是只要 $(2^{2/3}q)^N>K_\beta$，这列读数中就有一次 $Q<q$。这给每个充分近临界温度的实际场强上界
$$
 H_q\le C_q h_0 K_\beta^{\,1/\log_2(2^{2/3}q)}
                                                                    \tag{4}
$$
当右端足够小时成立。在正则对数分支，写 $l=\log r$。已有 $B\lesssim l^{2a+1}$、$z\gtrsim l^{-2a}$、$A\gtrsim z^4/l$，而 $h_0^{-2/3}/\chi=r\,u_r^{-2/3}z^{-4/3}\asymp l^{-2a/3}z^{-4/3}$。故 $K_\beta\lesssim l^{12a+2}$。在 (4) 取 $q=1$ 即得开头的对数幂上界。[对数分支的真实反泡图下界，式 (8a)](cubic-response.md)

(3) 还能计数。在 $0\le\sigma<2/3$ 时令 $P_N$ 为 $0\le j<N$ 中 $Q(2^j h_0)\le2^{-\sigma}$ 的比例。用每一项 $Q\ge1/2$ 得
$$
 P_N\ge \frac{2/3-\sigma-\log_2 K_\beta/N}{1-\sigma}.                \tag{5}
$$
例如在正则对数分支，若 $\log\log r=o(N)$ 且 $2^N h_0\le1$，至少 $2/3-o(1)$ 的场强步有 $\Delta(2h)\le\Delta(h)$。同一温度的读数能连续跨越这些场强，每个比值都用未作截断的齐次磁化。

## 首次下降与匹配场

在 $p_*=3/2$ 下已有 $\chi=t^{-1+o(1)}$、$r=t^{-2/3+o(1)}$、$u_r=r^{3/2+o(1)}$、$B=t^{o(1)}$，故 $h_0=t^{3/2+o(1)}$。仓内零动量反泡图下界 $D\gtrsim\chi^4/B$ 与这些幂次合用，对每个 $\epsilon>0$ 给出 $A\gtrsim_\epsilon t^\epsilon$，另有 $A\le C$。于是 $\log K_\beta=o(\log(1/t))$。由 (4)，对每个固定 $\epsilon>0$，$H_q\le t^{3/2-\epsilon}$ 于充分小 $t$。反向，前文 (1) 对任意 $h>0$ 给
$$
 4-Q(h)\le C(h/h_0)^2 z^2\sqrt g\,\ell(g)^{3/2},\qquad
 H_q/h_0\ge \frac{c_q}{z\,g^{1/4}\ell(g)^{3/4}}.                    \tag{6}
$$
分母有共同上界，故 (1) 成立。若沿任一列温度 $A\to0$，分母的平方至多 $C\sqrt A\,\ell(A)^{3/2}\to0$，所以 $H_q/h_0\to\infty$。[温度、相关长度与幂边际](ATTEMPT.md) · [仓内反泡图的高温极限](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L196-L205)

对 $q=1$ 还有逆向估计，无需任何临界指数假设。若 $H_1>2^N h_0$，则前 $N$ 步的 $\Delta$ 单调增加，其和至少为 $N\Delta(h_0)\ge cN\chi A$。望远镜求和至多为 $\chi$。因此 $H_1/h_0\le 2^{1+C/A}$。与 (6) 合用，即得开头的子列等价判据。它用到穿过固定阈值 1 的**首个场强**，与只知某个依温度增大的场上已有非线性之间还有定量区别。

## 非线性区内的差分指数

温差为 $t$ 时，由 GKS 与 GHS，
$$
 0\le\partial_\beta m_\beta(h)\le6m_\beta(h)m'_\beta(h)
                  \le 6m_\beta(h)^2/h .
$$
前一上界逐边展开与单自旋的协方差，用三阶截断关联非正，再对平移求和，导数固定无量纲场 $h$。对倒数积分，得 $f(h)\ge[f_c(h)^{-1}+6t]^{-1}$，其中 $f_c(h)=m_c(h)/h$。临界均场下界 $m_c(h)\ge c h^{1/3}$ 因此给 $f(h)\ge c h^{-2/3}$ 于 $t^{3/2}\le h\le h_*$，$h_*>0$ 为小的绝对常数。[临界磁化下界，式 (1.10)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=4)

取 $n=\lceil(3/2)\log_2(C_1 B)\rceil$，$C_1$ 充分大。若 $2^n t^{3/2}\le h\le h_*$，令 $s=h/2^n$。上下界给 $f(s)\ge2f(h)$。由 $Q\ge1/2$，有 $f(s)-f(h)\le 2^{n+1}\Delta(h)$，故
$$
 c B^{-1/2}h^{-2/3}\le\Delta(h)\le C B h^{-2/3}.                    \tag{7}
$$
对于两端都在上述区间的任意倍增段 $[h,2^Nh]$，这证明
$$
 \left|\frac1N\sum_{j=0}^{N-1}\log_2 Q(2^j h)+\frac23\right|
       \le \frac{C\log(2B)}{N}.                                      \tag{8}
$$
凡是 $N/\log(2B)\to\infty$ 的这类区间，三场强比值的几何平均均趋于 $2^{-2/3}$。它只用同温实场数据，不要求临界等温线有正则变化振幅。

## 在由四阶响应确定的单个场强上

另取 $h_b=\sqrt{6\chi/D}=h_0\sqrt{6/A}$。在这个确定的场强上有
$$
 4-Q(h_b)\ \ge\ \frac{c}{1+\chi D_6/D^2}\
             \ge\ c'\frac{\sqrt g}{\ell(g)^{3/2}}.                   \tag{9}
$$
沿用有限盒 Lee–Yang 零点按线性磁化率加权的概率 $\mu$，$T=h_b^2/\alpha_j^2$，场强先用该盒每站的 $\chi,D$ 确定。此时 $E_\mu T=1$、$M=E_\mu T^2=3\chi D_6/(10D^2)\ge1$。令 $d(T)=3T/[(1+T)(1+4T)]$、$k(T)=d(T)T/(1+16T)$，则 $4-Q=60E k/E d$、$k\ge d^2/12$。在 $T\le1$ 上 $k\ge cT^2$，在 $T\ge1$ 上 $k\ge c/T$。若 $E[T;T\le1]\ge1/2$，则 $Ek\ge c$。另一种情形用 Hölder，
$$
 1/2\le E[T;T\ge1]\le E[T^{-1};T\ge1]^{1/3}M^{2/3},
$$
故 $Ek\ge c/M^2$。再用 $Ed\le\sqrt{12Ek}$，得到 (9) 首步。有限盒的 $\chi,D,D_6$ 及正场磁化各有热力学极限。固定高温且 $h_b>0$，场强随盒微调可用磁化关于场的单调性和连续性夹逼。第二步用前文六点积分上界。在正则对数分支，$g\gtrsim z^2/\log r$，从而 (9) 至少给
$$
         4-Q(h_b)\gtrsim
     \frac{z}{\sqrt{\log r}\,[1+\log\log r]^{3/2}}.                  \tag{10}
$$
若此处的差距仍趋零，还能确定实际零点权重的去向。设 $d\nu=T\,d\mu$ 为四阶响应的权重，则
$$
 L(h_b)=1-f(h_b)/\chi=E_\mu[T/(1+T)]=E_\nu[1/(1+T)],\qquad
 L(h_b)^2\le(4/3)E_\mu d\le(4/15)(4-Q).
$$
第一界由 $[T/(1+T)]^2/d\le4T/3$ 和 Cauchy–Schwarz 得到，第二界用前文 $4-Q\ge5Ed$。所以若 $Q(h_b)\to4$，每个固定 $K>1$ 都有 $\mu(T\ge1/K)\to0$、$\nu(T\le K)\to0$。可按每个温度先取有限盒上极限表述这两句。线性响应与四阶响应必须由场强相差发散倍数的零点承担。即使 (9) 给出常数，$h_b/h_0$ 在 $A\to0$ 时仍发散。(6) 保留了把读数传回临界分离四点所需的场强单位。
