# 同一半径上的高角频率与完全平方数取样

Lacia，ising-max-07，2026-12-12。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线 $X$，取 $K_X(1)=1$。下文是在这条切线内改变真面二次位置权的半径 $r$。不要求该切线具有伸缩律。沿用下列候选和各自上游，未作整链复核或 Lean 核验。

* 本端 [真点推进 (1)](../ground/point.md) df2d69e0 和 [角平均 (1)](../ground/boundary.md) f35ab6fe。以 [法向导数 (1)、(3)、(4)](../exterior/normal.md)，版本 3897f110，识别总量及回归检验。
* 05 的 [单磁标架 (3)–(5)](../../20261211-ising-c4-05/boost/spin.md) 69096311 和 [角频率强平均 (1)](../../20261211-ising-c4-05/action/angular.md) 7e2569a3。这里只在有界连续的标记角权上用强平均。
* 10 的 [单磁谱底 (1)、(6)](../../20261211-ising-c4-10-replica-coupling/boundary/azimuth.md) 9ae481e5 及 t16w 的 [单磁质量和长度图 (1)–(3)](../../20261211-conformal-locality/light/scalar.md) bb97a01b。10 的 (1) 允许每个角频率另选半径。12 的 [角频率热窗 (1)–(3)](../../20261212-ising-12-scale-flow/packet.md) 6d140555 处理真盘四分之一模幂，那里取的向量与本文不同。

## 真磁点的调和导数

写 $A$ 为物理能量，$Q=D^*|y|^2D$ 为真面二次位置型，$B_r=rA+Q/r$，$P_+=P_1+iP_2$ 为两份自伴水平动量的复组合。对 $r>0$、整数 $n\ge0$ 取
$$
   \psi_{r,n}=\frac{(rP_+)^n}{n!}e^{-rA}\xi(0),\qquad
   N_{r,n}=\|\psi_{r,n}\|^2,\qquad
   E_{r,n}=(B_r-2n)[\psi_{r,n}],\qquad
   d_{r,n}=-r\partial_r\log N_{r,n}.
$$
这些向量属于翻号奇的单磁张成，分别处在水平角频率 $n$ 的扇区，最大位置型域由角平均稿给出。取相反的水平转向不影响下式。对每个 $r,n$ 有
$$
       \frac{E_{r,n}}{N_{r,n}}-d_{r,n}
         =\frac{(Q/r-rA)[\psi_{r,n}]}{N_{r,n}} .
$$
这只用高度导数。把 $d_{r,n}$ 当成已知的二点读数，无须输入整场尺度律。

单磁质量测度记 $\rho$，内部磁嵌入用 $J$，内部真长度用 $\Lambda$。写
$$
 h(a)=\int e^{-a m^2}d\rho(m),\quad
 p(a)=-a h'(a)/h(a),\quad
 b(a)=\frac{\|\Lambda J[e^{-a m^2}]\|^2}{2a h(2a)} .
$$
对 $x>0$ 定义连续函数
$$
  w(x)=\sqrt{\pi/x}\,h(1/x),\qquad
  q(x)=1+p(1/x)+b(1/(2x)),\qquad d(x)=1+2p(1/x).
$$

每个紧区间 $I\Subset(0,\infty)$ 上，$x_n=n/r^2$，有
$$
 \boxed{\begin{aligned}
  &\sup_{x_n\in I}\big(|r^2N_{r,n}-w(x_n)|+|d_{r,n}-d(x_n)|\big)\longrightarrow0,\\
  &\frac1{r^2}\sum_{x_n\in I}
        \left|\frac{E_{r,n}}{N_{r,n}}-q(x_n)\right|\longrightarrow0.
 \end{aligned}}                                                     \tag{1}
$$
还可在每个宽度为固定倍 $r$ 的整数块取最坏角频率。具体地，对每个固定 $D_0>0$，正整数 $k$ 有
$$
 \boxed{\qquad
    \frac1r\sum_{k^2/r^2\in I}
        \max_{|n-k^2|\le D_0 r}
        \left|\frac{E_{r,n}}{N_{r,n}}-q(k^2/r^2)\right|
              \longrightarrow0 .
       \qquad}                                                       \tag{2}
