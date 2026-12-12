# 对数周期的广义自由标量对照

ising-c4-02，Lacia。本页在单场波的标准实子空间上构造一个可直接计算的对照。它满足 [磁二点加权](weight.md) 和 [截锥谱支撑](scalar.md) 所用的伸缩、楔与截锥关系，却有**有限且严格正的** [Mellin 对数系数](mellin.md#复核后的精确式)。末节验证对应的高斯场不满足整张零时面给定后的条件独立性。它没有给出原格 Ising 的反例。

取 $1/2<d<3/4$、正整数 $n$ 和 $0<\varepsilon<1$。记 $K_*$ 为对照族按磁权平均的截锥模期望极限，$D(\xi)$ 为 [Mellin 稿](mellin.md) 的读数。所得数值为

$$
 \boxed{\displaystyle
 2^{2d+1}K_*=
 \lim_{N\to\infty}\frac1{\log N}\int_1^N D(\xi)\,d\xi
    =n\big(1-\sqrt{1-\varepsilon^2}\big)\tanh(\pi n/2).}             \tag{1}
$$

以下对标准实子空间 $H$ 记 $S_H$ 为 Tomita 对合，$\Delta_H=S_H^*S_H$，$K(H)=-(2\pi)^{-1}\log\Delta_H$。用 $H'$ 表示虚内积正交补。

## 质量调制与磁权

沿用 [磁标量稿 (2)](scalar.md#参考磁波) 的正能量表示。取 $\mathscr H=L^2(db\,dk\,dM/b)$，其中 $b,M>0$，$k\in\mathbb R$，并记

$$
 a=\frac{M^2+k^2}{4b},\qquad E=a+b,\qquad x=\log M,\qquad
 F_0(z)=c_d M^{d-1}\exp(i(a z_u+b z_v-k z_y)).
$$

下标 $0$ 表示未调制的参考波。族参数 $\theta$ 取圆周 $\mathbb R/(2\pi\mathbb Z)$，在需要避免混淆时给族参数加括号。令

$$
 \begin{aligned}
 w_\theta(x)&=1+\varepsilon\cos(nx+\theta),\\
 Z_\theta&=1+\varepsilon\Re\!\left(
          e^{i\theta}\frac{\Gamma(2d-1+in)}{\Gamma(2d-1)}\right),\\
 T_\theta(M)&=\sqrt{w_\theta(x)/Z_\theta},\qquad
 F_{(\theta)}(z)=T_\theta F_0(z).
 \end{aligned}                                                       \tag{2}
$$

$T_\theta$ 为正的乘法算子，它与逆均一致有界。参照 $G$ 的单位，$G_{(\theta)}(r)=\|F_{(\theta)}(i r e_0/2)\|^2$。固定质量时 $dk\,db/b=d^2\mathbf p/E$，其中纵动量为 $a-b$。在动量平面用极坐标积分给 $2\pi e^{-rM}/r$。由 $2\pi c_d^2\Gamma(2d-1)=1$ 得

$$
 G_{(\theta)}(r)=\frac{2\pi c_d^2}{r Z_\theta}
       \int_0^\infty M^{2d-2}w_\theta(\log M)e^{-rM}\,dM
       =r^{-2d}\frac{Z_{\theta-n\log r}}{Z_\theta}.                    \tag{3}
$$

因此 $G_{(\theta)}(1)=1$，任意半径比有统一双侧幂界。Gamma 函数无零点，故没有一个单纤维的二点是纯幂。按单位轴距归一的变换为 $\sigma_t\theta=\theta-nt$。于是

$$
 d\mu(\theta)=Z_\theta\,\frac{d\theta}{2\pi},\qquad
 \int G_{(\theta)}(e^t) f(\theta-nt)\,d\mu(\theta)
            =e^{-2dt}\int f(\theta)\,d\mu(\theta).
$$

这是一条紧周期轨道上的满支撑磁权概率。

## 实子空间与几何

写 $F_0[f]$ 为参考波按实坐标测试 $f$ 的分布积分。对开集 $O$，$H_0(O)$ 为全部 $F_0[f]$、$f\in C_c^\infty(O;\mathbb R)$ 的闭实张成，置 $H_{(\theta)}(O)=T_\theta H_0(O)$。这是调制后的波的相同构造，因为 $T_\theta$ 有界可逆。它们具有平移和正时向 Lorentz 协变性，$T_\theta$ 只依赖质量。类空分离给出虚内积正交。确实，在每个质量片上正能量二点分布在类空间隔取实值，可把该间隔变换到等时再用空间反射。这一性质按非负质量权积分仍成立。非空开集上的复张成稠密，由正能量谱的管域边值唯一性，或先对参考波使用 [楔模群证明](../20261211-ising-c4-08-even-spectrum/parabola.md#一维质量算子) 中的同一稠密性论证再乘 $T_\theta$。

参考楔 $W=\{u<0<v\}$ 的模群为推进，模共轭为 $k\mapsto-k$ 后取复共轭，见 [磁标量稿](scalar.md#支撑) 的半圈论证。$T_\theta$ 与这两者对易，连同其逆保持参考楔实空间，所以

$$
                         H_{(\theta)}(W)=H_0(W).
$$

截锥含有非空开集并含于楔，故也标准。同一楔的正向推进将固定顶点为 $(-1,0,0)$、截于 $u=0$ 的未来截锥送到更小者，半边模包含适用。这里没有假设调制后的截锥等于参考截锥。

在参考空间上定义

$$
 (\mathcal U(t)\zeta)(b,k,M)=e^t\zeta(e^t b,e^t k,e^t M),
                 \qquad \mathcal U(t)=e^{itD_0}.
$$

磁权直积分上的酉伸缩为

$$
 (\widehat{\mathcal U}(t)\zeta)_\theta
   =\sqrt{Z_{\theta-nt}/Z_\theta}\,\mathcal U(t)\zeta_{\theta-nt}.
$$

实际上 $\mathcal U(t)F_0(z)=e^{dt}F_0(e^t z)$，且
$w_{\theta-nt}(x+t)=w_\theta(x)$。因此 $\widehat{\mathcal U}(t)$ 把族点波送到 $e^{dt}F_{(\theta)}(e^t z)$，把实空间直积分送到伸缩后的实空间直积分。参考嵌入 $J$ 为 $\zeta\mapsto(T_\theta\zeta)_\theta$，由 $\int T_\theta^2\,d\mu=1$ 等距，交织推进及伸缩，并把参考实截锥波送入直积分的实截锥。于是 [单向谱支撑](scalar.md#支撑) 和 [Mellin 平方差](mellin.md#精确的平方差) 的全部单场波条件都成立。这里无须对混合真空使用唯一性。

## 参考未来锥

令 $V_+=I^+(0)$，$C$ 为 $(b,k,M)$ 表示中的复共轭。有

$$
           S_{H_0(V_+)}=e^{i\pi d} C e^{-\pi D_0},\qquad
                      K(H_0(V_+))=D_0.                              \tag{4}
$$

为证，取复测试 $f$ 紧含于 $V_+$。$\mathcal U(t)F_0[f]$ 在 $0<\Im t<\pi$ 的延拓按 $e^{dt}F_0(e^t z)$ 作用在窗口下。因 $z$ 在未来锥，指数模不超过一。对实时间坐标反复分部积分给出任意次大能量衰减，在 $\Re t$ 的紧区间上一致。低能量处质量幂平方可积，由 (3) 在未调制时的有限正虚时范数也可看出。因此延拓强连续到上下边。按 $D_0$ 的有界谱带作解析唯一性，得到 $e^{i\pi d} C e^{-\pi D_0}F_0[f]=F_0[\bar f]$。这些复向量稠密且在 $\mathcal U(t)$ 实参数下不变，故为 $e^{-\pi D_0}$ 的图核，可沿群参数作高斯卷积再用有限和逼近。因 $C D_0 C=-D_0$，(4) 右边是闭反线性对合。对图核取不动部分，即得该对合的实空间为 $H_0(V_+)$，这证明 (4)。

## 条带上的乘法算子

记 $u_\theta(x)=\tfrac12\log w_\theta(x)$，其 Fourier 系数为 $u_{\theta,j}$，展开基为 $e^{ijx}$。在 $0\le\Im z\le\pi$ 上取

$$
 F_\theta^{\rm hol}(z)=\sum_{j\in\mathbb Z}
              \frac{2u_{\theta,j}}{1+e^{-\pi j}}e^{ijz},
 \qquad p_\theta(z)=Z_\theta^{-1/2}\exp(F_\theta^{\rm hol}(z)).
$$

$u_\theta$ 为实解析周期函数，系数有指数衰减。负频在系列中另有 $e^{-\pi|j|}$ 的上盖，故系列全纯到闭条带的一个邻域。$p_\theta$ 和倒数在此条带有界，且
$$
       p_\theta(x+i\pi)=\overline{p_\theta(x)},\qquad
             |p_\theta(x)|=T_\theta(M).
$$

按 $x=\log M$ 作乘法，$p_\theta$ 将 $H_0(V_+)$ 双射到自身。确实，由伸缩关系
$$
   e^{-\pi D_0}e^{ijx}=e^{-\pi j}e^{ijx}e^{-\pi D_0}
$$
在 $e^{-\pi D_0}$ 的域上成立。对 $p_\theta$ 的 Fourier 展开求和得到
$e^{-\pi D_0}p_\theta(x)=p_\theta(x+i\pi)e^{-\pi D_0}$，两边级数均绝对收敛，闭性保证定义域。于是 $p_\theta$ 与 (4) 的 Tomita 对合交换，其逆亦然。置酉乘法 $m_\theta=T_\theta/p_\theta$。因此

$$
 H_{(\theta)}(V_+)=m_\theta H_0(V_+),\qquad
 K(H_{(\theta)}(V_+))=m_\theta D_0 m_\theta^*.                       \tag{5}
$$

## 模期望的确切系数

令 $\psi_0=F_0(i e_0)$，$\psi_{(\theta)}=T_\theta\psi_0$。写 $v_\theta=\Im F_\theta^{\rm hol}$ 在下边界的值。由 (5)

$$
 \begin{aligned}
 k_{(\theta),\infty}
   &=\langle p_\theta\psi_0,D_0 p_\theta\psi_0\rangle\\
   &=\int_{\mathbb R_+\times\mathbb R\times\mathbb R_+}
           \frac{w_\theta(x)}{Z_\theta}v_\theta'(x)
                        |\psi_0|^2\,\frac{db\,dk\,dM}{b}.
 \end{aligned}                                                       \tag{6}
$$

这里 $D_0\psi_0=i(E-d)\psi_0$，$[D_0,p_\theta]=-i p_\theta'$，故 $p_\theta\psi_0$ 在算子域内。对第一行取实部时，来自 $D_0\psi_0$ 的被积项为纯虚，来自乘法导数的实部为 $|p_\theta|^2 v_\theta'$。

该读数确是 [移动截锥](charge.md) 的极限。对固定 $s>0$，用半径 $h$ 内的实光滑时空概率窗逼近点，在波上再乘 $e^{-E}$。窗的未阻尼范数为 $O(h^{-d})$，由参考伸缩及 $T_\theta$ 一致有界得到。阻尼后逼近误差为 $O(h)$，因为窗的 Fourier 乘子偏离一至多 $ChE$。将实窗分别平移进截锥及其类空补中的固定菱形，所得实向量分别被 $S_H,S_{H'}$ 固定，这里的 $H$ 是截锥实空间。于是 [共同域式 (1)](domain.md#共同域) 逐坐标应用两常数定理的证明直接适用，给阻尼窗在 $|K|\ge L$ 的尾范数 $O(h^{-d}e^{-c_sL})$。取 $h=e^{-c_sL/(2d)}$ 得点波的一致指数尾。故截锥期望逐个有限。

截锥实空间递增到未来锥实空间，因为每个紧支锥窗终被包含。Tomita 图也相应递增到极限图，直接对 $(h_1+ih_2,h_1-ih_2)$ 两分量同时逼近即可。每个固定区域的图投影随 $\theta$ 可测，可对参考实空间的一列稠密向量乘 $T_\theta$ 后作 Gram–Schmidt。由 [预解积分](charge.md#域与极限) 的单调收敛及 (5)–(6)，截锥平均的极限就是 $K_*=\int k_{(\theta),\infty}\,d\mu(\theta)$。

下边界导数的 Fourier 系数为
$$
           (v_\theta')_j=j\tanh(\pi j/2)u_{\theta,j}.
$$
取 $\lambda=(1-\sqrt{1-\varepsilon^2})/\varepsilon\in(0,1)$，则
$w_\theta(x)=|1+\lambda e^{i(nx+\theta)}|^2/(1+\lambda^2)$，所以 $u_{\theta,n}=\lambda e^{i\theta}/2$。对 (6) 按 $\mu$ 平均后 $Z_\theta$ 消去。固定 $x$ 时，$w_\theta v_\theta'$ 的均匀角平均只留下两项相反频率的配对，等于
$\varepsilon\lambda n\tanh(\pi n/2)/2$。
再用 $\|\psi_0\|^2=2^{-2d}$，得
$$
              K_*=2^{-2d-1} n
                   \big(1-\sqrt{1-\varepsilon^2}\big)\tanh(\pi n/2).
$$
结合 [Mellin 精确式 (4)](mellin.md#复核后的精确式) 即为 (1)。

## 一般正周期权

还可取任意严格正、均值一、实解析的 $2\pi$ 周期函数 $w$，令 $w_\theta(x)=w(x+\theta)$。用 (3) 的质量积分在 $r=1$ 定义 $Z_\theta$，相位作用改为 $\theta\mapsto\theta-t$。上面的证明不变。写 $U(x,y)=\Re F_{\theta=0}^{\rm hol}(x+iy)$。令 $\langle\cdot\rangle_x$ 为一周的均值。由 Fourier 式及 (6)，
$$
 \begin{aligned}
 2^{2d}K_*&=\langle w(x)(-\partial_y U(x,0))\rangle_x\\
 &=\int_0^{\pi/2}\langle 2e^{2U(x,y)}|\nabla U(x,y)|^2\rangle_x\,dy .
 \end{aligned}                                                       \tag{7}
$$
确实，$e^{2U(x,0)}=w(x)$，Cauchy–Riemann 方程给 $v_0'(x)=-\partial_y U(x,0)$。在条带中线 $F_{\theta=0}^{\rm hol}$ 取实值，所以 $\partial_y U(x,\pi/2)=0$。用 $U$ 的调和性对 $e^{2U}\nabla U$ 作散度积分，左右边界由周期相消，便得第二行。因而恰在 $w$ 恒定时该系数为零。

## 对照的边界

对应的欧氏广义自由场是以 (3) 为二点的中心化高斯场。它有正质量谱，面迹存在，但整张零时面不分隔它的过去和未来。在任一非零空间频率 $\mathbf p$ 上，时间间隔 $\tau\ge0$ 的协方差与下式成正比，常数不依赖 $\tau$，
$$
 g(\tau,\mathbf p)=\int_0^\infty
    \frac{M^{2d-2} w_\theta(\log M)}
         {\sqrt{M^2+|\mathbf p|^2}}
                e^{-\tau\sqrt{M^2+|\mathbf p|^2}}\,dM .
$$
$g(0,\mathbf p)\asymp|\mathbf p|^{2d-2}$ 由质量换元得到，在二维动量原点局部可积。给定零时面的高斯条件协方差在频率侧为同一常数乘
$$
    g(t+s,\mathbf p)-\frac{g(t,\mathbf p)g(s,\mathbf p)}
                                     {g(0,\mathbf p)}>0,\qquad t,s>0 .
$$
这是按零时权归一后两枚同向严格单调的指数函数的正协方差，质量律非单点。可把频率限在任意离开零的紧环带，对两时片用同一非零实测试验证。故本例在 [面转移](../20261211-ising-kac-fold/modular/energy.md) 的前提上已与 Ising 切线分开。它只检验加权二点、单场实空间和截锥谱方法本身的力度。
