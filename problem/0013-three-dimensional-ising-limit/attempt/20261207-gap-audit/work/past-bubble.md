# 每个原截止的近期泡量与固定份额跳频带

在各向同性、最近邻、零外场的三维临界 Ising 无限自由态，记 \(g(x)=\langle\sigma_0\sigma_x\rangle,\ q(r)=g(re_1),\ \chi_R=\sum_{Q_R}g,\ B_R=\sum_{Q_R}g^2\)。\(d_r\) 是固定光滑、非负、在所需立方上有正平台的磁窗，按同宽真实方差归一的负四阶。固定 \(0<\epsilon<1\)，取 \(R=2^j,\ A_i=2^{3i/2}q(2^i)\)，定义
\[
 E_j=1+\sum_{i=0}^j 2^{-\epsilon(j-i)}A_i^2,\qquad K=2+\sqrt{E_j}.
\]
对每个充分大 \(j\) 均有
\[
             E_j\ \ge\ c_\epsilon(\log(2+j))^{(1-\epsilon)/1400}.       \tag{1}
\]
这也给原格径向权泡 \(\sum_{x\in Q_R}[(1+|x|)/R]^\epsilon g(x)^2\) 的相同下界（相差常数与有限初项）。按 MMS 在 \(2^{i-3}\le |x|\le2^{i-2}\) 上取得 \(g(x)\ge q(2^i)\)，可从这道真实加权泡收回所有 \(A_i^2\) 项；反向直接按外壳用轴值上盖。固定倍径比较再把 (1) 延伸至所有大整数半径。远早于指定截止的平方质量以 \(2^{-\epsilon(j-i)}\) 入账，初始泡量可以任意大。

有更直接的原磁读数。当 \(K<R^{(1-\epsilon)/20000}\)，可在
\[
 |k'-j|\le \tfrac{20}{1-\epsilon}\log_2(C_\epsilon K),\qquad r=2^{k'},
 \qquad V=(C_\epsilon K)^{1+20/(1-\epsilon)}
\]
中选一枚实际宽度，有 \(d_r\ge c_\epsilon V^{-128}\)。其同格磁 Markov 参照在 \([r^{-2},4r^{-2}]\) 上的逆谱质量乘 \(\chi_r\) 至少为只依赖 \(\epsilon\) 的正常数。下面先证明这一项，再用同宽上盖得到 (1)。

## 一个尺度以前的全部费用

