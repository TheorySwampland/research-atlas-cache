# 整个临界有效作用的双边增长律

## 1　候选定理

沿用[分盒稿 (1)–(8)](cellcost.md)及[全局反演](criticalfredholm.md)的输入。另用题定格的正壁磁化上盖，见[内外混合][arm]。$X$ 遍历全部实际磁切线，二点取 $G(1)=1$。记
$$
       \Phi_X(0)=0,\qquad
       \Phi_X(g(r))=r^{-3},\quad g(r)=\sqrt{G(r)},\qquad
       \mathcal E_X(m)=\langle m,J_X^{-1}m\rangle .
$$
$g$ 严格递减取遍正轴，由径向正 Laplace 表示与滑动幂。$\Phi$ 不必凸，换成等价凸函数不影响本页。特别 $t\ge1$ 时
$$
          c t^{3/\beta}\le \Phi(tu)/\Phi(u)\le C t^{3/\alpha},
                       \qquad u>0 .                                \tag{1}
$$
$P_X(f)=\log E e^{X(f)}$，$\Gamma_X$ 是真勒让德对偶，$\Gamma_X(0)=0$。在整个实磁化空间 $H_X'$ 上有

$$
 \boxed{\qquad \Gamma_X(m)\asymp
          \mathcal E_X(m)+\int_{\mathbb R^3}\Phi_X(|m(x)|)\,dx .
        \qquad}                                                     \tag{2}
$$

常数与切线、大小、形状、尺度和正负号无关。左边是完整的非高斯有效作用。右边一个二次项只用磁二点的逆，另一个局域势也只用同一磁二点。这里是乘法比较，不能微分这个不等式以确定四阶顶角或应力。若某条切线上 $g(r)=r^{-\Delta}$，则右边可写为
$$
       \|m\|_{\dot H^{3/2-\Delta}}^2+\|m\|_{3/\Delta}^{3/\Delta}.
$$
该特例不用于证明。以下省略下标 $X$。先取光滑紧支 $m$。

## 2　下界

次高斯给出二次部分。局域项用均匀格压。写 $p_{\rm lat}(t)$ 为均匀实场每站压力增量，$g_s$ 为原格磁单位。对 $0<t\lesssim(s^3g_s)^{-1}$，均匀磁化至多 $C g_s$。直接给中心距 $s$ 正壁，零场磁化用正壁上盖，磁场增量用 GHS 和真空二点和上界 $C s^3g_s^2$。因而
$$
                   p_{\rm lat}(c/(s^3g_s))\lesssim_c s^{-3}.
$$
对任意有限支撑实格源 $h$，
$$
       \log E e^{\sum h_x\sigma_x}\le\sum_x p_{\rm lat}(|h_x|).
$$
先用非负偶磁矩逐项取绝对值。对非负表，把它截顶到 $t$ 再求导，每个活跃站的磁化至多均匀 $t$ 的磁化，积分即得。

传至实际切线。记 $U(r)=1/M(r)=1/(r^3g(r))$，令 $\Psi(u)=\int_0^u g(r_v)\,dv$，其中 $r_v$ 为 $U(r_v)=v$ 的一个选择。可换可比的单调尺度表，准确做法是以 $\sup_{s\ge r}U(s)$ 代 $U(r)$ 后取广义逆，仍有 $U(r_v)\asymp v$。则
$$
       \Psi(U(r))\asymp r^{-3},\qquad
       \Psi^*(g(r))\asymp r^{-3}.                                 \tag{3}
$$
确实 $\Psi$ 的斜率非降，滑动幂给斜率在固定足够大倍率上至少加倍。积分和逆斜率积分各与端点矩形可比。实轴用偶延拓。对紧支光滑实源，
$$
                         P(f)\le C\int\Psi(|f|).
$$
沿实现列在上述格压界取 $s=\lfloor rR\rfloor$，$g_s/g_R\to g(r)$，先对有限值的阶梯上盖应用，再逼近 $|f|$。勒让德上确界可用光滑逼近有界可测的逐点试验，故 $\Gamma(m)\ge c\int\Phi(|m|)$。与二次下界合并即得 (2) 的一侧。

## 3　选局部磁化的可承受半径

定义有限测度
$$
 d\nu(x)=\left(\Phi(|m(x)|)+
          \int\frac{|m(x)-m(y)|^2}{|x-y|^3 V(|x-y|)}\,dy\right)dx .
