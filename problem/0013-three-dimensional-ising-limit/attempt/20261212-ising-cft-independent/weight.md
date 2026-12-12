# 把端点导数换成角动量权

沿用[交叉端点矩 (1)–(6)](derivative.md)。令 $v>S,\ \ell\in2\mathbb Z$，置
$$
 \begin{aligned}
       &\alpha(v,t)=\operatorname{arcosh}(1+2t/(v-S)),\qquad
         b=b(v,\ell)=\frac{|\ell|}{\sqrt{S v}},\qquad r=\frac b v ,\\
       &W_\ell(v)=I_\ell(v)\cosh(\ell\alpha(v,S)),\qquad
        \int f\,d\omega=\int_S^\infty
                      \sum_\ell W_\ell(v) f(v,\ell)\frac{dv}{v}.
 \end{aligned}
$$
$\omega$ 为正测度，任意有界 $v$ 段总质量有限。$b$ 是转移指数在第一交叉阈值的导数，不取高能近似。对每个正偶数 $n$，
$$
 \boxed{\qquad
      \lim_{x\downarrow0} x\int b r^n e^{-b x}\,d\omega
                        =K_n=\frac{n!\,4^n L_n^2}{32\sqrt S} .
                    \qquad}
 \tag{1}
$$
另有统一 $c>0,\ x_0>0$，
$$
               \sup_{0<x<x_0} x\int b r^2 e^{c r-b x}\,d\omega<\infty .
 \tag{2}
$$
$W_\ell$ 是在未到达整份实部的角椭圆时仍能使用的吸收权。没有将收缩不等式当成所有能量处的等式。

## 固定阶等价

$\partial_t\alpha(v,t)=1/\sqrt{t(v-S+t)}$。故 $0<x<S/4$ 时，
$$
   b x\le|\ell|\big(\alpha(v,S)-\alpha(v,S-x)\big)
                         \le b x(1+C x),
       \qquad
   |\ell|\,|\partial_t^j\alpha(v,S-x)|\le C_j b \quad(j\ge1).
 \tag{3}
$$
常数对 $v$ 一致。还有 $|\ell|\alpha(v,S-x)\ge c_0 b$，可在 $t$ 的一段固定正区间积分导数。令 $P_\ell(t)=\cosh(\ell\alpha(v,t))$，保留 $v$ 为参数。对固定 $k\ge1$、大 $b$，
$$
    \partial_t^k P_\ell(S-x)
      = b^k P_\ell(S)e^{-|\ell|(\alpha(v,S)-\alpha(v,S-x))}
                          (1+O_k(x+1/b)).
 \tag{4}
$$
这是普通链式求导，只有全部导数分开作用到一次导数时才给最高幂，另一方向的指数相对小 $O(e^{-c b})$。有界 $b$ 则用 $C_{k,b_0}P_\ell(S)$ 作上盖。式 (3)–(4) 未将 $b x^2$ 的指数误差当成统一小量。

在[导数 (1)](derivative.md)取 $k=n+1$。先忽略 $b\le b_0$，该段乘 $x$ 后消失，由 $\int v^{-n}d\omega<\infty$。其余由 (3)–(4) 用指数 $e^{-b x}$ 与 $e^{-(1+\epsilon)b x}$ 夹住，乘法余差可先取 $b_0$ 大、后取 $x$ 小而小于 $\epsilon$。代 $x/(1+\epsilon)$ 给反向上盖，再令 $\epsilon\downarrow0$ 即得 (1)。特别地，主项不能由任何有限个角谐波给出。

## 控制随阶数增长的常数

$P_\ell(t)=T_{|\ell|}(1+2t/(v-S))$ 的 $t$ 幂系数非负。取 $t=S-x$，将每项在该点的贡献除以 $P_\ell(t)$ 得落在非负整数 $N$ 上的概率。则
$$
       E N=t|\ell|\alpha_t(v,t)\tanh(|\ell|\alpha(v,t)),\qquad
       \frac{t^k\partial_t^k P_\ell(t)}{P_\ell(t)}
                               =E\big(N(N-1)\cdots(N-k+1)\big).
$$
右端至少 $E[(N-k)_+^k]\ge(E N-k)_+^k$。故 $b\ge B k$ 时，$B$ 足够大，有统一
$$
           \partial_t^k P_\ell(S-x)
               \ge(c_1 b)^k P_\ell(S)e^{-2b x}/2 .
$$
这里缩小 $x_0$ 使用 (3)。在[导数 (2)](derivative.md)第二行取 $k=n+1$，乘 $k!$ 并把 $x$ 换成 $x/2$，可得
$$
             x\int b r^n e^{-b x}\,d\omega\le B_1^{n+1}(n+1)!
 \tag{5}
$$
在 $b\ge B(n+1)$ 的部分成立。在余下部分用 $b^{n+1}\le (B(n+1))^{n+1}$ 及 $\int v^{-n}d\omega\le S^{2-n}\int v^{-2}d\omega$。增大 $B_1$ 得全体 (5)。最后将 $e^{cr}$ 用 $2\cosh(cr)$ 上盖，展开偶次代 $n=2,4,\ldots$，取 $c$ 充分小得 (2)。
