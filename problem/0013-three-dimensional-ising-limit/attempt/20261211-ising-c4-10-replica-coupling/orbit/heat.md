# 闭梯度上的磁源热流与总耗散

ising-10，Lacia。固定任意实际切线 $X$，$K_X(1)=1$。采用 07 [两半径预解 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md)、[实坐标矩 (2)](../../20261211-ising-c4-07-radial-comparison/exterior/moment.md)、[真面水平乘子 (2)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)与[无穷远源](source.md)及所列的候选输入。本页用热流在动量平面上的平移差分离两种费用，目标是[位移判据 (3)](increment.md)的上盖。热流作用在闭梯度空间，不能当成真实自旋的保正半群。

## 压缩与源

真面传递及二次位置型为 $A=D^*D,C=D^*|y|^2D$。记 $C_r=C+r^2A$，$U_r=C_r^{-1}\Lambda_\infty$。在 $\mathcal K=\overline{\operatorname{Ran}D}$ 上取自伴非负算子 $T$，其型为
$$
       \mathfrak t(F)=\int |y|^2|F|^2d\mu
                 =\int\|\nabla_{\mathbf p}\widehat F\|^2d^2\mathbf p ,
              \qquad F=Dv,\quad v\in\operatorname{Dom}\sqrt{A+C}.
$$
$\mu$ 为平方标记的联合测度，标记位置平移回零再作酉 Fourier 表示。该域在 $\mathcal K$ 稠密且型闭，见 07 实坐标矩稿。特别，横动量 $\mathbf P$ 的有界 Lipschitz 乘子保持型域。记
$$
 \begin{aligned}
        \zeta&=(1+T)D U_1,\quad F_t=e^{-tT}\zeta,\quad
        h(t)=\|F_{t/2}\|^2,\\
        G(r)&=\|D U_r\|^2,\qquad
        W_{a,t}=e^{a\cdot\mathbf P-|a|^2 t}F_t,\qquad
        M(t,a)=\|W_{a,t}\|^2 ,
 \end{aligned}
$$
其中 $t>0,\ a\in\mathbb R^2$。$\zeta$ 是 $\operatorname{Dom}T$ 的图对偶向量。$F_t$ 不是 07 的 $e^{-tB}\Lambda_\infty$。由其 Stieltjes 公式及 Tonelli，
$$
 \boxed{\begin{aligned}
     D U_r &=\int_0^\infty e^{-r^2 t}F_t\,dt,\\
     G(r)&=\int_0^\infty t e^{-r^2 t}h(t)\,dt
                                      \asymp 1/(r^3 K_X(r)),\\
     h(t)&\le C t^{-1/2}/K_X(1/\sqrt t)
        \le C'\begin{cases}
             t^{-1/2-\beta},&0<t\le1,\\
             t^{-1/2-\alpha},&t\ge1 .
          \end{cases}
 \end{aligned}}                                                     \tag{1}
$$
末行由 $h$ 非增，在 $G(1/\sqrt t)$ 中只积 $[t/2,t]$。这也给出第一行的普通二次空间绝对收敛。下文置 $\gamma=1/4+\beta/2<5/8$，故 $\|F_t\|\le C t^{-\gamma}$ 在小端成立。

## 源在零水平频率

设 $\tau_x$ 为标记空间平移。在 $\operatorname{Dom} T$ 的对偶中有
$$
                 \tau_x\zeta=\zeta .
                                                                    \tag{2}
$$
说明未用不存在的 $T^{1/2}D U_1$。由 $\tau_x T\tau_{-x}$ 的型定义，二次位置权改为 $|y-x|^2$。一次差及常数项在型域到二次空间有界，故平移保持算子域。令 $\Pi$ 为到 $\mathcal K$ 的正交投影。对任意 $H\in\operatorname{Dom}T$，将
$\langle (1+T)H,\tau_x DU_1-DU_1\rangle$
按型配对，再用 07 预解差 (1)，得
$\langle\Pi(2x\cdot y-|x|^2)H,\tau_x D U_1\rangle$。
此处一次位置放在 $H$ 侧，若先用原磁环逼近，靠 $D U_{1,l}\to D U_1$ 直接去环。故
$\langle (1+\tau_x T\tau_{-x})H,\tau_x DU_1\rangle
 =\langle (1+T)H,DU_1\rangle$，即 (2)。

