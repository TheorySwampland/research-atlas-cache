# 完整切面在远离两磁窗处的取向与截断

取原来切向错开 \(1.5e_1\) 的两枚固定正磁窗。切面取格距 \(1/R\)，法向 \(n=e_3\)，切向 \(q=e_1\)。使用[原切面四点连通差](cut-connected-response.md)的记号。\(M_\pm\) 是两种取向的真实折叠磁臂联合质量，\(A_\pm\) 是相应两腿均值的乘积，均已含 \(2\gamma R/A_R^2\) 以及两磁窗的求和；\(B_\pm=\theta_\beta A_\pm-M_\pm\)。写 \(X(U)\) 表示只对切面集合 \(U\) 的面元求和。沿原接触有统一正下界的一列尺度，有常数 \(a>0\) 与 \(R^{1+a}\le L\le R^{1+1/28}\)，使下述估计发生在同一切面矩形
\[
 U_L=\{.70L\le x_q\le .75L,\ |x_2|\le\eta L\},
 \qquad \eta>0\ \text{固定}.
\]
这个矩形到两枚磁窗的**宏观距离趋向无穷**。其四点连通读数中的两份非负余量满足
\[
 B_+(U_L),\ B_-(U_L)\ \asymp\ \frac{R^5\chi_L^2}{\chi_R L^6}
       \ \ge c R^{1/6},\qquad
             |A_+(U_L)-A_-(U_L)|\le C R\chi_R/L^3=o(1).             \tag{1}
\]
即使把完整切面截到任一固定宏观半径，两笔剩余取向也各自有发散的漏量。按原符号相减后，已知的乘积配对在该处已达到绝对 \(o(1)\)，所缺的是实测的 \(B_- - B_+\)。

## 远处法向一格差的下界