$$
所有极限都取 $r\to\infty$，允许任意实半径。未对单个指定的 $n(r)$ 断言极限。

## 不依赖角频率的正测度

令 $a$ 暂表水平动量的模，$e=\sqrt{a^2+m^2}$，$U_r(a)=W_a[e^{-re}]$。按 05 单磁标架，真面梯度的 Fourier 像在极角 $\theta$ 处为
$$
  \frac{(ra)^n}{n!}e^{in\theta}e^{i\theta\mathcal J}U_r(a),
$$
其中 $\mathcal J$ 是单点能量空间上转动的整数生成元。$U_r(a)$ 的角谱关于零对称。记 $c_{r,n}=2\pi r^{2n}/(n!)^2$，
$$
    M_{r,n}=c_{r,n}\int_0^\infty a^{2n}\|U_r(a)\|^2 da .
$$
$N_{r,n}$ 的积分只需把 $\|U_r(a)\|^2$ 换成 $\int (a/e)e^{-2re}d\rho$，故 $0<N_{r,n}\le M_{r,n}$。与 10 的单磁下盖同样完成径向平方，保留全部正余项，得
$$
 \boxed{\begin{aligned}
  E_{r,n}
      &=N_{r,n}+(2n+1)(M_{r,n}-N_{r,n})+T_{r,n},\\
  T_{r,n}
      &=\frac{c_{r,n}}{r}\int_0^\infty a^{2n+1}
        \left(\|(\partial_a+r)U_r(a)\|^2+
                    \|\mathcal J U_r(a)/a\|^2\right)da .
 \end{aligned}}                                                     \tag{3}
$$
确实对 $Z=a^n U_r(a)$ 展开 $\int a\|Z'+(r-n/a)Z\|^2da$，分部给交叉项 $-r\int\|Z\|^2da$。平方中另有 $-2rn\int\|Z\|^2da$，而导数中的 $n/a$ 抵消。角项按对称性消掉一次交叉项。局部径向弱导数和角平方均由真点型域提供，分部可直接用 $\|Z\|^2=a^{2n}\int e^{-2re}d\rho$，两端边界项为零，$n=0$ 时亦然。特别 $T_{r,n}$ 在固定 $r$ 上是**同一正测度**对 $y^{2n}/(n!)^2$ 的积分，$y=ra$。

## 二点规范与总和

取形状 $2n+1$、率 $2$ 的 Gamma 变量 $Y$，置
$$
 C_{r,n}=\frac\pi r\frac{(2n)!}{4^n(n!)^2},\qquad
   S=\sqrt{Y^2+r^2m^2},\qquad A_0=Y/S,\qquad Z_0=2(S-Y).
$$
则
$$
 \begin{aligned}
   M_{r,n}&=C_{r,n}\,\mathbb E\int e^{-Z_0}d\rho,\qquad
   N_{r,n}=C_{r,n}\,\mathbb E\int A_0 e^{-Z_0}d\rho,\\
   (2n+1)(M_{r,n}-N_{r,n})
     &=C_{r,n}\,\mathbb E\int (n+1/2)Z_0 S^{-1}e^{-Z_0}d\rho,\\
   (d_{r,n}-1)N_{r,n}
     &=C_{r,n}\,\mathbb E\int A_0[1-A_0^2+(1+A_0)Z_0]e^{-Z_0}d\rho.
 \end{aligned}                                                       \tag{4}
$$
最后一行用固定 $Y$ 下 $r\partial_r A_0=-A_0(1-A_0^2)$ 和 $r\partial_r Z_0=(1+A_0)Z_0$。

