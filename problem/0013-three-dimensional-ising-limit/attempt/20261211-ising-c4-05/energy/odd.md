# 真面磁标架在零动量的一阶项

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 用[真面角分解 (3)–(5)](../boost/spin.md)、[实时间磁波远尾 (2)](tube.md)、[实预解高角频率 (4)–(6)](shell.md)、t16x [磁响应偏移 (1)–(3)](../../20261211-ising-kac-fold/generator/offset.md)及其候选输入。以下逐一固定实际归一切线 $X$。用 $g_X(t)=\sqrt{K_X(t)}$，$0<\delta_-\le\delta_+<1/4$ 为滑动指数减去 $1/2$。

## 结论

以 $f_q(m)=(m^2+q)^{-1}$，$\mathcal J=\sum_j j\Pi_j$，$\mathcal R_\theta=e^{i\theta\mathcal J}$，$q>0$。对每个 $q$，$p\mapsto W(p)f_q$ 在 $|p|<\sqrt q$ 有一份 $C^{1,\gamma}$ 局部版本，$\gamma>0$ 可统一。存在只在 $\Pi_1+\Pi_{-1}$ 中取值的实解析向量函数 $Y_X(q)$，使
$$
      \boxed{\begin{aligned}
        W_r f_q &= W_0 f_q+rY_X(q)+O(r^{1+\gamma}),\\
        r^{-1}\mathcal J W_r f_q
              &=-i\mathcal R_{\pi/2}Y_X(q)+O(r^\gamma),
                          \qquad r\downarrow0 .
      \end{aligned}}                                               \tag{1}
