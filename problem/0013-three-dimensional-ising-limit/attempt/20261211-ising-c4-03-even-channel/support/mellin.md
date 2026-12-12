# 正预解能量窗的 Mellin 恒等式

ising-03，Lacia。版本 1，2026-12-12 UTC。以下是纯标量计算，用于[一枚正磁源](source.md)。所有对数轴积分算子都采用移位 $f(s+u)$。指数变量 $\xi$ 的乘子按 $e^{\xi u}$ 读，核的相加卷积记作 $*$。

## 数据

设 $S(E)>0$ 非减，满足

$$
         C^{-1}h^\alpha\le \frac{S(hE)}{S(E)}
                          \le C h^\beta
             \qquad(E>0,\ h\ge1),\qquad 0<\alpha\le\beta<1 .
$$

允许跳跃。定义

$$
 \begin{gathered}
   K(E,F)=\frac{1+EF}{\pi(E+F)(1+E^2)(1+F^2)},\qquad
   p(u)=\frac1{\pi\cosh u},\\
   Z(s)=\int_0^\infty\frac{S(e^s E)}{(1+E)^2}\,dE,\qquad
   h_c(x)=e^{-2cx}S(e^x),\qquad 0<c<1/2,\\
   J_c(s)=\iint_{E,F>0} K(E,F)(EF)^c
                  \int_\mathbb R p(u)h_c(s+\log E+u)du\,dE\,dF .
 \end{gathered}
$$

取正核

$$
 \begin{aligned}
   J_0(u)&=\frac1\pi\log\coth(|u|/2),\\
   B_c(u)&=\frac2\pi\sum_{n\ge1}\frac{n^2}{n^2-c^2}
                                  \frac{e^{-n|u|+cu}}{2n},\qquad
      P_c=J_0*B_c,\\
   U_c(s)&=\int_\mathbb R P_c(u)e^{-2cu} Z(s+u)\,du .
 \end{aligned}
$$

$J_0$ 在此仅是卷积核，不作 $J_c$ 的零参数值。则

$$
 \boxed{\qquad
   J_c(s)-e^{-2cs}Z(s)
                      =\frac{d^2}{ds^2}\big(e^{-2cs}U_c(s)\big).
 \qquad}                                                            \tag{1}
$$

且 $U_c(s)>0$，对 $c$ 在闭区间 $[0,1/2]$ 的邻域实解析。包括两个端点在内，

