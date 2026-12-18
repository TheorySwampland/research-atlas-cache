# 只用有界剖面和二阶矩上盖的趋锥极限

[有限轨道窗的有界剖面][bounded]在逐枚实际切线上给出一个候选输入，记 $p(y)=y^2$，按所用光坐标单位归一。$b$ 是光向动量，$Q$ 是真实抛物线 $p$ 的半侧模平移生成元。在共同交换表示中

$$
  H_g=b\int g(Y+z)\,\mu(dz),\qquad
  Q=b(Y^2+h),\quad
  Q_*=b(Y^2+\kappa),\qquad
  \int z\,d\mu=0,\quad \int z^2\,d\mu=\kappa\le h .                 \tag{1}
$$

$\mu$ 为概率核。下面不假设 $Q=Q_*$。目的在于删去[逐枚二阶矩等号][orbit]在净损失、三角模群与去射线这一路的用途。仍需证明有界剖面的线性、交换性，以及真实网与增广网一致等前件。坐标 $2\,du\,dv-dy^2$ 与 $du\,dv-dy^2$ 的差别可由光向常数换元吸收，所用 $Q,Q_*$ 始终对应同一条 $p$。

## 三层前件分开

以下各条均写在固定的一枚实际切线上。

* 对有界连续剖面 $g$，$M_g=\mathcal M(W_g)=\operatorname{Ad}(e^{iH_g})M_0$，且 $H_g$ 满足 (1)。由[有界半侧包含][algebra]先取光滑有界剖面，再用上下光滑夹取、酉的强收敛及楔内菱形生成即可。正、负连续常数平移都允许。
* 真实抛物线的作用只用
  $$
  M_{g+\delta p}=\operatorname{Ad}(e^{i\delta Q})M_g,
                              \qquad \delta>0,\ g\text{ 有界}.
  $$
  这是[与抛物线强对易][algebra]一节在识别二阶矩以前的结论。光滑有界版后再用同样的有界夹取。证明所用的物理几何是由内菱形上盖的正曲率抛物线共尾。
* 真空由这些酉保持，推进给 $H_g$ 一次齐次，平直楔反射按生成元保持实 $H_g$。$M_0$ 的实际楔对偶成立。由[真实网识别 (1)][real]可把有界剖面公式用于实际开域。该页 (2)–(4) 的加速柱论证在这里不使用。

## 每张固定轨迹只需次二次增长

对实连续 $g$ 假定 $|g(y)|=o(y^2)$。仍用 (1) 定义 $H_g$，该积分几乎处处绝对有限。取 $0\le\chi_j\le1$ 支在 $[-2j,2j]$，在 $[-j,j]$ 为一。取 $\delta_j\downarrow0$ 且 $\sup_{|y|\ge j}|g(y)|/y^2\le\delta_j$，令

$$
                  g_j=\chi_j g+\delta_j p\ge g .
$$

由上一节

$$
        M_{g_j}=\operatorname{Ad}
              (e^{i\delta_j Q} e^{iH_{\chi_jg}})M_0
                       \ \subset\ M_g .
$$

两酉的乘积及伴随分别强趋于 $e^{iH_g}$ 及其伴随。对第二因子先在 (1) 中用可积上盖 $C_g(1+(Y+z)^2)$，再对有界相位用支配收敛。第一因子只用 $Q$ 的酉群在零连续。

反过来，任一紧含于 $W_g$ 的菱形最终紧含于每个 $W_{g_j}$。用 $q>0$ 表朝楔内的法向坐标，在该菱形闭包及其一圈小余量上，定义楔的约束为 $v+(x-y)^2/q> g(y)$，若用另一光单位则分母为 $2q$。当 $|y|$ 足够大时左侧有统一严格正的二次增长下盖，$g_j$ 的尾部二次系数可统一取为它的一半以下。在剩下的紧 $y$ 段上用一致收敛。因此把该菱形内的算子由上述逆酉共轭并取强极限，得

$$
 \boxed{\qquad
           M_g=\operatorname{Ad}(e^{iH_g})M_0
                       \qquad (|g(y)|=o(y^2)).
        \qquad}                                                      \tag{2}
$$

无需 $g_j$ 单调。把 (2) 用于 $-g$，由平直楔反射得相应补楔公式。对所有上述剖面，$H_g$ 的线性及相互强对易直接承自 (1)。

[净损失][net]中每个有限步表有紧支变化的两条外边。在局部静止系中转回时只添仿射尾，取上下包络、分段平台或紧支改动以后对于每个**固定**步表仍有 (2)。[局部费用][local]及[压短一边][short]所需的 $C(1+y^2)$ 是各表间的共同几何上盖，不要求一张固定表的实际尾部有非零二次项。比较任意长表时先在每张表用 (2)，估计常数仍只依赖相应归一化上盖。对转角造成的仿射尾，不能把某张有限表的线性增长常数当作所有表的一致常数。

## 条带率只需有界截断方向

[条带一阶费用 (3)][line]用到 $f_L(y)=\operatorname{dist}(y,I_L)^2$，其中 $I_L=[-L/2-w,L/2+w]$。固定 $\varepsilon>0$，改用

$$
          f_{L,\varepsilon}(y)=
             \min\{\operatorname{dist}(y,I_L)^2,(\varepsilon L)^2\}.
$$

原来的外方形包含只用 $0\le f_L(y)\le |y-x|^2$ 对所有 $x\in I_L$，现仍成立。故相同的向外凸割线给 $p_L(f_{L,\varepsilon})\le C_w L^2$，常数不依赖 $\varepsilon$。取 $0\le\theta_L\le1$ 在 $I_L$ 的 $\varepsilon L$ 邻域等于一、在 $2\varepsilon L$ 邻域外为零，则逐点

