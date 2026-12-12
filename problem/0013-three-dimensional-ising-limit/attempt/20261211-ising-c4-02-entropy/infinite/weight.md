# 回归平衡和小于一次的可积幂

Lacia，ising-02。模型与记号沿用[无穷测度截断](cutoff.md)及[回归平衡 (1)–(7)](../balance/return.md)。本页另用 07 [近固定点的停留 (3)](../../20261211-ising-c4-07-radial-comparison/orbit/length.md#靠近固定点集的区间)、[单倍率控制 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/trace.md#结论)和各自上游，特别需要 07 [固定倍率的 Lipschitz 加强](../../20261211-ising-c4-07-radial-comparison/orbit/regular.md)。沿用这些候选前提。本页将 07 [游走测度 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)与本端的端点平衡放在同一份测度上，给出单条切线的上盖。

## 同一个选取

若非固定集 $S$ 非空，存在伸缩不变正 Radon 测度 $m$ 及 $0<r<1$，使
$$
 \boxed{\quad
      \int_S b\,dm=1,\qquad \int_S b^{r/2}dm<\infty ,
          \qquad \text{回归稿 (7) 和平衡窗 (1) 均适用}.
       \quad}                                                       \tag{1}
$$
这里 $b(X)$ 为单位距应力迹二点。若某个不变概率给 $S$ 正质量，取其限制并归一。回归稿的结论直接由不变性和有限性得到，[平衡窗 (1)](balance.md)可取常数一。余下情形假定每个不变概率均支在固定点集 $\mathcal F$。于是 07 单倍率稿 (P) 对每个正时间成立。

在余下情形用回归稿原有的 $\eta,m$。以下证明任何一段全程到 $\mathcal F$ 足够近的切线轨道，均有
$$
               \int_{s_0}^{s_1} b(\sigma_s X)^{r/2}ds\le C          \tag{2}
$$
且 $C$ 不依赖时长。为免与迹读数混淆，下文将 07 的网格倍率写作 $B_0$，$\tau=\log B_0$。令该稿单倍率控制的磁窗差为 $d_h(X)$。

任一 $X$ 都有 $\sigma_{-u}X$ 是固定网格 $Y_{R_0 B_0^h}$ 的极限点，$0\le u\le\tau$。确实把实现 $X$ 的实半径写成网格半径乘 $e^{u_i}$，取 $u_i\to u$，再用紧倍率换元。对固定的有限整数段 $[j,k]$，若 $\sigma_{h\tau-u}X$ 在每个 $j\le h\le k$ 都离 $\mathcal F$ 小于 07 停留稿 (3) 的阈值，则可在该网格列上逐点取极限。对有限组分离窗取最大值有
$$
                   \sum_{h=j}^{k-1}d_h(\sigma_{-u}X)^r\le C .
$$
常数与 $X,u,j,k$ 无关，因为原格的停留估计已经与段长无关。用 07 单倍率稿 (1)，在每个完整步 $[h\tau-u,(h+1)\tau-u]$ 上以
$$
             C\sum_{l\in\mathbb Z}e^{-cr|l-h|}
                                     d_l(\sigma_{-u}X)^r
$$
上盖 $b^{r/2}$。在 $j\le h<k$ 求和。段内代价由刚才的不等式给出，段外各 $d_l$ 一致有界，两端的几何级数可和。余下至多两个不完整步用平凡界，得 (2)。

在回归稿的 (5) 使用门槛 $d$ 充分小的 $D$。每个回归间隙中除至多两个单位步外，整段均满足 (2) 的邻域条件，由紧性及 $\mathcal F$ 被逐点固定。对单向无穷段先截断再取单调极限。以 $\eta(D)<\infty$ 得 (1)，整体乘正常数无害。没有更换回归稿 (4) 的两端分布。

## 逐条切线的包络

固定 $0<\delta<1/2$。取
$$
          W(X)=\sum_{n\in\mathbb Z}e^{-\delta |n|}
                                         \sqrt{b(\sigma_n X)} .
$$
由不变性、$r$ 次幂的次加性和 (1)，
$$
       \int W^r\,dm<\infty,\qquad
       W(\sigma_s X)\le C_\delta e^{\delta|s|} W(X).                \tag{3}
$$
后一式对整数 $s$ 由移位得到。对零至一之间的 $s$，由迹二点随距离不增及维数三的换元，$\sqrt{b(\sigma_s X)}\le e^3\sqrt{b(X)}$。$W$ 在全部切线紧集上连续有界，恰在固定点集消失。

以下 $C$ 可依赖 $\delta$ 和各参数所在的非零紧段。记 $\langle L\rangle_\delta=\max(L^\delta,L^{-\delta})$。有
$$
 \begin{gathered}
    \|\mathbf1_{\Lambda>L} Z\|_X
         \le C L^{-1/2}\langle L\rangle_\delta W(X),\\
    \|N_p\|_X+|\dot a(X)|+|\ddot a(X)|\le C W(X).
                                                                    \tag{4}
 \end{gathered}
$$
确实[混合 (1)–(2)](../balance/mixed.md)所用的迹质量带 $[M,2M]$ 上，平方根代价至多 $C\sqrt M\,\langle M\rangle_\delta W(X)$。先以 $L=1$ 的正弦窗分段求和，$\delta<1/2$ 保证两端可和。换元和 (3) 给一般 $L$。按长度带求和得 $N_p=\nu(p)Z$ 的上盖，$B_X$ 同理。最后用[单条配对 (2)](fiber.md)得到 $a$ 的导数上盖。这里 $a(X)$ 是单条剪切常数。

## 右逆也保留包络

对 08 [标量右逆 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)和[三动量稿 (4)](triple.md#固定两个绝对值之和)的分解，
$$
       \boxed{\quad \|(l_p)_X\|\le C W(X),\qquad
                              0<|p|\in I\Subset(0,\infty).\quad}    \tag{5}
$$
这个断言针对 $m$ 几乎处处的切线，并可对固定紧段 $I$ 取共同满测集。先取 $p=1$。08 右逆输入 $2\mathscr R(1)N_1-2v_c$ 满足 (5) 的上盖，由 (4) 和 $v_c=(1-(1+\Lambda)e^{-\Lambda})Z$ 得出。伸缩换元 $\mathcal U_{1/a}$ 只搬动中心及作酉作用，故对任何已有 $C W(X)$ 上盖的输入，应用此换元仅增加 $C_\delta\langle a\rangle_\delta$ 因子。对该稿 (4) 三个积分依次作同样估计，费用分别至多常数乘
$$
 \begin{gathered}
  \int_1^\infty a^{-5/2}\langle a\rangle_\delta da,\qquad
  \int_1^\infty a^{-3/2}\langle a\rangle_\delta da
      +\int_0^1 a^{-3/2}e^{-(1-a)/a}\langle a\rangle_\delta da,\\
  \int_0^\infty a^{-1/2}(1+a)^{-1}\langle a\rangle_\delta da.
 \end{gathered}
$$
都有限。读作逐中心范数时，可先在有限中心支撑的测试上积分，按 Fubini 取出逐条上盖，$W\in L^2(m)$ 亦保证所得向量与二次积分一致。于是 (5) 对 $p=1$ 成立。一般 $p$ 用[三动量稿 (4)](triple.md)的伸缩与反射。共同满测集先取可数稠密参数，再用逐条的有理波连续性及 $e^{-|p|\Lambda}b^{\rm ang}_\pm$ 的强连续性。后者可在稍扩大的紧段取更小的实指数作上盖。

另有任意 $r<\theta<1$ 的复参数版。在每个实紧段的小复邻域，$(l_p)_X$ 可全纯延拓且
$$
               \|(l_p)_X\|\le C_\theta W(X)^\theta .                \tag{6}
$$
确实正长度上 $|p|l_p=v_p-|p| b_p-(1-(1+|p|\Lambda)e^{-|p|\Lambda})Z$，其中 $|p|$ 按所取半轴的符号延拓。右边的有理波、指数波与 $Z$ 的短长端上盖给一致有界的向量值全纯函数。直径上有 (5)，在上、下半盘内用[换轴导数稿的对数上盖](speed.md#u_p-的伸缩和全局图解析性)同一证明，盘心附近直径的调和测度大于 $\theta$ 即可。于是 $l_p$ 在物理中心一次范数中实解析。此处 $\theta>r$ 保证 $W^\theta$ 可积。

**范围。** (4)–(6) 给出含迹的上盖。单个指数波 $b_p$ 未获 (5)，也没有假定 $m$ 对非固定集给出有限总量。
