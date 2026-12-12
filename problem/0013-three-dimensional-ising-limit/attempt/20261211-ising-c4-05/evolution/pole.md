# 两侧半轴原函数的极点代价

**ising-05 子研究，Lacia 的独立分析引理。** 来自[零面带权交换差 (1)–(6)](../sector/boundary.md)、[横动量换元 (3)–(5)](../sector/transport.md)的分母。假设和[两次切换](switch.md)并不相同。这里允许把同一真空原函数任意分给 $v$ 的两个半轴，在谱外也不指定实值。

## 问题和结论

取 $\lambda>0$、整数 $p\ge1$、正动量 $a,b$。对
$$
                 \frac{H(a)}{(ab+\lambda)^p}
$$
只要求在 $\log(ab)\in I$ 逼近，$I\subset\mathbb R$ 是任意非退化紧区间。特别可以只用 $ab>k^2/2$ 的一小段，$k$ 为固定横动量。前提是要在这整段上测试，若已知质量谱只支在离散点集，则本页不直接对该点集作断言。

用 $z=\log a,w=\log b$。设 $f_+(z,w)$ 在
$$
           -\pi<\Im z<0,\qquad 0<\Im w<\pi
$$
全纯，$f_-$ 在两符号反转后的管内全纯。两者在实边界连续。固定 $d\ge0$，要求
$$
       |f_\pm(z,w)|\le L \exp\{d(|\Re z|+|\Re w|)\},\qquad L\ge1. \tag{1}
$$
$H(e^x)$ 为连续非零函数，允许有相同的指数增长。假设对实 $x$、$t\in I$ 有
$$
     \left|f_+(x,t-x)+f_-(x,t-x)
                    -\frac{H(e^x)}{(e^t+\lambda)^p}\right|
                  \le\varepsilon e^{d(|x|+|t-x|)} .                 \tag{2}
$$
则对充分小 $\varepsilon>0$，
$$
        \boxed{\qquad L\ge c\,\log^p(1/\varepsilon).\qquad}          \tag{3}
$$
常数依赖 $\lambda,p,d,H,I$。特别 $\varepsilon=0$ 时没有有限的 $L$。对 $H=1$ 有匹配的构造，$L\le C\log^p(1/\varepsilon)$，且 $d=0$。任一整段上一致的有界解析延拓 $H(e^z)$ 也可乘到构造上，所用延拓须覆盖 $|\Im z|<\pi$。

## 保持乘积时移动积分线

取一枚整高斯 $\chi(z)=\exp(-l(z-x_0)^2)$，$l>0$，使
$$
                     c_0=\int\chi(x)H(e^x)\,dx\ne0.
$$
可取 $x_0$ 为非零值点再把 $l$ 取大。考察
$$
       F(t)=\sum_\pm\int_{\mathbb R+i\theta_\pm}
                 \chi(z)f_\pm(z,t-z)\,dz .                         \tag{4}
$$
当 $|\Im t|<\pi$ 可选 $\theta_\pm=(\Im t\mp\pi)/2$。每点邻域也能共用一条积分线，因两个虚部均留在相应开段。平移积分线不改积分值，由 (1) 与高斯快速下降消去两条竖边。因此 (4) 在整个开条带全纯，且
$$
                 |F(t)|\le C L e^{d|\Re t|}.
$$
对实 $t$ 让两条线分别趋向实轴，用连续性和共同上盖可在实轴积分。(2) 给
$$
            |F(t)-c_0/(e^t+\lambda)^p|\le C\varepsilon
                             \qquad(t\in I).                       \tag{5}
$$
若右端为零，实段唯一性已与 $t_*=\log\lambda+i\pi$ 处的极点冲突。这里移动的是 $z$ 的积分线，保持整个复数乘积 $e^t$ 不动，不要求 $f_\pm$ 穿过自己的实边界。

## 逼近误差

取 $h=c_1 L^{-1/p}$，$c_1>0$ 充分小，$h<\pi/4$。在上半条带 $0<\Im t<\pi$ 令
$$
     G(t)=e^{-(t-\log\lambda)^2}
           \left(\frac{h}{t-t_*-ih}\right)^p
                   \left((e^t+\lambda)^p F(t)-c_0\right).
$$
则
$$
        \sup |G|\le C,\qquad |G(t_*-ih)|\ge c_2>0 .                \tag{6}
$$
确实分母模同时至少为 $h$ 和 $|t-t_*|$，而 $e^t+\lambda$ 在 $t_*$ 有一次零，可用线段积分给出全条带上盖 $C |t-t_*|e^{|\Re t|}$。剩余指数由高斯支付，$h^pL=c_1^p$。在所测点，$|e^{t_*-ih}+\lambda|^p|F(t_*-ih)|\le C c_1^p$，令它低于 $|c_0|/2$ 即可。这里同时消掉了直接使用全条带上盖时会多出的 $\log L$。

由 (5)，$|G|\le C\varepsilon$ 于底边 $I$。映射 $t\mapsto e^t$ 将上半条带映到上半面。底边该段在 $t_*-ih$ 的调和测度为
$$
       \omega=\frac1\pi\int_{\exp I}
          \frac{\lambda\sin h}
               {(u+\lambda\cos h)^2+\lambda^2\sin^2h}\,du
                         \ge c_I h .
$$
两常数估计及 (6) 给 $c_2\le C \varepsilon^\omega$。于是 $\log(1/\varepsilon)\le C'/h$，即 (3)。

## 同阶的显式构造

对 $N\ge1$ 令
$$
  E_N(t)=\frac{\cos(N(t-\log\lambda))}{\cosh(\pi N)},\qquad
               F_N(t)=\left(\frac{1-E_N(t)}{e^t+\lambda}\right)^p .
$$
在 $|\Im t|\le\pi$ 上 $|E_N|\le1$，两端 $t=\log\lambda\pm i\pi$ 均取一。该带内 $|E_N'|\le N$，故两个极点附近的商至多 $C N$，其余区域有固定上盖。实轴上 $|E_N(t)|\le2e^{-\pi N}$，从而
$$
        \|F_N\|_{|\Im t|<\pi}\le C N^p,\qquad
        \sup_{t\in\mathbb R}|F_N(t)-(e^t+\lambda)^{-p}|
                                             \le C e^{-\pi N}.     \tag{7}
$$
取 $f_+(z,w)=F_N(z+w),\ f_-=0$，即得所称匹配上盖。

## 对零面点型的意义

例如取 $v>0$ 的积分 $f_+=\int e^{ivb}K_{+,v}(a)\,dv$。若 $K_{+,v}$ 在 $a$ 下半面全纯并按所需多项式权一致绝对可积，即得到上述正侧管的上盖。负侧同理。因而只要试图以这种两个半轴上分别可积、分别可作模位移的幅分解[换元稿](../sector/transport.md)中的分母，就已付 (3) 的必要代价。$p=1,2$ 分别对应原函数及其横向一阶导数中出现的次数。即便以 $\varepsilon$ 为 $\delta$ 的任意固定正幂，也无法只靠这种绝对值估计使代价在角频小于一次对数时保持有界。

(7) 仅匹配解析幅的上盖，逆 Fourier 核的全部位置矩还待另估。没有排除把模位移后各项相加再估、使用物理谱上的附加消去、或只对给定测度作二次逼近等做法。