$$
选定小常数 $\epsilon>0$。若 $\nu(\mathbb R^3)\le\epsilon$，直接用包住支撑的单盒和[分盒下界 (1)](cellcost.md)，具体见第 5 节。否则以 $B(x,r)$ 表最大范数球，置
$$
      100\rho(x)=\inf\{r:\nu(B(x,r))\ge\epsilon\}.
$$
$\rho$ 正且 $1/100$-Lipschitz，原半径 $100\rho$ 的球质量等于 $\epsilon$。选取两两不交的球 $B(x_i,\rho_i/10)$ 的极大族，$\rho_i=\rho(x_i)$。相交估计给 $B(x_i,\rho_i/2)$ 覆盖全空间。取 $Q_i=B(x_i,\rho_i)$ 和从属光滑单位分解 $\chi_i$，$0\le\chi_i\le1,\ |\nabla\chi_i|\le C/\rho_i$。所有 $2Q_i$ 只需固定 $k$ 色即可使同色闭盒互离，因为相遇则半径可比，故交图度有界。在紧支撑上只需有限项。

置 $m_i=\chi_i m$。由[分盒稿 (2)](cellcost.md)和乘积差分，
$$
       \mathcal E(m_i)
         \le C\nu(2Q_i)+\frac C{V(\rho_i)}\int_{2Q_i}|m|^2 .       \tag{4}
$$
两点都在 $2Q_i$ 时直接估计，若有一点在外面就用另一点距该外部至少 $\rho_i$。后一项可一致做小。把 $|m|$ 在 $\delta g(\rho_i)$ 截开，低处付 $C\delta^2$，高处用 (1) 和 $3/\beta>2$ 付 $C_\delta\nu(2Q_i)$。先定小 $\delta$ 再定小 $\epsilon$，可使每个 $\mathcal E(m_i)$ 小于任意给定的正常数。色数不随两参数改变。

累加 (4) 时不能按每盒一个常数计费。代价可能集中在一个点附近，而有任意长的空心环带。下一节证明
$$
            \int\frac{|m(x)|^2}{V(\rho(x))}\,dx
                \lesssim_\epsilon \nu(\mathbb R^3).                \tag{5}
$$

## 4　同时处理任意多处集中

在 $B(x,100\rho(x))$ 中选一组互不相交的球。每次取剩余半径下确界的两倍以内的一枚，并删除与其相交者。下确界正，因有限绝对连续测度对小体积一致小。至多 $N\le\nu(\mathbb R^3)/\epsilon$ 步即结束。令 $F$ 为所选球的中心集，则每个 $x$ 都满足 $d(x,F)\le 300\rho(x)$。因此 (5) 左侧至多为常数乘
$$
                 \int |m(x)|^2/V(d(x,F))\,dx .
$$

对每个二幂 $l$，把距 $F$ 不超过 $l$ 的点覆盖于有限张二幂网格中边长 $8l$ 且含 $F$ 中一点的盒。可在各坐标取端点 $2^j(k+(-1)^j a)$，$a=0,1/3,2/3$，三个坐标独立，逐网格嵌套。长 $2l$ 的区间小于三分之一盒长，故能同盒包住点与最近中心。按 $d(x,F)$ 分档，剩下只需在任一网格证明
$$
      \sum_{Q:\ Q\cap F\ne\varnothing}\frac1{V(l_Q)}
                \int_Q |m|^2
       \lesssim \mathcal E(m)+\int\Phi(|m|)+N .                    \tag{6}
$$
用半开盒避免中心重复。$l_Q$ 是边长。

先扣盒平均 $m_Q$。全部盒的方差项已由 (2) 型二次能量控制，因每对点只会在 $l_Q\gtrsim |x-y|$ 出现，每级付 $C/(l_Q^3 V(l_Q))$。剩下对占有中心的盒求和
$u_Q=|Q|\,|m_Q|^2/V(l_Q)$。取足够大的固定整数 $k_0$，隔 $k_0$ 层建树，按层号模 $k_0$ 分开。一个占用盒若仅有一个占用子盒 $D$，则
$$
 u_D\le \tfrac12 u_Q
       + \frac C{V(l_Q)}\int_Q |m-m_Q|^2.
