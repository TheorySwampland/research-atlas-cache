# 固定宏观窗的真实删域方差

用[镜像二点的删根公式](reciprocal-root.md)的完整原接缝和可用二幂尺度 \(R\)。在平方边际分支 \(q(n)=n^{-3/2+o(1)}\)，取同一固定非负光滑形状 \(f\) 的格点放缩，归一为总权一。它的支撑和到接缝的距离都是 \(R\) 的固定倍数，外部自由边保留[可用尺度的裕量](even-source-variance.md#已有的方差余量)。在其正平台的内部固定一枚同样按 \(R\) 放缩的立方 \(P\)，记
\[
 v_f=G_{D-W}(f,f),\quad V_{\infty,f}=G_\infty(f,f),\quad
 X=|W\cap P|,\quad \mu=EX\asymp R^3q(R),\quad b=b_R=1+B_{\lceil C_0 R\rceil}.
\]
对所有充分大的可用 \(R\)，有
\[
 \frac{-\operatorname{Cov}(v_f,X)}{V_{\infty,f}\mu}\ge c_f b^{-25},
 \qquad
 \frac{\operatorname{Var}_W v_f}{V_{\infty,f}^2}\ge c_f' b^{-50}.
                                                                         \tag{1}
\]
空间形状、离缝距离与窗宽的比、以及读数 \(X\) 的平台都可事前固定。常数允许依赖这个几何。因为 \(b_R=R^{o(1)}\)，归一删域方差在这些尺度上为 \(R^{-o(1)}\)。它可以慢于 \(R\) 的任何负幂趋零。要证明非高斯子列，仍须在无界尺度上得到固定正缺口。

## 一枚介观窗对已删站数的响应

在 \(P\) 内放一个宽 \(s\) 的非负光滑体窗 \(m\)，总权一。在 \(m\) 的正平台内取一枚宽为 \(s\) 的固定小倍数的立方 \(P_s\)。置 \(u_s=\sum_{Q_s}G_\infty,\ h_s=u_s/s^3,\ H_s=u_s/s^{3/2}\)，以及
\[
 X_s=|W\cap P_s|,\quad \mu_s=EX_s\asymp q(R)s^3,\quad
 A_s=\sum_{x,y\in W\cap P_s}G_\infty(x,y),\quad
 Y=1-G_{D-W}(m,m)/V_{D,m}.
\]
假设保护盒的边界像腿至多 \(c h_s/b_s\)。先只删 \(W\cap P_s\)，再增删其余站。由[原磁损容量界 (1)](hole-capacity.md)，逐份记录有 \(Y\ge c h_s X_s^2/(b_s^2 A_s)\)，空集的比取零。深部两访给 \(EA_s\le C\mu_s(b_s+q(R)u_s)\le C'\mu_s b_s\)，末步用 \(q(R)\le C h_s,\ h_s u_s=H_s^2\le C b_s\)。又有 \(p_s=\Pr(X_s>0)\le C q(R)s^{3/2}b_s^{3/2}\)。[深部分量的捕获率与两访](bulk-capture.md)

Cauchy–Schwarz 给 \(E[X_s^3/A_s]\ge (E X_s^{3/2})^2/EA_s\)。条件于 \(X_s>0\) 用 Jensen，\(E X_s^{3/2}\ge\mu_s^{3/2}/\sqrt{p_s}\)。故
\[
 E[YX_s]\ge \frac{c h_s}{b_s^2}\frac{\mu_s^3}{p_s EA_s}
           \ge c\,\mu_s H_s/b_s^{9/2}.                                \tag{2}
\]
软面二阶恒等式及增域给 \(EY\le C q(R)/h_s\)。因此只要
\[
 q(R)s^{3/2}\le \epsilon H_s^2/b_s^{9/2},                             \tag{3}
\]
取充分小的固定 \(\epsilon\)，即可从 (2) 扣除 \(\mu_s EY\)。用 \(V_{D,m}\asymp h_s\)，得到
\[
 -\operatorname{Cov}(G_{D-W}(m,m),X_s)\ge c h_s\mu_s H_s/b_s^{9/2}.   \tag{4}
\]
这里读的是该窗中真实被删的站数。这个读数对不相交小立方可直接求和。

## 在同一宏观窗中相加

取 \(s=\lfloor c_0R/b^4\rfloor\)，其中 \(c_0>0\) 固定且充分小。平方边际保证 \(s\to\infty\)。由 \(q(R)\le C\sqrt b\,R^{-3/2}\) 和 \(H_s^2\ge c/b_s\) 可得 (3)。保护盒可取边长为 \(R\) 的固定倍数，像腿至多 \(Cq(R)\)，由 (3) 和 \(H_s\le C\sqrt{b_s}\) 可吸收到 \(c h_s/b_s\)。所有这些估计对 \(P\) 的严格内部一致。[磁化率和平方泡图的尺度界](thermal-bridge-erasure.md#为每个磁窗选择镜面深度)

在 \(P\) 中放 \(\asymp(R/s)^3\) 枚支撑互不相交的上述小窗 \(m_i\)，其内部立方为 \(P_i\)，计数为 \(X_i\)。原窗系数逐站支配 \(c_f(s/R)^3\sum_i m_i\)。由删根公式，每个 \(-\operatorname{Cov}(G_{D-W}(a,b),I_x)\) 均非负。因此宏观计数中只保留 \(a,b\) 均来自同一枚 \(m_i\)、且 \(x\in P_i\) 的项，就有
\[
 \begin{aligned}
 -\operatorname{Cov}(v_f,X)
 &\ge c_f(s/R)^6\sum_i -\operatorname{Cov}(G_{D-W}(m_i,m_i),X_i)\\
 &\ge c_f' h_R\mu\, (s/R)^6(h_s/h_R) H_s/b_s^{9/2}
 \ge c_f'' h_R\mu\, b^{-25}.
 \end{aligned}                                                        \tag{5}
\]
末步用滑动红外 \(h_s/h_R\ge cR/s\)、\(H_s\ge c/\sqrt{b_s}\) 及 \(b_s\le b\)。固定窗有 \(V_{\infty,f}\asymp h_R\)，且 \(\operatorname{Var}X\le C\mu^2\)，所以 (5) 和 Cauchy–Schwarz 给 (1)。该证明保留了固定的物理边界、磁窗与最终删域。在这些可用尺度上，[删根公式 (1)](reciprocal-root.md#磁根外面的真空) 也将 (5) 直接解释成删掉一枚存活磁根给镜像二点造成的平均相对损失。
