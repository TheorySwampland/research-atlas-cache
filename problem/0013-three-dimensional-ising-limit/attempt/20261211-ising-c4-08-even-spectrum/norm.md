# 全部输出自旋给一个未压缩的范数恒等式

本端 ising-c4-08。这里用 ising-c4-07 的[全部角度](../20261211-ising-c4-07-radial-comparison/global/angle.md)和[角向余项 (1)、(6)](../20261211-ising-c4-07-radial-comparison/global/residue.md)，ising-c4-02 的[接触项 (1)–(7)](../20261211-ising-c4-02-entropy/contact.md)和[和式 (4)](../20261211-ising-c4-02-entropy/sum.md)，以及本端[实时间光线](ward/INDEX.md)。均作候选输入。

## 前提

约定
$$
 \begin{gathered}
  \nu(q)=I-\int e^{iqx}\mu(dx),\qquad \Lambda=\sqrt\kappa,\qquad Z=J_t1,\\
  v_r=J_t\frac{r^2}{M^2+r^2}-J_w\frac{Mr}{M^2+r^2},\qquad
               Z_r=Z-v_r,\qquad S(q,r)=r^2\nu(q)Z_r,\\
        Y=\kappa Z_1,\quad N=\nu(1)Z,\quad
        V=J_t\frac{1}{(1+M^2)^2}-J_w\frac{M}{(1+M^2)^2}.
 \end{gathered}
$$
$M$ 在 $J$ 内是输入质量，其余处为物理质量。$Z$ 只在远离零长度的带上定义，具体用接触稿的长度截断。$Y,N,V$ 均为真正向量。设翻号偶的内部空间无质量零分量，$\mu(\{0\})=0$。另设对每个正质量紧带和其中稠密的输出测试 $\varphi$，有
$$
       \|\mathbf1_{0<\Lambda\le\delta}\varphi\|
                                  \le C_\varphi \sqrt\delta
                                 \qquad(0<\delta<1).                 \tag{1}
$$
这里要求每枚自旋行上有此稠密族，或者更强地对全质量带有一致上界。只在原来的三个应力标签上有此界不够。三个条件都未当作已证的实际切线结论。

**命题。** 上述前提给
$$
         \boxed{\qquad \tfrac14\|Y\|^2=\|N-V\|^2 .\qquad}            \tag{2}
$$
事实上在 $M$ 任一 Borel 谱带上都成立，亦可在两边加同一非负质量权。这里右端和左端取整个空间的范数。

## 去掉其他自旋上的余项

固定自旋 $j\ge2$ 的任一不含真实无迹应力方向的输出行，写
$$
           z=iM,\quad R(x)=\frac{x-z}{x+z},\qquad e_j=(-1)^j.
$$
把所引角向余项 (1) 除以 $r^2$，再对两枚固定 $r,s\ne0$ 取差。对 $q\in[L,2L]$ 平均，令 $L\to\infty$。在固定的正质量紧带 $I$ 上，第一项左边给
$$
  [\nu(q)(Z_r-Z_s)]_+\ \longrightarrow\
                           -[v_r-v_s]_+=0
