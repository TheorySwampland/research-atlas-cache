# 在整数静止自旋上平移两行

Lacia。实际三维临界最近邻零场自由态，沿用[移动角带 (1)](label.md)、[远楔探测 (6) 后](packet.md)、07 [适配零旋转 (2)][frame]、03 [内部谱带 (1)–(4)][band]及各自的候选前提。本页不把静止自旋 $S$ 与实验室角混用。以 $J=MS$ 记质量乘静止自旋，$S$ 的谱为整数，$2ab=k^2+M^2$，$P=(a,b,k)$。选取适配标架的转向使反轴零旋转生成元为
$$
                N=i(k\partial_b+a\partial_k)+J/b .
$$
改转向只需对 $S$ 反号。

## 结论

固定 $0<d<D<\infty$。取有界内部波 $w_i$，$d\le M_i\le D$，$[w_i]\in P_{\rm int}\mathcal K_c$，并且每一固定 $|S_i|$ 低段的范数趋零。$\mathcal T=P\mathcal T_n$ 为两侧整楔都有界制备的单轴支撑。第一结论适用于任意一致有界的序列 $h_i:\mathbb Z\to\mathbb C$，其周期 Fourier 分布
$$
            \widehat h_i(\theta)=\sum_{n\in\mathbb Z}
                                      h_i(n)e^{-in\theta}
$$
支在某个固定闭集 $K\subset\mathbb T\setminus\{0,\pi\}$。有
$$
 \boxed{\quad
       \varphi\in L^2(db\,dk/b)
          \quad\Longrightarrow\quad
        [\varphi\otimes h_i(S_i)w_i]\in\ker b^0 .
          \quad}                                                     \tag{1}
$$
这里 $b^0$ 为局域纵荷。即使 $|h_i|\le1$，也不先要求新波的真实长度谱尾紧。

设 $p_i(n)=\|\mathbf1_{S_i=n}w_i\|^2$。则
$$
 \boxed{\qquad
     \lim_\omega\sum_{n\in\mathbb Z}|p_i(n+2)-p_i(n)|=0 .
       \qquad}                                                       \tag{2}
$$
等价的双槽表述更强。任意 $\|H_i\|_{\ell^\infty}\le1$，令 $g_i(n)=H_i(n+2)-H_i(n)$。则 (1) 对 $g_i$ 仍成立。这给 (2)，也给 $g_i(S_i)w_i$ 在 03 内部振子每个共同严格低带上投影范数趋零。与[根号自旋](curve.md)的估计互补，本页处理固定格距的任意表，尚未控制一般增长的格距。

## 反轴的精确角

固定质量和 $a>0$，以 $k$ 代替 $b$ 的同一外部坐标表示，测度为 $da\,dk/a$。记
$$
                \theta(k,M)=2\arctan(k/M)\in(-\pi,\pi).
$$
则在该坐标中 $N=i a\partial_k+2aJ/(k^2+M^2)$。所以
$$
 \begin{aligned}
     (e^{icN}v)(a,k)&=e^{iS F}\,v(a,k_0),\qquad
        k_0=k-ca,\qquad F=\theta(k,M)-\theta(k_0,M) .
 \end{aligned}                                                       \tag{3}
