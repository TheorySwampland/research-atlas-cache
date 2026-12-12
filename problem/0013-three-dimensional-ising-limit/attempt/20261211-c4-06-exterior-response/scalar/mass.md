# 高频光线的质量分辨

本端 ising-c4-06，Lacia。此页以 02 的[内部型 (1)](../../20261211-ising-c4-02-entropy/review/internal.md)为候选前提。只用有界实剖面，既可在逐条切线上用 02 的[分离横窗](../../20261211-ising-c4-02-entropy/review/local.md)，也可在不变概率下用 08 的[速度取等](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)。末节额外使用本端的[能量极限](../light/energy.md)和[等距式](../light/isometry.md)。本文中 $\mu$ 的一次矩为零。

## 结论

取内部可分 Hilbert 空间 $\mathcal K$，相对 $\mu$ 的公共交换表示写成 $\int^\oplus \mathcal K_\omega\,d\rho(\omega)$。记 $p=p_\omega$ 为各谱点的标量概率，令

$$
    w(x)=p(\{x\}),\qquad
    \tau(x)=\begin{cases}
           \sqrt{1/w(x)-1},&w(x)>0,\\
           \infty,&w(x)=0 .
         \end{cases}
$$

这两个函数都依赖 $\omega$。用 $\mathcal P$ 表二次空间，范数平方为 $\int\|F(\omega,x)\|^2p_\omega(dx)d\rho(\omega)$，纤维取 $\mathcal K_\omega$。对 $F\in\mathcal P$，定义压缩

$$
    (L_v F)(\omega)=\int e^{ivx}F(\omega,x)p_\omega(dx).
$$

则对每枚有界连续 $\phi:[0,\infty)\to\mathbb C$，$F,G\in\mathcal P$，有**不作平均**的极限

$$
  \boxed{\displaystyle
  \lim_{v\to+\infty}\langle L_v F,\phi(M/v)L_v G\rangle
     =\int_{w(x)>0} w(x)\phi(\tau(x))
                  \langle F(\omega,x),G(\omega,x)\rangle
                       \,p_\omega(dx)\,d\rho(\omega).}              \tag{1}
$$

第一槽反线性。$M$ 是内部质量，不要求与 $\mu$ 对易。式 (1) 把每个权 $w$ 的原子送到质量比 $\sqrt{1/w-1}$，两侧的振幅相乘给权 $w^2$。无原子部分在此极限中消失。若使用含能量的两光线等距式，质量比的无穷远点会拾回该部分，见 (8)。

## 乘法与闭性

记 $A=M^2$，$\mathcal E=\operatorname{Dom}M$，$G(f)=\int f(x)\mu(dx)$。实光滑有界剖面及各阶导数有界时，$G(f)$ 保持 $\mathcal E$，并在其上按型有

$$
   \Gamma(G(f),G(h))=\tfrac12 [G(f),[A,G(h)]]
                         =G(f'h')-G(f')G(h').
$$

有限个这种乘子的实多项式 $T$ 也保持 $\mathcal E$。形式对易子的两次乘法法则可用配对逐项验证，因为所有乘子彼此对易且保持型域。写 $T=\int f(\mathbf x)\,dp^m(\mathbf x)$，其中 $f$ 是有限个单变量光滑乘积的和。用 $x$ 取代第 $i$ 个变量，记

$$
    U_f(x)=\sum_{i=1}^m\int \partial_i f(\mathbf x)
                                  \prod_{j\ne i}p(dx_j).
$$

则 $\Gamma_T=\Gamma(T,T)=\operatorname{Var}_p U_f$，混合式为对应协方差。$f$ 的不同变量块可加减，混合式仍用两份相应的 $U$。有以下两条等式。

$$
 \begin{split}
    \|MT\xi\|^2
         &=\Re\langle A\xi,T^2\xi\rangle+\langle\xi,\Gamma_T\xi\rangle
                                    &&(\xi\in\operatorname{Dom}A),\\
    e^{-itT} A e^{itT}
         &=A+t Z_T+t^2\Gamma_T
                                    &&\text{在 }\mathcal E\text{ 上按型}. \tag{2}
 \end{split}
$$

