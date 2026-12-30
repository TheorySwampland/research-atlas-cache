# 固定幂融合距离上的原电流接通

沿用[四端记号与输入](four-point.md)。固定磁端在 \(Q_{R/64}\) 中，\(a,b\) 为近端，\(c,d\) 各自到 \(a\) 的距离至少 \(\delta R\)，其中 \(\delta>0\) 固定；允许 \(c,d\) 靠近。以下 \(R\) 足够大时也有 \(|b-c|,|b-d|\gtrsim_\delta R\)。

**结论。** 存在一条与 \(\theta\) 无关的无界二幂列。对每个固定 \(0<\theta<1\)，在该列的充分大尺度上，只要 \(|a-b|\le R^\theta\)，都有
\[
 \frac{-U(a,b,c,d)}{G(a,c)G(b,d)+G(a,d)G(b,c)}
        \ \ge\ c_\delta(1-\theta^{1/4}).                              \tag{1}
\]
常数 \(c_\delta\) 可统一选取，开始尺度可依赖 \(\theta\)。由四源 switching，\(-U=2G(a,c)G(b,d)\Pr^{ac,bd}(\text{四端同通})\)，所以这也给出同一相遇事件在两份原有源整数电流下的正概率。全程只用原临界态。这一列和前文逆对数结论的选列可分别取。

固定外端用中间壳求和的原始方法已有。这里用泡图增长选出一列尺度，同时对每个固定幂的融合半径、全部允许的确定位点获得常数。下面的推导还容许两点振幅在边际剧烈振荡。[原有中间壳估计及保护尺度 (8)–(9)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/mixed-root-bridge.md#L120-L144)

## 泡图增长记录

使用前文的 \(s_n,b_n,v_n\) 和可用指标。若 \(\limsup v_n>0\)，每个违反可用条件的 \(j\) 都能沿违反的步长回退到某个可用 \(i\)，且 \(s_j\le(2/9)^{j-i}s_i\)。因 \(b_i\le b_j\) 且 \(v_i\le C\)，无界多个满足 \(v_j\ge c\) 的 \(j\) 产生无界多个 \(v_i\ge c\) 的可用 \(i\)。在这些尺度上，外置测试盒对所有四端给出 \(-U\gtrsim h_R^2\)。而 (1) 的两种交叉 Wick 项均与 \(h_R^2\) 可比，结论成立。

以下设 \(v_n\to0\)。由壳差上界 \(b_{n+1}-b_n\le C s_n\)，\(b_{n+k}/b_n\to1\) 对每个固定整数 \(k\) 成立。\(b_n\to\infty\) 还给出 \(\max_{i\le m}s_i=o(b_m)\)，因为有限个早期指标贡献有界，大指标满足 \(s_i\le o(1)b_i\)。取 \(b_N/(N+1)^{1/4}\) 的前缀新高。由 \(b_N\gtrsim\sqrt N\)，这样的 \(N\) 无界。令 \(m\le N\) 为最后一个可用指标。对每个 \(m<j\le N\)，上述回退给 \(s_j\le(2/9)^{j-m}\max_{i\le m}s_i\)。故
\[
     0\le b_N-b_m\le C\max_{i\le m}s_i,\qquad b_m/b_N\longrightarrow1.
\]
第一式及 \(b_N\to\infty\) 先保证了 \(m\to\infty\)。由前缀新高，对于 \(k\le N\)，
\[
     b_k/b_N\le ((k+1)/(N+1))^{1/4}.
\]
取 \(R=2^m\)、\(s=R^\theta\)。于是对任意固定 \(C,c>0\) 有
\[
       \limsup \frac{B_{\lceil Cs\rceil}}{B_{\lfloor cR\rfloor}}
                   \le\theta^{1/4}.                                  \tag{2}
\]
这里分子至多取 \(\lfloor\theta m\rfloor+O(1)\) 的指标，分母与 \(b_m\) 渐近相同。这是同一尺度列上的结论。

## 回到固定四个外端

用 \(w\) 取以 \(a\) 为心、半径介于 \(4s\) 和 \(\varepsilon R\) 的壳指标，\(\varepsilon\) 仅依赖 \(\delta\) 且充分小。两根远腿在整个壳上与 \(q(R)\) 可比，这是 \(m\) 可用与 MMS 的固定倍率比较。对两近腿，MMS 给 \(G(a,x)G(b,x)\ge q(C|x-a|)^2\)。按倍径壳计数、将内外半径各移动固定倍率，得到
\[
 T\ge c q(R)^2 [B_{cR}-B_{Cs}]_+ .
\]
具体地，对半径 \(l\) 至 \(2l\) 的壳，左侧近腿和至少 \(c l^3 q(C_0 l)^2\)，可控制半径 \(C_0 l\) 到 \(2 C_0 l\) 上的泡增量；只使用完整壳。选取 \(ac|bd\) 与 \(ad|bc\) 两个交叉配对。对应的 \(H_{ij}H_{kl}\) 都至多为
\(C q(R)^2\sum_{z=x,y}[G(a,z)^2+G(b,z)^2]\)。用平方泡核的行和上界 \(\sum_{y\,\text{在壳内}}G(x,y)^2\le B_{CR}\)，注意壳中 \(z\) 到每个近端都在 \([c s,C R]\)，得到
\[
 D_\pi\le C q(R)^2 B_{CR}\,[B_{CR}-B_{cs}].
\]
半径取整或边界层可用固定倍数调整。若记 \(t_m=B_{\lfloor s\rfloor}/b_m\)，固定倍率泡比趋一给
\[
 \frac{-U}{G(a,c)G(b,d)+G(a,d)G(b,c)}
 \ \ge\ c_\delta\,\frac{[1-t_m+o(1)]^2}{1-t_m+o(1)}.
\]
两处 \(o(1)\) 可不同，(2) 对固定 \(\theta\) 把分母与零分开，故得到 (1)。

原宏观磁窗仍有一个未控制的量。在上述固定远端几何下，\(|a-b|\le R^\theta\) 的四端先验在交叉 Wick 归一权重中只占 \(O_\delta(R^{-3(1-\theta)})\)。这是近端点对的体积比例，交叉两点在所选尺度与 \(h_R^2\) 一致可比。将 (1) 在这个集合积分，得到的常数接通率尚不能支撑整个原窗的常数缺口。