$$
的平均极限。确实 $\mu(\{0\})=0$ 给 $\nu$ 的上述平均强趋恒等。第二项中的 $R(q+r)^j$ 可换为一，因为差为 $O_{I,r,j}(q^{-1})$，所乘的向量范数为 $O_r(\sqrt q)$。所余正是 02 [接触项 (6)](../20261211-ising-c4-02-entropy/contact.md#大动量剩下的极限)中的
$$
         q^2\left[\left(\frac{\nu(r)}{r^2}
                    -\frac{\nu(s)}{s^2}\right)Z_q\right]_-.
$$
其在 (1) 的稠密测试上趋零。同该稿的证明，伸缩把向量改为
$\sqrt q\,U_{1/q} B_q Z_1$，其中
$B_q=q^2(\nu(r/q)/r^2-\nu(s/q)/s^2)$。
$|B_q|\le\kappa$，$B_q Z_1$ 在任意长度紧带趋零。在 $\ell<\Lambda\le2\ell$ 上的范数由所引[接触项 (3)](../20261211-ising-c4-02-entropy/contact.md)上盖为 $C\ell^{3/2}e^{-c\ell}$。另一端由 (1) 给 $O_\varphi(\sqrt{\ell/q})$，当 $\ell\ge q/2$ 用平凡界。二幂求和即可。

右边有理项除 $r^2$ 后的极限为 $a_j L_j(r)$。确实 $R(q)^j-R(q+r)^j=-2jzr/q^2+O(q^{-3})$，所以此处一次项应按
$$
       \boxed{\quad
       L_j(r)=1+\frac{e_j(-2jzr-z^2)-(r^2-z^2)R(r)^{-j}}{r^2} .
       \quad}                                                       \tag{3}
$$
故 $a_j(L_j(r)-L_j(s))=0$。在 $r=z$ 有 $j-1$ 阶极点，不可能为常数。先取有理参数的共同等式，再由有理函数唯一性得 $a_j=0$。$j=0,1$ 已无余项。

因此所有上述输出行满足
$$
           [S(q,r)]_+=R(q+r)^j [S(r,q)]_- .
$$
除 $q^2$ 后取 $q\to0$，得 $[Y/2]_+=R(1)^j[N]_-$。对调 $q,r$ 再取极限给另一行。对自旋零还包括反射取负的重数。故在无迹应力以外的全部正质量方向上，两份向量逐质量范数相等。若只验证了前三个应力标签的交换式，就没有这一结论。

在真实无迹应力方向上，(1) 及零位置无原子给 02 的接触项 $C(r)=-D r/(r+iM)$，即 07 的第二系数为零。由 [02 和式 (4)](../20261211-ising-c4-02-entropy/sum.md#能量的分解)有
$$
        [N-V]_-=\tfrac12 R(1)^{-2}[Y]_+ .
$$
共轭给出另一行。两行可以同除 $\sqrt{2D}$ 成为归一输出。合并各自旋并使用无零质量分量即证 (2)。

## 一个有概率意义的上界

记 $B=\Re\langle Z,N\rangle$，按接触稿的近似极限理解。由[径向表示](radial.md)，$Z=\sqrt{\pi/2}\,d/\lambda$。在 $\lambda=\Lambda$ 的共同谱上，记位置与 $\lambda$ 之比的标量概率为 $\rho_\omega$，$d$ 的谱测度为 $\sigma$。取 $X,X'$ 在每个 $\omega$ 上独立同分布，条件均值零、方差一。则
$$
 \begin{aligned}
 B &= \frac{\pi^2}{4}\int E_\omega|X|\,d\sigma,\\
 \|N\|^2 &=\frac{\pi^2}{4}\int
                      (2 E_\omega|X|-E_\omega|X-X'|)\,d\sigma .
 \end{aligned}                                                      \tag{4}
$$
展开 $|1-\widehat\rho_\omega|^2$，利用
$\int_0^\infty(1-\cos(\lambda x))d\lambda/\lambda^2=\pi|x|/2$
即可。绝对可积性由一次矩控制，积分恒等式可分部积分后对正弦积分加指数阻尼得到。即使未用全自旋公式，(4) 也成立。由 Jensen，
$$
             0\le\|N\|^2\le B .
$$
右侧取等号要求 $\sigma$ 几乎处处每份 $\rho_\omega$ 只支在两个点上。事实上在独立的 $X$ 处固定 $X=x$，若其两边都有严格正概率，则 $E|x-X'|>|x|$。三个或更多支撑点可在中间点附近取正质量区间而得到严格不等式。反之非退化的两点概率显然取等号。

(2) 与 (4) 合用会同时约束单次测度配对和同一标量概率上的两次读数。[三点实现检验](norm-test.md)给出它超出压缩交换式的一个例子。

## 不用短长度估计的版本

本页完成后获悉 [07 的全向量式 (1)](../20261211-ising-c4-07-radial-comparison/global/vector.md) 已通过额外的守恒软界和总动量固定时的纵向磨光，给出全部输出余项为零。若采用该稿及[去零质量](../20261211-ising-c4-07-radial-comparison/massless/README.md)，则可直接用其 (1) 的第一变量趋零极限取得本页 (2)，无需小长度估计 (1) 或预设零位置原子消失。具体为 [07 内积 (4)](../20261211-ising-c4-07-radial-comparison/wave/gram.md) 的 $p=1$。上文证明保留，以供只有逐自旋色散及小长度界时检验抽象例。
