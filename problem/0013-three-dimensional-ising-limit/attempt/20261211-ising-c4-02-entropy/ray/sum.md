# 磁乘子的任意高度和式与全输出平方可积性

ising-02，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态，取本端[磁权概率 (1)–(2)](../weight.md)之一及同一增广网。采用 03 [磁乘子 (1)–(4)](../../20261211-ising-c4-03-even-channel/support/parabola.md)、[角能量和式 (1)、(4)](../../20261211-ising-c4-03-even-channel/support/strip.md)、08 [真长度联络 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)及本端[参考磁波 (2)–(6)](../scalar.md)、[伸缩乘子 (1)](../loss/symbol.md)的候选输入。所读 Git blob 依次为 97c6d86fd92b、845df4ae110a、c47d8c16ed12、fc5bd99091ec、f3da9cc9fd3a。以下无需零长度排除或联络算子域。所有积分若未注明都用 Lebesgue 测度。

## 任意高度和式

沿用 03 的 $d,\nu=3/2-d\in(3/4,1)$、向量乘子 $m$、角质量型 $P(a)=A+2aC+a^2I$ 和增广截锥的磁点波期望 $K_*$。令
$$
 \begin{gathered}
   L(z)=z^2+\nu^2,\qquad m_s(t)=m(t+is),\qquad
   h_s(t)=\|m_s(t)\|^2,\qquad D_s(t)=1-h_s(t),\\
   p_s(x)=\frac{s}{\pi(x^2+s^2)},\qquad
   c=\lim_{t\to+\infty}tD_1(t)=2^{2d+1}K_* .
 \end{gathered}
$$
$m_0$ 取几乎处处边值。$s>0$ 时 $D_s$ 在 $|\Im z|<s$ 的延拓定义为 $1-\langle m(\bar z+is),m(z+is)\rangle$，内积第二槽线性。对任意 $b>1$，写
$$
      \Phi_b=\int_{\mathbb R}
                 \big(bD_{b-1}(t)-(b-1)D_b(t)\big)dt .
$$
被积式逐点非负。对每个实 $a$，
$$
 \boxed{\displaystyle
       \Phi_b+b\int_{\mathbb R}
           \frac{P(a)[m_{b-1}(t)]}{(t-a)^2+b^2}dt
       = 2bc+\pi L(a) (p_{b-1}*h_b)(a).}
                                                                    \tag{1}
$$
允许 $c=+\infty$，此时至少一个左项无穷。端点 $b=1$ 就是 03 的角能量和式，按该稿单独读。有限 $c$ 时还有
$$
 \begin{aligned}
   \Phi_b&=\int D_0(t)dt+
      \frac12\iint k_b(t-u)\|m_0(t)-m_0(u)\|^2dt\,du,\\
   k_b&=b p_{2b-2}-(b-1)p_{2b}\ge0,\qquad
                     \int k_b=1,\qquad
                     \lim_{b\to\infty}\frac{\Phi_b}{b}=2c .
 \end{aligned}                                                       \tag{2}
$$
特别取 $b=2, a=0$，
$$
 \boxed{\displaystyle
   \int\left[D_0(t)+\|m_0(t)-m_2(t)\|^2+
      \frac{2 A[m_1(t)]}{t^2+4}+\frac{\nu^2D_2(t)}{t^2+1}\right]dt
                 =\pi\nu^2+4c .}                                   \tag{3}
$$
这里 $D_0$ 只表示零长度分量的范数平方。式 (3) 的前两项共同读全输出，不能用 $D_1$ 的积分代替，后者在 $0<c<\infty$ 时对数发散。

## 轮廓和端点

由 Poisson 表示有逐点的变分式
$$
 D_s(t)=\min_w \int p_s(t-u)
       \big[1-\|m_0(u)\|^2+\|m_0(u)-w\|^2\big]du ,
$$
极小点为 $m_s(t)$。因此 $D_s/s$ 随 $s$ 非增，给 $\Phi_b$ 的正性。$s$ 属于任意固定正紧段时，$D_s$ 与 $D_1$ 两侧常数可比。还有 $0<r<s$ 时
$$
     \frac{D_r(t)}r-\frac{D_s(t)}s
                 \ge\frac{\|m_r(t)-m_s(t)\|^2}s.                 \tag{4}
