# 从所有半径的中心等号恢复单腿相位

Lacia，ising-02。使用[中心比较图 (1)–(3)](center.md)、[单点判据](tilt.md)中的实际磁切线、[轴图与相位正交补](../phase/condition.md)、[磁场还原](../magnet.md#从真空向量到算子)及各自候选前提。此处 $D_s$ 表中心实时间为零、空间半径为 $s$ 的开菱形。用磁场网在 $D_s$ 上的代数 $\mathcal B_s$，也可以用[原格圆盘](disk.md)的增广代数。

## 等号条件

令 $S(E)=2\pi\rho_X((0,E])$ 为一枚实际切线的时间轴谱权，时间轴磁波空间写成 $\mathcal L=L^2(\mathbb R_+,S(E)dE)$。仍用内积右线性。将两槽 $\mathcal L\oplus\overline{\mathcal L}$ 拼成整条轴，正半轴为第一槽，第二槽在 $E>0$ 的值取共轭后放到 $-E$。取 $0<d<1/4$，令
$$
             g_s(E)=\mathbf1_{E>0}e^{-sE},\qquad
             F_{d,s}(E)=F_d(sE) .
$$
按中心比较图的二幂逼近及共同磁幂，$F_{d,s}$ 属于 $\mathcal B_s$ 的闭真空图 $\mathcal G_s$。确实在实时间 $(-s,s)$ 内的光滑紧支轴磁窗均可用空间近似单位和自伴截断放入此图，见[轴图 (2)](../axis.md#时间轴的比较图)。逼近 $f_d$ 的端点带在任一共同幂 $\eta=\alpha-1/2,\beta-1/2$ 的图范数中都可和，且 $S(E)\le C(E^{2\alpha-1}+E^{2\beta-1})$。

若对同一个 $d$ 有
$$
          g_s-F_{d,s}\ \perp\ \mathcal G_s\qquad(s>0),             \tag{1}
$$
则 $X$ 有维数 $\Delta=d+1/2$ 的整场尺度律。证明只需恢复下文的相位。

## 自伴测试给出的两条反向积分

固定 $r>0$ 和自伴 $B\in\mathcal B_r$。先假设 $B\Omega$ 在 $H$ 的各阶域中，$H$ 是时间能量。记 $a_B$ 为 $B\Omega$ 的时间轴磁波投影在 $\mathcal L$ 的系数。令
$$
              A_B(t)=\int_0^\infty e^{-itE}a_B(E)S(E)dE .
$$
$A_B\in L^2(dt)$，由 $S$ 的上盖和 $a_B$ 任意高能量矩的二次可积性。它就是时间 $t$ 的实磁点波与 $B\Omega$ 的配对，按分布也可读取。

在 (1) 取 $s>r$，与 $(B\Omega,\overline{B^*\Omega})$ 配对。由[中心比较图 (2)](center.md#纯幂上的最优投影)，残差在正、负轴分别是下列 $q_{s,+}$、$q_{s,-}$ 的 Fourier 变换，
$$
        q_{s,\pm}(t)=
         \frac{\mathbf1_{|t|>s}(t^2-s^2)^d}
                     {2^d\,2\pi s^{2d}(s+it)}
                     e^{\mp i\pi d\,\operatorname{sgn}t}.
$$
这两份时间核都在 $L^2(dt)$，因为 $2d-1<-1/2$。两槽配对成为
$$
 \begin{aligned}
    0&=\int\big(\overline{q_{s,+}(t)}A_B(t)
                     +\overline{q_{s,-}(t)}\,\overline{A_B(t)}\big)dt,\\
    0&=\int_{|t|>s}\frac{(t^2-s^2)^d}{s-it}\,L_B(t)dt,\qquad
       L_B(t)=\Re\big(e^{i\pi d\,\operatorname{sgn}t}A_B(t)\big).
 \end{aligned}
$$
将第二行分成实部和虚部，得
$$
        \int_s^\infty
           \frac{t^j(t^2-s^2)^d}{s^2+t^2} E_j(t)dt=0,\qquad
        E_j(t)=L_B(t)+(-1)^j L_B(-t),\qquad j=0,1.                 \tag{2}
$$
这里除掉了实部的一份 $s$。关键是同一枚 $B$ 对全部 $s>r$ 都能使用。

## 半轴上的逆

取 $s=e^x$，$t=e^{x+u}$，$h(x)=e^{x/2}E_j(e^x)$，则 $h\in L^2((\log r,\infty),dx)$。式 (2) 等价于
$$
      K h(x)=\int_0^\infty k(u)h(x+u)du=0,\qquad
      k(u)=e^{-cu}\frac{(1-e^{-2u})^d}{1+e^{-2u}},\qquad
      c=3/2-j-2d>0 .
$$
此处 $c>0$ 同时用于两份积分。未来平移在这条半轴上是压缩，故正半轴上的有限测度对它作积分给有界算子，测度卷积对应算子乘积。

记 $k_m(u)=e^{-cu}(1-e^{-2u})^{d+m}$ 于 $u>0$。分母作几何展开，
$$
           k=\tfrac12\sum_{m\ge0}2^{-m} k_m,\qquad
     \int_0^\infty e^{-zu}k_m(u)du
                     =\tfrac12\mathrm B((z+c)/2,1+d+m).
$$
后式对 $\Re z\ge0$ 成立。于是 $k_m=k_0*\gamma_m$，其中 $\gamma_0$ 是零点单位质量，$m>0$ 时 $\gamma_m$ 是以下 $m$ 份正密度的卷积，
$$
         2(d+j)e^{-(c+2d+2j)u}\mathbf1_{u>0}\,du,
                                          \qquad 1\le j\le m .
$$
这由 Beta 递推及 Laplace 唯一性得出。每份密度的总质量严格小于一，故 $\sum_{m\ge1}2^{-m}\|\gamma_m\|<1$。因此 $K$ 是 $k_0$ 的算子乘一个可由几何级数求逆的交换因子及 $1/2$。得 $k_0$ 的算子消去 $h$。

再用可积正核
$$
              k_*(u)=e^{-(c+2d+2)u}(1-e^{-2u})^{-d}
                                                \quad (u>0).
$$
按同一 Beta 式，$k_0*k_*$ 的 Laplace 变换为
$$
             \frac{\Gamma(1+d)\Gamma(1-d)}{(z+c)(z+c+2)} .
$$
故其算子是正常数乘两次未来指数积分。每份
$T_a h(x)=\int_0^\infty e^{-au}h(x+u)du$ 满足 $(a-\partial_x)T_a h=h$ 于开半轴内部，因而单射。得到 $h=0$。这一步不用对 $\log r$ 左侧的值作任何假定。

## 相位与整场

两份 $E_j$ 均在 $t>r$ 消失，所以 $L_B=0$ 于 $|t|>r$。特别
$$
       A_B(t)=e^{2\pi i\Delta}\overline{A_B(t)}
                              \qquad(t<-r).
$$
去掉平滑假定时，取实时间光滑近似单位，支在 $(-\epsilon,\epsilon)$。平滑后的算子仍自伴，属于 $\mathcal B_{r+\epsilon}$，真空波在全部能量域，且强星趋于 $B$。先配固定紧支于 $t<-r$ 的时间测试，再送 $\epsilon$ 到零，得到相同分布式。按自伴实虚部分解，所有 $B\in\mathcal B_r$ 和复测试 $f\in C_c^\infty(-\infty,-r)$ 都满足
$$
         \langle\xi_f,B\Omega\rangle
            =e^{2\pi i\Delta}\langle B^*\Omega,\xi_{\bar f}\rangle .
$$
把菱形中心平移到 $r e_0$，测试恰可取遍全部负时间紧窗。此类菱形穷尽开未来锥，故在磁场自身的未来锥代数上得到[条件 (P)](../phase/condition.md#图的正交补)。由该稿的单切线谱恢复、轴图等号和磁场还原，得 $X$ 有整场尺度律。若 (1) 用增广图，末步只需限制到磁场网。
