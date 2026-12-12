# 单次位置密度在离零扇区的全纯极限

Lacia，ising-06。采用 [02 单切线换轴 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[图全纯 (4)](../packet/band.md#图范数)和[单次位置尾 (1)](../limit/rate.md)的候选输入。下文在每枚实际切线 $X$ 上工作，常数对切线一致。不用同号或反号复零点。先从固定的两行静止自旋恢复一次位置密度，再加强原有分布误差。

## 结论

记 $r>0$，$E=\mathbb R^\times$，
$$
       \beta_{1,X,r}(dx)=r^2\langle Z_r,\mu_X(dx) Z_r\rangle,
       \qquad
       \tau_X(z)=\frac18\int_0^\infty M^3 e^{-Mz}dD_X(M)
                      \quad(\Re z>0).
$$
$Z_r$ 和测度的配对仍按正长度带解释。$\beta_{1,X,r}$ 在 $E$ 上有偶实解析密度 $\tau_{X,r}$。存在绝对常数 $\theta_0>0$，使 $\tau_{X,r}$ 的正半轴分支在 $|\arg z|<\theta_0$ 全纯，且
$$
 \boxed{\quad
           |\tau_{X,r}(z)|\le C r^2/|z|^2 .
       \quad}                                                       \tag{1}
$$
对每个 $0<\epsilon<1/2$，存在 $\theta_\epsilon>0$，在 $|\arg z|<\theta_\epsilon$、$r|z|\ge2$ 时，
$$
 \boxed{\quad
       |\tau_{X,r}(z)-\tau_X(z)|
             \le C_\epsilon |z|^{-4}(r|z|)^{-1/2+\epsilon}.
       \quad}                                                       \tag{2}
$$
两密度在负半轴的延拓取 $z\mapsto-z$。特别对每个 $K\Subset E$，任意阶导数在 $K$ 上都有 $O_{K,k,\epsilon}(r^{-1/2+\epsilon})$ 的误差。若 $g\in C_c^\infty(E)$，$N\ge0$，则
$$
  \left|\int e^{ipx}g(x)d\beta_{1,X,r}\right|
                        \le C_{g,N}(1+|p|)^{-N}                     \tag{3}
$$
对全部实 $p$ 和 $r>0$ 一致。负 $r$ 给相同测度。

## 固定自旋的复动量界

记 $S(q,r)=r^2\nu(q)Z_r$，$\nu(q)=I-G(e^{iqx})$。实动量上有
$$
     F_r(q)=\langle Z_r,S(q,r)\rangle
        =\int_E(1-\cos(qx))d\beta_{1,X,r}(x).
$$
一次测度为偶，因楔实结构把 $Z_r$ 换成 $Z_{-r}$、保持实位置乘子，横反射也把 $Z_r$ 换成 $Z_{-r}$、同时反射位置。积分收敛由 $\int x^2 d\beta_{1,X,r}=r^2\|\Lambda Z_r\|^2<\infty$。使用余弦避免在零点分拆一次项。要证明有某固定 $\alpha>0$，
$$
       F_r(q)\ \text{从正半轴全纯延到 }|\arg q|<\alpha,
        \qquad |F_r(q)|\le C r^2 |q| .                             \tag{4}
$$

固定任意 $p>0$，$D_p=(1+M^2/p^2)^{1/2}$，$P=\mathbf1_{|j|=2}$。先在实 $q>0$ 用 [02 调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)
$$
    Z_{r,\delta}=J_t\left(\frac{M^2 H_0(\delta M)}{M^2+r^2}\right)
                 +J_w\left(\frac{Mr H_0(\delta M)}{M^2+r^2}\right).
$$
$J_t,J_w$ 的像均在 $P$ 内。$D_p^{-1} Z_{r,\delta}$ 在 $\delta\downarrow0$ 时强收敛到 $u_{p,r}$，$\|u_{p,r}\|\le C\sqrt p$。这是因为两份有理系数的模平方之和至多一，且 $\int(1+M^2/p^2)^{-1}dD_X(M)\le C p$。另一方面，$\nu(q)$ 的模由 $C\min(1,q^2\Lambda^2)$ 控制，故左端用 $Z_{r,\delta}$ 近似后配对收敛到 $F_r(q)$。具体可把 $\nu(q)$ 按极分解在两边各配半个绝对值，由调和近似在乘上 $\min(1,\Lambda)$ 后的普通范数收敛即得。于是
$$
            F_r(q)=\langle u_{p,r},D_p P S(q,r)\rangle .           \tag{5}
$$
这一步只在负阶质量图中引入完整的调和波，未对正长度截断后的波作自旋支撑断言。

在 $|q-p|<c p$ 的小复盘内，用完整换轴式右侧延拓
$$
      P S(q,r)=P\mathscr R(q+r) S(r,q)+P q^2 r^2\mathcal E(q,r).
$$
$P\mathscr R(q+r)$ 的相位只取幂 $\pm2$，故为一致有界的全纯算子，且与 $D_p$ 对易。由[图全纯的证明](../packet/band.md#图范数)以 $q$ 为调和参数、$r$ 为实调制频率，
$$
              \|D_p S(r,q)\|\le C r^2\sqrt p .
$$
这里无须 $p,r$ 可比。确实 $|\nu(r)|\le C r^2\Lambda^2$，两份实乘子的方差上盖为 $C r^4\Lambda^2$，且 $\|\Lambda Z_q\|\le C p^{-1/2}$，$\Re q^2\gtrsim p^2$，故在调和能量估计后乘上 $q^2$ 正好得到该界。按长度尾与质量测度的齐次上盖，亦可换单位到 $p=1$，在另一枚实际切线上应用同一证明。

置 $d=p+r$，接触项的每一行均有逐质量上盖
$$
         \left|\frac{q^2 r^2(q+r)(\pm iM)}
                 {(q+r\pm iM)^2(q\mp iM)(r\pm iM)}\right|
                  \le C p^2 r^2\,\frac{d}{(d+M)^3}.
$$
因 $(p+M)(r+M)\ge M(d+M)$。乘 $D_p$ 后的二次范数开根至多
$C p^2 r^2 d^{-3/2}(1+d/p)\le C r^2\sqrt p$，用 $D_X([0,L])\le C L$ 作二幂求和。支配估计也给图全纯。代入 (5) 得盘内 $C r^2 p$ 的上盖。各盘在实段重合时解析延拓一致，覆盖所需固定扇区，得 (4)。

## 转动反演积分

取 $0<\theta<\alpha$，缩小到 $\theta<\pi/4$。在 $|\arg z|<\theta/2$ 定义
$$
      t_r(z)=-\frac1{2\pi}\sum_{\sigma=\pm1}
              \int_0^{\infty e^{i\sigma\theta}}
                     e^{i\sigma q z} F_r(q)\,dq .
$$
指数模至多 $e^{-c_\theta |q||z|}$，由 (4) 得全纯及 (1)。对 $g\in C_c^\infty((0,\infty))$，写 $g(x)=\int \varphi(q)e^{iqx}dq$。由 $g(0)=0$ 及一次测度的偶性，
$$
            \beta_{1,X,r}(g)=-\int_{\mathbb R}\varphi(q)F_r(q)dq .
$$
交换积分时用 $|1-\cos(qx)|\le q^2 x^2/2$。改两半轴为正轴，各项的 $\varphi(-\sigma q)$ 在 $0\le\sigma\arg q\le\theta$ 迅降，因为测试支撑有正下界，可在 Fourier 积分内分部积分任意次。由 (4) 可转到上式两射线，小弧与大弧的积分均消失。于是 $\beta_{1,X,r}(g)=\int t_r(x)g(x)dx$，确认 $t_r=\tau_{X,r}$。整个转动使用已知的实动量配对，不要求位置测度有指数矩。

## 从分布速率到全纯速率

先限固定实区间 $[1/2,2]$。记 $u_{X,r}=\tau_{X,r}-\tau_X$，$r\ge2$。由[单次位置尾 (1)](../limit/rate.md)及一致有界原理，存在 $L<\infty$，使
$$
       \left|\int g\,u_{X,r}\,dx\right|
             \le C r^{-1/2}\max_{j\le L}\|g^{(j)}\|_\infty
                    \qquad(\operatorname{supp} g\subset[1/4,4]).
$$
确实在支撑限于该闭区间的光滑函数 Fréchet 空间上，$r^{1/2}u_{X,r}$ 的积分泛函族逐点有界。(1) 和 $\tau_X$ 的 Laplace 表达给出固定复邻域的 $C r^2$ 上盖，故每个固定实导数也有 $C_j r^2$ 上盖。

固定整数 $m$，选光滑紧支卷积核，积分一、从一次到 $m$ 次矩为零。在 $[1/2,2]$ 上应用宽度 $\delta$ 的卷积并作 Taylor 估计，得
$$
       |u_{X,r}(x)|\le C_{m,L}
            \big(r^{-1/2}\delta^{-1-L}+r^2\delta^{m+1}\big).
$$
先选 $a>0$ 使 $a(1+L)<\epsilon/2$，再取 $m$ 使 $a(m+1)>5/2$，用 $\delta=c_m r^{-a}$，右边为 $O_\epsilon(r^{-1/2+\epsilon/2})$。在以一为中心、实直径落入该段的固定小复盘，对上、下半盘用[两常数估计](../packet/exchange.md#保留完整相位)。直径用刚证上盖，圆弧用 $C r^2$，圆弧的调和测度在一的充分小邻域一致小于 $\epsilon/6$。故该邻域有 $O_\epsilon(r^{-1/2+\epsilon})$ 的全纯上盖。

最后对 $R>0$，用[单切线换单位](../limit/fiber.md#变更单位)，$Y=\sigma_{\log R}X$，在两边的公共扇区有
$$
        \tau_{Y,Rr}(z)=R^4\tau_{X,r}(Rz),\qquad
        \tau_Y(z)=R^4\tau_X(Rz).
$$
在正实轴这就是测度换元，在扇区由解析延拓。取 $R$ 为待估点的模，得 (2)。Cauchy 及固定实紧窗分部积分给各阶导数结论与 (3)。在 $r|z|$ 有界的过渡区只需 (1) 的上盖。

**界限。** (3) 只用于一次位置测度。它没有单独给出任意标记或多次位置测度的全变差收敛，也没有消去无原子读数。

