# 周期圆弧给出的同号接头公式

本页接[凸体加线段 (1)](support.md)和同题另一尝试的[对数长度表](../../20261214-fixed-point-subtraction/work/logtable.md)。在格距一的平面自旋平方根态中使用共同转角和平移。$b(s)=s_{\rm disk}(s)-a s$，$\mathcal B(K)=S(K)-a|\partial K|/(2\pi)$。沿用所引的候选输入。**几何前件**是下文单列的局部替换。这一页给出使该前件足够的两个周期体，及不需要对局部替换求经典导数的消元证明。

## 公式

令 $N=e^t\to\infty$，$h=N^{1-u}$，$u$ 依 $(0.44,0.56)$ 内固定光滑紧支概率密度 $w$ 取平均。为免混淆，$h$ 是格长，$x,y$ 是物理半径，实际盘半径为 $Nx,Ny$。全篇取
$$
            0<c\le y\le x\le C,\qquad \Delta=y-x .
$$
$x$ 是**较大**半径。用有号的 $\Delta\le0$ 使两份消元公式对称。所有只写 $o(1)$ 的弱等式均按光滑半径测试读，测试可以在 $y=x$ 不为零，支撑与 $y=0$ 和无穷远有正距。$w$ 的平均已包含在各个量中。

取两枚同侧相切圆弧，半径 $Nx$、$Ny$，在接点的两侧各用一枚，外法向连续。采用下节所述的固定宏观凸体补齐。用 $H_s$ 表半径 $Ns$ 的整盘在边界的根熵增，$H_K$ 表给定整个图的根熵增。距接点的弦长为 $\xi$。取固定的小 $\lambda>0$，定义
$$
\begin{aligned}
 C_x&=\left\langle\int_0^{\lambda h}\xi[H_K-H_x]\,d\xi
                                                  \right\rangle_w,\\
 C_y&=\left\langle\int_0^{\lambda h}\xi[H_y-H_K]\,d\xi
                                                  \right\rangle_w,\\
 \mathcal C_N(y,x)&=C_x+C_y,\qquad
              A=-2\pi C_x/x,\qquad D=-2\pi C_y/y .
\end{aligned}
$$
两份 $C_s$ 非负。若相应圆弧角距为 $\theta$，则 $\xi\,d\xi=N^2s^2\sin\theta\,d\theta$。另定义小盘与直线的单侧量
$$
   F(y)=\frac{2\pi}{y}
         \left\langle\int_0^{\lambda h}
                    \xi[H_y-H_{T_y(h)}]\,d\xi\right\rangle_w .