$$
               0<\frac{U'_c(s)}{U_c(s)}<1 .                         \tag{2}
$$

## 两个 Mellin 积分

在收敛域中记

$$
 A(a)=\int_0^\infty\frac{E^a}{(1+E)^2}dE
                         =\frac{\pi a}{\sin\pi a}.
$$

对 $|\Re a|,|\Re b|<1$、$|\Re(a+b)|<1$ 有

$$
 \boxed{\quad
      \iint K(E,F)E^a F^b\,dE\,dF
               =\frac{A(a)+A(b)}{2\cos(\pi(a+b)/2)} .
 \quad}                                                             \tag{3}
$$

两轴均为正半轴。绝对收敛先在 $E\le F$ 与 $F\le E$ 上按小于一、大于一分段，或用 $E,F$ 同时取倒数把大端转到零端。固定 $E$，对 $F$ 做部分分式分解后得到

$$
 \int_0^\infty K(E,F)F^b\,dF
      =\frac{1-E^2}{(1+E^2)^2}
             \left(\frac1{2\sin(\pi b/2)}-\frac{E^b}{\sin\pi b}\right)
                     +\frac{E}{(1+E^2)^2\cos(\pi b/2)} .
$$

确实 $(1+EF)/[(E+F)(1+F^2)]$ 等于
$\frac{1-E^2}{1+E^2}\big((E+F)^{-1}-F/(1+F^2)\big)
      +\frac{2E}{1+E^2}(1+F^2)^{-1}$，先取 $-1<\Re b<0$。乘 $E^a$ 积分，首项对 $E/(1+E^2)$ 分部，末项用 Beta 积分，得

$$
  \frac{\pi}{2}\left[
    \frac{a+b}{\sin(\pi b)\cos(\pi(a+b)/2)}
     -\frac{a}{2\sin(\pi b/2)\cos(\pi a/2)}
     +\frac{a}{2\cos(\pi b/2)\sin(\pi a/2)}
                         \right] .
$$

通分即 (3)，其余参数用绝对收敛域内的全纯唯一性。

## 正核分解

令 $k(u)=e^u/(1+e^u)^2$。则 $e^{-2cs} Z(s)$ 对 $h_c$ 的移位核为 $e^{2cu}k(u)$。取 $\xi\in i\mathbb R$，它的乘子为 $A(2c+\xi)$，$J_c$ 的乘子为 (3) 取 $a=c+\xi,b=c$ 再乘 $\sec(\pi\xi/2)$，后者来自 $p$。两乘子的商减一为

$$
 \begin{aligned}
  &\frac{\tan(\pi\xi/2)}{2c+\xi}
       \big[c\cot(\pi c)-(c+\xi)\cot(\pi(c+\xi))\big]\\
       &\qquad
      =\xi^2\frac{2}{\pi}\frac{\tan(\pi\xi/2)}{\xi}
                  \sum_{n\ge1}\frac{n^2}
                          {(n^2-c^2)(n^2-(c+\xi)^2)} .
 \end{aligned}                                                       \tag{4}
$$

第一步用 $\sin(\pi(c+\xi/2))$ 在两处分别展开，第二步用余切的部分分式 $v\cot(\pi v)=1/\pi-(2/\pi)\sum_{n\ge1}v^2/(n^2-v^2)$。$\tan(\pi\xi/2)/\xi$ 是 $J_0$ 的乘子，由 $\log\coth(|u|/2)=2\sum_{j\ge0} e^{-(2j+1)|u|}/(2j+1)$ 或 02 [固定带宽稿 (6)](../../20261211-ising-c4-02-entropy/glide/fixed.md#对数谱导数的控制)的核式直接得到。$e^{-n|u|+cu}/(2n)$ 的乘子为 $1/(n^2-(c+\xi)^2)$。所以第二行即 $\xi^2$ 乘 $P_c$ 的乘子。

这是有限核上的 Fourier 恒等式。具体地，$J_c$ 的移位核在 $0<c<1/2$ 由 (3) 有限，右端的 $\xi^2$ 可以将两次导数放到 $e^{2cu}k(u)$ 上，此核及前两次导数均可积。由唯一性得核相等。对可能无界的 $h_c$ 也能使用，因为 $e^{2cu}k(u)$ 的各固定阶导数由它自身的常数倍控制，而 $e^{-2cs}U_c(s)$ 绝对收敛，见下节。故可将两次导数移回 $s$，得到 (1)。这一步没有假设 $h_c$ 是可积或温和分布。

## 端点及斜率

由假设 $Z(s)\asymp S(e^s)$。写成 $Z(s)=\int k(x-s)S(e^x)dx$，则 $-k'(u)/k(u)=\tanh(u/2)<1$。又 $Z'(s)>0$，因为 $S(e^x)$ 非减且不恒定，把一次导数移给它的正 Stieltjes 测度即可。故 $0<Z'<Z$，且 $Z$ 的各阶导数的绝对值均受 $C_j Z$ 控制。

$J_0(u)$ 在大端有 $O(e^{-|u|})$ 上盖，$B_c(u)$ 有 $O(e^{-|u|+cu})$ 上盖，两核在零端至多对数奇异。将 $P_c$ 展开为 $J_0(u)B_c(v)$ 后，$U_c$ 与各阶 $s$ 导数使用的附加权为 $e^{-2c(u+v)}Z(s+u+v)$。可按 $u,v$ 每一项的正向移位付 $e^{\beta x}$，负向移位付 $e^{\alpha x}$。因为 $0<\alpha\le\beta<1$，取 $0\le c\le1/2$ 后仍有共同指数余量。$c$ 在闭区间的小复邻域内也一样，将 $cu$ 的实部及 $|n^2-c^2|^{-1}$ 的共同上盖代入即可。由此得实解析性及可微性，(2) 随即由 $Z$ 的严格斜率界给出。
