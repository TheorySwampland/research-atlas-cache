# 混合响应的有号质量密度

ising-max-03，Lacia。取[紧质量窗 (1)–(5)](band.md)、[混合核 (1)–(6)](border.md)、t16w [无穷平均宽带 (1)][strip]（`a8d57caa`，Git blob `a1b8f559f679`）、[迹接触 (1)–(4)][mixed]和各自候选上游。固定同一回归平衡测度 $m$。$M$ 是内部质量，以下 $\lambda$ 只作实的对数质量变量，真长度记 $\Lambda$。

## 结果

存在唯一实函数 $\rho$，在某条 $|\Im\lambda|<\delta$ 的带内全纯，使 $\mathcal P(f)=\int c_X(\nu(1)J_\ell f(M))dm$ 有
$$
 \boxed{\quad
      \mathcal P(f)=\int_{\mathbb R} f(e^\lambda)\rho(\lambda)d\lambda,\qquad
      |\rho^{(j)}(\lambda)|\le C_j\min(e^{\epsilon\lambda},
                              e^{-(2+\epsilon)\lambda})\quad(\lambda\in\mathbb R)
 \quad}                                                            \tag{1}
$$
其中 $f\in C_c^\infty(0,\infty)$，$j\ge0$，$\epsilon>0$ 可取同一小数。令 $\Phi$ 是 $\rho(\lambda)d\lambda$ 在 $u=e^\lambda$ 的推前。$L_p=J_\ell[M^2/(M^2+p^2)]$ 如[迹槽](scalar.md)。对 $p,q>0$，
$$
 \boxed{\begin{aligned}
      \int c_X(\nu(q) L_p)dm
            &=\int\frac{q^2 u^2}{p^2+q^2u^2}\,d\Phi(u),\\
           D_1(dx)&=-\int \frac{e^{-|x|/u}}{2u}\,d\Phi(u)\,dx,\\
      \int d\Phi&=-2\int(1+d_X(1))dm,\qquad
      \int u^2\,d\Phi=\tfrac12\int c_X(\Lambda^2 L_1)dm .
 \end{aligned}}                                                     \tag{2}
$$
$D_1$ 是 t16w 迹接触稿的有号位置测度，$d_X(1)=c_X(\Lambda^2 Z_1)/2$。特别 $\Phi$ 的零阶及二阶绝对矩都有限。此处的质量密度读出**对偶应力、一个位置乘子、一个真实迹质量窗**的回归平均。它不是真空的正谱 $\rho_\ell$。所有式子均保留符号。

## 把质量分布与闭带相认

设对数轴上的分布 $\mathcal R$ 由
$$
       \langle\mathcal R,\psi\rangle
              =\mathcal P\big(u\psi(\log u)\big)
$$
定义。由紧质量窗 (1)，若 $\psi$ 支在 $[n-1,n+1]$，有
$$
         |\langle\mathcal R,\psi\rangle|
            \le C e^{-(1+\epsilon_0)|n|}\|\psi\|_{C^N}               \tag{3}
$$
某个 $\epsilon_0>0$。故为温和分布。写 $h(s)=\int h_X(1,e^s)dm$，采用混合核稿的规范。令 $k(t)=1/(2\cosh t)$，有
$$
                      h(-t)=(k*\mathcal R)(t).                     \tag{4}
$$
事实上 $h(-t)=e^t\int c_X(\nu(1)L_{e^t})dm$，由单位换算。$u k(t-\log u)=e^t u^2/(u^2+e^{2t})$。把右侧质量窗用光滑二幂分割，低端每段 $u\asymp L$ 多付 $O_t(L^2)$，高端靠 $\nu(1)$ 给 $O_t(L^{-2})$。这里用紧质量窗 (4) 后的绝对积分上盖，无须把 (3) 当成逐条上盖。

