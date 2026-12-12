# 整未来锥图等于移动谱带两支的 Mellin 直积分

ising-max-07，Lacia。固定[双号极限 (1)–(5)](pair.md)的实际切线、增广网及其候选输入，坐标 $4ab=k^2+M^2$。另用 08 [二次剖面 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)（e778fe3b）、02 [截锥酉 (2)](../../20261211-ising-c4-02-entropy/loss/limit.md)（1b1625e3，几何计算换为增广网）、t16x [楔半圈](../../20261211-ising-kac-fold/modular/wedge.md)（0400e745）以及各自候选上游。在本页不要求整锥标准、磁谱有密度或伸缩协变。

## 结论

沿用双号极限末节的 $B$ 适配标架，$a>0$ 是外光动量，$h=\sqrt{k^2+M^2},\, r=\sqrt{Y^2+\Lambda^2}$ 作用于 $\mathcal D$，$B=ar^2$。取该侧平直楔的模共轭 $J$，则 $J$ 保持 $a,h,r$。给任一闭实空间 $V$，用第二槽 $J$ 换成复线性图
$$
       \mathcal G(V)=\{(x+iy,J(x-iy)):x,y\in V\}.
$$
即使有 $V\cap iV\ne0$，这仍为闭复线性子空间。以下 $\mathcal G_+$ 取整个未来锥真空实空间，去真空。记
$$
 \begin{aligned}
       \mathcal Z&=\overline{\operatorname{span}}\{(e^{ith}u,e^{-ith}u):
                              t>0,\quad u\in\mathbf1_{r\le t}\mathcal D\},\\
       D_\xi&=\operatorname{diag}(e^{\pi\xi/2},e^{-\pi\xi/2}),\\
       (\mathcal M f)(\xi)&=(2\pi)^{-1/2}\int_0^\infty a^{-i\xi}f(a)\,\frac{da}a .
 \end{aligned}
$$
$\mathcal M$ 对两槽同时使用。则
$$
 \boxed{\qquad
             \mathcal M\mathcal G_+
                     =\int_{\mathbb R}^{\oplus}D_\xi\mathcal Z\,d\xi .
           \qquad}                                                  \tag{1}
