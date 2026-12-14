# 真薄窗内有固定光向长度的磁波

接[削角稿 (1)–(3)](notch.md)。使用 t16w [磁质量 (1)][scalar]、[锐面能量 (1)–(3)][energy]、[直臂二阶响应 (1)–(5)](responsebound.md)和[贴锥窗第 2、5 节](mantle.md)的候选前提。记 $H$ 为物理时间生成元，$\delta_+<1/4$ 为磁维数上幂减 $1/2$。本篇不要求 $g(X)<\infty$，也不要求伸缩协变或真实开窗自身有矩阵穷尽。

## 1　真实位置和三档代价

用 $r\in I\Subset(0,\infty)$、$n(\theta)=(-\cos\theta,\sin\theta)$。固定光滑非负概率密度 $l,j$，分别紧支于 $(-1,1)$ 和 $(0,1)$，令 $l_\lambda(\theta)=\lambda^{-1}l(\theta/\lambda)$。取 $\psi$ 为实光滑测试，先限支撑于 $(0,1/4)$。取磁场真空波
$$
  \xi_{\lambda,\epsilon}(r)=
  \int\psi(\sigma)l_\lambda(\theta) j(z)
      \phi\big(r\sigma,\,r(1+\sigma+\epsilon z)n(\theta)\big)\Omega
                                          \,d\sigma\,d\theta\,dz . \tag{1}
$$
即先按零时面的平移像作普通面窗再积分。$\epsilon>0$ 时这也是一枚普通体窗。取 $a_\lambda$ 在 $|\theta|\le\lambda$ 上为 $3/2$，在 $|\theta|\ge 3\lambda/2$ 为一，中间光滑过渡。对小 $\epsilon$，(1) 严格内含[贴锥窗 (1)](mantle.md)的 $P_\epsilon(a_\lambda)$。另一片用 $P_\epsilon(b_{\lambda,L})$，$L\ge2$ 有限。两弧正距。记给定完整 $D_r$ 的条件互信息为 $d_\epsilon(r;\lambda,L)$，用两端有限矩阵因子的上确界。下文的充分小厚度可以依赖角宽、截平长度和测试支撑。

取
$$
 n_X(v)=\sqrt v K_X(\sqrt v),\qquad
   \mathcal E_{\lambda,L}(\xi;r)=
     \int_0^\infty
       \left\langle\xi,
       (R_{N_{\lambda,L}}(r,p)-R_D(r,p))\xi\right\rangle
                                       \frac{dp}{1+p}.
$$
有如下三个估计。
$$
 \boxed{\begin{aligned}
     \|\xi_{\lambda,\epsilon}(r)\|^2
                      &\le C\lambda^{-1} n_X(\epsilon),\\
     \|(1+H)^{-\gamma}\xi_{\lambda,\epsilon}(r)\|
                      &\le C_\gamma\lambda^{-1/2}
                                    &&(\gamma>\delta_+/2),\\
     \mathcal E_{\lambda,L}(\xi_{\lambda,\epsilon}(r);r)
                      &\le C\lambda^{-1}n_X(\epsilon^2)\,
                               d_\epsilon\log^3(e/d_\epsilon)
                                    &&(0<d_\epsilon<1/4).
 \end{aligned}}                                                      \tag{2}
$$
零条件量时末行按零读。常数可依赖 $I,\psi,l,j$，无需依赖 $X$。注意两个不同的磁倍率。第一行是整枚体窗的方差，第三行保守地只用单面方差。$\delta_+<1/4$ 使
$$
                 n_X(\epsilon^2)\lesssim\epsilon^{-2\delta_+}
                                      =o(\epsilon^{-1/2}).
$$
因而即使只有严格小于半次的某一正幂预算也可能足够，精确条件见[下界稿](rate.md)。

## 2　先积纵向再读横向

对质量 $m$、空间动量模 $q$、能量 $E=\sqrt{q^2+m^2}$，以 $\varphi$ 表动量方向，角坐标也从 $-e_x$ 量起。固定厚度变量 $z$ 时，(1) 中 $\sigma$ 的相位为
$r\sigma(E-q\cos(\theta-\varphi))$。剩余相位与 $\epsilon r z$ 相乘的只有 $-q\cos(\theta-\varphi)$。故先在 $\sigma,z$ 上用快速下降，再取角向二次范数，有任意固定大 $N$ 的界
$$
  \|\widehat \xi_{\lambda,\epsilon}(q,\cdot,m)\|_{L^2_\varphi}
     \le C_N\|l_\lambda\|_2
       (1+q)^{-1/2}(1+E-q)^{-N}(1+\epsilon q)^{-N}.
                                                                    \tag{3}
$$
确实在 $\cos(\theta-\varphi)>1/2$ 时 $z$ 的变换给最后一因子，其余地方可从第一变换多取 $q$ 的幂。在角向卷积的核上，保留 $(1+q\,\operatorname{dist}(\theta-\varphi,2\pi\mathbb Z)^2)^{-2}$ 作一次范数，代价 $O((1+q)^{-1/2})$。Young 不等式因此只用 $\|l_\lambda\|_2$，不损失角导数。

单磁测度是 $q\,dq\,d\varphi\,d\rho_X(m)/E$。在 $q\asymp Q\ge1$，(3) 平方积分的上盖为
$$
             C_N\lambda^{-1} (1+\epsilon Q)^{-N}
                                      n_X(1/Q).