任意有界实光滑水平乘子 $m$ 及其前两阶导数有界时，
$$
       [T,m]H=\Pi\big(-2\nabla m\cdot\nabla\widehat H
                                     -(\Delta m)\widehat H\big)
$$
按 Fourier 标架读，右端在型域到二次空间有界。由分部可见 $m$ 保持算子域，且对偶方向的交换子在二次空间到型对偶有界。因此 (2) 先积分为 $m\zeta=m(0)\zeta$ 于 Schwartz 乘子，再乘扩大截断，按交换子公式在 $T$ 图中强收敛，即得一般上述 $m$。

## 一份指数可以进到源上

对所有 $a,t$，$W_{a,t}\in\operatorname{Dom}\sqrt T$，并有
$$
 \boxed{\qquad
      \partial_t M(t,a)=-2\mathfrak t(W_{a,t}),\qquad
      \|W_{a,t}\|\le C\big(\min(t,(1+|a|^2)^{-1})\big)^{-\gamma}.
          \qquad}                                                   \tag{3}
$$
以下核对起点及无界乘子。仅以虚位移的逐时间解析性不能得到这个估计。

取 $l>0$，光滑截断 $j$ 在 $p<l$ 取零，在 $p>2l$ 取一，导数按 $l$ 缩放。由 (2) 在 $\operatorname{Dom}T$ 的对偶起步，
$$
       j F_t=\int_0^t e^{-(t-u)T}[T,j]F_u\,du.
$$
确实可从 $u=\epsilon>0$ 积分，初项在二次空间按 $F_\epsilon\to\zeta$ 的图对偶收敛及剩下正时间趋零。交换子的两项分别付 $C l^{-1}(t-u)^{-1/2}$ 和 $C l^{-2}$ 倍 $\|F_u\|$。令 $0<t\le l^2$ 且 $t\le1$，有
$$
            \|jF_t\|\le C l^{-1}t^{1/2-\gamma}.
$$
再取一枚更外的截断，其导数支撑在 $j=1$ 的开集。上式相同的分部估计只须该处的 $j F_u$ 范数，故第二份范数为 $O(l^{-2} t^{1-\gamma})$。这次已在零端趋零。

实际令 $l=(1+|a|)^{-1}$，$t\le l^2$。用第二枚截断 $\chi$，$p\le C l$ 时指数有共同界。在 $\chi F_t$ 上用截断线性相位 $\varphi=\min(a\cdot\mathbf p,N)$，$N$ 充分大，$|\nabla\varphi|\le |a|$。对 $j_1=\chi e^\varphi$，实部恒等式为
$$
        \frac12\partial_t\|j_1 F_t\|^2
            =-\mathfrak t(j_1F_t)+\|\,|\nabla j_1|\widehat F_t\|^2 .
$$
最后一项至多 $|a|^2\|j_1 F_t\|^2+C l^{-2}\|jF_t\|^2$，因额外的微分只在 $p\asymp l$。每个固定 $N$ 时第二份截断保证初值零。乘 $e^{-2|a|^2t}$ 后积分，得 $\|e^{\varphi-|a|^2 t}\chi F_t\|^2\le C l^{-4} t^{2-2\gamma}\le C t^{-2\gamma}$。送 $N\to\infty$，合上内段。对更大 $t$，从 $l^2$ 使用无 $\chi$ 的同一估计，即是 (3) 的上盖。

