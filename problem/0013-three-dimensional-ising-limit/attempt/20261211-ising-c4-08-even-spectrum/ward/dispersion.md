# 三维两光线的色散恒等式

在[因果限制](causal.md)和[内部测度](measure.md)的候选前提下证明[横轴稿 (4)](../detector.md)。四维的色散与减项方法见 [OpenAI 第 4 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/04-dispersion.tex#L256-L405)。此处的输出为应力标量和自旋二两种偏振，横轴只有一维，故按 $dM$ 直接做减项。

## 全光线给出的跳跃

沿用 [causal (1)](causal.md) 的 $p,k,X,z,\lambda$，$M$ 是输出质量，$N$ 是输入质量。收缩第一和第二应力为 $T_{nn},T_{\bar n\bar n}$。设
$$
  D_N=N^2+r^2,\qquad e^{i\theta}=\frac{r-iN}{r+iN},\qquad
  c(r,N)=\ell/2+t\cos(2\theta)+w\sin(2\theta).
$$
在 $n$ 标架，输入 $T_{\bar n\bar n}$ 的真空波为 $a_i^2 c(r,N)$，$a_i=D_N/(2b)$。确实，静止空间中的 $\bar n$ 轴在 $n$ 适配标架中的坐标为 $((r^2-N^2)/D_N,-2Nr/D_N)$，由 [截锥的标架](../parabola.md#三类独立的质量波) 内积可得。与二阶张量收缩即给上式。用 $J_j^*$ 的作用记 $[\,\cdot\,]_j$，取 $j=\ell,t,w$ 或其复线性组合，注意伴随使标签共轭。令 $\mu(q)=\int e^{iqx}\mu(dx)$。

对 $q\ne0$，以 $\phi(z)$ 测试上减下的跳跃，结果为某个共同非零常数 $c_0$ 乘
$$
                 \big[\mu(q) D_N^2 c(r,N)\,\phi(-N^2)\big]_j(M).        \tag{1}
$$
检验时，$g(y)=\int e^{iqy}\widehat g(q)dq$，[测度 (1)](measure.md) 和全光线公式给纵向积分后作用 $b\mu(q)e^{iqY}$。因 $Y=i\partial_v$，输出横动量 $v$ 读输入 $r=v-q$。在法向平移 $u$ 下，输出乘 $e^{iua}$，输入乘 $e^{-iua_i}$，故 $\lambda=a-a_i$。按 $d\lambda$ 读入法向频率时系数为 $b a_i^2$，改为对 $dz$ 测试同一密度多因子 $2b$，于是
$$
               2b^2 a_i^2=D_N^2/2,\qquad
                          r^2-2b(a-\lambda)=-N^2 .
$$
共用输出密度 $d^3p/M=db\,dv\,dM/b$ 对 Lorentz 换轴不变。输入已经是内部 $L^2(dN)$ 波，$\phi(-N^2)$ 在该空间乘入，不再换成 $d(N^2)$。所有这些换元先对紧支输出包及 $q,\lambda$ 测试进行，故 (1) 不是对 $\mu$ 的质量核作逐点求值。反向通道用空间纵轴反射 $n\leftrightarrow\bar n$、$e\mapsto e$，按[测度稿末节](measure.md) 保持同一内部标号和 $\mu$。交换 $q,r$ 给同一 $c_0$，无需假设过去和未来截锥的模平移相同。

## 减项的分离

先固定 $q\ne0$。以 $z_0>0$ 为减项点，取整数 $d\ge2$。[因果限制](causal.md) 给出的上、下半平面函数减去
$$
 \frac{c_0}{2\pi i}\left[
   \mu(q)D_N^2 c(r,N)
     \left(\frac{z-z_0}{-N^2-z_0}\right)^d\frac1{-N^2-z}
                                                        \right]_j     \tag{2}
$$
后，上下半平面余项是同一个 $z$ 多项式。理由如下。

* 对 $\Im z\ne0$，括号中的波在 $N\to\infty$ 为 $O_z(N^{2-2d})$，原点有界，是 $L^2(dN)$ 全纯向量。按 $N^2\le2(1+|z|)$ 和补集分段，得到关于 $|z|+|\Im z|^{-1}$ 的有限次多项式上盖。由 Cauchy 核的分布跳跃，(2) 的跳跃即 (1)。具体对紧支 $z$ 测试，在 $N$ 紧段，Poisson 近似单位给一致收敛，乘子的 $O(\Im z)$ 误差至多多付对数。在 $N$ 尾部直接用上面的可积幂。故可先作跳跃再作用 $\mu(q)$。
* 余项的两分布边界相同，且其一维 Fourier 支撑各在相反半轴。后者由半平面幂界给出，亦可对离开零点的反向频率紧支窗移积分到高虚部，其 Fourier 测试的指数衰减胜过多项式。故共同边界的 Fourier 支撑在原点，给多项式。全纯余项由分布边界唯一性同为此多项式。次数在固定输出质量紧段上可统一选取，因[因果限制](causal.md) 的管界、转动谐波次数和 (2) 的增长次数统一。$q$ 可沿任意正、负紧片移动，趋于零时常数可变，次数不变。

固定 $b,M,q,z$，原来收缩后的因果两分支也对 $r$ 为不超过四次的多项式。先看实边界，零旋转 $\beta$ 保持 $n$，将 $\bar n$ 送到 $\bar n+\beta e+\beta^2 n/2$，将 $e$ 送到 $e+\beta n$。于是
$$
          r\mapsto r+b\beta,\qquad
          a\mapsto a+\beta(q+r)+b\beta^2/2,\qquad
          \lambda\mapsto\lambda+\beta q .
$$
$X,z$ 固定，输出适配标架随之搬运，$n$ 收缩不变，余下两个 $\bar n$ 收缩在原标架中至多给四次。分裂已选 Lorentz 协变，故按 $r=0$ 的全部张量分量展开即可。该关系由边界唯一性进入半平面。另一方面
$$
 D_N^2 c(r,N)=D_N^2\ell/2+(r^4-6N^2r^2+N^4)t-4Nr(r^2-N^2)w
$$
本身对 $r$ 至多四次，故 (2) 也逐项如此。因而余项按 $r$ 和 $z$ 联合为多项式，可在有限个 $r$ 节点作插值。$z=r^2$ 代入后仍是 $r$ 多项式，系数可依赖 $q$。反向同理，系数可依赖 $r$。在比较点反向通道的外坐标为 $a=(M^2+v^2)/(2b)$，但总推进权为零，两个 $n$ 与两个 $\bar n$ 的权相消，输出标架被推进搬运，密度 $d^3p/M$ 不变，且 (2) 独立于 $b$。所以反向通道可以用任一固定 $a$ 计算，多项式性不受影响。

## 一维正则化

记 $\chi(r,N)=D_N c(r,N)$。在比较点 $z=r^2$，(2) 变为 $-c_0/(2\pi i)$ 乘
$$
          \left[\mu(q)\chi(r,N)
                    \left(\frac{r^2-z_0}{-N^2-z_0}\right)^d\right]_j.
$$
三维可直接用
$$
 \boxed{\quad\chi_{\rm reg}(r,N)
             =\frac{8r^3}{N^2+r^2}(r t-N w).\quad}                    \tag{3}
$$
因为 $\chi-\chi_{\rm reg}=D_N\ell/2+(N^2-7r^2)t+4Nr w$。由 $\|t\|^2=\|w\|^2=D$ 和正交性，
$$
       \|\chi_{\rm reg}(r)\|^2=64D r^6\int_0^\infty\frac{dN}{N^2+r^2}
                               =32\pi D |r|^5 .
$$
在 $r=0$ 取零，连续性由此式及离零处的支配收敛给出。带 Cauchy 因子的波与 (3) 之差是 $L^2$ 值的 $r$ 多项式。确实
$(r^2-z_0)^d-(-N^2-z_0)^d$ 被 $D_N$ 整除，消去 $\chi$ 中唯一分母。差在每个 $r$ 都是 $L^2$ 波，用有限节点的插值即可证明各系数也在 $L^2$ 中。故换成 (3) 只改变上节的多项式。

## 输出的两种偏振

在 $q r\ne0$ 处，比较点对应 $\lambda=a$，两虚度为 $q^2,r^2$。两侧因果分裂取相同光滑间隙值，见 [causal](causal.md)。输出标量 $\ell$ 无需换基。记 $A_\pm=t\mp i w$，令 $e^{i\varphi}=(v-iM)/(v+iM)$。在另一标架中，第一根单位轴投影为 $(\cos\varphi,\sin\varphi)$，第二根为 $(\sin\varphi,-\cos\varphi)$。故
$$
 \begin{pmatrix}t^{(n)}\\w^{(n)}\end{pmatrix}
    =\begin{pmatrix}\cos2\varphi&\sin2\varphi\\
                 \sin2\varphi&-\cos2\varphi\end{pmatrix}
      \begin{pmatrix}t^{(\bar n)}\\w^{(\bar n)}\end{pmatrix}.
$$
取伴随行 $J_{A_+}^*=J_t^*+iJ_w^*$ 后得 $e^{2i\varphi}J_{A_-}^{(\bar n)*}$。因此，按 $J_j^*$ 读出的质量波在任意正质量紧支测试下满足
$$
 \boxed{\begin{aligned}
 [\mu(q)\chi_{\rm reg}(r)]_\ell
                    -[\mu(r)\chi_{\rm reg}(q)]_\ell
     &=P_q+P_r,\\
 (v+iM)^2[\mu(q)\chi_{\rm reg}(r)]_{A_+}
      -(v-iM)^2[\mu(r)\chi_{\rm reg}(q)]_{A_-}
     &=P'_q+P'_r .
 \end{aligned}}                                                     \tag{4}
$$
下标表示该变量上有限次多项式，其余变量作为系数。相位分母已清去，故乘子的多项式性保留。若先取输出质量试验，含 $M$ 的各次乘法均在紧支上实施。

最后处理 $q r=0$。$\mu(q)$ 强连续，因为在正算子值测度的等距膨胀中是乘 $e^{iqx}$ 后压回。由 (3) 两行左侧均连续，且至多多项式增长。取两个变量各自在非零节点上的插值投影 $\mathcal P_q,\mathcal P_r$，次数分别盖住 (4) 所有相应次数。则 $(1-\mathcal P_q)(1-\mathcal P_r)$ 作用于左侧，在离轴处为零，故由连续性处处为零。以 $\mathcal P_q+(1-\mathcal P_q)\mathcal P_r$ 还原即得全平面的分离多项式，系数也有多项式增长。没有遗漏动量轴上的附加分布。逆 Fourier 变换后这些项支于位置两轴。故 (4) 正是 [detector (4)](../detector.md)，其位置开八分体结论可直接采用。

上述输入不变时，仅证明了有界读数和两光线交换。尚未由此推出 $F_2+G_2=0$ 或 Comparator C。
