# 无穷测度上的伸缩积分式

Lacia，ising-02。模型与记号沿用[逐切线长度和式 (1)–(5)](fiber.md)。使用[全轨道入口](../balance/README.md)、[无对易假设的伸缩积分式](../balance/virial.md)、07 的[无穷测度径向型及中心 (1)、(5)](../../20261211-ising-c4-07-radial-comparison/orbit/center.md)、08 的[径向联络 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)及其上游，均为候选。**条件结论。** 这里将原先只在有限剪切谱系数下使用的积分式 (1)–(3) 用于允许总质量无穷的测度，误差绝对趋零。没有证明一般联络下的严格矛盾。

## 输入和结论

在非固定实际磁切线集 $S$ 上取伸缩不变正 Radon 测度 $m$，满足 $0<\int\sqrt b\,dm<\infty$，$b$ 是单位距离迹二点。假如 Comparator C 失败，[全轨道归约](../balance/spin.md)给出这样的测度。这里不要求端点平衡。由[混合界 (1)–(5)](../balance/mixed.md)及[单条切线公式 (2)](fiber.md)有
$$
     B=\int B_X\,dm>0,\qquad B_X,\|N_X\|,\dot a,\ddot a\in L^1\cap L^\infty(m).
$$
记 $J=\int J_X\,dm=2B-\|N\|^2$，其中 $N=(N_X)_X$ 是内部直积分中的向量。由 07 [中心稿 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/center.md)，使用有限的迹谱及 $Z=-J_\ell 1/2$ 在正长度带上的局部解释，$Z=e/\lambda$，$e=-\sqrt{\pi/2}\,u_\ell(1)/2$ 是角空间中的向量。故 08 [全范数稿 (4)](../../20261211-ising-c4-08-even-spectrum/norm.md#一个有概率意义的上界)的一次和两次条件抽样证明原样适用。具体地，以 $e$ 的无量纲位置谱测度为权，$B,J$ 分别为 $\pi/2$ 乘 $E|y|,E|y-y'|$ 的积分，$y,y'$ 在每个谱点条件独立同律且均值零。因此
$$
                           B\le J\le 2B .                           \tag{1}
$$
这里未用剪切列的整轨道平方可积性，亦不假定 $B=\|e\|^2$。

在 $\Lambda=\lambda>0$ 的径向表示 $L^2(d\lambda;\mathcal N)$ 中，沿用[伸缩积分式](../balance/virial.md)的 $D=\lambda\partial_\lambda$，$H=A-1/4$，$T=iC$，$\mathcal R=H-2T(D-1/2)$。型与配对取实部，$H_k(w)=\int\lambda^k H(w,w)d\lambda$，$W_k(w)=\int\lambda^k\Re T(w,Dw)d\lambda$。$h$ 为下面构造的中心窗，$h\xi$ 表在各物理纤维上乘 $h(X)$。写
$$
 \begin{gathered}
      v_h=hv,\quad z_h=hz,\quad a_h=\int h^2 a\,dm,\qquad
      B_h=\int h^2 B_X\,dm,\qquad J_h=\int h^2 J_X\,dm,\\
      P_h=\|\lambda(D+1)z_h\|^2,\qquad Y_h=\|\lambda^2 z_h\|^2,\\
      \varepsilon_h=2\int (\dot h^2 a+h\dot h\dot a)\,dm,\qquad
      \delta_h=\int h\dot h B_X\,dm .
 \end{gathered}
$$
$z_h$ 本身仍只在正长度紧带等意义下使用。则有以下**精确等式**，
$$
 \boxed{\begin{aligned}
       H_0(v_h)&=3B_h+\varepsilon_h+2\delta_h,\qquad
       W_0(v_h)=B_h/2+\varepsilon_h+\delta_h,\\
       H_2(z_h)&=\tfrac{15}4 a_h+W_2(z_h)-\tfrac54Y_h,\qquad
       P_h=\tfrac14 a_h+W_2(z_h)+\tfrac14Y_h,\\
       \tfrac3{10}H_2(z_h)-\tfrac45 W_2(z_h)
           &=\tfrac54 a_h-\tfrac12 P_h-\tfrac14Y_h
            =J_h-\tfrac14\varepsilon_h .
 \end{aligned}}                                                     \tag{2}
$$
此外 $\mathcal Rv_h$ 为真正的二次可积向量。沿所取窗 $h\to1$，
$$
 \boxed{\begin{aligned}
       \mathcal R v_h &=2h\mathscr R(1)N-\dot h(2v'_1-3v)+\ddot h v
                           \longrightarrow 2\mathscr R(1)N\quad\text{强收敛},\\
       \langle v_h,\mathcal Rv_h\rangle
           &=2B_h-\varepsilon_h\longrightarrow 2B,\qquad
           \|\mathcal Rv_h\|^2\longrightarrow4\|N\|^2\le4B .
 \end{aligned}}                                                     \tag{3}
$$
这里 $B_h\to B$，$J_h\to J$，$\varepsilon_h,\delta_h\to0$。故 (2) 最后一行是原来有限剪切谱下的严格差目标在此情形的版本。所需的仍是 $B>0$ 时证明该行左端的下极限严格小于 $B$。个别 $a_h,P_h,Y_h$ 可以趋向无穷。

## 沿流光滑的中心窗

取紧集 $K_n\uparrow S$，令 $k_n=m(\sigma_{[-1,1]}K_n)<\infty$，选 $R_n\ge n(1+k_n)$，再取支在 $(-1,1)$ 的非负光滑概率核 $\varphi$。令
$$
   h(X)=h_n(X)=\frac1{R_n}\int\varphi(t/R_n)
        \mathbf1_{\sigma_{[-2R_n,2R_n]}K_n}(\sigma_t X)\,dt .
$$
则 $0\le h\le 1$，在 $K_n$ 上为一，支撑在 $\sigma_{[-3R_n,3R_n]}K_n$，后者测度至多 $C R_n k_n$，可用单位区间覆盖。轨道导数由移核给出，$\|h^{(j)}\|_\infty\le C_j R_n^{-j}$，因而
$$
          \|\dot h\|_2^2+\|\ddot h\|_2^2=O(1/n),\qquad
          |\varepsilon_h|+|\delta_h|=O(1/n).                        \tag{4}
$$
后一式用 $a$ 一致有界且 $\dot a,B_X$ 一次可积。对支在有限中心窗、沿流可微且导数有界的函数，轨道导数积分为零，由不变性及共同紧支撑直接得到。下文的分部积分只在这种窗内进行。

## 径向微分和方程

按[单位换元](../balance/dispersion.md#回到单条切线)，$U_a$ 在中心上搬动 $X\mapsto\sigma_{\log a}X$，并把 $v_{p,\sigma_{\log a}X}$ 送到 $\sqrt a\,v_{p/a,X}$，$Z$ 有相同的齐次因子。另一方面 $U_a f(\lambda)=a^{-1/2}f(\lambda/a)$。在 $a=1$ 微分给
$$
   (D+1)v_h=h v'_1-\dot h v,\qquad
   (D+1)z_h=-h v'_1-\dot h z,\qquad
   D(D-1)v_h=h(v''_1-2v'_1+2v)-\dot h(2v'_1-3v)+\ddot h v .          \tag{5}
$$
第二式可先在任意正长度紧带取。注意 $D$ 作用在物理中心乘法上产生的是负的轨道导数。这里无需单独定义 $Dv$ 为全空间向量。因 $U_a$ 对中心的搬动和 $h$ 的导数均有明确的局部支撑，高次微分只增加同类有限窗。用[单纤维显式尾 (3)](../balance/zero.md)对 $p$ 逐次微分和小端的质量波上盖，得 $D^j v_h,\lambda^k D^j z_h\in L^2$，其中 $j\ge0$，$k\ge1$ 为任意固定整数。

物理中心乘法与质量及长度强对易。令 $\mathcal L=-D^2+D+\mathcal R$。则在每个正长度紧带，
$$
             \mathcal L z_h=-\lambda^2 z_h,\qquad
             \mathcal L v_h=\lambda^2 z_h .                         \tag{6}
$$
第一式由[原伸缩积分式 (4)](../balance/virial.md#局部方程和可积性)的质量截断给出。具体用 $J_t[M^2/(1+M^2)]+J_w[M/(1+M^2)]$ 乘 $H_0(\epsilon M)$ 再乘中心窗，$H_0$ 取该处平滑余弦窗。作用 $\mathsf M^2+1$ 后的 $t$ 输入为 $M^2 H_0(\epsilon M)$，$w$ 输入为 $M H_0(\epsilon M)$，由[单纤维支撑](../balance/zero.md)只落在 $\lambda\le C\epsilon$。在每一正长度紧带上，波的普通收敛由稳定值及 $v$ 的有界范数给出，质量型图收敛由 08 [局部方程稿 (5) 后](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#余向量的零端)中对差使用的二重对易子恒等式。有限中心支撑允许这些估计在 $m$ 上积分。同样 $hZ$ 由 $hJ_t H_0(\epsilon M)$ 给出，作用 $\mathsf M^2$ 后也只在趋零带，得第二式。因 $v_h$ 没有零长度项，右边从始至终都在正长度空间。这里用的是[全输出 (1)](../balance/vector.md)，$\mu(\{0\})$ 在零长度子空间上等于恒等。

对 (6) 及其任意阶 $D$ 导数应用[原伸缩积分式的图估计](../balance/virial.md#局部方程和可积性)，即得 $v_h,\lambda z_h$ 与各阶 $D$ 导数在 $L^2(d\lambda;\operatorname{Dom}\sqrt A)$ 中。该估计逐个固定 $h$ 使用，只要求上段所列底空间范数有限。在长度两端去截断时不需要关于 $h$ 的一致界。因此可将 (6) 对 $D$ 分部，$T$ 始终只按型使用。由 (5)、(6)、[逐切线稿 (4)](fiber.md)，$v''_1-2v'_1+2v=2W$，得到 (3) 第一行的等式及由 (4) 导出的强收敛。

## 计算边界项

以下配对仍取实部。由 $[v_p]_+=p/(p+iM)$ 和 $a,\dot a$ 的质量积分，
$$
     \|v\|^2=2a,\quad \|v'_1\|^2=\langle v'_1,v\rangle=a-\dot a,
     \quad \langle v,Y\rangle=2B_X-a,\quad
          2\langle v'_1,Y\rangle=a+\dot a .                         \tag{7}
$$
末两式用[标量接触 (4)](../balance/mixed.md)的单条版本与[逐切线稿 (3)](fiber.md)。将 (5) 平方，$\int 2h\dot h a=-\int h^2\dot a$，得
$$
 \begin{aligned}
       \|Dv_h\|^2&=a_h+\varepsilon_h,\\
       2\langle Dv_h,\lambda^2z_h\rangle
                       &=3a_h-4B_h-4\delta_h,\\
       P_h &=\int\left(h^2P_X+h\dot h(a+\dot a)+\dot h^2a\right)dm
                  =\int h^2(P_X-\dot a/2)\,dm+\varepsilon_h/2 .
 \end{aligned}                                                       \tag{8}
$$
所以[逐切线公式 (1)](fiber.md)给 $5a_h/4-P_h/2-Y_h/4=J_h-\varepsilon_h/4$。其中 $\dot a$ 是一次导数，直接对绝对值积分未必趋零。恰是 (1) 的 $\dot a/4$ 消去了 (8) 产生的同项。

对 $w=v_h,k=0$ 或 $w=z_h,k=2$，将 $\mathcal Lw$ 分别配 $w,2Dw$ 并乘 $\lambda^k$ 积分。左边如[原伸缩积分式末节](../balance/virial.md#两个权次)，置 $\alpha=k+1$、$G=\int\lambda^k\|w\|^2$、$U=\int\lambda^k\|Dw\|^2$，为
$$
      U-\tfrac12\alpha(\alpha+1)G+H_k(w)-2W_k(w),\qquad
           (\alpha+2)U-\alpha H_k(w)-2W_k(w) .
$$
$v_h$ 时 $G=2a_h$，$U=a_h+\varepsilon_h$，右边分别为 $2B_h-a_h$ 与 (8) 第二行，解得 (2) 首行。$z_h$ 时 $G=a_h$，$U=P_h+2a_h$，右边为 $-Y_h,5Y_h$，得 (2) 次行。消元及前段计算即得 (2) 末行。最后 $\langle v_h,\mathcal Rv_h\rangle=H_0(v_h)-2W_0(v_h)$，得 (3) 余式。

**适用范围。** 凡从 (1)–(3) 求严格矛盾，若所加误差在 $n\to\infty$ 时绝对趋零，可同时处理无穷测度。不能把 $hZ$ 视为齐次的 $e_h/\lambda$，也不能将趋零误差再乘可能发散的 $\|v_h\|$ 而不估计。未证明径向联络为算子，亦未假设它在 $e$ 上取零。

**同期核对。** 另见 08 的[中心分布 (3)–(8)](../../20261211-ising-c4-08-even-spectrum/residue/virial.md#可积的角型)。该稿只在第一槽加中心窗，本页在两个槽分别乘 $h$ 后再作用 $D,H,T$。因中心与后三者并不对易，两种读法的边界项不同。本页强收敛与等式 (2)–(3) 另用于[扣除自由径向项](free.md)的角图收敛。
