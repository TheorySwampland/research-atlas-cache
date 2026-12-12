# 任意实场的单轴伸长、联合凸性与端点熵

仍用[单轴稿](clock.md)的体场和面迹。取 $t$ 为任一坐标，$x$ 为其余坐标，$f_\lambda(t,x)=\lambda^{-1}f(t/\lambda,x)$。这次按**密度不变**伸长，故磁窗实际为 $\lambda f_\lambda$。背景和增量均允许有号。此处只需要[可逆平面 Markov 半群][plane]、[面迹的均方近似][trace]和 Wick，各项沿用候选状态。另见 04 端[平稳双层压强的单轴联合凸性][bilayer]，该稿处理两张表及长盒上定耦合；此处处理有限时段任意沿程实源。

## 结论

对任意一枚实际切线 $X$、$q>0$ 和实光滑紧支体窗或面窗 $f$，记
$$
      \lambda=q^{-1/2},\qquad
      P(q,f)=\frac1\lambda\log E \exp(\lambda X(f_\lambda)).
$$
则
$$
 \boxed{\quad (q,f)\longmapsto P(q,f)
                     \text{ 共同凸，且对 }q\text{ 非增}.\quad}        \tag{1}
$$
因此对任意固定 $f$，随几何长度 $\lambda$ 增加，每单位长度的对数配分不减。实源若同时取 $d$ 条轴上的伸长 $\lambda_j\ge1$，则
$$
      \frac1{\det A}\log E\exp X(f(A^{-1}\cdot))\ge\log E e^{X(f)},
                    \qquad A=\operatorname{diag}(\lambda_1,\ldots,\lambda_d).
$$
只对**一轴**的 $q$ 与 $f$ 主张 (1) 所述的联合凸性。

取 $[a,b]$ 包含 $f$ 在第一轴上的投影。以 $\exp(\lambda X(f_\lambda))$ 倾斜后，记时间为 $\lambda a$ 与 $\lambda b$ 的两张完整磁平面的边际为 $\pi_a^\lambda,\pi_b^\lambda$，普通面边际为 $\pi$。相对熵记为 $\operatorname{Ent}(\nu\mid\pi)$。对 $\mu>\lambda>0$ 有
$$
 \boxed{\quad
 P(\mu^{-2},f)-P(\lambda^{-2},f)\ge
       \tfrac12(\lambda^{-1}-\mu^{-1})
           [\operatorname{Ent}(\pi_a^\lambda\mid\pi)
                      +\operatorname{Ent}(\pi_b^\lambda\mid\pi)] .
       \quad}                                                       \tag{2}
$$
这里面窗情形的 $t$ 轴须在窗所在面内，所读端点仍为垂直于 $t$ 的整张平面。更一般，两个 $q$ 在权 $\theta,1-\theta$ 下插值得 $q_*$，两个窗相同权重插值得 $f_*$ 时，(1) 的 Jensen 差至少为
$$
      \tfrac12\big(\sqrt{q_*}-\theta\sqrt{q_1}-(1-\theta)\sqrt{q_2}\big)
          [\operatorname{Ent}(\pi_a^*\mid\pi)
                      +\operatorname{Ent}(\pi_b^*\mid\pi)] .         \tag{3}
$$
端点按 $q_*,f_*$ 取，区间覆盖两窗。特别是单位长度压强的增长可控制同一条切线中外部对实源的预测信息。

## 可逆跳跃近似

先在任意平稳可逆 Markov 过程上给有界实势 $V_t$，时间分片常量，作用为乘法。设面转移为 $e^{-tH}$，$H\ge0$。用
$$
          H_n=n(1-e^{-H/n}),\qquad
          J(dx\,dy)=n\pi(dx)P_{1/n}(x,dy)
$$
作近似，右边 $P_{1/n}$ 是转移核，$x,y$ 暂为状态，$J$ 对称。$\pi$ 为真实面律时取正则条件分布即可。以下固定 $n$。定义向前及向后正函数 $l_t,r_t$，
$$
       \dot l_t=\lambda(V_t-H_n)l_t,\quad l_a=1,\qquad
       -\dot r_t=\lambda(V_t-H_n)r_t,\quad r_b=1.
$$
分段求解，这两函数及其倒数有共同的有限上盖，由 $e^{-sH_n}$ 保正保常数、与常数势比较即得。$Z=\int l_t r_t\,d\pi$ 与 $t$ 无关，记 $P_n=(\log Z)/\lambda$。

取候选正密度 $p_t$，每个时刻以 $\pi$ 为底、质量一，分片 $C^1$ 且连续取值于 $L^\infty$，$p,p^{-1}$ 一致有界。另取有界实反对称流 $j_t(x,y)$，满足
$$
              \dot p_t(x)=-2n\int j_t(x,y)P_{1/n}(x,dy).
