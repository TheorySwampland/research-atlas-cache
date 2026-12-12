# 平面积分剪切的正 Fourier 分量

Lacia，ising-06，2026-12-11，第一版。承接本目录[半圆盘 (1)–(10)](disk.md)，另用 08 的[实时间张量](../../20261211-ising-c4-08-even-spectrum/operator.md)、[静止系 (2)](../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量)与 t13t 的[平面积分剪切 (1)–(4)](../../20261211-conformal-locality/midpoint/shear.md)。以下逐实际切线，仍为这些候选输入下的结论。

## 陈述

以 $h$ 为欧氏时间，面内坐标 $x,y$，两磁点在 $h=x=0$，沿 $y$ 轴相距 $r>0$。记
$$
      S_X(h;r)=\int_{\mathbb R^2}
          \left\langle(T_{xx}-T_{yy})(h,x,Y)\,
                X(0,0,-r/2)X(0,0,r/2)\right\rangle dx\,dY,\quad h\ne0 .
$$
这与 t13t 的 $S_X$ 同号。采用 $\widehat f(q)=\int e^{-iqh}f(h)dh$。令 $\Pi_X$ 为[半圆盘 (2)](disk.md#坐标和结论)的热配对。则 $S_X$ 有连续偶延拓到 $h=0$，且
$$
 \boxed{\begin{aligned}
        \widehat S_X(q;r)&=r^2\int_0^1\Pi_X(q;r,w)\,dw ,\\
        \int_\mathbb R S_X(h;r)dh&=-rK_X'(r),\\
        |S_X(h;r)|&\le C\sum_{\delta\in\{\delta_-,\delta_+\}}
                                                 r^{-2-2\delta}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$，$0<\delta_-\le\delta_+<1/4$。连续延拓是分离读数本身的极限，未指定碰撞处可另加的接触分布。

在真实内部位置概率 $\mu$ 上取等距映射 $V$ 及乘子 $x$，使 $V^*g(x)V=\mu(g)$。例如用简单向量值函数按 $\int\langle v(x),\mu(dx)v(x)\rangle$ 的半范数完备化，$V$ 取常函数。$J$ 仍为单磁质量嵌入。对 $p>0$ 设
$$
            \widehat G_p(k)=2e^{-ikx}VJ[(M^2+p^2+k^2)^{-1}]
$$
其中变换变量为 $h$。则对每个实 $h$ 有
$$
   \boxed{\quad
     \mathcal F_{\mathbb R^6}
          \left[\frac{S_X(h;|\mathbf r|)}{|\mathbf r|^2}\right]
                     (\mathbf p)
              =16\pi^4\|G_{|\mathbf p|}(h)\|^2 .
      \quad}                                                        \tag{2}
$$
等式按温和分布，右边在原点局部可积，在 $|\mathbf p|>0$ 连续。等价地，对所有 $p>0$，
$$
        \boxed{\quad
        \int_0^\infty r\, \mathrm J_2(pr)\,S_X(h;r)\,dr
                    =2\pi p^2\|G_p(h)\|^2\ge0 .
          \quad}                                                    \tag{3}
$$
$\mathrm J_2$ 为通常 Bessel 函数。因而每个分离高度都给出一个定号的二次角谐波。该符号没有直接决定 $S_X(h;r)$ 在每个 $r$ 的符号。

## 去掉开段限制

沿用[半圆盘 (8)–(10)](disk.md#两个极化的消元)的 $h_q(Y)$，先取 $q>0$，端点恢复为 $y<z$。需要以下全轴等式，
$$
        h_q(Y)=\mathbf1_{y<Y<z}\frac r{2q^2}
                 \left[\Pi_X(q;r,(Y-y)/r)-\Pi_X(0;r,(Y-y)/r)\right].
                                                                    \tag{4}
$$
开段内已经成立，外段由支撑成立。排除端点的步骤如下。

限制到两个有正距的有界横窗 $I<J$。左边作用于 $\eta\in L^2(I\times J)$ 后在 $H_Y^{3/2-s}$ 有界，且支在固定紧集。这由[半圆盘 (4)](disk.md#剪切势的存在)及 $m^2/(q^2+m^2)\le1$ 得出。因此到 $L^2_Y$ 是紧算子。右边也为紧算子，因为核平方可积。具体由磁质量上盖得
$$
   \|Jg_{(1-w)/(4l)}\|\,\|Jg_{w/(4l)}\|
     \le C\theta^{-\delta_+/2}\big(l^{\delta_-}+l^{\delta_+}\big).
                                                                    \tag{5}
$$
在 $r$ 正紧带代入热积分即可。两个算子之差 $D$ 只可能支在 $Y=y$ 或 $Y=z$。在 $I$ 附近用光滑截断隔出前一项，作用于 $\eta_n=e^{iny}\eta$，用 $e^{-inY}$ 乘固定光滑空间测试读取。因 $\eta_n$ 弱趋零，紧性使结果趋零。但该配对在 $n$ 上为多项式，因为 $e^{in(y-Y)}$ 在所涉支撑上的有限阶 Taylor 已给全部作用。多项式恒零，取常数项并让两个测试任意，即消去第一项。第二项用 $z$ 相同。由此得到 (4)，没有假定两尖点波本身的范数有界。

## 平面上的总动量零点

先同样在端点上作测试，用 $\eta$ 下标。$T_\eta(k,m)=J_t^*\zeta_\eta(k,m)$ 在 $k=0$ 可取值，而且
$$
             \int(1+m^2)^{-s}|T_\eta(0,m)|^2d\rho_2(m)
                          \le C\|\eta\|_2^2 .
$$
用在共同 $Y$ 支撑附近为一的光滑截断作空间测试，再用[位置稿](position.md)的负阶图界即得。对 $k$ 在紧带上及任意次 $k$ 导数同样成立。对 $\Phi_\eta$ 有相应的 (4) 号正阶上盖。取面内两总动量均为零，静止标架中 $T_{xx}-T_{yy}$ 的真空波为 $2m^2 J_t$，谱测度的能量因子为 $1/(2m)$。空间指标 Wick 回去同号，所以
$$
                 S_\eta(h)=\int m e^{-|h|m}T_\eta(0,m)\,d\rho_2(m),
                                   \qquad h\ne0 .                    \tag{6}
$$
为核对取值，可先在面内乘递增尺度的光滑截断。平移谱上得到在两动量零点的近似单位。静止系以外的两个空间指标张量系数至多 $C E^2$，除去 $2E$ 后在零质量没有极点。固定 $|h|>0$ 时指数支付大质量及大平面动量，局部连续性由上述 $k$ 图估计、逐质量标架连续性与质量测度的线性上盖给出。标量迹列同样有该上盖且在静止差中系数为零。欧氏面内积分对 $h\ne0$ 的绝对收敛沿用 t13t 稿的分离核估计。

对 $q>0$，由 (6) 和 $\check\Phi$ 在整个 $Y$ 轴的积分对应 $k=0$，得
$$
 \begin{aligned}
     \int_0^\infty(\cos(qh)-1)S_\eta(h)\,dh
       &=-q^2\int\frac{T_\eta(0,m)}{m^2+q^2}d\rho_2(m)\\
       &=q^2\int_\mathbb R h_{q,\eta}(Y)\,dY .
 \end{aligned}                                                      \tag{7}
$$
第一步绝对积分用 $1-\cos(qh)\ge0$ 和上一图界，第二步用 $T_\eta(0,m)=-m^2\Phi_\eta(0,m)$。代入 (4) 后乘二，得到 (1) 第一行减去双方零频版。此处先使用差值，因尚未知道 $S_X$ 在 $h=0$ 的零阶可积性。

## 反演与零高度

对 $r>0$ 设
$$
 \begin{aligned}
  D_X(h;r)= r^2\int_0^1\int_0^\infty
      \frac{b}{\sqrt\theta}e^{-br^2/2}
       \left\langle Jg_{(1-w)/(2b)},\
         \mu\left(e^{-b(h-x)^2/(2\theta)}\right)
                        Jg_{w/(2b)}\right\rangle\,db\,dw .
 \end{aligned}                                                      \tag{8}
$$
这里局部符号 $D_X(h;r)$ 只指此积分。由 (5) 和 $\theta^{-(1+\delta_+)/2}$ 可积，$D_X$ 连续，满足 (1) 末行。对 $h$ 积绝对值时，先对内部交叉测度取总变差，至多为两波的范数积，再积分 Gaussian。这给 $\int|D_X|\,dh\le C\sum_\delta r^{-1-2\delta}$。对 $h$ 作 Fourier 变换，取 $b=2l$，精确得到 (1) 右边。

由 (7)，$S_\eta$ 和 $D_\eta$ 对任何偶的、避开零点的紧支光滑 $h$ 测试给同一结果。确实这类测试由 $\cos(qh)-1$ 对快降权积分恢复，换序由 (7) 左边的绝对上盖及 (8) 的可积性。两者都为偶函数，在 $h\ne0$ 的分离构形连续，故 $S_X(h;r)=D_X(h;r)$ 对所有 $r>0,\ h\ne0$ 成立。由 (8) 给出所称连续延拓，(1) 首行随之成立。第二行是[半圆盘 (7)](disk.md#单切线热公式)的零频值。

## 六维径向变换

在 (8) 中换元 $u=w/(2b),\ v=(1-w)/(2b)$。用 $a=u+v$，有 $db\,dw=du\,dv/(2a^3)$，$b/\sqrt\theta=1/(2\sqrt{uv})$。记
$$
                L_u(h)=u^{-1/2} e^{-(h-x)^2/(4u)}VJg_u .
$$
于是
$$
     \frac{S_X(h;r)}{r^2}
       =\frac14\int_0^\infty\int_0^\infty
                  a^{-3}e^{-r^2/(4a)}
                      \langle L_v(h),L_u(h)\rangle\,du\,dv .         \tag{9}
$$
六维 Fourier 变换把 $a^{-3}e^{-r^2/(4a)}$ 送到 $(4\pi)^3 e^{-a|\mathbf p|^2}$。对 $p>0$ 有
$$
    \left\|\int_0^\infty e^{-p^2u} L_u(h)\,du\right\|
      \le\int_0^\infty e^{-p^2u}\|L_u(h)\|\,du
      \le C\sum_\delta p^{-1+\delta}.
$$
故绝对上盖的平方在六维原点可积，无穷远只需多项式。原变量侧可用 (8) 的同一绝对上盖除 $r^2$，也在六维原点可积。对 Schwartz 测试即可换序。变换后得到 $16\pi^3$ 乘上式左侧的平方。再对 $h$ 作 Fourier 变换时，
$$
       \widehat L_u(k)=2\sqrt\pi e^{-ikx}e^{-uk^2}VJg_u,\qquad
       \int_0^\infty e^{-p^2u}\widehat L_u(k)\,du
                                      =\sqrt\pi\,\widehat G_p(k).
$$
最后一步用 $p>0$ 及真实磁质量积分的图界，或直接对 $u$ 作有界谱乘法。这给 (2)。六维径向 Fourier 公式的系数为 $(2\pi)^3p^{-2}$，余下正是 (3) 的积分。由 (1) 及 $\mathrm J_2(v)=O(\min(v^2,v^{-1/2}))$ 知该积分绝对收敛，在 $p$ 正紧段连续。

## 二阶矩的余项

设 $E_p=(M^2+p^2)^{1/2}$。按 $h$ 的 Plancherel，
$$
 \begin{aligned}
        \int_{\mathbb R}\|G_p(h)\|^2dh&=\int E_p^{-3}d\rho_X,\\
        \int_{\mathbb R}\|\partial_hG_p(h)\|^2dh&=\int E_p^{-1}d\rho_X,\\
        \int_{\mathbb R}h^2\|G_p(h)\|^2dh
          &=\frac12\int E_p^{-5}d\rho_X+
             4\int_{\mathbb R}
              \|\sqrt\kappa J[(E_p^2+k^2)^{-1}]\|^2\frac{dk}{2\pi}.
 \end{aligned}                                                      \tag{10}
$$
最后一行将 $i\partial_k$ 作用于 $\widehat G_p$。两项正交来自 $V^*xV=0$，平方项用 $V^*x^2 V=\kappa$。预解式的长度图连续性由磁热波上盖对 $u>0$ 积分给出，其长度范数至多 $C\sum_\delta(p^2+k^2)^{-(3-\delta)/2}$。系数也可在没有内部位移的第一项直接用 $E_p^{-1}e^{-E_p|h|}$ 的二次矩核对。

(1)–(3) 将真面剪切的一条符号限制送到全部外动量。(10) 表明只取总面积或一阶导数平方还不能确定第二矩中的实际内部长度项。这里没有取得 t13t [剪切稿 (2)](../../20261211-conformal-locality/midpoint/shear.md)所需的下界。

## 版本

本页沿用[半圆盘](disk.md)第一版。按相应文件最后提交，t13t 平面积分剪切稿为 `bb97a01b`，08 静止系稿为 `d5315b2e`，实时间稿为 `77d2c5f7`。
