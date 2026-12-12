# 仿射转动使两个投影都不可缺少

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 接[投影稿 (1)–(10)](projection.md)，采用 05 端[单点标架 (5) 前的刚体式][frame]、[有限余项 (1)–(3)][defect]、[标量判据 (1)、(6)–(8)][scalar]及其候选前提。这里的 $B(f)$ 是两份逆波相加后的真实面向量。$D(k)$ 是 05 端的有限余项，$P_k=J_kJ_k^*$ 为整个翻号偶梯度在动量 $k$ 的投影。$D^\parallel=P_k D$，$D^\perp=(1-P_k)D$。水平平移记为 $\tau_x$，实导数 $\partial_i$ 是反自伴的，作用在平移谱上为 $ik_i$。

## 结论

对任意实际切线，下列各项等价。

1. $X$ 整场有尺度律。
2. $D^\parallel(k)=0$ 对几乎所有 $k$ 成立。
3. $D^\perp(k)=0$ 对几乎所有 $k$ 成立。

第二项等价性已由[投影稿 (3)](projection.md)、$D$ 连续和[标量判据 (1)][scalar]给出。这里的新方向是第三项推出第二项。梯度外的部分消失时，普通的 $L^2$ 向量 $B$ 继承一个标量转动式，但它的能量密度在水平零动量又必须为零，两者合起来只能留下零向量。前两节只依赖欧氏能量与刚体通量。由 $D=0$ 到整场尺度律时才借用 05 端标量判据中的实时间极端波输入。

## 刚体转动的自伴性

真面正时间生成元为 $A$，$u_F=E[F\mid\xi]$。记 $K_i=L_{z_i}$ 为法向速度 $z_i$ 的仿射通量，取 $L_1=A$ 的符号。取 $\mathcal D$ 为有界光滑正高度紧支磁柱函数的预测的复线性张成，柱函数用光滑体窗和有界各阶导数的光滑函数。此域稠密，见[边界通量][flux]。由该稿的法向对称性及刚体式，在 $\mathcal D$ 上 $K_i$ 对称，并有
$$
    \frac d{d\theta}u_{F_\theta}=-K_i u_{F_\theta},\qquad
       K_i e^{-sA}u=e^{-sA}K_i u+s\partial_i e^{-sA}u .           \tag{1}
$$
$F_\theta$ 表将原支撑按速度 $(v_3,v_i)=(z_i,-t)$ 旋转，$\theta$ 在保持正高度的零点小区间内。第一式有二次强导数，因为磁柱函数的光滑体窗转动及其导数有固定高矩。第二式由在高度平移后取同一速度即得。这里无需先为高次切向速度选择闭包。

给出 $\mathcal D$ 是图核的验证。$K_i$ 为实对称算子，先取一个自伴延拓 $T$。这样的延拓存在，因为复共轭在两个缺陷空间之间反酉，故可在两者之间取酉识别补全 Cayley 变换。若限制在翻号偶部，复共轭与转动仍保持该子空间。对每个 $u=u_F$，在 $T$ 的任一有界谱带投影 (1) 的第一式并解常系数方程，即得 $u_{F_\theta}=e^{-\theta T}u$，按两端的正、负小角可知 $u$ 具有这一范围内的指数谱矩。若 $\psi$ 消去 $(K_i\pm i)\mathcal D$，则 $g(\theta)=(\psi,u_{F_\theta})$ 满足 $g'=\pm i g$。由刚才的谱指数矩，此式延拓到一条含整根虚轴的竖带，而 $g$ 在虚轴上受 $\|\psi\|\|u\|$ 上盖。非零初值不可能在虚轴两端有界，故 $\psi$ 与所有 $\mathcal D$ 正交。两个缺陷空间都为零。因此 $K_i$ 本质自伴，下文仍用同名记闭包。

[05 标架稿的刚体式][frame]对 $U_h(f)$ 给
$$
              K_i U_h(f)=A U_h(x_i f)+h\partial_i U_h(f).
$$
也可先在 $\mathcal D$ 上测试，将对称转动移到正高度壳，等号右边是二次向量，再由上述图核识别。位移点坐标的导数与 $\partial_i$ 均按移动支撑计。对每个多项式 $p$，将 $U_h$ 换成 $p(\mathsf M^2)U_h$ 后仍成立。事实上对点插入，右边为 $(h\partial_i-x_i\partial_h)U_h$，它与 $\partial_h^2+\Delta_x$ 对易，先在 $\mathcal D$ 测试上微分再按图核恢复即可。取 $h>0$，按[05 余项稿 (3) 前的谱逼近][defect]，用多项式在 $\operatorname{Dom} A$ 逼近 $q_h(f)=\mathsf M^{-2}U_h(f)$ 和 $q_h(x_i f)$。该稿的图权 $1+\lambda$ 此处换成 $1+\lambda^2$，正高度的指数余量支付无穷端，小端仍由二维的 $1/|k|$ 局部可积支付。两个窗可用谱测度之和作同一逼近。$\|\partial_i u\|\le\|Au\|$。因此
$$
             K_i q_h(f)=A q_h(x_i f)+h\partial_i q_h(f).
                                                                    \tag{2}
