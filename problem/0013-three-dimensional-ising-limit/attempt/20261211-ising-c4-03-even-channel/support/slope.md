# 修正压力等于复高斯尾缺口的斜率

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[单个实预解稿 (1)–(7)](bessel.md)、[高斯压力 (1)](gaussian.md)、[修正压力 (1)](rate.md)、[统一下盖 (1)](uniform.md)及其候选前提。后三稿 Git blob 依次为 ae0c40444、30742b87e、70e43a5ea。以下固定实际切线 $X$，用同一个增广网的 $\rho,J,\Lambda$。不作伸缩平均。

## 结论

令 $a>0$，$z=a+it$，$\delta\in[\delta_-,\delta_+]$，$\gamma=2\delta$，$s=-\tfrac12\log(2a)$，$H(v)=\int e^{-v m^2}d\rho(m)$，$Z(s)=H(e^{-2s})$。沿用实预解稿的复高斯 $f_z$、尾 $G_{z,T}$ 和缺口 $E_{\delta,z}$。有扩展值恒等式

$$
 \boxed{\quad
 \lim_{t\to+\infty}\frac{E_{\delta,a+it}}{2t}
     =\lim_{t\to+\infty}\frac{1}{2t}\int_0^\infty
                        \|\mathbf1_{\Lambda^2\le T}JG_{a+it,T}\|^2\,dT
     = B_{2\delta}(a).
 \quad}                                                             \tag{1}
$$

当 $L_X(a)<\infty$ 时，对该 $X,a$ 的收敛关于 $\delta$ 一致。无穷情形下同样一致趋正无穷。特别对任何非固定 $X$，所有这些比较指数的斜率都有严格正的共同下盖。下面只用二点及长度图来识别修正项。由[低参数实预解](average.md)还可直接对单槽实预解给出代价。

## 参考上盖的首项

记 $D(p)=|1-4izp|^2$。实预解稿 (3) 按 $|B-f|^2=2\Re(\bar f(f-B))+|B|^2-|f|^2$ 分开。第一项用 $\int_\mathbb R(1-\cos pu)dp/(\pi p^2)=u$，得到

$$
  \Re\int \overline{f_z(m)}(4z\delta-4z^2m^2)f_z(m)\,d\rho(m)
     =4a\delta H(2a)+4(a^2-t^2)H'(2a).
$$

确实先在 $p$ 对称截断，配对余弦后再积分。由 $j_\delta$ 的多项式上盖和 $\Re(1/z)>0$，可用 $u|h_z(u)|$ 与衰减高斯控制绝对值。上式的 $u$ 矩由 $B_z$ 在零处求导。第二项用 $|B_z|^2$ 的显式式子，扣去 $\|f'_z\|^2=-4|z|^2H'(2a)$，得

$$
 \begin{aligned}
 C_{\delta,z}-\|f'_z\|^2
  &= 4a\delta H(2a)+8a^2H'(2a)\\
  &\qquad+\frac1{2\pi}\operatorname{PV}\int_\mathbb R
           \left[D(p)^{-\delta}H\left(\frac{2a}{D(p)}\right)
                                    -H(2a)\right]\frac{dp}{p^2}.
 \end{aligned}                                                       \tag{2}
$$

二次项 $t^2$ 因而精确消掉。令 $u=4tp$，则 $D=(1+u)^2+(au/t)^2$。除以 $2t$ 再取极限，得到

