# 薄球环的双向选择

沿用[径向熵 (1)–(7)](radial.md)的符号及短距前提 $d<3/2$，另用[球面连续鞅](continuous.md)。令 $\phi(s)=\Phi(e^s)$。在 $Q$ 的同一球环 $0\le t\le\delta$ 上，用两份概率 $P^+_{s,\delta}$ 和 $P^-_{s,\delta}$。第一份把 $P$ 的 $[s,s+\delta]$ 平移回来，第二份把 $P$ 的 $[s-\delta,s]$ 反向放在此处，均按 $Q$ 的磁权搬运。两份的初始球面律都是 $n_s\sigma$。

取 $p,q\ge0$，$p+q=1$，$M=pP^++qP^-$，$\mathrm{Ent}$ 表概率相对熵。则 $\phi$ 连续可微。对数半径上任意固定紧段内、任意平移的等步长 $\delta$ 格点，均有
$$
  \boxed{\qquad
   p\,\mathrm{Ent}(P^+\mid M)+q\,\mathrm{Ent}(P^-\mid M)
       =2pq\,\delta\phi'(s)+r_{s,\delta},\qquad
               \sum_s |r_{s,\delta}|\longrightarrow0 .
  \qquad}                                                         \tag{1}
$$
$p,q$ 可随格点任意变化。结论的余项只说总和，不说逐点比 $\delta$ 小。

## 密度的连续导数

