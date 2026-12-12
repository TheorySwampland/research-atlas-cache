# 真实内部振子的点源谱在半周期内定相

Lacia。题定实际切线族上取 02 [磁二点正权 (1)–(2)][weight]，$d=1/2+\delta,\ 0<\delta<1/4$。用[单磁谱和长度 (1)–(3)](../light/scalar.md)、02 [参考磁波 (1)–(5)][scalar]、[质量型 (3)][form]、[径向速度 (1)][speed]及各自候选输入。用真实长度的增广网版本。这里的酉伸缩在**正权直积分**上，单条切线无需自相似。磁首项代表使用的另一份逆权不出现。

## 频率与时间

记 $H=M^2,\ Q=\Lambda^2$，$T=(H+Q)/2$ 取非负型和。$\Phi=J1$ 是磁点，磁嵌入的测度为 $m^{2\delta-1}dm/(2\pi\Gamma(2\delta))$。$\Phi$ 作用于质量一阶图，故也作用于 $\sqrt{1+T}$ 的图。定义正测度及 Laplace 变换
$$
 \begin{aligned}
    d\nu(\lambda)&=(1+\lambda)d\|E_T(\lambda)(1+T)^{-1/2}\Phi\|^2,\\
    f(t)&=\int e^{-t\lambda}d\nu(\lambda),\qquad\Re t>0 .
 \end{aligned}
$$
则有单值全纯函数 $g$，
$$
   \boxed{\quad
      f(t)=t^{-\delta}g(t^2),\qquad
      g\ \text{在 }\Re z>-\pi^2\text{ 全纯},\qquad
      g(x)>0\quad(-\pi^2<x<\infty).
   \quad}                                                         \tag{1}
$$
等式在两边定义的公共连通域，实正轴上取正幂。特别地，以分布及 Abel 边界两种意义，
$$
     \boxed{\qquad
       \int e^{-iu\lambda}d\nu(\lambda)
          = e^{-i\pi\delta/2}\,u^{-\delta}g(-u^2),
                       \qquad 0<u<\pi .
                    \qquad}                                       \tag{2}
$$
右边在开段实解析。还有
$$
        g(0)=2^\delta\frac{\Gamma(\delta)}{4\pi\Gamma(2\delta)},
        \qquad g(-u^2)\le C(\pi-u)^{-\delta}
                                       \quad(\pi/2\le u<\pi).       \tag{3}
$$
证明只要对负势井中的点源作有限时间估计。不定义整个 Hilbert 空间上无下界算子的有界热半群。

## 有限井和 Riccati 权

令 $Q_R=\min(Q,R)$，$V_R(z)=(H+zQ_R)/2$，固定 $0<\kappa<\pi$ 并限 $\Re z\ge-\kappa^2$。如果 $0\le l\le t$ 且 $\omega(s)\ge0$ 在 $[l,t]$ 上光滑、满足
$\omega'+\omega^2+\kappa^2\le0$，则
$$
       \|e^{\omega(t)Q/2}e^{-(t-l)V_R(z)}v\|
                        \le\|e^{\omega(l)Q/2}v\| .                  \tag{4}
$$
按右侧有限读。先以 $Q_L=\min(Q,L)$ 作指数权，$L\ge R$。写 $v_s=e^{-(s-l)V_R(z)}v,\ w_s=e^{\omega(s)Q_L/2}v_s$。质量二次型的乘积规则给
$$
 \partial_s\|w_s\|^2=
 -\|M w_s\|^2+
 \left\langle w_s,
  \left(\omega' Q_L+\frac{\omega^2}4|\partial_\Lambda Q_L|^2
                       -(\Re z)Q_R\right)w_s\right\rangle\le0 .