$$
  \lim_{t\to+\infty}\frac{C_{\delta,a+it}-\|f'_{a+it}\|^2}{2t}
     =\frac1\pi\operatorname{PV}\int_{\mathbb R}
       \left[|1+u|^{-2\delta}H\left(\frac{2a}{(1+u)^2}\right)
                                  -H(2a)\right]\frac{du}{u^2} .
                                                                    \tag{3}
$$

在 $|u|\le1/2$ 做对称差有一致二阶估计。近 $u=-1$ 处由磁质量上盖，括号内的绝对值至多为 $C_a(1+|1+u|^{-2(\delta_+-\delta_-)})$。远端至多 $C_a(1+|u|)^{2(\delta_+-\delta_-)}$，积分有 $u^{-2}$ 权。均可积且关于 $\delta$ 一致。固定 $u\ne0,-1$ 时收敛关于 $\delta$ 一致，故 (3) 亦然。

## 条带核

令 $y=\log|1+u|$，两支 Jacobian 合并为

$$
       \frac{e^y}{(e^y-1)^2}+\frac{e^y}{(e^y+1)^2}
                              =\frac{\cosh y}{\sinh^2 y}.
$$

原点对称截去 $|u|<\epsilon$ 在正支给 $\log(1-\epsilon)<y<\log(1+\epsilon)$，与对称主值的差趋零，因为不对称长度 $O(\epsilon^2)$，被积式至多一阶奇异。故 (3) 为

$$
     \operatorname{PV}\int_{\mathbb R}
       \big(e^{-\gamma y}Z(s+y)-Z(s)\big)
              \frac{\cosh y}{\pi\sinh^2y}\,dy
                =-e^{\gamma s}L(e^{-\gamma\,\cdot}Z)(s).
$$

这里 $L$ 即修正压力稿中的乘子 $\xi\tanh(\pi\xi/2)$。再由高斯压力稿 (1)，

$$
       \lim_{t\to+\infty}
          \frac{\|f'_{a+it}\|^2-\|\Lambda Jf_{a+it}\|^2}{2t}
                        =2 L_X(a).
$$

相加给 (1)。后一个极限与 $\delta$ 无关。

## 混合实预解的可选读法

若 05 [实预解角矩 (1)](../../20261211-ising-c4-05/energy/resolvent.md) 在两槽分别为 $p_q,p_r$、任意 $q,r>0$ 时也成立，则由其[原点稿 (4)](../../20261211-ising-c4-05/energy/origin.md)逐项相加，有限复线性组合 $F=\sum c_\nu p_{q_\nu}$ 的真面加权梯度极限为 $\|\Lambda JF\|^2$。此处角项需要混合极限，径向、包络及零频与高频尾项用各槽的对角估计和 Cauchy 即可。混合极限可检查该端[全纯延拓稿末段](../../20261211-ising-c4-05/energy/holomorphic.md)允许的不同分子和实位移，再按实预解稿 (4) 去截断。此处仅列所需条件，不将对角取值本身当作混合极限。

固定 $\Re z>0$，有该类 $F_N$ 在 $L^2(\rho)$ 和 $\Lambda J$ 图中趋向 $f_z$。令 $v=(1+m^2)^{-1}$，取多项式在 $C^\infty([0,1])$ 逼近 $e^{-z(1/v-1)}/v$，零端按零光滑延拓。任意有限阶的逼近可由最高阶导数的一致多项式逼近再积分取得。乘回 $v$ 后，$v^k$ 用 $q=1$ 附近 $p_q/v=(1+(q-1)v)^{-1}$ 的参数导数作实正有限差分再乘 $v$。误差形如 $v\,o_{C^\infty}(1)$。在 $m\asymp D\ge1$ 的每个二幂光滑分片，换成 $m/D$ 后误差为 $D^{-2}o_{C^\infty}(1)$，支撑在固定紧段。由 [05 实预解 (3)](../../20261211-ising-c4-05/energy/resolvent.md) 的换元及磁质量图连续性，$\Lambda J$ 代价至多 $o(1)D^{-7/2}g_X(1/D)$，其中 $g_X(\lambda)=\sqrt{K_X(\lambda)}$。这可和，低质量部分由固定光滑窗直接处理。故在上述混合条件下，先取真面 $R\to\infty$，再取 $N\to\infty$ 可以读出 $\|\Lambda Jf_z\|^2$，最后才取 (1) 的 $t\to\infty$。下篇单槽的估计无需此条件。