其中 $Z_T=i[A,T]$。第二式可由指数级数在图范数内微分得到，因 $T$ 在 $\mathcal E$ 上由闭图定理有界，二阶项与 $T$ 对易。取正、负 $t$ 的非负性给

$$
    \|M e^{itT}\xi\|\le\|M\xi\|+|t|\|\sqrt{\Gamma_T}\,\xi\|.
$$

以下使用两种闭性。

* 若一列 $T_n$ 一致有界且逐谱点趋于零，$U_n$ 一致有界且对几乎处处 $\omega$ 在 $L^2(p)$ 收敛至 $U$，则 $\operatorname{Var}_p U=0$ 几乎处处。事实上对 $T_n-T_j$ 用 (2) 第一式，支配收敛给出 $MT_n\xi$ 是 Cauchy 列。由 $M$ 闭，其极限为零。再对 $T_n$ 用原式并取 $\operatorname{Dom}A$ 的稠密性即得。
* 若 $T_n$ 一致有界且逐谱点趋于实乘子 $T$，$U_n$ 仍有上段性质，则 (2) 第二式仍成立，$\Gamma_T=\operatorname{Var}_p U$，$Z_T$ 为 $\mathcal E$ 上连续 Hermitian 型。确实对固定 $t,\xi$，$e^{it(T_n-T_j)}\xi\to\xi$ 于底空间，且其 $M$ 范数的上极限至多为 $\|M\xi\|$。闭性、弱收敛和范数比较给图收敛。乘回图范数一致有界的 $e^{itT_j}$，故 $e^{itT_n}\xi$ 图收敛至 $e^{itT}\xi$。反号也成立。将 (2) 第二式在 $t=1,-1$ 相减提取 $Z_T$，极化后对所有 $t$ 取极限即可。$\Gamma_T$ 为一致有界的强极限。

因此可以使用 $C^\infty_c(\mathbb R^m)$ 的 $f$，在固定大盒中取周期 Fourier 级数再乘分离的紧截断，有函数及一阶导数的一致乘积逼近。也可以先取光滑函数作用于每个坐标上带同一有界光滑截断的输入。下文积分核只分步取这种极限，每步可沿对角列回到多项式情形。具体在 $\rho$ 换成等价有限测度后，分别用 $L^2(\rho)$ 和 $L^2(d\rho\,dp)$ 中的有界逼近，选充分快的子列得逐点及逐纤维收敛。

## 两个位置的差

若 $N$ 是不含零的固定实轴 Lebesgue 零集，则

$$
       p^{\otimes2}\{(x,y):x-y\in N\}=0
                                   \qquad (\rho\text{ 几乎处处}).     \tag{3}
$$

可取 $N$ 为对称、有界 Borel 零集。令 $a_n$ 为实光滑紧支奇函数，模至多一，Lebesgue 一次范数趋零，且在 $d\rho\,dp\,dp$ 中对 $x-y$ 的分布几乎处处趋于 $\operatorname{sgn}(x-y)\mathbf1_N(x-y)$。这由两种有限测度之和的正则性及子列得到，在有界段作逼近后奇化。取 $h_n(z)=\int_0^z a_n(t)dt$。在 (2) 第一条闭性中取 $f_n(x,y)=h_n(x-y)$，可先乘两枚逐步趋一的光滑紧截断。则 $T_n$ 一致趋零，而

$$
          U(x)=2\int\operatorname{sgn}(x-y)\mathbf1_N(x-y)\,p(dy).
$$

$U$ 在 $p$ 下为常数，其均值按反对称为零。乘 $x$ 积分再换辙，得到 $\int |x-y|\mathbf1_N(x-y)\,p(dx)p(dy)=0$，证 (3)。这里一次绝对矩由有限二阶矩给出。每个零集是先固定的。

对 $F,G\in\mathcal P$，$L_v$ 普通内积的非对角项是有限复测度在差变量上的 Fourier 变换，绝对连续性由 (3) 和 Cauchy 不等式得到。于是非对角项由 Riemann–Lebesgue 引理趋零。这已证 (1) 的 $\phi=1$，也表明任意 $F$ 的无原子部分在 $L_v$ 后按范数趋零。

## 分位区间的实乘子

