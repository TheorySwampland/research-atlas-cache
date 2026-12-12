# 磁点的圆盘模配对只用一枚 Bessel 变换

沿用[切楔图 (1)–(6)](shift.md)的全部候选前提。另用 02 [偏心磁点 (1)–(2)][cap]、[图投影 (3)–(5)][tangent]及[盘心点极限 (1)–(3)][middle]。与单侧截锥压力的区别是保留两族图的完整交，包括任意接近重合的方向。本页不要求 $Q_+,Q_-$ 对易。

## 结论

任一实际切线 $X$，点为 $(t,x,y)=(0,d,0)$，$0<cd<1$，盘半径及圆心横坐标均为 $1/(2c)$。写 $\psi=\Psi(id,id,0)$ 为转到楔中线后的单磁波，$\|\psi\|^2=K_X(2d)$，$\mathsf T\psi=\psi$。在 $\mathcal L=L^2((0,\infty),ds;\mathcal H)$ 上用
$$
  \begin{gathered}
        (\mathcal B f)(s)=\int_0^\infty J_0(2\sqrt{st}) f(t)\,dt ,
        \qquad E=E_+(c),\qquad
          E_\pm(c)(s)=\mathbf1_{\{s<cQ_\pm\}},\\
         Q_+=Q,\qquad Q_-=\mathsf T Q\mathsf T,\qquad
         C=E\mathcal B\mathsf T E,\qquad
         g(s)=e^s E(s)\psi .
  \end{gathered}
$$
$J_0$ 是零阶 Bessel 函数，$\mathcal B$ 为自伴酉，$\mathsf T$ 逐 $s$ 作用。把 $\mathcal L$ 看成实 Hilbert 空间，内积写作 $(\ ,\ )$。$C$ 在 $E\mathcal L$ 上是实自伴收缩。外正则盘的四分之一模范数平方为
$$
 \boxed{\qquad
   \Gamma_{D_c}(d)= K_X(2d)+4\|(1-C)^{-1/2}g\|^2 .
           \qquad}                                                  \tag{1}
$$
这里的逆只作谱二次型，等价地
$$
 \begin{aligned}
  \|(1-C)^{-1/2}g\|^2
       &=\sup_{h=Eh}\{2(g,h)-\|h\|^2+(h,\mathcal B\mathsf T h)\}\\
       &=\tfrac12\sum_{n=0}^{\infty}
                   (g,((1+C)/2)^n g).
 \end{aligned}                                                       \tag{2}
$$
没有使用 $1-C$ 的谱隙。各项非负。特别
$$
 \begin{aligned}
 \|g\|^2
    &=\tfrac12(\|e^{cQ}\psi\|^2-K_X(2d)),\\
 \Gamma_{D_c}(d)
    &\ge K_X(2d)+4\|g\|^2+4(g,\mathcal B\mathsf T g).
 \end{aligned}                                                       \tag{3}
$$
第二行取 $h=g$。内积中压缩后的交叉项不另假设符号。以下积分在物理奇扇区即可，所有图权都已消去。

## 单侧差向量

先取关于时间反射不变的实锐时面窗 $\xi$，够小而支在 $D_{c_0}$ 内，$c<c_0<1/d$。记 $\eta=\Delta_W^{1/4}\xi$。在 $p=Q_+$ 表示下，[切楔图 (5)](shift.md)的向量对 $0<r<c$ 有
$$
   a_c(\omega,r)=\frac{e^{i\pi/4+\pi\omega/2}}{\sqrt{2\pi}}
            \int_0^\infty e^{rp}p^{-1/2-i\omega}\eta(p)\,dp .
                                                                       \tag{4}
$$
事实上 $\xi=e^{ic_0Q}\xi'$，$\xi'\in K(W)$，故在 $\log p$ 上把 $\xi'$ 移到上方 $i\pi/2$，取得 $e^{c_0 p}\eta(p)$。因子 $e^{i(c_0-r)p}$ 变为 $e^{-(c_0-r)p}$，幂与微元产生 (4) 中的相位和指数。严格地先把 $r$ 对 $(0,c)$ 内光滑紧支窗积分。高 $p$ 以分部积分得闭四分之一圈上一致任意幂衰减，低 $p$ 以 $p^{1/2}dp/p$ 收敛。$\xi'$ 的移线在二次范数有共同上盖，故可用截断矩形移线并按 $L^2$ 取边值。再用 $e^{c_0 Q}\eta$ 的普通范数上盖去窗。