$$
实结构给 $D_s$ 偶。注意
$$
   \Re D_b(t+iy)
      =\tfrac12\big(D_{b-y}(t)+D_{b+y}(t)+
                       \|m_{b-y}(t)-m_{b+y}(t)\|^2\big) .
$$
故 $0\le y\le1$ 时它与 $D_1(t)$ 两侧常数可比。若 $c$ 有限，则 $D_b(t+iy)\to0$，由上式、(4) 和有界性即可。

在 $0\le\Im z\le1$ 令 $w=z+i(b-1)$，
$$
      U(z)=w-a-\frac{L(w)(1-D_b(z))}{w-a}.
$$
在上边界令 $z=t+i$。03 的递推
$$
        P(t+ib)m_{b-1}(t)=L(t+ib)m_{b+1}(t)
$$
在角图的反对偶中成立。与 $m_{b-1}(t)$ 配对，分离实虚部，得
$$
 \begin{aligned}
   \Im U(t+i)&= b D_{b-1}(t)
                  +\frac{b P(a)[m_{b-1}(t)]}{(t-a)^2+b^2},\\
   \Im U(t)&=(b-1)D_b(t)
                  +\frac{(b-1)L(a)h_b(t)}{(t-a)^2+(b-1)^2}.
 \end{aligned}
$$
故将上边减下边在 $[-R,R]$ 上积分，恰为
$$
     \int_0^1\Re\big(U(R+iy)-U(-R+iy)\big)dy
      =2R\int_0^1\Re D_b(R+iy)dy+O_{a,b}(1).
                                                                    \tag{5}
$$
最后用 $L(w)/(w-a)=w+a+L(a)/(w-a)$，若 $c$ 有限，余项为 $o(1)$。$c=+\infty$ 时右侧趋正无穷，得到 (1) 的无限分支。

若 $c<\infty$，(5) 先给 $\Phi_b<\infty$，对所有 $b>1$ 成立。对任意 $0<r<s$，由有限多个单位高度差及单调性，
$$
         \int\big(D_r/r-D_s/s\big)dt<\infty .
$$
确实取整数 $n\ge s-r$，从 $r$ 起相加至 $r+n$ 即可。现选 $r=\min(1,b-1),\ s=b+1$。存在一列 $R\to\infty$ 使 $R(D_r(R)/r-D_s(R)/s)\to0$。在这列上用 $R D_1(R)\to c$、夹逼和 (4)，得到 $R\Re D_b(R+iy)\to bc$，一致于 $0\le y\le1$。左侧保留两个非负项和一个绝对可积项，故沿此列已足以证明 (1)。

## 二次差

仍取 $c<\infty$。将 $D_s$ 的积分上移 $is$，有
$$
    \int_{-R}^R D_s(t)dt
         =\int_{-R}^R \big(1-\Re\langle m_0(t),m_{2s}(t)\rangle\big)dt
             +o(1).
$$
在有限矩形上先移至 $s-\epsilon$，按有界性去掉 $\epsilon$。两端竖积分趋零，由每个 $0\le y<s$ 的 $D_s(\pm R+iy)\to0$ 和支配收敛。把此式用于 $s=b-1,b$，取定义中的组合。$k_b$ 非负由通分即得，且为概率密度，尾为 $O_b(|t|^{-4})$。用 $m_{2s}=p_{2s}*m_0$ 展开，差平方以外剩下 $(D_0+k_b*D_0)/2$，其积分等于 $\int D_0$，后者由 03 和式有限。这就给 (2) 首式。取 $b=2$，对 $2D_1-D_2$ 只移动其中 $D_1$，得
$$
         \Phi_2=\int \big[D_0(t)+\|m_0(t)-m_2(t)\|^2\big]dt .
$$
代入 (1) 即得 (3)。

最后，$A[m_{b-1}]\le p_{b-1}*A[m_0]$。先对 $A$ 的有界谱截断用 Jensen，再作单调极限。于是
$$
   \int\frac{A[m_{b-1}(t)]}{t^2+b^2}dt
       \le \frac{2b-1}b\int\frac{A[m_0(t)]}{t^2+(2b-1)^2}dt=o(1)
$$
由 03 的 $b=1$ 和式及支配收敛。把 (1) 中 $a=0$ 的式子除以 $b$ 即得 (2) 的极限。
