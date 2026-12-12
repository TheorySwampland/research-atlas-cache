# 从一枚固定远球向大球外传播

采用[远球投影](patch.md)、[调和积分 (4)](harmonic.md)的候选输入和 t13v [正能量谱](../../20261211-ising-kac-fold/modular/energy.md)。本页只用普通点壳与质量逆波的半空间界，**不假设**[调和端点条件](harmonic.md#判据)或[插值条件](interpolation.md#判据)。

## 结论

取 $U$ 读 $B_1$，$\|U\|_2\le1$，$D=B_{1/4}(5e_1)$。写
$$
        \varepsilon=\|E[U\mid D]\|_2,\qquad
        L=\log(1/\varepsilon),\qquad
        a(t)=\|E[U\mid\mathcal E_t]\|_2 .
$$
考虑 $0<\varepsilon<e^{-2}$；零的情形由[远球 (1)](patch.md)直接处理。任意 $0<\sigma<1$ 和任意有限 $N$ 有
$$
       \boxed{\qquad
                   a(L^\sigma)\le C_{N,\sigma}L^{-N}.
                     \qquad}                                      \tag{1}
$$
常数对全部实际切线一致。令 $Y_l$ 为固定阶的实单位球谐，还可得
$$
        \boxed{\qquad
           \left|\int_{S^2}Y_l(n)Q_{5n}(U)d\omega(n)\right|
                    \le C_{l,N}L^{-N} .
                  \qquad}                                         \tag{2}
$$
此处 $Q_x$ 是[半空间质量逆波](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)。只能逐固定 $l$ 使用 (2)，未给出所有角动量求和所需的常数控制。

## 一组磁点的同步伸缩

先选 $1<\kappa<1/\sigma$，置 $\theta=\pi/(2\kappa)$，再取 $\zeta>0$ 使 $\zeta\tan\theta<1/2$。在[远球稿 (1)](patch.md)选取有限测试时，可要求每个非恒定测试 $F$ 是一组乘积磁窗，其支撑内每个构形 $y_i=(t_i,\mathbf v_i)$ 都满足
$$
 \begin{split}
   t_1<\cdots<t_m,\qquad
   |\mathbf v_1|&<\zeta t_1,\\
   |\mathbf v_i-\mathbf v_{i-1}|&<\zeta(t_i-t_{i-1})
                                               \qquad(i\ge2).
 \end{split}                                                       \tag{3}
$$
各支撑紧含于 $D$。每个 $m$ 的这种构形在 $D^m$ 中包含非空开集，沿轴取互异点后略微加厚即可。原证明只须从一个非空开集识别解析聚点，因此把可数表限制到这里仍成立。最小时间间隙可依赖 $F$，扇区角 $\theta$ 不依赖磁点数或最终所需的逼近精度。

记 $F_s$ 是不除场单位地把该组坐标乘以 $s$，即每点 $X(y)$ 换成 $X(sy)$ 再沿原窗积分。对 $s\ge1$，
$$
            |E[U F_s]|\le C_F\exp(-c_F L/s^\kappa).                \tag{4}
$$
证明如下。在 $x_1=1$ 之后留一个固定间隔面，把 $U$ 投影到该面，范数不增。用 $A$ 表时间能量，$P$ 表切向动量。对每个固定支撑内的构形，将 $s$ 延拓到
$$
                s=1/2+w,\qquad |\arg w|<\theta .
$$
磁点间的传播是 $e^{-s(t_i-t_{i-1})A+i s(\mathbf v_i-\mathbf v_{i-1})\cdot P}$。第一段减去上述固定间隔面的时间。保留 $s=1/2$ 给的各段正时间余量，包括第一段，因 $t_1/2>2$。额外的 $w$ 部分由 $|P|\le A$ 和 (3) 成为有界全纯压缩。每个锐时磁点两侧留一小段固定的 $e^{-h A}$，夹住的点型有界，界只依赖 $h$。这是[点代表](../../20261211-conformal-locality/local/point.md)在两张间隔面间的直接应用，用两边面读数的二次范数乘壳代表的无穷范数。最后一段可在真空前任意加正阻尼。按窗积分，$E[U F_s]$ 在公共扇区有上盖 $C_F$。无需把各磁点相互独立地延拓一个很大的距离。

在 $s=1$ 附近的一个固定实段上，$F_s$ 仍支在 $D$，且二次范数有共同上盖，故上述函数在那里至多 $C_F\varepsilon$。将扇区按 $z=w^\kappa$ 送到右半平面。该实段的像内取一点 $z_0>0$，用[插值稿 (5)](interpolation.md)首步的实段到小复盘估计，在其附近固定小盘上有 $C_F\varepsilon^{c_F}$ 上盖。盘外以
$$
                 \log\left|\frac{z+z_0}{z-z_0}\right|
$$
作调和比较，除以它在小盘边界的最大值。它在虚轴和无穷远为零，在正实大 $z$ 上有 $c/z$ 的下盖。对归一有界全纯函数的对数用次调和最大原理，得 (4)。余下固定正实小段同样由比较或盘内估计给出。常数项直接用 $|EU|\le\varepsilon$。

## 逐层投影

固定 $0<\delta<1$。将 $E[U\mid\mathcal E_s]$ 按开壳分隔取成 $s<|y|<3s/2$ 内的读数，用 $2s$ 为单位，在新切线上用[远球 (1)](patch.md)取 $b=2$、精度 $\delta$。$s\ge1$ 时
$$
   a(4s)\le \delta a(s)+C_\delta
                \max_{F}g_X(2s)^{-m(F)} |E[U F_{2s}]| .            \tag{5}
$$
塔性质允许去掉与远球测试配对时的内层投影。最大值只取满足 (3) 的固定有限表。由严格滑动幂，场单位只损失 $C_F s^{\beta m(F)}$。于是对 $1\le s\le L^\sigma$，(5) 后一项至多
$C_\delta (1+L)^{b_\delta}\exp(-c_\delta L^{1-\kappa\sigma})$，
其中 $b_\delta$ 有限。最初先固定扇区，故即使所需磁阶随 $\delta$ 增加，指数 $1-\kappa\sigma$ 仍严格正。选择 $\delta$ 使 $-\sigma\log_4\delta>N$，沿四倍迭代到最后一个不超过 $L^\sigma$ 的尺度，余下按 $a$ 非增，即得 (1)。

## 球谐分量

记 $v(x)=\langle\Theta(x)U\rangle$，$q(x)=Q_x(U)$，下标 $l$ 表沿 $Y_l$ 取球面积分。二者在 $|x|>1$ 有 $\Delta q=v$。用[调和稿 (4)](harmonic.md#远端的球谐)中把 $U$ 绕原点旋转投影的同一论证，$d_l=l+1/4$ 时 $v_l(t)=O_l(t^{-3-d_l})$，$q_l(t)=O_l(t^{-1-d_l})$。故由径向常微分方程、在无穷远两支齐次解系数均为零，
$$
           q_l(5)=\frac{1}{2l+1}\int_5^\infty
                 (5^{-l-1} t^l-5^l t^{-l-1})v_l(t)t^2dt.           \tag{6}
$$
此式可直接求导验证，不需要 (2) 型调和矩消去。

在 $x$ 近 $5e_1$ 时，点应力可取为 $D$ 内有界壳代表，故 $|v|\le C\varepsilon$。用点应力与 $U$ 在间隔面上的反射半群表示，$v$ 在固定紧环 $4\le|x|\le6$ 有统一复半径和上盖。按[解析小量传播](interpolation.md#解析小量的传播)在 $|x|=5$ 各方向的小实径向段给 $C\varepsilon^c$。再对每个方向把径向间隔的正时间半群延拓到同一右半平面，如 (4) 用 $\kappa=1$，可得
$$
               |v(tn)|\le C e^{-c L/t}\quad(t\ge5).
$$
所以 (6) 中 $t\le8 L^\sigma$ 部分比任意 $L^{-N}$ 小。对 $t\ge8 L^\sigma$，先将 $U$ 条件到 $\mathcal E_{L^\sigma}$，用 $L^\sigma$ 与 $2L^\sigma$ 间开壳作代表，再作 $l$ 阶旋转平均。由角动量界，
$$
            |v_l(t)|\le C_l t^{-3}(L^\sigma/t)^{d_l}a(L^\sigma).
$$
代入 (6) 尾部，至多 $C_l L^{\sigma l} a(L^\sigma)$，由 (1) 加大 $N$ 即得 (2)。

若 $U$ 本身只含有限个预定自旋等型分量，则 $q(5n)$ 也只含这些球谐，可直接在给定方向上使用 (2)。要得到[固定磁阶插值](interpolation.md)，既需处理全部角动量，还需把逆对数提升到幂。本文未得到这两处加强。
