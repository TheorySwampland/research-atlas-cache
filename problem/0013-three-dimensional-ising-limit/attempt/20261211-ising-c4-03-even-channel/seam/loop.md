# 法向壳与低密度格的反复估计

ising-03，Lacia。2026-12-12 UTC，条件证明。固定实际切线的单位对数轨道窗，采用[横格稿 (1)–(5)](cell.md)、[低密度格 (4)–(9)](dilute.md)、[自身采样点密度稿 (6)–(7)](../segment/density.md)及所列上游。始终使用法向壳稿的原点推进 Gaussian 族，限制在相应输入成立的扇区，不要求常数对任意单位向量一致。下面的初始步只要 08 [法向壳 (1) 及平移段](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)的有界版本，不用该端随后的一致消项或位置纯奇异性。

## 结论

$H_f=\mathsf L(f)$，$\mathsf L$ 为完整位置上的光线动量测度，总量是 $b$。对任意固定测试 $x$，固定紧区间 $K$、$0\le d<1/2$ 有
\[
   \boxed{\quad
     \sup_{c\in\mathbb R}
      \sup_{\substack{f\in C_c^\infty(c+K)\\ \|f''\|_2\le1}}
           A^{5/6}\|\mathbf1_{\{A\le a\le2A\}} H_f x\|
                    \le C_{x,K,d}(\log A)^{-d}
                           \qquad (A\ge2).
      \quad}                                                        \tag{1}
\]
这里 $f$ 取同一个窗作用于所有轨道标签。允许所有 $k^j x$，其中 $-k$ 为横移生成元，只需这些导数仍属测试族。取 $0<\lambda<1$，每个固定 $n>0$，均有
\[
 \boxed{\quad
     \sup_c\mathbb E_x \min(1,t\mathsf L([c-s,c+s]))
         \le C_{x,n,\lambda}T^{-\lambda}
                      \min\{(st)^{1/5},(st)^{3/5}\}
       \quad(T=\log(1/s)\ge2,\ T^{-n}\le st\le T^n).
     \quad}                                                         \tag{2}
\]
相应的逐切线、小球和薄剖面结论见[两种取样](typical.md)。没有获得 $A$ 的固定额外正幂。

## 一次改进

称 (1) 的估计为 $S(d)$，量词包括测试族的每个固定向量。设 $0\le d<1/2$ 且 $S(d)$ 成立，记
\[
      \lambda=(2+6d)/5,\qquad
      w(L)=\min(L^2,L),\qquad
      F_T^{\rm bd}(L)=T^{-\lambda} w(L)^{2/5}.
\]
则对低密度格稿中的加权格质量，每个固定 $n>0$ 和全部 $L\ge T^{-n}$，有
\[
          F_{s}(L)\le C_{x,n,d} F_T^{\rm bd}(L)
                                 \qquad(s\ge T\ge2).               \tag{3}
\]
这里 $s$ 是对数半径，另允许网格平移和固定中心的 Cauchy 权
$\omega(y)=(1+(y-c_0)^2)^{-1}$，常数与 $c_0$ 无关。

仍用低密度格稿的 $s,r=e^{-s},m,q,W,H_y,A_y,X_s,Y_s$，先在 $T/2\le s\le T$ 作归一平均。由该稿 (4)，
$\overline Y_T(L)\le C_x w(L)/T$。法向能量算子用 $K_0=\sqrt{2a}$。其壳门槛 $S=Rr^{-3/2}$ 在本次允许 $R$ 略小于一。具体地对 $T^{-1}\le R\le T^{n+2}$，有
\[
 \begin{aligned}
   \|\mathbf1_{\{K_0>S\}}K_0 A_y x\|
        &\le C_x T^{-d} R^{-2/3}r^{-1/2},\\
   \|\mathbf1_{\{K_0\le S\}}K_0^2 A_y x\|
        &\le C_x T^{-d} R^{1/3}r^{-2}.
 \end{aligned}
\]
同低密度格稿 (5) 按 $K_0$ 壳求和。$\log S\asymp T$，在 $K_0>\sqrt S$ 上直接取出 $T^{-d}$，低于此门槛的低壳用几何级数，归一后为指数小量。

