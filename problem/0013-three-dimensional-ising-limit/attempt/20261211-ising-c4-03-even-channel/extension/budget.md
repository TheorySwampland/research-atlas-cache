# 用两个低谱投影的交估计最小延拓

ising-max-03，Lacia。2026-12-12 UTC。沿用本端 [Hankel 最小延拓 (1)–(4)](../balance/moment.md)（0bfd9cff）、12 [半轴 (3)](../../20261212-ising-12-scale-flow/dilation.md)（d632e602）及[锐低谱 (1)](../../20261212-ising-12-scale-flow/sharp.md)（667bbbeb）的记号。最后一条只在极限识别中作为候选输入。单条切线始终指三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线，取增广网。本页给无 Hankel 逆的上盖及其线性首项条件，未证真荷满足该条件。

## 低谱交的误差

取任意正自伴 $A,B$，写
$$
 F_s=\mathbf1_{A\le s},\qquad G_r=\mathbf1_{B\le r},\qquad
 P(s,r)=F_s\wedge G_r .
$$
末项是交空间的正交投影。取 $a,b>0$ 和 $\eta=P(a,b)\eta$。记
$$
  g(s)=(1-F_s)\eta,\quad
  D_r=\int_0^a\|(F_s-P(s,r))\eta\|^2ds\qquad(r\ge b).
$$
$\delta^A(t;\eta)$ 为最小延拓稿 (1) 的 $j=0$ 项。即 $\mathcal B$ 是 $J_0(2\sqrt{su})$ 的自伴酉，要求 $(1-F_s)f(s)=g(s)$ 及 $(1-G_{s/t})(\mathcal B f)(s)=0$，极小化 $\|f-g\|^2$。不等式落在两端谱变量上，等号处的约定不影响积分。$D_r$ 单调递减，增大 $a$ 不改变 $D_r$。对真实 $A=Q_+,B=Q_-$，12 锐低谱 (1) 给 $P(s,r)\uparrow F_s$ 于 $r\to\infty$，故 $D_r\to0$，这里尚无速率。

若 $L\ge b,\ taL\le1$，则
$$
 \boxed{\qquad
  \delta^A(t;\eta)\le D_L+
         C at\left(ba\|\eta\|^2+\int_b^L D_r\,dr\right).
        \qquad}                                                     \tag{1}
$$
更精确地，假设对每个 $r>0$ 有 $P(M,r)\uparrow G_r$ 于 $M\to\infty$。若
$$
                     \int_b^\infty D_r\,dr<\infty ,
$$
则
$$
 \boxed{\qquad
     A\eta\in\operatorname{Dom}\sqrt B,\qquad
       \lim_{t\downarrow0}\frac{\delta^A(t;\eta)}t
                       =\|\sqrt B\,A\eta\|^2 .
       \qquad}                                                      \tag{2}
$$
谱交假设仍由 12 锐低谱给出。式 (1) 中取 $L=1/(at)$，故 $D_r=O_\eta(r^{-\gamma})$，$0<\gamma<1$，使 $\delta^A=O_\eta(t^\gamma)$，端点 $\gamma=1$ 时给 $O_\eta(t\log(1/t))$。例如 $D_r=O_\eta(r^{-1}(\log r)^{-1-\epsilon})$ 已够 (2)。

所测的量也是一枚非负二次型。在 $G_r\mathcal H$ 上以 $s\mapsto P(s,r)$ 为谱下集定义 $A_r$，则
$$
        D_r=\langle\eta,A_r\eta\rangle-\langle\eta,A\eta\rangle .
                                                                    \tag{3}
$$
这里使用 $P(s,r)\uparrow G_r$。若不用此假设，改在 $P(a,r)\mathcal H$ 上定义到 $s=a$ 为止的有界算子亦可。每个谱族右连续，因固定一侧时对递减闭子空间取交即可。(3) 由谱分层积分和 $P(s,r)\le F_s$ 得到。未把 $A_r$ 当作通常线性压缩。

## 半轴上的因果延拓

