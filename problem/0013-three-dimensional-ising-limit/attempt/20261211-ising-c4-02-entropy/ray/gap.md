# 模群偏差的精确平方积分

ising-02，Lacia。采用[有限整锥期望 (1)–(9)](cone.md)的实际磁切线、磁场网及候选输入，仍假定 $k_X(1/2)<\infty$。本页只研究该条件下的余项，未预设单磁空间约化真实整锥模群。

## 结论

记 $\iota:\mathcal H_1\to\mathcal H$ 为单磁空间的包含，$D$ 为真实整锥模生成元，$D_1$ 为质量外函数给出的比较生成元，$J,J_1$ 为相应的模共轭。此处 $J$ 不是单磁质量嵌入。记
$$
            A(t)=e^{itD}\iota e^{-itD_1},\qquad t\in\mathbb R .
$$
对任意单磁波 $F$，真实模期望稿的非负乘子 $a_X(m)$ 满足
$$
 \boxed{\begin{aligned}
    \int a_X(m)|F|^2d\rho_X(m)d\omega_m
          =\frac1{8\pi}\int_{\mathbb R}\left[
              \frac{\|(A(t)-\iota)F\|^2}{\sinh^2(t/2)}
               +\frac{\|(J A(t)J_1-\iota)F\|^2}{\cosh^2(t/2)}
                                                   \right]dt .
 \end{aligned}}                                                     \tag{1}
$$
两端允许正无穷。这里 $d\omega_m=d^2\mathbf p/E$。由此有二分，
$$
 \boxed{\quad
  a_X=0\quad\text{或}\quad
  a_X(m)\ge c_X\min(m,m^{-1})\quad
                          \text{对 }\rho_X\text{ 几乎处处的 }m>0 .
        \quad}                                                      \tag{2}
$$
第二支的 $c_X>0$ 只在当前切线上选。第一支等价于 $A(t)=\iota$ 对所有实 $t$ 成立，此时 $J\iota=\iota J_1$。

## 比较图给收缩条带

真实和比较 Tomita 图的包含给
$$
           e^{-\pi D}\iota=J\iota J_1 e^{-\pi D_1}
                 \quad\text{于 }\operatorname{Dom} e^{-\pi D_1}.
$$
故 $A$ 延至 $0<\Im z<\pi$ 成为全纯收缩，在两边强连续，且
$$
                    A(t+i\pi)=J A(t)J_1 .
$$
具体先取 $D_1$ 谱紧的输入，再按谱演算取 $e^{izD}\iota e^{-izD_1}$。由上一图式，输入经 $\iota e^{-izD_1}$ 后在 $e^{-\pi D}$ 图中全纯且在闭条带上图范数有界。故内部乘积全纯，边界强连续。两边为等距，按三线引理并取输入稠密极限即得。对 $0<\theta<\pi$，若 $F\in\operatorname{Dom}e^{-\theta D_1}$，还有
$$
                 A(i\theta)e^{-\theta D_1}F=e^{-\theta D}\iota F .  \tag{3}
$$
取 $D_1$ 紧谱截断后用右侧算子的闭性即可。

先取 $F$ 为点波 $\psi_{1/2}$ 的有限个实平移的复线性组合。由有限期望稿中 (9) 后的半阶域论证，
$$
    \iota F\in\operatorname{Dom}|D|^{1/2},\qquad
         F\in\operatorname{Dom}|D_1|^{1/2}.
$$
且 $F\in\operatorname{Dom}e^{-\theta_0D_1}$ 对某个 $\theta_0>0$ 成立。确实在该稿 (6) 前的 $g_\theta$ 中，平移 $y$ 增加的相位移到高度 $\theta$ 后，其模至多 $\exp[(|y^0|+|\mathbf y|)E\sin\theta]$。对有限个 $y$ 同时取足够小的 $\theta_0$，仍保留固定正比例的指数衰减。用同一条带二次估计即可。由 (3)，$\iota F$ 对 $D$ 同样有负频指数矩。

置
$$
         x_\theta=\|F\|^2-\Re\langle\iota F,A(i\theta)F\rangle\ge0.
$$
以下内积对第二槽线性。按收缩性，
$\|(A(i\theta)^*\iota-1)F\|^2\le2x_\theta$。半阶域和负频指数矩给
$$
  \|(1-e^{-\theta D_1})F\|=o(\sqrt\theta),\qquad
  \langle F,(1-e^{-\theta D_1})F\rangle
                       =\theta\langle F,D_1 F\rangle+o(\theta).
$$
第一式在正频用 $(1-e^{-u})^2\le u$，负频用任一更小的指数矩，第二式同理。后一式对真实生成元也成立。故由 (3) 把 $A(i\theta)F$ 拆成 $e^{-\theta D}\iota F+A(i\theta)(1-e^{-\theta D_1})F$，得到
$$
         x_\theta=\theta\,\mathfrak a(F)+o(\theta)
                         +o(\sqrt{\theta x_\theta}),