$$
这里及下文先取紧支光滑窗。$h\|\partial_i q_h(f)\|\to0$，因为其平方去掉 $h^2$ 后由[质量谱][mass]上盖于 $C_f(1+|\log h|)$。

## 普通真面向量上的转动式

设 $D^\perp=0$ 几乎处处。由[投影稿 (4)](projection.md)、[05 余项 (2)][defect]，在 $L^2_y(\mathcal H_0)$ 中有
$$
              \nabla B(f)
                 =2\lim_{h\downarrow0}[\nabla q_h(f)-fQ_h].
                                                                    \tag{3}
$$
$\nabla$ 是真面物理梯度，$Q_h$ 是位于单点能量空间的二次法向势，$fQ_h$ 表截面 $y\mapsto f(y)Q_h$。位置权的一次矩可用[05 标量稿 (7)][scalar]中 $G=1$ 的版本。准确地说，对 $u\in\mathcal D$，$v\in\operatorname{Dom}\sqrt A$，
$$
          (v,K_i u)=\int (\nabla v(y),y_i\nabla u(y))\,d^2y .
$$
$\|y_i\nabla u(y)\|$ 在 $y$ 上平方可积，由[平方标定 (8)][square]的六次远尾。等式可先在正高度预测上按法向能量定义及截断成立，再以能量图稠密性延拓第一槽。常权版本同理。将 (3) 对 $f,x_i f$ 各用一次，主项中的 $y_i f(y)Q_h$ 精确相消，得到
$$
 \begin{aligned}
     (B(f),K_i u)-(B(x_i f),A u)
         &=2\lim_{h\downarrow0}
                   [(q_h(f),K_i u)-(q_h(x_i f),A u)]\\
         &=0 .
 \end{aligned}                                                      \tag{4}
$$
末式由 (2)。这里不需要 $q_h(f)$ 有二次极限。对 $e^{-sA}u$ 用 (4)，因仍由正高度磁柱函数给出，代入 (1)。移过 $\partial_i$ 时反号。最后由图核性，$e^{-sA}B(f)$ 位于 $K_i$ 的域，且
$$
            K_i e^{-sA}B(f)=A e^{-sA}B(x_i f)
                                      +s\partial_i e^{-sA}B(f).
                                                                    \tag{5}
$$
当 $s>0$，右侧是关于 $f,x_i f$ 的有界二次映射，故也允许 Schwartz 面窗。

令
$$
       C_u(k)=(B(k),e^{-u\Lambda_k} B(k))_k,\qquad
       W_u(k)=(B(k),\Lambda_k e^{-u\Lambda_k} B(k))_k ,
                  \qquad u>0 .
$$
两者非负，由[投影稿 (1)](projection.md)，有 $C_u(k)\le C$、$W_u(k)\le C|k|$。在 (5) 及其对另一窗 $g$、高度 $t>0$ 的式子中用 $K_i$ 的对称性。记 $u=s+t$，$f_*(k)=\widehat f(-k)$。位置乘法给 $-i\partial_{k_i} f_*$，实空间导数 $\partial_i$ 给 $ik_i f_*$。恰有
$$
       \int \partial_{k_i}(\bar f_*g_*)W_u\,d^2k
                       =u\int k_i\bar f_*g_* C_u\,d^2k .
$$
测试积含全部光滑紧支函数。故
$$
                         \nabla_k W_u=-u k C_u .                    \tag{6}
$$
$W_u$ 有局部 Lipschitz 版本，在原点为零。几乎每条径向半直线上，它从零开始非增，因 (6) 与极坐标换元在任一离零环带给出沿半径的弱导数 $-u|k|C_u$。非负性使 $W_u$ 恒零。$\Lambda_k\ge|k|$ 于是给 $B(k)=0$ 几乎处处。按[投影稿 (3)](projection.md)和 $D$ 的连续性，$D(k)=0$ 处处，按[标量判据 (1)][scalar]得尺度律。反向由分离迹为零即得。

## 在非定常测度下的两个严格常数

