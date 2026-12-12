# 普通配对与源配对的相反符号

Lacia，ising-max-02。采用[比较核 (1)–(5)](kernel.md)（Git blob 23cecdcc18e6）和其中的题定模型及全部候选前提。字母 $a(t),K(t,s;r),h(t,r)$ 沿用该稿，$r$ 为真实长度，$t>0$ 为质量参数平方根，$z=t^2$。令 $N=N_3$，$n=N_1$，没有下标时各质量积分均在 $z=t^2$ 处读取。定义
$$
        B(t)=U'(t)+h(t,\Lambda)U(t),\qquad
        d(t)=-\frac{t\langle U(t),B(t)\rangle}{N_2},\qquad
        j(t)=\frac{t\langle U(t),B(t)\rangle_{L_t}}{n}.
$$
均为实配对。$j$ 在此只表示源配对，与其它稿的压力核分开。

## 逐条符号

有
$$
 \boxed{\begin{aligned}
    d(t)&=\frac{2t^2N}{N_2}
        -\frac t{N_2}\int h(t,r)p_{t^2}(r)\,dr
        =\frac{t}{N_2}\int_t^\infty \frac{a(s)}{a(t)}\|B(s)\|^2\,ds
               \ge0,\\
    j(t)&=t h(t,0)-2t^2 N_2/n
       =\frac{d}{d\log t}\log\frac{n(t^2)}{A_0(t)} .
 \end{aligned}}                                                     \tag{1}
$$
其中 $p_{t^2}$ 是 $U(t)$ 的真实长度密度，$A_0(t)=\int_t^\infty a^{-1}$。第一式在任何非固定实际切线上、每个 $t>0$ 都严格为正。固定时 $B$ 恒等于零。