$$
截断处可在长度变量光滑逼近，梯度平方至多 $4Q_L$，用正长度无原子及[长度截断](../horizon/confined.md#长度截断)通过。固定 $R$ 的有界扰动使正时间导数在普通空间合法，零端用强连续性。送 $L\to\infty$ 即得 (4)。

记 $u_s=e^{-sH/2}\Phi$。对每个固定 $0<\theta<1$，有
$$
  \|e^{\theta Q/(2s)}u_s\|+
  s^{-1}\|Q e^{\theta Q/(2s)}u_s\|\le C_\theta s^{-\delta/2},
                       \qquad s>0 .                               \tag{5}
$$
用正权换单位归到 $s=1$。质量余弦核为普通 Gaussian，分到 $j\le|l|\le j+2$ 的光滑片后，磁质量范数至多 $C(1+j)^N e^{-j^2/2}$，真长度上端 $j+2$，和即收敛。

对固定 $R$，由图对偶或直接用 Duhamel 式，
$$
      v_R(t,z)=e^{-tV_R(z)}\Phi
        =u_t-\tfrac z2\int_0^t
                      e^{-(t-s)V_R(z)} Q_R u_s\,ds .                \tag{6}
$$
在 $t>0$ 为普通向量，对 $z$ 整。确实 $\|u_s\|=O(s^{-\delta/2})$，固定 $R$ 可在紧 $z$ 集一致迭代有界扰动。实 $z$ 时与自伴半群的对偶读法一致。

取 $t\le1/2$，先固定 $\epsilon>0$ 使 $\kappa(1/2+\epsilon)<\pi/2$。取 $\omega(s)=\kappa\cot(\kappa(s+\epsilon))$，有 $0<\omega(1/2)\le\omega(s)$，且 $\sup s\omega(s)<1$。用 (4)–(6)，
$$
    \|e^{\omega(t)Q/2}(v_R(t,z)-u_t)\|
                          \le C_{\kappa,\epsilon}|z|\,t^{2-\delta/2}.
                                                                    \tag{7}
$$
若先取稍大的 $\epsilon$ 作第二份权 $\widetilde\omega<\omega$，则对 $R'\ge R$，以 (6) 的有界扰动版把差写成 $e^{-(t-s)V_{R'}(z)}(Q_{R'}-Q_R)v_R(s,z)$ 的积分乘 $-z/2$。以第二份权用 (4)，再以第一份权用 (5)、(7)，得差在普通范数为 $O(e^{-cR})$，局部一致于 $z$。这是因为两权差有正下界，而势差被 $Q\mathbf1_{Q>R}$ 控制。

## 解析延拓与两端

令 $v(t,z)$ 为上述强极限。定义
$$
              g(z)=\langle v(1/2,\bar z),v(1/2,z)\rangle .
$$
这是 $\Re z>-\pi^2$ 的全纯函数。对实 $z>0$，正型单调收敛给 $v(1/2,z)=e^{-(H+zQ)/4}\Phi$。处理点源可先以 $u_\epsilon$ 代 $\Phi$。由 $H\le2V_R(z)$，从质量一阶图对偶到普通空间的热半群界一致，再用 $u_\epsilon\to\Phi$ 的图对偶收敛。按正权酉换元 $V_s H V_s^{-1}=s^2H,\ V_s Q V_s^{-1}=s^{-2}Q,\ V_s\Phi=s^\delta\Phi$，取 $s=t^{-1/2}$ 得 (1) 在正实轴成立。全纯唯一性及温和正测度的边界给 (2)。

严格正性可在每个实 $z>-\pi^2$ 用 (7) 先取 $t_0>0$ 很小，使 $v_R(t_0,z)$ 有共同正下盖。自伴性和谱 Cauchy 给 $\log\|v_R(t,z)\|$ 关于 $t$ 凸，故其在 $t_0/2$ 的共同上盖及在 $t_0$ 的下盖推出在 $1/2$ 的共同下盖。令 $R\to\infty$。$g(0)$ 直接用磁谱。

最后取 $z=-u^2,\ \pi/2\le u<\pi$。设 $\epsilon=(\pi/(2u)-1/2)/2$，取 $\omega(s)=u\cot(u(s+\epsilon))$。在 $s\le\epsilon$ 上有 $s\omega(s)\le1/2$，故 (5)、(7) 在 $t=\epsilon$ 给出 $C\epsilon^{-\delta/2}$ 的加权上盖，常数一致。之后直接从 $\epsilon$ 到 $1/2$ 用 (4)，故 (3) 成立。

## 检验范围

只给相位和低谱离散仍不够。02 同时指出，$0<\gamma<1$ 时
$g(0)(\gamma/\sinh(\gamma t))^\delta$ 是正离散测度的 Laplace 变换，仍符合 (2) 的相位，底为 $\gamma\delta$。与 $\gamma=1$ 的正组合可让首奇点恰在 $\pi$。这只是标量条件的反测，没给真实速度等式、其他插入或磁化场模型。

[weight]: ../../20261211-ising-c4-02-entropy/weight.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[speed]: ../../20261211-ising-c4-02-entropy/critical/radial.md
