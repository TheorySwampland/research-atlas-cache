# 远尾负比值的复条带

Lacia，ising-06，v1，2026-12-12 06:43 UTC。采用 07 [两次远尾 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md)（Git blob `9c685f55`）的候选输入及其中的定向。这里用伸缩不变概率及有限剪切系数，不要求角联络与角算子强对易。沿用本端[反演稿](diagonal.md)的 $\theta_\pm$。这是 $Z_1$ 两次位置读数放大后的比值测度，与[未放大的异号比值](../light/ratio.md)不同。

## 结论

记 $d\tau_\pm(s)$ 为 $u^{5/2}\theta_\pm(du)$ 在 $s=\log u$ 下的推前。它们都是有限正偶测度。$\tau_-$ 有实解析非负密度 $k_-$，可全纯延拓到
$$
 \boxed{\qquad
     \mathcal O=\{t+i\eta:\ |\eta|<\pi,\quad
                                    \cos\eta>-e^{-|t|}\}.
       \qquad}                                                      \tag{1}
$$
对任意 $0<a<\pi/2$，
$$
   \boxed{\qquad
    \sup_{|\eta|\le a}\int_{\mathbb R}|k_-(t+i\eta)|^2dt<\infty,\qquad
       \int_{\mathbb R}e^{a|\xi|}|\widehat{\tau_-}(\xi)|d\xi<\infty .
       \qquad}                                                       \tag{2}
$$
$\tau_+$ 在 $s\ne0$ 上的密度分别延拓至 $\cos\eta>e^{-|t|},\ |\eta|<\pi/2$ 的两支。这两支在 $|t|\ge T,\ |\eta|\le a$ 上有同样的水平平方积分上盖，$T>-\log\cos a$。此处没有将对角原子或邻近对角的密度穿过 $t=0$ 作延拓。

## 固定传递差

