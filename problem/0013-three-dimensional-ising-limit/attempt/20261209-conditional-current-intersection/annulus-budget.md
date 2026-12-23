# 固定平方和增量的下尾与轴向对数幂

沿用[条件矩估计](target-avoidance.md)的截止 $X$、历史振幅 $M=M(X)=2+\max_{r\le X}r^{3/2}G(re_1)$。对 $0\le m<b\le X/16$，令 $Z=X_{(m,b]}$ 为两份源加真空完整根簇在环内按 $1/B_{|v|}$ 计的共同访问量，$a=\log(B_b/B_m)$ 为该环的平方和对数增量。两枚源的距离均在 $[d,X/16]$，要求 $CM^2 b/d\le\xi_0$，其中 $\xi_0>0$ 为下文选定的小常数。存在模型常数 $c,C,K>0$，使

$$
 a\ge K(1+\log M)
 \quad\Longrightarrow\quad
 E e^{-Z}+P(Z\le a/2)\le C e^{-ca}.                                \tag{17}
$$

对任意 $a$，右边可改写为 $C\min\{1,M^{C}e^{-c a}\}$。这条形式记录历史振幅的费用。$a$ 与逐壳期望时钟 $t=\sum_{s=m+1}^{b}(B_s-B_{s-1})/B_s$ 的差有绝对常数上界。[原单环的 $O(1/t)+O(\xi)$ 下尾](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

## 相邻两段与间隔收费

先选足够大的固定增量 $\theta$ 及足够小的 $\xi_0$，使 (15) 在阈值 $7t/8$ 和 $t\ge\theta-2$ 下，$P(H_S)$ 的系数至多 $1/100$。从 $m$ 开始，每次取使 $\log(B_{b_i}/B_{s_i})\ge\theta$ 的第一个半径 $b_i$，下一段就在 $s_{i+1}=b_i$ 开始。每个完整增量在 $[\theta,\theta+C]$，末端不完整增量小于 $\theta$。单壳越界费用在这里有界。

现在令 $\alpha=1/\theta$、$\varepsilon=e^{-\alpha a}$，$g=C_0(M/\varepsilon)^{C_1}$ 取自 (8)。由 MMS，每个物理二幂壳的平方和至多 $CM^2$。因此对 $1\le s<u\le X/16$，

$$
 B_u-B_s\le CM^2[1+\log(u/s)] .                                    \tag{18}
$$

只从第一个 $B_{s_i}\ge B_*:=C_*M^2(1+g)$ 的段起使用。若已有 $B_m\ge B_*$，可从首段开始。起始连同过界一段在内，丢失的 $\log B$ 至多

$$
 [\log(B_*/B_m)]_++\theta+C
          \le C_2(1+\log M)+C_1\alpha a.                            \tag{19}
$$

若整环都没达到门槛，(19) 加最后不足一段的费用即上盖 $a$。先增大固定的 $\theta$ 使 $C_1/\theta<1/100$、每段增量至多 $1.1\theta$，再取 (17) 中 $K$ 足够大，使起始与不完整尾段合计丢失至多 $a/10$。因此保留的 $k$ 个完整段满足 $k\theta\ge 4a/5$。

对每个保留段，旧靶可读到真实内半径 $s_i$。只为检验**新**访问量，把中环的起点右移到 $m_i=\lceil(1+s_i)e^g\rceil$。将 (18) 用至 $\min(m_i,b_i)$，再用 $\log(1+u)\le u$，这道间隔所花的 $\log B$ 至多 $CM^2(1+g)/B_{s_i}\le1/2$，其中 $C_*$ 预先取大。故 $m_i<b_i$，保留部分的时钟 $t_i'\ge\theta-2$。旧历史仍可使用完整根簇在此前整段是否共同命中标点的结果，簇的其余形状按真实条件律平均。在应用 (21) 的窗口里，$\log(m_i/(1+s_i))$ 比固定幂隔离所花的 $(D-1)\log s_i$ 小。

## 一次真实标记实验的递推

在完整的第 $i$ 段，独立地以 $1-e^{-1/(\theta B_{|v|})}$ 标记各点。记 $L_i$ 为前 $i$ 个保留段都没有标到真实共同点的概率，$L_0=1$。条件于此前所撒的标点，它们的并是确定靶 $S\subset Q_{s_i}$，其未命中事件正是 $H_S$。若剪后的新环加权访问量至少 $7t_i'/8\ge4\theta/5$，则给定电流，本段无一命中的概率至多 $e^{-4/5}$。否则用 (15) 的 $7t_i'/8$ 版本。对旧标点平均，得到

$$
 L_i\le \rho L_{i-1}+C\varepsilon,\qquad
 \rho=1/100+e^{-4/5}<e^{-3/4},\qquad
 L_k\le\rho^k+\frac{C\varepsilon}{1-\rho}.                          \tag{20}
$$

例如两段费用为 $\rho^2+C(1+\rho)\varepsilon$。若还需第二段的条件成功率，可直接在 (20) 第一步后除以实际的 $L_1>0$，得到至少 $1-\rho-C\varepsilon/L_1$。前史概率已经很小时仍可使用联合递推。保留段的总访问量至多 $Z$，故 $Ee^{-Z}\le Ee^{-Z/\theta}\le L_k\le C e^{-3a/(5\theta)}$，这里也用了 $\varepsilon=e^{-a/\theta}$。在 $Z\le a/2$ 上，$e^{-Z/\theta}\ge e^{-a/(2\theta)}$，给 $P(Z\le a/2)\le C e^{-a/(10\theta)}$。这证明 (17)，覆盖旧方差证明所用的 $t/2$ 阈值，因为 $t\le a$。对正硬阈值历史所能给出的条件式见[(16)](target-avoidance.md)。

## 代回四源根簇与原两点

记 $N=\log\log X$。结论为

$$
 \liminf_{X\to\infty}\frac{\log M(X)}{\log\log X}>0.
                                                                    \tag{21}
$$

若此式失败，有一列 $X\to\infty$ 满足 $\log M=o(N)$。沿此列沿用旧标记多环的 $U=2+C\sqrt{B_X/\log X}$、方差见证尺度 $X^{1/600}\le R\le X^{1/128}$ 及四端分离距离 $\lfloor R^{1/2}\rfloor$。由 (18) 有 $U\le CM$。选择

$$
 m=\left\lceil\exp\!\big(\sqrt{\log X}\big)\right\rceil,\qquad
 b=\lfloor X^{1/10000}\rfloor .
$$

原全尺度 $B_s\ge c\log(2+s)$ 及 $B_s\le CM^2\log(2+s)$ 给 $\log B_m=N/2+o(N)$、$\log B_b=N+o(N)$、$a=N/2+o(N)$。即使用 (7) 逐壳的较弱下盖 $B_s\ge cM^{-2}\log(2+s)$，在此反证列也够用。于是 $a\gg1+\log M$，$B_m\ge e^{N/2-o(N)}$。[旧尺度选择与精度预算](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)

如旧稿，取换源中心 $|u|\le X^{1/4}$，四个外端均在 $Q_{X^{1/8}}$，两两距离大于 $\lfloor R^{1/2}\rfloor$。每对外端至少一枚距 $u$ 不小于 $\lfloor R^{1/2}\rfloor/2$，相对 $u$ 的距离至多 $2X^{1/4}$。平移根后以它们作为 $x,z$，保留另外两条磁腿以供换回。此处的 $d=\lfloor R^{1/2}\rfloor/2$ 给 $\xi\le CM^2 b/d=o(1)$，全部旧靶、转换点、新环及远端均满足 (7)–(8) 的截止要求。所有常数对这些根与外端一致。

在具有全部四条有源腿的根律中，记两根分量之交为 $T_4$，其在 $(m,b]$ 的加权量为 $Z_4$。在整个环用同一强度 $1/(\theta B_{|v|})$ 撒标，对同一确定标点集合用部分源单调性 (A.5)，再平均标点，得到 $E_4 e^{-Z_4/\theta}\le E e^{-Z/\theta}$。若 $|T_4|\le B_m$ 则 $Z_4\le1$，且 $0\in T_4$。由 (20)，

$$
 E_4|T_4|^{-1}\le P_4(|T_4|\le B_m)+B_m^{-1}
              \le e\,E e^{-Z/\theta}+B_m^{-1}\le C e^{-cN}.         \tag{22}
$$

在原来两份独立增广外磁腿的交集上，每个共同点按交点数的倒数均分，再逐 $u$ 换源。(22) 乘的是 $\prod_{i=1}^4G(u-x_i)$。$|u|>X^{1/4}$ 仍用系数一的原树图。四个固定端的增广交集几乎必有限，由红外尾 $\sum_{|u|>L}O(|u|^{-4})<\infty$ 及一访等式可知。原两有源电流的连通概率由这两份增广腿的相交从上控制。因此对上述分离源，截断四点 $U_4$ 满足

$$
 |U_4(x_1,x_2,x_3,x_4)|\le
 C e^{-cN}\sum_u\prod_iG(u-x_i)
       + C\sum_{|u|>X^{1/4}}\prod_iG(u-x_i).                       \tag{23}
$$

这一步使用确定靶的部分源单调性，条件矩 (12) 始终在两组源加真空的律下使用。[四源转移 (A.5)](https://arxiv.org/html/1912.07973v4#A1.SS1) · [原四点、均分与换源 CP19–CP21](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

旧多环证明在这枚 $R$ 上把单位源的四点误差上盖为

$$
 C U^C\left[\left(\frac{\lfloor\sqrt R\rfloor+1}{R}\right)^3
             +e^{-cN}+\frac R{X^{1/4}}\right].
$$

三项分别来自近碰端点、(23) 的近根和远根。用于检测逆协方差的源截在 $Q_{X^{1/8}}$，再加 $O(U^C R/X^{1/8})$。$\log U=o(N)$ 使这些误差乘 $U$ 的任意预定固定幂都趋零。旧证明在同一列选出的归一化协方差有非仿射逆谱，给一个极限非零的固定配对。将这些误差放入其有限强度壳估计和对偶恒等式，同一配对须趋零。矛盾给出 (21)。这里接用指定研究稿的见证与清除论证，本结论继承这些输入的证明状态。[原多环的树图求和、截尾与矛盾](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md) · [有限截止的误差 (5)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/local-bubble-jump.md)

同题另有一个短的末步校验。固定非负紧支撑光滑窗，$d_R$ 表示其按真实方差平方归一的负四阶累积量。取 $R=\lfloor X^{1/128}\rfloor$。对 (23) 求和，近碰用极小配对，全部树图的归一化费用至多 $C\chi_R^2/R^3\le CM^2$，其中 $\chi_R=\sum_{v\in Q_R}G(v)$。得到 $d_R\le C[R^{-3/2}+M^2(e^{-cN}+R/X^{1/4})]$。同题逐宽磁窗下盖给 $d_R\ge c[1+\sum_{Q_R}((1+|v|)/R)^\eta G(v)^2]^{-C_\eta}$，固定 $0<\eta<1$。由 (18) 逐二幂壳乘几何权，方括号至多 $C_\eta M^2$。这也与 $\log M=o(N)$ 矛盾。这项校验另接用同题的逐宽四阶下界。[归一化树图求和](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marginal-current-tree.md) · [指定宽度的原格磁窗下盖 (1)](../20261207-gap-audit/work/window-transfer.md)

## 增益的量词与下一轮

写 $A(r)=r^{3/2}G(re_1)$。旧稿给 $\log(2+\max_{r\le X} A(r))\ge c\sqrt{N\log N}$，(21) 把根号项提高为 $c'N$。因而存在 $\delta>0$，每个充分大截止 $X$ 都有

$$
 \max_{1\le r\le X} A(r)\ge c(\log X)^\delta .
                                                                    \tag{24}
$$

取达到这些记录的半径，得到一列 $r\to\infty$ 满足 $A(r)\ge c(\log r)^\delta$。最大值半径随 $X$ 无界，因为任意固定前缀的最大值有限。此推导对指定当前半径 $r=X$ 缺少将先前峰高传到当前的下界。

回代时需注意 $M$ 在 (8)、(17) 是误差的**上**包络，(24) 提供的是历史峰的**下**界。由 MMS 有 $c A(s)^2\le B_s$（取内接 $\ell^1$ 球）及 $B_s\le CM(s)^2\log(2+s)$。孤立峰值只给平方和一笔质量。即便另有所有半径的 $A(r)\ge c(\log r)^\delta$，逐壳可得 $B_s\gtrsim(\log s)^{1+2\delta}$，在 $\log B_s$ 中也只把 $\log\log s$ 的系数提高。以标量轮廓 $A(r)\asymp(\log r)^p$、$B_r\asymp(\log r)^{1+2p}$ 检验，在固定小幂截止处有 $\log M\sim pN$、$\log B\sim(1+2p)N$。两者同阶，特别是 $p$ 大时，(19) 和所需的误差精度可以耗尽增量。这只是预算检验。要继续排除一切固定 $p$ 或推出严格的半径幂，需要在这一区间还有净余量的相对条件估计，或在实际历史下控制峰值的回落。对任意少量正访问的硬条件，当前缺口具体在 (16) 的 $E e^{-\lambda Y}/P(Y\le a)$。两簇此前的避让同时偏置了通往两枚远源的路径。
