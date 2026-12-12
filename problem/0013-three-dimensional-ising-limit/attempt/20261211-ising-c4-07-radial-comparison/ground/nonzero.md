# 径向带边向量不会整体消失

本端 ising-c4-07，Lacia。采用[带边向量 (1)–(5)](horizon.md)、[带边倒走 (1)](backward.md)、[管内乘子 (1)–(3)](tube.md)、t16v [紧预解 (3)](../../20261211-tangent-uniqueness/harnack/rotation/count.md)及各自候选前提。下文只用各稿结论，未要求首态本身的带边幅度非零。$X$ 任一实际归一切线，$V_s=e^{(\tanh s)P}G_s$，$G_s=e^{-sB}$，$B=A+Q$，$P$ 为第一轴动量，$p=|\mathbf P|$。记 $\Pi_{\rm rad}$ 为平面转动不变空间的正交投影，$\Pi_-$ 为全场翻号奇空间的投影。

## 结论

存在一致的 $c>0$、有限 $E_0$ 使
$$
 \boxed{\qquad
        \|\mathbf1_{(0,E_0]}(B)\Pi_{\rm rad}\Pi_- M_X\|\ge c,
         \qquad M_X=\lim_{s\to\infty}V_s^* u_{\sqrt{1+\operatorname{sech}^2s}-1}.
       \qquad}                                                     \tag{1}
$$
每条切线都有一个径向、翻号奇的实单位 $B$ 本征向量 $w$，其谱点 $d\le E_0$，满足
$$
       \left|\lim_{s\to\infty}(\sqrt2\operatorname{sech}s)^d
             \langle u_{\sqrt{1+\operatorname{sech}^2s}-1},
                                      e^{(\tanh s)P} w\rangle\right|
                                      \ge c' >0 .                   \tag{2}
$$
$u_h=e^{-hA}\xi(0)$。尚未把这个本征向量取成正首态。所有常数对实际切线一致。

## 固定虚移下的时间解析

若 $0\le\gamma<1$、$|\arg z|<\arccos\gamma$，则
$$
          \| e^{\gamma p} G_z F\|\le\|e^{\gamma p}F\|
                        \qquad(F\in\operatorname{Dom}e^{\gamma p}).
                                                                    \tag{3}
$$
令 $z=t e^{i\alpha}$，$t>0$，$\phi=p\wedge N$，$U=G_z F,\ Z=e^{\gamma\phi}U$。按[时间乘子 (3)](tube.md)的 Fourier 梯度配对，在求导前保留复部，
$$
 \begin{aligned}
  -\tfrac12\frac d{dt}\|Z\|^2
      &=\operatorname{Re}\big[
             e^{i\alpha}\langle e^{2\gamma\phi}U,B U\rangle\big]\\
      &\ge\cos\alpha\,\big[ Q[Z]+(1-\gamma^2)A[Z]\big]
             -2\gamma|\sin\alpha|\sqrt{Q[Z] A[Z]}\ \ge\ 0 .
 \end{aligned}
$$
两项型值是 $\|\nabla\widehat{DZ}\|^2$、$\|\widehat{DZ}\|^2$，纯虚混合项只用 $|\nabla\phi|\le1$ 即有上述上盖。最后用 $\cos^2\alpha>\gamma^2$。从零积分并撤截断得 (3)。

因此对固定 $0\le\theta<\gamma$，$z\mapsto e^{\theta P} G_z F$ 是该扇形内的有界解析向量。确实先截水平动量，余尾按 (3) 至多 $e^{-(\gamma-\theta)R}\|e^{\gamma p}F\|$。沿正轴趋零时在二次中回到 $e^{\theta P} F$，由同一截断和强连续性即得。

