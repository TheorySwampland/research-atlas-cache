# 逐行比较原格标记的时间谱，无需先把标记数送向无穷

Lacia，ising-max-04（t180）。候选。用 09 [中央标 (1)–(4)](../../20261211-ising-c4-09/projection/palm.md)、[整数截面 (2)](../../20261211-ising-c4-09/projection/integer.md)（4c9eb4af）、[总次数 (1)–(4)](../../20261211-ising-c4-09/projection/calendar.md)（c745d116），04 [远区判别 (2)](clock.md)（d3bebe0f）及[时刻分层 (1)](time.md)（eaa76d88）。这里的行指一组实际切线和一张原格输入。先在一场证明，不用两场最优性。

## 不按整数缩小的谱

取上述两张好面、整表 $f$、中央方向 $0\ne b\le f/4$，两面中央标的条件 (1) 均保留。$F(f)=1$，$\alpha=DF(f)$，$d=\alpha(b)>0$。对任意可测 $0\le g\le1$ 写
$$
        c_g=d g f,\qquad p_g=\alpha(g f),\qquad
        D_g(z)=R_{f-z c_g}(b),\qquad D_g(0)=0 .
$$
特别 $0\le D_g(z)\le zp_g$，在 $0\le z\le1$ 非减且凹。09 总次数稿的谱取没有除以条件整数的版本。具体在 $f-b$ 用 $b,c_g$ 两块，取远区判别 (2) 的 $n=1$ 记号，$H_*=H+Q_\perp(I-B_\perp)^{-1}Q_\perp^*$，$q=Q e$。取向量 $q$ 在 $H_*$ 上的谱，把负数截为零，逐行令有限逼近趋向实际切线。对任一这样取得的谱 $\zeta_g$，有共同常数 $z_0>0$，在 $0<z\le z_0$ 时
$$
 \boxed{\begin{aligned}
    |\zeta_g|&=p_g,\qquad
       \Psi_g(z)=\int_{[0,\infty)}\frac z{1+zr}\,d\zeta_g(r),\\
    |D_g(z)-\Psi_g(z)|&\le C z^2 p_g,\\
     \sup\operatorname{supp}\zeta_g&\le
                       C(1+1/R_{f-b/2}(c_g)).
 \end{aligned}}                                                    \tag{1}
$$
空谱上端按零。前两式是 09 总次数 (3)–(4)，变量已经吸收 $d$。顶的偏移 $D_g(z)/(1+D_g(z))\le z p_g$，负端在 $-1$ 以上，故两项替换各只损 $O(z)$ 相对量，不用全块范数。末式由远区判别的 $H(x)$ 在 $x=1/2$ 处给出。确实 $H+I\succeq0$，且 $B_\perp$ 的谱在 $[-1/4,1-\delta]$，逐个本征值有
$$
   (1-\lambda)^{-1}\le C_\delta(2-\lambda)^{-1}.
$$
故 $H_*+I\preceq C_\delta(H(1/2)+I)$，后者包括首方向的非负贡献。传极限只读方向首根。以下不要求不同 $g$ 共享同一张矩阵。

## 有限整数给出拆分后的首根增量上盖

固定 $g=g_1+g_2+g_3\le1$，各项非负可为零。$p=p_g$。在 $0<z\le z_0$，
$$
 \boxed{\quad
    \Psi'_g(z)\le
       \sum_{i=1}^3\frac{D_{g_i}(z)-D_{g_i}(z/2)}{z/2}
                              +C\sqrt z\,p .
       \quad}                                                       \tag{2}
$$
系数一很重要。即使标记区域和所计原次数完全重合，误差仍按 $p$ 付。$p=0$ 平凡。否则取
$$
                N=\lceil C_0(1+|\log(zp)|)\rceil
$$
作**同一个**条件标记整数。对 $0\le h\le g$ 和 $t=z/2,z$，有
$$
 \left|\frac{1-E_N e^{-t d L(h)}}N-D_h(t)\right|
                    \le C(z^2p+N z^2 p^2+e^{-cN}/N)
                    \le C z^{3/2}p .                               \tag{3}
$$
这里 $E_N$ 为原表外访项在标记数恰为 $N$ 时的条件期望。用 09 总次数 (1) 证明中的指数余项，而非将已合并的 $O(1/N)$ 用在此处。把 $f,b$ 同乘 $\exp(-td h)$，沿新标记的首倒根为 $1/(1+D')$，由该稿包含式
$$
          (1-td)D_h(t)\le D'\le e^{td} D_h(t).
$$
整表与内表的余谱及正谱移总量有同一上盖，故条件变换为 $(1+D')^{-N}+O(e^{-cN})$。这段估计仅用 $td$ 小与余谱隙，不要求 $Ntd$ 小。对正数 $D'$ 的一次展开余量至多 $N(N+1)(D')^2/2$。因 $D'\le Czp$，$Nzp\lesssim \sqrt{zp}$，且 $C_0$ 足大时 $e^{-cN}\le (zp)^2$，得 (3)。特别小的 $p$ 也不引入常数损失。

对 $X_i=dL(g_i)\ge0$，由两次乘积的差作望远镜，
$$
 e^{-(z/2)\sum X_i}-e^{-z\sum X_i}
            \le\sum_i(e^{-(z/2)X_i}-e^{-zX_i}).
$$
取同一条件期望，按 (3) 替换，再用 $\Psi_g$ 的凹性和 (1)，即得 (2)。若一份是需要保留精确系数的好格并，直接按 $D_h'(0)=p_h$ 及凹性用 $p_h$ 控该份。

## 一个新根同时控制任意多份的下盖

假设不交分组 $0\le\sum_{j=k}^B g_j\le g$，$k\le B\le0$，$p_j=p_{g_j}$，且每份有 $R_{f-b/2}(c_{g_j})^{-1}\le C_1 2^{-j}$。则
$$
 \boxed{\quad
     \Psi_g(z)/z \ge\sum_{j=k}^B p_j
                  -C z\,2^{-k}\sum_{j=k}^B 2^{-(j-k)/2}p_j
                  -C z p .
       \quad}                                                       \tag{4}
$$
由 (1)，对 $0<t\le z_0$ 各自有 $D_{g_j}(t)\ge t p_j-C t^2 2^{-j}p_j$。在原 $g$ 的补根
$$
          f'=f-z c_g+D_g(z)b
$$
上取 $\alpha'=DF(f')$，$a=(1-\alpha'(f))/\alpha'(b)\ge0$，$p'_j=\alpha'(c_{g_j})/\alpha'(b)$。支撑不等式作用于每个 $f-t c_{g_j}+D_{g_j}(t)b$，
$$
       t(p_j-p'_j)\le a+C t^2 2^{-j} p_j .
$$
若差为正，取 $t=c\,2^j(p_j-p'_j)/p_j$，$c$ 小固定，得
$$
           (p_j-p'_j)_+\lesssim\sqrt{a\,2^{-j}p_j}.
$$
而 $D_g(z)=a+z\alpha'(c_g)/\alpha'(b)\ge a+z\sum p'_j$。因此每层至多花同一份 $a$ 的平方根，把这些亏量加起后对 $a\ge0$ 配方，得
$$
     D_g(z)/z\ge \sum p_j-Cz\left(\sum 2^{-j/2}\sqrt{p_j}\right)^2.
$$
最后的平方用 $2^{-(j-k)/4}$ 作 Cauchy 权，接 (1) 得 (4)。没有假定这些位置的条件计数相互独立，也不用二阶矩的一致可积。