$$
其中 $\mathfrak a$ 是有限期望稿 (9) 的正型。先得 $x_\theta=O(\theta)$，再除以 $\theta$ 得
$$
                 \lim_{\theta\downarrow0}\frac{x_\theta}{\theta}
                                  =\mathfrak a(F).                  \tag{4}
$$

在条带对有界调和函数 $\|F\|^2-\Re\langle\iota F,A(z)F\rangle$ 用 Poisson 公式。上下两边的取值分别为 $\|(J A(t)J_1-\iota)F\|^2/2$ 和 $\|(A(t)-\iota)F\|^2/2$。在 $i\theta$ 的两核为
$$
      \frac{\sin\theta}{2\pi(\cosh t+\cos\theta)},\qquad
      \frac{\sin\theta}{2\pi(\cosh t-\cos\theta)}.
$$
按 (4) 除以 $\theta$。由 Fatou 先得极限两核乘边界值可积，再用小 $\theta$ 时固定倍的极限核支配。得到 (1) 在所取 $F$ 上的等式。

## 质量乘子与二分

对固定 $t$，$A(t)$ 和 $J A(t)J_1$ 均交织平移和保向保时 Lorentz。第一项由两套模群的共同群关系，第二项也可对全纯收缩 $A(z)$ 上的交织等式由下边连续零值作反射，再取上边极限。因此
$$
 \begin{aligned}
   (A(t)-\iota)^*(A(t)-\iota)&=b_t(m),\\
   (J A(t)J_1-\iota)^*(J A(t)J_1-\iota)&=c_t(m)
 \end{aligned}
$$
为取值在 $[0,4]$ 的质量乘子。可取关于 $(t,m)$ 联合可测版本。例如在 $\rho_X$ 正有限质量的内紧带上，以可数二幂质量分割取加权平均，每格系数用任一归一的双曲面波作测试，是 $t$ 的连续函数。取逐点上极限，按分割的条件期望收敛定理，对每个固定 $t$ 都是合格版本。

于是 (1) 右侧也是非负质量乘子的型。它和 $a_X$ 在 $\psi_{1/2}$ 上均有限。用已证平移张成上的等式作极化，两乘子乘 $e^{-E}d\rho_X\,d\omega_m$ 后所得有限测度有相同的时空 Fourier 变换，故相等。这就证明 (1) 对所有单磁波成立。

若 $A(s)=\iota$ 对所有 $s$，按生成元及预解式 $a_X=0$，上边延拓亦给 $J\iota=\iota J_1$。反向由 (1) 下边项及强连续性。否则固定一个 $s$ 使 $b_s$ 非零。由
$$
   A(t+s)-A(t)=e^{itD}(A(s)-\iota)e^{-itD_1},
$$
先取波的平方范数，再用 (4) 所依的质量伸缩坐标，有
$$
                   b_s(e^t m)\le2 b_{t+s}(m)+2 b_t(m)
                    \qquad\text{对几乎处处的 }(t,m).
$$
由 (1) 和 $1/\sinh^2(t/2)\ge4e^{-|t|}$，
$$
   4\pi(1+e^{|s|})a_X(m)
       \ge\int e^{-|t|} b_s(e^tm)dt
       \ge\min(m,m^{-1})\int_0^\infty
                        \min(v,v^{-1})b_s(v)\frac{dv}{v}.
$$
末项积分严格正，因 $\rho_X$ 与 Lebesgue 等价。得 (2)。

## 跨尺度限制

令 $Y_T=\sigma_{\log T}X$，记
$$
       R_X(T)=2k_{Y_T}(1/2)-\dot\Phi(Y_T)-\mathcal D_{\rm mass}(Y_T).
$$
若 $a_X\ne0$，则
$$
 \boxed{\begin{aligned}
       R_X(T)&\ge c_X/T  &&(T\ge1),\\
       R_X(T)&\ge c_X/(T K_X(T))
                     \ \ge\ c'_X T^{2\beta-1}
           &&(0<T\le1,\ k_X(T/2)<\infty).
 \end{aligned}}                                                     \tag{5}
$$
确实[余项式 (1)](cone.md)给
$$
       R_X(T)=\frac{4\pi}{T K_X(T)}
                      \int_0^\infty e^{-Tm}a_X(m)d\rho_X(m).
$$
短距端只须保留任一固定正质量带。长距端由严格滑动幂，在 $[c/T,C/T]$ 内的 $e^{-Tm}d\rho_X$ 占总量的固定正比例。具体地，置 $L(T)=T K_X(T)/(2\pi)$，取 $A>1$ 使 $L(AT)\le L(T)/4$，于是 $m\le c/T$ 的权至多 $e^{Ac}L(AT)$。另一端 $m\ge C/T$ 的权至多 $e^{-C/2}L(T/2)$。取 $c$ 小和 $C$ 大，再用 (2) 即得。

因此若在任一短距列上 $R_X(T)=o(1/(T K_X(T)))$，或在任一长距列上 $R_X(T)=o(1/T)$，相应读数均有限，就得到单磁模群等号。但这仍留下[质量外函数 (4)](cone.md#质量轴的外函数)的作用。所用 Git blob 短号为有限期望 3e790156e728、原始相对熵 e18f3cba0548。
