# 两端 Abel 等式的矩形差分证明

本页在[截锥 (A)、(2)][cap]的条件下给出[两端 Abel][old]的短证明。使用实际模型已给的 $q\ge0$，不需 Fourier 变换、分布的点支撑定理、时间磨光或无穷区间的分数阶微分。截锥平均本身可由[高度测度的旋转平均][cone]得到。

## 输入

令 $a_0\ge0$。只在 $d=y-x>a_0$ 的长区间上定义 $\ell(x,y)=L(x,y-x)$，假定 $\ell$ 实值可测，随区间包含非降。记 $w(u)=1/(\pi\sqrt{u(1-u)})$。给定实常数 $p$、非负实值函数 $q$，假设对上述每个 $x,y$ 有绝对收敛的等式

$$
 \begin{aligned}
   \int_0^1\ell(x,x+d/u)w(u)\,du&=pd-q(y)/d,\\
   \int_0^1\ell(y-d/u,y)w(u)\,du&=pd-q(x)/d .
 \end{aligned}                                                        \tag{1}
$$

实际 $q$ 是截锥相对楔的非负模差的方向平均。结论为 $q(T)=pT^2+bT+c$，$\ell(x,y)=-q'(x)-2q(x)/(y-x)$。

## 先减去一个特解

取 $q_0(T)=pT^2$，$\ell_0(x,y)=-2pxy/(y-x)$。由 $\int_0^1 w=1$、$\int_0^1u w(u)du=1/2$，这一对满足 (1)。设

$$
       f=q-q_0,\qquad
       H(x,y)=\frac{\ell(x,y)-\ell_0(x,y)}{y-x}.
$$

固定 $x_0<x_1<y_0<y_1$，$y_0-x_1>a_0$。**在整个向外象限** $r\le x_1,\ z\ge y_0$，$H(r,z)$ 一致有界。确实

$$
 \ell(x_1,y_0)\le\ell(r,z)\le p(z-r)-q(z)/(z-r)\le p(z-r).
$$

第二步用右侧向外平均的每一项都不小于原区间。又 $|r|,|z|\le z-r+|x_1|+|y_0|$，故 $\ell_0(r,z)/(z-r)$ 也有界。

写左核 $K_x(r)=\mathbf1_{r<x}(x-r)^{-1/2}$ 和右核 $J_y(z)=\mathbf1_{y<z}(z-y)^{-1/2}$，支撑外取零。以 $z=x+d/u$ 和 $r=y-d/u$ 分别换元，(1) 化为

$$
 \begin{aligned}
 \int H(x,z)J_y(z)\,dz&=-\pi f(y)(y-x)^{-3/2},\\
 \int K_x(r)H(r,y)\,dr&=-\pi f(x)(y-x)^{-3/2}.
 \end{aligned}                                                        \tag{2}
$$

每一式均绝对收敛。这里没有声称两个未差分的核同时积分可交换。

## 有限差分后交换两次 Abel 平均

记 $\Delta_x F=F(x_1)-F(x_0)$，$\Delta_y$ 同理。两个核各自的差均可积。具体

$$
             \|\Delta_xK\|_1=4\sqrt{x_1-x_0},
       \qquad\|\Delta_yJ\|_1=4\sqrt{y_1-y_0}.
$$

以左核为例，在 $[x_0,x_1)$ 上的积分为 $2\sqrt{x_1-x_0}$，在 $(-\infty,x_0)$ 上符号相反，有限截断后取极限给同样的绝对积分。因而

$$
           \iint (\Delta_xK)(r)H(r,z)(\Delta_y J)(z)\,dr\,dz
$$

绝对收敛，可用 Fubini。先对 $z$ 用 (2) 第一式，再将 $r$ 一侧的差分别积分。这最后两份均单独收敛，所用基本式是

$$
 \int_{-\infty}^x \frac{dr}{\sqrt{x-r}(y-r)^{3/2}}
    =\int_0^\infty\frac{ds}{\sqrt s(d+s)^{3/2}}
    =\frac{2}{d}.
$$

可直接取原函数 $2\sqrt{s/(s+d)}/d$。于是原双积分等于 $-2\pi\Delta_x\Delta_y[f(y)/(y-x)]$。反向先对 $r$ 用 (2) 第二式，得 $-2\pi\Delta_x\Delta_y[f(x)/(y-x)]$。因此

$$
           \boxed{\quad
             \Delta_x\Delta_y\frac{f(y)-f(x)}{y-x}=0 .
            \quad}                                                   \tag{3}
$$

## 从四点式得到二次式

记 $S(x,y)=(f(y)-f(x))/(y-x)$。固定 $x_0=0,x_1=1$，由 (3)，$S(1,y)-S(0,y)=c_1$ 在 $y>1+a_0$ 上恒定。故该射线上

$$
               f(y)=P(y):=c_1 y(y-1)+y f(1)-(y-1)f(0).
$$

二次式的割线本身满足 (3)。对任意 $x\ne0$，取 $y_1>y_0>\max(1,x)+a_0$，在 $x,0$ 与 $y_0,y_1$ 上对 $f-P$ 使用 (3)。三个端点的残差为零，只余

$$
           (f(x)-P(x))[(y_1-x)^{-1}-(y_0-x)^{-1}]=0 .
$$

故 $f=P$ 在整轴成立。于是 $q(T)=aT^2+bT+c$，仍需确定 $a$。

## 倒数变量上的有限区间反演

固定 $T$，令 $s>0$ 且 $1/s>a_0$，记 $\lambda(v)=\ell(T,T+1/v)$。取 $u=v/s$，(1) 第一式等价于

$$
 g(s)=\frac1\pi\int_0^s\frac{\lambda(v)}{\sqrt{v(s-v)}}\,dv
      =\frac{p-a}{s}-q'(T)-q(T)s .
$$

对任意 $S>0,\ 1/S>a_0$，$\int_0^S|\lambda(v)|v^{-1/2}dv<\infty$，因为 $g(S)$ 的定义积分绝对收敛且 $\sqrt{S-v}\le\sqrt S$。再积分一次，利用

$$
       \int_v^S\frac{ds}{\sqrt{(s-v)(S-s)}}=\pi ,
$$

在绝对值上也可先用 Tonelli，得

$$
        \int_0^S\frac{g(s)}{\sqrt{S-s}}\,ds
                 =\int_0^S\frac{\lambda(v)}{\sqrt v}\,dv .          \tag{4}
$$

左边绝对收敛，故 $a=p$。此后左边直接算得 $-2q'(T)\sqrt S-\frac43 q(T) S^{3/2}$，即把右边 $\lambda(v)$ 换成 $-q'(T)-2q(T)v$ 的结果。两者在每个内区间的正权积分相等，而前者非增，后者连续。若某点前者严格较大，取该点左邻小段即矛盾。若严格较小，取右邻小段。故处处相等，即

$$
       L(T,d)=-q'(T)-\frac{2q(T)}d ,\qquad d>a_0 .
$$

这里 (3) 只要求原等式对长区间成立。(4) 中用了两个有限区间上的普通积分，完全没有把非绝对可积的无穷尾作两次无符号的换序。

[cap]: ../../20261211-ising-c4-02-entropy/cap.md
[old]: ../../20261211-ising-c4-02-entropy/abel.md
[cone]: fillet-cone.md
