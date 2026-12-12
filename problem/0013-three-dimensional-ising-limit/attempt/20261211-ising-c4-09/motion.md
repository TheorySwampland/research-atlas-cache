# 在同一个概率空间上按对数格宽连续耦合全部面迹

本端 ising-c4-09。固定一条归一实际切线 $X$，用其真面迹 $\xi$ 的概率律 $\pi$。依 t13v [逐槽修正 (1)–(4)](../20261211-ising-kac-fold/generator/velocity.md)、t13w [面律导数 (1)–(3)](../20261211-scale-rigidity/traceprobe/velocity.md)及其所引输入。只用这条切线自身，无需回返。此处构造的路径在每个时刻都有原来要求的真面律，**同一份**路径同时耦合所有正倍率。没有断言能由一张初始面唯一确定整条路径。

## 结论

令 $Bf=-\operatorname{div}(xf)$，$f_r(x)=r^{-2}f(x/r)$。$V(\xi;f)$ 是逐槽稿中由真面场决定的二次可积随机变量。可选择温和分布值的连续随机路径 $(\zeta_t)_{t\in\mathbb R}$，其每一时刻的概率律是 $\pi$，且联合概率律在下列三个变换下不变：
$$
    \zeta_t(x)\mapsto\zeta_{t+s}(x),\qquad
    \zeta_t(x)\mapsto\zeta_t(x+e^t a),\qquad
    \zeta_t(x)\mapsto\zeta_t(Ux)
                  \quad(s\in\mathbb R,\ a\in\mathbb R^2,\ U\in O(2)).
                                                                    \tag{1}
$$
场的坐标写法一律表示在测试函数上按分布换元。令 $Y_t(x)=\zeta_t(e^t x)$。则
$$
 \boxed{\begin{aligned}
         \frac{d}{dt}\zeta_t(f)&=-\zeta_t(B f)-V(\zeta_t;f),\\
         \frac{d}{dt}Y_t(f)&=-V(\zeta_t; f_{e^t}),&
          Y_t&\ \overset{\rm law}=\ \xi(e^t\,\cdot).
 \end{aligned}}                                                       \tag{2}
$$
对任一 Schwartz 窗，两个等式都在路径概率的 $L^2$ 中处处连续可微。沿几乎每条样本路径，在任一紧时间段为绝对连续积分式。右侧第二行就是倍宽场自身的负逐槽修正，场单位保持原值。$Y$ 的联合律在空间上平移和正交不变，且
$$
                  (Y_{t+s}(x))_{t,x}\ \overset{\rm law}=
                        (Y_t(e^s x))_{t,x}.                        \tag{3}
$$
这不是把一张固定样本直接作 $x\mapsto e^t x$ 所得到的路径。后一种路径的样本导数只有测试窗的导数。

## 从有限维的守恒开始

取二维实 Hermite 正交基 $(e_i)_{i\ge1}$，按总次数排序。用其坐标表示 Schwartz 空间和温和分布，分别为速降序列和至多多项式增长的序列。取
$$
     x_i=\xi(e_i),\qquad b_i(\xi)=-\xi(B e_i)-V(\xi;e_i).
$$
每个 $b_i$ 选取 Borel 版本。对某个 $m$ 有
$$
       \|x_i\|_2+\|b_i\|_2\le C(1+i)^m .                            \tag{4}
$$
这是两个连续线性映射在 Schwartz 空间上的半范数界，Hermite 基的固定半范数由谐振子阶数的固定次幂上盖。于是 $b$ 亦给出几乎处处的温和分布，作用在任一 Schwartz 窗上在二次空间中恢复原定义。每个 $x_i$ 有全部有限阶矩，由 Wick 上盖。由逐槽稿的反对称性，任意 $k$ 和 $\varphi\in C_c^\infty(\mathbb R^k)$ 满足
$$
                E\sum_{i=1}^k b_i\,\partial_i\varphi(x_1,\ldots,x_k)=0 .
                                                                    \tag{5}
$$
例如先对指数读数使用，再作 Fourier 反演，只需一次可积的 $b_i$。

记前 $k$ 坐标的边际为 $\mu$，将 $(b_1,\ldots,b_k)\pi$ 推前为向量测度 $J$，则 $\operatorname{div}J=0$。取方差 $\varepsilon^2$ 的各向同性高斯密度 $\gamma_\varepsilon$。再取严格正的概率密度 $p_k(y)$ 正比于 $(1+|y|^2)^{-k-3}$，令
$$
  \rho=\frac{\mu*\gamma_\varepsilon+\varepsilon p_k}{1+\varepsilon},
       \qquad u=\frac{J*\gamma_\varepsilon}
                          {\mu*\gamma_\varepsilon+\varepsilon p_k} .
