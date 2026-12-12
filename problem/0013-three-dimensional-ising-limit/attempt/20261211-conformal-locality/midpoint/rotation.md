# 横向窄窗排除两侧之间的纵向延迟

固定一条实际磁切线，采用[混合交换子 (1)–(4)](mixed.md)及其候选输入。另用 07 的[非真空零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)、[单腿换轴](../../20261211-ising-c4-07-radial-comparison/commutator/frame.md#单腿换轴)的诱导表示，以及[增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)的 Poincaré 协变、楔对偶和开菱形真空循环性。

## 结论

对于 $f,g\in L^2(dy;\mathcal L)$，存在有界算子 $K^0(f,g)$ 使
$$
   \boxed{\quad
    K\big(u(p)f(y),v(p)g(y)\big)
      =\left(\int_0^\infty\overline{u(p)}v(p)\,\frac{dp}p\right)K^0(f,g)
        \quad\big(u,v\in L^2(dp/p)\big).
       \quad}                                                       \tag{1}
$$
也就是说，[混合系数 (3)](mixed.md)几乎处处与 $p$ 无关。关键用到横向位置和反向零旋转同时放缩。异侧纵向局域性本身只给单向支撑，下文不将单向支撑换成点支撑。

## 紧带上湮灭一枚弱零参数

在任一正紧段 $[l,L]$ 中取单粒子正交表 $x_1,\ldots,x_m$。同一侧 $\sigma$ 固定，有
$$
       \sum_{j=1}^m\|c_\sigma(x_j)\xi\|^2
                    \le \lfloor R/l\rfloor\|\xi\|^2 ,
                         \qquad \xi\in\mathcal H_R .                \tag{2}
$$
确实写 $c_j=c_\sigma(x_j)$，$A=\sum c_j^*c_j$。取 $\|\xi\|=1$，$E=\langle\xi,A\xi\rangle$，同侧交换式给
$$
       E^2\le\|A\xi\|^2
             =E+\sum_{i,j}\|c_i c_j\xi\|^2 .
$$
由于 $c_j\xi$ 在低至少 $l$ 的带上，按 $\lfloor R/l\rfloor$ 归纳即得 (2)。故固定带限 $\xi$ 时 $x\mapsto c_\sigma(x)\xi$ 在此正紧段是反线性的 Hilbert–Schmidt 算子，把弱零列送至强零列。

以后可将输入放宽到 $\mathcal E=\operatorname{Dom}\sqrt b$。对参数 $x$ 的正紧带 $[l,2l]$，由[带限估计 (4)](mixed.md)，有
$$
 \|c_\sigma(x)\xi\|+\|c_\sigma^*(x)\xi\|
          \le C\|x\|\big(\|\xi\|+l^{-1/2}\|\sqrt b\,\xi\|\big).
                                                                    \tag{3}
$$
把输入 $b$ 切成长度 $l$ 的段，每段的输出落在长度至多 $2l$ 的段内，重叠数有界，对各段平方求和即可。故 (2) 后的结论适用于固定 $\xi\in\mathcal E$。若参数的各个二幂带的
$(1+l^{-1/2})\|\mathbf1_{[l,2l)}x\|$ 有共同的可和上盖，带外可统一舍去，结论仍成立。对下文参数，$\Phi_\sigma(x)$ 在 $\mathcal E$ 上确为此求和所得。将 $x$ 截频，$W^\sigma(tx)$ 强收敛，由微分式
$$
       W^\sigma(tx)\xi-\xi=i\int_0^t W^\sigma(sx)\Phi_\sigma(x)\xi\,ds
$$
先在截频时使用，再去掉截频即可。截频时可先用 $\mathcal H_R$，后按 (3) 逼近。

## 开楔之间的矩阵元

任取有界纵向开区间 $J=(v_-,v_+)$。取有界的 $C,D$，各自在以下两域内的某个紧含开菱形中局域，
$$
        C:\quad u<0,\ v>v_+ ,
       \qquad D:\quad u>0,\ v<v_- .
$$
要求对 Poincaré 群的共轭作用范数光滑。用菱形稍小的开区及小的光滑群卷积，两类真空波 $C\Omega,D\Omega$ 各自在整个空间稠密。两者在 $\mathcal E$。

取 $h\in C_c^\infty(J)$，置 $u_h(p)=ip\int e^{ipv}h(v)\,dv$。这里 $u_h$ 是纵动量的函数，$u$ 单独使用时仍为时空坐标。取 $r\in\mathcal L$ 及 $f\in C_c^\infty(\mathbb R)$，设
$$
       x_{n,\gamma}(p,Y)
            =u_h(p)\sqrt n\,f(n(Y-\gamma))\,r .
$$
$z_{n,\gamma}$ 用 $l,g,q$ 分别代替 $h,f,r$，$l$ 也支在 $J$。$Y$ 是单粒子横坐标，$\gamma$ 是窄窗中心。以下常省略下标 $n,\gamma$。则每个固定 $\gamma$ 都有
$$
 \boxed{\quad
      \langle D\Omega,K(x,z) C\Omega\rangle
             -\langle D x,C z\rangle\longrightarrow 0 .
       \quad}                                                       \tag{4}
$$
先取所有测试实，内部实结构由楔模共轭给出。[纵向动量稿的实测试](../horizon/energy.md#测试类与延拓)及[Weyl 定位](../horizon/weyl.md)给
$$
          D x=\Phi_+(x)D\Omega,\qquad C z=\Phi_-(z) C\Omega .
$$
事实上 $D$ 与相应整个正侧酉群对易，$C$ 与负侧酉群对易，且生成元的真空波就是单粒子。此处没有使用 $D$ 与负侧、$C$ 与正侧的对易。参数在每个正紧带弱趋零，因为横窗缩至点，(3) 所需的带范数上盖在低端为 $O(l^{1/2})$、高端迅降，这里的 $l$ 指二幂段下端。故两份湮灭作用强趋零。于是
$$
 \begin{aligned}
       \langle D x,C z\rangle
          &=\langle c_+^*(x)D\Omega,c_-^*(z) C\Omega\rangle+o(1)\\
          &=\langle D\Omega,K(x,z)C\Omega\rangle
                +\langle c_-(z)D\Omega,c_+(x) C\Omega\rangle+o(1).
 \end{aligned}
$$
各项可先截参数频带及输入纵向动量，随后按 (3) 极限。得到 (4)，再以测试的复线性张成扩至任意复参数。该复化只用 (4) 的两个槽对各自单粒子参数为反线性和线性，无须把一个复测试当成自伴场。

令 $\chi\ge0$ 是任一紧支连续函数，写 $K^\chi(p)=K_{\sqrt\chi\,r,\sqrt\chi\,q}(p)$，右边采用[混合稿 (3)](mixed.md)。则
$$
 \lim_{n\to\infty}\int\chi(\gamma)\langle D x_{n,\gamma},C z_{n,\gamma}\rangle\,d\gamma
       =\langle f,g\rangle\int_0^\infty
            \overline{u_h(p)}u_l(p)
                  \langle D\Omega,K^\chi(p) C\Omega\rangle\,\frac{dp}p .
                                                                    \tag{5}
$$
确实 (4) 可支配收敛。对固定的两个纵频参数和内部向量，$K$ 中关于横变量的两个 $L^2$ 参数给有界型，按[混合稿 (2)](mixed.md)是乘法型。故只须计算两横参数的逐点积对 $\gamma$ 的积分，即
$$
          \int \chi(Y-t/n)\overline{f(t)}g(t)\,dt
                 \ \longrightarrow\ \chi(Y)\langle f,g\rangle
                                                \quad\text{于 }L^1(dY).
$$
这避免选取随 $\gamma$ 变化的逐点系数版本。

## 缩到一点的反向零旋转

用 $F(\kappa),G(\kappa)$ 表 $f,g$ 的酉 Fourier 变换，取负号。单粒子窄窗在 $p,k$ 坐标是
$$
       x_{n,\gamma}(p,k)
           = n^{-1/2}e^{-ik\gamma} u_h(p)F(k/n) r .
$$
记 $\mathcal D_{n,\gamma}$ 为在横向使用上述等距变换，把 $(p,\kappa)$ 空间送到 $(p,k)$ 空间，在内部变量恒等。把保持 $v$ 的零旋转
$$
       (u,v,y)\mapsto
          (u+\theta y+\theta^2v/2,\,v,\,y+\theta v)
$$
绕横点 $\gamma$ 共轭，参数取 $\theta=c/n$，记实现酉为 $R_{n,\gamma}(c)$。对任意固定 $c\in\mathbb R$、固定 $\gamma$、任意外部二次波 $X(p,\kappa)$ 及任意内部 $r$，
$$
 \boxed{\quad
       R_{n,\gamma}(c)\mathcal D_{n,\gamma}(X r)
            -\mathcal D_{n,\gamma}((T_c X) r)
                      \longrightarrow0\quad\text{强},
       \quad}                                                       \tag{6}
$$
其中
$$
       T_c X(p,\kappa)
        =X\left(p-c\kappa+\frac{c^2\kappa^2}{4p},\
                            \kappa-\frac{c\kappa^2}{2p}\right).
$$
该式是无质量标量轨道作用，保 $dp\,d\kappa/p$，偶然到达 $p'=0$ 的线为零测集。

核对 (6)。先把横向平移消去，取 $\gamma=0$。按 07 [自旋稿 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计)的外部微分式，动量换元为
$$
     p'=p-c\kappa+\frac{c^2(\kappa^2+M^2/n^2)}{4p},
      \qquad
     \kappa'=\kappa-\frac{c(\kappa^2+M^2/n^2)}{2p}.
$$
这也由平移相位 $a u+p v-k y$ 直接算出。对几乎处处的固定 $p,\kappa$，$p'$ 趋向严格正值。按 07 [单腿换轴](../../20261211-ising-c4-07-radial-comparison/commutator/frame.md#单腿换轴)，静止标架夹角 $\omega$ 满足
$$
           2(1-\cos\omega)
                      =\frac{M^2 c^2}{n^2 p p'} .
$$
所以对每个固定正质量和整数自旋，内部相位趋于一。07 的零质量排除保证无需额外小群作用。先对紧支光滑外波的矩阵元取极限，以一端紧支及另一端上确界、内部向量的二次质量支配，再由酉性和稠密性得 (6)。没有对 $r\in\ker\Lambda$ 假设任何质量或自旋矩，亦未要求 $\ker\Lambda$ 在真实零旋转下不变。

## 求导

取 $h,l$ 均为 $J$ 内紧支光滑函数的一阶导数。置 $X=u_h F,\ Z=u_l G$。在 $L^2(dp\,d\kappa/p)$ 中有
$$
          T_c X=X-c L X+o(|c|),\qquad
               L=\kappa\partial_p+\frac{\kappa^2}{2p}\partial_\kappa .
                                                                    \tag{7}
$$
确实 $u_h(p)=O(p^2)$ 于零，故 $LX$ 二次可积，且可在此图上以远端和 $p=0$ 的光滑截断逼近。后者在 $p\asymp\epsilon$ 只多付 $C/\epsilon$，由二次零支付。在光滑紧支域由显式换元求导即可。更关键的是 $LX$ 仍是 (5) 所允许的测试的有限和。横向的 $\kappa,\partial_\kappa$ 只取导数或乘坐标。纵向的 $u_h/p,u_h'$ 仍是 $ip$ 乘同一 $J$ 中紧窗的 Fourier 变换，因为 $h$ 有紧支原函数。$Z$ 同样。

现对 (5) 左边两个向量同时作用 $R_{n,\gamma}(c)$。$C,D$ 在共轭下各自按算子范数趋回自身，先取固定 $c$，用 (6) 与支配收敛。因此若把两个外波 $X,Z$ 换成 $T_c X,T_c Z$，左边的极限不变。再用 (7) 展开，误差为 $o(|c|)$，一致于 $n$，因为左边积分的配对范数至多 $\|\chi\|_1\|D\|\|C\|$ 乘两枚内部范数。只对一次项用 (5)，并令 $c\to0$。记 $k(p)=\langle D\Omega,K^\chi(p) C\Omega\rangle$，便得
$$
   0=\langle F,\kappa G\rangle
          \int_0^\infty
             \left((\overline{u_h}u_l)'-
                             \frac{\overline{u_h}u_l}{p}\right)
                               k(p)\,\frac{dp}p .
                                                                    \tag{8}
$$
其中两份 $\partial_\kappa$ 项之和用
$\int \kappa^2(\overline F G)'d\kappa=-2\langle F,\kappa G\rangle$。可取 $f,g$ 使前面系数非零，例如把非零实横窗乘同一非零频率的相位。没有在有限 $c$ 时要求 $T_c X$ 保持紧纵窗。

对每组 $h,l$，$C\Omega,D\Omega$ 各自稠密，(8) 的被积函数有共同的算子范数可积上盖，故
$$
          \int_0^\infty
             \left(\frac{\overline{u_h}u_l}{p}\right)'
                            K^\chi(p)\,dp=0                          \tag{9}
$$
按弱算子成立。现在可变动 $J$，因为 (9) 已不含所选局域测试算子。以任意两枚 Schwartz 原函数作紧支逼近，(9) 仍成立，端点 $p=0$ 由二次零控制。故 $u_h,u_l$ 均可取任意正紧支光滑测试，先除以 $p^2$ 并用逆 Fourier 变换即可。于是 $\overline{u_h}u_l/p$ 可以是任一这样的测试，$K^\chi$ 在 $(0,\infty)$ 的分布导数为零。由有界性即为常数。

最后用任意非负 $\chi$，任意内部 $r,q$ 和横向乘法型，将结论延到任意横向参数 $f,g$。具体先取简单张量，$\overline f g$ 的标量部分可在 $L^1$ 以连续紧支函数逼近，后者为非负连续紧支函数的复张成。再用全局上盖和二次稠密性。得到 (1)。
