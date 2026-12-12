# 光面上两个不同的纵坐标

采用[双磁波 (1)–(3)](pair.md)、[端点剖面 (1)–(5)](profile.md)、[线段配对 (1)–(6)](bridge.md)及其候选输入，特别是实时间网的[能量与相容性 (2)–(5)](../../20261211-ising-kac-fold/modular/energy.md)。以下逐条实际切线成立，不要求平均。先用适配于所移动零方向的标架，换标架见末节。

## 可直接使用的式子

取 $2\,du\,dv-dy^2$，相位为 $a u+b v-ky$，$2ab=M^2+k^2=K_*^2$。本页把 $u,v$ 同[双磁波稿](pair.md)的初始方向对换，令 $a>0$ 为外部动量，用
$$
                    \frac{da}{4\pi a}\frac{dk}{2\pi}
$$
乘内部谱。采用对应的 $u$ 向适配标架，$Y=i\partial_k$，$G_g=\int g(Y+\tau')\mu(d\tau')$，$\zeta_\eta$ 表 (2) 中的共同纵坐标截面。$I<J$ 是有界且有正距的横区间，$\eta\in C_c^\infty(I\times J)$。记 $\zeta_{y,z}$ 为其关于测试 $\eta$ 的核，只按分布理解。将两磁点放在
$$
              (u,v,y)=(0,0,y),\qquad(1,0,z) ,
$$
再沿 $u$ 同移 $-\tau$。用 $g$ 为任一实光滑有界剖面，在 $\bar I$ 邻域恒零、在 $\bar J$ 邻域恒一，各阶导数有界。则去真空的两磁点乘积作用于真空的波为
$$
 \boxed{\quad
   \mathcal B_{\eta,\tau}(a)
       =e^{-ia\tau} e^{iaG_g}\zeta_\eta
       = \int \eta(y,z)\exp\!\left[ia\left(
                    \frac{Y-y}{z-y}-\tau\right)\right]\zeta_{y,z}\,dy\,dz .
       \quad}                                                       \tag{1}
$$
对 $2\beta-1<s<1/2$，左边作为 $\mathcal H_*^{-s}$ 中的截面连续，范数至多 $C_s(1+a)^s\|\eta\|_2$。关于 $\tau$ 求 $m$ 次导数再乘 $(-ia)^m$。若要得到物理 Hilbert 向量，仍需具体的频带或时空窗，不把 (1) 对 $da/a$ 直接积分。

取实 $w\in C_c^\infty(0,1)$，$\widehat w(a)=\int e^{-ia\tau}w(\tau)\,d\tau$。取实 $F$ 为任意光滑紧支横窗，可在两端点均不为零。令 $S_e=J_\ell[H(eM)]$ 为[线段配对 (3)](bridge.md)的正规化，$H(0)=1$。若 $\eta$ 实，则
$$
 \boxed{\begin{aligned}
 &\lim_{e\downarrow0}\frac1\pi\Re\int_0^\infty
       \widehat w(a)\langle F(Y) S_e,e^{iaG_g}\zeta_\eta\rangle\,da\\
 &\hspace{12mm}
       =-\left\langle\Lambda_a(r,\ell),\
           w(\ell/r)\int_\mathbb R
                 F(y+\ell)\eta(y,y+r)\,dy\right\rangle .
 \end{aligned}}                                                      \tag{2}
$$
内积对第二槽线性。$\Lambda_a$ 的下标只表示 06 稿的磁接触项选择，和本页外部动量 $a$ 无关。测试支在内段，故该下标实际无影响。把 $F$ 取成在所有 $I,J$ 之间为一的大截断即可删除右侧的 $F(y+\ell)$。若积分用 $da/(4\pi)$ 且只取实部，右侧另乘 $1/4$。左侧必须先作 Fourier 积分或作等价的共同极限；未声明固定 $a$ 上可先令 $e\downarrow0$。将 $\widehat w(a)$ 换成 $(-ia)^m\widehat w(a)$ 对应 $(-1)^m w^{(m)}$。

