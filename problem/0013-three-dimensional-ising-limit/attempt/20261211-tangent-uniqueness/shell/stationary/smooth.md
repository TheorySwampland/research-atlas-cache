# 贴面单层的动量正则性与零次法向矩

在[射线稿](ray.md)的前提下，另用 c4-05 的[单层估计 (2)][profile]。真面点取零，固定一枚实际磁切线。下文的 $C,\delta>0$ 一致于切线，取 $0<\delta<\min(\kappa,1/2)$，其中 $\kappa$ 是单层估计的增益。对正高度任一应力分量 $I$ 或应力迹，记
$$
          Y(p,t)=\int e^{ip\cdot x}[I(x,t)]_0\,d^2x ,
                   \qquad p\in\mathbb R^2 .
$$
在 $I=\Theta$ 时写为 $V_t(p)$。所有向量均在[单点能量空间](gram.md)中。仍令 $B_X(t,|z|)=\int Q_{\Theta(x,t)}(0,z)\,d^2x$，其中 $Q_F$ 是[法向通量 (4)][charge]的双点核。区别于[二次矩 (3)][sum]先对 $x$ 取绝对值的估计，下面先积 $x$，再用光滑权测试第二位置。

## 结论

对任意光滑面函数 $f$，支撑在固定的单位环带内，$R>0$，有
$$
 \boxed{\displaystyle
 \left|\int f(z/R)B_X(t,|z|)\,d^2z\right|
          \le C_f R^{-5}
                  \begin{cases}
                    (t/R)^{-1+\delta},&0<t\le R,\\
                    (t/R)^{-3-\epsilon},&t>R .
                  \end{cases}}                                     \tag{1}
$$
$C_f$ 可用固定有限阶导数的上确界控制。第二行沿用[二次矩稿 (3)][sum]的 $\epsilon>0$。因此对支撑互隔的光滑紧支权 $f_1,f_2$，按[法向一次矩稿][moment]记
$$
 H(t)=\langle C_{33}(f_1,f_2),W(|x|^2/2,t)\rangle,\qquad
 B(t)=\iint f_1(y)f_2(z) B_X(t,|y-z|)\,d^2y\,d^2z .
$$
则有
$$
 \boxed{\begin{aligned}
       \int_0^\infty |B(t)|\,dt&<\infty,\qquad
           H'(0+)=-\int_0^\infty B(t)\,dt ,\\
       H(t)&=H(0)+tH'(0+)+O_{f_1,f_2}(t^{1+\delta}) \quad(t\downarrow0).
 \end{aligned}}                                                     \tag{2}
$$
这里允许 $H'(0+)$ 非零，反射的偶性本身没有消去这一项。

## 不对每个应力点分别取范数

取 $t=1$。支在 $r\le |x|\le2r$ 的有界权 $a$，当 $r\ge1$ 时有
$$
       \left\|\int a(x)[I(x,1)]_0\,d^2x\right\|
                    \le C r^{-3/2-\delta}\|a\|_\infty .             \tag{3}
$$
先用光滑权。将尺度 $r$ 变为一，水平积分与应力单位合付 $r^{-1}$。小磁窗宽 $h\ll1$ 在新单位为 $h/r$。由[单层估计 (2)][profile]证明中对任意张量分量的那一步，条件协方差的二阶范数至多
$$
          C r^{-1}(1/r)^{\kappa-1}(h/r)^{3/2}\|a\|_\infty .
$$
这里用的是该证明中分批的**单层**结论，没有用后面作守恒时才需的一阶面导数。对每枚小格，积分后的翻号偶壳代表只需 $C r\|a\|_\infty$ 的上盖，格的染色及外端预测都不读 $a$ 的导数。乘 $O(h^{-3/2})$ 的标定后用[平方标定 (8)][square]送 $h$ 到零，即得 (3)。平滑逼近时固定 $r$，按[单点上盖 (4)](gram.md)可传到一般有界可测权。

于是 $Y$ 关于 $p$ 强 $C^1$。置 $\alpha=1/2+\delta$。对 $t=1$ 有
$$
    \|Y(p,1)\|+\|\nabla_p Y(p,1)\|\le C,\qquad
    \|\nabla_p Y(p+h,1)-\nabla_p Y(p,1)\|\le C |h|^\alpha .         \tag{4}
$$
求导在半径 $r$ 上多付 $O(r)$，导数差再多付 $O(\min(r|h|,1))$，由 (3) 直接按二幂环求和。内盘用[单点上盖 (4)](gram.md)。一般高度由换元，向量量纲为 $t^{-5/2}$，动量自变量代为 $tp$。特别地
$$
   \|Y(p,t)-Y(0,t)-p\cdot\nabla_p Y(0,t)\|
            \le C t^{-5/2}\min\big((t|p|)^{1+\alpha},t|p|\big).
                                                                    \tag{5}