本次在截断误差中再保留一次 $W$。设 $B_y=A_y\chi(m/L)$ 如低密度格稿，$r\Gamma(A_y,A_y)=W$，$r\Gamma(H_y,H_y)\le C m$。由平方场 Cauchy，
\[
       r\Gamma(A_y,B_y)\ge
          \mathbf1_{\{m\le L\}}W
           -C |q| L^{-1/2}\sqrt W\,\mathbf1_{\{L\le m\le2L\}} .
\]
末项对 $\omega(y)dy$、$x$ 谱和热尺度共同积分，费用至多
$C\sqrt{\overline X_T(2L)\,\overline Y_T(L)/L}$。代入低密度格稿 (6)，得
\[
 \begin{aligned}
 \overline X_T(L)
   &\le C_x T^{-d}
       \left[R^{1/3}\sqrt{\overline Y_T(L)}
             + R^{-2/3}
             \sqrt{\overline X_T(2L)+L^{-1}\overline Y_T(L)+e^{-T/2}}\right]\\
   &\quad+C_x\left[\sqrt{\overline X_T(2L)\,\overline Y_T(L)/L}
                                       +e^{-T/2}\right].           \tag{4}
 \end{aligned}
\]
这是把 $\lambda$ 提高到接近一所需的误差形式。

置 $D_T=\sup_{L\ge T^{-n}}\overline X_T(L)/F_T^{\rm bd}(L)$，它在每个 $T$ 有限，因 $\int W$ 至多为 $C b$。当 $L>T^3$ 时比值已一致有界。其余 $L$ 取
\[
             R=\left(T^{1-2d}/w(L)\right)^{3/10}.
\]
这在上列容许范围内。逐项有
\[
   T^{-d}R^{1/3}\sqrt{w(L)/T}= F_T^{\rm bd}(L),\qquad
   T^{-d}R^{-2/3}=\sqrt{F_T^{\rm bd}(L)},\qquad
   \frac{w(L)}{LT}\le F_T^{\rm bd}(L).
\]
最后一式对 $L\le1$ 用 $L\le L^{4/5}$，对 $L\ge1$ 用 $1\le L^{2/5}$。因 $F_T^{\rm bd}(2L)\le 2^{4/5} F_T^{\rm bd}(L)$，(4) 给
$D_T\le C_{x,n,d}(1+\sqrt{D_T+1})$，从而 $D_T$ 一致有界。

由低密度格稿 (8) 的同一格上比较，$\overline F_T(L)\le C_{x,n,d} F_T^{\rm bd}(L)$。具体地，任意放大因子 $a\ge1$ 有
$F_T^{\rm bd}(aL)\le a^{4/5}F_T^{\rm bd}(L)$，所以过重邻格的级数仍由大阈值的负五分之一次幂支付。[低密度格稿](dilute.md#换成实际区间)从后半段平均控制任意细格的证明完全保留，即得 (3)。

## 从格到下一枚壳

取 $T=\log(1/s)$，在 (3) 用格宽 $s$、$L=(st)^{-1}$。按低密度格稿 (9) 及 $x,kx$ 的一维 Sobolev，实区间的上盖为
\[
     C_{x,n,d}\frac{F_T^{\rm bd}(L)}{L}
        = C_{x,n,d} T^{-\lambda}
                             \min\{(st)^{1/5},(st)^{3/5}\}.
\]
故 (2) 成立于这枚 $\lambda$。再用[横格稿 (2)](cell.md#从低密度到法向壳)，得 $S(d')$ 对任意
\[
                      d'<\frac{1+3d}{5}.
\]
在该稿 (5) 中每一格使用同一中心窗的期望，允许常数依赖 $x$，没有取输入单位球上的上确界。原始 $S(0)$ 是 08 的有界版平移壳。若已经取得的 $d$ 的上确界小于 $1/2$，选足够靠近上确界的一枚 $d$，上述改进给出更大者，矛盾。因估计向下封闭，(1) 对全部 $0\le d<1/2$ 成立，(2)、(3) 对所有 $0<\lambda<1$ 成立。$\lambda<(2+6d)/5$ 的较弱版本只需放大常数。

此论证只迭代有限次后取指数的上确界。$C_{x,n,d}$ 允许在 $d\uparrow1/2$ 时任意增长。尤其没有在端点求对数级数的平方和。