若 $n/r^2\to x>0$，则 $Y/r^2\to x$ 依概率，$Z_0\to m^2/x$，$A_0\to1$，$r^2 C_{r,n}\to\sqrt{\pi/x}$。积分通过的依据如下。$m\ge1$、$r\ge1$ 时 $Z_0\ge c m/(1+Y/r^2)$，由有理化得出。因质量测度只有多项式增长，先以 $Z_0 e^{-Z_0}\le C e^{-Z_0/2}$ 等上盖积分，至多付 $1+Y/r^2$ 的固定幂和 $1+n/Y$ 的一次幂。Gamma 变量在 $n/r^2$ 的正紧段上、大 $n$ 时对这些量有共同二次上盖，故先限制 $Y/r^2$ 在固定正紧段，再由质量指数尾传极限。导数交换也可直接在每个固定的正 $r$ 紧段用原谱式。于是 (1) 首行成立，另有
$$
       r^2(2n+1)(M_{r,n}-N_{r,n})
                     =w(x_n)p(1/x_n)+o_I(1).
$$

令 $t>0$，$r>t$。本端角平均 (1) 对 $z_r=1-t^2/r^2$ 给
$$
  \sum_{n\ge0} z_r^n E_{r,n}
       \longrightarrow -2tK_X'(2t)-4P_X(2t,1/2)
       =\int_0^\infty e^{-t^2x}w(x)q(x)dx .                         \tag{5}
$$
末个等号来自法向导数 (4)，那里 $x=4l$，概率 $d\gamma_t=e^{-t^2 x}w(x)dx/K_X(2t)$，$4P_X(2t,1/2)/K_X(2t)$ 是 $p(1/x)-b(1/(2x))$ 的均值。对 $K_X(2t)=\int e^{-t^2x}w(x)dx$ 作 $v=t^2x$ 换元再求导，得到 $-2tK'_X(2t)/K_X(2t)$ 是 $d(x)$ 的均值。这核对了压力的符号和常数。

(3) 给 $E_{r,n}\ge0$，故由 (5) 也可将 $z_r^n$ 换成 $e^{-t^2 x_n}$，用 $t$ 上下两个固定邻值夹逼即可。将正测度 $\sum E_{r,n}\delta_{x_n}$ 乘 $e^{-x}$ 后推到 $e^{-x}\in[0,1]$，所有非负整数矩及总质量均收敛。由多项式逼近，原测度在每个正紧区间上的质量收敛。扣去 (4) 两项，得
$$
      \sum_{x_n\in I} T_{r,n}\longrightarrow
                \int_I w(x)b(1/(2x))dx .                            \tag{6}
$$

## 标记角频率的有界截断已经捕获总余项

取 $\chi_L(z)=\min(z^2,L^2)$，令
$$
     G_{a,L}=W_a^*\chi_L(\mathcal J/a)W_a,\qquad
     G_L=J^*\mu(\chi_L)J,
$$
其中 $\mu$ 是去质心的内部位置概率，$\mu(z^2)=\Lambda^2$。用 (4) 的变量，设
$$
    F_{r,s}(m)=\exp\{-r(\sqrt{r^2s^2+m^2}-rs)\},\qquad
    F_s(m)=e^{-m^2/(2s)},\qquad s=Y/r^2 .
$$
(3) 中只保留截断后的标记角项，得
$$
 T_{r,n}\ \ge\ T^{(L)}_{r,n}
     =C_{r,n}\,\mathbb E\left[
           s\langle F_{r,s}, G_{rs,L} F_{r,s}\rangle\right].
$$
记 $\tau_L(x)=\sqrt{\pi/x}\,x\langle F_x,G_L F_x\rangle$。则每个固定 $L$ 都有
$$
       \sum_{x_n\in I}
         |T^{(L)}_{r,n}-r^{-2}\tau_L(x_n)|\longrightarrow0 .         \tag{7}