记 $X(s)$ 为 $p$ 的广义逆分布函数，$0<s<1$。固定非空区间 $I=(a,b)\subset(0,1)$，端点也可取 $0,1$。取实光滑非减有界 $\chi$，$0\le\chi'\le1$，在 $[-K,K]$ 上等于恒等，在两端为常数。定义

$$
         T=\frac1{|I|}\int_I\chi(X(s))ds .
$$

则 (2) 第二式成立，且在 **$I$ 完全落入一个位置 $x$ 的分位平台、$|x|\le K$** 的事件上，按忽略分位端点理解，有

$$
    \boxed{\qquad T=x,\qquad\Gamma_T=1/w(x)-1 .\qquad}               \tag{4}
$$

不假定平台边界无原子，也不把 $T$ 的谱指标当作保能量域的乘子。

为证 (4)，独立取 $m$ 枚位置，排序后选 $j/m\in I$ 的各秩 $j$，个数 $k_m$，$m$ 充分大。令 $f_m$ 为所选秩上 $\chi$ 值的平均。先在 $\chi$ 值所在的有界盒上对排序平均函数作置换不变的光滑卷积，再以 (2) 后的分离多项式近似。排序平均是分片线性函数。对每枚坐标的偏导数在 $[0,1/k_m]$，总和为一。卷积宽度趋零时，在任意固定输入处，某组相等值的各偏导数趋于该组所占入选秩数除以 $k_m$ 和该组的大小。确实各不等组在充分小扰动后仍有同一次序，每组内部置换对称。乘上 $\chi'$ 即得对原变量的偏导数。若 $\chi$ 把不同输入压到同一值，则该处的 $\chi'$ 为零。

用独立均匀数打破每处相同原始位置的并列，记

$$
       S=p((-\infty,x))+u\,p(\{x\}),\qquad 0<u<1 .
$$

在 $p(dx)du$ 下 $S$ 在 $(0,1)$ 均匀且 $X(S)=x$ 几乎必然。固定第一位置及 $u$，其秩为 $1+\operatorname{Bin}(m-1,S)$。若 $b_m(S)$ 是此秩入选的概率，则

$$
 \begin{split}
      T_m&=\int f_m\,dp^m
         =\frac m{k_m}\int\chi(x)b_m(S)\,p(dx)du,\\
      U_m(x)&=\frac m{k_m}\chi'(x)\int_0^1 b_m(S)\,du .
 \end{split}
$$

由二项方差界，$b_m(S)\to\mathbf1_I(S)$ 除至多两个端点。因 $S$ 均匀，端点不影响任一上述积分，$U_m$ 在 $L^2(p)$ 中趋于
$U(x)=|I|^{-1}\chi'(x)\int_0^1\mathbf1_I(S)\,du$。同时 $T_m\to T$，所有偏导和的上盖为 $m/k_m\le2/|I|$。所以第二条闭性适用。若 $I$ 落在 $x$ 的平台内，则 $U(y)=\mathbf1_{\{x\}}(y)/w(x)$ 对 $p$ 几乎处处成立，方差即 (4)。

## 质量谱的强极限

对上节的任意实乘子 $T$，有

$$
     \boxed{\quad
       e^{-ivT}\phi(M/v)e^{ivT}
                         \longrightarrow\phi(\sqrt{\Gamma_T})
                \quad\text{强收敛} .\quad}                          \tag{5}
$$

设 $A_v=e^{-ivT}A e^{ivT}/v^2$。由 (2)，它的型域是 $\mathcal E$。对固定 $\zeta\in\mathcal K$，置 $\eta_v=(1+A_v)^{-1}\zeta$。有 $\|\eta_v\|\le\|\zeta\|$ 且 $\|M e^{ivT}\eta_v\|\le v\|\zeta\|$，再由 (2) 的图估计得 $\|M\eta_v\|\le C v\|\zeta\|$。故 $\eta_v/v$ 在 $\mathcal E$ 中弱趋零。对每个固定 $\xi\in\mathcal E$，预解的型等式给

$$
 \langle\xi,\zeta\rangle
   =\langle\xi,(1+\Gamma_T)\eta_v\rangle
       +Z_T(\xi,\eta_v/v)+v^{-2}\langle M\xi,M\eta_v\rangle .