$$
确实第一系数可取 $2g(l_Q)^2/g(l_D)^2\le 2C 2^{-2\alpha k_0}$，后项常数可依赖 $k_0$。凡有两个以上占用子盒的节点，每棵分层树至多 $N-1$ 个，因这些分裂将不同中心分开且以后不再合并。所有这些节点的子盒至多 $C_{k_0} N$ 个。对它们及任意有限截断的最上层占用盒用
$$
      u_D\le 1+\frac1{V(l_D)}
                     \int_{D\cap\{|m|>g(l_D)\}} |m|^2 .
$$
右侧积分可在全部层、全部盒求和。固定 $x$ 只在 $l_D>g^{-1}(|m(x)|)$ 出现，几何求和后至多 $C\Phi(|m(x)|)$。故在有限截断吸收一半总和，取极限即证 (6) 和 (5)。由 (4)、有限重叠和 (5) 得
$$
                      \sum_i\mathcal E(m_i)\lesssim_\epsilon
                              \nu(\mathbb R^3).                    \tag{7}
$$

## 5　吸收对偶源

对任意实光滑紧支 $f$，每个颜色单独用分盒稿，再平均，得
$$
    P(f)\ge(c/k)\sum_i\min\{N_{Q_i}(f)^2,N_{Q_i}(f)\}.
$$
取前面参数使 $\|m_i\|_{H'}\le c/(2k)$。由
$|\langle f,m_i\rangle|\le N_{Q_i}(f)\|m_i\|_{H'}$，在 $N_{Q_i}(f)\ge1$ 的格子上可直接吸收，余下的逐个配方。于是
$$
       \langle f,m\rangle-P(f)\le C_k\sum_i\mathcal E(m_i)
              \lesssim \mathcal E(m)+\int\Phi(|m|).
$$
小总量情形以 $m$ 自身用一次即可。取上确界得 (2)。这一步对 $f$ 的光滑性只用到了稠密性，未要求最优源有逐点上界。

## 6　全空间和幂精度

给出所需的嵌入细节，避免假设存在临界指数。对 $\mathcal E(m)\le1$ 有
$$
                           \int\Phi(|m|)\lesssim1 .                \tag{8}
$$
对高度 $u>0$，取 $g(r)=u$。低于 $c/r$ 的 Fourier 部分有上确界至多 $C g(r/c)\le C' c^\alpha u$。取 $c$ 小使其至多 $u/2$。由高频二次界
$$
   |\{|m|>u\}|\le 4u^{-2}\int_{|p|>c/r}|\widehat m(p)|^2\,dp .
$$
取二幂 $u$ 乘 $\Phi(u)$ 求和。每个 $p$ 只在 $u\le g(c/|p|)$ 出现，$\Phi(u)/u^2$ 几何增长，故总权至多 $C/W(p)$。这就给出 (8)。由 (1) 推得 $\int\Phi(|m_j-m|)\to0$ 当 $\mathcal E(m_j-m)\to0$。用倍增性、连续性与一致可积性可传积分，或只用倍增性和 Fatou 分别传界。$\Gamma$ 的连续性由全局反演给出。遂得全部 $H'$ 上的 (2)。

令 $t=\|m\|_{H'}\ge1$。由 (8)，
$$
             \sup_{\|m\|_{H'}\le t}\Gamma_X(m)\le C t^{3/\alpha}.
$$
将 $m$ 取为 $f$ 的 Riesz 方向并优化长度，得到此前[统一超线性](criticalprofile.md)没有给出的定量结论
$$
     \boxed{\quad P_X(f)\ge c\min
        \{\|f\|_H^2,\ \|f\|_H^{3/(3-\alpha)}\}.\quad}               \tag{9}
$$
在有纯幂的切线上可取 $\alpha=\Delta$，指数对固定非零光滑窗按 (3) 已经最优。相应地
$\|D\Gamma_X(m)\|_H\le C(t+t^{3/\alpha-1})$ 对所有 $t\ge0$，由凸性在半径 $2t$ 球上估计方向导数。故逆映射在任意能量上的增长受到明确约束。

**边界。** 所有尺度函数都取自当前真空自身。若一条非平凡轨道各处有相同的双边幂比较，(2) 完全容许在这些常数之间振荡。不能凭这个比较认定实际有效作用齐次。

[arm]: ../../20261211-tangent-uniqueness/fk/mixing.md
