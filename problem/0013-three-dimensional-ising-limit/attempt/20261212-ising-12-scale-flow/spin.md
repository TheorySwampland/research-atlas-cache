# 中心任一固定角动量的单点检验

Lacia，ising-12。模型为三维单位键最近邻、精确临界、零场、无限体积自由态。$X$ 是任意实际磁切线，轴距二点 $K(1)=1$。按[复偏心盘](complex.md)的约定用增广网。这里的角动量指零面两空间坐标的旋转。以下仅用固定阶的磁点导数，不用高自旋谱隙或算子乘积展开。

## 结论

固定整数 $m\ge1$。对实向量 $x$，记 $b(x)=\Delta^{1/4}X(0,x)\Omega$ 为单位盘内向量，定义
$$
 \begin{gathered}
       b_m=\frac1{m!}\left(\frac{\partial_{x_1}+i\partial_{x_2}}{2}\right)^m
                                    b(x)\Big|_{x=0},
       \qquad \gamma_m(X)=\|b_m\|^2,\\
       k_m(r)=[z^m]K(r\sqrt{1-z}),\qquad
       B_m(X)=\exp\int_0^\pi\log k_m(2\sin\theta)\frac{d\theta}{\pi}.
 \end{gathered}
$$
$[z^m]$ 表零点 Taylor 系数。则按所引候选前提，
$$
 \boxed{\begin{aligned}
       \gamma_m(X)&\le B_m(X),\\
       \gamma_m(X)=B_m(X)
           &\quad\Longleftrightarrow\quad X\text{ 整场伸缩固定},\\
       \text{完整 Comparator C}
           &\quad\Longleftrightarrow\quad
                     \gamma_m(X)\ge k_m(1)\quad\text{对全部实际切线}.
 \end{aligned}}                                                     \tag{1}
$$
前两行只在一枚切线的一枚盘上读数。末行使用回归和消慢漂移。该行的反向下盖尚未证明。$m=0$ 即 02 [原盘心](../20261211-ising-c4-02-entropy/front/middle.md)的几何平均和判据。

## 两变量延拓

把空间点复化为
$$
             x=\big((p+q)/2,\ i(p-q)/2\big),\qquad |p|,|q|<1 .
$$
实际零面是 $q=\bar p$。置
$$
  Z=\begin{pmatrix}x_1&x_2\\x_2&-x_1\end{pmatrix},\qquad
  F_Z(z)=(zI+Z)(I+zZ)^{-1}.
$$
将对称矩阵 $\left(\begin{smallmatrix} t+x_1&x_2\\x_2&t-x_1\end{smallmatrix}\right)$ 认作时空点。$Z$ 的两个奇异值为 $|p|,|q|$。对 $z=e^{i\theta}$，$0<\theta<\pi$，
$$
        \Im F_Z(z)
          =\sin\theta\,(I+zZ)^{-*}(I-Z^*Z)(I+zZ)^{-1}>0 .
$$
因此 $\Psi(F_Z(z))$ 是前管内向量，两点给其范数平方为
$$
       K\left(\frac{2\sin\theta\sqrt{(1-|p|^2)(1-|q|^2)}}
                             {|1-z^2pq|}\right).