$$
事实上在稍大正紧段 $I'$ 上，$F_{r,s}\to F_s$ 在 $L^2(\rho)$ 一致成立，由 (4) 的共同指数尾。对 $F_s$ 的紧像取有限逼近，再用 05 角频率强平均 (1)，得
$$
   \int_{I'} \left|s\langle F_{r,s}, G_{rs,L}F_{r,s}\rangle
                         -s\langle F_s,G_L F_s\rangle\right|ds\to0.
$$
这些角项在 $I'$ 上均有界。$Y/r^2$ 的密度 $g_{r,n}$ 满足
$$
        \frac1{r^2}\sum_{n\ge0}g_{r,n}(s)
           =2e^{-2r^2s}\sum_{n\ge0}\frac{(2r^2s)^{2n}}{(2n)!}
           =1+e^{-4r^2s}\le2 .
$$
故积分结论可在所有 $n$ 上求平均。$I'$ 外的质量按 (4) 后的同一 Gamma 尾处理，$s\langle F_s,G_L F_s\rangle$ 在正紧段连续，又有 $s-x_n\to0$ 依概率且在 $x_n\in I$ 一致。结合 $C_{r,n}$ 渐近即得 (7)。

由单调收敛，
$$
        \tau_L(x)\uparrow \tau(x):=
         \sqrt{\pi/x}\,x\|\Lambda JF_x\|^2=w(x)b(1/(2x)).
$$
将 (7) 与 (6) 相减，先取 $r\to\infty$ 后取 $L\to\infty$，用 $T_{r,n}-T^{(L)}_{r,n}\ge0$ 即得
$$
       \frac1{r^2}\sum_{x_n\in I}
             |r^2 T_{r,n}-\tau(x_n)|\longrightarrow0.               \tag{8}
$$
尤其径向剩余在这个频率带的总和趋零。因 $w$ 在 $I$ 上有正下界，(3)、(4)、(8) 给 (1)。这里只对有界截断用了 05 的强平均，未将它直接推广至无界角矩。

## 在宽度为半径倍数的块内取最大值

简记 $H_n=r^2 T_{r,n}$，$h_0=\lfloor r\rfloor$。对 $n/r^2$ 在任一固定正紧段内，$r$ 足够大时，
$$
      H_n\le\frac{C}r\sum_{|j-n|\le h_0}H_j,\qquad
      |H_{n+1}-H_n|\le\frac{C}{r^2}\sum_{|j-n|\le2 h_0}H_j .        \tag{9}
$$
由 (3) 只需对 $K_n(y)=y^{2n}/(n!)^2$ 证明。写 $z=y^2/(n+1)^2$，$y>0$。若 $|l|\le h_0$，则 $K_{n+l}(y)/K_n(y)\ge c z^l$，因为两边对数之差至多为 $C(l^2+|l|)/n$ 的绝对量。$z\ge1$ 取非负的 $l$，反之取非正的 $l$，求和即得首式。次式先用 $h_0|z-1|\le z^{h_0}+z^{-h_0}$ 得
$$
      |H_{n+1}-H_n|\le(C/r)(H_{n-h_0}+H_{n+h_0}),
$$
再用首式即可。$y=0$ 的核值在所用正频率上为零。

对 $k^2/r^2\in I$ 记 $J_k=\{n:|n-k^2|\le(D_0+1)r\}$。在 (9) 末式右边把求和区间扩成 $|j-k^2|\le(D_0+3)r$，这些区间的重叠数有共同上界。故由 (6) 得
$$
       \sum_{k^2/r^2\in I}
                  \max_{n\in J_k}|H_{n+1}-H_n|=O_{I,D_0}(1).
$$
固定 $0<\eta<1/2$，在每个小块 $|n-k^2|\le D_0 r$ 内，把 $H_n$ 换成其后 $\lfloor\eta r\rfloor$ 个值的均数。最大误差至多 $\eta r$ 乘上一行中的对应最大差。换后与 $\tau(k^2/r^2)$ 的最大误差至多
$$
      \frac{2}{\eta r}\sum_{j\in J_k}|H_j-\tau(x_j)|+o(1)
$$
由 $\tau$ 在稍大区间上一致连续。对 $k$ 求和除 $r$，由 (8) 与有界重叠，上极限至多 $C\eta$。送 $\eta\downarrow0$ 即得 $H_n$ 的块内结论，(3)、(4) 给 (2)。

## 同一半径上的谱计数

若完整 C 失败，则按本端法向导数 (1)、(3) 的回归段，存在一条实际**非固定**切线满足
$$
      p(2)\ge\mathbb E p(2\cos^2 U),\qquad b(1)<p(2),
          \quad U\text{ 在 }(0,\pi/2)\text{ 上均匀}.
$$
在该线取 $1/2$ 的某个闭区间邻域 $I$ 和常数 $\epsilon>0$，使 $q(x)\le d(x)-3\epsilon$ 在稍大的正紧段上成立。按 10 的记号，$\lambda_n^{\rm mag}(r)$ 是 $B_r$ 在翻号奇、水平角频率 $n$ 的单磁闭张成上所取 Rayleigh 商的下确界，$\lambda_n(r)$ 是去掉单磁限制后的下确界。对**每个充分大的实 $r$** 和任一预先固定的 $D_0>0$，除去 $o(r)$ 枚 $k^2/r^2\in I$ 的正整数 $k$，其余各 $k$ 同时满足
$$
 \boxed{\quad
       \lambda_n(r)-2n\ \le\ \lambda_n^{\rm mag}(r)-2n
          \ \le\ \frac{E_{r,n}}{N_{r,n}}
          \ \le\ d_{r,n}-\epsilon
                           \qquad(|n-k^2|\le D_0r).
       \quad}                                                       \tag{10}
$$
这是 (1)、(2) 直接给出的。也可把右端改成 $d(1/2)-\epsilon$，把 $I$ 再缩小即可。各角扇区正交，所以 (10) 同时提供 $\asymp r^2$ 个相互正交的试探方向，或只数完全平方数所得的 $\asymp r$ 个方向。同一半径内误差的例外数是小阶，例外位置可随半径改变。

因此得到一个较稀的等价检验。只取 $p(2)\ge\mathbb E p(2\cos^2 U)$ 的实际切线。在每一条这样的线上，对每个 $1/2$ 的正紧区间邻域 $I$ 和每个 $\epsilon>0$，若
$$
  \limsup_{r\to\infty}\frac1r
    \#\left\{k\in\mathbb N:\ k^2/r^2\in I,\quad
       \frac{Q[\psi_{r,k^2}]}{r N_{r,k^2}}
           -\frac{r A[\psi_{r,k^2}]}{N_{r,k^2}}\ge-\epsilon\right\}>0 ,
                                                                    \tag{11}