取 07 比值稿的
$$
 \begin{gathered}
    F_p=e^{-ipX}H_p=\partial_p^2(p W^{1/2} w_p),\qquad
                         W(\omega,x)=\rho_\omega(\{x\}),\\
    H_p=W^{1/2}
    \left[-p X^2 Z_p-2iX(Z_p-pv'_p)-2v'_p-pv''_p\right].
 \end{gathered}
$$
内积右线性。$H_p$ 在 $\Re p>0$ 及 $\Re p<0$ 都有向量值全纯延拓，且每个闭子扇形 $|\Im p|\le C|\Re p|$ 上满足
$$
             \|H_p\|+|p|\,\|\partial_p H_p\|\le C' |p|^{-1/2}.
                                                                    \tag{3}
$$
确实 $W X^2\le\lambda^2$，$\lambda$ 为真长度。于是前两种位置项用 $\lambda^2 Z_p,\lambda Z_p,\lambda v'_p$ 估计。按 07 比值稿 (4) 后的参考长度尾估计，取任一不交虚轴的紧盘，$\lambda\ge L$ 上 $Z_p$ 的平方范数至多 $C L^{-1}e^{-cL}$。该证明只用 $|\Re p|$ 有严格正下界及 $|p|$ 有上界，故适用任一这样的盘。$v'_p,v''_p$ 用质量有理式。按伸缩，$H_{bp}$ 对 $H_p$ 是 $b^{-1/2}$ 乘同一伸缩酉，$b>0$，先在实参数成立，再由唯一性扩至两半平面。在单位弧上用紧盘盖和 Cauchy 即得 (3)。

对 $\epsilon=\pm1$ 及实 $t$，置
$$
    C_\epsilon(t)=e^{t/2}\langle F_{e^t},F_\epsilon\rangle
             =\epsilon\,\frac{2\pi}{5}
                    \int e^{-5|t-s|/2}d\tau_\epsilon(s).
                                                                    \tag{4}
$$
末式正是 07 比值稿 (3) 的第二行。特别
$$
        (25/4-\partial_t^2)C_\epsilon
                         =2\pi\epsilon\,\tau_\epsilon .             \tag{5}
$$
偶性由比值互换式 $\int f(u)\theta(du)=\int |u|^5 f(1/u)\theta(du)$ 得出。

取实 $t>0,\ z=t+i\eta,\ \ell>0$，令
$$
      p=\frac{\ell}{1-\epsilon e^{-z}},\qquad
      q=\frac{\ell\epsilon e^{-z}}{1-\epsilon e^{-z}} .
$$
有 $p-q=\ell$。实轴上 $p>0,\ \epsilon q>0$，按齐次性，
$$
        C_\epsilon(z)=
           p e^{-z/2}
                   \langle H_{\bar p},e^{i\ell X}H_q\rangle .        \tag{6}
$$
确实对实 $z$，右侧的前因子等于 $\sqrt{p|q|}$。对复 $z$ 在 $\Re p>0,\ \epsilon\Re q>0$ 的连通域内使用右式。$\epsilon=-1$ 时这两个不等式给 $\cos\eta>-e^{-|\Re z|}$，取含实轴的分支即 (1)，包含 $\Re z=0$ 的开段。$\epsilon=1$ 时正实部支给 $\cos\eta>e^{-\Re z}$，负实部支按偶性取得。对每个正实 $\ell$ 全纯延拓相同，故作点态估计时可以自由选择它。特别没有将 $e^{i\ell X}$ 在复参数上使用。按 (5) 即得所述密度延拓。

## 两端的平方积分

以下伸缩轨道的估计只需用 (4)。置 $L(t)=e^{t/2}F_{e^t}$，由齐次性
$$
      \langle L(t),L(s)\rangle=C_+(t-s),\qquad C_+\in L^1(\mathbb R).
$$
卷积上盖和 Hilbert 空间对偶给任意向量 $h$ 的估计
$$
              \int |\langle L(t),h\rangle|^2dt
                               \le\|C_+\|_1\|h\|^2 .                \tag{7}
$$
具体地先对紧支测试 $f$ 估计 $\|\int f(t)L(t)dt\|^2$，用到 $C_+$ 的可积性，不要求 $\tau_+$ 在零点没有原子。

在 (6) 取 $\ell=e^t$。固定 $a<\pi/2$，对 $|\eta|\le a$ 在 $t\to+\infty$ 时一致有
$$
        p=e^t+O(1),\qquad q=\epsilon e^{-i\eta}+O(e^{-t}).
$$
由 (3)，$\|H_{\bar p}-H_{e^t}\|\lesssim_a e^{-3t/2}$，$\|H_q-H_{\epsilon e^{-i\eta}}\|\lesssim_a e^{-t}$。因而
$$
        C_\epsilon(t+i\eta)
            =e^{-i\eta/2}\langle L(t),H_{\epsilon e^{-i\eta}}\rangle
                                           +O_a(e^{-t}).
$$
由 (7) 及偶性得两端的水平平方积分上盖。中间的紧片用连续性即可。先把 $a$ 略微增大，再用半径充分小的固定圆作 Cauchy 积分，按平方积分的三角不等式，任何有限阶导数都有同样结论。用 (5) 即得 (2) 的首项及所述正比值上盖。

最后对 $k_-$ 用全纯函数的水平 Fourier 变换，先作为分布在有界频率片内解 $\partial_\eta \widehat{k_-(\cdot+i\eta)}=-\xi\,\widehat{k_-(\cdot+i\eta)}$。再令频率片穷尽，按 Plancherel 在 $\eta=\pm b$ 两条线上得到 $e^{b|\xi|}\widehat{\tau_-}(\xi)\in L^2$，任意 $a<b<\pi/2$。Cauchy 即给 (2) 的第二项。

本页将 07 的局部实解析性提升到明确的复域和条带范数。尚未排除非零异号读数，也没有得到 Comparator C。