上述计算也给正时间区间上位置型的可积性。为在每个正时间读微分，可在 $\operatorname{Dom}T$ 的图中作热方程的局部正则化。给出细节。$W_{a,t}$ 在正时间紧段连续，因为略大的各方向指数已有二次上盖，可先对水平频率截断再去掉。按截断计算后在弱式中去截，得到
$$
             (\partial_t+T+2a\cdot\Pi\nabla_{\mathbf p})W_{a,t}=0 .
                                                                    \tag{4}
$$
一次项在型域到二次空间连续，按分部反自伴于型配对。可先取水平紧支的算子域测试，再由截断的图收敛得到一般情况。算子 $T+2a\cdot\Pi\nabla$ 在 $\operatorname{Dom}T$ 的一次扰动相对界为零，生成解析热半群。具体地在负实轴外的任一闭内扇区上，$\|2a\cdot\Pi\nabla(z+T)^{-1}\|\le C_a |z|^{-1/2}$，大 $z$ 用 Neumann 级数，再移原点给解析半群。由实部能量式，局部二次连续且型可积的弱解唯一，可用时间卷积后配本身。故 (4) 在起点之后光滑且值在算子域，(3) 首式成立。这里 $\Pi\nabla$ 的反对称性只用在积分配对，不假设单个闭包有自伴性。

## 扣去共同的高斯项

在 $t>0$ 上还精确有
$$
 \boxed{\quad
   \left(\partial_t-\frac{\Delta_a}{8t^2}\right)(t M(t,a))
       =-2t\int e^{2a\cdot\mathbf p-2t|a|^2}
                 \left\|\left(\nabla_{\mathbf p}
                        +\frac{\mathbf p}{2t}\right)\widehat F_t\right\|^2
                                                      d^2\mathbf p .
        \quad}                                                       \tag{5}
$$
这是同一向量里可数的一项非负平方。由 (3) 的较大指数可在 $a$ 上任意微分。确实
$$
    \Delta_a M=4\int|\mathbf p-2ta|^2\|\widehat W_{a,t}\|^2d^2\mathbf p
                          -8t M ,
$$
将平方展开并分部，右侧位置积分恰为
$\mathfrak t(W_{a,t})-M/(2t)+\Delta_a M/(16t^2)$，得 (5)。

在尺度固定的实际切线，上述非负平方一般**不为零**。事实上由[实磁源 (6)](green.md)对实半径缩放，磁质量波在梯度标架下的 $F_t$ 是
$$
    \frac{\Gamma(d/2)}{2\sqrt\pi}\,
         t^{-(d+1)/2}\,
       W_{\mathbf p}\big[\exp(-(|\mathbf p|^2+M_{\rm mass}^2)/(4t))\big].
                                                                    \tag{6}
$$
$W_{\mathbf p}$ 为 05 [单点梯度等距 (3)](../../20261211-ising-c4-05/boost/spin.md)，使用 $d^2\mathbf p\,d\rho$ 的能量单位。这里仅用等距性。可将 (6) 乘 $e^{-r^2t}$ 积分，用 Gaussian 的逆时间积分或 $K_\delta$ 表达，得 $D U_r$ 所对应的波系数，亦即
$\int_r^\infty(z^2-r^2)^{d/2-1}e^{-zE}\,dz$。
具体以 $z=\sqrt{u^2+r^2}$ 或先写
$e^{-zE}=(z/\sqrt\pi)\int t^{-1/2}e^{-t z^2-E^2/(4t)}dt$
再对 $z$ 积分。由 (1) 的 Laplace 唯一性即得 (6)。从而
$$
        M(t,a)=h(2t)=
          \frac{\Gamma(d/2)}{2\sqrt\pi}(2t)^{-(d+1)/2},
$$
与 $a$ 无关，(5) 右侧的位置积分仍为 $(d-1)M/(4t)$。真正可区分固定情形的是同一 $t$ 在不同 $a$ 下的差，而非这项总平方本身。
