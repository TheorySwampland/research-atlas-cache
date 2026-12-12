# 局域真空的一阶有号扰动在零点的负部

ising-03，Lacia。版本 1，2026-12-12 UTC。固定实际切线与非零三次相容标量外响应 $H$，采用[有限指数传播](index.md)、[局域模估计](modular.md)、[滤波](filter.md)及[迹配对](stress.md)的候选前提。$\phi=\mathcal R_H$。以下只研究线性扰动的负部，未将有号扰动代入正态的相对熵公式。

## 结论

对固定 $r>0$，令 $\mathcal N$ 为 $\mathcal A_r\subseteq\mathcal N\subseteq\mathcal A_{3r}$ 的任一 von Neumann 代数，可以取两端之一或[单面纤维稿](fiber.md)的 $\mathscr B$。置

$$
       E_{\mathcal N}(t)=
           \sup_{P\in\mathcal N,\ 0\le P\le1}
                              [-\omega(P)-t\phi(P)] .
$$

这是 $\omega+t\phi$ 的负部总质量。对每个整数 $N\ge2$ 和全部实 $t\ne0$，

$$
       \boxed{\quad
         0<E_{\mathcal N}(t)\le C_N (|t| C_H r^3)^N .
       \quad}                                                       \tag{1}
$$

对 $\mathscr B$，它是逐环带量 $E_e(t)=\operatorname{tr}(\rho_e+tD_e)_-$ 的积分，负部取正值。几乎处处同时对全部 $N$ 有 $0<E_e(t)\le C_{e,N}|t|^N$ 于 $0<|t|\le1$。因而即使所有阶 Taylor 余量上盖都成立，实际负部仍不消失。

若 $h=H(\Theta)\ne0$，对固定 $r$ 另有 $c,C,t_0>0$ 使

$$
        \boxed{\qquad
          E_{\mathcal N}(t)+E_{\mathcal N}(-t)
                          \ge c\exp(-C |t|^{-1/3})
                           \qquad (0<|t|<t_0).
        \qquad}                                                     \tag{2}
$$

这里的下盖对两符号之和成立，未给每一符号或每份条件记录的下盖。一个推论是，若某盘全部非零正收缩都有

$$
        |\phi(P)|\le C\, p\,(1+\log(1/p))^a,\qquad
                      p=\omega(P),\qquad 0\le a<3,                 \tag{3}
$$

则必有 $H(\Theta)=0$。未证 (3)。$a=0$ 甚至推出 $H=0$，由 (1)。

## 正部和负部都不能忽略

严格正性由[指数稿](index.md)可知，在 $\mathcal A_{r/2}$ 和 $\mathcal A_r$ 间插入一个 I 型因子，任意非零 $t$ 时其上 $\omega+t\phi$ 有负谱。上盖用[局域模稿 (2)](modular.md)对正收缩的结论，取 $\delta=1/N$，以

$$
            C_N |t| C_H r^3 p^{1-1/N}-p
$$

为上盖并对 $p\ge0$ 求最大即得。对 $\mathscr B$，谱负部的投影可测，因此积分与上确界可交换。逐环带的严格正性由[指数稿 (1)](index.md)。分别在两个二幂序列 $t=\pm 2^{-j}$ 用 (1) 的 $N+2$ 版本和 Markov 不等式，违反 $E_e(t)\le|t|^N$ 的事件概率可和。由 Borel–Cantelli 及可数交，对几乎所有 $e$ 和每个 $N$，该上盖在充分小的这些尺度成立。凸性及 $E_e(0)=0$ 给每侧的单调性，可插到全部 $0<|t|\le1$。

## 有限算子范数的迹见证

以下假设 $h\ne0$。对充分大的 $n$ 有 $B_n\in\mathcal A_r$，使

$$
           \|B_n\Omega\|\le C_1,\qquad \|B_n\|\le e^{C_2 n},
                     \qquad |\phi(B_n)|\ge c_1 n^3.                 \tag{4}
$$

固定 $N=5$ 及 $r'=r/(2+8N)$。取[迹配对稿 (4)](stress.md)的 $z_{r'}=S(f_{r'})\Omega$，$f_{r'}$ 为实非负紧支概率窗，放在较小菱形中。按该稿 (1) 的极截断取自伴有界 $A_n$，范数至多 $e^n$，使 $\|A_n\Omega-z_{r'}\|\le C_{r'}e^{-n}$。自伴局域向量上的连续性给 $\phi(A_n)\to h$。用[滤波稿 (3)](filter.md)的 $f_n$ 作实时间卷积，令

$$
                        B_n=n^3\int f_n(u)\tau_{r'u}(A_n)\,du .
$$

时间支撑在固定菱形内，$\phi(B_n)=n^3\phi(A_n)$。由 (3) 的正频上盖和迹向量的低能三次上盖，$\|q_n(r'D)z_{r'}\|\le C_{r'}n^{-3}$，加上截断误差即得 (4) 的第一项。为控制算子范数还需 $\|f_n\|_1\le e^{C_N n}$。确实，滤波稿的证明对 $x=-nu,\ u\ge2$ 还给 $|q_n(x)|\le (4u^{-7})^{Nn}$。结合余下半轴上盖得 $\int|q_n|\le e^{C_Nn}$，再用 Fourier 反演和固定时间支撑即可。这样得到 (4) 的第二项。若 $B_n$ 有虚部，下面不能把它当自伴算子。

## 两个正测试

置 $B=B_n$，选复数 $z$，$|z|=1$，使 $t\Re(z\phi(B))=-|t|\,|\phi(B)|$。分别在 $\omega\pm t\phi$ 中取 $(I\pm zB)^*(I\pm zB)$，两式相加给

$$
     2+2\|B\Omega\|^2-4|t|\,|\phi(B)|
       \ge -(1+\|B\|)^2 [E_{\mathcal N}(t)+E_{\mathcal N}(-t)].
$$

$\phi(B^*B)$ 两项相消，故不需它的单独上盖。取 $n=\lceil A |t|^{-1/3}\rceil$，$A$ 足够大，由 (4) 左边至多负一，得到 (2)。

若有 (3) 且 $0<a<3$，产生负部的正测试必有 $C |t|(1+\log(1/p))^a>1$。对小 $|t|$，这迫使 $p\le \exp(-c'|t|^{-1/a})$，故两符号的负部之和也至多 $C'\exp(-c''|t|^{-1/a})$。与 (2) 不相容，证得所述推论。这里可直接取 $\mathcal N=\mathcal A_r$。各上游版本见前述各稿，未作形式化核验。