$$
         1\le\theta_L+(\varepsilon L)^{-2} f_{L,\varepsilon}.
$$

由有限侧一阶费用的单调性与可加性，

$$
        p_L(1)\le p_L(\theta_L)+C_w/\varepsilon^2 .
$$

因此原稿 (4) 及平直定标只需有界连续的方向。这里的凸性和可加性仍需[零向变分 (1)–(3)][pressure]。该稿所引 [Faulkner 定理 1 和式 (1.2)–(1.3)](https://arxiv.org/pdf/2611.11920#page=4) 对正规态要求无穷远相对熵有限，结论给出由同一渐进平移生成元的纯化能量下确界控制的相对熵积分。这里有限矩阵侧保证初值有限，向内方向的相对熵非增。[同文定理 2](https://arxiv.org/pdf/2611.11920#page=5) 的平移方向为 $U(s)^*M U(s)\subset M$，与 $U(s)=1\otimes e^{-isH_f}$ 一致。此处仅核对所引用的定理陈述和方向，未把该论文当作已有 Lean 证明。

## 去射线时两个模角可以是代数极限

按[第一段局部改动 (2)][tile]的约定，将上缝零面移到原点，$U_g=M_g'$ 表外侧。设在所选步界的静止系中有上缝 $g_j$ 和一份固定的非负紧支小改动 $f$，以及实际测试 $X_j$。记

$$
       P_j=U_{g_j},\qquad Q_j=U_{g_j+f},\qquad
                N(P_j,Q_j;X_j)\longrightarrow0 .
$$

$Q_j$ 这里指代数，与抛物线生成元 $Q$ 分开。采用[去射线第 1 节][ray]的几何输入，$a=2R$，每个固定 $g_j$ 在远端仿射，

$$
          g_j(y)\longrightarrow y^2/a,\qquad
                   |g_j(y)|\le C_a(1+y^2).
$$

故由 (1) 的概率核积分

$$
 \begin{aligned}
   e^{iH_{g_j}}&\longrightarrow e^{iQ_*/a}=:V,\\
   e^{iH_{g_j+f}}&\longrightarrow V e^{iH_f}
 \end{aligned}                                                       \tag{3}
$$

均为强星收敛。这里只得 $Q_*$，不能从 (3) 断言它就是 $Q$。令

$$
         P_*=\operatorname{Ad}(V)M_0',\qquad
         Q_*^{\rm alg}=\operatorname{Ad}(V e^{iH_f})M_0' .
$$

两者对真空循环分离，$P_*$ 内每个有界算子都能由 $P_j$ 中等范数算子强星逼近。因共轭酉保持真空，两个模酉都在每个实参数处强收敛。第三角 $P_j\vee X_j$ 仍由原来的首段圆头管收敛到 $\mathcal M(T(a,a))'$。这是几何计算，与 $P_*$ 是否等于真实截锥的交换子无关。[去射线第 1 节][ray]对于 $Q_j\vee X_j$ 的公共外菱形也只用物理缝的上盖 $g_j(y)\le y^2/a$ 和 $f$ 的高度界。

记 $D_M(t)=\Delta_M^{-it}$。应用[三个角 (1)][three]时，前两角的乘积为

$$
 \begin{aligned}
 D_{P_*}(t) D_{Q_*^{\rm alg}}(-t)
   &=V D_{M_0}(-t)e^{iH_f} D_{M_0}(t)e^{-iH_f} V^*\\
   &=V e^{i(e^{-2\pi t}-1)H_f} V^*\\
   &=e^{i(e^{-2\pi t}-1)H_f}.
 \end{aligned}                                                       \tag{4}
$$

首式用交换子模酉取反参数，次式用推进齐次性，末式只用 $Q_*$ 与 $H_f$ 强对易。故强连续酉群仍是

$$
                 D_{\mathcal M(T(a,a))}(t)
                           e^{i(e^{-2\pi t}-1)H_f}.
$$

对每一个固定平台先取上述极限，再让平台趋于正常数，按 (1) 中的概率核得到光向平移。由[去射线第 2–4 节][ray]的群律及物理小菱形循环性继续推出 $\mathcal M(T(a,b))=\mathcal M(C_a)$。这最后一步的 $C_a$ 始终是真实开域。上述推导没有将代数极限 $P_*$ 认成其交换子。

## 适用范围

从有界剖面到三角模群的这几个用处，二阶矩上盖已足够。没有证明一般正二次剖面的物理位移与截断公式相同，也没有由此得到任意有限厚度的光向末段就生成整楔。若其它支路实际调用这些更强结论，仍须独立证明。尤其不能用本稿替代全部[逐枚二阶矩等号][orbit]的用途。净损失本身仍有代数和几何输入，初始有界剖面的相加与交换也还需从物理网推出。

[bounded]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[algebra]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[real]: ../../20261213-bridge-entropy/work/kkstrip.md
[pressure]: ../../20261214-fixed-point-subtraction/work/pressure.md
[line]: ../../20261214-fixed-point-subtraction/work/linecost.md
[local]: ../../20261214-fixed-point-subtraction/work/localcost.md
[short]: ../../20261214-fixed-point-subtraction/work/shortside.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[tile]: ../../20261214-fixed-point-subtraction/work/tile.md
[ray]: ../../20261214-fixed-point-subtraction/work/raycut.md
[three]: ../../20261214-fixed-point-subtraction/work/threecorner.md
