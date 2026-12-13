# 应力两偏振除去二阶零点后的首项

Lacia，ising-max-02。题定模型每条实际切线。接[双磁 (1)–(4)](chord.md)、[全角应力 (1)](../tile/even.md)、06 [剪切势 (1)–(4)、(10)][disk]及[平面积分剪切 (4)][shear]（Git blob 638e0b605b65、11f0aed6291c）及其候选输入。$y<z$ 在两个固定正距有界区间 $I,J$，$r=z-y,w=(Y-y)/r$。剪切质量测度用 $dD(m)=d\rho_{2,X}(m)$，$D([0,u])\asymp u$。$\Pi_X(q;r,w)$ 是 06 的磁热配对，不是谱投影。Fourier 变换一律负号无前因子，逆变换每维除 $2\pi$。

## 两次原函数

将双磁稿的 $L_X(r,w)$ 在 $[0,1]$ 外延零，定义同一支撑内的分布
$$
               \partial_w^2 A_X(r,w)=L_X(r,w) .                      \tag{1}
$$
因零与一次矩均为零，两次积分后在两端之外仍为零，且这种解唯一。$A_X$ 关于中点对称。以下也记
$$
      l_X(y,z;Y)=-r A_X(r,w),\qquad
                 -\partial_Y^2 l_X=r^{-1} L_X(r,w).
$$
在 $r$ 正紧、$w$ 取闭段外略大区间时，$A_X$ 的固定有限分布阶和常数可全族统一，由双磁稿 (4) 和固定盒的 $Y$ 图估计。对于 $\eta\in L^2(I\times J)$，积分端点后以下式子用下标 $\eta$ 表示。设 $2\beta-1<s<1/2$，$\Phi(k,m)$ 为 06 剪切势，即
$$
     (J_t^*+iJ_w^*)\widehat\zeta(k)=(k-im)^2\Phi(k,m),
       \qquad \widehat l_X(k)=k^{-2}\mathcal F_Y[r^{-1} L_X](k).
$$
则 $\|l_{X,\eta}\|_{H^{2-s}_Y}\le C\|\eta\|_2$，并有统一 $\eta_0>0$，对 $0<u\le1$，
$$
 \boxed{\qquad
    \int_0^u\|\check\Phi_\eta(\cdot,m)-l_{X,\eta}\|_{H^{2-s}_Y}^2
                       \,dD(m)\le C u^{1+2\eta_0}\|\eta\|_2^2 .
 \qquad}                                                            \tag{2}
$$
$\check\Phi$ 为关于 $k$ 的逆变换。未要求 $D$ 有密度。

证明。由半圆支撑，$\zeta_\eta$ 在 $Y,\Lambda$ 都有共同紧支，在 $(1+k^2+M^2)^{-s/2}$ 图中范数至多 $C\|\eta\|_2$。按双磁稿末段的 $a_0(M)$ 平滑，有
$$
           \int (1+k^2)^{-s}
                 \|a_0(M)\widehat\zeta_\eta(k)\|^2\,dk\le C\|\eta\|_2^2 .
$$
内部长度上端仍固定。作用全角应力稿 (1)，再除去低带上的 $a_0(M)$，得
$$
 \int_0^u
    \|(k-im)^2\Phi_\eta(k,m)-k^2\widehat l_{X,\eta}(k)\|_{H^{-s}_Y}^2
                dD(m)\le C u^{1+2\eta_0}\|\eta\|_2^2 .             \tag{3}
$$
这里 $H^{-s}_Y$ 对频率函数表示带权 Fourier 范数，单独的 $k^2\widehat l_{X,\eta}$ 也按系数上盖有 $H^{-s}$ 范数 $\le C\|\eta\|_2$。两行主项由 $J_t^*U=1,\ J_w^*U=0$ 及双磁稿 (4) 固定。

依 06 剪切势 (4) 的支撑证明，$\check\Phi_\eta(\cdot,m)$ 支在两窗的共同凸包，$l_{X,\eta}$ 同样。对这些紧支分布，$(k-im)^{-2}$ 在其原像上可用单侧卷积核 $-Y e^{-mY}\mathbf1_{Y\ge0}$ 乘远处紧截断代替，输出另乘凸包附近的平台。该核将 $H^{-s}$ 送到 $H^{2-s}$，在 $0\le m\le1$ 与 $m=0$ 的算子范数差为 $O(m)$，因截断核二阶分布导数总变差有相同上盖。$m=0$ 时按紧支原函数使用。故由 (3) 得 (2)。没有直接在 $k=0$ 除以频率的平方。

## 宽位置及小频率

写
$$
      k_X(x)=\int m^3e^{-m|x|}dD(m),\qquad
      B_X(q)=\int \frac{q}{m^2+q^2}\,dD(m)\quad(q>0).
$$
对 $x\ne0$，记 $\pi_X(x;r,w)=\mathcal F^{-1}_{q\to x}\Pi_X(q;r,w)$。在 $r$ 正紧、整个 $w$ 轴上按分布读，$[0,1]$ 外取零。则
$$
 \boxed{\begin{aligned}
   \pi_X(x;r,w)&=-r^{-1}\int m^3e^{-m|x|}\check\Phi(y,z;Y,m)dD(m),\\
   \pi_X(x;r,w)&=A_X(r,w)k_X(x)+O(|x|^{-4-\eta_0})\quad(|x|\ge1).
 \end{aligned}}                                                     \tag{4}
$$
同样可取任意固定阶 $x$ 导数，误差每阶多一个负幂。还有
$$
   \Pi_X(q;r,w)=\Pi_X(0;r,w)+2q^2 f_X^{\rm sh}(y,z;Y)/r
              +2|q|^3 B_X(|q|) A_X(r,w)
                         +O(|q|^{3+\eta_0}) .                       \tag{5}
$$
$f_X^{\rm sh}=\int\check\Phi\,dD$ 是 06 剪切势在余弦时间零的值，与双磁稿的双镜正性函数不同。可将 $\eta_0$ 减小。

确实 06 平面积分剪切 (4) 在包括端点的全轴上给
$$
     \Pi_X(q)-\Pi_X(0)
                 =\frac{2q^2}r\int\frac{m^2}{m^2+q^2}\check\Phi\,dD .
$$
第一行直接作逆变换，因 $q^2m^2/(m^2+q^2)=m^2-m^4/(m^2+q^2)$，在远离零的测试上第一项不贡献。先限质量正紧再用 06 (4) 的平方积分上盖。$m\le1$ 时用 (2) 逐二幂带得第二行，其余有指数衰减。相同办法对
$-2q^4\int(\check\Phi-l_X)/(m^2+q^2)dD/r$ 求和即得 (5)，$m>1$ 时费用 $O(q^4)$。把上述 $\eta$ 与 $Y$ 的分开测试推到任意 $r,w$ 测试，只需选固定中心概率窗、有限个 $I,J$ 和 $Y$ 平台，在固定盒展开 Fourier 级数；按 (2) 只需固定有限阶半范数，无需从双磁点逐点取值。

[disk]: ../../20261211-c4-06-exterior-response/recovery/disk.md
[shear]: ../../20261211-c4-06-exterior-response/recovery/shear.md