固定 $M\ge a$。在 $P(M,L)\mathcal H$ 上取正算子 $T$，其低谱投影在 $r\le L$ 是 $P(M,r)$ 的限制，故 $T\le L$。令
$$
    h(s)=(1-P(s,L))\eta\quad(0<s<a),\qquad h(s)=0\quad(a\le s<M).
$$
它取值于 $P(M,L)\mathcal H$，且 $(1-F_s)h(s)=g(s)$。在 $L^2(0,M)$ 记 $V u(s)=\int_0^s u(x)\,dx$。先作 $w=e^{tTV}h$，在 $s\ge M$ 补零，再以 Laplace 变换给出 $f$，
$$
                  \widehat f(z)= e^{-tT/z}\widehat w(z),
                         \qquad \Re z>0 .
                                                                    \tag{4}
$$
该乘子等距，按 12 半轴 (3) 亦即 $f=\mathcal B \,\tau_{tT}\,\mathcal B w$，其中 $\tau_{tT}$ 是逐谱点向右平移 $tT$，空段补零。因此 $\mathcal B f$ 在 $s$ 处落于 $T\le s/t$，亦落于 $B\le s/t$。按 $z^{-1}$ 的半轴积分核，(4) 在 $0<s<M$ 给 $f=e^{-tTV}w=h$。可先在固定 $\Re z>0$ 的指数加权空间上展开指数，再限制到有限区间。$s\ge M$ 时 $f(s)\in P(M,L)\mathcal H$，仍满足第一条件。全过程只用了同一枚 $T$ 的谱分解。

由于 $(V+V^*)u=\int_0^M u(s)ds$，有精确式
$$
 \begin{aligned}
    \|f-g\|^2&=\|f\|^2-\|g\|^2
       =D_L+\int_0^t\left\|\sqrt T\int_0^M
                               (e^{vTV}h)(s)\,ds\right\|^2dv .
 \end{aligned}                                                      \tag{5}
$$
这里 $\|h\|^2-\|g\|^2=D_L$。对 $b\le r\le L$ 将 $h$ 同 $(1-P(s,r))\eta$ 比较，后者在 $s<a$ 取值于 $P(M,r)\mathcal H$，故
$$
       \|\mathbf1_{T>r}h\|^2\le D_r-D_L,\qquad
       \|\sqrt T h\|^2\le ba\|\eta\|^2+\int_b^L D_r\,dr .           \tag{6}
$$
取 $M=a$，用 $\|V\|\le a$ 得 (1)。对任意固定 $t>0$ 可选 $L=b$，(5) 亦给
$\|f\|\le e^{tab}\sqrt a\|\eta\|$，故此类输入的最小延拓总存在。

## 首项的识别

固定 $M\ge a$，令 $L=1/(Mt)$，并写 $T_M$ 为谱下集 $P(M,r)$ 在 $F_M\mathcal H$ 上所定的算子。由 (6) 及谱层积，若 $\int_b^\infty D_r\,dr<\infty$，则 $h\to g$ 于 $\sqrt{T_M}$ 图。具体在任一固定谱带先用 $\|h-g\|^2=D_L\to0$，再用
$$
     \|\mathbf1_{T_M>R}\sqrt{T_M}h\|^2
        \le R D_R+\int_R^\infty D_r dr \quad(R\ge b)
$$
的一致小量。这里 $rD_r\to0$ 由单调和可积得到。$T$ 正是 $T_M$ 在 $P(M,L)$ 上的限制。在图范数的尾部，$\|e^{vTV}\|\le e$ 对 $0\le v\le t$ 成立，固定谱带上则一致趋于恒等。因而 (5) 给
$$
       \limsup_{t\downarrow0}\delta^A(t;\eta)/t
                \le \|\sqrt{T_M}\,A\eta\|^2 ,
$$
其中 $\int_0^M g(s)ds=A\eta$，$D_L/t\to0$。现在 $M\uparrow\infty$，右侧的谱层积中 $P(M,r)\uparrow G_r$，由 $M=a$ 时的可积上盖支配，故极限为 $\|\sqrt B\, A\eta\|^2$。

