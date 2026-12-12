# 全部幂坐标上的尺度分布和方差

ising-max-10，Lacia。沿用[幂坐标 Hardy 核 (1)–(3)](sector.md)的 $a,d,p,M_\pm,f,\Pi$。本页 $d$ 在任意给定的 $(0,1/2)$ 内紧段，$1\le p<\infty$。采用 03 [外函数 (1)、(3)](../../20261211-ising-c4-03-even-channel/support/outer.md)（Git blob aa5c25c6）中的条带概率，$\theta=\pi/p$ 时记作 $P_\theta$，即
$$
    P_\theta(t)=\frac{\sin\theta}{2\pi}
       \left(\frac{1}{\cosh t-\cos\theta}
                    +\frac{1}{\cosh t+\cos\theta}\right).
$$
在 $\theta=\pi$ 用 $\delta_0$。

## 概率

记 $\nu_\pm$ 为 $(\ell/2)^{-2a} M_\pm(\ell)d\ell$ 在 $v=\log(\ell/2)$ 下的推前，令
$$
                  \nu_{p,d}=\nu_++\nu_-*P_{\pi/p}.
$$
这是均值为零的概率，且对任意 $0<\xi<1$ 有
$$
    \boxed{\qquad
        \frac{c}{p}\le\int v^2d\nu_{p,d}\le
                  \int v^2 e^{\xi|v|}d\nu_{p,d}\le\frac{C_\xi}{p}.
         \qquad}                                                     \tag{1}
$$

## 非负的 Mellin 余项

取 $-1<s<1$，$A_s=\Gamma(2a+s)=\||u|^{s/(2p)} f\|^2$。条带核的矩为
$$
           L_\theta(s)=\int e^{st}dP_\theta(t)
                 =\frac{\cos(s(\pi/2-\theta))}{\cos(s\pi/2)} .
$$
可在宽 $\pi$ 的水平条带解调和延拓，两边取 $e^{st}$，增长率 $|s|<1$，余项最大模由较大但仍小于一的指数和在整闭带为正的相应余弦给出。于是
$$
 \begin{split}
   A_s\left(\int e^{-sv}d\nu_{p,d}-1\right)
      ={}&2\|\Pi[(-iu)^{s/(2p)} f_-]\|^2\\
       &+2(L_\theta(s)-1)
                 \int_{u<0}|u|^{s/p}|f_-(u)|^2du .                 \tag{2}
 \end{split}
$$
确实在幂坐标稿 (1) 两边对 $E^{2a+s-1}dE$ 积分得
$$
          A_s\int e^{-sv}d\nu_\pm
                =2\int_{\pm u>0}|u|^{s/p}|f_-(u)|^2du .
$$
若 $\gamma=s/(2p)$，$(-iu)^\gamma f$ 为实函数乘常相位，故其负时间投影范数平方为 $A_s/2$。$(-iu)^\gamma\Pi f$ 仍在正时间 Hardy 空间，于是
$\|(1-\Pi)(-iu)^\gamma f_-\|^2=A_s/2$，即得 (2)。

补充域的细节。对 $\gamma$ 在 $(-1/2,1/2)$ 的闭内段有
$$
        \||u|^\gamma\Pi |u|^{-\gamma}-\Pi\|_{\rm op}
                                  \le C|\gamma| .
$$
在两条半轴按 $x=\log|u|$ 及二次酉补偿，差核的模由常数乘
$|e^{\gamma x}-1|(|\sinh(x/2)|^{-1}+(\cosh(x/2))^{-1})$
的卷积上盖，其一次范数 $O(|\gamma|)$。先对离零紧窗计算，再同时按普通和加权二次范数逼近。这也证明上段所有加权向量存在。正时间保持可先乘 $(-iz+\epsilon)^\gamma(1-i\epsilon z)^{-1}$ 的有界全纯上半面乘子，在边值上由上述加权界支配收敛。加入常相位 $e^{-i\pi\gamma\operatorname{sgn}u/2}$ 的共轭差仍是 $O(|\gamma|)$。

## 两端的量级

(2) 第一项至多 $C s^2 A_s/p^2$，用 $\Pi f_-=0$ 和上述共轭差。第二项至多 $C s^2 A_s/p$，因 $L_\theta(s)-1\le C s^2/p$，$s$ 留在 $(-1,1)$ 的任意紧段。故总量为一、均值为零，取 $\xi<s<1$，用 $v^2e^{\xi|v|}\le C(\cosh(sv)-1)$ 得 (1) 上盖。

$p\ge2$ 时，$L_\theta''(0)=\theta(\pi-\theta)\gtrsim 1/p$。并且 $\nu_-$ 的总量有共同正下盖。确实在 $1<t<1+1/p$ 时幂坐标稿的 $j(t)\gtrsim p$，两份卷积只读这两段已足够。从 (2) 两侧除 $s^2$ 取极限即得 (1) 下盖。$1\le p\le2$ 时取 $1/4<t<1/3$，$j(t)$ 一致离零，卷积只看这两段便有 $\nu_-$ 的二阶矩共同正下盖，和偶概率卷积不减此矩。证毕。
