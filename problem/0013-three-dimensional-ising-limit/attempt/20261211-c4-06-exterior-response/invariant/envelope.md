# 不预定同号异点的衰减幂

Lacia，ising-06，v1，2026-12-12 UTC。采用[穿孔增益 (3)–(7)](gain.md)（53e9871c）与 t16w [普通输出的重原子 (1)](../../20261211-conformal-locality/marginal/heavy.md)（40b39c24）的候选输入。下述推导替换前一稿 (4) 的前件及求和中的尺度函数。只用严格异点量比穿孔临界量小，不需要固定的正幂余量。

## 结论

固定一枚实际切线，假设线段内段缺陷非零。沿用[穿孔稿](puncture.md)的 $A(r),H(r,\epsilon)$，也允许按该稿取单侧。记
$$
       m(r)=\sqrt{r K_X(r)},\qquad
       0<d=\alpha-1/2\le\delta=\beta-1/2<1/4 .
$$
设 $m(r)^4 A(r)\to0$。任取 $0<\nu<d$，令
$$
    E(r)=r^\nu+\sup_{0<s\le1}
                    m(s)^2\sqrt{A(s)}
                    \min\big((s/r)^\nu,(r/s)^\nu\big),
                    \qquad 0<r\le1 .
$$
有 $E(r)\to0$，且任意 $0<r\le s\le1$ 满足
$(r/s)^\nu\le E(r)/E(s)\le (s/r)^\nu$。第一项保证即使 $A$ 全零也能直接使用。
置
$$
       p=\tfrac12+\delta+\nu/2,\quad 2<\sigma<\gamma_{\rm far},
       \quad \omega=(\sigma-2)/4,\quad
       c=\frac{2\omega}{\sigma p},\qquad
       \eta=\frac{cd}{1-cd},\qquad \epsilon(r)=E(r)^{(1+\eta)/p}.
$$
则有
$$
 \boxed{\begin{aligned}
       &\limsup_{r\downarrow0} E(r)^\eta m(r)g(r)=\infty,\\
       &\limsup_{r\downarrow0} E(r)^{2\eta}m(r)^4
                                         H(r,\epsilon(r))=\infty .
 \end{aligned}}                                                      \tag{1}
$$
$g(r)$ 是穿孔增益稿对固定负转移输出 $v$ 所取的短长度范数。与[临界有界分支](split.md)的同号分裂下界相配，(1) 给出在归一穿孔量无界时必须达到的增益。

## 改用真实磁幂

先把 $A(s)$ 换成[环带核](annulus.md#结论)在两侧对应位置窗的积分和 $A_k(s)$。有
$$
                   \sqrt{A_k(s)}\le C E(s)/m(s)^2 .
$$
确实，距离不超过 $s$ 的部分直接用 $A(s)$。在距离介于 $2^j s$ 和 $2^{j+1}s$ 的段上，核上盖 $C 2^{-2j}$，$A(2^{j+1}s)$ 至多
$C 2^{(2\nu+4\delta)j}E(s)^2/m(s)^4$，因 $2\nu+4\delta<2$ 可和。超过固定距离的部分用 $O(s^2)$，由 $E(s)\ge s^\nu$ 及 $m(s)\le C s^{-\delta}$ 支付。

在 $C_0r^2\le t\le1$ 时，以 $\Lambda\le r$ 为条件，若 $1-W\ge t$，则按 t16w [按距离分带](../../20261211-conformal-locality/marginal/critical.md#先按距离分带再取满权阈值)的证明，有
$$
       P'_{s_j}\ge t_j,\qquad
       s_j=2^{-j}D,\quad D=C_1 r/\sqrt t,\quad
                       t_j=c_\lambda t\,2^{-\lambda j}
$$
对某个 $j\ge0$ 成立。$W$ 为最大原子权，$P'_s$ 为输出右团的环核。$C_1$ 固定充分大，再取 $C_0$ 使 $D\le1$，$\lambda>0$ 充分小。该几何步骤只用二阶矩和平台外质量上盖。于是由 t16w 重原子稿 (1)，再对外窗收缩，每个事件的普通范数至多
$$
 \begin{aligned}
 C m(s_j\sqrt{t_j})\sqrt{A_k(s_j)/t_j}
      &\le C\frac{E(s_j)}{m(s_j)} t_j^{-(1+\delta)/2}\\
      &\le C\frac{E(r)}{m(r)} t^{-p}
                 2^{-j(d-\nu-\lambda(1+\delta)/2)} .
 \end{aligned}
$$
首步先在同一个 $s_j$ 上约去一份磁幂。次步用 $m(s_j)^{-1}\le C2^{-jd}m(D)^{-1}$，$m(D)^{-1}\le C t^{-\delta/2}m(r)^{-1}$ 和 $E(s_j)\le C 2^{j\nu}t^{-\nu/2}E(r)$。取 $\lambda$ 使指数严格为正，求和得到穿孔增益稿 (4) 的替换式
$$
       \|\mathbf1_{\{\Lambda\le r,\ 1-W\ge t\}}v\|
                         \le C\,\frac{E(r)}{m(r)}\,t^{-p}.           \tag{2}
$$

## 余下指数

在穿孔增益稿 (6) 的证明中，将 $B(r)$ 换成 $E(r)$，$p,\eta$ 使用本页的值。令 $D_*=c/(1-cd)$，$T(r)=r E(r)^{-D_*}$。选阈值时所需的 $E(r)^{(1+\eta)/p}\ge C_0 r^2$ 由 $\nu(1+\eta)/p<2$ 得到。式 (2) 与前一稿 (5) 的平衡完全相同。用于二幂求和的条件现在为
$$
   \frac{\sigma p}{2(p+\omega)}>\delta,\qquad
   T(r)/T(s)\le(r/s)^{1-\nu D_*}\quad(r\le s),\qquad
   d-\nu\eta=d(1-\nu D_*)>0 .
$$
都由 $0<\nu<d\le\delta<1/4,\ 2<\sigma<3$ 即得。故前一稿 (6) 后的小量矛盾及调高 $\sigma$ 的步骤给 (1) 首行。再由该稿 (7) 得 $\limsup E^{2\eta}m^4m_*=\infty$。最后按[穿孔分裂 (4)](puncture.md#普通测度上的分裂)需舍去的质量至多
$$
    C\epsilon^{-1} A(C' r/\sqrt\epsilon)
       \le C m(r)^{-4} E(r)^2\epsilon^{-1-2\delta-\nu}
       = C m(r)^{-4} E(r)^{-2\eta}
$$
其中 $\epsilon=\epsilon(r)$。这给 (1) 次行。

**范围。** (1) 的幂作用在给定的模函数 $E$ 上。若已知 $A$ 有严格的幂余量，直接用[穿孔增益稿](gain.md)可避免包络损失。尚未排除严格异点量和穿孔量同时很大的情形。