$$
则完整 C 成立。反向若 C 成立，每条实际切线固定，$b(a)=p(2a)$，(1)、(2) 给 (11)。也可以将花括号中的第二条件换为 $\lambda_{k^2}^{\rm mag}(r)-2k^2\ge d_{r,k^2}-\epsilon$，由 10 的 (6) 在固定点处谱底有准确值。没有证明全翻号奇扇区在固定点上的相同下盖。

此处没有取得 (11) 的实际正比例。用到的 $X$ 始终是同一条切线，判据只在经回归和本端 [固定点选择](../sphere/conjugacy.md) 9d7e83fb 后才涉及全格距。若 (11) 成立，在各候选上游下，将得到同一确定方差规范沿全部正格距的非零弱极限和所有混合矩收敛，其它确定正归一化的任意非零弱子列极限只差一个正常数。不含纯幂振幅断言。

接续可检验同一角扇区中沿质量平方乘子的变分，参见 10 [振子标量 (2)](../../20261211-ising-c4-10-replica-coupling/boundary/slope.md) fd7526c7。需要处理有号混合项，不能把 (3) 的单槽正测度直接用在两个不同质量窗之间。本批只核了直接输入的记号、(3) 的分部、(4) 的 Gamma 权、(5) 的压力换元及 (7)–(9) 的极限次序。