$$
在实点时，以平面旋转把 $Z$ 对角化，即是[偏心稿 (3)](orbit.md#轴线变形)。用[复偏心延拓 (2)](complex.md#全纯延拓)同一带插值，在反侧边取参数 $(\bar q,\bar p)$ 再作 $J$。两边有共同指数增长，参数双圆盘内紧时一致。乘 Gaussian 作 Poisson 延拓后，$\partial_{\bar y}$ 为全纯参数函数，在 $q=\bar p$ 上为零，故恒零。这里的唯一性也可按 $p^j\bar p^k$ 在零点求实解析系数。这样给出 $b$ 对 $p,q$ 的全纯延拓，无须先对奇异点波作复空间平移。

## 单个旋转分量

取 $q=0$，于是 $Z^2=0$，$F_Z(z)=zI+(1-z^2)Z$。令 $\Psi_m^+(z)$ 表将 $b_m$ 公式中的 $b$ 换成复时间 $z$ 的普通磁点 $\Psi(z,x)$，$\Psi_m^-$ 用共轭方向微分。$p^m$ 的边界系数为
$$
          V_m^+(s)=(1-z^2)^m\Psi_m^+(z),\qquad z=z(s)
                        =\tanh(s/2+i\pi/4).
$$
各阶有不同的平面旋转特征，因而两两正交。比较范数平方的 $|p|^{2m}$ 系数，得
$$
 \begin{aligned}
       \|V_m^+(s)\|^2&=k_m(2\sin\theta),\\
       \|\Psi_m^\pm(z)\|^2 &= f_m(2\Im z),\qquad
                     f_m(r)=r^{-2m} k_m(r).                         \tag{2}
 \end{aligned}
$$
第二式也可直接对两点核微分，在任意 $\Im z>0$ 成立，因为两端沿共轭的复零向量求导，空间差的平方只留下 $-\bar p p'$。$f_m$ 是带正谱的 Laplace 核，$k_m(r)\asymp_m K(r)$。后者可用 $K(r)=\int e^{-rE}d\mu(E)$，所需系数由 $e^{rE(1-\sqrt{1-z})}$ 的 $z^m$ 项给出，是无常数项、一次系数为正的 $rE$ 多项式，各项非负。上盖用 $K(r/2)$，下盖用 $-rK'(r)\gtrsim K(r)$，此式直接由磁质量表示 $K(r)=2\pi r^{-1}\int e^{-rM}d\rho_X(M)$ 得到。

令 $\Psi_m=(\Psi_m^++\Psi_m^-)/\sqrt2$ 为实系数磁导数波，$V_m=(1-z^2)^m\Psi_m(z)$。两旋转特征不同，故所有范数公式不变。带的两边系数按同样实组合读成 $e^{-isH_D}V_m(s)$ 及其 $J$ 像，中线中心向量的平方范数为 $\gamma_m$。这是从全纯延拓抽取系数的有利处，避免把不可积的高阶导数直接作中线反射。取边值模平方 $k_m(2\sin\theta)$ 的非零外函数 $O_m$，中线中心取正支。系数的增长由参数 Cauchy 公式在内紧圆上控制。按[复偏心稿](complex.md#全纯延拓)的最大模论证得上盖，取等时有单位向量 $h$ 满足
$$
                Jh=h,\qquad
                e^{isH_D}h=V_m(s)/O_m(s).                          \tag{3}
$$

## 由轨道读出负时间相位

由 (3)，归一化曲线去掉自身方向后的速度平方为常数。具体地，归一化 $\Psi_m(z(s))$ 在两点的内积绝对值只依赖参数差，沿差取二阶导即可。这个速度平方是
$$
                 |z'(s)|^2(\log f_m)''(2\Im z(s)),
                            \qquad |z'(s)|=\Im z(s).
$$
确实时间微分的正交残差是热能量方差，标量乘子不影响它。故 $f_m(r)$ 在 $0<r\le2$ 为纯幂乘实指数，正距解析性给全轴相同。由 (2) 的双向幂界，实指数只能为零。于是 $k_m(r)=c\,r^{-2\delta}$，$\alpha\le\delta\le\beta$。

令 $U(t)=K(\sqrt t)$，有 $(-t)^m U^{(m)}(t)/m!=k_m(\sqrt t)$。积分到无穷，因 $U$ 衰减，所有多项式项为零。故
$$
       K(r)=r^{-2\delta},\qquad c=c_m=(\delta)_m/m! ,
$$
这里 $(\delta)_m$ 是升阶乘。令 $a(y)=1/(1+i\sinh y)$，则 $1-z(y)^2=2a(y)$。此时 $O_m(s)=\sqrt{c_m}\,2^{-\delta}a(s)^{-\delta}$，由中点正支及两边对数模识别。设 $h_m=m+\delta$，则 (3) 化为
$$
       e^{isH_D}h=2^{h_m}a(s)^{h_m}
                                  \Psi_m(z(s))/\sqrt{c_m}.         \tag{4}
$$

对内紧于 $D$、经小平移磨光的有界自伴 $A$，令 $v=A\Omega$。函数 $\langle e^{-i\bar y H_D}v,h\rangle$ 在 $0\le\Im y\le\pi$ 连续有界且内点全纯。上边由 $Jh=h$ 和 $e^{-\pi H_D}v=Jv$ 得下边的共轭。由 (4)，下半带等于 (4) 右边与 $v$ 的配对，因为 $z$ 在此半带内落在上半平面，边界唯一性可在任意内紧实段上作 Schwarz 反射。上半带取镜像共轭。向中线 $s+i\pi/2$，$s<0$ 逼近时，$z\to\coth(s/2)<-1$，$a$ 从上半平面趋于负实轴。测试 $v$ 具有任意阶能量矩，故带磁导数的实点配对也连续。两侧相等给
$$
      \langle\Psi_m(t),A\Omega\rangle
           =e^{2\pi i\delta}\langle A\Omega,\Psi_m(t)\rangle
                                      \qquad(t<-1).                 \tag{5}
$$
这里 $e^{2\pi i h_m}=e^{2\pi i\delta}$。旋转实组合的方向，同一相位适用于该阶两种实调和导数。

## 去掉调和导数

对负轴紧支实测试积分 (5)，另一端取中心在 $t_0 e_0$ 的单位菱形内任意测试，$t_0>1$，用时间平移即可。去掉磨光，先对内紧元作实虚分解，再用强星稠密。导数波沿时间积分给 Hilbert 向量，因空间动量受能量控制。按 02 [细管传播 (1)–(2)](../20261211-ising-c4-02-entropy/phase/sector.md#定理)取 $r=T_0=1$，于是 (5) 的负时间积分对未来锥的全部测试成立。

固定内紧于未来锥的磨光自伴 $A$，写
$$
           F(p)=\langle\Psi(p),A\Omega\rangle
                       -e^{2\pi i\delta}\langle A\Omega,\Psi(p)\rangle .
$$
这是光滑函数。由上段和连续性，$p$ 在负时间轴并趋到零时两份调和导数都为零。应用平移得整个开过去锥上也为零，因为 $A$ 的定位在每个这样 $p$ 的严格未来。再用保时 Lorentz 变换，未来锥不变，另一槽仍是允许的局域测试。将两份实方程复线性组合可得
$$
           (n\cdot\partial)^m F=0
$$
对复方向 $(0,1,i)$ 的每一个 Lorentz 像成立。这里 $n\cdot\partial$ 表方向导数。可取三个复线性无关的像，即原方向、空间反射给出的共轭方向和沿第一空间轴的非零推进像。共轭方向已由两份实方程直接给出。

把任意 $3m-2$ 阶导数按这三种导数展开，每项至少有一种出现 $m$ 次，故全为零。于是 $F$ 在过去锥是多项式。对固定空间点沿时间去负无穷，它还趋零。确实单磁波谱为 $d^2\mathbf p\,d\rho_X(M)/E$，$E=\sqrt{|\mathbf p|^2+M^2}$，对磨光向量配对后绝对可积。由空间极坐标换为能量，时间频率边际有一次可积密度，故 Fourier 变换趋零。多项式遂为零。沿负轴重新积分、去磨光，得到 02 [普通磁点的 (P)](../20261211-ising-c4-02-entropy/phase/condition.md)。此时恢复只涉及 $\delta$，无需以 $m+\delta$ 代入单磁场的维数范围。故 $X$ 整场固定。

## 反向与选择

在固定点用[复偏心稿末段](complex.md#全体切线的选择)的盘自同构计算。对任意零时盘内实点 $x,y$，有
$$
          \langle b(x),b(y)\rangle
                   =(1-2x\cdot y+|x|^2|y|^2)^{-\delta}.
$$
双圆盘中作两槽延拓，取第一槽参数 $(p,0)$、第二槽 $(p',0)$，即得 $(1-\bar p p')^{-\delta}$，读取系数为 $c_m$。另一方面 $k_m(r)=c_m r^{-2\delta}$，由 $\log(2\sin\theta)$ 的零均值得 $B_m=c_m=k_m(1)$。因此固定点方向成立。

沿尺度换单位，$k_{m,\sigma_t X}(r)=k_{m,X}(e^t r)/K_X(e^t)$。以 $\log k_m$ 代替 $\log K$，按[偏心稿末段](orbit.md#全体选择)取下限零、上限 $\log(2\sin\theta)$ 构造有界连续原函数，其导数为 $\log B_m-\log k_m(1)$。所需连续性由正距二点的 Laplace 表示、内紧收敛及所有固定阶导数的局部有界性得到。共同支配由 (2) 的双向比较给出。若末行下盖成立，这个导数非负且在非固定部分处处正。按 02 [回归 (7)](../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)排非固定切线，再接该稿引用的消慢漂移与正实格距换元即得完整 C。

**范围。** 本页新步骤为旋转分量、条带中线的负实时间相位及去调和导数。只在最后使用 02 的普通磁点恢复。未取得 $\gamma_m\ge k_m(1)$，也不从越来越高阶测试的近似等号推出任何固定阶等号。
