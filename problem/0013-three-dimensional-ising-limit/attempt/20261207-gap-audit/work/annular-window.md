# 泡图在短尺度带内增长时的原格四端下界

考虑三维最近邻零场临界 Ising 无限自由态。置 $R_j=2^j$、$q(r)=G(0,re_1)$、$b_j=\sum_{Q_{R_j}}G(0,x)^2$、$h_j=R_j^{-3}\sum_{Q_{R_j}}G(0,x)$、$w_j=R_j^{3/2}q(R_j)$。对负四阶累积量取如下最弱值
\[
 d_j=\inf_{x_1,\dots,x_4\,\in Q_{R_j/64}}
       \frac{-U_4(x_1,x_2,x_3,x_4)}{h_j^2}.
\]
取整后允许端点重合。对足够大的 $j$，这个下界同时适用于任意预置的四个两两宏观分离正磁窗，只需把窗置于同一平移的小盒中，且各自格点权重之和为一。$h_j$ 与固定宽窗的方差（同样取总权重一）一致可比。全篇均在原作用量上。

**局部累积不等式。** 固定 $0<\delta<3/2$。存在 $C_\delta<\infty$，对所有整数 $0\le m\le n$、$H\ge0$ 同时成立
\[
 \log\frac{b_{n+1}}{b_m}
 \le C_\delta \sum_{j=(m-H)_+}^{n} d_j+C_\delta 2^{-2\delta H}.                \tag{1}
\]
若 $H\ge m$，可将最后一项删去。不同 $j$ 的累积量分别在自己的原格尺度上测量。

具体的逐壳传递更强。每个 $k$ 都有一个仅由两点决定的 $i=i(k)\le k$，使
\[
 \frac{b_{k+1}-b_k}{b_k}\le C\frac{w_k^2}{b_k}
 \le C_\delta 2^{-2\delta(k-i)} d_i.                                   \tag{2}
\]
在该尺度，以上对同盒内每一个四元组均成立。因此两两宏观分离时，对每一种指定源对的两份普通有源电流，四端接通率也有同阶下界（尺度 $i$ 上的二点因子由 $C h_i$ 上盖）。

**证明。** 用 MMS 的 $q(|x|_1)\le G(0,x)\le q(|x|_\infty)$ 和轴向单调性，得 $b_{k+1}-b_k\le Cw_k^2$。令 $i$ 为 $0\le l\le k$ 中 $2^{\delta l}w_l$ 的首个最大点。则
\[
 w_k\le2^{-\delta(k-i)}w_i,\qquad
 q(2^l)\le 2^{(3/2+\delta)(i-l)}q(2^i)\quad(0\le l\le i).
\]
轴向单调性把后一式延拓为 $q(t)\le C_\delta(R_i/t)^{3/2+\delta}q(R_i)$，$1\le t\le R_i$。由于 $3/2+\delta<3$，立方壳求和给 $h_i\asymp_\delta q(R_i)$。原点项由 $R_i^{3/2+\delta}q(R_i)\ge q(1)$ 支付，反向比较使用内接的 $\ell^1$ 球。

在 $R_ie_1/4$ 附近取半宽 $R_i/64$ 的辅助盒，内点到任一 $x_a$ 的距离介于固定比例 $R_i$ 与 $\ell^1$ 距离 $R_i$ 之间。四条磁腿均与 $q(R_i)$ 可比。原四端首碰不等式的一访和至少为 $cR_i^3q(R_i)^4$，每组配对的图式二访和至多为 $C R_i^3 b_i q(R_i)^4$，后一式对辅助盒内的平方核按行求和。遂有
\[
 -U_4(x_1,x_2,x_3,x_4)\ge c_\delta R_i^3 q(R_i)^4/b_i,
 \qquad d_i\ge c_\delta w_i^2/b_i .
\]
有限个小尺度可统一调整常数，因取整后的点仅有有限多组，铁磁最近邻格上四端同通概率严格正。结合 $b_i\le b_k$ 得 (2)。