## 真实两磁点的变换

先说明有限能量输出上的光滑性。令 $P_L=\mathbf1_{\{A\le L\}}$，其中 $A$ 是通常时间能量。在严格类空的两点构形 $(x_1,x_2)$ 上，
$$
                  P_L \phi(x_1)\phi(x_2)\Omega
$$
是 Hilbert 值光滑函数。证明如下。用实时间磁场能量界和局域性，该向量是温和分布，与交换次序的向量在这些构形相等。按相位 $e^{ipx}$ 记 Fourier 支撑，原序满足总动量 $p_1+p_2$ 在紧能带内、$p_2$ 在闭前锥内。反序满足相同总动量限制及 $p_1$ 在闭前锥内。这些支撑可由平移谱及中间平移的谱插入直接得到。两者在大频率上只允许两组互不相交的闭锥方向，因为 $p_1+p_2=0$ 的极限方向中，两变量不能同时在闭前锥内。乘任一支在上述开集的光滑紧支函数，再作 Fourier 变换。在每个方向至少有一次序给出任意幂快降，理由是与截断的 Schwartz 变换卷积后，在离开原支撑方向的闭锥内可用温和分布的固定阶半范数上盖。按球面有限覆盖得全方向快降，Fourier 反演即证。

在等时空间分离处，该核也是面磁乘积在 $P_L$ 下的核。取两枚空间窗，先对通常时间取光滑近似单位，依据[能量式 (2)–(4)](../../20261211-ising-kac-fold/modular/energy.md)，将左边磁乘法送到能带测试一边，右边直接作用在真空。两向量关于两个时间二次连续，等时时即给真面乘积的矩阵元。对共纵坐标再用[双磁波 (1)](pair.md)取极限，得到在紧能带上 (1) 所用的起始核。

保持 $v=0$ 的零旋转为
$$
      (u,v,y)\longmapsto(u+\lambda y+\lambda^2v/2,\ v,\ y+\lambda v).
$$
在当前标架按[横向 Weyl 表示](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)，实现为 $e^{ia\lambda Y}$，即 $k\mapsto k-a\lambda$。结合常平移 $c$，可给任意两个实纵坐标 $u_y,u_z$，只要
$$
          \lambda=\frac{u_z-u_y}{z-y},\qquad
          c=\frac{z u_y-y u_z}{z-y}.
$$
磁场为标量，真空不动。对紧片上的 $(y,z)$，这些 Lorentz 参数保持有界，任一紧输出能带可先将输入限制在共同的更大紧能带上。因已经有点态光滑性，允许逐点使用对应的 $\lambda,c$，再对 $(y,z)$ 积分。取 $u_y=-\tau,u_z=1-\tau$，就是 (1) 最后一式。该推导同样允许 $u_y=g(y)-\tau,\ u_z=g(z)-\tau$，相位中 $(Y-y)/(z-y)$ 换为[端点剖面 (2)](profile.md)的 $c_g+d_gY$。

## 二阶读数下的图空间解释

对任何 $\eta$，按[剖面 (2)](profile.md)和 $G_g$ 与 $Y$ 的交换，逐次有
$$
           G_g^n\zeta_\eta=\int
                (c_g(y,z)+d_g(y,z)Y)^n\eta(y,z)\zeta_{y,z}\,dy\,dz .
                                                                    \tag{3}