核对分割重建。取实偶紧支平台 $\chi$，在零附近为一，以 $\chi(u/B)$ 截至大端 $B$，在小端去掉 $\chi(u/b)$，$b\downarrow0$。大端将有理窗拆为 $1-e^{2t}/(u^2+e^{2t})$。其中的 $J_\ell\chi(M/B)$ 在每份正长度环强趋 $-2Z$，因为余弦原像为宽 $1/B$ 的 Schwartz 窗，在任意固定正长度以外尾积分及尾变差均趋零，用 02 正长度短窗式。其余有理项在普通范数由谱上盖直接收敛，小端亦同。为与长度环之和交换，可改为先在每个紧正长度环对全部质量段求和，绝对上盖在先取长度环绝对和后仍成立，见紧质量窗 (3)–(4) 的逐段证明。故 (4) 无零点补项。

Fourier 取 $e^{-it\xi}$，$\widehat k=\pi/(2\cosh(\pi\xi/2))$，例如令 $r=e^{2t}$ 作 Beta 积分。由混合核稿 (2) 可先在每一紧频段作除法，得到
$$
      \widehat{\mathcal R}(\xi)=
              \frac2\pi\cosh(\pi\xi/2)\,\widehat h(-\xi) .
$$
右侧全轴 Schwartz，故等式在整个温和分布空间成立。t16w 宽带稿 (1) 还给右侧在实频率的指数衰减。因此 $\mathcal R$ 有带内全纯的函数代表 $R$，且
$$
       R(t)=\frac{h(-t+i\pi/2)+h(-t-i\pi/2)}{\pi},\qquad
       \rho(t)=e^{-t}R(t).                                         \tag{5}
$$
此步骤只需先前闭带估计即可得到所有实导数的一致上盖。

由 (3) 提升至逐点。固定 $0<\epsilon<\epsilon_0$ 与 $j$，取宽 $d=e^{-a|n|}$ 的任意高消矩近似单位去测 $R^{(j)}(n)$。测试费用 $C d^{-1-N-j} e^{-(1+\epsilon_0)|n|}$，误差 $C_k d^k$ 由 $R$ 的所有导数有界，$n$ 可实。先取 $a$ 使 $a(1+N+j)<\epsilon_0-\epsilon$，再取 $ak>1+\epsilon$。得到 $|R^{(j)}(n)|\le C_j e^{-(1+\epsilon)|n|}$。代 (5) 即 (1)，唯一性来自质量开轴测试。

## 两端与实际位置

根据 (4) 的质量公式和换单位，得 (2) 第一行。令 $p=1$ 送 $q\to\infty$，由 t16w 迹接触稿 (1) 得零阶和式。再将第一行除以 $q^2$ 送 $q\to0$，左侧用该稿 (2) 的逐环上盖，右侧用 (1) 的绝对矩，给二阶和式。$D_1$ 的 Fourier 变换因而恰为
$$
              -\int (1+q^2u^2)^{-1}d\Phi(u).
$$
每个被积函数是概率密度 $e^{-|x|/u}/(2u)$ 的变换，有限有号测度唯一性给 (2) 第二行，包含原点。更一般地，对 $-\,\epsilon<\Re z<2+\epsilon$，
$$
          \int |x|^z D_1(dx)=-\Gamma(1+z)\int u^z\,d\Phi(u) .        \tag{6}
$$
取 $\epsilon<1$ 后绝对换序成立。

## 二次项的接触

紧质量窗 (5) 的 $\mathcal B$ 满足
$$
     \int c_X(\Lambda^2 J_\ell[M^2\psi(M)])dm
                    =2\psi(0)\int u^2d\Phi(u)
$$
对偶 Schwartz 窗 $\psi$ 成立。确实 $\mathcal B$ 只剩原点值。以 $\psi(M)=(1+M^2)^{-1}$ 乘逐渐放宽的光滑紧平台验系数。高质量余段对 $\mathcal B$ 有 $O(L^{-2})$ 的二幂上盖，由紧质量窗 (3) 与换单位。故可用 (2) 末项。这个接触常数目前没有确定符号。

[strip]: ../../20261211-conformal-locality/ray/strip.md
[mixed]: ../../20261211-conformal-locality/ray/mixed.md