另有 $0\le d_j\le C$。大尺度在该盒内取一组固定宏观分离端点，由换源及 $G(x,y)\le C h_j$；小尺度为有限多个。对 $m\le k\le n$ 求和，使用 $\log(b_{k+1}/b_k)\le (b_{k+1}-b_k)/b_k$。在 $i\ge(m-H)_+$ 的部分，几何核对所有 $k\ge i$ 的和有统一上界。其余部分用一致上界，继而
\[
 \sum_{k=m}^n\sum_{0\le i<m-H}2^{-2\delta(k-i)}\le C_\delta2^{-2\delta H}.
\]
即为 (1)。

**短带内严格超过逆对数。** 若 $\log(b_{n+1}/b_m)\ge u>0$，取 $H=\max(0,\lceil(2\delta)^{-1}\log_2(2C_\delta/u)\rceil)$，则同一个预先指定的四端几何在某个 $j\in[(m-H)_+,n]$ 有 $d_j\ge c_\delta u/(n-m+1+H)$。特别是，若 $m,n\to\infty$、$n-m=o(n)$ 且 $u>0$ 固定，则沿这些带可选 $j$ 使 $(\log R_j)d_j\to\infty$。证书只读两点泡图，向较小半径最多扩展一个依 $u$ 固定的倍率。更一般地，单壳 $kw_k^2/b_k\to\infty$ 给出 $j=k-O_\delta(\log k)$ 上 $j d_j\to\infty$，直接由 (2) 的证明和 $d_i\le C$ 得到。

**逆向速度限制。** 若某一固定的分离四窗的原四阶（宽窗方差平方单位）对全部充分大 $j$ 满足 $D_j\le K/(1+j)$，则 $d_j\le C_fK/(1+j)$。由 (2) 得
\[
 \frac{w_k^2}{b_k}+\frac{b_{k+1}-b_k}{b_k}\le \frac{C_{\delta,f}K}{1+k}
 \qquad(k\text{ 充分大}).
\]
确实当 $i\ge k/2$ 直接用速率，$i<k/2$ 的几何因子使这一项指数小。故对一切充分大的 $n\ge m$，
\[
 \frac{b_{n+1}}{b_m}\le
 \exp\!\left(C_{\delta,f}K\sum_{k=m}^n\frac{1}{k+1}\right).
\]
因此在任何固定四窗始终按逆对数或更快衰减的分支，泡图至多是 $\log R$ 的固定次幂，在 $[R^a,R^b]$ 的增幅也受 $(b/a)^{C K}$ 控制。更弱地，若 $D_j\to0$，则 (2) 已给 $w_j^2/b_j\to0$ 和 $b_{j+1}/b_j\to1$；由此本身得不到矛盾。

在 $q(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$ 的规则包络，$w_j^2/b_j\asymp j^{-1}$，并无上述短带增幅。原库的局域磁根投影在这个假设下使真实标量四阶同阶于 $1/\log R$。由于四阶核为正，一组固定的宏观正窗所产生的混合四阶至多是覆盖四窗的同一宽窗自身四阶的固定倍数。因此在这种包络下，固定分离四窗的逆对数量级也可尖锐。若 $q(r)\asymp r^{-3/2}\exp(c(\log r)^\gamma)(\log r)^\alpha$、$c>0$、$0<\gamma\le1/3$，则 $w_j^2/b_j\asymp j^{\gamma-1}$。此时全尺度固定倍率比较和 $h_j\asymp q(R_j)$ 直接使每一个尺度都可用上述首碰几何；结合原标量上界，固定四窗的真实四阶即为 $(\log R)^{\gamma-1}$ 阶。在一般分支，(1) 只约束多个原尺度的实际四阶之和，单个宏观极限可保持高斯。

[原四端首碰不等式](https://github.com/TheorySwampland/research-atlas-cache/blob/d4a3a55733cdb87aae0db7528021f70ac4b6fccc/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md) · [前缀可用壳与融合估计](https://github.com/TheorySwampland/research-atlas-cache/blob/d4a3a55733cdb87aae0db7528021f70ac4b6fccc/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md) · [原局域磁根投影与正则包络的双边阶](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md)
