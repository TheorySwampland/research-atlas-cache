# 二原子时质量预解式读出的联络互项

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。使用本端[有号角带 (2)–(3)](../band.md)（Git blob 42483b4e74）、[开坐标公式 (1)–(3)](../interior.md)（fe965429ed）、06 [二原子角向 (2)](../../20261211-c4-06-exterior-response/invariant/angular.md)（f1d4795b10）及各自候选前提。特别保留有限中心窗的向量传递和 $J=MS$ 与 $M^2$ 的强对易。允许总质量无穷。只取 $B>0$、$Z=c/\lambda$ 所见的条件位置概率几乎处处恰有两个位置的分支。角测度 $d\omega$ 为 $c$ 的平方在 $\theta$ 轴上的推前，不假设它均匀。

## 结论

以 $\mathcal V$ 表 $M$ 的一阶图。设 $0<\epsilon\le1$，记
$$
       S_\epsilon=(1+\epsilon^2 M^2)^{-1},\qquad
       [u,v]_\epsilon=\Re\langle S_\epsilon^{1/2}u,
                                 S_\epsilon^{1/2}v\rangle,\qquad
       |u|_\epsilon^2=[u,u]_\epsilon
                    \qquad (u,v\in\mathcal V^*).
$$
此处的 $S_\epsilon$ 是质量预解式，$S$ 为自旋。令 $T=iC$、$\mathcal T=Tc/\lambda$，$\lambda>0,\ 0<\theta<\pi$。对实 $f\in C_c^\infty(0,\infty)$ 和 $\eta\in C_c^\infty(0,\pi)$，置
$$
     F=f(\lambda)\eta(\theta),\qquad
     X_f=\lambda^{-2} f T(\eta c),\qquad Y_f=F R_\theta .
$$
则有
$$
 \boxed{\qquad
       \lim_{\epsilon\downarrow0}[X_f,Y_f]_\epsilon
               =\tfrac12\|\eta c\|^2\int_0^\infty f(\lambda)^2
                                                \frac{d\lambda}{\lambda^4}.
        \qquad}                                                    \tag{1}