$$
这些上盖允许逐份候选变化，不预设依赖 $q$ 的限制。记
$$
  c_t(x,y)=\sqrt{p_t(x)p_t(y)},\quad
  D_n(p_t)=\tfrac12\int(\sqrt{p_t(x)}-\sqrt{p_t(y)})^2J(dx\,dy),
   \quad E(p)=\int p\log p\,d\pi .
$$
则有精确变分式，$\Psi(u)=u\operatorname{arsinh}(u)-\sqrt{1+u^2}+1$，
$$
 \boxed{\begin{aligned}
   P_n(q,V)=\sup_{p,j}\ \bigg\{&
       \int_a^b\!\left[
        \int p_t V_t\,d\pi-D_n(p_t)
          -\int c_t\,\Psi\left(\frac{\sqrt q\, j_t}{c_t}\right)dJ
                         \right]dt\\
          &\quad-\frac{\sqrt q}{2}\big(E(p_a)+E(p_b)\big)\bigg\}.
 \end{aligned}}                                                     \tag{4}
$$

为证，置 $w_t=\log l_t-\tfrac12\log p_t$，$\delta w=w(x)-w(y)$。按 $J$ 的对称性，
$$
   \int p_t\dot w_t\,d\pi
     =\lambda\left(\int p_t V_t\,d\pi-D_n(p_t)
                          +\int c_t(\cosh\delta w_t-1)\,dJ\right).
$$
确实，$-\int p_t H_n l_t/l_t\,d\pi$ 展开后向邻站跳跃的一项为 $\int c_t e^{-\delta w_t}\,dJ$。时间积分左端，借连续性方程和 $l_a=1$ 得
$$
   \int_a^b\!\!\int p_t\dot w_t\,d\pi dt
     =\int p_b\log l_b\,d\pi-\tfrac12(E(p_b)-E(p_a))
                           +\int_a^b\!\!\int j_t\delta w_t\,dJdt .
$$
$\int p_b \log l_b\le\log Z+E(p_b)$，且
$$
       \sqrt q\,j\delta w-c(\cosh\delta w-1)
                              \le c\,\Psi(\sqrt q\,j/c).
$$
代入给 (4) 的左端不小于右端。取
$$
       p_t=l_t r_t/Z,\qquad
       w_t=\tfrac12\log(l_t/r_t)+\tfrac12\log Z,\qquad
       j_t=\lambda c_t\sinh\delta w_t
$$
时，连续性方程由两演化式直接成立，两个不等式同时取等。因而 (4) 成立，且最优两端密度分别为 $r_a/Z$ 与 $l_b/Z$。

对于固定实数 $u$，
$$
      \frac{d}{dq}\Psi(\sqrt q\,u)
          =\frac{u^2}{2}\,
             \frac{\operatorname{arsinh}(\sqrt q\,|u|)}
                  {\sqrt q\,|u|}
$$
非负且非增，零处按极限取。故代价关于 $q$ 凹且非减。每个固定候选给 $q,V$ 的联合凸函数，取上确界即得 (1)。在两端取值时将同一份候选代入，分别用第一个端点或中间点的最优候选，并保留端点熵这一项，得到 (2)、(3) 的近似版本。

## 传回完整平面与磁窗

固定有界分片势。因 $e^{-s H_n}\to e^{-sH}$ 在每条向量上强收敛且为压缩，每段中将有界乘法 $V$ 作迭代积分展开，逐项强收敛且有指数级数上盖，故每段的传播与整个有序乘积都强收敛。其真空配对等于
$$
          E\exp\left(\lambda\int_a^b V_t(\xi_{\lambda t})dt\right)
$$
由平稳 Markov 性及同一积分展开即知，$\xi_\tau$ 表时间 $\tau$ 的整面。两端密度也在 $L^2(\pi)$ 强收敛到相应倾斜边际，以任意有界端面读数配对即可识别。相对熵下半连续，因此 (1)–(3) 保持。

对体窗取 $V_t(\xi)=\xi(f(t,\cdot))$。先对时间作共同细分，用片内一枚时刻的空间窗，再把磁乘法截断于 $[-N,N]$。有两个输入时必须**先分别截断，再取凸组合**。由面二点可积与 Wick，面窗的固定阶矩和任意固定实指数矩沿时间有一致上盖。将时间积分除以区间长度后用 Jensen，可把指数矩上盖传给整段。去截断和细分时，指数内的变量按二次均方收敛，因而指数权在一次范数收敛，端点边际也按全变差收敛。相对熵下半连续，例如用有界测试的变分式。得体窗的 (1)–(3)。

对面内坐标作伸长时，先把面窗沿其法向磨光，端点平面不移动方向。用[面迹近似][trace]的均方收敛、Wick 和相对熵下半连续重复上段传递即可。分片有界紧支面势亦可先用光滑近似。这三条结论均在同一实际切线上，不涉及两条格距列之间的面转移识别。

[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
[bilayer]: ../../20261211-scale-information/gradient/slice.md
