# 支撑半径可增长的算符在真空上的比较

沿用[远壳得分 (1)–(5)](shell.md)的候选输入，特别 $w(b)=O(b^a)$，$a>1$。以[共同零面代数](screen.md#同一张零时面的代数识别)辨认各有界开片，真面单位取 $Z_s=e^{s\Delta} X(e^s\,\cdot)/A$ 和 $Z_{-\infty}=Q$。圆盘或方片都可经更大方片使用。这里只在算符范数下取有界片的并的完备化，未对全平面取正规同构。

设 $D_j$ 在本页表示半宽 $2^j$ 的零时方片，$j=0,1,\ldots$。取 $\sigma>1$。若
$$
              B=\sum_{j\ge0} B_j,\qquad
              B_j\in\mathcal M(D_j),\qquad
              \|B_j\|\le C_B 2^{-j\sigma} ,
$$
则对任意 $1<\rho<\min(a,p_*,2\alpha,\sigma)$ 和 $0<d\le1$ 有
$$
 \boxed{\qquad
      \|B\Omega_{\log d}\|
                  \le (1+C d^\omega)\|B\Omega_{-\infty}\|+C C_B d^\rho ,
            \qquad \omega>0 .
        \qquad}                                                     \tag{1}
$$
交换两个真空也成立。$C,\omega$ 只依赖所用幂及切线，允许算符列随 $d$ 变化。特别当 $B\Omega_{-\infty}=0$ 时，靠近短距固定点的实际真空波有严格大于一次的幂上盖。所比较的是范数，未将不同物理空间的两波直接相减。

## 截断真空时逐层计费

固定 $N$，取 $L=8\cdot 2^N$，$B^{(N)}=\sum_{j\le N} B_j$。把 $D_N$ 外仍在半宽 $L$ 以内的记录也包括在内，取该大方片边际的二次空间及其单位常向量 $\Omega_{s,L}$。依据[局部距离稿 (6)](bures.md#大盒得分和真实局部向量)，任取
$\rho<\nu<p<\min(2\alpha,p_*,\sigma)$ 且 $\nu<a$，有
$$
     \left|\|B\Omega_s\|-\|B^{(N)}\Omega_{s,L}\|\right|
         \le C C_B\left(2^{-N\sigma}+
                  \sum_{j\le N} 2^{-j\sigma}(2^j/L)^p\right)
                                \le C C_B L^{-p}.                   \tag{2}
$$
确实把每个 $B_j\Omega_{s,L}$ 分别读为全平面的片函数。该稿 (6) 的误差只看 $\|B_j\|$ 和其自身的支撑，亦适用于任意有界算子。对方片可用稍大的圆盘。最外几层若比例仅为常数，用普通范数上盖即可。此处对每层使用的是**同一个**大方片边际。$-\infty$ 一端同理。

## 大方片的微分

在 $Q$ 的片边际上取 $Z_s$ 的边际密度平方根 $f_s$。由[态导数](bures.md#态导数)得
$$
            \partial_s f_s=H_R f_s/2,\qquad R=e^s L .
$$
右侧按实际长度 $R$ 的方片再搬回固定坐标，因而作为乘法读数。$B^{(N)}$ 在本表示中固定。这里 $s\to-\infty$ 时 $f_s\to1$ 于二次空间，按[真面 Hellinger 距离 (3)](score.md#结论)，先对每个固定 $L$ 取极限。

置 $y(s)=\|B^{(N)} f_s\|$。当 $R\le1$，用[远壳得分 (1)](shell.md#远壳得分的高矩和有限底片对易子)，先截成 $H_{R,\delta}$，再移至 $B^{(N)}$ 左边。由各局部算子的对易子估计，几乎处处有
$$
 \begin{aligned}
       2|y'(s)|&\le \|B^{(N)}H_R f_s\|\\
        &\le C\delta^{-1}R^\nu y(s)
             +C C_B\delta^{-1}\sum_{j\le N}2^{-j\sigma}(2^j e^s)^\nu
             +C_m C_B \delta^{m/2-1} R^\nu\\
        &\le C\delta^{-1}R^\nu y(s)
             + C C_B\delta^{-1} e^{s\nu}
             + C_m C_B\delta^{m/2-1} R^\nu .
 \end{aligned}                                                       \tag{3}
$$
误差乘 $f_s$ 后的二次范数恰为 $Z_s$ 边际下的二次范数。这里未要求 $B^{(N)} f_s$ 的任何高矩。用固定 $L$ 作有限区间微分后，(3) 的系数允许送下端到 $-\infty$。

## 选取半径

固定 $\rho/p<\theta<1$，令 $L=8\cdot 2^N\asymp d^{-\theta}$。取 $\delta=d^\eta$，其中
$$
           0<\eta<\min\{\nu-\rho,(1-\theta)\nu\}.
$$
$d$ 充分小时，$s\le\log d$ 保证 $R\le1$。第一项的系数积分至多 $C d^{(1-\theta)\nu-\eta}=C d^\omega$，第二项的积分为 $O(C_B d^{\nu-\eta})$。再固定偶整数 $m$ 足够大，使 $(1-\theta)\nu+\eta(m/2-1)>\rho$。于是 (3) 双向积分或直接用 Gronwall 不等式，两端的 $y$ 均至多为另一端乘 $1+C d^\omega$ 再加 $C C_B d^\rho$。代 (2)，$p\theta>\rho$，即得 (1)。对不小的 $d$ 可放大常数。外片的实际半宽 $d L$ 仍趋零。