$$
这不要求 $T(\eta c)$ 是普通向量。若它在某个开角段上恒零，(1) 迫使 $d\omega$ 在该段为零。08 [二位置 (9)](../../20261211-ising-c4-08-even-spectrum/crest/binary.md#共同谱给出一个常数)（Git blob f174be639d）已在 $Td$ 及两份高质量余项均有普通代表的条件下得到同一常数。此处以质量预解式取极限，未用该稿的额外条件 (1)。

任取离零有界开区间 $I$。沿用角带稿的 $K=-2MS/(1+M^2)$、$E$，写
$$
      A_I(R)=R\|\mathbf1_{\{K/R\in I\}}E\|_{\mathcal V}^2 .
$$
对任意开坐标光滑紧窗 $\chi$，常数可依赖窗、区间及模型，有
$$
 \boxed{\quad
   |\chi\mathcal T|_\epsilon+|\chi R_\lambda|_\epsilon+
   |\chi R_\theta|_\epsilon\lesssim 1+\sqrt{A_I(1/\epsilon)} .
      \quad}                                                       \tag{2}
$$
因而如有一个区间的 $\liminf_{R\to\infty} A_I(R)$ 有限，则三份系数局部均为普通 Hilbert 向量，$T(\eta c)$ 是普通角向量，$FZ$ 同时在 $M^2$ 和 $J$ 的算子域。(1) 此时是通常实内积的等式。若只知 $A_I(R)=o(\log^2 R)$，则 (2) 只给 $o(\log(1/\epsilon))$。本页未由此推出普通范数有限。

## 预解式与乘子

对固定实光滑的有限读数乘子 $P$，以及光滑紧支于正长度的乘子，有
$$
     |Pu|_\epsilon\le C_P|u|_\epsilon,\qquad
     \big|[Pu,v]_\epsilon-[u,Pv]_\epsilon\big|
                    \le C_P\epsilon |u|_\epsilon |v|_\epsilon .     \tag{3}
$$
第一式为互补平方根的乘子界在 $\|z\|^2+\epsilon^2\|Mz\|^2$ 中的对偶。第二式用 [02 质量型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)（117ab71c6d）、07 [光滑读数](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)及 08 [长度乘子 (4)–(5)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)。对角有
$$
       |\langle z,i[M^2,P]z\rangle|
                          \le C_P\|Mz\|\,\|z\| .
$$
故 $S_\epsilon^{1/2}[M^2,P]S_\epsilon^{1/2}$ 的有界型范数为 $O_P(1/\epsilon)$。用预解式恒等式
$P S_\epsilon-S_\epsilon P=\epsilon^2 S_\epsilon[M^2,P]S_\epsilon$
即得 (3)。可先对普通向量计算，再由图对偶连续性延伸。另对每个固定 $u\in\mathcal V^*$，有 $\epsilon |u|_\epsilon\to0$，由质量谱的支配收敛。

## 从一枚角带控制两相位

置 $R=1/\epsilon$、$b_\epsilon=1+\sqrt{A_I(R)}$。对任意固定紧窗，
$$
                     |\chi H_\pm|_\epsilon\lesssim b_\epsilon .       \tag{4}
$$
这里 $H_\pm$ 为开坐标稿 (3) 的两枚系数。具体用[角带稿 (2)](../band.md#变换一次频率)，在与 $I$ 同号的位置 $x_i$ 上先将窗限在 $x_i\in I/a$，$a>0$ 固定。选 $\phi$ 光滑紧支于 $I/a$，在所需位置投影上为一。令 $v=aR$，积分中的 $|s|>v/2$ 部分按该稿在 $D_v^{-1}$ 范数下迅降，$D_v=(1+M^2/v^2)^{1/2}$。主向量范数至多 $\sqrt a\,\|\phi\|_\infty \sqrt{A_I(R)}$。在其余积分中按开坐标稿 (3) 展开，用 $e^{ivx_i}\chi\zeta$ 测试，其中 $\|D_v\zeta\|\le1$。由二次共轭及固定窗的乘子界，测试的 $D_v$ 范数一致有界。坐标相位在较大盒用光滑读数实现，梯度平方至多 $C v^2$。同号 $H_i$ 主项给 $\langle\chi\zeta,H_i\rangle$，异号主项为零。去尾造成的各阶迅降足以吸收 $\|\zeta\|_{\mathcal V}=O(v)$。$G_\pm$ 项多一份 $1/(v+s)$，其系数连同一阶坐标导数在剥去显式 $v$ 相位后均为 $O(1/v)$，故配对至多 $C v^{-1}|\chi_1 G_\pm|_{1/v}=o(1)$，$\chi_1$ 为稍大的固定窗。取上确界即得同号的 (4)，因 $|\,\cdot\,|_{1/v}$ 与 $|\,\cdot\,|_\epsilon$ 按固定 $a$ 可比。有限多个 $I/a$ 覆盖紧片的位置投影。横反射交换两枚 $H$，并保持质量，故另一号同样成立。

由开坐标稿 (3) 相加及解线性方程，
$$
     R_\theta-\mathcal T/\lambda=(H_++H_-)/(2\lambda),\qquad
     R_\lambda+\cot\theta\,\mathcal T
                 =\text{两枚 } H_i\text{ 的局部光滑线性组合}.
$$
故 $|Y_f-X_f|_\epsilon\lesssim b_\epsilon$。要分离 $X_f$，将用到强对易。

## 跨两个算子的配对

以 $L_F=M^2(FZ)$、$J_F=J(FZ)$ 记两份图对偶。取 $G=\theta F$，$\Theta$ 为局部等于 $\theta$ 的固定实读数乘子。由[局部向量公式](../interior.md#局部向量公式)，
$$
 \begin{aligned}
     L_F &= L_F^0-2 X_{f'},\qquad
                L_F^0=(-F_{\lambda\lambda}+2 F_\lambda/\lambda)Z,\\
     L_G &=\Theta L_F,\qquad
     J_G=\Theta J_F+D_F+Y_f,\qquad
                D_F=(F_\lambda-F/\lambda)Z .
 \end{aligned}                                                       \tag{5}
$$
若需多个读数盒，在稍大的紧片用光滑单位分解拼合 $\Theta$ 即可。由 $M,J$ 联合谱截断及 $\mathcal V^*$ 中收敛，
$$
                  [L_F,J_G]_\epsilon=[J_F,L_G]_\epsilon .
$$
两槽均为图对偶，不能直接将 $\epsilon$ 设为零。代 (5) 并用 (3)，得
$$
         |[L_F,D_F+Y_f]_\epsilon|
                     \le C\epsilon |L_F|_\epsilon |J_F|_\epsilon .  \tag{6}
$$
$D_F,L_F^0$ 是 $\mathcal V$ 中的固定向量，故同任一固定图对偶的预解式配对一致有界，且收敛到相应的图配对。又 $\epsilon |J_F|_\epsilon=o(1)$，由 (6) 及 (4) 即得
$$
          |[X_{f'},X_f]_\epsilon|
                   \lesssim 1+b_\epsilon |X_{f'}|_\epsilon .         \tag{7}
$$

## 伸缩与普通范数

固定非零实 $f_0\in C_c^\infty(0,\infty)$，置 $N_\epsilon=|X_{f_0}|_\epsilon$。对每个固定径向窗 $f$，有 $|X_f|_\epsilon\lesssim_f N_\epsilon$。事实上对 $a>0$，
$$
      f_a(\lambda)=f(\lambda/a),\qquad
      X_{f_a}=a^{-3/2}\mathcal U_a X_f,\qquad
      |X_{f_a}|_\epsilon^2=a^{-3}|X_f|_{\epsilon/a}^2 .              \tag{8}
$$
中式由长度坐标的 $\mathcal U_a u(\lambda)=a^{-1/2}u(\lambda/a)$ 直接给出，末式用质量协变。对固定 $a$ 两尺度范数可比。把 $f_0$ 非零的一段伸缩有限次即可覆盖 $f$ 支撑，分片除以相应的 $(f_0)_a$，由 (3) 即得所述界。

固定 $a>1$，令
$$
      p(\lambda)=\int_0^\lambda
          \big(f_0(t)^2-a^{-1} f_0(t/a)^2\big)\,dt .
$$
这是正半轴紧窗。取 $\rho$ 为实光滑紧窗，在 $p,f_0,(f_0)_a$ 支撑的邻域为一。将 (7) 用于 $p\pm\rho$，相减得
$$
   \big|[X_{p'},X_\rho]_\epsilon+[X_{\rho'},X_p]_\epsilon\big|
                     \lesssim 1+b_\epsilon N_\epsilon .
$$
第二项因支撑分离，由 (3) 插入分离截断后为 $O(\epsilon N_\epsilon^2)$。第一项用 $p'$ 的显式式子，按 (3) 移一份 $f_0$ 或 $(f_0)_a$ 到第二槽。因此
$$
 \begin{aligned}
    N_\epsilon^2-a^{-1}|X_{(f_0)_a}|_\epsilon^2
           &\lesssim 1+b_\epsilon N_\epsilon+\epsilon N_\epsilon^2,\\
    N_\epsilon^2-a^{-1}|X_{(f_0)_a}|_\epsilon^2
           &\ge(1-a^{-2}) N_\epsilon^2 .
 \end{aligned}
$$
末行用 (8) 及 $|X|_{\epsilon/a}\le a |X|_\epsilon$。吸收小项得 $N_\epsilon\lesssim b_\epsilon$。取 $f_0,\eta$ 在所需紧片上为一，乘回其余光滑系数，结合 (4) 后的线性关系，得 (2)。

若 $b_\epsilon$ 沿列有界，质量谱单调收敛给各局部系数的普通代表。用任一非零径向窗在 $X_f$ 的普通代表上作径向测试，即知 $T(\eta c)$ 在普通角空间，先对 $\mathcal V_A$ 测试张量验证即可。由 (5) 和局部稿的 $J$ 式，$L_F,J_F$ 均为普通向量。经联合谱截断即识别为算子作用。

## 精确互项

因 $I$ 离零，$E\in\mathcal V$ 已给 $\epsilon b_\epsilon^2\to0$。由 (2)、(5) 及开坐标公式，(6) 右端趋于零。又 $T(\eta c)$ 与各乘子循环角向量的配对为零，由角方程的实结构和对易性给出。对任意实开坐标紧窗 $H$，有
$$
   \Re\langle HZ,Y_f\rangle=0 .
$$
确实用 06 [角向 (2)](../../20261211-c4-06-exterior-response/invariant/angular.md#质量与转动的压缩) 计算 $\langle HZ,J_G\rangle-\langle\Theta HZ,J_F\rangle$，得到
$$
   -\tfrac12\int (H_\lambda F-H F_\lambda)
                         \frac{d\lambda}{\lambda^2}d\omega
                     =\langle HZ,D_F\rangle ,
$$
按 (5) 即得。此处不对角测度求导。因此 (6) 左侧展开后给
$$
       \lim_{\epsilon\downarrow0}[X_{f'},Y_f]_\epsilon
          =\tfrac12\langle L_F^0,D_F\rangle
          =\|\eta c\|^2\int_0^\infty f^2\,\frac{d\lambda}{\lambda^5}.
                                                                    \tag{9}
$$
末式置 $u=f/\lambda$，对 $\tfrac12\int(-u''+2u/\lambda^2)u'\,d\lambda$ 分部。

记 $Q_\epsilon(f)=[X_f,Y_f]_\epsilon$。仍以 $f_0=f$ 取上节的 $p,\rho$。极化 (9)，再按 (3) 移槽，所有误差均为 $O(\epsilon b_\epsilon^2)=o(1)$。于是
$$
 \begin{aligned}
     Q_\epsilon(f)-a^{-1}Q_\epsilon(f_a)
        &\longrightarrow 2\|\eta c\|^2\int p(\lambda)
                                                 \frac{d\lambda}{\lambda^5}\\
        &=\frac{1-a^{-4}}2\|\eta c\|^2
                             \int f(\lambda)^2\frac{d\lambda}{\lambda^4}.
 \end{aligned}
$$
$R_\theta$ 与 $\lambda^{-1}\mathcal T$ 齐次性相同，由伸缩作用于局部稿 (1) 的 $\partial_\theta F$ 项即得。故 $Y_{f_a}=a^{-3/2}\mathcal U_a Y_f$，左边为 $Q_\epsilon(f)-a^{-4}Q_{\epsilon/a}(f)$。将此差按 $\epsilon/a^j$ 迭代，余项趋零，因为固定两份图对偶总给 $Q_t(f)=O_f(t^{-2})$。极限误差的上盖乘几何级数 $\sum_{j\ge0}a^{-4j}$，因此得到 (1)。

还可保留误差。在 (1) 中，差的绝对值至多 $C_{f,\eta,I}\epsilon b_\epsilon^2$。事实上对固定的开坐标紧支波 $u=HZ$ 及图对偶 $v$，有
$$
    \left|[u,v]_t-\Re\langle u,v\rangle\right|
            \le t\|M u\|\,|v|_t ,
$$
由质量谱上 $t^2 m^2/(1+t^2m^2)^{1/2}\le t m$ 即得。因此在 $t=\epsilon$ 时 (9) 的误差与极化后的移槽误差均为 $O(\epsilon b_\epsilon^2)$。在 $t=\epsilon/a^j$ 时，各固定局部系数满足 $|v|_t\le a^j|v|_\epsilon$，故同样计算所得误差至多 $C a^j\epsilon b_\epsilon^2$。乘 $a^{-4j}$ 求和即得。

**状态。** (1) 在全部二原子分支成立，(2) 将有号角带的能量控制传给完整局部系数。两者尚未排除 $B>0$，也未推出 Comparator C。