$$
$W_0f_q$ 为旋转不动的极限向量。这里取 $p=(r,0)$，误差在 $q$ 的正紧段对切线统一。系数的范数有与切线无关的上盖，且对[高角稿 (5)](shell.md#非退化的实预解族)的同一固定环带读数
$$
         a_X(q)=\int |p|^4|\eta(p)|^2\,d\sigma_{X,f_q}(p)
$$
有某些 $C,\theta>0$ 满足
$$
 \boxed{\quad
    \left|\left\{q\in[1/2,2]:
             \min\left(a_X(q),\,\|Y_X(q)\|^2\right)\le s
                      \right\}\right|
                  \le C s^\theta,\qquad 0<s<1 .
 \quad}                                                            \tag{2}
$$
每枚切线上两项在任一正紧段都至多有有限多个零点。特别在同一枚实预解上，原点的一阶奇角响应和固定动量下的四阶对数系数可同时取到严格正下盖，允许在固定的 $q$ 段内选参。

## 正高度点波的复变量

取 $\Re z>0$，写
$$
    H_z(x)=v_0(X(x,z)),\qquad
    V(p,z)=\frac1{2\pi}\int e^{-ip\cdot x}H_z(x)\,d^2x
                       = W(p)e^{-z\sqrt{|p|^2+m^2}} .
$$
对复 $z$ 以磁波的能量像定义 $H_z$，不在随机场上定义复位置点值。即取单磁波 $e^{-zE}$，$E=\sqrt{|p|^2+m^2}$，在位置变量上按[角分解 (4)](../boost/spin.md#真面角分解)的平移及反号约定取梯度。对 $z$ 在右半平面的每个紧集，此波有一组统一的实时间 Schwartz 测试。具体在真实 $(E,p)$ 空间取 $e^{-zE}$ 乘 $E$ 轴上 $E\ge0$ 为一、$E\le-1/2$ 为零的光滑截断，另乘一枚在 $|p|\le1+E$ 为一、$|p|\ge2(1+E)$ 为零的光滑截断。后者在 $E>-1/2$ 用 $p/(1+E)$ 构造。由[实时间远尾 (2)](tube.md)，对 $R\ge1$，
$$
           \|1_{R<|x|<2R} H_z\|_2\le C R^{-2}.
$$
故 $H_z$ 一次可积，$V(p,z)$ 连续于 $p$，全纯于 $z$。与谱式相等最初在几乎处处的 $p$ 成立，先在可数稠密 $z$ 上取共同的满测集。

对 $i=1,2$ 及任一可测 $|a(x)|\le1$，考察
$$
       G_{i,R}(z)=\int_{R<|x|<2R}a(x)x_i H_z(x)\,d^2x .
$$
在 $1/2\le|z|\le2,\ |\arg z|\le\pi/4$，Cauchy 给 $\|G_{i,R}\|\le C$。在其中的正实段，t16x [位置环带 (2)](../../20261211-ising-kac-fold/generator/offset.md#一个位置环带)给
$$
            \|G_{i,R}(t)\|\le C\sqrt R\,g_X(R)\le C R^{-\delta_-}.
$$
这里先在同一标记下将正响应以 $|x|$ 积分再取二次范数，允许有界复乘子。有限小 $R$ 用前一个上盖。对半环的两侧用两常数定理，在 $|z|=1,\ |\arg z|\le\theta_0$ 有 $\|G_{i,R}(z)\|\le C R^{-\gamma}$，其中 $0<\theta_0<\pi/4$ 固定，$\gamma\in(0,1)$。实段的调和测度有共同正下盖，将 $\log z$ 映到矩形即可，见[扇形稿 (6)](sector.md)。

取 $a(x)=e^{-ip\cdot x}$，逐二幂段求和给 $V$ 关于 $p$ 的一阶导数。换成两枚平面波的差，在第 $R$ 档另付 $C\min(1,R|p-p'|)$，因此导数有 $\gamma$ 阶 Hölder 模。原点单位盘内直接用梯度的二次范数。将 $|z|=\ell$ 换回原切线单位，由[标架换元](resolvent.md#换元与高质量尾)，在 $|\arg z|\le\theta_0$ 有
$$
 \begin{aligned}
       \|V(p,z)\|&\le C\sqrt\ell\, g_X(\ell),\\
       \|\partial_p V(p,z)\|&\le C\ell^{3/2}g_X(\ell),\\
       \|\partial_p V(p,z)-\partial_p V(p',z)\|
           &\le C\ell^{3/2}g_X(\ell)
                        \min(1,(\ell|p-p'|)^\gamma).
 \end{aligned}                                                       \tag{3}
$$
各导数在扇形内部全纯，由局部一致的逐档和式。定义
$$
         Z_X(z)=\partial_{p_1}V(0,z).
$$
对实 $t>0$，由 t16x 偏移稿 (1) 的 $j_X(t)$ 和平面各向同性，
$$
   \boxed{\quad
         \|Z_X(t)\|^2
             =\frac{j_X(t)}{8\pi^2}\asymp t^3g_X(t)^2 .
   \quad}                                                          \tag{4}
$$
本式 $j_X$ 是那里二维位移积分的平方均值密度，与远处能量稿的 $j_X^\circ$ 分开。因 $Z_X$ 是标量标架的一阶导数，它只在角指标 $\pm1$ 上。具体地，$\mathcal R_\theta Z_X=\cos\theta\, Z_X+\sin\theta\,\partial_{p_2}V(0,z)$。

## 正弦积分

固定 $0<\theta_1<\theta_0$。对 $\omega>0$ 和有 (3) 型增长的全纯函数 $Z$ 写
$$
     \mathcal S_\omega Z=
        \frac1{2i\omega}\sum_{\pm}(\pm1)
                   \int_0^{\infty e^{\pm i\theta_1}}
                                  e^{\pm i\omega z}Z(z)\,dz .
$$
这也在 $|\arg\omega|<\theta_1$ 全纯，各紧集上用统一的指数衰减。令 $\omega=\sqrt{q-|p|^2}$，在 $|p|<\sqrt q$ 有
$$
      W(p)f_q = \mathcal S_\omega[V(p,\cdot)],\qquad
           Y_X(q)=\mathcal S_{\sqrt q} Z_X.                         \tag{5}
$$
为证第一式，先沿实轴加 $e^{-\epsilon t}$，由 $\sin(\omega t)/\omega$ 的 Laplace 变换，得到 $W(p)[((E+\epsilon)^2+\omega^2)^{-1}]$。两个指数分别转到指定射线，内圆由 $\delta_+<1$ 及 (3) 消失，外圆由 $\epsilon>0$ 消失。射线上可送 $\epsilon\downarrow0$，质量槽用 $f_q$ 作二次支配即可。这确定了左侧的连续版本。由 (3) 在紧集上可对 $p$ 求一次导数且保持 Hölder 模，原点的 $\partial_p\omega=0$，即得第二式。运用旋转协变性得 (1)，因为在 $(r,0)$ 处 $\partial_{p_2} W(p) f_q=i\mathcal J W_r f_q/r$。这里旋转轨道已经强可微，故也确认属于角生成元的定义域。

## 低角一阶项不能整体消失

取单位向量 $e_X=Z_X(1)/\|Z_X(1)\|$，写 $z_X(t)=\langle e_X,Z_X(t)\rangle$。这些标量函数在小扇形是局部有界的正规族，$z_X(1)\ge c>0$，且在其中有共同上盖
$$
                  |z_X(z)|\le C(|z|^{1-\delta_+}
                                      +|z|^{1-\delta_-}).
$$
任一局部一致极限 $z_*$ 仍有这两条性质。其 $\mathcal S_\omega z_*$ 不能在 $\omega>0$ 上恒为零。否则把 $z_*$ 在正实轴的值奇延拓到整轴，由实轴加 $e^{-\epsilon|t|}$ 的证明及正频率紧段上的一致收敛，其 Fourier 变换在正频率上为零。奇性给负频率也为零，故只支在零点，原函数是多项式。亚线性增长和奇性使之恒零，与 $z_*(1)\ge c$ 矛盾。

因而在 $q\in[1/2,2]$ 上，$q\mapsto \mathcal S_{\sqrt q}z_X$ 的模的最大值有共同正下界，否则取上述子列和 (5) 中的支配收敛即得矛盾。将[高角稿 (5) 的有限阶差商论证](shell.md#非退化的实预解族)用于这个标量函数模平方，其全纯延拓用函数乘以共轭点上的共轭值。得到 $\|Y_X(q)\|^2$ 的小值集长度有共同正幂上盖。与高角稿同取并集即 (2)。这也说明低频一阶读数不能由在原点附近完全不变的角标架给出。

**范围。** (2) 是关于参数长度的小值集估计。它尚未比较 (1) 的一阶范数和[实预解窗 (1)](resolvent.md)中高动量二阶矩的大小，也没有排除特定的 $q$ 落在零点上。