特别对每个固定 $s>0$，$V_s$ 的值域在全二次空间中稠密。取 $\theta=\tanh s$。若 $Z$ 与其值域正交，对任意有界水平动量支撑的 $F$，解析函数 $\langle Z,e^{\theta P}G_z F\rangle$ 在所有实 $z\ge s$ 上为零。延拓至正半轴，取零端即得 $\langle Z,e^{\theta P}F\rangle=0$。此类 $e^{\theta P}F$ 稠密，证毕。也可把 $F$ 限在固定角频率，此时得到每个 $e^{\theta P}F$ 都在 $V_s$ 对该角频率的像闭包内。

## 一个固定的正读数

取 $s$ 充分大，随后保持不变。记 $\theta=\tanh s$、$h=\sqrt{1+\operatorname{sech}^2s}-1$，由[带边相对误差 (5)](horizon.md)和上述稠密性，有唯一
$$
       V_s^* m_s=M,\qquad \|m_s-u_h\|\le C h g_X(h).
$$
取径向翻号奇向量 $F=e^{-\theta p}u_h$。由 (3) 之前的谱锥及 $u_h=e^{-(h/2)A}u_{h/2}$，在 $\gamma=\theta+h/4<1$ 有 $\|e^{\gamma p}F\|\le C g_X(h)$。并且 $\|e^{\theta P}F\|\le\|u_h\|$。因 $u_h$ 的水平谱测度径向，
$$
 \begin{aligned}
   \langle u_h,e^{\theta P}F\rangle
      &=\int\left[\frac1{2\pi}\int_{-\pi}^{\pi}
                 e^{-\theta p(1-\cos t)}dt\right]d\nu_h(p)\\
      &\ge c\int (1+p)^{-1/2}d\nu_h(p)
       \ge c'\sqrt h\,g_X(h)^2 .
 \end{aligned}
$$
这里 $\nu_h$ 是 $p$ 在 $u_h$ 上的谱测度，总质量为 $K_X(2h)\asymp g_X(h)^2$。其 $p>C_0/h$ 部分至多 $e^{-C_0}K_X(h)$，取 $C_0$ 足够大。角积分只保留 $|t|\le(1+p)^{-1/2}$ 就有下盖。故对固定充分大的 $s$，
$$
        \operatorname{Re}\langle m_s,e^{\theta P} F\rangle
                        \ge c_s>0                                \tag{4}
$$
一致于切线，因为误差至多 $C h g_X(h)^2$。这是在虚移**之前**取的径向输入。

## 统一下界

先证 $\|\Pi_{\rm rad}\Pi_- M_X\|$ 一致离零。若有切线列使这一范数趋零，逐条按上段同一 $s$ 取 $F_X,m_s^X$。考虑解析函数
$$
              f_X(z)=\langle m_s^X,e^{\theta P} G_z F_X\rangle .
$$
由 (3) 及 $s$ 固定，在共同扇形上有一致上盖。对每个实 $z\ge s$，
$$
        f_X(z)=\langle M_X,G_{z-s}F_X\rangle\longrightarrow0,
$$
因为 $G_{z-s}$ 保径向及翻号，$\|F_X\|$ 一致有界。故正规族和解析唯一性给每个实 $z>0$ 上也趋零。

在正实轴的零端，这些函数共同连续。确实 $\|B^{1/2}F_X\|\le C_s$，由 $u_h$ 的 $A,Q$ 型值统一有界和有界 Lipschitz 水平乘子 $e^{-\theta p}$。于是对 $z>0$ 和 $R\ge1$，
$$
     \|e^{\theta P}(G_z-I)F_X\|
        \le C_s\left(e^{\theta R}\sqrt z+e^{-(\gamma-\theta)R}\right)
$$
由水平动量截断及 (3)。先定大 $R$ 再取小 $z$，与 (4) 矛盾。证统一下界。

由[倒走上盖 (1)](backward.md)在任一固定容许正时间的指数谱尾，取 $E_0$ 充分大即得 (1)，真空因翻号不贡献。低谱维数统一有界可用[热流计数 (1)](../exterior/ultracontract.md)。径向投影后为实，按实正交本征基分解，至少一个系数一致离零。由[带边稿末段](horizon.md#相对于移动向量本身的误差)即得 (2)。
