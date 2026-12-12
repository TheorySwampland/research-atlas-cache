# 内点镜相关的严格缺口

Lacia，ising-c2-08。采用[内点稿 (1)–(5)](mirror.md)的单切线及候选输入。以下对数上盖取等可在**单枚切线、单个位置**上判定整场固定。另给只用该切线二点的定量缺口，不假定有尺度律或整锥标准。

## 由二点给出缺口

写 $K=K_X$，$d\eta(h)=dh/(\pi\cosh h)$。设 $1<T<\infty$，$q=T-1$，$\theta>0$，取[实曲线](mirror.md#条带中的实曲线)的上边界，
$$
 \begin{aligned}
       z_h&=\left(\frac{iT e^h}{q+i e^h},
                               \frac{i\theta e^h}8,0\right),\\
       R_*&=\sqrt{\theta Tq},\qquad
       R(h)=\frac{R_*e^h}{\sqrt{q^2+e^{2h}}},\qquad
       \vartheta(h)=\arctan(e^h/q),\\
       x(h)&=\log R(h),\qquad
       y_h=K(R(h))^{-1/2}\phi(z_h)\Omega,\qquad \|y_h\|=1 .
 \end{aligned}
$$
整锥极限另取 $T=\infty,\theta=1$，用 $z_h=i e^h p_1,\ R(h)=e^h,\ \vartheta(h)=0$。$I$ 为有限 $T$ 时的 $I_X(T;\theta)$ 或整锥的 $I_X(1)$。固定 $s\in\mathbb R$，令
$$
 \begin{aligned}
       R_{12}(h,s)&=\sqrt{R(h)R(h+s)}\cosh(s/2)
                    \exp\!\left(\tfrac i2(\vartheta(h)-\vartheta(h+s))\right),\\
       m_s(h)&=|\langle y_h,y_{h+s}\rangle|
            =\frac{|K(R_{12}(h,s))|}
                   {\sqrt{K(R(h))K(R(h+s))}} .
 \end{aligned}
$$
$K$ 在右半平面用[磁质量 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量)的 Laplace 延拓。两点的复距离取平方为 $-2(z_{h+s}-\bar z_h)_u(z_{h+s}-\bar z_h)_v$ 且实部为正的根，可直接核对上式。管内二点公式先在纯虚位移按 Lorentz 变换算得，再由全纯唯一性延拓。

有
$$
 \boxed{\qquad
     1-I\exp\left[-\int \log K(R(h))\,d\eta(h)\right]
         \ \ge\
        \sup_{s\in\mathbb R}
            \frac{\operatorname{Var}_\eta m_s}{2(1+e^{|s|})}
            \ \ge0 .
         \qquad}                                                    \tag{1}
$$
最右等号要求 $K$ 为纯幂。若左端为零，$X$ 是整场固定点。特别若 $X$ 非固定，[内点稿 (2)](mirror.md#读数与上盖)的全部不等式都严格，包括整锥的一式。

## 调和归一

先令 $T$ 有限。在条带 $|\Im z|<\pi/2$ 取全纯乘子 $b$，使
$$
      |b(h\pm i\pi/2)|=K(R(h))^{-1/2},\qquad
      b(\bar z)=\overline{b(z)},\qquad
      b(0)=\exp\left[-\tfrac12\int\log K(R(h))\,d\eta(h)\right].
$$
可先对边界的实对数用 Poisson 公式，再取调和共轭，在实轴为零归一，最后取指数。边值光滑、至多线性增长，局部可用光滑紧支部分和远端的光滑延拓分开取得闭边界值。边界实对数有上界，因为 $R(h)\le R_*$ 且 $K$ 递减，故 $b$ 有界。

用内点稿的 $F(z)=\Delta_T^{1/4+i z/(2\pi)}\phi(p(z))\Omega$ 的全纯版本。按该稿[平方余量 (5)](mirror.md#条带的平方余量)，本次以 $b$ 作乘子得到
$$
 \begin{aligned}
     v(h)&=b(h+i\pi/2)\Delta_T^{ih/(2\pi)}\phi(z_h)\Omega,\qquad
                     v_0=b(0)F(0),\\
     1-b(0)^2 I&=\int\|v(h)-v_0\|^2\,d\eta(h).
 \end{aligned}                                                       \tag{2}
$$
核对无穷端时可先保留模谱窗，$b$ 有界而 $F_N$ 在竖边至多按 $e^{\beta |h|}$ 增长，$\beta<1$。只对向量本身作调和测度表示，边界范数至多一，再展开平方并撤去模谱窗即可。于是 $\|v_0\|\le1$。

因为 $v(h)$ 与 $\Delta_T^{ih/(2\pi)}y_h$ 仅差单位相位，
$$
 \left|m_s(h)-|\langle v_0,\Delta_T^{-is/(2\pi)}v_0\rangle|\right|
                 \le\|v(h)-v_0\|+\|v(h+s)-v_0\|.
$$
取平方并积分，利用 $\cosh(h+s)/\cosh h\le e^{|s|}$ 即得 (1)。令 $\theta=1$、$T\uparrow\infty$，按内点稿的对数支配收敛及 $0\le m_s\le1$，每个固定 $s$ 的不等式都传到整锥极限，故上确界亦然。

## 等号的曲率计算

若右边的上确界是零，每个 $m_s$ 均为 $h$ 的常数。令 $g(x)=\log K(e^x)$，在每个实点的一个复邻域全纯。对固定的 $h$，$s\to0$ 时
$$
  \begin{aligned}
      \log m_s(h)
         &=\frac{s^2}8
             \big[g'(x(h))-(x'(h)^2+\vartheta'(h)^2)g''(x(h))\big]
                                  +O_h(|s|^3) .
  \end{aligned}                                                      \tag{3}
$$
事实上 $\log R_{12}$ 的实部是两端 $x$ 的均值加 $\log\cosh(s/2)$，虚部为两端角差的一半。取 $g$ 的实部后减去两端 $g$ 的均值，二阶系数即为 (3)。故方括号为常数 $c$。

有限 $T$ 时，$x'^2+\vartheta'^2=1-e^{2x}/R_*^2$，$x$ 走遍 $(-\infty,\log R_*)$。所得常微分方程给
$$
        g'(x)-c=A\,\frac{e^x}{\sqrt{R_*^2-e^{2x}}}
$$
于该区间。$g'$ 在 $\log R_*$ 处有限，所以 $A=0$。实解析唯一性把仿射式延到全轴。整锥时方程为 $g'-g''=c$，给 $g'-c=Ae^x$。由滑动幂及磁谱导数估计，$g'$ 在全轴有界，故仍有 $A=0$。单位归一给出 $K(r)=r^{-2d}$。

最后若 (1) 左端为零，纯幂下有限 $T$ 有 $I=(\theta r)^{-d}$，$r=1-1/T$。这是[内点稿的参考期望](mirror.md#纯幂下有限参数的等号)在任意 $\theta>0$ 的值。同一尾比较给全部阈值相等，因为外部 $b$ 权仍处处正，于是整场固定。整锥时有 $I=1$，直接用[内点稿的整锥等号](mirror.md#纯幂下整锥极限的等号)。这一步才从纯幂二点回到整场。
