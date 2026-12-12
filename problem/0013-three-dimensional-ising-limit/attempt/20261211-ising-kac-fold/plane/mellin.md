# 半轴上临界的带权二次型

本页是独立分析引理。问题来自 t16w 的[对数条带 (4)–(5)](../../20261211-conformal-locality/light/strip.md)。这里从实空间的核开始，不需要假设权是某个正质量测度，也不使用模算子。应用见[一张原格矩阵](matrix.md)。

取 $0<\gamma<1$，$p=(1-\gamma)/2$。设 $a:\mathbb R\to\mathbb R$ 有界且 Lipschitz。在半轴上取实 $c\in C_c^\infty(0,\infty)$，$\int c=0$。定义
$$
       Q_a(c)=\iint_0^\infty (s+t)|s-t|^{-\gamma}
                  a(\log|s-t|)\,c(s)c(t)\,ds\,dt,\qquad
       N(c)=\int_0^\infty s^{2-\gamma}|c(s)|^2 ds .
$$
则
$$
 \boxed{\quad
     \inf_{c\ne0} \frac{Q_a(c)}{N(c)}\in[-C_\gamma\|a\|_{\rm Lip},0],
     \qquad Q_a\ge0\quad\Longleftrightarrow\quad
                          a\ \text{为非负常数}.
 \quad}                                                            \tag{1}
$$
$\|a\|_{\rm Lip}$ 含上确界和 Lipschitz 半范数。这里权 $s+t$ 不能取消。结论仅对零积分测试作要求。

## 对数坐标中的两项抵消

令 $s=e^x$，$w(x)=s^{1+p}c(s)$。则 $N(c)=\|w\|_2^2$，零积分约束为 $\int e^{-px}w(x)dx=0$。在 $Q_a$ 的核中减去
$$
                 s^{2p}a(\log s)+t^{2p}a(\log t)
$$
不改测试值。换到 $x,y$ 后，新的对称实核 $L_a$ 在 $z=x-y>0$ 时为
$$
  L_a(x,y)=K(z)a(x+l(z))-e^{pz}a(x)-e^{-pz}a(y),
 \quad K(z)=e^{pz}(1+e^{-z})(1-e^{-z})^{2p-1},
 \quad l(z)=\log(1-e^{-z}).
$$
因此 $|L_a(x,y)|\le C\|a\|_{\rm Lip}\,h(x-y)$，其中 $h(z)=|z|^{-\gamma}$ 于 $|z|\le1$，其它处取 $e^{-p|z|}$。在远端用了 $K-e^{pz}=O(e^{-(1-p)z})$ 和 $l(z)=O(e^{-z})$。$L_a$ 在整线 $L^2$ 上给出有界自伴算子。满足上述零积分约束的光滑紧支 $w$ 在 $L^2$ 稠密，因为对任何固定测试，用一枚移到 $-R$ 的正窗乘 $O(e^{-pR})$ 即可调平。所以 (1) 的下确界为这个算子的谱下缘。

定义 $B a(x)=\int_\mathbb R L_a(x,y)\,dy$，以及 $k(z)=K(z)-e^{pz}-e^{-pz}$，$z>0$。直接合并 $y=x\pm z$ 给
$$
 \begin{aligned}
 B a(x)=\int_0^\infty\big\{&
     k(z)(a(x)+a(x+z))+e^{-pz}(a(x+z)-a(x-z))\\
       &+K(z)(\Delta_{l(z)}a(x)+\Delta_{l(z)}a(x+z))\big\}\,dz,
       \quad \Delta_ba(x)=a(x+b)-a(x).
 \end{aligned}                                                      \tag{2}
$$
先有 $\int_0^\infty k=0$，因为
$$
    k(z)=p^{-1}\partial_z\left[
              e^{pz}(1-e^{-z})^{2p}-e^{pz}+e^{-pz}\right]
$$
且括号在两端均为零。再对 $p$ 微分，得
$$
         \int_0^\infty\{zk(z)+2ze^{-pz}+2K(z)l(z)\}\,dz=0.
$$
这是 (2) 对常量与线性函数的两次抵消。各积分收敛，$K(z)|l(z)|$ 在远端指数下降，在零点只有可积幂乘一次对数。

将 (2) 的平移反向移到任意光滑紧支函数 $v$ 上，得到 $\langle v,Ba\rangle=\langle B^*v,a\rangle$。由上述两式，
$$
                 \|B^*v\|_1\le C_\gamma\|v''\|_1 .                  \tag{3}
