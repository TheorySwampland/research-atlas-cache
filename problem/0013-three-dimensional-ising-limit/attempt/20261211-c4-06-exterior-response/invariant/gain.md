# 磁远尾使严格异点上盖下的穿孔下界增加一个正幂

Lacia，ising-06，v1，2026-12-12 UTC。采用本端[磁远尾 (2)](../recovery/far.md)（53b7df79）、[两枚真原子的穿孔量 (4)](puncture.md)（c6e4784c）、t16w [满权的临界弱型 (2)](../../20261211-conformal-locality/marginal/critical.md)（f768b461）、[固定内部输出 (1)](../../20261211-conformal-locality/marginal/escape.md)（5b7caff4）、[两团定位 (1)](../../20261211-conformal-locality/marginal/capture.md)（b73a4938）、[临界域 (2)、(5)](../../20261211-conformal-locality/marginal/compact.md)（42187f65）及其候选前提。这里对同一份位置概率使用两个不同的上盖。若它几乎全重于单点又有一定方差，则磁波必须为远处的余重付出费用。若它没有如此重的原子，则应力负转移的普通输出受严格异点数量控制。

## 结论

固定任一实际切线 $X$，假设线段内段缺陷未恒为零。取[穿孔稿](puncture.md#选定两侧的窗)的长度窗 $L$、右权窗 $U$、两侧位置窗 $B_\pm$ 和同号严格异点量 $A(r)$，假设
$$
   A(r)\le C r^a,\qquad
   0<d=\alpha-1/2\le\delta=\beta-1/2<1/4,\qquad 4\delta<a\le1 .
$$
单取一侧时使用同一稿的单侧版本，选有上盖的那一侧作外磁窗。$m(r)=\sqrt{rK_X(r)}$，令
$$
 \begin{gathered}
       B(r)=r^{a/2}m(r)^2,\qquad p=(2+a)/4,\\
       2<\sigma<\gamma_{\rm far},\qquad
       c=\frac{2(\sigma-2)}{\sigma(2+a)},\qquad
       \eta=\frac{cd}{1-cd},\qquad
       \epsilon(r)=B(r)^{(1+\eta)/p}.
 \end{gathered}
$$
$\gamma_{\rm far}>5/2$ 是本端磁远尾可用的幂。故可取 $\sigma=5/2$。滑动上幂给 $B(r)\le C r^{a/2-2\delta}\to0$。

令 $H(r,\epsilon)$ 如穿孔稿，只计算 $\Lambda\in L,\ Q<r,\ \#\mu>2$ 中有两枚真原子、总余重严格为正且不超过 $\epsilon$、各自位置与权满足该稿匹配条件的谱质量。单侧版本只需一枚匹配真原子。则
$$
 \boxed{\qquad
      \limsup_{r\downarrow0}
              B(r)^{2\eta}m(r)^4 H(r,\epsilon(r))=\infty .
       \qquad}                                                       \tag{1}
$$
此前[穿孔 (3)](puncture.md#穿孔下界)给出未乘 $B^{2\eta}$ 的正上极限，余重阈值也可相应放宽。由于 $m(r)^4\le C r^{-4\delta}$，若本页条件成立，则即使完全删去权和位置匹配的限制，仍不可能有
$$
     m_*(r)=O\!\left(r^{4\delta-\eta(a-4\delta)}\right),\qquad
       m_*(r)=\tau\{\Lambda\in L,\ Q<r,\ \#\mu>2\}.
$$
这里 $\tau$ 是正长度上 $Z$ 的平方谱，$Q$ 是单位方差后到 $U$ 中两位置族的二次 Wasserstein 距离。

另令 $v$ 为所引固定内部输出，记
$$
     g(r)=\|\mathbf1_{\Lambda\le r}v\|,\qquad
     G(r)=m(r)g(r).
$$
这里 $G$ 不指[自旋逃逸稿](escape.md)的软截范数。先证
$$
             \boxed{\qquad
                 \limsup_{r\downarrow0} B(r)^\eta G(r)=\infty .
                    \qquad}                                         \tag{2}
$$
(1) 和 (2) 不要求先识别任何磁极点系数，未假定短距轨道有固定点聚点。

## 两份测度

以 $\mu$ 表普通输出上的内部概率，$W=\sup_x\mu\{x\}$。取单磁波
$$
           V_h=J[(1+h^2N^2)^{-1}],\qquad 0<h\le1 ,
$$
$N$ 为单磁质量。所引固定输出满足 $v\in\operatorname{Dom}M^s$，$\delta<s<1-\beta$，且 $\langle J1,v\rangle\ne0$。故
$$
        \|V_h\|\le C m(h),\qquad
          \langle V_h,v\rangle\to\langle J1,v\rangle\ne0.            \tag{3}
$$
确实在 $M\asymp R$ 只需对 $\min(1,h^2R^2)m(1/R)$ 乘 $R^{-s}$ 求和，大端可和，低带直接用有界收敛。输入的严格异点上盖给 t16w 临界稿所用的环带上盖，因为核在大距离按二次衰减，$a\le1$。在该稿 (2) 收缩外窗，有
$$
        \|\mathbf1_{\{\Lambda\le r,\ 1-W\ge t\}}v\|
                        \le C r^{a/2}m(r)t^{-p}
                            \qquad(C_0 r^2\le t\le1) .              \tag{4}
$$

另一侧在 $\Lambda\in(r/2,r]$ 且 $1-W<t\le1/4$ 时，主原子的位置 $x_*$ 由质心零满足
$$
        W x_*^2\le(1-W)\Lambda^2.
$$
故余重在 $|x|>r/(4\sqrt t)$ 必须贡献至少 $c_0 r^2$ 的二阶矩。对该半径用磁远尾 (2) 首行并对更大半径二幂求和，有
$$
 \begin{aligned}
  \langle V_h,\mu(x^2\mathbf1_{|x|>R})V_h\rangle
                          &\le C m(h)^2 h^\sigma R^{2-\sigma},\\
  \boxed{\quad
    \|\mathbf1_{\{r/2<\Lambda\le r,\ 1-W<t\}}V_h\|
                          \le C m(h) (h/r)^{\sigma/2} t^\omega,
                       \qquad \omega=(\sigma-2)/4 .
       \quad}
 \end{aligned}                                                       \tag{5}
$$
首式对 $R<h$ 仍可用，因右边可增大。另有不限制 $W$ 的上盖 $C_k m(h)(h/r)^k$，$k$ 任意固定正数，由[极点余弦分片 (3)–(4)](../../20261211-conformal-locality/marginal/probe.md#极点的余弦原像)或[磁预解的长度图](../../20261211-conformal-locality/light/scalar.md)即得。当 $t>1/4$ 时用它和 (3)，放大常数可使 (5) 次式仍对全部 $t>0$ 成立。这并未把 $W$ 的谱事件作用在裸磁分布上。

## 同一短长度环带上的平衡

反设存在 $K<\infty$ 使 $G(r)\le K B(r)^{-\eta}$ 于一切充分小的 $r$。先在此假设下求上盖，最后将严格小于 $\gamma_{\rm far}$ 的自由度用于得到矛盾。置
$$
    D=\frac{c}{1-cd},\qquad
       T(r)=r B(r)^{-D},\qquad
       b_*=\frac{\sigma p}{2(p+\omega)}>\delta .
$$
满足 $\eta=dD$ 和 $D=2\omega(1+\eta)/(\sigma p)$。在 $r/2<\Lambda\le r$ 上，将两份向量配对的绝对值记为 $E(h,r)$。则
$$
 \boxed{\quad
    E(h,r)\le C_K\frac{m(h)}{m(r)}B(r)^{-\eta}
                        \min\{1,(h/T(r))^{b_*}\}.
       \quad}                                                       \tag{6}
$$
第一份上盖由 (3) 及反设。第二份只在 $T(r)\ge h$ 时需要。此时取
$$
       t=B(r)^{(1+\eta)/p} z,\qquad
                z=(T(r)/h)^{\sigma/(2(p+\omega))}.
$$
$z\ge1$ 且 $t\ge C_0r^2$ 在小尺度上成立。确实 $B(r)\ge c_1 r^{a/2-2d}$，而 $(a/2-2d)(1+\eta)/p<2$，由 $a\le1,\ \sigma<3,\ d<1/4$ 可直接核对。若 $t>1$，(4) 所需的事件为空。于是 (4) 与磁总范数支付 $1-W\ge t$ 的部分，(5) 与 $g(r)$ 支付 $1-W<t$ 的部分。两项和的上盖为
$$
       C_K\frac{m(h)}{m(r)} B(r)^{-\eta}
                \big(z^{-p}+(h/T(r))^{\sigma/2}z^\omega\big).
$$
两项相等，证 (6)。

为求和，$r\le r_0$ 时取 $B(r)\le1$。在 $r\le h$ 时，
$$
        \frac{m(h)}{m(r)} B(r)^{-\eta}
                                    \le C(T(r)/h)^d .
$$
在 $r>h$ 有同式以 $\delta$ 代 $d$。同时对 $r\le k\le r_0$，
$$
                  T(r)/T(k)
                       \le C(r/k)^{1-D(a/2-2d)} .
$$
这是滑动下幂，右侧指数为正，故二幂列 $r=2^{-j}r_0$ 上，$T(r)/h$ 在任意一个二幂环的项数有共同上界。因此 (6) 由
$$
             C_K\min\{(T(r)/h)^d,(T(r)/h)^{\delta-b_*}\}
$$
支配，可以对所有小 $r$ 环带一致求和。

最后说明严格小量。若 $G(r)=o(B(r)^{-\eta})$，那么对每个固定 $L>1$，在 $L^{-1}\le T(r)/h\le L$ 的有限项内改用 (3) 和 $m(h)g(r)$，因 $r\to0$ 而每项趋零。两边尾由上段可和性在 $L\to\infty$ 时消失。$\Lambda>r_0$ 部分由极点的任意阶长度图趋零，零长度在奇空间已被排除。与 (3) 矛盾。因此对所选 $\sigma$ 不能有这份小量。若 (2) 的上极限有限，改取 $\sigma<\sigma'<\gamma_{\rm far}$，对应 $\eta'>\eta$，便有 $B(r)^{\eta'}G(r)\to0$，仍然矛盾。这证明 (2)。

## 搬回穿孔量

沿用 t16w 两团定位与[穿孔 (1)](../../20261211-conformal-locality/marginal/puncture.md)的固定测试。对某个固定 $C_1$，有
$$
          g(r)\le C\sum_{j\ge0} m(s_j)\sqrt{m_*(s_j)},
                            \qquad s_j=C_1 r 2^{-j}.                \tag{7}
$$
说明普通输出的适用性。给外磁窗支撑中的任一输出位置和纵频，长度至多 $r$ 时，两团定位的四荷相同强迫输入乘子 $P_{C_1r}=1$，取 $C_1$ 充分大即可。因此收缩到 $v$ 再限长度时，可把 $T\psi$ 换成 $T P_{C_1r}\psi$。固定 $r$ 先按所引[普通输出移槽 (4)](../../20261211-conformal-locality/marginal/cluster.md#一次移槽)在整个所需输出投影上使用，故这里无须对锐投影索取图上盖。若和有限，$P_{s_j}\psi$ 在严格降频的单磁临界输入图中收敛到只见两位置的极限，极限的正纵频输出为零。相邻两项的图范数差至多 $C m(s_j)\sqrt{m_*(s_j)}$。望远镜求和、再用外窗收缩的有界性即得 (7)。和无限时 (7) 自动成立。

若 $m_*(r)\le C m(r)^{-4}B(r)^{-2\eta}$ 于一切充分小的 $r$，则 (7) 给
$$
      G(r)\le C' B(r)^{-\eta}
         \sum_{j\ge0}2^{-j[d-\eta(a/2-2d)]}
                                \le C'' B(r)^{-\eta}.
$$
这里 $d-\eta(a/2-2d)=d(1-D(a/2-2d))>0$，固定 $C_1$ 的差异只影响常数。与 (2) 矛盾。最后在[穿孔分裂 (4)](puncture.md#普通测度上的分裂)代入 $\epsilon(r)$。因为 $r/\sqrt{\epsilon(r)}\to0$，舍去的谱质量至多
$$
           C r^a\epsilon(r)^{-1-a/2}
                  = C m(r)^{-4} B(r)^{-2\eta}.
$$
因此即使只保留 $H(r,\epsilon(r))$ 也有 (1)。

**范围。** 本页得到严格正幂的上极限增益。尚未对真实切线给出严格异点幂上盖，也没有证明穿孔质量沿全部尺度的双边渐近。