$$
$T_y(h)$ 为半径 $Ny$、两直边各长 $h$ 的圆头条，取一接点的**帽侧**。从一整枚半圆帽的直扫导数及上下对称性，
$$
      0\le F(y)\le\pi N
         \left[L(Ny)-\left\langle
                       F'_{Ny,+}(h)\right\rangle_w\right],\qquad
   F_s(l)=S(T_{s/N}(l))-s_{\rm disk}(s)-l p(2s) .                 \tag{1}
$$
不带下标的 $F$ 只表示这一小段帽侧的读数。以 $\Phi_N$ 表其任一原函数。目标是
$$
  \boxed{\quad
       2\pi\mathcal C_N(y,x)
          =\Phi_N(x)-\Phi_N(y)+y F(y)-x F(x)+o(1).
                \quad}                                            \tag{2}
$$
特别在同一倍率上卷积时，它是 $(1-\partial_{\log N})$ 的形式，但微分应理解为在**本张表固定**时同时移动 $x,y$，不能对已经平均的误差作点态微分。更直接写成
$$
              2\pi\mathcal C_N(y,x)
                =(1-x\partial_x-y\partial_y)
                           \int_y^x F(s)\,ds+o(1).                 \tag{3}
$$
例如在一个非负测试下，若该算子的伴随作用后仍非负，可将 (1) 直接用于 (3)。这样右边上盖的一阶原函数可取
$$
    b(Nx)-b(Ny)-
       \pi N\int_y^x\left[
             \left\langle F'_{Ns,+}(h)\right\rangle_w-i_{\rm lat}(2Ns)
                     \right]ds .                                  \tag{4}
$$
比较前要对 (4) 施以 (3) 的同一算子，不能漏掉两个端点值。这是本页保留的宏观伸长量。

## 两个周期体

取 $n\ge2$，$\omega=\pi/n$，$p$ 在 $(1/4,3/4)$ 的一个固定开区间变化，$q=1-p$，$\alpha=p\omega,\ \beta=q\omega$。在外法向角 $[-\omega,\omega]$ 上，$[-\alpha,\alpha]$ 的曲率半径为 $x$，两侧为 $y$。沿角周期 $2\omega$ 重复。每个周期交界 $\omega$ 处允许曲率半径测度有一个质量 $2\omega z$，对应长 $2\omega z$ 的平直边。所有长度在最后同时放大 $N$。只取两类
$$
              z=0,\qquad z=\zeta(x-y),\quad
                             \zeta_0<\zeta<2\zeta_0,                \tag{5}
$$
其中 $\zeta_0>0$ 可任意充分小，选定后固定。第二类的顺序是**直边、小半径、大半径、小半径、直边**。小半径两邻的曲率都较小，大半径两邻的曲率都较大。还可令 $2z$ 小于 $q(x-y)$ 的任意预设固定小倍。这在给单接头比较时有用。

记对应凸体为 $K_z$，$E_z=\mathcal B(NK_z)$。支撑函数在 $0\le\theta\le\omega$ 的两段为
$$
    x+b_1\cos\theta,\qquad
    y+b_2\cos(\omega-\theta)+\omega z\sin(\omega-\theta).
$$
将函数和导数在 $\alpha$ 处接续即可定出两常数。再作偶延拓和周期延拓。因在 $\omega$ 的导数从 $-\omega z$ 跳到 $\omega z$，所求曲率测度正是支撑函数加其二阶导数。该测度正，给出凸体。下文可令 $n$ 为偶数，以[线段表示](support.md)直接作 Minkowski 和。取 $z=0$ 时
$$
             b_1=(y-x)\sin\beta/\sin\omega,\qquad
             b_2=(x-y)\sin\alpha/\sin\omega .
$$
$K_0$ 在每个 $y$ 弧处含相切的整枚 $y$ 盘，在每个 $x$ 弧处含于相切的整枚 $x$ 盘。前者由从曲率测度中扣除 $y$，后者由将测度补到常数 $x$，再取相应支撑点得到。因此上节可取一份 $n=4,p=1/2,z=0$ 的固定 $K_0$ 作宏观补齐，下文称为参考体。

实际使用的两个周期体令 $n$ 为与 $\pi N/h$ 最近的偶数，故 $N\omega/h=1+O(h/N)$。记 $E$ 为其余熵对 $u$ 的平均，分别写 $E^0,E^1$。在第二份中求导时可先将 $z$ 当作独立变量，再换到 $\zeta$。由[线段下盖 (1)](support.md)及[经验取等](../../20261214-fixed-point-subtraction/work/equalrate.md)，一致有
$$
        |E_z|=o(t),\qquad
                \int_c^C N L(Ns)\,ds=o(t).                         \tag{6}
$$
确实下方可用 $D_y$ 加非负曲率测度，上方可加线段补到 $D_x$ 加正多边形。每次线段总物理长度有界，起始宽度有统一正下盖，余熵至多下降常数。后一正多边形的上盖见[支撑方向 (3)](support.md)。$b(Ns)=o(t)$ 在正紧段一致，$b'=\pi(L-i_{\rm lat}(2\,\cdot))$ 即给 (6)。

## 接头权及局部前件

在一段圆弧上，以 $\sigma$ 为根离所选端点的法向角距，$d$ 为这段弧的一半角长。下面实际出现的非负权为
$$
         W_d(\sigma)=
              \frac{\cos(d-\sigma)-\cos d}{\sin d}
              =\sin\sigma-\cot d\,(1-\cos\sigma),
                          \qquad 0\le\sigma\le d .                  \tag{7}
$$
其与 $\sin\sigma$ 的比值在 $[0,1]$ 内，误差至多 $C\sigma/d$。对参考体，两侧以弦长权积到固定小弧所得量，对 $x,y$ 的整个闭三角形积分为 $o(t)$。以下给一个直接证明，避免把微小尺度上的点态上盖放大。

固定参考体的 $p,\omega$，以 $dx=-\cot\alpha,\ dy=\cot\beta$ 作一次形变。两种圆弧上朝外速度分别是 $W_\alpha,W_\beta$，其中第二个取负号。该式由支撑函数微分即得。每段从两端量到弧中点。在 $x$ 弧取 $H_K-H_x\ge0$，在 $y$ 弧取 $H_K-H_y\le0$，故两种速度乘差均非负。两类整盘值扣去面积率后的积分由 $C\int(1+N L(Ns))ds$ 支付，因为 $NsH_s-a/(2\pi)=[L(Ns)-i_{\rm lat}(2Ns)]/2$。余熵的方向导数在闭三角形上乘光滑测试后分部，用 (6) 及对角上的 $b(Nx)$ 得 $o(t)$。以固定光滑权盖住紧段，且在端点附近 $W_d\ge c_d\sin\sigma$，即得上述两侧的总预算。圆头条参考在帽上的相同预算由 (1) 的整帽版本得到，包括先用长 $CN$ 的圆头条上盖所有较短直边。

据此，参考体在对数表上的读数不受以下改动影响，误差均在半径积分后为 $o(1)$。

* 截止 $\lambda h$ 改为任一固定可比的长度。每份弧长只在总长 $O(1/t)$ 的 $u$ 集合被改动。将 $\sin\sigma$ 换为 (7) 时，误差沿 $u$ 所得总权也至多 $C/t$，因 $\sigma/d\le C \xi/h$。
* 对直边参照，允许把 $h$ 改成固定倍数乘 $(x-y)h$，同时把截止按相同比例改动。在 (1) 的两个角变量中，整份有根降幅随直长非降，且非负。改变长度是将 $u$ 平移 $O((1+|\log(x-y)|)/t)$。以整帽上盖，先对 $x\ge y$ 积掉这个可积的对数，再对 $y$ 用 (6)。取整 $n$ 的相对误差可夹在两个固定倍数之间。特别在直边很短时不能将 $x-y$ 当作有正下界。

**局部替换前件。** 以下在同题的[中弧极值 (4)–(6) 及第 3 节](../../20261214-fixed-point-subtraction/work/extreme.md)及其所引前件下采用。这一部分也包括 $x=y$ 附近不等长的直线和弧。 对上述两份周期体，在每个半弧的 (7) 权下，以整盘根值作基准，允许把实际读数换成所接同两半径的参考接头；小盘接直边处用同直长的圆头条。误差按 $w(u)$ 及闭三角形上的光滑测试取平均后趋零。允许共同的 $p,\zeta$ 光滑紧参数测试。只须对 $N^2s^2 W_d(\sigma)\,d\sigma$ 这一权有此断言，$s$ 为本弧物理半径。等价的充分条件是在距端点小固定倍 $h$ 内有以 $\xi\,d\xi$ 计的绝对替换误差趋零，在余下的可比尺度中段整份绝对量趋零；遇短直边时可以直接用其实际长的圆头条在整段 $y$ 半弧作比较。该直臂自身剩余的可比尺度中段也由前述整帽和 $O(1/t)$ 预算给出。此处只要求读数的弱控制，不对替换后的各项要求点态参数导数。


## 每个接点只移一次法向角

角度 $\omega$ 固定，考虑以下三个微分算子。第二类的 $z$ 暂独立，
$$
 \begin{split}
  a_\omega&=\tan\alpha/\omega,\qquad
  b_\omega=\tan\beta/\omega,\qquad
  c_\omega=\tan(\beta/2)/\omega,\\
  X_\omega&=\Delta\partial_x+a_\omega\partial_p,\qquad
  Y_\omega=\Delta\partial_y+b_\omega\partial_p,\\
  W_\omega&=\Delta\partial_y+c_\omega\partial_p
                              -\Delta c_\omega\partial_z .
 \end{split}
$$
$X_\omega$ 在两份图上都只动 $x$ 弧，$Y_\omega$ 只在 $z=0$ 处用，$W_\omega$ 只在 $z>0$ 处用，后两者仅动 $y$ 弧。几何含义如下。

1. 在 $X_\omega$ 下，支撑函数的速度在 $x$ 弧为 $v=\Delta(1-\cos\theta/\cos\alpha)$，其余为零。它在接点连续，在弧内满足 $v+v''=\Delta$。法向分界会移动，速度导数在接点有跳跃。由接点处原一阶导数匹配，
   $$
                 v'_x(\alpha)-v'_y(\alpha)
                     =(y-x)\dot\alpha .
   $$
   这里左边为 $\Delta\tan\alpha$。故 $\dot p=a_\omega$，且直边长度不动。
2. $Y_\omega$ 的速度在整个 $y$ 弧是 $\Delta[1-\cos(\omega-\theta)/\cos\beta]$，从 $\alpha$ 延到 $2\omega-\alpha$，其余为零。于是 $\dot p=b_\omega$。
3. $W_\omega$ 在 $[\alpha,\omega]$ 上的速度为 $\Delta[1-\cos(\theta-(\alpha+\omega)/2)/\cos(\beta/2)]$，并在另一半作反射。故 $\dot p=c_\omega$。在直边法向 $\omega$，速度为零，速度导数从 $\Delta\tan(\beta/2)$ 跳至其相反数，故 $\dot z=-\Delta c_\omega$。这是保留直边所需的长度变化。没有沿整条直边付任何根增量。

每一形式也可直接代入两常数的匹配方程验证。转到 $\zeta$ 坐标，$X_\omega\zeta=\zeta$，$W_\omega\zeta=c_\omega-\zeta$。系数在闭三角形上光滑。以
$$
       X=\Delta\partial_x+p\partial_p,\quad
       Y=\Delta\partial_y+q\partial_p,\quad
       W=\Delta\partial_y+(q/2)\partial_p-(\Delta q/2)\partial_z
$$
记首项算子。在第二份图的 $\zeta$ 坐标中使用 $X,W$ 时，仍按上述坐标变换，故多出的分量分别为 $\zeta\partial_\zeta$ 和 $(q/2-\zeta)\partial_\zeta$。

在形状导数中，$x$ 弧上的速度为 $-\Delta\tan\alpha\,W_\alpha$，$y$ 弧的两种速度分别用 $-\Delta\tan\beta\,W_\beta$ 及 $-\Delta\tan(\beta/2)\,W_{\beta/2}$。固定一种接点，每周有 $2n$ 个，其中 $2n\tan\alpha=2\pi a_\omega$。对根增量减相应盘值以后，故 $X_\omega$ 给 $+\Delta a_\omega A$，$Y_\omega$ 给 $-\Delta b_\omega D$，$W_\omega$ 则给
$$
                   \Delta c_\omega(F(y)-D).
$$
确实一根 $y$ 弧两端，一端相对盘的亏量取直线接头 $F$，另一端取 $-D$。这就是允许大半径留在中央的原因。

下面将 $\Delta$ 提出，说明误差的量词。对面积率之外的整盘值，真实法向速度除去 $\Delta$ 后为 $O(\omega^2)$，全弧长物理单位有界，因此平均误差至多 $C\sup\omega^2\int(1+NL)$。以 $a_\omega,b_\omega,c_\omega$ 替换 $p,q,q/2$ 反向或正向的系数误差均为 $O(\omega^2)$，乘参考读数后由总预算消失。余下形状导数含有的系数差不能在对角上直接用 $\omega^2/\Delta$ 上盖。可以保留每份 $u$ 的准确算子一直到下一节再平均，或用如下比较说明除去 $\Delta$ 仍无损失。

在 $x=y$ 时两份图都变成同一枚盘。对 $d=x-y$ 充分小，两份图的余熵与 $b(Ny)$ 的差满足
$$
         \int |E_z-b(Ny)|\,dy\le C d(1+Y_N),\qquad
                  Y_N=\int_{c'N}^{C'N}L(s)\,ds,                    \tag{8}
$$
其中 $d,p,\zeta$ 固定，紧段略放宽。按线段加法，下面为 $b(Ny)-Cd$，上面为 $b(Nx)$ 加正多边形从零长到物理周长 $2\pi z$ 的费用。用[固定内切半径 (5)](support.md)，该费用由
$|b(N(x+O(z)))-b(Nx)|+C\int_{Nx}^{N(x+Cz)}L(s)ds$
上盖，其中 $O(z)$ 是与 $y$ 无关的固定平移。再对 $y$ 积分，用 (6) 即得 (8)。这也处理全部 $d$ 由小到大的过渡。故
$$
        \frac{a_\omega-p}{\Delta}\partial_p E_z
$$
在光滑参数平均下是 $o(1)$。先减去与 $p$ 无关的 $b(Ny)$，将 $\partial_p$ 分部后用 (8)。其余系数差同理，包括 $\zeta$ 方向。全部参数测试只需有限阶的一致范数。

由局部替换前件及上述权比较，得到三式
$$
 \begin{aligned}
       X E^0&=\Delta(pA+e_1),&
          Y E^0&=\Delta(-qD+e_2),\\
       X E^1&=\Delta(pA+e_3),&
          W E^1&=\Delta\{q(F-D)/2+e_4\}.                          \tag{9}
 \end{aligned}
$$
每个 $e_i=o(1)$ 是在 $x\ge y$ 的闭三角形上的测试意义。$p,\zeta$ 的测试紧含在其开区间内。各式先在 $x>y$ 取一阶导，误差去掉 $\Delta$ 以后才作上述测试。这一步没有假设随 $N$ 一起变动的接点方向有导数极限。

## 两次交换微分次序

以下用 $\simeq$ 表示相差上述意义的 $o(1)$。凡作微分，均可先理解为有限格距上开三角形中的分布导数。$\Delta\partial_x,\Delta\partial_y,\partial_p,\partial_\zeta$ 均可作用于这样的误差，仍为 $\simeq0$。因为乘 $\Delta$ 的方向在对角线上切向，分部后仍是固定光滑测试。不使用单独的 $\partial_x,\partial_y$ 对未知误差求导。

第一份图上 $[X,Y]=-X-Y$，使用 $(X+1)YE^0-(Y-1)XE^0=0$，代入 (9)，所有项都有一份 $\Delta$，先在开三角形约掉它，得
$$
         p(D-\Delta A_y)-q(A+\Delta D_x)\simeq0 .
$$
具体 $(X+1)(\Delta e)=\Delta Xe$，$(Y-1)(\Delta e)=\Delta Ye$，故约分后没有误差除以到边界的距离。用两份不同一阶矩的固定 $p$ 测试即得
$$
              \boxed{\quad \Delta A_y\simeq D,\qquad
                               \Delta D_x\simeq -A .\quad}          \tag{10}
$$

在第二份图上固定
$$
                 m=px+qy+z
$$
是合适的形式坐标。$X m=Wm=0$，在 $(x,y,p,m)$ 坐标中删掉 $\partial_z$ 分量即可。记
$$
                  T=\partial_p\big|_{x,y,m}
                     =\partial_p\big|_{x,y,z}+\Delta\partial_z
                     =\partial_p\big|_{x,y,\zeta}-\partial_\zeta .
$$
则
$$
                [X,W]=-X-W+(p/2)T .
$$
直接在 $\zeta$ 坐标验证同样成立。将 (9) 代入
$(p/2)TE^1=(X+1)WE^1-(W-1)XE^1$，右边除以 $\Delta$ 后为
$$
        \tfrac12[-p(F-D)-q\Delta D_x-q A-2p\Delta A_y]+o(1)
                       \simeq-\tfrac p2 (F+D).
$$
这里 $XF=0$，对 $A,D$ 用了 (10)。故
$$
         TE^1=\Delta[-F-D+o(1)],\qquad
         \partial_y E^1\big|_{x,p,m}\simeq qF .                     \tag{11}
$$
第二式从 $W=\Delta\partial_y|_{x,p,m}+(q/2)T$ 直接得到。两式再交换 $T$ 与 $\partial_y|_{x,p,m}$。右边的 $\partial_y$ 只作用在有一份 $\Delta$ 的误差上，且
$$
   \partial_y\big|_{x,p,m}
         =\partial_y\big|_{x,p,\zeta}
                       +(q-\zeta)\Delta^{-1}\partial_\zeta .
$$
故所有系数仍受控。取 $p,\zeta$ 上任意积分为一的内点测试，得
$$
                  \partial_y(\Delta D)\simeq-\Delta F'(y) .       \tag{12}
$$
特别没有随 $\zeta$ 变短的直边所产生的导数损失。

## 对角边值

把 $U=\Delta D$，取
$$
           U_0=\int_x^y F(s)\,ds-\Delta F(y).
$$
两者在 $x=y$ 处都为零。对第一份这是每个固定格距的事实，$D$ 在紧段有上盖，且乘了 $\Delta$。对第二份是原函数公式。因而
$$
                         U\simeq U_0 .                             \tag{13}
$$
具体对任一紧支光滑 $\chi(x,y)$，把它沿 $y$ 从零向上积分，遇 $y=x$ 不用使该原函数为零。所得函数仍可在紧段外截断且在对角上光滑。用 (12) 分部，边界为零。若先在开三角形验证 (12)，可在误差式中乘去掉 $0\le x-y<\epsilon$ 的截断，再对**固定 $N$** 送 $\epsilon$ 到零。每次碰到截断导数时都有相应的 $\Delta$，支撑体积趋零。各误差可由有限格距的局部可积项及上述切向分布导数表示，(8) 在固定 $N$ 也保证除法后的可积性。$U,U_0$ 的零边值使左端的普通积分分部成立。这样未引入一个未知的极限对角常数。

最后 $x A+yD=U-x\partial_x U+o(1)$ 由 (10)。在离开对角的测试上可直接对 (13) 取 $\partial_x$。若测试碰到对角，对固定 $N$ 在 $U-U_0$ 上分部，仍用两者的零边值。因此
$$
      x A+yD\simeq
        U_0-x\partial_x U_0
          =\int_x^y F(s)\,ds+xF(x)-yF(y).
$$
左端为 $-2\pi\mathcal C_N(y,x)$，改符号即得 (2)。整个消元没有令任一半径趋于无穷，也没有把 $o(t)$ 当作 $o(1)$。
