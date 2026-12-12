# 整个远楔单位球上的推进与反射

本页使用 c4-07 [两楔条带 (1)–(7)](../../../20261211-ising-c4-07-radial-comparison/bending/strip.md)的两边交换方法及[零能稿 (1)](../../../20261211-ising-c4-07-radial-comparison/pole/soft.md)的局域算子条件。另用主端[远区时间平移 (1)、(4)](../../shell/ground/remote.md)和 t16x [楔半圈 (1)–(3)](../../../20261211-ising-kac-fold/modular/wedge.md)及这些候选输入。固定一枚实际切线。与仅测试应力不同，这里在整个远楔代数单位球取上确界，不要求预先给每一测试提供推进导数或有限能量图。**须有算子型的交换和两份型的接近**，只控制真空向量不能替代。

## 输入及几何

实坐标为 $(t,x,y)$，$A$ 为物理能量，$E=1+A$，$T(p)$ 为实平移，$\tau_p=\operatorname{Ad}T(p)$。$U_s$ 为纵向快度 $s$ 的推进酉，$\alpha_s=\operatorname{Ad}U_s$，$J$ 为右楔模共轭。记 $W_\pm(L)=\{\pm x>|t|+L\}$，$\mathcal W_\pm(L)$ 为相应的平移楔代数。$C^\sharp=J C^*J$，对自伴 $C$ 是楔反射，几何上 $j(t,x,y)=(-t,-x,y)$。因 $J U_s J=U_s$，有 $(\alpha_s C)^\sharp=\alpha_s(C^\sharp)$。以下只需 $L\ge2$。

令 $n\to\infty$，取支在固定紧平移段的光滑型族 $B_{n,p}^\pm$；也允许在 $t,x$ 两变量上积分，$p_y=0$。采用
$$
            z_n=\int T(p) B_{n,p}^+\Omega\,dp,
                  \qquad \omega_n(C)=\langle z_n,C z_n\rangle .
$$
例如可取 $B_{n,p}^\pm=B_n^\pm(h_p)$，$h_p$ 为固定的紧支光滑涂抹。需要以下条件，允许全部常数依此固定涂抹。

1. 某个固定整数 $m$ 使 $\|E^{-m}B_{n,p}^\pm E^{-m}\|\le M_n<\infty$，允许 $M_n$ 发散任意快。两者之差在同一型范数至多 $\delta_n\to0$。对同一 $m$ 有 $\|E^{-m}B_{n,p}^\pm\Omega\|\le C$ 一致。两份积分向量 $z_n^\pm=\int T(p) B_{n,p}^\pm\Omega\,dp$ 的 $E^m$ 图范数有共同上盖。只用差的负图可比性，$\|E^{-m}(z_n^+-z_n^-)\|\le C\delta_n$。这些条件在条带稿中由固定平移涂抹与分部积分给出。
2. 对平移光滑的有界局域元 $D$，若支撑严格含于 $W_\pm(0)$，有 $B_{n,p}^\pm D\Omega=D B_{n,p}^\pm\Omega$，按 $E^m$ 图对偶解释。只须此式对有界菱形局域元的小平移卷积成立。与一批应力测试对易本身不在这里代替全部局域对易。
3. 主端[远区平移 (3)](../../shell/ground/remote.md)适用。即 $\sup_n\|z_n\|<\infty$，对某个 $0<\epsilon\le1$ 有
    $$
       \limsup_n \int_{|y|>L} |D_y z_n|^2d\mu\le C L^{-\epsilon},
          \qquad
       \limsup_n \sup_{|s|\le a}\|(U_s-1) z_n\|\le C a\quad(0<a<1/8).
    $$
    这里首式中的 $y$ 代表整张标记平面的二维坐标。若涂抹参数有横向位移，再要求横向推进亦有相同模，以使用全空间平移上盖；仅有纵向参数时也可用沿纵向和时间磨光并另以任意小的横向卷积作最后逼近。下文为方便直接用两个方向的模。

## 一步结论