令 $m$ 是[05 非定常平均][average]的伸缩不变正测度，$\int b_X(1)\,dm(X)=1$。允许总质量无穷。以 $g$ 为另一枚实光滑紧支面窗。存在常数 $c_\parallel,c_\perp,c_B$，三者均严格正且有限，使
$$
 \begin{aligned}
       \int\|D_X^\parallel(k)\|^2\,dm(X)&=c_\parallel |k|,\\
       \int\|D_X^\perp(k)\|^2\,dm(X)&=c_\perp |k|,\\
       \int\langle B_X(f),B_X(g)\rangle\,dm(X)&=c_B\langle f,g\rangle,\\
       \int\langle B_X(f),A B_X(g)\rangle\,dm(X)
                  &=4c_\parallel
                         \int |k|\overline{\widehat f(k)}\widehat g(k)
                                                 \frac{d^2k}{(2\pi)^2}.
 \end{aligned}                                                      \tag{7}
$$
含 $A$ 的内积按型理解。前三个常数还有 $c_B\le4 c_\parallel$。第三式是二次型恒等式，未断言 $B_X$ 是高斯随机场。

证明。按[05 余项稿 (5)][defect]的换元，$\|D_{X_{[s]}}(k)\|^2=s\|D_X(k/s)\|^2$，两个投影分量也有同样的等式，因为 $J_k$ 按平移积分定义，单位变化保持闭梯度像。$B$ 的纤维范数平方没有 $s$ 因子。可测性用[逆时间谱稿 (8) 之前](spectrum.md)相同的磁多项式投影，$D^\parallel$ 又可从 $B$ 的谱半次幂恢复，$\|D\|^2$ 从[05 单点标架][frame]的有限高度 Gram 配对取限。紧支磁柱的可数稠密组可在所有纤维共用，理由是[动量稿 (3)](momentum.md)的局部二次上盖。由[投影稿 (5)](projection.md)与 $\int \mathfrak a(1/|k|)^2dm\le C_\delta$ 得有限性。伸缩、旋转和谱反演给 (7) 的形式。若其中任何一份平方平均为零，按非负性和 Fubini，几乎每一条切线上相应投影几乎处处为零。前两节及 (3) 的单动量等价迫使这些切线都有尺度律，违背 $\int b_X(1)dm=1$。末个比较由 (1) 的定义和 $\Lambda_k\ge|k|$ 得出。

特别对分离的 $f,g$，另有
$$
 \boxed{\quad
    \int dm(X)\lim_{a\downarrow0}
       \langle H_{a,X}(f),A H_{a,X}(g)\rangle
                =\frac{2c_\perp}{\pi}
                       \iint\frac{f(x)g(y)}{|x-y|^3}\,d^2x\,d^2y .
 \quad}                                                            \tag{8}
$$
$H_a$ 取[逆时间谱稿](spectrum.md)的环带原函数。未加 $A$ 的相应式在该稿 (2)，这两式测不同的量。证 (8) 时，按[投影稿 (10)](projection.md)先扣掉 $4\langle q_a(f),A q_a(g)\rangle$。被扣项在动量 $k$ 的密度为 $4\|T(k,a)\|^2$，可以再减 $4\|Q_a\|^2$，因为 $\langle f,g\rangle=0$。该差逐点趋零，绝对值有 $C|k|\mathfrak a(1/|k|)^2$ 的共同上盖。$a|k|\le1$ 用该稿 (8) 前的质量积分估计，其余情形用 $\|T(k,a)\|\le\|Q_a\|$ 和 $\|Q_a\|^2\le C a^{-1}\mathfrak a(a)^2$。因而在 $L^1(m)$ 中所得极限的 Fourier 密度为 $-4c_\perp |k|$，这里指先有 $L^1(m)$ 极限再积分。用
$$
        |k|=(2\sqrt\pi)^{-1}
                      \int_0^\infty(1-e^{-t|k|^2})\,\frac{dt}{t^{3/2}}
$$
及平面热核，得到离原点的逆 Fourier 核 $-1/(2\pi|x|^3)$，正好给 (8)。

**范围**　(7)、(8) 的严格性以 05 标量判据的极端波论证为条件。其文件对象为 657f2be7f2de，另用 05 单点标架 6751e1b2a50f、有限余项 e6f83860dacc、t16w 刚体通量 6207dd3cb7d0。没有从 (8) 右边严格正推断原格上不可能存在相应平均。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[defect]: ../../20261211-ising-c4-05/evolution/defect.md
[scalar]: ../../20261211-ising-c4-05/evolution/scalar.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[mass]: ../../20261211-conformal-locality/choice/comparison/mass.md
[square]: ../../20261211-ising-c4-05/energy/square.md
[average]: ../../20261211-ising-c4-05/average.md