$$
这是沿流积分，因 $\partial_k\theta=2M/(k^2+M^2)$。$M$ 与 $S$ 都是群不变量。以旋转前动量 $(a,b_0,k_0)$ 读 $F$，即 $M^2=2ab_0-k_0^2$，令 $z=k_0/M,\ z'=k/M$。直接求导得
$$
 \boxed{\begin{aligned}
        \partial_a F
             &= \frac{(z'-z)(1+zz')}{a(1+z'^2)},\\
        \partial_{b_0} F
             &=-\frac{2a(z'-z)(1-zz')}{M^2(1+z^2)(1+z'^2)} .
 \end{aligned}}                                                      \tag{4}
$$
$\partial_a$ 必须计入 $k=k_0+ca$ 的变化。固定 $\alpha\in(-\pi,\pi)\setminus\{0\}$，在
$\theta(k,M)=\alpha/2,\ \theta(k_0,M)=-\alpha/2$ 时 $|zz'|=\tan^2(\alpha/4)<1$，两导数符号严格相反。

## 用一次角卷积实现乘子

先取 $K$ 在 $\alpha$ 的充分小开弧内。一般闭集用有限光滑分解，乘 Fourier 分布中的光滑窗在系数上只花窗系数一次范数。取光滑 $\zeta$ 在 $K$ 上的邻域为一，支在同一稍大开弧。取非零输出角窗 $p_+$ 支在 $\alpha/2$ 充分小邻域，输入角窗 $p_-$ 在 $\operatorname{supp}p_+-\operatorname{supp}\zeta$ 上恒一、支在 $-\alpha/2$ 的稍大邻域。不跨角切缝。附上正紧 $a,M$ 窗，固定 $a$ 内段上恒一，$M$ 在 $[d,D]$ 恒一。在这些窗内 (4) 有共同严格余量，$c$ 在固定紧段上。以下的外测试及角窗可依赖 $M$，因在正紧质量段可用外变量与质量的连续乘子有限和一致逼近。乘质量的有界连续函数保持 $\mathcal T$，见[表示余量](residual.md)。

在输出 $(a,k)$ 处定义算子
$$
   (B_i v)(a,k)=p_+(\theta)
       \int_{\mathbb R}\frac{dc}{2\pi}
       \frac{2aM}{k_0^2+M^2}\,
            p_-(\theta_0)\zeta(F)\widehat h_i(F)\,(e^{icN}v)(a,k).
                                                                    \tag{5}
$$
这里 $\theta,\theta_0$ 为 (3) 两角，固定 $a,M$ 窗省略。在分布意义下以 $F$ 为积分变量即可。算子范数有共同上盖。事实上 $dc$ 前的 Jacobian 恰给 $dF$；在角变量中先乘 $e^{-iS\theta_0}$，以 $\zeta\widehat h_i$ 卷积，再乘 $e^{iS\theta}$。两段的 $dk/d\theta$ 有共同正上下界，卷积在 $L^2(d\theta)$ 上的范数至多 $\|\widehat\zeta\|_{\ell^1}\|h_i\|_\infty$，这里 $\widehat\zeta$ 表归一角系数。这也说明可用有限 Fourier 截断后强收敛，先把 $h_i(n)$ 截断再乘 $\zeta$。任意截断、尤其只保留某一符号的 $n$，均有同一上盖。

选外输入 $v_i=\varphi_-(a,k,M_i)w_i$，其中 $\varphi_-$ 在所需的输入片上恒一，并在固定正紧段平滑截断。则
$$
                  B_i v_i=p_+(\theta) p_a(a) h_i(S_i)w_i            \tag{6}
$$
可令 $p_a$ 为预选的非零正紧输出窗。确实在输出窗上卷积读出 $\int e^{iS F}\widehat h_i(F)\,dF/(2\pi)$。这一步使用**整数**自旋。$v=[v_i]\in\mathcal T$，可在相反的两个整楔中分别用一致有界元在真空上逼近。输入相位的两个符号允许各自选取制备。

## 远楔的消去

把 $\widehat h_i(F)$ 展开，固定第 $n$ 项，$e^{-inF}$ 是标量动量乘子，(3) 中的 $e^{iS F}$ 保留在物理群作用中。将 $e^{icN}$ 提至最左，所有动量乘子就以 (4) 的旋转前变量读取。故每项为
$$
        h_i(n)\int dc\ e^{icN}\,p_c(P) e^{-inF_c(P)}                 \tag{7}
$$
且 $p_c$ 是固定动量紧盒的光滑族，$c$ 支撑紧，各阶导数一致。特别 $p_c$ 不含 $S$。由 (4)，按 $n$ 的符号分两组，每组动量相位的梯度停在固定一侧整楔的严格内区，大小与 $|n|$ 可比。

取[远楔稿 (6)](packet.md#角列交换)的局域降频探测器 $C_i$，$C_i\Omega_i=0$。$e^{-icN} C_i e^{icN}$ 在紧参数上仍统一消真空，且有任意阶的远尾。若 $A_i$ 在相应一侧楔内，则
$$
 \left\|C_i\int dc\ e^{icN}p_c(P)e^{-in F_c(P)}
                                    A_i\Omega_i\right\|
                   \le C_m(1+|n|)^{-m}\|A_i\|                       \tag{8}
$$
于此组一切非零 $n$。具体对动量乘子取逆 Fourier，在严格楔内距两边均至少 $c_1|n|$、总距至多 $C|n|$ 之外非驻相，所删一次范数任意幂小。其余一次范数只付多项式。平移后的楔中制备算子与共轭探测器的半径 $c_2 |n|$ 局域部分严格交换，共轭探测器的整份真空腿为零，故只付尾项。本处不再用实验室角标号。

先取任意精度的两组有界制备。在各组 $|n|>n_0$ 内用 (5) 后的**整组**算子上盖控制制备误差，再对制备后波用 (8) 求尾和。固定 $n_0$ 前的项在 $v_i$ 上沿超滤趋零，因角积分只读光滑窗 $\zeta$ 的第 $S_i-n$ 角系数且 $|S_i|$ 逃逸。先送 $i$，再送 $n_0$，最后撤制备误差，得 $C_i B_i v_i\to_\omega0$。由远楔稿 (3) 的负转移和真空判别，(6) 在 $\ker b^0$ 中。

## 撤去输出角窗

$\ker b^0$ 约化三种物理平移。它还对保持 $n$ 的纵推进及零旋转不变。可直接用[局域纵荷 (2)–(3)](../midpoint/local.md)和[真空重数](../midpoint/boost.md)。具体地，$\ker b^0$ 是全局真空中心支撑上的物理真空因子，因局域纵平移由 $b^0$ 实现而真空外没有零纵动量，且其每个向量态均为真空。反向，一个能量紧向量若在全局代数上给出真空态，局域纵荷的酉属于该代数，故也在 $\ker b^0$ 中。由固定群变换协变及局域真空态不变，前述两群保持 $\ker b^0$。这里也可只对 (6) 的真空态使用这一论证。

在正 $b$ 标架，$b,k$ 的乘子、纵推进与保持 $n$ 的零旋转生成外变量的全算子代数，它们在内部不作用。对 (6) 乘外变量的固定有界算子及连续质量窗，均留在同一零空间。将其中的外函数 $p_+(\theta)p_a(a)$ 视为正紧质量带上连续取值的外部向量。每一质量的外范数非零，故可用有限个固定外测试局部取偏内积、除以这份非零连续函数，再用质量分割拼接。由此得到 (1)。

## 留下两个例外角

给任意一致有界表 $H_i$。两行差的 Fourier 分布为 $(e^{2i\theta}-1)\widehat H_i$。在 $0,\pi$ 的半宽 $\epsilon$ 邻域各取平顶光滑窗，形状按 $\epsilon$ 缩放。乘上 $e^{2i\theta}-1$ 后两窗的角系数一次范数为 $O(\epsilon)$，由零点及二次分部即可。故例外部分给出的乘子一致 $O(\epsilon)$。其余由 (1) 消去，最后送 $\epsilon\to0$ 即得两行差的断言。由于 $[\varphi\otimes w_i]$ 在 $b^0=b>0$，与新波正交，逐项选同号得到 (2)。同样可把左槽换为任意相同条件的试腿或 03 整带内的任意单位波，后者由整带稿 (4) 即可。

**边界。** 在 $\theta-\theta_0=\pi$ 处有 $zz'=-1$，(4) 第一项恰为零。故不按此证明一行差。即使 (2) 成立，概率仍可分散到任意高的宽区间内，不能据此判定高角子空间为空。

[frame]: ../../20261211-ising-c4-07-radial-comparison/commutator/spin.md
[band]: ../../20261211-ising-c4-03-even-channel/cone/band.md
