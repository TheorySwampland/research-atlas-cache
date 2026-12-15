# 热窗的绝对磁化与正曲率

固定[原格模型](../../../problem.md)，沿用[绝对磁化判据](absolute.md)的 $M_a$、$\mathcal P$ 和 C。这里只用零场、正相关、平移不变、Wick 上盖和滑动红外界。把 $t=a^{-2}$ 当作热时间，**以下曲率都在普通热时间上取**。

## 同时控制原格斜率与曲率

令 $p(x)=(4\pi)^{-3/2}\exp(-|x|^2/4)$。每次取独立的题定无限格，令 $U_{jl}(t)$ 为 $M_{1/\sqrt t}(p)$ 的独立副本，$V_f(t)=M_{1/\sqrt t}(f)$ 再用一份独立的格。取一个充分大的**固定**整数 $m$，置
$$
 B(t)^2=\sum_{j\ge1}2^{-j}\frac1m\sum_{l=1}^m U_{jl}(t)^2,
 \qquad
 H_f(t,\lambda)=E\sqrt{B(t)^2+\lambda V_f(t)^2},
 \qquad h_f=\log H_f.                                            \tag{1}
$$
写 $H_0(t)=EB(t)$、$h_0=\log H_0$。所有原始读数均为一阶绝对矩。任一欧氏范数可对独立标准高斯系数作线性组合，取绝对值再对系数平均，乘 $\sqrt{\pi/2}$。下面的整数检验只需每个热时间 $n$ 用 $O(\log n)$ 份格。亦可采用文末固定份数版。

有常数 $0<c<C_*<\infty$，使每个 $f\in\mathcal P$ 都有 $\lambda_f>0$，在 $0\le\lambda\le\lambda_f$ 和 $t\ge2$ 上
$$
 c\le -t\partial_t h_f\le C_*,
 \qquad
 c\le t^2\partial_t^2 h_f\le C_*,
 \qquad
 \max_{0\le k\le2} t^k|\partial_t^k(h_f-h_0)|\le C_f\lambda .     \tag{2}
$$
因而新单位严格下降，且它的对数严格凸。即使 $f$ 本身不径向或离热窗中心很远，仍可用同一个 $m$。这些是全尾估计，不需先选好格距。

令 $w_n(f,\lambda)=h_f(n-1,\lambda)-2h_f(n,\lambda)+h_f(n+1,\lambda)$，$w_n(0)$ 用 $h_0$ 定义。两边的 $w_n$ 都在 $[c'/n^2,C'/n^2]$ 内。取 $d_n=w_n(f,\lambda)-w_n(0)$。对每个固定 $f$ 和每个上述 $\lambda$，
$$
 \sup_{3\le M\le N}\left|\sum_{n=M}^N n d_n\right|\le C_f'\lambda .
                                                                    \tag{3}
$$
在相同的原格上有
$$
 \boxed{\quad \mathrm C\quad\Longleftrightarrow\quad
  \text{每个 }f\in\mathcal P\text{ 和每个 }0<\lambda<\lambda_f
  \text{ 都有 }\sum_{n\ge3}n d_n\text{ 收敛}.\quad}                \tag{4}
$$
每个 $f$ 的 $\lambda$ 集合可换成在 $(0,\lambda_f)$ 内有聚点的任意子集。只需对该集合逐个证 $\sum n(d_n)_+<\infty$ 或 $\sum n(-d_n)_+<\infty$，允许每次选不同符号。甚至只需对任意分块 $[b_i,b_{i+1})$ 先把 $n d_n$ 带号求和，再取单侧可和，前提是 $b_{i+1}/b_i\to1$。由 (2)，块内任一段的加权绝对和至多 $C_f\lambda\log(b_{i+1}/b_i)+O_f(\lambda/b_i)$。

这与[早期的轴向三距离](../../20261209-axial-chord-error/ATTEMPT.md)有两处区别。这里比较两份各自严格定号、同阶的曲率，且只用相邻三个整数热时间。检验对全部磁场律有逆向结论。(3) 仍欠一个尾部趋零才能无条件推出 C。

## 严格下界的格点证明

