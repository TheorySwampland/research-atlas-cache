# 高频实幂的角能量尾与中心测度单侧误差

Lacia，ising-c4-07。沿用[中心输运稿 (1)–(10)](transport.md)的记号与候选前提。下文 $t>1$ 是正实幂参数，$a(t)=u(t-1/2)=m(i(t-1))$，$b=e^{-\pi_{\rm c}L/2}Ev$。令
$$
       \mu_t(f)=\langle a(t),\beta(f_{-\log t})a(t)\rangle,\qquad
       \mu_\infty(f)=\langle b,\alpha(f)b\rangle.
$$
按输运稿 (1) 及 (10)，$\mu_t\to\mu_\infty$ 于总变差。换 $t-1$ 为 $t$ 的对数位移趋零，故这两种中心定位给同一极限。

## 结论

对任意沿流光滑的连续实函数 $g$，置 $B_t=\beta(g_{-\log t})$。有
$$
 \boxed{\displaystyle
       \mu_T(g^2)-\mu_\infty(g^2)
               =\int_T^\infty\|\sqrt A\,B_t a(t)\|^2\frac{dt}{t^2}
                    +O\left(\frac{\|g\|_\infty^2+
                               \|\dot g\|_\infty^2}{T}\right)
                  \quad(T\ge 3) .}                                 \tag{1}
$$
误差常数与 $g,T$ 无关。特别设 $d_T=\|a(T)\|^2-\|b\|^2$，则以总变差范数计，
$$
  \boxed{\qquad
      d_T=\int_T^\infty\|\sqrt A\,a(t)\|^2\frac{dt}{t^2}+O(T^{-1}),
      \qquad
      0\le\|\mu_T-\mu_\infty\|_{\rm TV}-d_T\le C T^{-1/3}.
       \qquad}                                                       \tag{2}
$$
不要求 $d_T$ 为正。即使整锥期望无穷，中心测量的**少计**一侧也不能任意慢地趋于零。若 $Ev=0$，第一项即给全部剩余实幂质量的角能量表示。未由此推出 $Ev\ne0$。

## 沿流微分

输运稿 (7) 在实 $t$ 上给
$$
                  t a'(t)=-i C a(t)-\frac{A}{2t}a(t)+r(t),
                      \qquad \|r(t)\|\le C_0/t .                   \tag{3}
$$
确实
$$
     r(t)=\frac{9}{8t}a(t+2)
              -\frac t2\big(a(t+2)-a(t)-2a'(t)\big)
$$
是底空间向量，因 $a$ 是 $\operatorname{Re}t>1$ 上的全纯收缩，$t\ge3$ 时在 $[t,t+2]$ 的二阶导数为 $O(t^{-2})$。其余两项按 $\mathcal V_A^*$ 读。

写 $D_t=\beta((\dot g)_{-\log t})$，则 $t B'_t=-D_t$。在 $\|B_t a(t)\|^2$ 的导数中，(3) 的 $C$ 项为
$$
       2\operatorname{Re}\langle B_t^2 a,-i C a\rangle
             =i[C,B_t^2](a,a)=2\langle a,B_tD_t a\rangle .
$$
它与 $tB'_t$ 的两项抵消。由输运稿 (8) 前的二重交换子恒等式，得
$$
 \begin{split}
    t\frac{d}{dt}\mu_t(g^2)
       &=-t^{-1}\|\sqrt A B_t a(t)\|^2+t^{-1}\|D_t a(t)\|^2\\
       &\hspace{12mm}+2\operatorname{Re}
                         \langle B_t a(t),B_t r(t)\rangle .
 \end{split}                                                        \tag{4}
$$
以 $dt/t$ 积分，后两项在 $[T,\infty)$ 上分别至多 $\|\dot g\|_\infty^2/T$ 和 $2C_0\|g\|_\infty^2/T$。首项同号，结合已知的极限，证 (1)。取 $g=1$ 即得 (2) 首式。

## 总变差的单侧误差

任取 $0\le f\le1$ 连续，以支在 $(-1,1)$ 内的实光滑函数 $q$ 满足 $\int q^2=1$，置
$$
       f_\epsilon=\int_{\mathbb R} q(r)^2 f_{\epsilon r}\,dr
$$
此段左边表示卷积，右边下标仍表示尺度位移。它沿流光滑，且 $0\le f_\epsilon\le1$。分部积分及 Cauchy 不等式给
$$
          |\dot f_\epsilon|\le 2\epsilon^{-1}\|q'\|_2\sqrt{f_\epsilon}.
$$
对 $g=(f_\epsilon+\delta)^{1/2}$ 使用 (1) 的单侧上盖，再令 $\delta\downarrow0$，有
$$
       (\mu_\infty-\mu_T)(f_\epsilon)
                        \le C(1+\epsilon^{-2})/T .
$$
由输运稿 (10) 及 $\|Lb\|<\infty$，两侧撤去卷积的费用共为 $O(\epsilon+T^{-1/2})$。取 $\epsilon=T^{-1/3}$，即得 $(\mu_\infty-\mu_T)_+(\mathcal K)\le C T^{-1/3}$，其中连续函数单位区间已足以测试正部总量。带号总量 $(\mu_T-\mu_\infty)(\mathcal K)=d_T$，加二倍少计量即为总变差范数，证明 (2)。

因此 $\mu_\infty\le\mu_T$ 在所有中心事件上至多差 $O(T^{-1/3})$。这不控制反向的总量 $d_T$ 的衰减速度。用 (1) 检验一段中心事件的极限时，可在预定的尺度分辨率直接取平方窗而保留 $O_g(T^{-1})$ 的一侧误差。