存在 $c>0$，使
$$
 \boxed{\begin{split}
   \limsup_n\sup_{\substack{C\in\mathcal W_+(L),\ \|C\|\le1\\ |s|\le1}}
       \left(|\omega_n(\alpha_s C)-\omega_n(C)|
             +|\omega_n(\alpha_s C^\sharp)-\omega_n(C)|\right)
                     \le C_0 L^{-c}.
 \end{split}}                                                        \tag{1}
$$
负楔同样成立。任何固定有限组满足上述输入的波之间可作复极化，作用于两槽的平移和快度仍是同一个。结论在对算子单位球取上确界后才送 $n$ 趋无穷。下文还给[增长窗口](interval.md)上的结论。

## 先磨平测试的实平移

取 $C$ 为右移楔内严格局域的自伴收缩。令 $C_D=\int \phi_D(p)\tau_p(C)\,dp$，$\phi_D$ 为固定实非负光滑概率核，支在欧氏大小 $D=L^{\epsilon/4}$ 的球内，按维数缩放。$L$ 充分大时 $C_D$ 仍严格位于右楔。若 $C$ 先在某一个楔内菱形中，则这份卷积可放入同一楔内一个更大的有界菱形内。事实上任一严格含于右楔的紧集可被同楔内部的有界菱形包含，取充分远的纵向中心及略小于其纵坐标的半径即可。

记 $C_{D,s}=\alpha_s C_D$。对任意固定 $p$ 紧集，
$$
 \begin{aligned}
     \|E^m C_{D,s} E^{-m}\|+
         \|E^m C_{D,s}^\sharp E^{-m}\|&\le C e^{b|s|},\\
     \|E^m(\tau_p C_{D,s}-C_{D,s}) E^{-m}\|
                      &\le C D^{-1}e^{b|s|}.
 \end{aligned}                                                        \tag{2}
$$
第二式也适用于 $\sharp$。上盖与 $C$ 的原始几何直径和距原点的距离无关。确实在 $\alpha_s C$ 上，平移卷积核只是原来的核经 $\Lambda_{-s}$ 换元。时间导数 $j$ 次的一次范数至多 $C_j D^{-j}e^{j|s|}$，再作固定平移差额外付 $C D^{-1}e^{|s|}$。用 $A$ 的至多 $m$ 次对易子逐级展开即可。下文不对 $C$ 的空间坐标乘以任何正幂。

由[远区平移 (4)](../../shell/ground/remote.md)，对 $|s|\le2$，
$$
  \limsup_n\sup_{C,|s|\le2}
               |\omega_n(C_{D,s})-\omega_n(\alpha_s C)|
                  \le C (D L^{-\epsilon})^{1/3}
                  \le C L^{-\epsilon/4}.                            \tag{3}
$$
确实原区域经快度 $s$ 后，纵楔余量至少 $e^{-|s|}L$，所用平移至多 $C D$。同理可撤去反射一侧的卷积。此处给 $\alpha_s C$ 使用远区平移上盖，状态仍是原来的 $z_n$。不需要对经过变换的状态另加远能量假设。

## 条带的两边

在 $0\le\operatorname{Im}w\le\pi$ 取
$$
        H_n(w)=\int\langle z_n,T(p)B_{n,p}^+ U_w C_D\Omega\rangle\,dp .
