# 用真空波的横频平移消去法向临界系数

本端 Lacia。采用[法向临界稿 (1)–(6)](../normal/local.md)、02 [两枚有界代表 (7)–(13)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)、[有限轨道窗的质量嵌入 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md)、[真空应力的三个标签](../parabola.md#三类独立的质量波)、07 [反向零旋转的表示 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计)和这些稿件的上游候选。只用时间样真空应力波的自旋有限性，不对一般局域向量的自旋取有界假设。

## 结论

在法向临界稿所列的有限轨道窗上，$x$ 取其局域推进 Gaussian 测试及其有限复张成。对所有 $f\in C_c^\infty(\mathbb R)$ 及全轴 Schwartz 函数 $\phi$ 满足 $\phi(0)=0$，有
$$
      \boxed{\qquad
          \delta^{-3/4}\|\phi(\delta a)H_f x\|\longrightarrow0 .
            \qquad}                                                \tag{1}
$$
因此[反向零旋转稿 (1)](../normal/axis.md#结论)中的临界测度全为零。此处未给 $aH_f x$ 的完整 Hilbert 图，也未由 (1) 直接推出零压力。

## 两次法向分部

先取 $\lambda=\rho''$，其中 $\rho$ 为紧支 Gevrey 窗，阶数严格在一与二之间。允许复值。$\phi=\widehat\lambda$，变换取正相位。取 $L=1/\delta$，$\zeta(v/L)$ 在 $|v|\le L$ 取一、$|v|\ge2L$ 取零。以 $A_\delta$ 表[局部流 (5)](../normal/local.md#小尺度的局部流)，$\rho_\delta(u)=\delta^{-1}\rho(u/\delta)$。用守恒
$$
       \partial_u^2T_{vv}=\partial_y^2T_{yy}
                    -\partial_v\partial_y T_{yu}
                    -\partial_v\partial_u T_{uv} .
$$
于是 $\delta^{-3/4} A_\delta(f,\lambda)$ 正好等于
$$
  \delta^{5/4}\int\left(
        \rho_\delta\zeta(v/L) f'' T_{yy}
        -\rho_\delta L^{-1}\zeta'(v/L) f' T_{yu}
        -\rho_\delta' L^{-1}\zeta'(v/L) f T_{uv}\right)du\,dv\,dy .
                                                                    \tag{2}
$$
以下允许 $f=f_\delta$ 有共同紧支，$\|f\|_2,\|f'\|_2,\|f''\|_2,\|f\|_\infty$ 一致有界，各固定阶导数至多按 $\delta^{-1}$ 的固定幂增长。

先令 $x=A\Omega$ 在右楔，$A$ 是给定的推进磨光算子。令 $D'$ 为其反楔有界代表。选固定的光滑纵向阶跃 $\theta$，在 $v<-1$ 为零、$v>1$ 为一。对横窗 $g$ 置
$$
 j_\delta(g)=\delta^{5/4}\int \rho_\delta(u)\theta(v/\delta)
                   \zeta(v/L)g(y)T_{yy}(u,v,y)\Omega\,du\,dv\,dy .
$$
则对任意固定 $D<\infty$，$\Pi_D=\mathbf1_{\{b\le D\}}$，
$$
 \boxed{\quad
    \Pi_D\,\delta^{-3/4}\widehat\lambda(\delta a)H_f x
               =\Pi_D(D'-A)j_\delta(f'')+O_D(\delta^{1/4}) .
   \quad}                                                         \tag{3}
$$
反楔输入时 $D'-A$ 换为相反次序的有界代表差，以下统一记该差为 $R_x$。

说明 (3)。先用[法向临界稿 (5)](../normal/local.md#小尺度的局部流)将左侧换成 (2) 作用于 $x$。该处的纵向尾在本族中仍为 $O(\delta)$，用相同的 $\|f\|_2$ 上盖，内平移只用 $\|f\|_\infty$。Gevrey 恢复的快误差可以吸收各固定阶的多项式代价，因为推进不微分横窗。对 (2) 三项按 $\theta(v/\delta)$ 和补阶跃分开，采用[双代表 (13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)的交换。正片可以在扩楔内用反楔代表，负片用原楔代表的紧截断。与原稿相同，推进截尾在任意固定能量图上是 $O_N(\delta^N)$，足以支付应力涂抹的能量图。这个交换只使用紧片局域性。

带 $\zeta'$ 的两项，每一片在真空上的范数为 $O(\delta^{1/4})$。确实 $T_{yu},T_{uv}$ 分别由 $C a\sqrt{ab},C ab$ 控制，纵向系数有 $(1+Lb)^{-N}$ 上盖，法向 $\rho_\delta'$ 多一个 $\delta^{-1}$。以 $b=\delta B,\ a=(M^2+k^2)/(2b)$，用 $dB\,dM\,dk/B$ 上盖及 $(1+\delta a)^{-N}$ 即得。小 $B$ 时 $M$ 积分给 $O(\sqrt B)$，横向用 $f,f'$ 的二次范数。第一项不分片的真空波范数也是 $O(\delta^{1/4})$，因为纵窗变换多一个 $L$，但 $T_{yy}$ 只付 $C ab$。故两片的真空波可按互为相反数处理。

对正片，纵向变换的模至多为 $C/b$，第一项的真空波满足
$$
 \begin{aligned}
       \|(1+b)^{-1}j_\delta(g)\|^2
           &\le C\|g\|_2^2
                    \int_0^\infty b^{-1/2}(1+b)^{-2}db,\\
       \|j_\delta(g)\|&\le C\delta^{-1/4}\|g\|_2 .
 \end{aligned}                                                       \tag{4}
$$
确实振幅由 $C_N\delta^{1/4}|\widehat g(k)|(1+\delta a)^{-N}$ 控制，$M$ 积分长度至多 $C\sqrt{b/\delta}$。第二行在纵向再保留 $(1+\delta b)^{-N}$，直接对阶跃片的一阶导数作 Fourier 估计。两种有界代表在 $b$ 的一阶平移图及对偶图上都有界，由[带权旋转稿](../../20261211-ising-c4-02-entropy/audit/mixed.md#带权的旋转导数)的代表导数论证。因此投到 $\Pi_D$ 后只需 (4) 第一行。

从扩楔返回原点时，可按[法向临界稿 (5)](../normal/local.md#小尺度的局部流)中任意固定阶平移的 Taylor 展开处理。首项的扩楔两代表与原点两代表在算子范数中相差 $O(\delta)$，因为扩楔群相对原点群只多 $O(\delta e^{|r|})$ 的平移，反楔代表用复移的 Gaussian 和平移共轭的模反射。固定阶平移的算子范数导数只付推进参数的固定指数。此误差乘 (4) 第二行仍为 $O(\delta^{3/4})$。各补正项多出至少一次 $\delta$，其双代表估计相同。余项用[实时间应力图](../operator.md#结论)的固定逆幂。由此得 (3)。

## 真空上移频

记 $Z=N/a$，按 $N,a$ 的联合谱取，在 $a=0$ 部分补零。$N$ 是保持 $v$ 的反向零旋转。取
$$
               p=\delta^{-1/3},\quad g=f'',\qquad
                     f_p=-p^{-2}e^{ipy}g(y).
$$
$f_p''=e^{ipy}g+O_{L^2}(p^{-1})$。用[质量一阶图界](../../20261211-ising-c4-02-entropy/audit/disjoint.md#输入的形式)的带剖面常数版本，
$$
      \|\sqrt a\,H_{f_p} x\|\le C_x(\|f_p\|_\infty+\|f_p'\|_\infty)
                         =O(p^{-1}).
$$
例如对实虚两部分分别使用[法向图的乘子估计](../../20261211-ising-c4-03-even-channel/segment/normal.md#高推进谱)的二重对易子证明。故
$$
          \delta^{-3/4}\|\widehat\lambda(\delta a)H_{f_p}x\|
                    \le C\delta^{-1/4}/p\longrightarrow0 .
$$
由 (3)–(4) 知
$$
                  \|\Pi_D R_x j_\delta(e^{ipy}g)\|\to0
                                      \qquad(D<\infty).              \tag{5}
$$

下面把移频放在有界代表之外。令 $u_\delta$ 为 $j_\delta(g)$ 乘一枚 $b,\sqrt\delta M$ 的固定正紧光滑窗，$u_{\delta,p}$ 对应移频后的同一窗。对任一固定 $\epsilon>0$，可选该窗使两份截断误差在 $(1+b)^{-1}$ 加权后都至多 $\epsilon$。理由是 (4) 第一行先去两端 $b$ 尾。固定正紧 $b$ 带后，高质量尾由 $(1+\delta a)^{-N}$ 消去，$\sqrt\delta M<\epsilon_0$ 的平方量至多 $C\epsilon_0\|g\|_2^2$。这些估计对横频一致。

在该固定窗内，
$$
       \|u_{\delta,p}-e^{ipY}u_\delta\|\to0,\qquad
       \|e^{ipY}u_\delta-e^{ipZ}u_\delta\|\to0 .                    \tag{6}
$$
横向 Fourier 相位为 $e^{-iky}$，$e^{ipY}$ 把 $k$ 换成 $k-p$。第一式只需核对真空应力的系数。按[适配静止轴](../parabola.md#三类独立的质量波)，$T_{yy}$ 在三标签上是 $M^2,Mk,k^2$ 的固定线性组合，因为 $e=e_i-(k/b)n$ 且 $n$ 在静止空间投影为 $(b/M)e_z$。横向移频后，剩余标量因子只有 $\widehat\rho(\delta a)$ 和纵窗变换，后者不依赖 $k$。在 $k-p$ 有界部分用 $p\sqrt\delta\to0$，在其余部分用 (4) 的振幅上盖与 $\widehat g$ 迅降。对 $M$ 取有限轨道窗的 $dM$ 上盖即可。

对第二式，在真空应力的标签波上有[反向生成元公式 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计)
$$
             Z=Y+(MS-k B)/(ab),\qquad B=-i b\partial_b .
$$
有限自旋 $|S|\le2$。固定窗内 $\|u_\delta\|,\|Y u_\delta\|,\|B u_\delta\|$ 一致有界。纵窗变换乘 $b$ 后为两份光滑紧窗在 $\delta b,Lb$ 上的 Fourier 变换之和，故一次 Euler 导数有界。法向因子对 $b$ 的 Euler 导数只多 $\delta a$，对 $k$ 微分只多 $\delta k/b$。故以上图界由 (4) 的同样积分得到。特别 $\|Z u_\delta\|$ 一致有界。沿 $e^{irY}u_\delta$，$M$ 不变，$|k|/(ab)\le1/M$，所以
$$
      \|(Z-Y)e^{irY}u_\delta\|\le C_{\rm 窗}\sqrt\delta
                                     \qquad(0\le r\le p).
$$
可先在 $k$ 紧带上读再由迅降去带。对两群作积分比较即给 (6) 第二式。

## 高法向动量的换位

对上述截断，$a\ge c/\delta$，$c>0$ 依赖固定窗。$R_x$ 及其与 $N,a$ 的一次交换子均为有界算子，推进 Gaussian 积分中的固定阶群导数只付固定指数。令 $E=\mathbf1_{\{a\ge c/(2\delta)\}}$。在 $a\ge c/\delta$ 的 $u$ 上，
$$
      E[Z,R_x]u=E a^{-1}\big([N,R_x]u-[a,R_x]Z u\big).
$$
对 $u=u_\delta$ 及 $e^{irZ}u_\delta$ 成立，因为它们在 $N,a$ 域，且 $Z u$ 在 $a$ 域。$E$ 与 $Z$ 对易，故 Duhamel 积分给
$$
       \|E[e^{ipZ},R_x]u_\delta\|
                     \le C_{\rm 窗}\delta |p| .
$$
低端并未作 $a$ 除法。事实上 $(I-E)R_x\mathbf1_{\{a\ge c/\delta\}}$ 的范数至多 $2\delta\|[a,R_x]\|/c$，由隔带算子方程的指数积分即可。于是
$$
                  \|R_x u_{\delta,p}-e^{ipZ}R_x u_\delta\|\to0 .    \tag{7}
$$
这里的高法向截断只用于已固定的真空窗，不要求输出的低 $a$ 部分先验为零。

对任意 $D_0<\infty$，取 $D>D_0$。在 $a\ge c/(2\delta)$ 上，$e^{ipZ}$ 保持 $a$ 和质量，把 $k$ 平移 $p$。因此在 $b\le D_0$ 上它把 $b$ 至多增大
$$
                    |p|\sqrt{4D_0\delta/c}+p^2\delta/c=o(1),
$$
由 $b=(M^2+k^2)/(2a)$。该式可直接在 $a$ 谱上用零旋转协变，不要求输出的自旋有限。故
$$
       \|\Pi_{D_0} E R_x u_\delta\|
                         \le\|\Pi_D e^{ipZ}R_x u_\delta\| .
$$
由 (5)、(7)，右侧上极限至多 $C_D\epsilon$，这里用代表在 $(1+b)^{-1}$ 图上的有界性去掉 $u_{\delta,p}$ 的输入窗。左侧低 $a$ 漏项已是 $O_{\rm 窗}(\delta)$，再去掉 $u_\delta$ 的输入窗仍只付 $C_{D_0}\epsilon$。先取 $\delta\downarrow0$ 后送 $\epsilon\downarrow0$，得 $\Pi_{D_0}R_x j_\delta(g)\to0$。由 (3)，证 (1) 的有界 $b$ 带版本。

最后，[法向临界稿 (3)](../normal/local.md#只付二阶横向导数)对 $b x$ 同样成立，且 $b$ 与 $a,H_f$ 强对易，故可送 $D_0\to\infty$。对正半轴内的紧支光滑 $\phi$，以 $-\phi(s)/s^2$ 的逆 Fourier 窗用紧支 Gevrey 窗在 Schwartz 拓扑逼近，乘回 $-s^2$ 即得本页的测试窗。一般 $\phi(0)=0$ 用法向临界稿的 $L_2$ 壳范数去小端和大端。于是 (1) 成立。该稿 (3) 的 $L^2(dy)$ 连续性及紧支二阶导数的稠密性，给全部临界测度为零。

**范围。** 这里只把真空应力的横向移频转成 $e^{ipN/a}$。无需预设 $H_f x$ 有 $N$ 的一阶域。上游及实际压力的下游推论仍需分别核验。
