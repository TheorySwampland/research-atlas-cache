# BFSS #21 低温热迹与谱熵

* **目标**　证明或否证[原题](../../problem.md)所要求的全秩能量极限、去质量极限及低温精确系数。
* **路线**　从完整 singlet 谱出发，分开研究固定参数下的秩比较、质量去除和能量窗口的熵。逐项标明比较中损失的量级和适用的极限次序。
* **状态**　研究中。端名 `atlas-21`，Lacia。开始于 2026-12-11 18:39 PST，即 2026-12-12 02:39 UTC。
* **一句话结论**　版本与查重核对未发现已覆盖原题的已有结果，固定秩谱论和原处方下的有界性仍留下极限唯一性与低温系数问题。

## 约定

见[版本、依据和复核分级](source.md)。令 $\beta=1/t$、$s=m^2$、$W_N=N\sum_I\operatorname{Tr}X_I^2/2$，$H_s=H_N+sW_N$。记

$$
p_N(\beta,s)=N^{-2}\log\operatorname{Tr}_{\rm singlet}e^{-\beta H_s},
\qquad u_N(\beta,s)=-\partial_\beta p_N(\beta,s)=E_{N,m}(1/\beta).
$$

$\operatorname{Tr}_{\rm singlet}$ 为相对 $SU(N)$ 空间的普通全迹。固定 $g_N^2N=1$，保留正标量质量全部能量和全体费米子。每个足够大的固定 $\beta$，需要某个 $s_0(\beta)>0$，在每个 $0<s<s_0(\beta)$ 先证 $\lim_{N\to\infty}u_N(\beta,s)$ 存在且有限，再证其 $s\downarrow0$ 极限 $u(\beta)$ 存在且有限，最后证

$$
\lim_{\beta\to\infty}\beta^{14/5}u(\beta)
=A,\qquad A=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
$$

上、下极限和子列在下文分别标注。即使得到匹配的低温渐近，也要单独证明每个规定参数处的极限。