$$
确实在第一、二项减去每次平移的常数和一次 Taylor 项后只付 $C z^2\|v''\|_1$。最后一项先对短移 $l(z)$ 展开，再把带 $z$ 的一次导数移回原位，付 $C(l(z)^2+z|l(z)|)\|v''\|_1$。各自乘相应权可积。这一步没有把 $K(z)$ 在无穷远分别积分。

## 临界测试与全部频率

取实 $\chi\in C_c^\infty(\mathbb R)$ 在零邻域等于一，$\chi_R(x)=\chi(x/R)$。则
$$
 \begin{aligned}
 \langle\chi_R,L_a\chi_R\rangle
   &=\int\chi_R^2 Ba
        -\tfrac12\iint(\chi_R(x)-\chi_R(y))^2 L_a(x,y)\,dx\,dy
                             =O_{\gamma,\chi}(\|a\|_{\rm Lip}/R).
 \end{aligned}                                                      \tag{4}
$$
首项用 (3)，次项用 $\|\chi_R'\|_2^2=O(1/R)$ 及 $h$ 的二次矩。故谱下缘至多零。若 $Q_a\ge0$，由稠密性 $L_a\ge0$，用型的 Cauchy 不等式知 $\langle w,L_a\chi_R\rangle\to0$ 对每个固定紧支 $w$ 成立。另一方面由可积上盖这个极限为 $\int w Ba$。所以 $Ba=0$。

用 $e^{i\xi x}$ 计算 (2) 的 Fourier 乘子。令 $b(\xi)$ 为乘在该指数上的数，则
$$
 \begin{aligned}
 b(\xi)
 &=\int_0^\infty
 \left[(1+t)|1-t|^{2p-1+i\xi}-1-t^{2p+i\xi}\right]t^{-p-1}\,dt\\
 &=i\xi\,\Gamma(2p+i\xi)
       \left(\frac{\Gamma(-p)}{\Gamma(1+p+i\xi)}
                 -\frac{\Gamma(-p-i\xi)}{\Gamma(1+p)}\right).       \tag{5}
 \end{aligned}
$$
第一行是固定 $s=1$ 后对原 $t$ 坐标积分。第二行在一处切成两段，外段换元 $t\mapsto1/t$。内段得
$$
 \mathrm B(-p,2p+i\xi)+\mathrm B(1-p,2p+i\xi)
                             +1/p-1/(p+i\xi).
$$
第一个 Beta 积分已在零处减常数，公式由
$\int_0^1 t^{u-1}((1-t)^{v-1}-1)dt=\mathrm B(u,v)-1/u$
在 $\Re u>-1,\Re v>0$ 的延拓给出。外段把前两个 Beta 的首变量各减 $i\xi$，最后两项反号。由 Gamma 递推得到 (5)。括号两项之差同乘 $\Gamma(1+p+i\xi)\Gamma(1+p)$ 后按反射公式等于
$$
             \pi/\sin(\pi(p+i\xi))-\pi/\sin(\pi p).
$$
当 $\xi\ne0$ 为实时，前一个正弦的虚部非零，故 $b(\xi)\ne0$。由 (2)，$b$ 光滑，各固定阶导数至多多项式增长，短移项在远端多取 $|l(z)|$ 即可。平移的反向公式也对 Schwartz 测试成立。因此 $Ba=0$ 使 $a$ 的温和 Fourier 分布支在零点，$a$ 有界，故为常数。

## 常数与正性

$a=1$ 时 $L_a$ 是 $k(|z|)$ 的卷积。写 $1-(1-w)^{2p}=\sum_{n\ge1} d_n w^n$，则 $d_n>0$ 且 $\sum d_n=1$。上文原函数括号为 $e^{-pz}-\sum_{n\ge1}d_n e^{-(n-p)z}$。分部积分给
$$
 \widehat L_1(\xi)=\frac{2\xi^2}{p}
       \left(\frac1{p^2+\xi^2}
                  -\sum_{n\ge1}\frac{d_n}{(n-p)^2+\xi^2}\right).
$$
因为 $1-p>p$，在所有非零频率上严格为正。这证明常数必须非负，也证明这些常数充分，得到 (1)。

## 单层正定本身不够

例如 $a(x)=1+\varepsilon\cos(\omega x)$，$\omega\ne0$ 固定，$\varepsilon>0$ 足够小。则 $r^{-\gamma}a(\log r)$ 仍是某个正测度的 Laplace 变换，只要取密度
$$
   \frac{m^{\gamma-1}}{\Gamma(\gamma)}
          +\varepsilon\Re\frac{m^{\gamma-1-i\omega}}{\Gamma(\gamma-i\omega)} .
$$
这给平移正定和反射正定，而 (1) 的半轴型必有负方向。故只从一份混合谱得不到所需符号。该例没有主张来自临界最近邻原格。