$$
因为 $m\le\sqrt Q$ 的质量总量由 $C n_X(1/Q)$ 控制。在其上按 $m/\sqrt Q$ 二幂分段，$E-q=m^2/(E+q)$ 至少随分段倍率线性增长，滑动上幂足够求和。$q\le1$ 由 $q/E\le1$ 和大质量降幂处理。到 $Q\asymp1/\epsilon$ 的和用滑动下幂 $\delta_->0$，其后用上幂和快速降幂，得 (2) 首行。乘 $(1+E)^{-2\gamma}$ 可不用厚度因子直接求和，得第二行。实际上在该负阶图中，对固定 $\lambda$ 可直接令 $\epsilon\downarrow0$。

## 3　不用曲面次高斯假设

固定 $\sigma$ 时，(1) 去掉 $\psi$ 的一片是普通顶时刻 $r\sigma$ 的非负面窗。面积密度至多 $C/(\epsilon\lambda)$，支于径向宽 $O(\epsilon)$、角向宽 $O(\lambda)$。由真二点及滑动幂，
$$
     V_{\rm slice}
       \le \frac C{\epsilon\lambda}\int_0^{C\epsilon}\!\!dx
                       \int_0^C K_X\big(\sqrt{x^2+y^2}\big)dy
       \le C'\lambda^{-1}\epsilon K_X(\epsilon).
$$
第二步在距离 $\epsilon$ 以下用 $1+2\delta_+<2$，以上在角向用 $1+2\delta_->1$，固定长度倍率由 $I$ 控制。每片都有以自身标准差为单位的共同次高斯尾，由平移协变及非负磁窗 Wick 上盖。没有把不同时间的场当作可同时测量的随机变量。

说明如何应用[二阶响应 (5)](responsebound.md)。在第一窗内取包含该面窗支撑的开面小片，余量可随 $\epsilon,\lambda$ 改变。用该片内部矩阵逼近，第二窗用[贴锥窗第 5 节](mantle.md)的图形，保持它在已给的厚度内，再使图逼近锥面。每次对 $B=D_r$ 和 $B$ 并第二臂应用该二阶式。条件量均至多 $d_\epsilon$。对固定 $L$，分片图可将斜率取得任意近一，使得每个 $N_{\lambda,L}(r)$ 内紧含的菱形最终都被覆盖。无需在该处已知外极限与内极限相等。图预解的单调性及内穷尽说明，目标二次型不超过这些二次型的下极限。可先对固定内部开域再穷尽，并在正积分内用 Fatou。因此每个 $\sigma$ 的磁片在 $\mathcal E_{\lambda,L}$ 上服从相同的上盖。若实际有限端的条件量小于 $d_\epsilon$，可在二阶式的截断和多项式近似中直接用 $d_\epsilon$ 作共同误差参数。

最后对 $\sqrt{\mathcal E_{\lambda,L}}$ 用三角不等式，在 $\sigma$ 上按 $|\psi|$ 积分即可。可先把 $p$ 截在正紧段，此时为有界二次型，之后再单调去截断。得 (2) 末行。

## 4　到单条射线的另一份负阶图

还要在角宽也去掉时保留信号。这一步只对外面的**完整截锥**用另一种权。将盘左端平移到原点，即坐标改为 $u_0=t-x-r,\ v_0=t+x+r$。采用 02 [射线稿][ray]的频率
$$
     a,b>0,\qquad 2ab=m^2+k^2,\qquad
           \text{相位}=(au_0+bv_0)/\sqrt2-k y .
$$
以下 $b$ 是光向动量。$\lambda,\epsilon\downarrow0$ 时，(1) 在 $(1+b)^{-\alpha}$ 的范数内趋于同一射线波
$$
       \xi_0(r)=\int\psi(\sigma)\Psi(2r\sigma,0,0)\,d\sigma ,
       \qquad 1/4+\delta_+/2<\alpha<1/2 .                          \tag{4}
$$
波只作分布读，不说它在普通空间内。平移坐标改回原点时，向量乘回相应平移酉，权不变。

为证 (4)，固定 $\theta,z$，仍先做 $\sigma$ 积分。这次相位中 $r\sigma/\sqrt2$ 的系数是
$$
 (1+\cos\theta)a+(1-\cos\theta)b-\sqrt2 k\sin\theta
    =\frac{1+\cos\theta}{2b}
                   \big[m^2+(k-\sqrt2 b\tan(\theta/2))^2\big].
$$
在 $b$ 固定的纤维中，取 $k$ 的平移，普通平方范数由
$C\sqrt b\,(b^{\delta_-}+b^{\delta_+})$ 上盖，均匀于小角度及厚度。以 $db/b$ 积分并用权即得可积性。每个 $b$ 的纤维中向量连续，由光滑快降、$k$ 平移的强连续及剩余相位的逐点收敛可见。对 $\theta,z$ 再平均得 (4)，沿任意 $r$ 的固定正紧段都可用同一支配。

这里不可把全能量的 $\gamma>\delta_+/2$ 与只控 $b$ 的 $\alpha>1/4+\delta_+/2$ 交换。前一份用于削角误差，容许角宽的平方根逆幂。后一份直接看到单条发生线，用于[射线恢复](ray.md)。

[scalar]: ../../20261211-conformal-locality/light/scalar.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[ray]: ../../20261211-ising-c4-02-entropy/vertex/ray.md
