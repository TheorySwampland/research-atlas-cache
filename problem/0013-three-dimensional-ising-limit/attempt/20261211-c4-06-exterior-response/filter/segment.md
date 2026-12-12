# 逆质量迹在两磁点之间的线段缺陷

取任一真实切线 $X$，不假定尺度律。采用 t15m [半空间逆质量 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)、t13t [点代表](../../20261211-conformal-locality/local/point.md)、[区域比较](../../20261211-conformal-locality/field/base.md)、[分离插入](../../20261211-conformal-locality/stress/separated.md)、[任意磁阶接触 (1)–(5)](../../20261211-conformal-locality/stress/contact.md) 的候选输入。记 $K(r)$ 为二点，$g(r)=\sqrt{K(r)}$。另用 t13s [严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)，取 $1/2<\alpha\le\beta<3/4$，特别 $g(r)\lesssim r^{-\beta}$ 于 $0<r\le1$。以下所有分布均限制在 $y\ne z$ 的开集。$\Delta_x$ 表欧氏坐标的二阶导数之和，$a$ 是应力接触项所选的磁量纲。

## 结论

在 $x\notin[y,z]$，用半空间逆质量泛函定义
$Q(x;y,z)=Q_x(X(y)X(z))$。下面给出其穿过线段的分布延拓，写
$$
 \mathcal D_a(x;y,z)=\Delta_x Q(x;y,z)-
              \langle\Theta_a(x)X(y)X(z)\rangle ,
 \qquad \Theta_a=\operatorname{tr}T_a .
$$

取 $r=|z-y|>0$，$e=(z-y)/r$。存在关于 $r,\ell$ 的实分布 $\Lambda_a$，支在 $0\le\ell\le r$，使

$$
 \boxed{\displaystyle
 \langle\mathcal D_a,\phi\rangle
   =\left\langle \Lambda_a(r,\ell),\,
       r^2\int_{\mathbb R^3}\!\int_{S^2}
              \phi(y+\ell e,y,y+re)\,de\,dy\right\rangle .}            \tag{1}
$$

$de$ 是通常球面积元。没有垂直于线段的测试函数导数。**未声称 $\Lambda_a$ 是测度。** 总量及其对接触选择的依赖为

$$
 \boxed{\begin{aligned}
   \int\Lambda_a(r,\ell)\,d\ell
       &=-rK'(r)-2aK(r),\\
   \Lambda_a-\Lambda_b
       &=-(a-b)K(r)\big(\delta_0(\ell)+\delta_r(\ell)\big).
 \end{aligned}}                                                       \tag{2}
$$

第一式按 $r$ 的分布理解。在线段内部，$\Lambda_a$ 是下面 (6) 的对数奇点系数乘 $2\pi$，与 $a$ 无关。若内段上 $\Lambda_a=0$，则只能有

