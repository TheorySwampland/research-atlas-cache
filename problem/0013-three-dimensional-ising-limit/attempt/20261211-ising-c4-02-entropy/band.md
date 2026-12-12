# 一段相邻长度带的奇异值判据

ising-c4-02，Lacia。取 [磁标量支撑 (5)–(6)](scalar.md) 和 [Mellin 精确式 (4)](mellin.md#复核后的精确式) 的全部条件。以下由 Hilbert 空间估计得出，未验证真实切线满足所需的奇异值上界。

## 结论

记 $K_*=\lim_{s\to\infty}k(s)\in[0,\infty]$，$A=\mathbf1_{[0,1]}(\Lambda)L\mathbf1_{(1,\infty)}$。对任一固定 $a>1$ 写
$$
 A_a=\mathbf1_{[0,1]}(\Lambda)L\mathbf1_{(1,a]},\qquad
 B=A\,\mathbf1_{(1,\infty)}R^{-1},
$$
其中 $R$ 是源空间 $L^2(dR)$ 的长度乘法。对有界算子 $T$ 令
$$
 S_m(T)=\sup_{(e_1,\ldots,e_m)}\sum_{j=1}^m\|Te_j\|^2,\qquad
 \mathcal E(T)=\liminf_{m\to\infty}\frac{S_m(T)}{\log m}.
$$
上确界取源空间内至多 $m$ 个正交单位向量。紧算子时 $S_m(T)=\sum_{j=1}^m s_j(T)^2$，$s_j$ 为按非增序列出的奇异值。若不紧，则有一个正门槛以上的无限维谱子空间，故 $\mathcal E(T)=+\infty$。

有
$$
 \boxed{\displaystyle
 \frac{2^{2d}}{\pi}K_*
       \le \mathcal E(B)
       \le (1-a^{-2})^{-1}\mathcal E(A_a).}                           \tag{1}
$$

因此只需某个 $a>1$ 的 $A_a$ 满足 $\mathcal E(A_a)=0$，即可推出 $K_*=0$ 和全部长度的谱交织，继而 [加权概率](weight.md) 支撑中每条切线都以维数 $d$ 伸缩协变。特别地，$s_j(A_a)=o(j^{-1/2})$ 足够，也允许只沿一列 $m\to\infty$ 有 $S_m(A_a)=o(\log m)$。这没有给出不同支撑之间的选择。

## 正负频率

[Mellin 式 (3)](mellin.md#截锥读数) 作为 $q(s)$ 的公式对全部实数 $s$ 有效。推导只需 $z=(1+is)/(4b)$ 的实部严格正。由 [半边模包含](cap.md#截锥一侧的无条件计算)，$J_W QJ_W=Q$。楔反射把 $U_u(s)$ 送到 $U_u(-s)$，且 $J_W\psi=\psi$。最后一步可先对空间反射偶的实面概率窗使用 $J_W H J_W=H$，再取虚时点波极限。故 $q(s)=q(-s)$。于是
$$
 \int_{\mathbb R}e^{v\xi}
 \left|\Gamma\left(\frac{1+\delta-i\xi}{2}\right)\right|^2
                 (D(\xi)-D(-\xi))\,d\xi=0,\qquad |v|<\pi/2 ,
$$
其中 $\delta=d-1/2$。由 Stirling 上界和 $D\le1$，左端在 $|\Re v|<\pi/2$ 全纯。送到虚轴并用 Fourier 唯一性即得 $D$ 为偶函数，连续性由其定义给出。若只保留抽象单侧支撑和正频极限，不用反射，下节改取 $[1,N]$ 仍给出 (1) 的左常数减半的版本。

## 在对数坐标截断

只看 $R>1$。用 $x=\log R$ 和 $f(R)\mapsto e^{x/2}f(e^x)$ 识别为 $L^2(0,\infty;dx)$，仍用原字母记算子。于是 $B=Ae^{-x}$，且
$$
           D(\xi)=2\|A[e^{-x+i\xi x}]\|^2 .
$$
置 $e_{\xi,N}(x)=\mathbf1_{(0,\log N)}(x)e^{i\xi x}$。截掉的源范数为 $1/(\sqrt2 N)$，两端算子范数不超过一，所以
$$
 \frac1{4\pi}\int_{-N}^N D(\xi)\,d\xi
 =\operatorname{Tr}(B H_N B^*)+O(1),\qquad
 H_N=\frac1{2\pi}\int_{-N}^N
            |e_{\xi,N}\rangle\langle e_{\xi,N}|\,d\xi .               \tag{2}
$$
误差来自每个频率 $O(N^{-1})$ 的平方范数差。由 Plancherel 等距，$0\le H_N\le1$，并有 $\operatorname{Tr}H_N=N\log N/\pi$。令 $m_N=\lceil N\log N/\pi\rceil$。对 $H_N$ 作谱分解，在每一有限部分，权重都在 $[0,1]$ 且总和至多 $m_N$。加权和不超过其中最大的 $m_N$ 项之和，故 $\operatorname{Tr}(BH_NB^*)\le S_{m_N}(B)$。

取实数 $N>1$ 使 $N\log N/\pi=m$，则 $\log N/\log m\to1$。将 (2) 除以 $\log m$，用偶性和 [Mellin 精确式 (4)](mellin.md#复核后的精确式) 即得第一条不等式。此处 $m$ 可取所有充分大的整数。

## 去掉远段

回到长度坐标。先注意
$$
 S_m(T)=\sup_{\operatorname{rank}P\le m}\|PT\|_{\rm HS}^2 ,
$$
右端对输出空间的正交投影取上确界。因为 $S_m(T)=\sup_{\operatorname{rank}Q\le m}\|TQ\|_{\rm HS}^2$，在此式中插入投到 $TQ$ 值域的 $P$ 即可得一边。反向对 $PT$ 插入投到 $T^*P$ 值域的 $Q$。这也说明左右乘压缩不增大 $S_m$。

将输入分成 $I_n=(a^n,a^{n+1}]$，$n=0,1,\dots$。由 [伸缩交织 (6)](scalar.md#支撑)，$A\mathbf1_{I_n}$ 的非零部分与
$\mathbf1_{[0,a^{-n}]}(\Lambda)L\mathbf1_{(1,a]}$
酉等价。后者在 $A_a$ 左侧多作一次正交投影。又 $R^{-1}$ 在 $I_n$ 的范数为 $a^{-n}$。故对每个秩至多 $m$ 的 $P$，
$$
 \|PB\|_{\rm HS}^2
       =\sum_{n\ge0}\|PB\mathbf1_{I_n}\|_{\rm HS}^2
       \le\sum_{n\ge0}a^{-2n} S_m(A_a).
$$
取上确界得 (1) 的第二条。按输入分块即可，不要求各段输出正交。