$$

## 射线等式在零动量的首项

固定单位方向 $e$，以下 $p$ 暂为正实数，写 $F(p)=V_1(pe)$。令 $D$ 为[射线稿 (1)](ray.md)同一方向的曲线。则存在实常数 $c_X$，$|c_X|\le C$，使
$$
 \boxed{\displaystyle
           \langle D(p),F(0)\rangle=-c_X p^2+O(p^{2+\delta}),
                  \qquad 0<p<1 .}                                  \tag{6}
$$
在[射线稿 (2)](ray.md)以 $F(p)$ 代 $U_t(p)$，照该稿 (6) 及其导数的论证，利用 (4) 可得
$$
   \langle D'(p),F(p)\rangle=0,\qquad
               p^2\langle D'(p),F'(p)\rangle=2\langle D(p),F(p)\rangle .
$$
确实正高度迹点可用固定小壳的有界读数，在单点能量配对及 $Q_F$ 积分中作平移。置
$$
       a(p)=\langle D(p),F(p)\rangle,\qquad
       g(p)=\langle D(p),F'(0)\rangle .
$$
由 (4) 及 $\|D(p)\|\lesssim p^{1/2}$、$\|D'(p)\|\lesssim p^{-1/2}$，
$$
        a'=g+O(p^{1+\delta}),\qquad g'=2a/p^2+O(p^\delta).
$$
其中 $a,g$ 均为 $O(p^{1/2})$。令 $h=g-2a/p$，则 $(p^2 h)'=O(p^{2+\delta})$，零端常数为零。因此 $h=O(p^{1+\delta})$，$(a/p^2)'=O(p^{-1+\delta})$，存在有界的 $c_X$ 使 $a=c_X p^2+O(p^{2+\delta})$、$g=2c_X p+O(p^{1+\delta})$。把 $F(p)$ 用 (5) 展开得 (6)。水平旋转不变性使系数与方向无关，实性由水平中心反演及复共轭得到。此处需要 $\alpha>1/2$，临界等号只会给对数误差。

## 取面权及高度积分

仍取 $t=1$。记 $\mathcal D(p)=D_{p/|p|}(|p|)$，$D_e$ 指射线方向为 $e$。由[射线稿 (5)](ray.md)用 $V_1(0)$ 代其第二向量，以及 $G_0$ 的环带定义，有
$$
 \begin{aligned}
       -\int f(z/R)B_X(1,|z|)\,d^2z
           &=\langle G_0(f(\cdot/R)),V_1(0)\rangle\\
           &=\int\frac{d^2p}{(2\pi)^2}\,\widehat f(p)
                     \frac{|p|^2}{R^2}\langle \mathcal D(p/R),V_1(0)\rangle .
 \end{aligned}                                                      \tag{7}
$$
约定 $\widehat f(p)=\int e^{-ip\cdot x}f(x)\,d^2x$。确实将 Fourier 逆式中每份指数减去零处的二阶 Taylor 多项式，因 $f$ 在零附近恒零，总和不变。对每枚环带先用[单点上盖 (8)](gram.md)交换能量向量与动量积分。按[射线稿 (1)](ray.md)的环带求和证明，绝对范数和至多 $C(|p|/R)^{5/2}$，所以可再和全部环带。

在 (7) 扣除 $-c_X |p|^4/R^4$，其积分等于 $-c_X\Delta^2 f(0)/R^4=0$。余项按 (6) 及 $\|\mathcal D(u)\|\lesssim |u|^{1/2}$ 至多 $C(|p|/R)^{4+\delta}$，对任意 $p$ 均有效。由此得 (1) 第一行在 $t=1$ 的结论。按 $B_X$ 的七次量纲及同一切线族内的相似换元即得一般 $t\le R$ 的结论。对 $B(t)$ 可取 $f(z)=\int f_1(y)f_2(y+z)\,d^2y$ 并分为有限个环带，得零端 $O(t^{-1+\delta})$ 及无穷远可积。由[法向一次矩稿][moment]的 $H''(t)=B(t)$、$H'(\infty)=0$，积分两次即为 (2)。

本页没有证明 (1) 的估计在 $x,z$ 分别取绝对值后成立，亦未用 (2) 将[二次矩](moment.md)的全高度平均改成边界值。

[profile]: ../../../20261211-ising-c4-05/energy/profile.md
[square]: ../../../20261211-ising-c4-05/energy/square.md
[charge]: ../../../20261211-ising-c4-05/energy/trace.md
[moment]: ../../../20261211-ising-c4-05/energy/moment.md
[sum]: ../../../20261211-ising-c4-05/energy/sum.md
