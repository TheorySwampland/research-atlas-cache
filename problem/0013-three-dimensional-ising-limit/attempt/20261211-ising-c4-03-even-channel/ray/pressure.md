# 有号迹质量的矩等于两种波的振子交叉项

ising-max-03，Lacia。固定题定临界 Ising 模型，始终取同一份 02 回归平衡测度 $m$，$\int b\,dm<\infty$ 且 $\int b^{\theta/2}dm<\infty$，$0<\theta<1$。采用[迹质量 (1)–(6)](mass.md)、[两种波 (1)–(4)](both.md)（`bb03ee65`）、[余项 (1)](gaussian.md)、02 [对偶稿 (3)][dual]（Git blob `ac944352f902`）与各自候选上游。以下不要求双迹表为零。

## 有号量的相认

$V=V_1=e^{-Q/2}\zeta,\ W=W_1=e^{Q/2}e^{-H/4}U$，$H=M^2,\ Q=\Lambda^2$。设 $A=\|W\|^2,\ B=\|V\|^2$，$T=(H+Q)/2$，$J=T-1/2$。这里 $J$ 只表二次型，$J(v,w)$ 为极化，$J[v]=J(v,v)$。记 $\Phi$ 为[迹质量](mass.md)的实有号测度，置
$$
            I=\int_0^\infty(u^2-1)\,d\Phi(u).
$$
则
$$
 \boxed{\begin{aligned}
   \int \big(c_X(Qe^{-tH}U)-2t\big)\,dm(X)&=-t I\qquad(t>0),\\
   \int
       \begin{pmatrix} J[W]&J(W,V)\\J(V,W)&J[V]\end{pmatrix}dm
     &=-\frac I4\begin{pmatrix}0&1\\1&0\end{pmatrix},\\
                 |I|&\le C\int b\,dm .
 \end{aligned}}                                                     \tag{1}
$$
所有中心积分均按**所示合量**绝对可积，常数 $C$ 不含回归测度总量或其低次矩。若再用 t16w [剪切倒数关系 (3)][reciprocal]（`1395a745`，Git blob `7c740094eb79`），剪切偶行的扣除测度为 $\Phi_t$，则 $\Phi_c=\Phi_t+\Phi/2$ 满足 $\int d\Phi_c=0,\ \int u^2d\Phi_c=I/2$。不可将 $\Phi$ 本身当成倒数对称测度。

## 迹槽与真实压力

令 $F_X(t)=c_X(Qe^{-tH}U)$。02 对偶稿 (3) 对每个 $s>0$ 给
$$
          \tfrac14 F_X'(1/(4s^2))-\tfrac12
                         =J_s(V_s,W_s),\qquad
                 J_s=\mathfrak h_s-\tfrac12 .
$$
右侧至多 $C\sqrt{d_V(s)}$，由高斯余项稿和 t16w 图传递上界，单位尺度至多 $CP(X)$。$P$ 是迹幅的指数包络，$\int P\,dm<\infty$。由单位换算，右端的中心绝对积分一致有界，有号积分为常数 $L$。因 $F_X(t)=O(t)$，从 $0$ 积到 $t$ 得
$$
                \int(F_X(t)-2t)dm=4tL .
$$
特别这不是把 $\int F_X(t)dm$ 单独当成有限量。

对 $t$ 以 $e^{-t}dt$ 积分，逐条用 02 对偶稿的高斯长度分段交换 $c,Q$ 和时间积分。记 $h_1=1/(1+M^2)$，$T_1^{\rm e}=Z_X-J_t h_1$，$L_1^{\rm tr}=-2Z_X-J_\ell h_1$。于是
$$
     4L=\int \big(c_X(QJ_c h_1)-2\big)dm
          =-2\int(1+d_X(1))dm-\tfrac12\int c_X(Q L_1^{\rm tr})dm ,
$$
这里 $d_X(1)=c_X(QT_1^{\rm e})/2$ 表双频率稿的接触值，因 $J_c h_1=-T_1^{\rm e}-L_1^{\rm tr}/2$ 于正长度。代迹质量稿 (2) 得 $4L=-I$。两对角积分为零由[两种波稿](both.md)末节。

对二次量级，令 $P_s^\circ=W_s-V_s/B_s$，$D_s^\circ=V_s-W_s/A_s$。在 $s=1$ 略去下标。则
$$
              L=\int J(V,P^\circ)dm
$$
因为 $J[V]/B=-\partial_{\log s}\log B_s|_{s=1}/2$ 有绝对可积上盖，且原函数在固定点集的每一点连续，回归平衡给零均值。右端用 Cauchy，
$$
     |L|\le\left(\int d_V(1)dm\right)^{1/2}
                 \left(\int\|(T+1)^{1/2}P^\circ\|^2dm\right)^{1/2}.
$$
两个括号内都至多 $C\int b\,dm$，由两种波稿 (1)。这避免使用通常只在迹幅一次量级的单槽估计。

## 去掉每个中心的平行分量

还有不带中心导数的表达式
$$
 \boxed{\begin{aligned}
    I/2
        &=\int B\left(\mathfrak h_1[P^\circ]
               -\frac{\mathfrak h_1[V]}B\|P^\circ\|^2\right)dm\\
        &=\int A\left(\mathfrak h_1[D^\circ]
               -\frac{\mathfrak h_1[W]}A\|D^\circ\|^2\right)dm .
 \end{aligned}}                                                     \tag{2}
$$
确实 $B_s\|P_s^\circ\|^2=A_sB_s-1=A_s\|D_s^\circ\|^2$，该非负量的积分有限。由 $\dot A_s=2J_s[W_s],\ \dot B_s=-2J_s[V_s]$，
$$
    \tfrac12\partial_{\log s}(A_sB_s-1)
      =B_s J_s[P_s^\circ]-J_s[V_s]\|P_s^\circ\|^2
                         +2J_s(W_s,V_s)-2J_s[V_s]/B_s .
$$
每项在单位时间段和中心上绝对可积，先积时间由不变性使左侧积分零。用 (1) 和上节的对数导数，再将 $J_s$ 换回 $\mathfrak h_s$，得到第一式。取负导数交换两波得到第二式。此处所有向量可取实结构，或将非对角项读作实部。

例如 $I\le0$ 时，若 $AB>1$ 有正测度，则有正测度一族中心上，垂直于 $V$ 的 $P^\circ$ 非零且其 Rayleigh 商不超过 $V$ 的 Rayleigh 商。另可为 $D^\circ$ 与 $W$ 取得同样的结论。未证明 $I$ 的符号，也未把两份中心合并。即便 $I=0$，有号测度的两个矩相同仍不等于整份混合核消失。

[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
[reciprocal]: ../../20261211-conformal-locality/ray/reciprocal.md