[径向熵 (5)](radial.md#各因子的导数)中的 $n_s$ 关于 $s$ 在每个有限阶 $L^p(\sigma)$ 中有连续导数。确实，在固定立方 $D$ 内含单位球，令 $D_L$ 为其 $L$ 倍放大。$p_s^{D_L}$ 为 $P_s$ 在 $D_L$ 内相对于 $Q$ 的密度。由[体场导数 (5)](volume.md)，导数近似式
$$
    n'_s=E_Q[p_s^{D_L}\Theta_s(\mathbf1_{D_L})\mid\mathcal G_1]
                    +O(L^{-2\alpha})n_s                            \tag{2}
$$
在紧段上几乎处处成立。这里 $\alpha>1/2$ 用磁二点的共同下维数。误差由 $w$ 有界、距目标单位球远于 $L$ 的各带的条件均值上盖求和而来。固定 $L$ 时，较大盒的密度在任一有限阶空间连续，见径向熵稿对 $n_s$ 的同一论证。$\Theta_s$ 是[本征场有限和](potential.md)，同样连续。$n_s$ 的各阶矩在紧段一致有界。因此近似项在这些连续函数空间中一致 Cauchy，极限给出连续导数。$h_s$ 及两个对数的结论由显式微分和逆矩控制而来。特别 (5) 在每点成立。

对 $s\le0$ 亦有
$$
        \|n'_s\|_p+\|n_s-1\|_p\le C_{p,\nu}e^{\nu s},\qquad
        0\le\phi'(s)\le C_\nu e^{2\nu s}
                 \quad (1<\nu<\min(3-d,2\alpha)).                 \tag{3}
$$
这次固定 $L$，在 (2) 的误差处用体场稿的 $B(e^s)$，主项用本征系数 $e^{(3-E_v)s}$ 及[局部密度矩](boundary.md)。积分回 $-\infty$ 得第二项，$h_s-1$ 本身为 $O_{L^p}(e^{(3-d)s})$。两对数用逆矩及 Hölder，再代回径向熵稿 (5)。

## 比较两种方向

对时间轮廓 $u(t)$ 写
$$
  \mathcal L[u;I]=\sum_v\frac{c_v}{\alpha_v} O_v\left(
                  \mathbf1_{t\in I}\exp(\alpha_v(u(t)-t))\right),
                             \qquad t=\log|x| .                    \tag{4}
$$
和含恒等场，$I$ 为所读时间段。两份概率相对于 $Q$ 的密度从[径向熵 (3)](radial.md#球面两侧的因子)即得
$$
 \begin{aligned}
  P^+ &: h_s(\xi_0)g_{s+\delta}(\xi_\delta)
                                  \exp\mathcal L[s+t;[0,\delta]],\\
  P^- &: g_s(\xi_0)h_{s-\delta}(\xi_\delta)
                                  \exp\mathcal L[s-t;[0,\delta]] .
 \end{aligned}
$$
由 $P$ 平移不变，两个指数中的势相减后，在任一方向的期望为 $O(\delta^2)$，与[径向熵 (6)](radial.md#薄球环对反演的相对熵)同样积分。因 $\int n_s\partial_s\log h_s\,d\sigma=\int n_s\partial_s\log g_s\,d\sigma=0$，有
$$
 \begin{aligned}
 \mathrm{Ent}(P^+\mid P^-)&=2[\phi(s+\delta)-\phi(s)]+O(\delta^2),\\
 \mathrm{Ent}(P^-\mid P^+)&=2[\phi(s)-\phi(s-\delta)]+O(\delta^2).
 \end{aligned}                                                       \tag{5}
$$
例如第一式多出的端项为 $\int n_{s+\delta}(\log h_{s+\delta}-\log h_{s-\delta})\,d\sigma$。将对数之差表示为导数的积分，在每处减去对应 $n_u$，由紧段上的二次范数导数界即得余量。

## 排除大跳的贡献

写 $\ell=\log(dP^+/dP^-)$。对任一 $\epsilon>0$，在上述格点上
$$
      \sum_s(E_{P^+}+E_{P^-})
                  [\ell^2\mathbf1_{|\ell|>\epsilon}]
                       \longrightarrow0 .                          \tag{6}
$$
先把 $P^+$ 的每一项按原有方向映回 $P$ 的 $[s,s+\delta]$。令
$Y_s=\log(g_s/h_s)(\xi_s)$。按前节的密度表达式，
$$
          \ell=Y_{s+\delta}-Y_s+O_{L^p(P)}(\delta)
$$
对任意固定有限 $p$ 成立。端项只差 $\log h_{s+\delta}-\log h_{s-\delta}$，其界已证。环势之差的测试上确界为 $O(\delta)$，支在共同有界盒内，用[指数矩 (2)](profile.md)及局部密度矩。将 $P^-$ 映回 $P$ 的 $[s-\delta,s]$ 后同样是 $Y_{s-\delta}-Y_s+O_{L^p(P)}(\delta)$，这次端项用 $\log g$ 的连续导数。所有余项的平方和在 $L^1(P)$ 趋于零。

固定大球 $B_{e^b}$ 包含这些球环，记 $L(s)=L_0(B_{e^s})$。取
$$
 \begin{aligned}
      M_s^+&=E_Q\left[\frac{dP|_{B_{e^b}}}{dQ|_{B_{e^b}}}
                                   \,\middle|\,\mathcal F_s^-\right]
                                       =e^{L(s)}g_s(\xi_s),\\
      M_s^-&=E_Q[e^{L(b)}\mid\mathcal F_s^+]
                                       =e^{L(b)-L(s)}h_s(\xi_s).
 \end{aligned}
$$
第二式只用球面 Markov 性。于是
$$
            Y_s=\log M_s^+-\log M_s^-+L(b)-2L(s).
$$
按[连续鞅 (1)](continuous.md)末节，两鞅对数的大增量平方和在 $L^2(Q)$ 都趋于零，经大球密度的二次矩界亦在 $L^1(P)$ 趋于零。这一步的增量只用球内端点资料，第二个鞅的表达式也只需大球。

最后，$L(s)$ 的全部增量平方和在 $L^1(P)$ 趋于零。对每个 $E=E_v>1$，在固定紧半径带上，宽度 $\delta$ 的球环的本征场积分在 $Q$ 的二次范数至多 $C\delta^{2-E}$。用两点核先沿夹角积分，得两半径差的 $2-2E$ 次幂上盖，再作两次径向积分即可。恒等场的增量是 $O(\delta)$。$2-E>1/2$，与一致的高阶矩插值，在略高于二阶的空间仍有严格大于半次的幂。用局部密度的对应高阶矩换至 $P$，可对 $O(1/\delta)$ 个平方求和。各项相加时若增量绝对值大于 $\epsilon$，其最大分量也大于 $\epsilon$ 除以项数。由此得 (6)。

## 混合的熵

对两个正密度 $a,b$，取 $m=pa+qb$。表达式
$$
          pa\log(a/m)+qb\log(b/m)
$$
非负，不超过 $pq(a-b)\log(a/b)$，后者用对数凹性。当 $|\log(a/b)|\le\epsilon<1$ 时，它与
$(pq/2)(a-b)\log(a/b)$ 的差至多 $C\epsilon(a-b)\log(a/b)$，由二阶 Taylor 式，余项对 $p,q$ 一致。其余区域用
$(a-b)\log(a/b)\le(a+b)\log^2(a/b)$ 和 (6)。再由 (5) 的相对熵和在紧段有共同上盖，送 $\delta$ 再送 $\epsilon$ 到零，配合 $\phi'$ 的一致连续性得 (1)。