$$
这是闭空间等号，右侧按几乎处处落在相应纤维的普通二次可积对读。特别 $\xi=0$ 的连续代表正是[移动上端 (5)](pair.md#去掉另一端的几何读数)的 $\mathcal Z$，用一侧荷的全部实门槛即可确定。连续性指子空间投影的算子范数，因 $D_\xi$ 是局部一致有界且可逆的连续算子族。图的齐次第一槽和齐次第二槽均未删除。

## 先求一枚截锥的图

取外变量 $a$ 的楔，即 $u>0>v_{\rm coord}$，实推进使 $a$ 变为 $e^x a$。在 $da/a$ 的适配表示上推进是 $f(a)\mapsto f(e^x a)$。其图在 $\mathcal M$ 坐标为 $(F(\xi),e^{-\pi\xi}F(\xi))$。故两槽在 $a$ 坐标恰是
$$
        c_\pm\sqrt a\,\widehat g(\pm a),\qquad
        c_\pm=e^{\mp i\pi/4},\qquad
        \widehat g(a)=(2\pi)^{-1/2}\int_0^\infty e^{ias}g(s)\,ds,
                                                                    \tag{2}
$$
其中 $g\in L^2(\mathbb R_+,ds;\mathcal D)$。事实上 Plancherel 给等距，在光滑紧支 $g$ 上施 Mellin，有共同因子 $\Gamma(1/2-i\xi)\int_0^\infty s^{-1/2+i\xi}g(s)ds/(2\pi)$ 乘 $e^{\pm\pi\xi/2}$。可先乘 $e^{-\epsilon a}$ 计算再降 $\epsilon$。共同标量因子几乎处处非零，因而由 Mellin 酉和等距得满射。

此楔正曲率一的截锥沿 $v_{\rm coord}$ 移一单位，所得 $C_1=V_+\cap\{v_{\rm coord}<1\}$。它的实空间是楔实空间经 $e^{ib}e^{iB}$ 搬运。两槽分别乘
$$
             e^{\pm i h^2/(4a)} e^{\pm i a r^2}.
$$
次序如式，第二槽由 $J$ 反线性给出。在 (2) 中先吸收 $r^2$ 的平移，$g(s)$ 允许的范围变为 $g(s)\in\mathbf1_{r^2\le s}\mathcal D$。确实在 $r$ 谱上将 $s$ 向右平移 $r^2$ 即可。这样的 $g$ 由下列单项张成稠密，
$$
             g(s)=\phi(s)u,\qquad
             u\in\mathbf1_{r\le c}\mathcal D,\quad
             \phi\in C_c^\infty((c^2,\infty)),\quad c>0 .
$$
可先在 $r,s$ 的联合谱避开 $s=r^2$，该图按 $ds$ 零测。其余正距离矩形上的张量即得。于是截锥有下列稠密表，
$$
      f_\pm(a)=c_\pm\sqrt a\,e^{\pm i h^2/(4a)}
                                  \widehat\phi(\pm a)u .             \tag{3}
$$

整锥图是这张表所有实推进的闭张成。确实推进遍历 $C_T$，$T>0$，它们递增穷尽整锥，内局域元的稠密性给实空间闭包。实推进和 $J$ 对易。经 Mellin 变换后实推进为共同的标量特征标，所以整锥图在几乎每个 $\xi$ 的纤维由 (3) 的值闭张成。这一步可先取有理 $c$ 及可数稠密测试表。对与所有推进正交的波，每一表项给出一个 $L^1(d\xi)$ 函数的 Fourier 变换恒零，故同时逐点正交。反向同理。

## 零频和一般频率

按左侧积分定义
$$
       I^{i\xi}\phi(s)=\frac1{\Gamma(1+i\xi)}
              \int_0^s(s-v)^{i\xi}\phi'(v)\,dv .
$$
它在 $s\le c^2$ 为零，大端为 $O_{\xi,\phi}(1/s)$，导数为 $O_{\xi,\phi}(1/s^2)$，由 $\int\phi'=0$ 即得。它的正负频率乘子为 $e^{\mp\pi\xi/2}a^{-i\xi}$，在 $\pm a$ 处读，$a>0$。具体地，先取 Laplace 变量 $\epsilon\mp ia$，乘子为 $(\epsilon\mp ia)^{-i\xi}$，再降 $\epsilon$。

对 (3) 的两槽有
$$
   \boxed{\quad
       \mathcal M f_\pm(\xi)=
           \frac{\sqrt\pi}{2\pi}\,e^{\pm\pi\xi/2}
          \int_0^\infty s^{-1/2} e^{\pm i\sqrt s\,h}
                                   (I^{i\xi}\phi)(s)u\,ds .
         \quad}                                                     \tag{4}
$$
为核常数，先用上面的乘子将 $a^{-i\xi}\widehat\phi(\pm a)$ 改为 $e^{\pm\pi\xi/2}\widehat{I^{i\xi}\phi}(\pm a)$。余下为零频积分，在 $h$ 的标量谱上用
$$
      \lim_{\delta\downarrow0}\int_0^\infty
           a^{-1/2} e^{-\delta a\pm i(a s+h^2/(4a))}\,da
                   =\sqrt{\pi/s}\,e^{\pm i\pi/4}e^{\pm i\sqrt s\,h}.
$$
左端先在 $1/a$ 项另加负实部，用 Gaussian 积分 $\sqrt{\pi/z}\exp(-2\sqrt z\sqrt w)$（指数为 $-za-w/a$）再去掉。根取右半面分支，模至多 $\sqrt{\pi/s}$。交换积分时可在 $s$ 上加 $e^{-\epsilon s}$，先保留 $\delta>0$。去 $\epsilon$ 时 $s$ 侧用 $s^{-1/2}|I^{i\xi}\phi|$ 支配，$a$ 侧用 $(\epsilon\mp ia)^{-i\xi}$ 的一致有界及原始窗的 Fourier 快降，在零附近至多 $C a^{-1/2}$。去 $\delta$ 亦同，证明 (4)。这一步没有把 $h$ 移到 $r$ 的另一侧。

## 纤维的反向稠密

(4) 立即在 $D_\xi\mathcal Z$ 中。为得反向，固定频率 $\xi$、$c$ 及 $u$，证明表中 $I^{i\xi}\phi$ 在 $L^1(s^{-1/2}ds)$ 范数下可逼近任意 $\psi\in C_c^\infty((c^2,\infty))$。令 $g=I^{-i\xi}\psi$，由 Laplace 乘子 $I^{i\xi}g=\psi$。令 $\chi_L$ 在 $[0,L]$ 为一，$[2L,\infty)$ 为零，平滑且 $|\chi_L'|\le C/L$。取 $\phi=\chi_L g$。记 $q=(1-\chi_L)g$。它在 $[0,L]$ 为零，$|q(s)|\le C/s,\ |q'(s)|\le C/s^2$，常数与 $L$ 无关。直接积分导数得
$$
       |I^{i\xi}q(s)|\le C/L\quad(L\le s\le4L).
$$
在 $s>4L$，将 $[L,s/2]$ 分部一次，在 $[s/2,s]$ 直接用导数上盖，得 $C(1+\log(s/L))/s$。故总加权一次误差 $O(L^{-1/2})$。可数表可在每个固定紧支的光滑拓扑取稠密集，对 (4) 的加权积分连续，故没有因频率依赖选择而丢失共同零集。

现在让 $s^{-1/2}\psi(s)ds$ 趋于 $s=t^2>c^2$ 的点质量，即得 $D_\xi(e^{ith}u,e^{-ith}u)$。对 $r\le t$ 的任意 $u$ 可取 $c$ 及测试中心从上趋近 $t$（$c$ 始终小于所选中心的平方根），用强连续性恢复全部生成元。证明 (1)。

## 第一块及非标准部分

设 $P_{\mathcal Z}$ 的第一块为 $Z_0$，$\mathcal G_+$ 投影的第一块为 $R_+$。有
$$
      \boxed{\qquad
         (\mathcal M R_+\mathcal M^{-1})(\xi)
                =\frac{Z_0}{Z_0+e^{-2\pi\xi}(1-Z_0)} .
             \qquad}                                                \tag{5}
$$
确实在 $\mathcal Z$ 上记两槽限制为 $p,q$，则 $p^*p+q^*q=1,\ pp^*=Z_0$。将 $D_\xi$ 乘公共系数后，参数化算子为 $(p,e^{-\pi\xi}q)$，其 Gram 可逆。投影的第一块为 $p(p^*p+e^{-2\pi\xi}q^*q)^{-1}p^*$，给 (5)。在 $0$ 和 $1$ 处作普通连续演算。因整锥循环，$R_+$ 无核，故 $Z_0$ 无核。$\ker(1-Z_0)$ 正好由 $\mathcal Z$ 中的 $(u,0)$ 给出。其逐 $a$ 直积分就是整锥实空间与自身乘 $i$ 的交。第二槽亦可同理读出。
