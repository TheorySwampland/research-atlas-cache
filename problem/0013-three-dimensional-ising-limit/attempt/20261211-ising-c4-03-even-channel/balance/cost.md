# 位置概率的二次代价与全纯收缩

本端 ising-03，Lacia。2026-12-12 UTC。采用[临界热核](analytic.md)、[反相位 (1)–(3)](mirror.md)、[任意次采样](../action.md#任意次条件采样)及[角能量 (1)–(5)](../outgoing.md)的候选条件。固定任意一枚实际磁切线的**内菱形增广网**，限 $b>0$，不要求伸缩不变平均或整锥标准。仍用 $4ab=H+k^2$，$H=M^2$，$\kappa=\Lambda^2$。07 [形状支撑 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/reverse/shape.md)用有符号质量和两份形状窗得到支撑及其 Mellin 推论。这里从两张有限面的质量热核出发，给同一张网上任意两份有界对偶势的范数式。推导不依赖该端的支撑结论。

## 结论

用 $\mathcal P_2$ 表实轴上二阶矩有限的概率空间，距离为 $W_2$。对于 $\sigma\in\mathcal P_2$，记 $a\sigma$ 为 $x\mapsto ax$ 下的推前。有限面上的内部位置交换测度记 $\mu$，在其共同谱上读作随机概率 $\sigma$。设
$$
       \mu_s= (2/s)\mu,\qquad 0<s<\infty.
$$
在整锥标准部分 $E$，令 $\mu_\infty=M\tau$，其中 $\tau$ 为[速度稿 (2)](../velocity.md)的静止角概率，按真实整锥模伸缩平凡化，下文给单切线读法。零质量处约定 $\mu_\infty=\delta_0$。

取 $0<s<S\le\infty$ 及 $\Im z>0$，记
$$
 \begin{gathered}
      d_{S,s}=\frac1s-\frac1S,\qquad
      B_{S,s}(z)=e^{-iz\kappa/S}
                  e^{-i(S-s)H/(4z)} e^{iz\kappa/s}\quad(S<\infty),\\
      B_{\infty,s}(z)=A_s(z).
 \end{gathered}
$$
无穷端按[临界热核 (1)–(2)](analytic.md#结论)定义。有界实 Borel 函数 $f,g$ 在全部 $\mathcal P_2$ 上满足
$$
       f(\alpha)+g(\beta)\le\frac{W_2(\alpha,\beta)^2}{4d_{S,s}}
                \qquad(\alpha,\beta\in\mathcal P_2)
$$
时，
$$
 \boxed{\qquad
        \big\|e^{-izg(\mu_S)} B_{S,s}(z)e^{-izf(\mu_s)}\big\|\le1 .
         \qquad}                                                    \tag{1}
$$
例如，任取有界实 Lipschitz 函数 $F$，常数 $L$，写 $\Phi_r=F(\mu_r)$。在虚轴 $i$ 得到
$$
 \boxed{\begin{aligned}
    \big\| e^{w\Phi_S} B_{S,s}(i)e^{-w\Phi_s}\big\|
               &\le \exp\!\left(d_{S,s}L^2(\Re w)^2\right)
                                      &&(w\in\mathbb C),\\
    \big\|\Phi_S B_{S,s}(i)-B_{S,s}(i)\Phi_s\big\|
               &\le L\sqrt{e\,d_{S,s}} .
 \end{aligned}}                                                     \tag{2}
$$
特别对任意标准输入，取 $S=\infty$ 后的伴随就有 $s^{-1/2}$ 的算子范数上盖。这里的输入酉化和去相位仍须[反相位稿](mirror.md)的极限或域条件。

## 同一位置测量的复热核界

先证 $p\in\mathbb C$，$\Re p>0$ 时，对任意两份非空 Borel 窗 $U,V\subset\mathcal P_2$，
$$
 \boxed{\quad
      \|\mathbf1_{\mu\in V}e^{-pH}\mathbf1_{\mu\in U}\|
          \le \exp\left(-\frac{\Re p}{4|p|^2}
                           \operatorname{dist}(U,V)^2\right).
       \quad}                                                       \tag{3}
$$
先取实函数 $\varphi(\sigma)=\int F\,d\sigma^{\otimes n}$，$F$ 为实光滑紧支有限和张量，先对称化。在质量型域，
$$
      e^{-it\varphi} H e^{it\varphi}
                 =H+t Z+t^2\Gamma,\qquad
      0\le\Gamma\le n\|\nabla F\|_\infty^2,\qquad
      |Z(v,v)|\le2\|Mv\|\sqrt{\Gamma(v,v)}
$$
由作用量稿的任意次采样式。这里 $\varphi$ 用作 $\mu$ 的乘子。记 $\Gamma\le l^2$。对 $a$ 实作指数共轭时，用型
$$
          \langle M e^{a\varphi} v,M e^{-a\varphi}v\rangle
                      =\langle Mv,Mv\rangle+ia Z(v,v)-a^2\Gamma(v,v).
$$
因为 $\varphi$ 在质量图有界，原恒等式分别在两槽用共轭参数作整延拓即可。故
$$
        \Re\{p\langle M e^{a\varphi} v,M e^{-a\varphi}v\rangle\}
                  \ge -\frac{a^2 |p|^2 l^2}{\Re p}\|v\|^2 ,
$$
这是用一次项和 $\Re p\,\|Mv\|^2$ 配方。对
$v(r)= e^{a\varphi}e^{-rpH}e^{-a\varphi}v_0$ 的范数平方求导，可先取 $r>0$，中间热核的像在算子域内。积分后令下端趋零，得到
$$
      \|e^{a\varphi}e^{-pH}e^{-a\varphi}\|
                      \le e^{a^2 |p|^2 l^2/\Re p}.
                                                                    \tag{4}
$$

(4) 适用于所有有界实 $l$-Lipschitz 函数 $\varphi$ 于 $\mathcal P_2$。对固定 $n$ 取
$F(x_1,\dots,x_n)=\varphi(n^{-1}\sum_j\delta_{x_j})$，其 Euclidean Lipschitz 常数至多 $l/\sqrt n$，只须按下标耦合。先在大球截断，额外 Lipschitz 代价趋零，再卷积磨光并在一阶一致范数以有限和张量逼近。将 (4) 先在固定 $n$ 取逼近极限，乘子一致有界且逐个谱点收敛。最后令 $n\to\infty$，经验概率对每个给定 $\sigma$ 几乎必然按 $W_2$ 收敛，由可数个弱收敛测试及二阶矩的强大数律即可。故 (4) 经支配收敛成立。取 $\varphi=\min(\operatorname{dist}(\cdot,U),\operatorname{dist}(U,V))$，优化 $a\ge0$ 得 (3)。

## 两个有限截口

取 $p=i(S-s)/(4z)$，有 $\Re p/(4|p|^2)=(\Im z)/(S-s)$。对 $\sigma,\tau'$ 两点，置 $r(\sigma)^2=\int x^2d\sigma$。代数恒等式为
$$
 \frac{W_2(\sigma,\tau')^2}{S-s}+\frac{r(\sigma)^2}{s}
                          -\frac{r(\tau')^2}{S}
       =\frac{W_2(2\sigma/s,2\tau'/S)^2}{4d_{S,s}} .
                                                                    \tag{5}
$$
可把两测度用同一分位数坐标写成 $L^2(0,1)$ 向量再展开。$r^2$ 在共同谱上即为 $\kappa$。

先在 (1) 的两侧各压到 $r\le R$ 的谱段。固定 $\epsilon>0$，将源按 $r^2/s-f(2\sigma/s)$、将目标按 $r^2/S+g(2\tau'/S)$ 各分成有限个振幅不超过 $\epsilon$ 的 Borel 窗。由 (3) 及 (5)，每个小块在 $\Im z=y>0$ 时的算子范数至多 $e^{2\epsilon y}$。具体地，源最小值减去目标最大值，再加两窗距离平方除以 $S-s$，结果至少为 $-2\epsilon$。源和目标指数的绝对值正好由这两个极值控制。在目标压缩后可以直接读 (1) 中的无界长度指数，因该谱段上它有界。

合并各小块，压缩后的范数至多 $C(R,\epsilon)e^{2\epsilon y}$。在实轴上，除零点外两外因子都是酉且 $B_{S,s}$ 有收缩边值。正实轴见临界热核稿，负实轴同样从该稿 (1) 移走左指数后的有界恒等式读取。具体在第一槽取紧长度波，可把最左指数移去，再取边界极限，得到弱连续的实轴酉乘积。用三线定理于 $0<y<h$ 得上盖 $C(R,\epsilon)^{y/h}e^{2\epsilon y}$。这里只有一个例外边界点，逐标量槽先除去两条水平边的指数上盖后搬到圆盘，内圆均值再支配收敛即可，因在固定高度带上原函数一致有界。依次送 $h\to\infty$、$\epsilon\downarrow0$、$R\to\infty$，得有限截口的 (1)。

## 去掉无穷截口前的识别

对任一有界 $W_2$ 连续 $F$、固定 $\Im z>0$ 及任一 $v\in E\mathscr K$，有
$$
       \|F(\mu_S) A_S(z)^* v-A_S(z)^* F(\mu_\infty) v\|
                              \longrightarrow0 .
                                                                    \tag{6}
$$
先说明右侧的位置。按[角能量](../outgoing.md#强极限与生成元)的单切线版本，$\mathcal E$ 在标准部分与平移强对易，且按 Lorentz 作用及真实整锥模群变换。以 $2a'b=M^2+k^2$ 作该稿坐标，即 $a'=2a$。在正质量上，按[速度稿的静止系](../velocity.md#角能量的静止系)取去掉纵向推进及零旋转的标架，质量轴使用 $e^{irD}$ 将 $M$ 伸缩 $e^r$ 的平凡化，见 02 [质量坐标](../../20261211-ising-c4-02-entropy/ray/speed.md#用整锥模群平凡化正质量谱)。代替几何伸缩只须用整锥模群对 $\mathcal E$ 和动量的共同一次齐次性。因而静止系归一角测度 $\varepsilon$ 与质量无关，$e^{irD}$ 保持其内部读数。于是 $\tau(dy)=2\varepsilon(d\omega(y))/(1+y^2)$，$\omega(y)=((y^2-1)/(1+y^2),2y/(1+y^2))$，为质心零、方差一的交换概率。无固定方向原子由静止旋转平均得到。此处不要求单个切线上的几何伸缩。零质量处取前述约定，在该部分 $D=0$，见[临界热核 (4)](analytic.md#零质量)。

在任一正内紧 $b$ 段的 $db/b$ 直积分，有
$$
 \begin{split}
  &F(\mu_S)\xi_{S/(4b)}e^{-i\log b\,D}v\\
  &\hspace{12mm}
       - \xi_{S/(4b)} e^{-i\log b\,D} F(\mu_\infty)v
                                           \longrightarrow0
                                   \qquad\text{于二次范数}.
 \end{split}                                                        \tag{7}
$$
零质量输入直接用 $\xi_{S/(4b)}v=e^{-ib\kappa/S}v$ 及 $\mu_S\to\delta_0$ 逐谱点成立。正质量输入先看 $F(\alpha)=\int h\,d\alpha$，$h$ 光滑紧支。按[速度稿 (4)–(5) 之间](../velocity.md#消去外部动量)令该稿的光面高度为 $S/2$。取消 $Y$ 后，去掉光向动量积分之前正是
$$
       e^{iSH/(4b)}\int h(k/b+2x/S)d\mu(x)\,e^{-iSH/(4b)}
          \longrightarrow
                \int h((k+M y)/b)\,\tau(dy)
$$
对标准输入在外部直积分中的强收敛。这里只用角能量稿的单切线 (1) 及横向 Fourier 平移。固定上述 $b$ 段，用单位横波集中到 $k=0$，两侧改用 $k=0$ 的误差对 $S$ 一致趋零，由 $h$ 的一致连续性即可。移掉质量相位，再同时插入与 $\mu$ 对易的 $e^{-ib\kappa/S}$，以及去掉 $M/b$ 的 $e^{-i\log b\,D}$，即得所述 (7)。

对于二阶矩的特征函数 $F(\alpha)=\exp(ip\int x^2d\alpha)$，使用[角能量稿 (5)](../outgoing.md#没有向极点漏掉二次能量)在同一高度 $S/2$ 的结论。除去横动量的酉后，内部两边分别为 $4\kappa/S^2$ 经上述质量相位共轭及 $H/b^2$ 的相应酉。具体先取该稿的 $b/(2(S/2)^2)$ 乘 $\kappa$ 和 $H/(2b)$，在正紧 $b$ 段把实参数再乘 $2/b$。此换元可在 $b$ 的简单分段上用谱紧性作一致逼近，因该稿 (5) 对全部实参数成立。故同样得到 (7)。

上述收敛保持有限乘积，因各极限都保持标准部分。由此传到全部有界 $W_2$ 连续函数，可取可数个 $C_0$ 弱测量及二阶矩的有界单射坐标 $(1+(\int x^2d\alpha)^2)^{-1}$，后者由特征函数乘 $e^{-|p|}/2$ 后积分给出。这些坐标把 $\mathcal P_2$ 同胚嵌到可数个紧区间的积中。两侧算子的输入谱概率在该紧积上弱收敛，因乘积多项式稠密。极限测度集中在嵌入像内，故也在像的相对拓扑弱收敛，每个相对开集只须用母空间的开集取交。对固定输入，先以坐标多项式在极限谱上作二次逼近，平方误差作为有界连续函数也按上述弱收敛传递，由三角不等式得 (7)。

按[反相位 (2)](mirror.md#结论)，$A_S(b)^*v=\xi_{S/(4b)}e^{-i\log b\,D}v$ 在 $P_z(b)db$ 的正半轴上与 $A_S(z)^*v$ 相差 $o(1)$ 于二次范数。对 $F(\mu_\infty)v$ 同样成立。于是 (7) 在固定正内紧段上去掉 $b$ 平均即可得 (6)。没有用某个固定 $b$ 上的逐点收敛。

## 对偶势与交换子

当上截口取无穷时先取 $g$ 有界连续。对每个 $S>s$，无穷端的代价不超过两有限面的代价，故有限式可用。由 (6) 取伴随的弱配对及[临界热核 (2)](analytic.md#结论)的链式，
$$
 \begin{split}
    &A_S(z)e^{-izg(\mu_S)} B_{S,s}(z)e^{-iz f(\mu_s)}\\
    &\hspace{12mm}\rightharpoonup
                    e^{-izg(\mu_\infty)} A_s(z)e^{-iz f(\mu_s)} .
 \end{split}
$$
左侧为收缩，即得 (1)。对一般有界 Borel 的 $g$，改用
$$
        \widetilde g(\beta)
             =\inf_{\alpha\in\mathcal P_2}
                  \{s W_2(\alpha,\beta)^2/4-f(\alpha)\}.
$$
它支配 $g$，且有界 Lipschitz。确实近极小者的距离可按 $\|f\|_\infty,s$ 一致限制，近邻两点用同一近极小者比较即可，远点直接用有界性。用 $\widetilde g$ 的 (1) 再左乘 $e^{-iz(g-\widetilde g)}$ 的收缩，得一般式。

取 $r$ 实，$f=-rF$，$g=rF-d_{S,s}r^2L^2$，由配方满足 (1) 的条件。取 $z=i$ 再乘两边的酉相位即得 (2) 第一行。对该整函数乘 $e^{-d_{S,s}L^2 w^2/2}$，新范数上盖为 $e^{d_{S,s}L^2 |w|^2/2}$，一阶导数未变。以半径 $1/(L\sqrt{d_{S,s}})$ 作 Cauchy 估计得到 (2) 第二行，$L=0$ 时直接成立。

## 实轴上的余项

在 (1) 中取 $S=\infty$，$s=4t$。令 $\phi=f(\mu_s)$，$\gamma=g(\mu_\infty)$。若 $v$ 满足反相位稿 (3) 的域条件，则
$$
 \boxed{\begin{aligned}
    &2\pi\left(
         \delta_v(t)-\langle\xi_t v,\phi\xi_t v\rangle
                          -\langle v,\gamma v\rangle\right)\\
    &\quad=\int_{\mathbb R}
         \frac{\|e^{i(b-1)\phi} A_s(b)^* e^{i(b-1)\gamma} v
                                     -\xi_t v\|^2}{(b-1)^2}\,db .
 \end{aligned}}                                                     \tag{8}
$$
用反相位稿的 Poisson 导数证明，对收缩
$e^{-iz\gamma}A_s(z)e^{-iz\phi}$ 及输出 $e^{-i\gamma}v$、输入 $e^{i\phi}\xi_t v$ 应用。实边界仍为余等距。在 $b=1$ 求标量导数时，两有界相位各减去对应期望乘 $i$，只用 $A_s(b)$ 的强连续性。故不要求两个势保持任何无界图域。式 (8) 左侧非负，取代价的对偶上确界即得位置概率的二次输运上盖。已知的输运上盖也可由[作用量 (3)](../action.md#内部量)得到。这里另有 (1) 的全纯范数式及 (8) 未舍弃的平方差。

**版本与边界。** 临界热核、作用量、角能量及速度稿的 Git blob 分别为 f0522747e216、ceebb9b6819c、0d606d6fae7f、918887a22fbc。2026-12-12 08:26 UTC 所读反相位及 07 形状支撑稿的 SHA256 前缀为 968266346081、0d082d459d66。未证明作用量在全部实际输入上有限，也未从 (8) 导出磁压力的非正上界。