由楔图与盘图的投影距离积分，令 $d\varpi=d\lambda/(\pi\lambda^{3/2})=2e^{-\pi\omega}d\omega$，得到
$$
   \|\Delta_{D_c}^{1/4}\xi\|^2-\|\Delta_W^{1/4}\xi\|^2
       =2\int \mathcal I_{\omega,c}(a_c(\omega))\,d\varpi .
                                                                     \tag{5}
$$
先去磁窗。按偏心磁点稿，$\eta\to\psi$ 在 $e^{c_0 Q}$ 图强收敛，可在开始时略减 $c_0$。式 (4) 的右边在 $L^2(d\varpi\,dr)$ 也强收敛，由 Plancherel 其范数平方为 $\|e^{cQ}\eta\|^2-\|\eta\|^2$。仅此尚不够把无界逆换到极限。对两枚窗之差用 (5)，左边由盘中线强点极限趋零，故右边也给逆平方根图范数的 Cauchy 性。实自伴谱演算的闭性保证 (5) 对磁点仍取等。外正则盘可直接用盘内时间段的实向量作同一反射延拓，或以任一严格更小开盘的窗差图上盖控制收敛。

## 同时去掉所有图权

对 $a(\omega,r)$ 先乘 $\sqrt2 e^{-\pi\omega/2}$ 换回 Lebesgue 测度。再在 $\omega$ 变量作酉逆 Fourier 变换到 $\log p$，所得函数记作 $f(p,r)$。最后取
$$
         s=pr,\qquad
        (\mathcal V a)(p,s)= e^{-i\pi/4}p^{-1/2}f(p,s/p).
$$
这是到 $\mathcal L$ 的满酉，物理变量 $p$ 用 $dp/p$。原来的 $E_c$ 变成 $E$。由 (4)，磁点上的 $\mathcal V a_c=\sqrt2\,g$。

为核对另一面的反射，记原双谱变量为 $(\omega,\tau)$，后者对 $r$ 使用[切楔图 (3)](shift.md)的 Mellin 约定。经过换元，$s$ 的 Mellin 频率仍为 $\tau$，$\log p$ 的 Fourier 频率成为 $t=\omega-\tau$。因此 $\mathsf T(\omega-\tau)$ 恰为原物理时间反射的纤维。按反线性，常数相位 $e^{-i\pi/4}$ 使 (3) 中的 $-i$ 再乘 $-i$。由
$$
       \int_0^\infty x^{-1/2-i\tau}J_0(2\sqrt x)\,dx
                    =\frac{\Gamma(1/2-i\tau)}{\Gamma(1/2+i\tau)}
$$
便有
$$
       \boxed{\quad
           \mathcal V \big(\textstyle\int^\oplus
                     \mathcal T_\omega\,d\varpi\big)\mathcal V^{-1}
                       =-\mathcal B\mathsf T .
             \quad}                                                 \tag{6}
$$
上述 Mellin 等式也可只在光滑测试上核验。$\mathcal B$ 在 $e^{-as}$ 上等于 $a^{-1}e^{-s/a}$，$a>0$，由幂级数积分即得。指数波张成稠密子空间，保内积且平方为一，故给自伴酉。把指数波移到 Mellin 侧就给所写 Gamma 比及 $\tau\mapsto-\tau$ 的换元。$\mathsf T$ 反线性使 $s$ 的频率反号再抵消一次，和 (3) 的同频率记法相同。

式 (6) 与 (5) 合起来给 (1)。对 $\omega$ 的直积分可先用有界连续谱截断，再单调取极限。展开 $(1-t)^{-1}=\frac12\sum_{n\ge0}((1+t)/2)^n$ 得 (2)，而 (3) 第一行只要对 $s$ 直接积分。

## 选择判据

对 $c=1/2,\ d=1$，若能对每枚实际切线证明
$$
         4\sup_{h=Eh}\{2(g,h)-\|h\|^2+(h,\mathcal B\mathsf T h)\}
                               \ \ge\ 1-K_X(2),                    \tag{7}
$$
则得完整 Comparator C。确实单位盘内核包含于外正则盘，图距离在外正则盘较小，所以 (1) 的下盖也给 02 [中心 (1)][middle]所用的盘心下盖。接该稿与[两侧极限 (1)][radius]的原格回归和 07 全固定后的选择，给出整场、任意正实格距和混合矩。反过来，全固定时用任意稍大的盘与固定点的模几何，再缩回半径一，(7) 必取等。仍缺对 (7) 的反向估计。

[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[tangent]: ../../20261211-ising-c4-02-entropy/isolate/tangent.md
[middle]: ../../20261211-ising-c4-02-entropy/front/middle.md
[radius]: ../../20261212-ising-12-scale-flow/cone/radius.md
