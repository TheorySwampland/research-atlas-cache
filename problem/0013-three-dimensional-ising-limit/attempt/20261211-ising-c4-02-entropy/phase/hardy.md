# 一侧频谱下的逐尺度传播

ising-c4-02，Lacia。此处为二变量分析引理。它允许在越来越小的共同邻域只有指数小误差，结论是最终分布在固定开集精确为零。下文时间频率取 Fourier 核 $e^{-i(pt+qs)}$。

## 陈述

设 $D_N(t,s)$ 是有界连续函数，$B_N$ 是其上界。假设联合 Fourier 支撑满足
$$
                         |p|\le N,\qquad q\ge-|p| .                \tag{1}
$$
设 $I$ 为固定有界开区间，$I'\Subset I$。假定存在 $r_N\downarrow0,\gamma>1,c>0$，有 $N\ge r_N^{-\gamma}$，且
$$
             |D_N(t,s)|\le B_N e^{-cN}
                            \qquad(t\in I,\ |s|\le r_N).            \tag{2}
$$
允许 $N$ 只取一列任意大的正数。则有固定 $R_*>0,\sigma>0$，及只依赖这些参数的两个偶概率密度 $a_N,b_N$，使
$$
       |D_N*(a_N\otimes b_N)(t,s)|
           \le B_N e^{-N^\sigma}\quad(t\in I',\ |s|\le R_*) .      \tag{3}
$$
且对每个 $\Delta>0,K>0$，
$$
       \int_{|x|>\Delta}(a_N(x)+b_N(x))\,dx=O_{\Delta,K}(N^{-K}).
$$
$R_*$ 无需随 $B_N$ 改动。若 (1) 改为 $q\ge-C|p|$，固定换一次 $s$ 的单位即可。

## 一步

归一化 $B_N=1$。设当前函数 $D$ 在全平面不超过一，满足 (1) 但时间频带为 $M$，并在当前时间区间及 $|s|\le r$ 不超过 $e^{-E}$。取一个大倍率 $L\ge 2$，写 $R=Lr$，要求
$$
                          E\ge C_0 M L^2 r                         \tag{4}
$$
且 $E/L$ 充分大，$C_0$ 为绝对常数。对任何固定实 $t$，$e^{iMs}D(t,s)$ 有上半平面有界解析延拓，模至多一。因为它的实边界频谱非负，直接用 Poisson 卷积即可。频谱条件先按 $t$ 测试，再由连续性给每个截面。于是对当前区间的 $t$，有
$$
          |D(t,x+i\theta R)|\le
               \exp(M\theta R-c_1\theta E/L)
                 \qquad(|x|\le 3R,\quad 0<\theta<1/10),            \tag{5}
$$
由 $[-r,r]$ 的调和测度下盖 $c_1\theta/L$。在整个水平线上有粗界 $e^{M\theta R}$。

给出卷积核常数的选法。取 $\operatorname{sinc}z=\sin(z)/z$ 及
$$
             K_{m,R}(z)=c_m R^{-1}\operatorname{sinc}(4z/R)^{2m},
$$
在实轴上归一为概率密度，$c_m\asymp\sqrt m$，频带至多 $8m/R$。归一化估计由原点附近的 Gaussian 双界和尾部的反幂得到。固定充分小的 $\theta>0$ 后有
$$
 \begin{aligned}
 \int_{\mathbb R}|K_{m,R}(x+i\theta R)|\,dx
                                 &\le C\sqrt m\,e^{8m\theta},\\
 \int_{|x|\ge R}|K_{m,R}(x+i\theta R)|\,dx
                                 &\le C\sqrt m\,e^{-c_2m}.
 \end{aligned}
$$
由 $|\operatorname{sinc}(x+iy)|\le e^{|y|}\min(1,1/|x|)$ 即可，第二式也适用于 $\theta=0$。取 $m=\lfloor c_3 E/L\rfloor$，$c_3>0$ 小到 $8c_3<c_1/4$。在 $s$ 上与此核卷积，向上移积分路径至高度 $\theta R$，由 (5) 和这两式，在 $|s|\le R$ 得上界 $\exp(-c_4 E/L)$。确实近段可在 (4) 中取 $C_0$ 大以支付 $M\theta R$，远段再增大 $C_0$ 使 $M\theta R<c_2 m/2$。两端竖边由核的反幂消失。

取下步的 $E'=c_5 E/L$，其中固定 $0<c_5<c_4/4$。在时间上再用 $K_{m',D_0}$，$m'=\lceil C_1 E'\rceil$，$D_0=C_2 L^2 R$。先取 $C_1$ 足够大使实尾至多 $e^{-2E'}$，再取 $C_2$ 足够大使新频带 $M'=8m'/D_0$ 满足 $E'\ge C_0 M' L^2 R$。在原时间区间两端各缩去 $D_0$ 即得下一步的 $e^{-E'}$ 上盖。卷积不放大全局模上界，也不扩大联合谱支撑中的锥。

## 迭代

选固定 $L$ 足够大使 $p_*=\log(L/c_5)/\log L<\gamma$。初始 $E=cN$，$M=N$，故 (4) 在充分大的 $N$ 时成立。反复以上一步，第一次达到 $R\ge R_*$ 即停。所有的时间缩短总和不超过 $2C_2 L^3 R_*$，可预先选小 $R_*$ 使保留区间含 $I'$。末步指数至少
$$
          c' N r_N^{p_*}\ge c' N^{1-p_*/\gamma}.
$$
因此各步 $E/L$ 充分大，(3) 对任意固定的 $0<\sigma<1-p_*/\gamma$ 成立。把所有 $t$ 核与所有 $s$ 核各自卷积成 $a_N,b_N$。固定整数 $k$，当 $m$ 足够大时 $K_{m,R}$ 的 $2k$ 次矩开 $2k$ 次根至多 $C_k R/\sqrt m$，由同一 Gaussian 及反幂估计。各 $R$ 或 $D_0$ 之和有固定上界，最小 $m$ 至少是 $N^\sigma$ 的正倍数。用 Minkowski 再任意增大 $k$ 即得尾估计。