令 $q(t)=\|M_{1/\sqrt t}(p)\|_2$，$\chi_R=\sum_{\|x\|_\infty\le R}E\sigma_0\sigma_x$。用 [Aizenman 与 Duminil-Copin 定理 5.6 式 (5.24)](https://arxiv.org/pdf/1912.07973#page=28) 的 $\chi_R\le C(R/r)^2\chi_r$，$1\le r\le R$。热窗两份系数在相对位移 $z$ 的卷积与 $t^{-3/2}e^{-|z|^2/(8t)}$ 相差有界正倍数，因为配方后的中心在半格，宽 $\sqrt t\ge1$。在 $\|z\|_\infty\le\sqrt t$ 下估，在外部二倍环上求和上估，有
$$
 q(t)^2\asymp t^{-3/2}\chi_{\sqrt t},
 \qquad
 c_0 L^{-3/2}\le q(Lt)^2/q(t)^2\le C_0 L^{-1/2}\qquad (L,t\ge1). \tag{5}
$$

以 $\gamma$ 表示原格的平移协方差谱，取频率 $\xi\in[-\pi,\pi)^3$。高斯求和给出精确等式
$$
 q(t)^2=\int\left(\sum_{k\in\mathbb Z^3}
                  e^{-t|\xi+2\pi k|^2}\right)^2\gamma(d\xi)
       =\int_0^\infty e^{-tE}\,\mu(dE).
$$
正测度 $\mu$ 用全部两两频率的平方和推前，含所有别名项。按 $e^{-tE}\mu(dE)/q(t)^2$ 取样，置 $T=tE$。则
$$
 -t(\log q)'=ET/2,\qquad t^2(\log q)''=\operatorname{Var}(T)/2 . \tag{6}
$$
这里 $E$ 在期望号位置表示期望。$Ee^{T/2}$ 由 (5) 一致有界。取固定大 $L$ 使 $Ee^{-(L-1)T}\le1/4$，则某个固定 $u>0$ 有 $\Pr(T>u)\ge1/2$。另取固定更大 $K$，由 $\Pr(T<u/2)\ge c_0 K^{-3/2}-e^{-(K-1)u/2}>0$ 得到第二个分离区间。故 (6) 两量都有与 $t$ 无关的严格正下界。

对 $U=U_{jl}$ 和 $V=V_f$，每个固定 $k$ 与 $r\ge1$ 都有
$$
 \|t^k U^{(k)}\|_r+\|t^k V^{(k)}\|_r\le C_{k,r,f}q(t).           \tag{7}
$$
逐次求导只改动 Schwartz 窗，用[铺盒与矩界](absolute.md#格点输入与紧性)。独立性与单个方差计算给出 $0\le k\le2$ 时
$$
 \big\|t^k\partial_t^k(B^2-q^2)\big\|_2\le C m^{-1/2}q^2 .
$$
这些量在每个固定 $L^r$ 中也有一致的 $O_r(q^2)$ 上盖，故对任一固定有限 $r$ 其相对误差在 $L^r$ 中一致趋零。

还须防止小分母。固定 $t$，令 $J$ 为首个组均方 $m^{-1}\sum_l U_{jl}^2\ge q^2/2$ 的指标。由四阶上盖及独立性，
$$
 \Pr(J>j)\le(8/m)^j,\qquad B/q\ge2^{-(J+1)/2}.
$$
给定 $b$，只要 $m$ 足够大，$E(q/B)^b$ 一致有界。以下固定 $b=32$ 即够。因而在 $C=B^2+\lambda V^2$ 的平方根公式
$$
 (\sqrt C)'=C'/(2\sqrt C),\qquad
 (\sqrt C)''= C''/(2\sqrt C)-(C')^2/(4 C^{3/2})
$$
中，可先加正数到 $C$，求导再去掉正数。确实 $C\ge B^2$，配合 (7) 及逆矩上盖得到局部一致可积性。以 $B^2/q^2$ 小于 $\eta$ 与否分割，第一部分由逆矩给出一致消失的尾，第二部分导数公式的正数正则化误差一致趋零。因此期望有连续二阶导数。

先取 $\lambda=0$。把上式的 $C,C',C''$ 分别用 $q^2,(q^2)',(q^2)''$ 替代，用同一分割或 Hölder 得 $t^k(EB-q)^{(k)}/q=o_{m\to\infty}(1)$，$0\le k\le2$，一致于 $t\ge2$。固定足够大 $m$ 后，(6) 保留严格余量。再在平方根导数式中对 $\lambda$ 求一次偏导，最坏分母为 $B^5$，仍由 (7) 与逆矩控制。故 $t^k|(H_f-H_0)^{(k)}|\le C_f\lambda q$。取对数并缩小 $\lambda_f$ 即得 (2)。

## 曲率的带号尾与全场

写 $v(t)=h_f(t,\lambda)-h_0(t)$，$e_n=v(n)-v(n+1)$。则 $d_n=e_{n-1}-e_n$ 且
$$
 \sum_{n=M}^N n d_n=
 [v(M-1)+(M-1)e_{M-1}]-[v(N)+Ne_N].                              \tag{8}
$$
由 (2) 得 (3)。若 (8) 有极限，$s_N=v(N)+Ne_N$ 便有极限。利用 $v$ 有界和 $s_N/(N(N+1))=v(N)/N-v(N+1)/(N+1)$，得到 $v(N)\to\lim s_N$。由 (2) 插值到全部实 $t$。反之若 $v(t)$ 收敛，$Nv'(N)\to0$，因为 $v(e^u)$ 的二阶导有界，若一阶导不趋零便在固定长度短段上出现与收敛矛盾的增量。于是 $Ne_N\to0$。

若 C 成立，先只留有限个 $j$，用场律收敛和矩界对 (1) 取极限。截到 $j\le J$ 时误差至多 $2^{-J/2}q(t)$，且 $H_0\asymp q$。故 $v(t)$ 有极限。反向，沿任意两枚共同单位下的子列场 $X,Y$，同样截尾得到
$$
 \frac{E\sqrt{B_X^2+\lambda X(f)^2}}{E B_X}
 =
 \frac{E\sqrt{B_Y^2+\lambda Y(f)^2}}{E B_Y}.                      \tag{9}
$$
各自的 $B_X,B_Y$ 按 (1) 用对应独立副本定义。两边在 $\Re\lambda>0$ 全纯，取主平方根，根号内恒零的样本贡献取零。紧集上被 $B_X+C|X(f)|$ 或其 $Y$ 版本控制。因此 (9) 由有内聚点的集合延到所有正 $\lambda$。除以 $\sqrt\lambda$ 令 $\lambda\to\infty$，得 $E|X(f)|/EB_X=E|Y(f)|/EB_Y$。由[绝对磁化判据 (1)](absolute.md) 即得 C。

在每个整数 $n$，可将 (1) 截到 $J_n=\lceil 10\log_2(2+n)\rceil$ 组。上面的截尾界给出 $O(n^{-5})$ 的对数误差，对 (4) 绝对可和，也在所有充分大的 $n$ 保留 $w_n\asymp n^{-2}$。

## 固定份数版

若希望每个整数只取完全相同的 $m+1$ 份格，可在 (1) 中把 $B^2$ 换成一组均方 $m^{-1}\sum_{l=1}^m U_l^2$，$m$ 仍取充分大后固定。保留 (4)、$w_n\ge c/n^2$、$-h_f'\asymp t^{-1}$ 几乎处处，以及 (3) 的右端换成常数。这里不主张点态二阶导上界。

证明时令 $D=m^{-1}\sum_l U_l^2+\lambda V_f^2$，先看 $H_\epsilon=E\sqrt{D+\epsilon}$。在 $t$ 的任一紧区间取 $0<\epsilon\le\epsilon_0\inf q^2$。由于
$$
 (\sqrt{D+\epsilon})''
 =\frac{|W'|^2-(W\cdot W')^2/(D+\epsilon)}{\sqrt{D+\epsilon}}
      +\frac{W\cdot W''}{\sqrt{D+\epsilon}}\ge -|W''|,
 \qquad W=(m^{-1/2}U_1,\ldots,m^{-1/2}U_m,\sqrt\lambda V_f),
$$
坏集 $B^2<q^2/2$ 对 $H_\epsilon''$ 的负贡献不超过 $C_f\sqrt{8/m}\,q/t^2$。若 $\lambda$ 先限到使 $\sqrt\lambda\,\|t^kV_f^{(k)}\|_r\le q$（只需有限多项），该处常数与 $f$ 无关。对 $H_\epsilon,H_\epsilon'$ 同样用 $|W|+\sqrt\epsilon,|W'|$。在好集上用上一节的均方近似即可，不需要逆矩。因此先取大 $m$，再缩小 $\lambda_f,\epsilon_0$，有 $-t(\log H_\epsilon)'\asymp1$、$t^2(\log H_\epsilon)''\ge c$。去正则化保留前者的区间积分界和后者的分布下界。这给出所述离散不等式。

(8) 仍给出充分性。必要性用 C 之下 $H_f(Lt,\lambda)/H_f(t,\lambda)\to L^{-\Delta/2}$，由共同单位下的场律收敛和换格距得到。由 $h_f$ 的凸性，$n[h_f(n)-h_f(n+1)]$ 夹在由 $[n,Ln]$ 和 $[n/L,n]$ 算出的两个负割线斜率乘 $n$ 之间，固定 $L>1$ 先送 $n\to\infty$ 再令 $L\downarrow1$，即得极限 $\Delta/2$。$h_0$ 同理，故 (8) 收敛。固定份数时也可以先在块内求和再取单边，但为保证任意块内部分和消失，另需对缩短块内的斜率跳动有一致控制。

## 固定倍率的块内抵消

实际上，两种版本都可采用固定相对宽度的块。令
$$
 N_{2j}=6^j,\qquad N_{2j+1}=2\cdot6^j,\qquad
 R_i(f,\lambda)=\sum_{N_i<n\le N_{i+1}}n d_n .
$$
则 (4) 右侧的级数可换成 $\sum_{i\ge2} R_i(f,\lambda)$。只证对各 $f,\lambda$ 有 $\sum_i (R_i)_+<\infty$ 或 $\sum_i(-R_i)_+<\infty$ 亦足够。这里 $d_n$ 在块内可反复换号。

由 (8)，充分性只须证明沿 $N=N_i$ 的
$$
 S_N(f,\lambda)=v(N)-N[v(N+1)-v(N)]
$$
有极限便足以选择全场。困难在于只取稀疏端点时，第二项不能直接略去。

### 解析延拓与移动窗

对于任一固定 $f$，$S_N$ 在 $\Re\lambda>0$ 上构成局部一致有界的全纯族。确实，$\log H_f$ 取主支，根号的实部至少为 $B$，而 $H_0\asymp q$。在任一紧复参数集上，
$$
 (b,z)\longmapsto\sqrt{b^2+\lambda z^2},\qquad b\ge0,\ z\in\mathbb R
$$
有一致 Lipschitz 界，因为复数模的平方根在这里至少为 $c(b+|z|)$。结合 (7)，$H_f(N+1,\lambda)-H_f(N,\lambda)=O(q(N)/N)$。故只要在实参数集的一个内聚点附近逐项收敛，正则族抽取与恒等定理就给出每个正 $\lambda$ 上的收敛，不再限于小参数。

对 $s\in\mathbb R$ 取 $f_s(x)=e^{-3s/2}f(e^{-s/2}x)$，于是 $V_{f_s}(N)=V_f(Ne^s)$。记 $v_N(s,\lambda)=h_{f_s}(N,\lambda)-h_0(N)$、$u_N=\log(1+1/N)$、$r_N=N[h_0(N+1)-h_0(N)]$。在每个紧 $s$ 区间上一致有
$$
 S_N(f_s,\lambda)=
 v_N(s,\lambda)-N[v_N(s+u_N,\lambda)-v_N(s,\lambda)]
       +r_N+O_f(\lambda^{-1/2})\qquad (\lambda\ge1).                \tag{10}
$$
这里 $O_f$ 的常数也依赖紧区间。事实上 $V_{f_s}(N+1)=V_{f_{s+u_N}}(N)$，故换元后只需更换 $B(N+1)$ 与 $B(N)$。用 (7) 与均方范数三角不等式，期望误差至多 $Cq(N)/N$。取对数时分母至少为 $\sqrt\lambda E|V_f((N+1)e^s)|\gtrsim_f\sqrt\lambda q(N)$，得到 (10)。

### 从稀疏端点的值及斜率恢复子列场

在 $N_i$ 中取两条子列，在同一固定正窗 $g$ 的绝对矩单位下分别得到 $X,Y$，并抽得 $r_N\to r_X,r_Y$。用 (7)、截尾及测试连续性，$v_N(s,\lambda)$ 沿第一列在紧 $s$ 区间上一致收敛到
$$
 v_X(s,\lambda)=\log\frac{E\sqrt{B_X^2+\lambda X(f_s)^2}}{E B_X}
$$
以及第二列的 $v_Y$。对 (10) 以任意紧支光滑 $s$ 测试积分，左边两列极限相同，因为逐点相同且在紧区间一致有界。差商移到测试上，$N u_N\to1$。再令 $\lambda\to\infty$，减去两边共有的 $\tfrac12\log\lambda$。于分布意义得到
$$
 (1-\partial_s)(L_X-L_Y)=r_Y-r_X,\qquad
 L_X(s)=\log\frac{E|X(f_s)|}{E B_X}.                              \tag{11}
$$
由 (5) 及正窗可比，$L_X,L_Y$ 的绝对值至多 $C_f(1+|s|)$。故 (11) 的齐次解 $c_fe^s$ 必消失，$L_X-L_Y$ 是与 $f$ 也无关的常数。取 $f=g,s=0$ 得 $E|X(f)|=E|Y(f)|$ 对所有正窗成立。

此处尚无全格距收敛，不能先引用全格距下的尺度律。不过 (5) 直接给 $E|X(f_s)|^2+E|Y(f_s)|^2\le C_f e^{-s/2}$，$s\ge0$。这已给出[稀疏副本 (5) 及其后证明](absolute.md#只用红外界得到稀疏副本)所需的上盖，取 $s=2\log L$，由 FKG 和远窗恢复即得 $X,Y$ 同律。

最后，$N$ 到 $bN$ 的换元把子列律 $X$ 送到 $f\mapsto X(f_{\log b})/E|X(g_{\log b})|$，并在 $b>0$ 连续。这是一族乘法群作用。因 $N_{i+1}/N_i$ 交替为 $2,3$，两倍率都固定刚才的唯一子列律，从而稠密性迫使每个正倍率都固定。任意充分大的热时间位于某个 $[N_i,3N_i]$，再抽倍率的极限即给 C。截断版本的 $O(n^{-5})$ 误差不影响 (10) 前的端点收敛。
