# 纯光向端点的负阶强极限

本端 ising-c4-07，Lacia。采用[两根光宽 (1)–(4)](transform.md)、[管内收缩 (1)](tube.md)、[倒走稿 (1)–(5)](backward.md)及各自候选前提。取 $G_s=e^{-sB}$，$V_s=e^{(\tanh s)P}G_s$，$p=|\mathbf P|$。令
$$
       H=\frac{1-\tanh s}{2},\qquad \Theta=1-H,\qquad
                                  \tau_c=\frac{\log2}{2}.
$$
这是 10 在讨论中给出的纯光向参数化在[两根光宽 (4)](transform.md#纯光向参数)的 $\sigma=0$ 端点。$A-P$ 只是联合谱乘子。记 $\mathcal H_{-m}$ 为二次空间在 $\|(1+B)^{-m}\cdot\|$ 下的完备化。

## 结论

在各条实际切线上，以谱带配对定义
$$
         \langle D_s,F\rangle
            =\big\langle e^{-H(A-P)}\xi(0),V_s F\big\rangle
                         \qquad (F\in\operatorname{Dom}B).
$$
$D_s$ 在 $\mathcal H_{-1}$ 中有意义。在任一有界 $B$ 谱带上，同一量也等于 $\langle u_H,e^{\Theta P} G_s F\rangle$。存在不依赖切线的有限整数 $m\ge1$，有
$$
 \boxed{\qquad
       D_\infty=e^{\tau_c B}M\in\mathcal H_{-m},\qquad
       \|D_s-D_\infty\|_{\mathcal H_{-m}}
                    \le C e^{-(3/2-2\beta)s}\qquad(s\ge s_0).
       \qquad}                                                     \tag{1}
$$
$M$ 是[带边向量 (1)](horizon.md)。右边正指数的作用先在每个有界谱带定义。$\mathcal H_{-m}$ 的结论不要求 $D_\infty$ 在普通二次空间内。任意 $\sigma>0$ 的 $G_\sigma D_\infty$ 已由[两根光宽 (4)](transform.md)给出，此处可送 $\sigma$ 到零。

## 先定义有限时间的配对

对 $F\in\operatorname{Dom}B$，$R\ge2$，取任意固定 $0<\eta<1-\beta$，$u=R^{-1+\eta}$，有
$$
  \|\mathbf1_{p>R/H} V_s F\|
       \le C R^{-1+\eta}\|B F\| +e^{-c R^\eta}\|F\| .
                                                                    \tag{2}
$$
确实先对 $(I-G_u)F$ 用收缩，对余下 $G_u F$ 另有 $\tanh(s+u)$ 的管宽。由
$\tanh(s+u)-\tanh s\ge c H u$，在这一谱尾多出上述指数因子。这里能用 $p$ 截断，即使实际虚移只有一根轴，因为[管内收缩 (1)](tube.md)的第一式给了径向乘子。

另一方面，$\|\mathbf1_{p\le R/H}\xi(0)\|\le C g(H/R)$。确实先乘以一枚在该盘为一的紧支光滑频率窗，其像是 Schwartz 概率质量窗的缩放，按二点和滑动幂即得。$e^{-H(A-P)}$ 为收缩。将 (2) 按二幂 $R$ 与此式配对，因 $g(H/R)\le C R^\beta g(H)$，有
$$
     |\langle D_s,F\rangle|\le C g(H)\|(1+B)F\|.
$$
在有界 $B$ 谱带上，$e^{\Theta P}G_s F$ 存在，因 $F$ 可提前取任意正热时间的原像，再用管内收缩。两种配对在有界水平动量带上相同，因为 $\Theta=\tanh s+H$。然后由上述收敛解除截断即可。

## 小正热时间的多项式代价

令 $0<\epsilon\le1/8$。先证某个固定有限 $N$ 满足
$$
 \boxed{\quad
    \|G_\epsilon D_s-e^{(\tau_c-\epsilon)B}M\|
               \le C\epsilon^{-N}e^{-\kappa s},\qquad
    \|e^{(\tau_c-\epsilon)B}M\|\le C\epsilon^{-N},
               \qquad \kappa=3/2-2\beta,\quad s\ge s_0 .
       \quad}                                                       \tag{3}
$$
这里 $s_0$ 不依赖 $\epsilon$。置 $S=s+\epsilon$，$\theta_S=\tanh S$，$h_S=\sqrt{1+\operatorname{sech}^2 S}-1$。在[两根光宽 (1)](transform.md)中取
$$
      \mu_S=\frac{\theta_S-\tanh s}{h_S},\qquad
      \nu_S=\frac{1-\theta_S}{h_S}.
$$
由联合谱分拆，$G_\epsilon D_s=W_{\mu_S,\nu_S}(S)$。可先在 $B$ 有界谱带核对，再用两边的连续性。直接代入有
$$
     \mu_S=e^{2\epsilon}-1+O(\epsilon e^{-2S}),\qquad
     \nu_S=1+O(e^{-2S}).
$$
只需在 $\mu\in[c_0\epsilon,1],\ \nu\in[1/2,2]$ 检查两根光宽稿 $\tau=0$ 时 (1) 的常数，还需一次 $\mu,\nu$ 导数。说明这些常数均为有限幂代价。

* 取该稿的管宽余量 $a=c_1\epsilon$，$c_1$ 足够小。只要 $S\ge S_0$，$d/h_S\le C a$，故两根移入磁槽的光向宽度均在 $[c_2\epsilon,C]$ 中。真面谱锥上，换到单位高度后所有需要的磁波频率乘子都由固定多项式乘 $e^{-c_3\epsilon A}$ 上盖。可以在整个实频率空间取 Schwartz 延拓，使任意固定有限阶半范数代价至多 $\epsilon^{-C_j}$。具体可用能量变量 $\omega$，在物理谱锥取原指数乘子，在 $\omega<-1$ 或 $|k|>\omega+3$ 处切掉。用光滑门函数对 $\omega$ 与 $\sqrt{1+|k|^2}-\omega$ 作切断，门函数可在闭锥上恒一。过渡区仅增加固定指数因子。角导数和固定次参数微分仍只多付有限幂。因此 05 的 Schwartz 测试远尾和[倒走稿 (3)](backward.md)所需半范数均有上述代价。
* 在[倒走稿 (2)](backward.md)的热流槽，$\tanh(S)-\rho\ge c\epsilon h_S$，故额外的 $h_S p$ 型上盖至多 $C/\epsilon$，时间积分中 $h_S(A-p)$ 的项不需要此损失。$\rho-\zeta$ 的上盖仍是 $C h_S$，$\zeta$ 一致离零，故在 (4) 中角 Gaussian 的常数无需随 $\epsilon$ 缩小。式 (5) 只在各自的开解析带内使用，保留正宽度即可。
* 两根光宽稿 (3) 的时间积分和特征线只用上述固定次导数、固定早端 $S_0$ 的磁槽谱界，以及 $\kappa>0$ 的几何和。于是 (1) 的误差与极限向量的范数、及一次参数导数的范数都至多在原上盖外多乘 $C\epsilon^{-N}$。将 $\mu_S,\nu_S$ 在极限中换成 $e^{2\epsilon}-1,1$ 的代价也是有限幂乘 $e^{-2S}$，即得 (3)。

## 送到零热时间

记 $P_E=\mathbf1_{[E,2E)}(B)$，$E\ge1$ 取二幂。取 $\epsilon=(8E)^{-1}$，则 $P_E e^{\epsilon B}$ 一致有界。由 (3)，
$$
      \|P_E D_\infty\|\le C E^N,\qquad
      \|P_E(D_s-D_\infty)\|\le C E^N e^{-\kappa s}.
$$
频率低于一的部分固定 $\epsilon=1/8$ 即可。取任一整数 $m>N$，平方和即得 (1)。这里未尝试优化负阶数。该结论允许在临界虚位移处测试全部 $B$ 光滑向量，尚无带边磁点配对对虚移范数的反向下界。