$$
每个固定 $k,\varepsilon>0$，$u$ 及其一阶导数有界。确实 $|J|$ 与 $\mu$ 都有任意阶矩，由 Cauchy 和坐标的矩界。卷积及导数速降，分母有多项式下盖。常微分方程 $\dot Z=u(Z)$ 有全时间光滑流，并由 $\operatorname{div}(\rho u)=0$ 及 Jacobian 的微分式保持 $\rho$。取初值密度 $\rho$ 就得平稳路径。

还有逐坐标的统一估计
$$
            \int |u_i|^2\rho\le E|b_i|^2 .
$$
事实上以概率 $1/(1+\varepsilon)$ 读前 $k$ 磁坐标加独立高斯噪声，同时取值 $b_i$，其余概率读独立 $p_k$ 同时取值零。$u_i$ 正是给出所读向量后的条件期望。特别地，对于固定有界 Lipschitz 柱函数 $a$ 和 $i$，在 $k$ 足够大且 $\varepsilon\to0$ 时，
$$
        \limsup\int|u_i-a|^2\rho\le E|b_i-a|^2 .                    \tag{6}
$$
右边的 $a$ 读原来无噪声的坐标。这个构造不要求投影后的磁律有密度。

## 取极限并恢复导数

令 $k\to\infty,\ \varepsilon=1/k$，补零其余坐标。在路径空间 $C(\mathbb R,\mathbb R^\mathbb N)$ 作局部一致的逐坐标收敛。对任一固定坐标及 $[-T,T]$，样本在零处的二次矩与导数平方的时间积分期望一致有界。于是由 Cauchy 及连续函数紧性有紧分布，逐坐标紧性给积空间上的紧性。任一极限路径时间平稳，各时刻边际 $\pi$。在该路径上，对每个 $i$ 及有理 $s<t$ 有
$$
                Z_i(t)-Z_i(s)=\int_s^t b_i(Z(v))\,dv .             \tag{7}
$$
证明时先换被积项为有界 Lipschitz 柱函数 $a$，用 (6) 将等式误差的二次矩上极限压到 $(t-s)^2 E|b_i-a|^2$。换成 $a$ 后的误差平方是非负连续函数，故此上盖传至极限。最后用这类函数在二次空间中稠密和边际恒定，即得 (7)。原理是先以条件期望逼近到有限坐标，再按有限 Borel 概率作有界 Lipschitz 逼近。

由 (4)、(7)，在任一紧时间段 $I$ 上
$$
    E\sup_{t\in I}|Z_i(t)|^2
       +E\!\int_I |b_i(Z(t))|^2dt
                           \le C_I (1+i)^{2m}.
$$
故几乎每条路径在 $\sum_i(1+i)^{-2m-3}|z_i|^2$ 所定的 Hilbert 空间上连续且绝对连续，(7) 给全体时间与全体测试的积分式。对固定的 $b_i$，由于边际相同，以有界连续柱函数在 $L^2(\pi)$ 逼近，路径连续性给 $t\mapsto b_i(Z(t))$ 的二次连续性。于是得到 (2) 首行的二次空间处处导数，先对基再对一般 Schwartz 窗。对随 $t$ 光滑变化的 $f_{e^t}$ 作乘积求导，两个 $B$ 项精确相消，得到次行。

## 空间与时间同时不变

满足 (7) 及各时刻边际 $\pi$ 的路径律构成一个非空紧凸集。此处暂去掉时间不变的要求。紧性用刚才的坐标估计，闭性同样把 $b_i$ 以有界连续柱函数逼近。时间平移保持这个集合，每一个空间变换 (1) 也保持。以平移为例，$Z_t(x+e^ta)$ 在求导时增加 $e^ta\cdot\nabla Z_t(x+e^ta)$，恰好把原有 $-(x+e^ta)\cdot\nabla$ 换回 $-x\cdot\nabla$。$V$ 的平移协变性按每个固定 $t$ 在 $\pi$ 下使用再取时间积分即可。样本上对移动窗的链式法则由上述带权坐标积分式保证。正交变换相同。

在这个集合中先把空间平移按半径趋无穷的圆盘作平均，取极限得平移不变律，因为任一固定平移的对称差面积比趋零。再对正交群作平均保持此性质。最后对时间平移在 $[-T,T]$ 作平均并取极限，因时间平移共轭空间平移只改变平移向量，已有两种不变性仍成立。以上平均在坐标路径上都是 Borel 的。取极限保存固定空间变换的不变性可直接由 (4)、(7) 把移动窗一致截断到有限基上，固定变换及紧时间段内的 Hermite 系数一致速降，余误差在时间上确界的二次范数一致趋零。至此证明 (1)–(3)。

这个构造只给路径概率上的平移群。尚未证明导子在原来单张面律的二次空间上本质反自伴，也没有给出保局部记录的同构。
