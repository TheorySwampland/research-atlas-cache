# 特殊共形通量给出的迹上盖

**候选条件定理。** 沿用 t13v [单环 (2)–(4)](../../20261211-ising-kac-fold/generator/annulus.md)和[逐槽强入口 (1)–(3)](../../20261211-ising-kac-fold/generator/strong.md)，本端[近面通量 (1)–(2)](../energy/profile.md)、[任意图样影响 (1)](../oscillation.md)，03 [点标记 (5)–(9)](../../20261211-ising-c4-03-even-channel/mark.md)、[双标记 (3)](../../20261211-ising-c4-03-even-channel/curve.md)和[局部奇压缩 (2)–(5)](../../20261211-ising-c4-03-even-channel/plane/strong.md)。应力用 t13t [分离壳与守恒](../../20261211-conformal-locality/stress/separated.md)、[法向通量 (1)–(5)](../../20261211-conformal-locality/choice/comparison/flux.md)。不假设体尺度律。

## 结论

实际切线 $X$ 按 $K(1)=1$ 定标，$g(s)^2=K(s)$，$\xi$ 是真面磁迹，$\Theta=\operatorname{tr}T$。用 07 [单倍率稿的外侧振幅](../../20261211-ising-c4-07-radial-comparison/orbit/trace.md#外侧预测的振幅) $A(X)$，即单位盒内 $C^6$ 范数至多一的迹测试在四倍盒外的预测二次范数上确界。取足够小的固定 $\rho>0$。设数 $a\ge0$ 满足
$$
                   A(\sigma_s X)\le a e^{\rho|s|}
                              \qquad(s\in\mathbb R).
 \tag{1}
$$
$A$ 不依赖磁单位。令 $V$ 为[逐槽修正](../../20261211-ising-kac-fold/generator/velocity.md)，$f$ 为任意固定非零实 Schwartz 面窗，$\eta_f=E[V(f)\xi(f)]/E[\xi(f)^2]$。则
$$
 \boxed{\quad
        \|V(f)-\eta_f\xi(f)\|_2\le C_f a .
 \quad}\tag{2}
$$
常数与切线无关。若 $f$ 支在固定单位圆盘，$C_f$ 可取为 $C\|f\|_{C^1}$。对一般窗用单位格上 $C^1$ 范数之和即可。证明中每项被扣去的系数只依赖尺度与切线，所有窗共用。$a$ 在[平均稿 (4)](balance.md)的无穷测度情形可取可积的 $C H(X)$。因此该稿的严格负积分可以证明有限。

## 上半空间恒等式

取水平点 $x$、预测 $u_t^x=E[F_t^x\mid\xi]$，$F_t^x=X(x,t)$ 由小壳表示。写 $Y=(z-x,h)$，$n=e_3$，$q_x(z)=|z-x|^2$。取三维光滑径向 $\chi$，单位球内一、二倍球外零，$\chi_d(Y)=\chi(Y/d)$。用
$$
 v(Y)=2hY-|Y|^2 n,\qquad
 \tfrac12(\partial_i v_j+\partial_j v_i)=2h\delta_{ij}.
$$
取 $d\ge C_*t$，$C_*$ 是充分大的固定数。如下积分只取 $h>0$，记
$$
 \begin{aligned}
 B_d(x,t)&=\int (\partial_i\chi_d)(Y)\,v_j(Y)
                 \Gamma_\xi(T_{ij}(z,h),F_t^x)\,d^2z\,dh ,\\
 W_d(x,t)&=\frac1t\int h(\chi_{2d}-\chi_d)(Y)
                 \Gamma_\xi(\Theta(z,h),F_t^x)\,d^2z\,dh .
 \end{aligned} \tag{3}
$$
第一行在 $i,j$ 求和，$\Gamma_\xi$ 是给出真面后上半空间的条件协方差。令 $d_0=C_*t$。有
$$
 \boxed{\qquad
 \frac{L_{q_x}u_t^x}{2t}
     =\frac{L_{q_x\chi_{d_0}(\cdot,0)}u_t^x+B_{d_0}(x,t)}{2t}
                       -\sum_{d=2^j d_0,\ j\ge0} W_d(x,t) .
 \qquad}\tag{4}
$$
下文所有截断在平面上都按 $\chi_d(z-x,0)$ 读取，$L_q=-\mathcal R_3(q)$。固定 $t>0$ 后为二次空间等式。

确实，对 $(\chi_{2d}-\chi_d)v$ 在 $h>\epsilon$ 用分离守恒。此速度避开 $F_t^x$，给任意有界面测试后，条件协方差的两项都适用。边界外法向为 $-n$，水平速度在 $\epsilon\downarrow0$ 时消失，法向速度趋于 $-q_x$，所以
$$
      B_{2d}-B_d+2t W_d
              =-L_{q_x(\chi_{2d}-\chi_d)(\cdot,0)}u_t^x .
$$
到达零面用法向通量的强收敛，速度差的 $O_d(\epsilon)$ 费用也可用该稿单层 $O_{d,t}(\epsilon^{\kappa-1})$ 上盖。体积分在 $h\downarrow0$ 由相同单层界可积。用[近面通量 (2)](../energy/profile.md)换至 $d$ 单位，对所有 $i,j$ 从高度零到常数积分，得
$$
 \|B_d(x,t)\|_2+
 \left\|2t W_d(x,t)\right\|_2
           \le C d\,g(t)(t/d)^{3/2}.
 \tag{5}
$$
这里 $v\cdot\nabla\chi_d$ 的各标量乘积及 $h$ 都带一倍长度。点端可先取半宽 $\delta t$ 的正概率磁窗，$\delta<1/16$，清洁 Harnack 和小壳代表给一致估计，再按[强入口稿的点端步骤](../../20261211-ising-kac-fold/generator/strong.md#单环)送 $\delta$ 趋零。因而 $B_d$ 在 $d\to\infty$ 时消失，二幂求和得 (4)。

## 内圈只留下磁线性读数

下文先取 $f$ 支于一枚单位盘。给出中心在 $x$、半宽 $l$ 的面片，记条件投影为 $P_l^x$。复述 03 [奇压缩 (2)–(5)](../../20261211-ising-c4-03-even-channel/plane/strong.md)所给的形式。若一族翻号奇的面读数 $Y_s(x)$ 由同一读数随 $x$ 平移，且
$$
 \|Y_s(x)\|_2\le b g(s),\qquad
 \|(1-P_l^x)Y_s(x)\|_2\le b g(s)(s/l)^p
            \qquad(s\le l\le1,\ p>\beta),
$$
则存在与 $f$ 无关的 $|\lambda_s|\le C b$，使
$$
   \left\|\int f(x)Y_s(x)d^2x-\lambda_s\xi(f)\right\|_2
                \le C b\,s^\eta\|f\|_{C^1}
 \tag{6}
$$
其中 $\eta>0$ 只用统一指数。确实按半宽 $l=s,2s,\ldots$ 的面预测差分解，单项二次范数 $N_l\le C b g(s)(s/l)^p$。在 03 稿 (5) 每项扣除系数 $|a_l|\le C N_l/g(l)$ 乘以平滑磁窗，误差为 $C l^\eta N_l/g(l)$ 乘 $\|f\|_\infty$。以 $\xi(f)$ 替代平滑磁窗平均多付 $C l |a_l|\|f\|_{C^1}$。各项 $N_l/g(l)\lesssim b(s/l)^{p-\beta}$，取 $\eta<\min(1,p-\beta)$ 求和，余下固定半径的外部误差为 $O(b s^{p-\beta})$。故直接取 $\lambda_s$ 为系数和，无须先有指定标定。

(4) 右边第一项中的 $L$ 依[强入口 (3)](../../20261211-ising-kac-fold/generator/strong.md#中心圆盘)在除以 $2t$ 并以 $f$ 积分后为 $O(tg(t)\|f\|_2)$，其中 $\|f\|_2$ 为面积范数。另一项 $B_{d_0}/(2t)$ 的二次范数至多 $C g(t)$。对 $l\ge K d_0$，按[近面通量 (2) 的远端版本](../energy/profile.md#远表补全)，在同一次单层积分中可再取 $C(d_0/l)^p$，$p=1+\kappa>1$。因此 (6) 适用，$s=t$，内圈与同一个有界系数乘 $\xi(f)$ 的距离趋零。此处没有使用 $a$ 变小。

## 一档迹积分的局部估计

令 $\gamma<1$ 为 03 [双标记 (3)](../../20261211-ising-c4-03-even-channel/curve.md)的指数，$p=1+\kappa>1$ 取严格壁臂可用的幂，先要求 $\rho<p-1$。置
$$
          a_d=a\max(d^\rho,d^{-\rho}) .
$$
若 $x,x'$ 在一枚半径 $C d$ 的盘内且互异，则有
$$
 \begin{split}
 E|W_d(x,t) W_d(x',t)|
    &\le C a_d^2 g(d)^2
                     (1+(d/|x-x'|)^\gamma).
 \end{split}\tag{7}
$$
另取 $\omega$ 为支于单位盘的固定实光滑概率密度，$\omega_d=d^{-2}\omega(\cdot/d)$，
$$
 Y_{d,t}(x)=\int \omega_d(y-x)W_d(y,t)\,d^2y .
$$
则
$$
 \|Y_{d,t}(x)\|_2\le C a_d g(d),\qquad
 \|(1-P_l^x)Y_{d,t}(x)\|_2
       \le C a_d g(d)(d/l)^p\qquad(l\ge Kd).
 \tag{8}
$$

先在 $d$ 单位工作。式 (3) 中 $W_d$ 只多因子 $g(d)$，(1) 中 $a$ 换成 $a_d$。记新高度 $t/d$ 为 $\epsilon$，新磁二点平方根仍简写为 $g$。所用磁点在靠近平面的中心，迹权支在距该中心一至四的半环。将迹权按 $h\asymp r$ 分为二幂高度层，$r\lesssim1$，每层取 $O(r^{-2})$ 枚边长 $c r$ 的光滑小盒，$c$ 足够小，使扩大许多固定倍后仍离开底面和中心小半盒。每枚小盒内的迹插入，包括高度因子和光滑分割，有只读同位置稍大开壳的翻号偶代表 $J$，满足
$$
                       \|J\|_\infty\le C a_d r^{1-\rho}.
 \tag{9}
$$
为证，在 $c r$ 单位下去掉高度的整体因子 $r$，其余测试在 $C^6$ 中一致有界。先按 07 的 $A$ 在四倍盒外作预测，二次范数至多 $C a_d r^{-\rho}$。按开壳条件独立，此预测可选成只读四倍盒外的薄邻壳。再在充分远的固定倍开壳作条件预测，按[两盒相对密度上盖](../../20261211-tangent-uniqueness/fk/mixing.md)对外记录的一致版本，上确界至多第一次预测的一次范数乘固定常数。两重预测对更外侧全部记录的配对不变。放回 $r$ 即得 (9)。此步控制真实连续场的局部代表，未在格上代入一个未经标定的迹张量。

下面只对这批有界壳代表与磁点作联合估计。先留有限个高度层。在原格给定整面，在 $x$ 周围取固定小半宽的半盒，与所有代表的支撑分离。将 $X(x,\epsilon)/g(\epsilon)$ 换为给定其侧顶壁和底面后的预测，减去最小值再除以振幅 $U_x$，所得只读该壁与底面且取值于 $[0,1]$。因 [任意图样影响 (1)](../oscillation.md)和[点标记 (6)](../../20261211-ising-c4-03-even-channel/mark.md)，一个高度 $r$ 的代表与这个归一读数在给定整面后的协方差受 $C r^p\|J\|_\infty$ 上盖。具体地，从小盒水平投影处起取半宽 $O(r)$ 的小半盒，归一读数在距它固定正距之外。给出小半盒侧顶壁后用全记录的内外比较即可。$r$ 与一可比时直接用范数。于是每层求和的费用至多
$$
             C a_d\,r^{-2}r^p r^{1-\rho}
                       =C a_d r^{p-1-\rho}.
$$
因此有限层和的 $|W_1(x,\epsilon)|$ 至多 $C a_d g(\epsilon) U_x/\epsilon$，限制到低于 $\delta$ 的各层另得 $O(\delta^{p-1-\rho})$。这里 $W_1$ 指换元后的 (3) 第二行。振幅 $U_x$ 按[点标记 (5)](../../20261211-ising-c4-03-even-channel/mark.md)由 $C b_{2\epsilon}(x)$ 上盖，点与正窗用清洁 Harnack。故用[点标记 (9)](../../20261211-ising-c4-03-even-channel/mark.md)及双标记 (3) 得
$$
        (g(\epsilon)/\epsilon)^2 E[U_x U_{x'}]
                     \le C(1+|x-x'|^{-\gamma})
$$
的格极限上盖。无需两个中心半盒互离，因每个协方差分别替换一次。传递时先把迹分块的有界壳代表以保上界的原场柱函数逼近，磁点取正小窗再趋点。上盖右侧只用实际条件协方差的两标记矩。固定正参数时用整面强收敛，有限层再让最低高度趋零，所得 (7) 与 (8) 首式成立。

核对 (8) 的补表误差。在单位长度下给出半宽 $L=l/d$ 的共同底面，再独立补远表。按[近面通量的补全证明](../energy/profile.md#远表补全)，有限个中心的磁点和所有壳代表可共用一个大固定半盒。其侧顶面在两张底面下的边际密度比为 $1+O(L^{-p})$。中心处小半盒的 $U_x$ 与归一壁读数均不变。改变整面后，协方差之差为 $O(L^{-p})$ 乘三项有界因子与协方差的和，新的另一端只需把原归一壁读数换为它自身、一个有界大半盒壁函数、或两者的积。三种情形都离迹小盒有固定正距，故同样保留 $r^p$。这里逐一使用确定性的 $r^p$ 上盖，无需在随机底面下另作翻号。于是
$$
       |W_1(x,\epsilon;\xi)-W_1(x,\epsilon;\xi')|
                  \le C L^{-p}a_d g(\epsilon)U_x/\epsilon .
$$
用两个中心的乘积上盖，先对 $\omega$ 的有限和平均处理，再用可积核或积分逼近。准确地可先在互异有限个中心使用上式，固定 $\epsilon$ 时同点二次代价有有限上界，格极限后用连续位置 Riemann 和，等距格中心的对角贡献随格细趋零，非对角的距离 $\gamma$ 次逆幂行和一致有界。片投影按[面片强收敛](../../20261211-tangent-uniqueness/fk/subplane.md)传递，两个补全的差平方均值为条件方差的两倍。恢复单位即得 (8)。

## 全部尺度的求和

若 $d\le1$，先以 $Y_{d,t}$ 替代 $W_d$。按 (7) 将 $f$ 的单位支撑分成 $O(d^{-2})$ 枚直径 $O(d)$ 的片，每片对 $\|f\|_\infty$ 的二次范数费用至多 $C a_d g(d)d^2$。平滑使测试的上确界只差 $C d\|\nabla f\|_\infty$，所以总代价为 $C a_d g(d)d\|\nabla f\|_\infty$。对 $Y_{d,t}$ 用 (8) 和 (6)，逐档得到与 $f$ 无关的系数 $\lambda_{d,t}$，满足
$$
 \left\|\int f W_d-\lambda_{d,t}\xi(f)\right\|_2
       \le C a_d\big(d^\eta+d^{1-\beta}\big)\|f\|_{C^1}.
 \tag{10}
$$
对离零有固定下界的较大 $d\le1$ 也可用直接上盖，取 $\lambda_{d,t}=0$。若 $d\ge1$，(7) 给
$$
         \left\|\int f W_d\right\|_2
             \le C a_d g(d)d^{\gamma/2}\|f\|_\infty .
$$
取 $0<\rho<\min(p-1,\eta,1-\beta,\alpha-\gamma/2)$。两端均可和，和至多为 $C a\|f\|_{C^1}$，与 $t$ 无关。小档原始系数之和无需绝对有界，只在每个固定 $t$ 扣除一个总系数。由 (4) 和内圈结论，取到 $\mathbb R\xi(f)$ 的距离，再以强入口送 $t\downarrow0$ 即得 (2)。一般 Schwartz 窗用同一组系数，将固定平滑单位分割后的结果求和。也可先做有限和，再以 $V$ 的 Schwartz 连续性和磁窗的二次连续性取极限。

此处只用 $\Theta$ 外预测的**上盖**。尚未发现能令 (4) 中的主体在不同尺度间相消的规律。
