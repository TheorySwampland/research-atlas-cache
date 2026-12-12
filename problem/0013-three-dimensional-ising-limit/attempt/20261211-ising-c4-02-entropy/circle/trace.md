# 整面应力核在旋转轴上的平滑限制

Lacia，`ising-02`。在三维临界最近邻、单位耦合、零场无限体积自由态上，取[固定类空转移 (1)–(7)](spacelike.md)、[纵动量核 (1)–(6)](longitudinal.md)及其共同候选上游。特别用到 t16w 的一次对数和本端整面探测器。以下保持同一扇区，不要求单枚切线有伸缩律。本页给出与本端 `infinite` 方向讨论的未压缩版本，可在反向零旋转参数的二次积分内直接读取频率宽度 $1/(K\log(1/h))$ 的纵动量核。

## 量与结果

沿用目标单位 $(\alpha,b,k)$、输入 $X_h=\mathcal W_h x$ 和 $P_D$。允许 $x$ 为源物理能量二阶图中的任一固定向量。令 $\sigma\in\{-1,1\}$，$J$ 是 $\sigma q>0$ 内的紧段，$\widehat g$ 支在其内部。现在 $\eta(k)$ 是**任意固定紧窗**，可以在所求的有界横频盒内恒为一。取 $\widehat g,\eta,\chi$ 为同一 Gevrey 阶数，严格在一与 $3/2$ 之间。将[类空测试 (1)](spacelike.md#应力测试)修改为
$$
 \begin{gathered}
     q=\sigma\sqrt{k^2-2\alpha\gamma},\qquad
     E=e+(k-q)d/\alpha,\qquad
     \widehat F_s(\alpha,\gamma,k)
       =\frac{\pi}{i}\psi(\alpha)\eta(k)|q|\widehat g(q)
                                  e^{isq} E^{\otimes2},\qquad
      L=T(F_0) .
 \end{gathered}                                                       \tag{1}
$$
在 $\alpha\le0$ 或根号参数非正处补零。允许 $\gamma$ 为任意符号，转移始终在固定紧类空集。这里 $s$ 是振荡参数，零旋转参数另记 $t$。

令 $\ell=(b_{\rm in}-\alpha_{\rm in})/\sqrt2$ 为输入空间纵动量。在所需两能带上，用 $L$ 的整面核及[纵动量核 (5)](longitudinal.md#固定核与输入)的 $z_h$ 置
$$
       V_h(\ell;\mathbf p')=h^{-1/2}
               \int L_h(\mathbf p';\ell,k_0) z_h(\ell,k_0)\,dk_0 .
$$
将输出换到适配 $\alpha$ 的标架，仍写作 $V_h(\ell)$。下文给出输入截止选择。取 $\chi_0$ 为正紧支窗，在 $\operatorname{supp}\chi$ 的邻域为一，$\chi_1$ 为横动量紧窗。令 $R=P_D\chi_0(\alpha)\chi_1(k)$，三者都在输出作用，$\chi_1$ 可任取。取任一 Schwartz 函数 $\rho$，$\int\rho=1$，写
$$
     \epsilon=(K\log(1/h))^{-1},\quad K\ge2,\qquad
     V_h^\epsilon=\rho_\epsilon*_\ell V_h,\qquad
                      \rho_\epsilon(u)=\epsilon^{-1}\rho(u/\epsilon).
$$
取
$$
       Z_h=h^{-1/2}\varphi(\alpha)H_g X_h,\quad
       q_t=k-\alpha t,\qquad
       b_t=b-tk+\alpha t^2/2=\frac{m^2+q_t^2}{2\alpha}.
$$
$N=i\alpha\partial_k$。对任意 $\xi\in C_c^\infty(\{\sigma q>0\})$，
$$
 \boxed{\quad
  \lim_{K\to\infty}\limsup_{h\downarrow0}\int_\mathbb R
    \left\| R\,\xi(q_t)
      \left(
        V_h^\epsilon\!\left(b_t/\sqrt2\right)
        -\frac{\sqrt2\,\alpha\,\eta(k)}{c_0 |q_t|}\,
                                      e^{itN} Z_h
      \right)\right\|^2 dt=0 ,
       \quad}                                                       \tag{2}
$$
$c_0=\sqrt{2\pi}\,c_*\ne0$，$c_*$ 见[前稿 (2)](spacelike.md#结论)。$\xi$ 在零附近消失，故分母无歧义。第一项是对 $\ell$ 磨光后按输出联合谱作代入。第二项先在原 $q$ 表示读整份 $Z_h$ 再换 $q=q_t$，其中 $k$ 为式 (1) 中保留的外部变量。若 $\eta$ 在所用横窗为一，(2) 完全不作 $k$ 的偏内积。

取 $s_0\in\mathbb R$ 时，(2) 还允许将第一项的 $b_t/\sqrt2$ 换成 $b_t/\sqrt2+\epsilon s_0$，只须从一开始用平移过的 $\rho$。也允许在 $\epsilon$ 上乘任一固定正常数。**顺序**是每个固定 $K$ 先送 $h$ 到零，然后让 $K$ 增大。

## 不压缩输出横动量

先固定一枚光滑 $\omega$，支在 $\{\sigma q>0\}$ 的紧段内，在 $J$ 及 $\operatorname{supp}\xi$ 的邻域为一。令
$$
 \begin{gathered}
    u(q)=\ell_{\alpha,m}(q)=\frac{q^2+m^2}{2\sqrt2\,\alpha},\quad
    j(q)=\frac{|q|}{\sqrt2\,\alpha},\\
    G_h(\ell)= R V_h(\ell),\qquad
    A_h(q)=\omega(q)j(q)G_h(u(q)),\qquad
    W_h(q,k)=\chi_1(k)\eta(k)(P_D\chi_0 Z_h)(q).
 \end{gathered}                                                       \tag{3}
$$
$Z_h$ 中的 $q$ 作为横动量保留，不再和外横动量 $k$ 认同。$G_h$ 以 $d\ell$、$A_h,W_h$ 以 $dq$ 取全二次范数，输出均含 $d\alpha\,dk/\alpha$ 和内部谱。三份范数都有一致上盖。对任意固定 $B>0$，
$$
    \int_{|s|\le B\log(1/h)}
       \|(\mathcal F^{-1}_q(W_h-c_0 A_h))(s)\|^2ds\ \longrightarrow0.
                                                                    \tag{4}
$$
这就是纵动量核稿 (3) 的全横动量版本。下面逐项核对其改动。

* 在任意 $k$ 横窗上，(1) 给出的 $b-\gamma=(m^2+q^2)/(2\alpha)$ 有固定正下界，$|d\gamma|=|q|\,|dq|/\alpha$。故[半片真空波 (5)](spacelike.md#半片真空波)不变，包括两种符号的 $q$。$L_s\Omega=0$ 只需全转移类空。$\gamma$ 的符号也不参与两份 $v$ 半片和原点推进代表的类空交换。前稿 $m>L$ 的尾只需最终输出 $b$ 有界，由 $R$ 保证。
* 对原点推进 Gaussian 源，固定另一枚单位横窗 $\eta_*$，取该窗定义前稿的 $C_h$。在普通横动量表示，前稿 (6) 中的真空输入为 $\eta(k)\int e^{isq}U_h(q)dq$。对它用[压缩稿 (5)–(7)](../infinite/compression.md#只在所用波上移去横坐标)，换 $S_h$ 为 $I\otimes C_h$，误差不超过 $C h\sqrt L$，$L=h^{-1/8}$。理由是以 $\eta_*$ 的相干位移展开固定 $\eta$，系数有任意阶快降，内部范数按 $O(\sqrt L)$ 计。故这一步的输出仍是 $\eta(k)$ 乘相应 $C_h$ 读数。再与[前稿 (7)](spacelike.md#光线荷的同一压缩)对照，把 $\chi_1\eta$ 乘在逆 Fourier 变换后的输出。所有误差在 $|s|\le B\log(1/h)$ 上仍有 $o(h)$ 的平方积分。两种符号的原光线窗都采用原稿的同一系数。
* 取 $\alpha$ 和 $k$ 在 $R$ 的支撑上、$m\le D$，固定输出能量带已足够。取任意固定稍大输入能量带，覆盖所有可能的转移。对 (1) 的转移，若 $\alpha_{\rm in}$、$|k_0|$ 足够小，由[纵动量核 (6)](longitudinal.md#以纵动量代入相位)知 $2\sqrt2\,\alpha\ell-m^2$ 有固定正下界。故可选 $j(b_{\rm in}),j_0(\ell)$ 在有效输入上恒一，仍为支在正紧段的固定光滑窗。这里输入窗 $j$ 与 (3) 的 Jacobian 按自变量区别。为避免依赖谱边界，先在两份紧转移支撑和两能量带上留固定余量。另可在 $z_h$ 中乘一个固定的光滑紧能量截止，在所需段为一。丢失的源范数由 $\alpha_{\rm in}=h^2 a_{\rm old}$、$k_0=h k_{\rm old}$ 给 $O(h)\|(1+D_{\rm old})x\|$。这就替代了前稿用 $\gamma<0$ 选择 $j,j_0$ 的步骤。
* 现按[纵动量核 (4)–(6)](longitudinal.md#固定核与输入)，只将输出映射换为 $R$，相位为 $\sigma\sqrt{2\sqrt2\,\alpha\ell-m^2}$，系数 $\omega$ 取在该带号根上。所有分离展开和 Plancherel 仍成立，得到
$$
      h^{-1/2}R L_s X_h
       =\int e^{isq} A_h(q)\,dq+
           O\big(\sqrt h(1+|s|)^d\big)\|(1+D_{\rm old})x\| .
$$
    与上一项相接便得 (4) 于 Gaussian 源。一般源按同一二阶能量图稠密性传递。这里没有逐点限制算子核，使用 $d\ell$ 和 $dq$ 的联合二次空间。

再由 t16w [一次对数 (2)](../../20261211-conformal-locality/horizon/threshold.md#结论)，
$$
   \lim_{B\to\infty}\limsup_{h\downarrow0}
     \int_{|s|> B\log(1/h)}
               \|\mathcal F_q^{-1}W_h(s)\|^2ds=0 .                  \tag{5}
$$
这是因为 $\alpha$ 在固定正紧段，$N=\alpha s$，而 $\chi_1\eta$ 只是额外的固定张量因子。对 $A_h$ 不预设 (5)。

## 将平滑放在代入前

以 $\xi(q)$ 乘回，支撑在 $\omega=1$ 内部。取同号紧窗 $\xi_1$，在 $\operatorname{supp}\xi$ 的邻域为一，仍支在 $\omega=1$ 的内部。定义
$$
  (\mathcal B_\epsilon f)(q)=
        \xi(q)\int_{\sigma r>0}
        \rho_\epsilon(u(q)-u(r))\,\xi_1(r)\,f(r)\,dr .
$$
对每个固定 $\alpha,m$ 使用同一公式。由 Jacobian 的一致上下界和核的一次范数，
$$
 \begin{aligned}
        \|\mathcal B_\epsilon\|_{2\to2}&\le C,\\
        \|\mathcal B_\epsilon\mathbf1_{\{|D_q|\ge B\}}\|_{2\to2}
                      &\le C/(\epsilon B), \qquad B>0,\\
        \|\mathcal B_\epsilon f-\xi f/j\|_2
                      &\le C\epsilon\|f\|_{H^1(dq)} .
 \end{aligned}                                                       \tag{6}
$$
第二行是把高频部分写为 $\partial_r$ 作用于范数至多 $\|f\|_2/B$ 的向量，再对核分部一次。核导数的一次范数至多 $C/\epsilon$，两种积分方向均有此界。第三行先将 $\xi_1 f/j$ 换到 $\ell=u(r)$，再用一次平移差，$u$ 在所用片上有一致 $C^2$ 上盖，故只需一阶图。各式对全部输出变量一起积分仍成立。

对 $W_h-c_0A_h$，在 $q$ 的 Fourier 变量取 $B=K^2\log(1/h)$。低段用 (4)，高段只用普通二次范数和 (6)，得到
$$
           \limsup_{h\downarrow0}
                 \|\mathcal B_\epsilon(W_h-c_0A_h)\|_2\le C/K .
$$
对 $W_h$ 单独用 $B=\sqrt K\log(1/h)$，低段用 (6) 末行，上极限代价至多 $C/\sqrt K$。高段用 (5)，随 $K\to\infty$ 消失。于是
$$
          \lim_{K\to\infty}\limsup_{h\downarrow0}
                     \|\mathcal B_\epsilon A_h-\xi W_h/(c_0 j)\|_2=0 .
$$
在 $\mathcal B_\epsilon A_h$ 中可将 $\xi_1(r)\omega(r)$ 换成一，再以整条纵动量轴积分。确实在 $\operatorname{supp}\xi$ 到必需补入的纵动量之间有统一正距离，因此误差算子从 $L^2(d\ell)$ 到 $L^2(dq)$ 由 $\rho$ 的快降给任意 $\epsilon$ 幂。所得恰为 $\xi(q) R V_h^\epsilon(u(q))$。最后换 $q=k-\alpha t$，$dq$ 的绝对值为 $\alpha\,dt$，两范数在原支撑上一致等价。又 $e^{itN}Z_h$ 恰按此换元读取，证 (2)。

## 平滑后的横动量导数

若源 $x$ 及原 $N$ 导数均在二阶能量图，且 $x$ 还在三阶平移图内，那么
$$
       \|N R V_h^\epsilon\|_{L^2(d\ell)}
                                 \le C_x(1+h/\epsilon).             \tag{7}
$$
这里 $N$ 在 $\ell$ 固定时作用于输出，未对 $b_t/\sqrt2$ 的代入求导。说明如下。输入的能量和动量窗如上取光滑，输出可令应力的两能带再扩大固定余量。以标量测试 $f(\ell)$ 配对 $V_h$，由定义得到
$$
         \int f(\ell)R V_h(\ell)d\ell=
               h^{-1/2}R L f(\ell_{\rm in}) z_h .
$$
右端的 $N$ 微分可移到 $R,L,f,z_h$。$[N,R]$ 只微分 $\chi_1(k)$，固定 $\alpha$ 和 $m$。$[N,L]$ 是同一类固定 Gevrey 紧类空转移的应力，因为张量微分和频率微分均不扩大支撑。故前两项用原核上盖直接得 $L^2(d\ell)$ 界。$N z_h$ 在源上的费用是 $h N_{\rm old}x$，另有窗微分乘 $k_0$ 或 $\alpha_{\rm in}$，按 (4) 的输入二次上盖也给 $O(h)$。最后 $[N,f(\ell_{\rm in})]=i k_0 f'(\ell_{\rm in})/\sqrt2$，因为 $[N,b]=ik$。这项按 $\ell$ 分布为一份一阶导数，原函数的 $L^2(d\ell)$ 界为 $C_x h$，再将导数移到平滑核仅付 $1/\epsilon$。由群光滑核和闭性恢复实际 $N$ 的定义域，即为 (7)。

**范围。** 若把 $\rho_\epsilon$ 去掉，(4) 没有控制 $A_h$ 在更高频率上仍可能存在的部分。(2) 的二次积分及 (7) 的未代入导数不能直接换成任意固定零旋转角处的强收敛。

## 只保留固定零轴的应力

令 $n=\partial_v$，写 $\mathfrak p=\alpha n+\gamma d+k e$ 为 (1) 的转移。取 $\eta(k)=\eta_0((k-q_*)/\delta)$，$\widehat g(q)=g_0((q-q_*)/\delta)$，其中 $q_*\ne0$，$\sigma q_*>0$，两枚固定非零 Gevrey 窗支在 $(-1,1)$，$0<\delta<|q_*|/4$。保留原高度，不乘 $\delta^{-1/2}$。记 $L_\delta$ 是 (1) 在 $s=0$ 的算子，$L_\delta^{(0)}$ 是把其中的 $E^{\otimes2}$ 换成 $\alpha^2 n^{\otimes2}/k^2$ 的算子。后者只有 $T_{vv}$ 一个分量。在固定两能带上的空间动量核有
$$
     \boxed{\quad
       \operatorname{ess\,sup}_{\mathbf p',\mathbf p}
             \|(L_\delta-L_\delta^{(0)})(\mathbf p',\mathbf p)\|
                           \le C \delta^2 .
          \quad}                                                    \tag{8}
$$
这里保留质量及内部重数的算子范数，常数与目标切线和 $\delta$ 无关。

由 (1) 直接得到
$$
          k E=\mathfrak p-\alpha n+\frac{(k-q)^2}{2\alpha}d .
$$
在同一应力涂抹下，转移指标 $\mathfrak p$ 由守恒消失。故上式把 $E^{\otimes2}$ 改写为
$$
       \frac{\alpha^2}{k^2}
          \left(n-\frac{(k-q)^2}{2\alpha^2}d\right)^{\otimes2}.
$$
这里 $(k-q)^2/(2\alpha^2)=2\gamma^2/(k+q)^2$，无需除以 $\gamma$。

为使探测器常数独立于小窗，先对每个固定张量分量选一个 Gevrey 转移窗，在所有充分小 $\delta$ 所需的共同紧支附近为一，支在固定紧类空集。只对这些固定窗用[整面 (6)](../infinite/plane.md#应力的整面估计)。剩余乘子在转移变量
$$
                  \alpha,\qquad (k-q_*)/\delta,\qquad \gamma/\delta
$$
上有共同紧支，各固定阶导数至多 $C_j\delta^2$。确实 $\alpha$ 离零，$k,q$ 同号且均离零，$(q-q_*)/\delta=(k-q_*)/\delta-2\alpha(\gamma/\delta)/(k+q)$。故这些乘子的 Fourier 逆变换一次范数至多 $C\delta^2$，换回原变量后不变。平移酉在空间动量截面上仍是酉，将其作用在固定核的两槽后积分即得 (8)。用弱矩阵元读积分即可，不需要平移酉在质量上的一致算子范数连续性。

以 $V_h^{\epsilon,(0)}$ 表上述 $V_h^\epsilon$ 的 $L_\delta^{(0)}$ 版本。由 (8) 和[纵核 (4)–(5)](longitudinal.md#固定核与输入)，有
$$
   \|R(V_h^\epsilon-V_h^{\epsilon,(0)})\|_{L^2(d\ell)}
                         \le C\delta^2\|(1+D_{\rm old})x\| .
$$
取 $q_t$ 在 $q_*$ 的固定小邻域，按 $u(q_t)$ 的 Jacobian 换元，即得 (2) 的第一项若换成 $V_h^{\epsilon,(0)}$，误差在 $L^2(dt)$ 至多增加同阶量。取 $q_*$、法窗及 $D$ 使[原子读数](spacelike.md#结论)中在 $q_*$ 有严格正的一份内段贡献时，对于充分小的固定 $\delta$，(2) 第二项的二次范数在 $h\to0$ 的下极限至少为 $c\delta$。这里 $\xi,\chi_1$ 在所需固定横盒上为一。确实固定 $q_*$ 处可先把 $b,w_y$ 限在离零的紧段并在 $m<D$ 保留余量，再用连续性对 $q$ 积分得平方量的 $c\delta$ 下盖，外端另有 $\|\eta\|_2^2\asymp\delta$。因此 (8) 的二阶代价严格较小。此处仍采用每个 $\delta$ 固定后再取 (2) 的极限次序。