$$
在该式中，$Y^j\zeta_{\eta'}$ 属于 $\mathcal H_*^{-s}$ 且范数至多 $C^{j+1}\|\eta'\|_2$。事实上[质心公式](profile.md#质心)给 $e^{itY}\zeta$ 的整级数及此导数估计。故 (3) 对指数级数求和给 (1) 中间式与末式的等号。对紧支光滑 $Y$ 测试先按分布核验证即可，此时级数对 $Y,y,z$ 的每个固定有限阶导数都一致收敛。范数的多项式上盖用[剖面 (3) 前](profile.md#剖面对正负阶图空间的作用)的酉群估计。

核对这个指数级数给出的截面同上节物理波一致。先对 $a$ 限于正紧段、$M$ 限于有界带，用 $k$ 方向的 Schwartz 测试，内部向量在该质量带中任取。对紧支光滑 $Y$ 测试，(3) 所得分布同上节的变参数平移配对，因为对于测试落在 $k$ 的紧区间时，先在紧能带上平移再积分是合法的。为在这两类测试间转换，可在 $k$ 空间用 Schwartz 收敛的光滑截断。截断余项及其对 $c,\lambda$ 的任意固定阶导数，在 $a$ 紧段、$M$ 有界及参数紧集上按 $\mathcal H_*^s$ 一致趋零。由 $\eta\mapsto\zeta_\eta$ 的连续性，对 $(y,z)$ 变量有限 Fourier 逼近后换序即可。因而可先用 $k$ 紧支测试确认真实意义，再换 $Y$ 紧支测试确认指数级数。两类测试均稠密于相应的正阶图空间。

## 先作外部 Fourier 积分

在 $e>0$ 固定时，(2) 的积分绝对收敛。对实 $\eta$，实结构使负频率贡献是正频率贡献的复共轭。故 (2) 左边等于取下式的极限
$$
       \frac{1}{2\pi}\int_\mathbb R\widehat w(a)
                     \langle F(Y)S_e,e^{iaG_g}\zeta_\eta\rangle\,da .
$$
按 (1) 的末式及 Fourier 反演，配对的横向权就是
$$
                F(Y)\eta(y,z) w\!\left(\frac{Y-y}{z-y}\right).
$$
对固定 $e$ 的换序可先在 $\widehat w$ 上截断，因上式待积分核在 $a$ 上有多项式上盖，横向测试关于 $Y,y,z$ 也只在有限阶导数中付出多项式。这个横向权支在 $y,Y,z$ 三者两两分离的紧集。用有限个小矩形积覆盖并光滑分割，再在每个乘积内作 Fourier 级数展开，可按[线段配对 (1)](bridge.md)逐个张量项取极限。确实该页 (3)–(4) 的 $\mathcal H_*^s$ 一致上盖只需 $Y$ 权的固定有限阶导数，另一端仅用 $\eta$ 的二次范数，级数系数快降足以控制。合并即得 (2)。只有最终配对使用 $F$ 的中间部分，故无须对不带截断的整轴 $F=1$ 先构造图向量。

## 换回正向适配标架

将上式传回初始以 $b$ 为外部动量的标架时，先在正质量带、紧动量带工作。固定 $k,M$ 后用 $2ab=K_*^2$ 换元，$|db|/b=|da|/a$，内部作用 07 所用的[换轴酉 $\mathscr R(k)$](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)。在几何反射 $x\mapsto-x$ 已被用来识别正反标架的抽象重数空间时，$\zeta_\eta$ 在两个适配标架中的表达相同，因为初始两点位于 $t=x=0$。因此零位移时
$$
                   \mathscr R(k)\zeta_\eta(k)=\zeta_\eta(k).
$$
移动后必须将 $\mathscr R(k)$ 作用在 (1) 的**整个**截面上，不能移到 $e^{iaG_g}$ 右侧。若取 $\ell$ 标号，反射在该真实标量上恒等。若用 $t,w$，按 [08 的旋转矩阵](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md#输出的两种偏振)，令
$$
          c=\frac{k^2-M^2}{k^2+M^2},\qquad d=-\frac{2kM}{k^2+M^2},
          \qquad
          \begin{pmatrix}c^2-d^2&2cd\\2cd&d^2-c^2\end{pmatrix}
$$
为标架变换矩阵。它在 $k=0,\ M>0$ 处有值 $\operatorname{diag}(1,-1)$。在 $(k,M)=(0,0)$ 不作逐点定义；若需对 $k$ 求导后取零动量，须另核对低质量端的收敛。