$$
模半圈给 $U_{s+i\pi} C_D\Omega=C_{D,s}^\sharp\Omega$。在整个条带内，向量属于 $E^m$ 图，范数至多 $C e^{b|s|}$。理由同[两楔条带稿的两条实边](../../../20261211-ising-c4-07-radial-comparison/bending/strip.md#两条实边)：分解 $E^m$ 为时间导数的有限和，平移微分后的局域元仍有楔半圈，或先截能带再用高斯因子和三线定理。故 $H_n$ 在开带全纯，闭带连续，粗增长至多 $C M_n e^{b|s|}$。

在底边用右楔交换，
$$
 \begin{split}
   H_n(s)&=\int\langle z_n,T(p) C_{D,s} B_{n,p}^+\Omega\rangle dp\\
          &=\omega_n(C_{D,s})+O(D^{-1}e^{b|s|}).
 \end{split}
$$
第二步只把 $\tau_p C_{D,s}-C_{D,s}$ 移至 $z_n$ 槽，按 (2) 作用在图中，再配真空负图。顶边先把 $B_{n,p}^+$ 换为 $B_{n,p}^-$，代价 $C\delta_n e^{b|s|}$，因为 $C_{D,s}^\sharp\Omega$ 和 $z_n$ 的相应图有上盖。再用左楔交换并撤去平移差，末尾仍以真空负图上盖将 $z_n^-$ 换回 $z_n$，得到
$$
     \begin{split}
        H_n(s)&=\omega_n(C_{D,s})+O(\eta e^{b|s|}),\\
        H_n(s+i\pi)&=\omega_n(C_{D,s}^\sharp)+O(\eta e^{b|s|}),
                      \qquad \eta=D^{-1}+\delta_n .
     \end{split}                                                       \tag{4}
$$
这里的常数 $b$ 可在前后增大固定倍。主项均为实数，且由 $\|z_n\|^2$ 上盖。没有对 $B_{n,p}^+ C_D\Omega$ 直接以 $M_n$ 支付最终误差。

## 不对远楔算子取推进导数

对任意实 $s_0$，在三线定理中使用 $e^{(w-s_0)^2}H_n(w)$。粗增长仅用于固定 $n$ 时消掉无穷远，边界用 (4)。得到
$$
                |H_n(s+i\theta)|\le C(1+\eta e^{b|s|})
                         \quad (0\le\theta\le\pi).                  \tag{5}
$$
若 $\eta$ 小，取 $S=(2b+2)^{-1}\log(1/\eta)$。在 $|s|\le S$ 的矩形上函数有绝对常数上盖，上下两边虚部至多 $C\sqrt\eta$。在 $|s|\le S/2$ 因而
$$
             |\operatorname{Im} H_n(s+i\theta)|
                                \le C(\sqrt\eta+e^{-S/4})=:q .       \tag{6}
$$
可用 $C\sqrt\eta+C'\cosh(s/2)\cos((\theta-\pi/2)/2)/\cosh(S/2)$ 作正负两侧的调和上盖。假设 $S>12$。中线 $\theta=\pi/2$ 上实部在 $|s|\le2$ 的振荡至多 $C q$，由虚部的内梯度估计及 Cauchy–Riemann 方程。对 $-2\le a<b'\le2$，矩形围道积分再给
$$
    \left|\int_a^{b'}\big[
           \operatorname{Re}H_n(s+i\theta)-\operatorname{Re}H_n(s+i\pi/2)
                      \big]\,ds\right|\le 2\pi q
                   \qquad (\theta=0,\pi).                          \tag{7}
$$
故长度 $l<1$ 的边界平均与同一个实常数相差 $O(q/l+q)$。

边上主项的一致连续性只需移动**真空波**。对 $|a-b'|\le l$，
$$
         |\omega_n(C_{D,a})-\omega_n(C_{D,b'})|
                \le 2\|z_n\|\sup_{|s|\le l}\|(U_s-1)z_n\| .
$$
反射边同理。因而先固定 $L$，只看 $n$ 足够大使 $\delta_n\le D^{-1}$。在 (5)–(7) 可统一取 $\eta=2D^{-1}$。取 $l=\sqrt q$，按输入 3 送 $n$ 到无穷后，每个 $|s|\le1$ 的两边主项都在同一个常数的 $O(\sqrt q)$ 内。由 (3) 即得 (1)。有限的较小 $L$ 用平凡上盖。负楔由反射回正楔及 (1) 的两项三角不等式处理。

整个楔的局域自伴收缩强稠密于楔代数自伴单位球，因有界内菱形生成整个楔，且各有限个支撑可纳入共同的内菱形。上盖对每个 $n$ 的单位球都使用同一误差和同一推进模，故可以先取这个强极限，再取 $n$ 上极限。一般复算子拆成实虚两份；$C\mapsto C^\sharp$ 是复线性的反乘法。若两份向量的输入为不同固定涂抹，只需对它们的四种固定线性组合使用结论，按极化得到矩阵元的相同误差。若只有固定窗口内的共同推进、平移连续模而未给幂次，(3)、(7) 仍可用依次取极限的方式给定性收敛，此处主要保留有幂次的版本。