记 \(b=\epsilon/2,\ H_i=2^{-3i/2}\chi_{2^i}\)。由定义，当 \(i\le j\) 时 \(A_i\le K2^{b(j-i)}\)，而 \(\chi\) 按壳求和给相同的 \(H_i\) 上盖，常数可以依 \(\epsilon\)。Duminil-Copin–Panis 在临界点的折叠式给
\[
 1\le C A_i\sum_{h\le i}2^{-(i-h)/2} A_h ;
\]
这里从 \(h=0\) 起求和，正对角及有限个小半径并入常数。因 \(b<1/2\)，得 \(A_i\ge c_\epsilon K^{-1}2^{-b(j-i)}\)。MMS 在内接壳给 \(H_i\ge cA_i\)。当 \(i\ge j\) 时，滑动红外 \(\chi_{2^i}/2^{2i}\le C\chi_R/R^2\) 给 \(A_i,H_i\le C_\epsilon K2^{(i-j)/2}\)。把过去和这段未来的上盖一并代入折叠式，卷积至多 \(C_\epsilon K2^{(i-j)/2}\)，于是 \(A_i,H_i\ge c_\epsilon K^{-1}2^{-(i-j)/2}\)。所有这些均为真实无限格量。[折叠式的二幂展开及滑动红外 (5)](window-bubble-bound.md) · [Duminil-Copin–Panis (1.13)](https://arxiv.org/html/2404.05700v2) · [Aizenman–Duminil-Copin, Theorem 4.9](https://www.ihes.fr/~duminil/publi/20194dising.pdf)

原磁同格参照为 \(F(\mathcal L)\)，\(p=1/F\) 有 Bernstein 表示
\[
 p(t)=a+bt+\int_{(0,\infty)}\frac{t}{t+\lambda}\,\kappa(d\lambda).
\]
这里线性系数 \(b\) 与上一段的壳率仅在各自公式内使用。记 \(P(t)=p(tR^{-2})/p(R^{-2})\)。在
\((C_\epsilon K)^{-16}\le t\le (C_\epsilon K)^{32/(1-\epsilon)}\) 以及两端的任何预定固定倍数上，上一段及 \(K<R^{(1-\epsilon)/20000}\) 给
\(\chi_{R/\sqrt t}\gg (R/\sqrt t)^{1+1/8}\)。因此格参照逐点绝对误差 \(C(1+|z|)^{-2+1/8}\) 的盒行和可吸收；格简单游走质量 Green 的盒行和比较给 \(F(s^{-2})\asymp\chi_s\)，\(s=R/\sqrt t\)。将 \(s\) 取整或换为固定倍数只改变常数。故
\[
 P(t)\le\begin{cases}C_\epsilon K^2 t^{1/2},&t\le1,\\
                       C_\epsilon K^2 t^{3/4+\epsilon/4},&t\ge1 .
       \end{cases}                                                       \tag{2}
\]
未来半径上只用了原格滑动红外和折叠式。[原同格谱及点态误差](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [原格频带比较的推导](bubble-density.md)

## 用逆谱曲率选择恒定份额

以下对任一非零上述表示成立。对 \(p\) 或缩放后的 \(P\)，令 \(e(t)=t p'(t)/p(t),\ z=t/(t+\lambda)\)，则
\[
    0\le e\le1,\qquad
    \frac{de}{d\log t}=e(1-e)-\frac2{p(t)}
                               \int z^2(1-z)\,\kappa(d\lambda).        \tag{3}
\]
可在任一紧内部区间逐次积分微分，核导数由对应的表示核乘有界常数支配。取标度 \(R^{-2}\) 的四倍网格；对任一频带 \([u,4u)\)，\(\kappa([u,4u))\le5p(u)\)。若该带的比值 \(\kappa([u,4u))/p(u)\le\eta\)，对任一 \(t\) 此带向 (3) 积分项的贡献至多
\(C\eta\min(u/t,t/u)\)，因为 \(p(u)/p(t)\le\max(1,u/t)\)。其余频带无条件用 \(5\) 代 \(\eta\)。因此若 \(|\log(u/t)|\le L_\epsilon\) 的各带都没有大于 \(\eta_\epsilon\) 的比值，取充分大固定 \(L_\epsilon\)、充分小固定 \(\eta_\epsilon\)，(3) 在
\[
                     1/4\le e\le1-(1-\epsilon)/8
\]
内给 \(de/d\log t\ge c_\epsilon>0\)。

现对 \(P\) 用此结论。设从 \(t_-=(C_\epsilon K)^{-16}\) 到 \(t_+=(C_\epsilon K)^{32/(1-\epsilon)}\) 及固定宽保护频带都没有固定份额。如果 \(e(1)<1/4\)，向低频回看，\(e(t)\le1/4\) 对 \(t_-\le t\le1\) 成立，因为它不能向右穿过下阈值而下降。于是 \(P(t_-)\ge t_-^{1/4}\)，违背 (2)。如果 \(e(1)\ge1/4\)，在至多 \(C'_\epsilon\) 的对数时间后 \(e\) 至少为 \(1-(1-\epsilon)/8\)，随后不能向下穿过此数。于是 \(P(t_+)\ge c_\epsilon t_+^{1-(1-\epsilon)/8}\)，也违背 (2)。这些比较可在固定 \(\epsilon\) 后选大 \(C_\epsilon\) 使其对 \(K\ge2\) 一律成立。故存在网格四倍带 \([u,4u)\) 满足
\[
   \kappa([u,4u))\ge \eta_\epsilon p(u),\qquad
   r=u^{-1/2}=2^{k'},\qquad |k'-j|\le\tfrac{20}{1-\epsilon}\log_2(C_\epsilon K).
                                                                         \tag{4}
\]
这里已换回未缩放的 \(p\)。常数已吸收保护带及网格取整。用该处 \(1/p(r^{-2})\asymp\chi_r\) 即得固定份额实跳。这一步允许逆谱是离散原子的，并且同时计入零、无穷端的常数和线性项。

## 从实跳回到同宽原磁清除

将第一节上盖的中心移至 \(k'\)。对 \(i\le k'+O(1)\) 有 \(A_i\le C_\epsilon V2^{b(k'-i)}\)，且 \(c_\epsilon/V\le H_{k'}\le C_\epsilon V\)。这是因为原中心之前的斜率为 \(b\)，原中心以后直到 \(k'\) 的长度至多为 (4) 且斜率至多 \(1/2\)。因此在 \(1\le s\le C r\) 的格距上
\[
 g(z)\le C_\epsilon V r^{-3/2}(r/s)^{3/2+b}\ \ (|z|\asymp s),
 \quad \chi_s\le C_\epsilon V r^{3/2}(s/r)^{3/2-b},
 \quad \sum_{l\le Cr}(1+l)q(l)\le C_\epsilon Vr^{1/2}.                 \tag{5}
\]
对角项由全历史锥一并覆盖。给真实折叠小核直径取 \(\delta r\)，其中 \(\delta=c_\epsilon V^{-2}\)。半宽 \(r/2\) 的六面记录总出口质量至多 \(C_\epsilon V^2\)，折回 \(Q_{2\delta r}\) 的总质量至多 \(C_\epsilon V^2\delta^{3/2-b}\le1/2\)，可从逐键折叠期望同时选择，也可用其确定均值。远面项用 \(q(cr)\chi_{C\delta r}\)，近面总量用 \(C H_{k'}r^{-1/2}\sum_{l\le Cr}(1+l)q(l)\)。保留缩窗、稠密壳、固定外窗的[有限图清除与折叠证明](averaged-exit.md)；停止后的壳源格胞 \(L^2\) 范数至多 \(C_\epsilon V^2\delta^{-3/2}\le C_\epsilon V^5\)。在壳上每站以 \(T/\chi_r\) 开钟，真实混合余协方差 \(\mathcal A_T(f_-,f_+)\le C_\epsilon V^5/\sqrt T\)。内外源均取格胞质量一的同形非负 bump。两球各放在相应的无钟区。

参照在这两球间的一次正跳，由 (4) 及滑动红外，给任意 \(T\ge0\) 的混合岭下界 \(B_T(f_-,f_+)\ge c_\epsilon\chi_{c\delta r}/\chi_r\ge c_\epsilon\delta^2\ge c'_\epsilon V^{-4}\)。固定 \(T=C_\epsilon V^{18}\) 使真实上盖较此小一半。真实平方跳中，\(nh^{3/2}=r^3(\chi_r/r^3)^{3/2}\) 单位下的 \(g^{3/2}\) 行和至多 \(C_\epsilon V^3\)，因为 \(\tfrac32(\tfrac32+b)<3\)。协方差的归一算子范数在固定几何盒内有常数上盖；两源的 \(L^2\) 范数乘积至多 \(C_\epsilon\delta^{-3/2}\le C_\epsilon V^3\)。[冻结终端的正误差公式](bubble-density.md)给
\[
 |(A_T-\mathcal A_T)(f_-,f_+)|
      \le C_\epsilon V^{3}\,T^3\,V^3\sqrt{d_r}
      \le C_\epsilon V^{60}\sqrt{d_r}.
\]
普通岭与格参照岭的误差至多 \(C_\epsilon (1+T)^2 V r^{-3/8}\delta^{-3/2}\le C_\epsilon V^{40}r^{-3/8}\)。因 \(V^{44}r^{-3/8}=o(1)\)，它至多占跨球下界四分之一。实际上 \(K<R^{(1-\epsilon)/20000}\) 给 \(V\le C_\epsilon R^{21/20000}\)、\(r\ge c_\epsilon R^{1-20/20000}\)。因此 \(d_r\ge c_\epsilon V^{-128}\)。先固定 \(R,r,T\) 再耗尽原有限自由图。

原同宽上盖 \(d_r\le C H_{k'}^2/(1+\log B_r)\)，且 \(B_r\ge c\log r\)，所以 \(\log(2+j)\le C_\epsilon V^{130}\)。\(K=2+\sqrt{E_j}\) 随 \(j\) 需趋于无穷，且 \(2/[130(1+20/(1-\epsilon))]\ge(1-\epsilon)/1400\)，给 (1)。若 \(K\ge R^{(1-\epsilon)/20000}\)，(1) 已由定义成立。在这个大 \(K\) 分支，原窗尚有 \(d_R\ge cR^{-3}\)：四阶和只取第三、四端同在内平台的一站 \(x\)，用 \(-U(a,b,x,x)=2g(a,x)g(b,x)\) 及磁方差 \(\asymp R^3\chi_R\)，再对 \(x\) 相加即可。

已有[平均泡预算](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)使用双侧指数权从长度与 \(\log R\) 同阶的区间选中心；[磁响应历史估计](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/marginal-bubble-response.md)证明轴向卷积有界的指标密度为零。本页 (1) 对事先指定的每个截止，所用控制量只有截止以前的每壳磁量，随后至实跳站的费用由滑动红外与 (3) 支付。(1) 保留轴值本身在个别宽度深跌的可能，因而尚不能推出原题的正常数四阶子列。

## 在端点权及轴值上检验推论的边界

可以在同一张三维简单游走格上构造一个正 Stieltjes 协方差，同时满足上述原二点估计所用的定量性质及 \(p_*=3/2\)。该例在每个 \(0<\epsilon<1\) 甚至比 (1) 增长得快，却有一条子列上的 \(A_j,H_j,E_{j,1}\) 全部有界。因而由这些二点估计推出端点 \(\epsilon=1\) 或 \(H_j\to\infty\)，还需要 Ising 的附加信息。

令 \(j_n=\lfloor n^{3/2}\rfloor,\ R_n=2^{j_n}, L_n=\sqrt{R_{n-1}R_n}, b_n=R_{n-1}^{-1/2}\)（由 \(n=1\) 起），取格协方差
\[
            G=F(\mathcal L),\qquad
            F(t)=\sum_{n\ge1}\frac{b_n}{t+L_n^{-2}} .
\]
谱质量 \(\sum b_n<\infty\)，\(F\) 为正 Stieltjes 函数，\(1/F\) 为完全 Bernstein 函数。此格的 \(G(0)\) 有限正，可统一除以 \(G(0)\)。对 \(s=1+|x|\) 和 \(L\ge1\)，三维最近邻连续时简单游走的 Green 有
\[
 G_{L^{-2}}(x)\le C s^{-1}\exp(-c s/L),\qquad
 G_{L^{-2}}(x)\ge c s^{-1}\quad(s\le C_0L).
\]
后一常数可依固定 \(C_0\)。这些界由 \(\int_0^\infty e^{-t/L^2}p_t(x)\,dt\) 得到；下界用 \(t\in[s^2,2s^2]\) 的局部中心极限定理，上界对 \(t\ge c_0s\) 积分 \(Ct^{-3/2}\exp(-c s^2/t)\)，对 \(t<c_0s\) 由 Poisson 步数大偏差给 \(Ce^{-cs}\)，\(c_0>0\) 可预先足够小。该格核非负，沿轴递减；MMS 所需的内外轴比较也可由游走的逐坐标热核得到。固定 \(t\) 的坐标核序列 \(h_k\propto I_{|k|}(2t)\) 对称、正且对数凹（坐标是两独立 Poisson 的差，非负对数凹序列的卷积保持对数凹），故 \(h_{a+b}h_0\le h_a h_b\) 以及 \(h_a\le h_0\)。三坐标相乘后，轴上 \(\ell^1\) 和 \(\ell^\infty\) 半径分别给下、上界。滑动红外的 \(\chi_s/s^2\le C\chi_r/r^2\ (s\ge r)\) 则逐质量来自盒行和 \(\asymp\min(r^2,L^2)\)。

给定 \(L_n\le R\le L_{n+1}\)，令 \(u=\log_2(R/R_n)\)，\(a_n=\tfrac12\log_2(R_n/R_{n-1})=\tfrac34\sqrt n+O(1)\)。下一谱质量直接给 \(A(R)=R^{3/2}G(R e_1)\ge c\sqrt{R/R_n}=c2^{u/2}\)。前一质量在 \([L_n/2,L_n]\) 上给
\[
 P_R=R^{-1/2}\sum_{l\le R}(1+l)G(le_1)\ \ge\ c b_n L_n/\sqrt R
           =c\sqrt{R_n/R}.
\]
故用于本文的 DCP 轴卷积下盖 \(A(R)P_R\ge c\) 在每段都成立。取整及有限个原点邻点只改固定常数。保留 \(L_n\) 最近的下方二幂可得 \(A(L_n)^2\gtrsim L_n/R_{n-1}=2^{a_n}\)。对二幂 \(R=2^j\) 及每个固定 \(0<\epsilon<1\)，因此
\[
 E_{j,\epsilon}\ge c\max\{2^u,2^{(1-\epsilon)a_n-\epsilon u}\}
                \ge c\,2^{(1-\epsilon)a_n/(1+\epsilon)}.              \tag{6}
\]
这里 \(E_{j,\epsilon}\) 就是本页首式的 \(E_j\)。

反过来，每一单独的 Yukawa 格核按上述指数上盖，在**端点权** \(E_{j,1}\) 定义中的加权 \(\ell^2\) 范数至多
\[
   C b_m\min(\sqrt R,L_m/\sqrt R).
\]
确实其平方至多 \(C b_m^2 R^{-1}\sum_{2^i\le R} 2^{2i}\exp(-c2^i/L_m)\)。在 \(R=R_n\)，Minkowski 给所有 \(m\le n\) 的总范数至多 \(C\sum_{m\le n}\sqrt{R_m/R_n}\le C\)，未来总范数至多 \(C\sum_{m>n}\sqrt{R_n/R_{m-1}}\le C\)。同一单核界亦上盖 \(P_R\)，直接对 \((1+l)G(le_1)\) 求和即可。故此列 \(P_R,E_{j,1},H_j,A_j\) 都有界；\(H_j\) 上盖也可由其逐壳卷积和 \(E_{j,1}\) 上盖得到。对整个区间 \([L_n,L_{n+1}]\)，刚才两个总和至多 \(C(\sqrt{R_n/R}+\sqrt{R/R_n})\le2^{O(\sqrt n)}\)，配合 \(A(R)\ge c2^{-O(\sqrt n)}\) 及 \(n=O((\log R)^{2/3})\)，得真实轴下衰减指数恰为 \(3/2\)。从这些例子的历史热点也不能用旧反泡图条件取回正常数。事实上，对 \(R\in[L_n,L_{n+1}]\)，上述总和还给 \(A(R)^2\le C2^{\max(a_n,a_{n+1})}\)。在 \(m\in[n-\lfloor\sqrt n\rfloor,n]\) 内 \(a_m=a_n+O(1)\)；每个 \(L_m\) 内侧不交的固定倍率壳给 \(B_R=\sum_{Q_R}G^2\) 至少 \(c2^{a_m}\)。故 \(A(R)^2/B_R\le C/\sqrt n\to0\) 在所有大半径一致成立。沿 \(R_n\) 的离原点固定宏观位置，历史 Yukawa 项指数小，未来第一项贡献质量 \(R_n^{-1/2}\)，其长度 \(L_{n+1}\gg R_n\)，其余未来系数为 \(o(R_n^{-1/2})\)。故 \(R_n^{3/2}G(\lfloor R_nx\rfloor)\to c/|x|_2\) 对每个 \(x\ne0\) 成立；可由无质量格 Green 渐近和 \(0\le G_0-G_{L^{-2}}\le C/L\) 核对，后一估计在热核积分中使用 \(1-e^{-t/L^2}\le \min(1,t/L^2)\)。

这构造是一个可作高斯场协方差的单一格上正核。它验证了两点、谱、红外与上述轴卷积下盖的同时可行性。原 Ising 的冻结终端四点估计、有限图换源、正场相关不等式或二点折叠的逐键记录均非该例输入。特别是不能把它的高斯四阶零值代入本页的原磁下界。

还可让反例处处满足轴向卷积 \(P_R\to\infty\)，同时保住 \(E_{j,1}\) 的有界子列。在上例每一谱组取 \(N_n=\max(1,\lfloor\sqrt{a_n}\rfloor)\)，用下面一簇极点替代原来的一枚：
\[
 L_{nh}=L_n\,2^h/\sqrt{N_n},\quad
 b_{nh}=\sqrt{R_n/N_n}/L_{nh},\qquad 0\le h<N_n .
\]
各组总系数 \(\asymp R_{n-1}^{-1/2}\)，仍有有限总质量。长度组分离，且 \(L_{n,N_n-1}\ll R_n\)。在 \(R_n\) 看过去完全进入的所有组，把每个极点按 \(\lfloor\log_2L_{mh}\rfloor\) 装入相应一层。各层至多有一个极点，除有限个最小层外。第 \(i\) 层对端点权范数的加权坐标是 \(2^{i/2}A_i/\sqrt{R_n}\)。每个过去极点对此值的贡献至多
\[
 C(b_{mh}L_{mh}/\sqrt{R_n})\,v_{i-\lfloor\log_2 L_{mh}\rfloor},
 \qquad v_t=2^t\exp(-c2^t).
\]
\(\|v\|_{\ell^1}<\infty\)。依 Young 的 \(\ell^2\) 卷积界，所有旧极点的平方费用至多 \(C\sum_{m\le n}\sum_h b_{mh}^2L_{mh}^2/R_n=C\sum_{m\le n}R_m/R_n\le C\)。未来极点仍按整组总系数乘 \(\sqrt{R_n}\) 求和，故 \(E_{j_n,1}\le C\)。在两相邻组之间 \(L_{n,N_n-1}\le R\le L_{n+1,0}\) 时，每个过去的第 \(n\) 组极点都在其本身的一层给轴和付费，下一组的总质量全部给 \(A(R)\) 付费。因而
\[
 P_R\ge c\left[\sqrt{N_nR_n/R}+\sqrt{R/R_n}\right]\ge cN_n^{1/4},
 \qquad A(R)\ge c\sqrt{R/R_n}.
\]
特别是原 DCP 轴乘积下盖保留。组内 \(L_{n,0}\le R\le L_{n,N_n-1}\) 可取长度在 \([R,2R]\) 的同组极点，得 \(P_R\ge cA(R)\ge c\sqrt{R_n/(N_nR)}\ge 2^{c a_n}\) 于充分大 \(n\)。所以 \(P_R\to\infty\) 是全半径结论。

每组首峰 \(A(L_{n,0})^2\ge c2^{a_n}/\sqrt{N_n}\)。两组之间用首峰和下一组质量作 (6) 的同一优化，只损 \(N_n\) 的固定幂；组内直接用上段对 \(A(R)\) 的下界。于是每个 \(\epsilon<1\) 的 \(E_{j,\epsilon}\) 仍至少 \(2^{c_\epsilon a_n}\)。对 \(L_{n,0}\le R\le L_{n+1,0}\)，本组的轴值贡献由 \(C\sum_h b_{nh}\sqrt{L_{nh}}\le C2^{a_n/2}N_n^{-1/4}\) 上盖；前组的总贡献至多 \(C\sum_{m<n}\sqrt{N_mR_m/R}=o(1)\)，后组至多 \(C\sqrt{R/R_n}\le C2^{a_{n+1}/2}N_{n+1}^{-1/4}\)。之前 \(\lfloor\sqrt n\rfloor\) 个组的首峰仍给 \(B_R\ge c\sqrt n\,2^{a_n}/\sqrt{N_n}\)。因此 \(A(R)^2/B_R\to0\) 保留，且全范围的 \(2^{\pm O(\sqrt n)}\) 轴向界保留 \(p_*=3/2\)。沿 \(R_n\) 的 \(H_j,A_j\) 继续有界正，离原点的宏观极限仍为 Coulomb 形状（下一组总系数渐近 \(2/\sqrt{R_n}\)）。即使同时检查这些二点必要条件，也不能从 (1) 外推端点权泡或逐点磁振幅的发散。

这里的轴向卷积 \(P_R\) 与[原磁化率低谷证明](bubble-scale.md)中同名的 \(H_R B_R^{1/4}\) 是两个量。分峰构造也满足后一量在全尾发散。组内 \(H_R\gtrsim A(R)\) 已指数大。组间除 \(H_R\ge c\sqrt{R/R_n}\) 外，最近一枚旧极点在盒内的驻留还给 \(H_R\ge c\sqrt{R_n/N_n}\,L_{n,N_n-1} R^{-3/2}\)。对第一项取 \(3/4\) 次、第二项取 \(1/4\) 次相乘，得 \(H_R\ge c\,2^{-a_n/4+N_n/4}N_n^{-1/4}\)。再用前面的 \(B_R\ge c\sqrt n\,2^{a_n}/\sqrt{N_n}\)，两者之积 \(H_R B_R^{1/4}\ge c n^{1/8}2^{N_n/4}N_n^{-3/8}\to\infty\)。[轴向卷积有界子列的 Coulomb 形状与出现频率](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md)