确实 $c=\delta-e$ 使 $\langle U,G\rangle=0$ 逐点成立，见[正交化 (1)](normal.md#正交化)中 $W^\circ\perp\xi$。由比较稿衰减解的 Riccati 方程，
$$
        \partial_t h=h^2-(a'/a)h-r^2,\qquad
        B'=(h-a'/a)B-G .
$$
先截真长度谱再撤去，磁波长端和比较稿 (3) 保证普通配对及其微分合法，故
$$
             \frac d{dt}\big(a(t)\langle U,B\rangle\big)
                      =a(t)\|B\|^2.
$$
由[比较稿 (1)](kernel.md#估计)，$\|B(t)\|\le C\sqrt N$，另有 $\|U\|=\sqrt{N_2}\asymp t\sqrt N$。$a(s)/a(t)\le(s/t)^3$，故 $a(s)\langle U(s),B(s)\rangle\to0$ 于无穷端，用 $s^6N(s^2)\lesssim s^{2\delta_+}$。得 (1) 第一式，若有等号即有普通共线，应用[判据 (1)](ordinary.md#判据)。反之固定时 $E^\circ=0$。第二式由 $L_t U=\Phi$，$\Phi(hU)=h(t,0)\Phi(U)$ 及 $h(t,0)=-A_0'(t)/A_0(t)$。源项取值也可按图闭包中的初值坐标直接得到。

## 同一回归测度

若完整 C 失败，用[原格回归 (1)](../front/balance.md)的伸缩不变 Radon 测度 $m$，总质量允许无穷。则
$$
 \boxed{\begin{aligned}
      0<\int d_X(1)\,dm&<\infty,\\
      0<\int j_X(1)\,dm&=2\int E_X(1)\,dm<\infty,\qquad
                j_X(1)\in L^1(m).
 \end{aligned}}                                                     \tag{2}
$$
因此普通配对除以 $N_2$ 后积分严格负，源配对除以 $n$ 后积分严格正。后者是平均结论，未断言每条切线上逐点为正。所有 $t$ 的归一化量 $d(t),j(t),t^2\|B(t)\|^2/N_2$ 均按 $X\mapsto\sigma_{-\log t}X$ 搬运，这由比较稿的方程直接换尺度，比较方程系数 $a$ 的常数倍在 $h$ 中消失。

写 $b(t)=t^2\|B(t)\|^2/N_2(t^2)$。由比较稿 (1)、(5) 及不变性，$\int b_X(1)dm<\infty$。第一项的积分由 (1) 及 Tonelli 给出，换 $s=t e^x$ 后 $b(s)$ 前的权至多 $C e^{-(2-2\delta_+)x}$。这是用 (2) 的 $a$ 比值上盖和 $N_2(s^2)/N_2(t^2)\le C(s/t)^{-4+2\delta_+}$。严格性来自逐条结论。

为处理 $j$ 先写
$$
     \delta_i=i(1-zN_{i+1}/N_i),\qquad
            \partial=\partial_{\log z},\qquad
     \lambda(t)=t h(t,0)=t/(a(t)A_0(t)).
$$
特别 $\delta=\delta_3$。$\lambda$ 共同上下离开零及无穷。$\partial\delta_i$ 在 $z=1$ 对 $m$ 可积，$i=1,2,3$。对 $i=3$ 即[磁谱导数 (2)](../front/balance.md#磁谱对数导数的可积性)，对 $i=1,2$ 用同一证明，其中 $g_j$ 的次数只减小，零端用 $g_j(t)=O(t^{2j-1})$ 及 $2\delta_+<1/2$。因此
$$
      \delta_{i+1}-\delta_i=\partial\log(i-\delta_i)\in L^1(m)
$$
且积分为零，$i=1,2$，用了共同滑动幂给 $i-\delta_i$ 一致正下盖，以及[有界原函数的回归平衡](../balance/return.md#正性和较弱的端点条件)对这两项的使用，详见下段。

按 $a$ 的定义，
$$
        \frac1{\lambda(t)}
            =\int_0^\infty
               \exp\!\left(-2x+2\int_0^x c(t^2 e^{2u})\,du\right)dx .
$$
要证明 $\lambda(1)-2(1-\delta_1(1))$ 绝对可积，不能在积分式中将 $\delta_1(1)$ 直接当常数指数，因为它虽小于一，仍要控制整条路径。取 $d_0=\delta_1(1)$，它满足 $1-d_0=N_2(1)/N_1(1)\ge c_*>0$。将上式与常数 $d_0$ 的积分相减，用两端指数函数最大值乘指数差。由[比较稿 (2)](kernel.md#正的比较方程)两端指数函数皆至多 $C e^{-\eta x}$，某共同 $\eta>0$。且
$$
  \int |c_X(e^{2u})-d_{0,X}|\,dm
       \le \|e(1)\|_{L^1(m)}+\|\delta_3(1)-\delta_1(1)\|_{L^1(m)}
                                     +2u\|\partial\delta_1(1)\|_{L^1(m)} .
$$
故逆数差及差本身皆可积，即 $j(1)\in L^1(m)$。最后
$$
       j(t)=2e(t^2)+2(\delta_1-\delta_3)(t^2)
                                  +\frac d{d\log t}\log\lambda(t).
                                                                    \tag{3}
$$
由 $d\log\lambda/d\log t=-2+2c(t^2)+\lambda(t)$ 直接得。末项现已绝对可积。

补充上述回归平衡所用端点。有限测度时有界原函数的导数积分为零。无穷测度时，选取的回归稿 (6)–(7) 适用于在实际切线紧集上连续的原函数，其伸缩导数连续且在该测度可积。此处 $\log(i-\delta_i)$ 的连续性由磁谱矩，$\log\lambda$ 的连续性由上面指数积分的共同尾界及有限尺度连续性。各导数由显式式子连续。故在 (3) 及差式中可使用同一端点分布，得到 (2)，用了 $\int e=\int E$。此处仅控制了两种不同配对，尚无使它们必须同号的条件。
