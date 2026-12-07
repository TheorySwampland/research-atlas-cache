# 一项受原磁场排除的正谱历程

在[单侧泡图的末节](past-bubble.md)那枚格 Laplacian \(\mathcal L\) 上，可以保留分峰谱的原有二点性质，同时使一条低轴卷积序列的宏观谱含有固定有质量分量。这个例子说明[原磁场的 Coulomb 速率](coulomb-rate.md)使用了删域四点输入；单靠正谱、红外和轴向折叠下界推不出这项判别。

沿用 \(j_n=\lfloor n^{3/2}\rfloor,\ R_n=2^{j_n},\ a_n=(j_n-j_{n-1})/2,\ L_n=\sqrt{R_nR_{n-1}}\)。取 \(N_n=\max(1,\lfloor\log(2+a_n)\rfloor)\)，仍用
\[
 L_{nh}=L_n 2^h/\sqrt{N_n},\qquad b_{nh}=2^{-h}/\sqrt{R_{n-1}},
 \qquad 0\le h<N_n .
\]
固定 \(\gamma>0\)，用正 Stieltjes 函数
\[
 F(t)=\sum_{n,h}\frac{b_{nh}}{t+L_{nh}^{-2}}
                +\gamma\sum_n\frac{R_n^{-1/2}}{t+R_n^{-2}},
 \qquad g=F(\mathcal L)(0,\cdot).
\]
总谱质量有限，格上 \(g(0)\) 有限正，可统一除以此数。所有分峰组仍分离，\(N_n\to\infty,\ N_n=o(a_n)\)。其余组及新增极点均为正，故旧的轴折叠乘积 \(A(R)P_R\ge c\)、所有 \(0<\epsilon<1\) 的指数加权泡增长、轴卷积 \(P_R\to\infty\) 都保留。MMS 轴比较和滑动红外仍逐质量成立。在 \(R_{m-1}\le R\le R_m\) 上，新增各极点的总轴振幅至多
\[
 C_\gamma\sum_{i<m}\sqrt{R_i/R}
       +C_\gamma\sum_{i\ge m}\sqrt{R/R_i}\le C_\gamma .
\]
后一界也适用于新增极点对 \(P_R\) 的贡献（单极点质量 \(b\)、长度 \(L\) 的贡献至多 \(Cb\min(\sqrt R,L/\sqrt R)\)）。因此原谱的 \(p_*=3/2\) 及全尾 \(A(R)^2/B_R\to0\) 保持。

在 \(R_n\)，原分峰组的端点权 \(L_1(R_n)\) 有界，由加权 \(\ell^2\) 卷积证明；新增极点贡献的平方根可用刚才两几何级数上盖，仍有 \(L_1(R_n)=O_\gamma(1)\) 且 \(H_{R_n}=\Theta_\gamma(1)\)。对 \(P_{R_n}\) 过去各分峰组按 \(\sum_{m\le n}\sqrt{N_mR_m/R_n}\le C\sqrt{N_n}\) 上盖，未来组按 \(\sum_{m>n}\sqrt{R_n/R_{m-1}}\le C\) 上盖。本组全部 \(N_n\) 个极点也给匹配下界，所以 \(P_{R_n}\asymp\sqrt{N_n}\)。该组首峰所在的固定倍率壳自身给 \(B_{R_n}\ge c2^{a_n}/\sqrt{N_n}\)。特别是
\[
 H_{R_n}^{60}S_{R_n}^{64}/(1+\log B_{R_n})
       \le C_\gamma \frac{(1+\log(2+a_n))^{32}}{a_n}\ \longrightarrow0 .
\]

但在每一固定 \(t>0\) 的宏观格频率，
\[
 R_n^{-3/2}F(t/R_n^2)\longrightarrow 2/t+\gamma/(1+t).
\]
较早分峰组的贡献至多 \(C R_n^{-3/2}\sum_{m\le n} 2^{N_m}\sqrt{R_m/N_m}\,L_m/\sqrt{N_m}=o(1)\)，由 \(2^{N_n-a_n}\to0\) 和组间几何递增。其余未来组由 \(t^{-1}\sqrt{R_n}\sum_{m>n,h} b_{mh}\) 控制，只有 \(m=n+1\) 保留，其全部长度均远大于 \(R_n\)，极限为 \(2/t\)。新增极点中只有第 \(n\) 枚保有非零贡献，恰为 \(\gamma/(1+t)\)。故实际尺度谱中保有固定份额 Yukawa 核，归一化后亦与无质量谱有差异。所有比较涉及同一格上的一个正协方差。这里没有赋予它 Ising 四点、有限图换源或原磁删域恒等式。