$$
    \Lambda_a(r,\ell)=
       \left(-\tfrac12rK'(r)-aK(r)\right)
                             \big(\delta_0(\ell)+\delta_r(\ell)\big). \tag{3}
$$

(3) 排除了沿线段方向的端点导数。仍没有证明内段消失，或存在常数 $a$ 使 (2) 首行恒为零。后者等价于本切线二点为纯幂，尚需另证全律的尺度协变。

## 穿孔区域与纵向平均

对固定 $x\notin[y,z]$，在 $x$ 与线段之间选一平面，距双方均为严格正数。用 [半空间稿 (4)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md) 的平面二次向量 $q$ 与两个磁点的各自小壳代表配对。可先取缩小概率窗，由该稿的相容性知读数不依赖所用平面。再用[点代表](../../20261211-conformal-locality/local/point.md)的磁插入版本取极限。等价地，对每个远离线段的 $x$ 都在两个磁点各自的小邻域取固定壳，位置变化在壳内进行。两端点代表随位置光滑，$q$ 在该平面外随 $x$ 光滑。因此所得是光滑函数，且
$\Delta_x Q=\langle\Theta_a(x)X(y)X(z)\rangle$。平移和正交变换不变性由各次投影及其相容性得到。

令 $e,n$ 为两个垂直单位向量。对 $s<t$ 写
$$
       q_\rho(s,t)=Q(\rho n;s e,t e),\qquad \rho>0 .
$$
这是无方向选择的标量。固定有界闭区间 $I<J$，二者留正间距。可以进一步分成有限个短区间，使包含两个区间的细管各在一枚分离小球内。对任意 $0<\rho\ll1$，$\varphi,\psi$ 分别支在 $I,J$，有

$$
 \left|\int \varphi(s)\psi(t)q_\rho(s,t)\,ds\,dt\right|
     \le C_{I,J}\rho^{-2\beta}\|\varphi\|_2\|\psi\|_2 .               \tag{4}
$$

事实上取平面 $u\cdot n=\rho/2$，$q$ 的二次范数至多 $C/\rho$。在 $s e$ 附近取半径 $\rho/16$ 的磁壳代表 $M_s$，一致上盖 $C\rho^{-\beta}$，取平移相同模板。若 $|s-s'|>\rho/2$，则 $E M_s M_{s'}=K(|s-s'|)$。其余位置直接用上确界。由
$$
 \sup_{s\in I}\int_I |E M_s M_{s'}|ds'
       \lesssim\rho^{1-2\beta}+\int_{\rho/2}^{1}u^{-2\beta}du+O_I(1)
       \lesssim_I\rho^{1-2\beta}
$$
得 $\|\int \varphi(s)M_s ds\|_2\lesssim \rho^{1/2-\beta}\|\varphi\|_2$。另一端同理。两管资料的相对密度有共同上界，使两份积分的乘积二次范数至多各自二次范数之积乘常数。和 $q$ 作 Cauchy 即得 (4)。如其中一枚窗只占长 $O(\epsilon)$ 的区间，且上确界为一，对应的二次范数还含 $\sqrt\epsilon$。

## 延拓

在 $y,w=x-y,z$ 坐标写 $z=y+re$、$w=\ell e+\rho n$，$n$ 在 $e^\perp$ 的单位圆上。把紧支光滑测试 $\phi$ 对共同平移、$e,n$ 积分，得到
$$
 \Phi(r,\ell,\rho)=r^2\!\int\!\!\int\!\!\int
              \phi(y+\ell e+\rho n,y,y+re)\,dy\,de\,\frac{dn}{2\pi}.
$$
其关于 $\rho$ 的光滑延拓为偶函数。定义

$$
     \langle Q,\phi\rangle =
          2\pi\int_0^\infty \rho\,
              \big\langle q_\rho(s,t),\Phi(t-s,-s,\rho)\big\rangle
                          d\rho .                                    \tag{5}
$$

由 (4)，光滑测试下内配对为 $O(\rho^{-2\beta})$。对非张量测试，在固定 $I\times J$ 上先用稍大的两窗作支撑截断，再在长方形上将测试作 Fourier 级数，两窗的二次范数不随频率改变，系数绝对和由有限个 $s,t$ 导数支付。紧支范围只须有限片。故 (5) 绝对收敛，此处指先作纵向测试后的一维积分。它也等于删去半径趋零的横向细管时的分布极限，未使用点态绝对可积性。

在线段内侧的任一紧长方形 $s<0<t$，用 $x$ 的纵向导数等于 $-(\partial_s+\partial_t)$，有
$$
  \rho^{-1}\partial_\rho(\rho\partial_\rho q_\rho)
       = \langle\Theta_a(\rho n)X(s e)X(t e)\rangle
                        -(\partial_s+\partial_t)^2 q_\rho .
$$
右边第一项光滑有界，第二项按 (4) 是 $O(\rho^{-2\beta})$ 的分布。乘 $\rho$ 后从零积分两次，得到固定的实分布 $L,B$，满足

$$
 \begin{aligned}
    \rho\,\partial_\rho q_\rho&=L+O(\rho^{2-2\beta}),\\
               q_\rho&=L\log\rho+B+O(\rho^{2-2\beta}).
 \end{aligned}                                                       \tag{6}
$$

每个余项以长方形上一固定有限阶的测试半范数控制。将 (5) 与 $\Delta_x\phi$ 配对并沿 $\rho$ 分部积分，内边界项是 $2\pi L$ 乘轴上测试，另一项因 $\rho\log\rho\to0$ 消失。故 (1) 中在 $0<\ell<r$ 的密度按分布恰为 $2\pi L(-\ell,r-\ell)$。

## 不产生横向导数

只需证明 $\mathcal D_a$ 消去轴上为零的全部光滑测试。先在固定 $y,z$ 对 $x-y$ 绕 $e$ 的转动平均，因分布的共同平移、旋转不变性及 $y\ne z$，等价于先作 (5) 中的平均。具体地，在坐标 $(y,e,r,\ell,w_\perp)$ 中，平移不变给 $dy$ 因子，球面动标架的 Haar 平均给 $e$ 和法圆同时转动的平均，固定 $e$ 的稳定群使 $w_\perp$ 的角平均不改值。轴上为零的测试于是含有因子 $\rho^2$。这也可逐片由平滑偶 Taylor 展开得到。

取 $\chi$ 为在零点附近恒一的径向光滑紧支截断，给该测试再乘 $\chi(\rho/\epsilon)$。因缺陷只支在线段上，值不变。对 $\Delta_x Q$，移动 Laplace 算子到测试上。$x$ 的两阶导数由 $\rho^2$ 支付，所有纵向导数仍有一致上盖。由 (4)–(5) 得到 $O(\epsilon^{2-2\beta})$。

对 $\Theta_a$ 项，先在 $|x-y|\lesssim\epsilon$ 和 $|x-z|\lesssim\epsilon$ 作光滑分割。余部在每个端点附近用分离代表给 $C|x-y|^{-3-\beta}$ 或其 $z$ 版本，离开两端后有界。带 $\rho^2$ 的管内积分为 $O(\epsilon^{2-\beta})$。端点处需要包括接触项，不能只用这个分离上盖。下面说明端点趋零。

以 $y$ 为例，端点测试是
$\epsilon^2 \Psi_\epsilon(y,z,(x-y)/\epsilon)$，
其中 $\Psi_\epsilon$ 各阶导数一致有界，支撑固定，$y,z$ 相互分离。这来自
$\rho^2=|(I-ee^\top)(x-y)|^2$ 和光滑径向截断。按最后一个变量作 Fourier 反演，将余下的 $y,z$ 在固定盒上作 Fourier 级数并乘固定支撑窗，得到分离张量。$x$ 侧加在所需区域恒一的固定截断。$x$ 窗的 $C^2$ 范数至多 $C(1+|\xi|)^2$，其中 $\xi$ 是最后一个变量的频率，已把 $\epsilon^2$ 放在该窗上。两磁窗只用上确界，系数按所有频率任意快衰减。由[接触稿 (1)](../../20261211-conformal-locality/stress/contact.md)，先将应力换成固定观测长度 $b$ 的近似，误差一致为 $O(b^\eta)$，其中 $\eta>0$ 是该稿中的幂。

在固定 $b$，张量的局部二次范数有界。给定 $x$，在 $y,z$ 上对白噪声扣除自身配对的磁二次式按测试核的 $L^2(dy\,dz)$ 范数有二次上界，常数允许依赖 $b$ 和支撑。对纯磁部分用 Wick 四点上盖，直接配对的一项用 $K\in L^2_{\rm loc}$，交叉两项用 $K$ 的局部卷积算子范数。混合及纯噪声项用一次和二次 Gaussian 等距。端点测试的此范数一致趋零。故在固定 $b$ 先令 $\epsilon\to0$，再令 $b\to0$，得到零。$z$ 端相同。这排除了横向导数项，给出 (1)。换言之，取任一固定横向截断将轴上光滑测试延拓，再由上述消失性知与所取截断无关。沿轴的支撑自动限在线段内。

## 总量

将 $x$ 用 $\chi(|x|/R)$ 截断，$y,z$ 在固定分离紧集。对充分大的 $R$，(1) 读出的总量已与 $R$ 无关。对 $\Delta_x Q$ 将导数移到截断。按[半空间稿 (6)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)，两个磁点在固定小壳上的有界代表之积作为中心化或未经中心化的偶读数，$Q$ 在远处至多 $C R^{-1-2\alpha}$。故贡献为 $O(R^{-2\alpha})$。

对应力项取速度 $v(x)=\chi(|x|/R)x$。其对称梯度减去 $\chi I$ 只支在远环带，且有一致上界。分离处应力点在半径 $cR$ 的壳上有中心化翻号偶代表，上盖 $CR^{-3}$，与固定内读数配对按偶混合再多 $R^{-2\alpha}$。故远环带总误差趋零。按[接触 Ward (3)](../../20261211-conformal-locality/stress/contact.md)，整个应变的配对恰为 $(rK'(r)+2aK(r))$，得到 (2) 首行。第二行来自同稿 (4)。

## 若没有内段缺陷

现设 $\Lambda_a$ 只在两个端点有支撑。需排除轴向的 $\delta'$ 等项。考察紧支的 $y,z$ 远离重合，给定平滑向量 $b(y,z)$，测试
$$
     \phi_\epsilon=(b(y,z)\cdot(x-y))\,
                 \chi(|x-y|/\epsilon)\, .
$$
在 $\Delta_x Q$ 的配对中，给测试作轴向转动平均后，只留下 $b\cdot e$ 项。两次微分后 $\ell$ 在长度 $O(\epsilon)$ 内，振幅 $O(1/\epsilon)$，缩回 $\ell/\epsilon$ 坐标后所有纵向导数都由同一振幅支付。在每个固定分离区间使用 (4)，缩回后的 Fourier 展开只多一枚长度 $O(\epsilon)$ 的 $s$ 窗，故内配对为 $O(\epsilon^{-1/2}\rho^{-2\beta})$。按 (5) 积到 $C\epsilon$ 得 $O(\epsilon^{3/2-2\beta})=o(1)$。这里真正使用了 $\beta<3/4$。

对迹接触，写 $w=x-y$，取紧支特殊共形速度
$$
   v(x)=\big((b\cdot w)w-\tfrac12 |w|^2 b\big)\chi(|w|/\epsilon).
$$
未触及截断时应变恰为 $(b\cdot w)I$。截断导数项在端点外有正距的 $\epsilon$ 环带，振幅 $O(\epsilon)$，配对用 $C\epsilon^{-3-\beta}$ 的分离界再乘体积，故为 $O(\epsilon^{1-\beta})$。整个应变按接触 Ward 配对为零，因为 $v,\operatorname{div}_x v$ 在 $x=y,z$ 都为零。这里的 $y,z$ 是速度中的参数，按联合测试的分布 Ward 公式，$y,z$ 的导数落在原二点核上，不误微分参数。故 $\mathcal D_a(\phi_\epsilon)\to0$。二次及以上端点余项可直接用前面 $\epsilon^2\Psi_\epsilon$ 的估计。$z$ 端同理。对支在端点的分布，任一在该端为零的轴向测试可按上述一次与二次余项处理，因而只余端点质量。两磁腿可交换，两端质量相同，(2) 给出 (3)。

## 尚未解决

(6) 没有给 $L=0$。即使 (3) 成立，也没有把系数对 $K(r)$ 的比值固定为常数。上述推导只处理两枚磁点。当磁标更多时，凸包一般含有体积，不能直接套用此处的轴向转动和一维平均。