$$

最后两项趋零，故预解弱趋 $(1+\Gamma_T)^{-1}$。把常数一换成任意正数同理。两个不同预解的乘积由预解恒等式也弱收敛，以一致算子范数误差让两个参数合并，便得预解平方的弱收敛。因此预解强收敛。由有界预解的多项式逼近即有 $C_0$ 函数的结论。对任意固定向量用等于一于 $\Gamma_T$ 的谱附近的紧支连续截断，余下的高端向量范数趋零，故可用任意有界连续 $\phi$，得 (5)。这里未要求 $Z_T$ 在底空间实现为自伴算子。

在 $I$、$K$ 的可数列表中取有理端点和正整数。每个 $w(x)>0$ 的位置都可被 (4) 的某个事件标记，以第一个合格者分成互斥的**位置**标记。每个标记在同一 $\omega$ 上至多选出一个位置，记为 $x_j$。于是相应的 $L_v G$ 项为 $e^{ivT_j}\zeta_j$，其中 $\zeta_j=w(x_j)G(\omega,x_j)$ 在该标记的有效谱点上取值，其余补零。$\zeta_j$ 是普通二次向量，使用 (5) 无需 $\zeta_j\in\mathcal E$。保留前 $n$ 项的误差由 $G$ 在未选原子上的 $\mathcal P$ 范数控制，一致趋零。再用无原子部分的范数消失，得到更强的式子

$$
 \boxed{\displaystyle
     \|\phi(M/v)L_v G-L_v(\mathbf1_{\{w>0\}}\phi(\tau)G)\|
                                      \longrightarrow0 .}          \tag{6}
$$

最后将 (6) 和 $\phi=1$ 的 (1) 合并即得一般的 (1)。同一式子还允许在左端先乘任意固定共同谱乘子，或在一侧将 $v$ 改成 $v+s$ 并在该侧测试乘上 $e^{isx}$。若同时改变函数演算的分母，只需对 $\tau$ 的紧段先作一致连续逼近，再用 (5) 的尾部处理。

## 能量权和无穷远点

采用[能量极限](../light/energy.md)的记号。其 $B_g$ 按[等距式 (1)](../light/isometry.md) 在 $\mathcal P$，且 $K_v(g)=L_v B_g$。这由同一近似的范数收敛及 $L_v$ 为压缩直接传递。令 $D_v=(1+M^2/v^2)^{1/2}$，$g,k$ 光滑紧支于 $\mathbb R^\times$。对每个紧支连续 $\psi$，由 (1) 将 $(1+t^2)\psi(t)$ 代入得

$$
   \lim_{v\to+\infty}\langle D_v K_v(g),\psi(M/v)D_v K_v(k)\rangle
     =\int_{\{w>0\}}\psi(\tau)
                      \langle B_g(\omega,x),B_k(\omega,x)\rangle
                             \,p_\omega(dx)d\rho(\omega).            \tag{7}
$$

由[等距式的平均 (3)](../light/isometry.md)和其实极化版，若测试取实且只求二次读数或交叉配对的实部，任意正半轴光滑紧支概率平均 $\operatorname{av}_{v\asymp R}$ 下有

$$
 \boxed{\displaystyle
   \lim_{R\to\infty}\operatorname{av}_{v\asymp R}
       \langle D_v K_v(g),\psi(M/v)D_v K_v(g)\rangle
      =\int \psi(\tau(x))\|B_g(\omega,x)\|^2\,p_\omega(dx)d\rho(\omega)
          \quad\big(\psi\in C([0,\infty])\big).}                     \tag{8}
$$

先对 $\psi$ 减去无穷远值，用能量范数的一致上盖和紧支逼近，再对常项用该平均。右边在 $w=0$ 上按 $\psi(\infty)$ 读取。此外由[能量极限 (1)](../light/energy.md)及 $\mathscr R(v)$ 强交换于 $M$，(7)、(8) 左侧的 $K_v(g)$ 可同步改为 $v^2G(g)Z_v$。两槽各自有同一换轴酉及负号，配对中相消。本文没有对无原子部分的能量尾主张强收敛，也没有只用固定零集的结论排除依赖 $\omega$ 的原子。