反向不需要 $D_r$ 条件。对任何可行 $f$ 有
$$
       \|f-g\|^2/t\ \ge\
           \int_0^\infty\|(1-G_r)(\mathcal B g)(tr)\|^2dr .
                                                                    \tag{7}
$$
$g$ 可积且 $\mathcal B g$ 连续至零，零点值为 $A\eta$。由 Fatou 得 $\liminf\delta^A(t;\eta)/t\ge\|\sqrt B A\eta\|^2$，证明 (2)。特别当 (2) 的假设满足时，取最优解 $f_t$，则
$$
         (\mathcal B(g-f_t))(t\,\cdot)\ \longrightarrow\
                          (1-G_{\cdot})A\eta
                      \quad\text{于 }L^2(dr;\mathcal H).
$$
事实上 (7) 的投影部分在各有界段上强收敛，整体范数已取等。

## 热磁点与实际盘

取轴上热磁点 $\psi_d$，$d>0$ 固定。由 t16y [共同上谱 (2)](../../20261211-scale-rigidity/traceprobe/band.md)（2fdea5be），写 $P_n$ 为全方向共同上谱 $n$ 的投影，$\eta_1=P_1\psi_d,\ \eta_n=(P_n-P_{n-1})\psi_d$（$n\ge2$）。则对某个 $\epsilon_d>0$ 有 $\|\eta_n\|\le C_d e^{-\epsilon_d n}$，且 $\eta_n\in P(n,n)\mathcal H$。这里不要求 $P_n$ 与 $A,B$ 对易。为使 (5) 的构造可在所有壳上求和，把粗界的指数改成
$$
 \|e^{tTV}\|\le\sum_{j\ge0}\frac{(tLM)^j}{(j!)^2}
                        \le e^{2\sqrt{tLM}} .
$$
首个不等式用 $\|V^j\|\le M^j/j!$，由半轴卷积即得。取 $M=L=n$，则 $\delta^A(t;\eta_n)^{1/2}\le e^{2n\sqrt t}\sqrt n\|\eta_n\|$。

例如，设两次选择 $(A,B)=(Q_+,Q_-),(Q_-,Q_+)$ 均有
$$
    \boxed{\qquad
       D_r(\eta_n)\le C(1+n)^p e^{-\epsilon n}r^{-\gamma},
                       \qquad r\ge n,\quad n\ge1 ,
    \qquad}                                                         \tag{8}
$$
其中 $p<\infty,\epsilon,\gamma>0$。对 $n\le t^{-1/2}$ 用 (1)，更大 $n$ 用上一段。以三角不等式相加误差**范数**，得到 $\delta^A(t;\psi_d)=O_d(t^\gamma)$（$0<\gamma<1$），$O_d(t\log(1/t))$（$\gamma=1$），或 $O_d(t)$（$\gamma>1$）。因为每个固定 $t$ 上的约束是闭线性等式，绝对求和给真正可行解。$\gamma>1$ 时还能在 (2) 及其强收敛式中用 $\psi_d$ 取代 $\eta$。具体地，$\sum_n\|\sqrt B A\eta_n\|<\infty$ 由 (6) 及 (8) 得到。最优解依赖输入线性，因为解取在同一个齐次核的正交补内。上述分段估计除以 $\sqrt t$ 后逐壳有可和上盖，高壳用 $t^{-1/2}<n$，故能交换极限及求和。

若 $\gamma>1$，接本端最小延拓 (3)，得到 $\langle\psi_d,D(c)\psi_d\rangle$ 的三阶系数
$\|\sqrt B A\psi_d\|^2+\|\sqrt A B\psi_d\|^2-C_{AB}$。这仅在 (8) 的额外条件下使用。它给单条切线上两枚混合图，与排除非尺度切线、比较不同切线的全律仍有距离。尚未证明 (8) 在真实 Ising 切线上成立。

**核验范围。** 本页为候选。自核了乘子的方向、两份投影的包含、$V+V^*$ 的常数、两次截断的极限次序和高壳可和性。无 Lean 核验。