平移法向坐标原点到切口。对磁端到近壁层的深度 \(h\)，令
\[
 d_h(j,s)=\tfrac12[G(jq+se_2+hn)-G(jq+se_2+(h+1)n)],\quad
 s_h(j,s)=\tfrac12[G(jq+se_2+hn)+G(jq+se_2+(h+1)n)] .
\]
这是两份条件磁腿的均值。磁端的深度分别在固定的 \([cR,CR]\)。先取 \(L\) 为满足 \(Q(L)-Q(2L)\ge c_0\chi_L/L^3\) 的二进尺度，\(Q(j)=G(jq)\)。对 \(.65L\le j\le .85L,\ |s|\le 2\eta L,\ h=o(L)\)，有
\[
                d_h(j,s)\asymp (h+1)\chi_L/L^5,\qquad
                s_h(j,s)\asymp\chi_L/L^3 .                          \tag{2}
\]
普通腿的下界由 \(\ell^1\) 距离小于 \(L\) 与 MMS 得到。先作 \(q\) 向转移。固定 \(j\) 时，\(G(jq+se_2+hn)\) 是二维非负横动量测度 \(\nu_j\) 的 Fourier 系数，测度关于两坐标各自反射不变，总质量 \(Q(j)\)。取 \(k=\lceil K L\rceil\)，固定 \(K\) 充分大。滑动红外界给 \(G(jq+kn)\le C\chi_L/(K L^3)\)，而 \(Q(j)\ge c_0\chi_L/L^3\)。以 \(1-\cos(kp)\le k^2(1-\cos p)\) 比较两种位移，得到
\[
            \int(1-\cos p_n)\,d\nu_j\ge c\chi_L/L^5.                 \tag{3}
\]
另一方面，\(\int(1-\cos p_i)^2\,d\nu_j\le C\chi_L/L^7\) 对 \(i=2,n\) 成立。它等于常数倍的纯四阶格差。在此及以下，离原点 \(\asymp l\) 且某坐标分量最大时，任意固定 \(m\) 阶混合单步差由 \(C_m\chi_l/l^{3+m}\) 上盖。简述证明，取最大轴 \(v_3\) 及该轴与两个横轴之和为 \(v_1,v_2\)；只在横坐标小于最大轴一半的方向使用对角基，另一个横坐标若已大则直接使用其坐标基。亦可对每个横轴选与其投影同号的对角方向，使纵深一致有下界。该整数基行列式为 \(\pm1\)。三方向正转移给纯 \(k\) 阶差 \(C_k l^{-k}\chi_l/l^3\)。以尺度 \(l\) 的光滑截断在基坐标小盒内延零，沿最大 Fourier 坐标作任意固定阶分部求和。逆变换乘总阶 \(m\) 的差分乘子后取 \(k>m+3\)，即得所用的混合差。该证明直接用于单份 \(G\)。[原正转移及格点 Fourier 截断，式 (2) 后](https://github.com/TheorySwampland/ising-model-cache/blob/b2ef79f6bbf86113a6db0487b5acdc3b577e9d9d/research/critical-3d-ising-stress-renormalization/work/current-orientation-difference.md)

在 (3) 中乘 \(\cos(s p_2)\)，损失至多 \(s^2\int(1-\cos p_2)(1-\cos p_n)d\nu_j\le C s^2\chi_L/L^7\)，最后用 Cauchy–Schwarz。故取 \(\eta\) 小仍保留正下界。再用整数 \(h\ge0\) 的一致三角估计
\[
 |\cos(hp)-\cos((h+1)p)-(2h+1)(1-\cos p)|
              \le C(h+1)^3(1-\cos p)^2 .
\]
此式由 \(\sin((2h+1)p/2)\) 的线性近似得到，误差在 \(|p|\le\pi\) 由 \(C(h+1)^3|\sin(p/2)|^3\) 控制。故 (2) 中差腿相对多出的费用至多 \(C(h+1)^2/L^2=o(1)\)。

## 原磁权下的绝对远尾与带符号远尾

对于任一切面点 \(x\)，记 \(l=|x|_\infty\ge C_0 R\)，以磁窗中心的固定共同原点作切向坐标。源到该点的切向距离亦为 \(\asymp l\)。由法向反射偶性，在零法向坐标处，一步法向差是中心二阶差的一半。从零法向坐标逐层相加二阶差，利用上一节的固定阶格差界，可得
\[
 |d_h|\le C(h+1)\chi_l/l^5,\quad
 |\nabla_q d_h|\le C(h+1)\chi_l/l^6,\quad
 |s_h|\le C\chi_l/l^3,\quad |\nabla_q s_h|\le C\chi_l/l^4 .         \tag{4}
\]
这也给 (2) 的上界。切面在宏观坐标有固定正缓冲，局部条件 FKG 与有限半盒改道已给
\(c_*\theta_\beta A_\pm\le B_\pm\le\theta_\beta A_\pm\)、\(0\le M_\pm\le\theta_\beta A_\pm\)，按每种取向、逐面元成立。[条件标记比较 (2)–(2a)](cut-connected-response.md)

设 \(R/L\to0\)。在 \(U_L\) 上每个实际磁端的两个切向坐标（沿 \(q\) 取绝对值）对 \(x\) 和 \(x+q\) 都处于 (2) 的范围，因而各取向的乘积均为 \(\asymp R\chi_L^2/L^8\)。两枚正磁窗的原权和各为 \(\asymp R^3\)，\(A_R^2=R^3\chi_R\)。再计入 \(\asymp L^2\) 个面元及原 \(2\gamma R\) 因子，就得到 (1) 中 \(B_\pm\) 的双边界。这一步只对 \(L\) 要求轴向落差。

在任意远处子集 \(U\subseteq\{|x|_\infty\ge L\}\)，对每种取向用 (4) 的第一个和第三个界；若先相减，乘积差则逐面元含一个 \(q\) 向格差。按 \(l,2l\) 二进壳计数，得到
\[
 \begin{split}
 A_\pm(U)&\le \frac{CR^5}{\chi_R}\sum_{l=2^jL,\ j\ge0}\chi_l^2/l^6
                    \le CR\chi_R/L^2,\\
 |A_+(U)-A_-(U)|&\le \frac{CR^5}{\chi_R}\sum_{l=2^j L,\ j\ge0}\chi_l^2/l^7
                    \le CR\chi_R/L^3 .                               \tag{5}
 \end{split}
\]
最后用滑动红外 \(\chi_l\le C(l/R)^2\chi_R\)。第二行分别将 \(d_h(x)s_l(x+q)-d_h(x+q)s_l(x)\) 及交换两端后的项按两份格差打开；这里两份腿各自平移自己对应的磁端。不须沿 \(U\) 边界分部求和。第一行和 \(M_\pm\le\theta_\beta A_\pm\) 同时控制真实切面电流的绝对远尾。故沿所有尺度，取 \(L/\sqrt{R\chi_R}\to\infty,\ L\ge C_0R\)，便可在绝对 Ward 精度内把整面截成有限方块。用到原两点上界的地方均见[切面磁腿估计 (3)](flat-flux-exhaustion.md)。

若沿用[原仓的经典二点留数](fixed-shift-spectrum.md)，并处在 \(\lim_{j\to\infty} jQ(j)=A_c>0\) 的分支，则每个充分大的二进 \(L\) 都满足上述落差，\(\chi_R\asymp R^2,\chi_L\asymp L^2\)。对任意 \(L/R\to\infty\)，取一枚在 \([2L,4L]\) 中的二进尺度，(1) 的矩形完全在半径 \(L\) 以外。结合 (5)，得到完整外区的双边界
\[
          B_\pm(\{|x|_\infty>L\})\asymp R^3/L^2 .
\]
所以在这个分支，逐取向把两笔 \(B_\pm\) 的尾都截到绝对 \(o(1)\) 所需的半径恰是 \(L/R^{3/2}\to\infty\)。两笔相减后的截断可能更快，判定它需要真实接法的相对方向。

原上窗恰是下窗法向反射后平移 \(m q,\ m=3R/2\)。在这组实际磁权上，(5) 第二行还可改进为
\[
              |N_R^{\rm pair}(U)|\le C R^2\chi_R/L^4
                         \quad (U\subseteq\{|x|_\infty\ge L\}).      \tag{6}
\]
这里按实际面元直接截断。以 \(d(x),s(x)\) 记折叠后下磁窗的两条均值磁腿，先不除以 \(A_R\)。上磁窗的对应腿恰为 \(d(x-mq),s(x-mq)\)，射线法向深度相同。令 \(\Delta u(x)=u(x+q)-u(x)\)，\(\tau u(x)=u(x-mq)\)，并写 \(W(u,v)=u\Delta v-v\Delta u\)。在 \(2\gamma R/A_R^2\) 单位下，每个面元的配对为
\[
            W(d,\tau s)-W(\tau d,s)
               =W(d,(\tau-1)s)-W((\tau-1)d,s).
\]
因 \(m=O(R)\) 且 \(l\gg R\)，沿平移路径的各点与磁端相距 \(\asymp l\)。对 \(j=0,1,2\)，(4) 的同一格差证明给 \(|\Delta^j d|\le C R^4\chi_l/l^{5+j}\)、\(|\Delta^j s|\le C R^3\chi_l/l^{3+j}\)，已含每窗的 \(O(R^3)\) 个格点。对 \(\tau-1\) 沿 \(m\) 步求和，于是每个 \(W\) 都比原来的单步有向差多一因子 \(C m/l\)。对二进壳求和即得 (6)。这个额外抵消使用原窗的镜像平移关系；真实联合磁臂依赖同一随机域，其切面腿不能按这一确定卷积平移。

## 使两个距离同时有磁落差

给出 (1) 中所需尺度对的选择，以保证 \(R\) 的原接触也有正下界。固定 \(1<d<4/3\)。\(\chi_N/N^d\) 上创新高的整数 \(N\) 满足 \(\chi_{\lfloor cN\rfloor}\le c^d\chi_N\)（固定小 \(c\)）。从内外盒质量之差及 MMS 得 \(Q(\lfloor cN\rfloor)\ge c'\chi_N/N^3\)，而 \(Q(\lceil K N\rceil)\le C\chi_N/(K N^3)\)。固定充分大的 \(K\)，在这两个端点外各取最近的二进点，逐相邻二进差望远镜便有一枚 \(k\asymp N\) 满足 \(Q(k)-Q(2k)\ge c_1\chi_k/k^3\)，常数固定。至 \(2^t\) 的记录值对数由 \(\chi_N\ge cN^{4/3}\) 至少线性增长。一倍频区间内记录值的增长有固定倍数上界，因为 \(\chi_{2N}\le C\chi_N\)。于是含记录的倍频区间下标有正下密度。每个这样的区间在其固定整数邻域内有上述好二进点，故好二进下标也有正下密度。[记录尺度论证与临界输入](native-shell-balance.md) · [原窗非零接触的尺度判据](flat-flux-calibration.md)

因此无穷多个整数区间 \([t,2t]\) 各含至少 \(c_2 t\) 枚好下标（否则在二进整数区间相加违背上述密度）。将其均分成固定的 64 段，至少一段含 \(c_2 t/64\) 枚好下标。从该段的最小与最大好下标 \(i,j\) 即得 \(c_3 t\le j-i\le t/64+2\)。取 \(R=2^i+2,\ L=2^j\)。对某个固定 \(a>0\) 有 \(R^{1+a}\le L\le R^{1+1/28}\)，而 \(R\) 正是原窗的非零接触尺度。最后用 \(\chi_R\le\chi_L\) 及 \(\chi_L\ge cL^{4/3}\)，有 \(R^5\chi_L^2/(\chi_R L^6)\ge c R^5/L^{14/3}\ge cR^{1/6}\)，证明 (1)。这给出了远区与已知接触在同一列格距上必须同时面对的两种量级。到达固定系数还需要 \(r(B_--B_+)=\mathcal C_R-r\theta_\beta N_R^{\rm pair}+o(1)\) 在整面成立。
