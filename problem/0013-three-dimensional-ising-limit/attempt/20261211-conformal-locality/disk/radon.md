# 慢纵坐标的剪切与内部重心

固定题定最近邻精确临界零场无限自由态的实际切线，允许沿列变化或作共同直积分。采用[光面两腿](cluster.md)所列正质量、剖面前提，另取 05 [长窗 (1)–(3)][null]、本端[慢纵窗 (1)–(2)](../horizon/slow.md)、07 [全光线等式 (2)][angle]、[反向旋转 (2)][spin]、02 [质量二次型 (1)–(2)][mass]及其候选输入。尤其 07 的等式须在任意共同有界能量带的两槽上成立，不只在固定算子作用真空所得波上取弱极限。

## 角窗等于慢纵窗

坐标为 $x_{\rm lab}=vn+ud+ye,\ n\cdot d=1,\ p=an+bd+ke,\ 2ab=M^2+k^2$。保持 $d$ 的零旋转为
$$
 R_\theta n=n+\theta e+\theta^2 d/2,\qquad
 R_\theta e=e+\theta d,\qquad U(R_\theta)=e^{i\theta L}.
$$
$J=MS=bL+kB-aG$，$B=-ib\partial_b,\ G=bY,\ Y=i\partial_k$。取任意 $N\to\infty$，允许与切线的选择有关。在两槽均限于固定时间能量带 $E\le D$ 时写
$$
  R_N(F)=\int T_{vv}(0,v,y) F(v/N,y)\,dv\,dy,\qquad
  H_g=b\int g(Y+x)\mu(dx).
$$
左侧的 $R_N(F)$ 是[慢纵窗](../horizon/slow.md)的型，和几何旋转以后缀的测试区别。取 $w\in C_c^\infty(\mathbb R)$，$\widehat g\in C_c^\infty(\mathbb R\setminus\{0\})$。有带间算子范数公式
$$
 \boxed{\quad
   \int w(t)\operatorname{Ad}U(R_{t/N})H_g\,dt
     = R_N\left(\int w(t)g(y-t\xi)\,dt\right)+O_{D,w,g}(N^{-1}).
      \quad}                                                        \tag{1}
$$
$\xi=v/N$。两边均不作自旋限制。

证明。固定 Schwartz 函数 $h$，其 Fourier 变换紧支、在两带法向转移的共同邻域为一。先沿 $d$ 以 $h$ 涂抹，不改左侧带间矩阵元。按全光线等式，左边是应力配
$$
  \int w(t)\,(R_{t/N} n)^{\otimes 2}\,
       h\big(u-(ty-t^2\xi/2)/N\big)\,g(y-t\xi)\,dt .
$$
该式也可先从 07 的单位空间角轴获得。每根新轴只改参数、光向尺度和横轴代表 $e$ 模该光向直线的选择。对完整光线积分，横轴加沿线分量仅改积分原点。沿 $d$ 的涂抹按物理平移作用，同时平移整份窗。全光线公式可对光滑联合的角频测试使用，由局部角片上的 Fourier 展开得到。

在 $(u,\xi,y)$ 中对 $N^{-1}$ 作一次 Taylor，余项为一致 Schwartz 半范数下的 $O(N^{-2})$。确实写法向和横向 Fourier 变量 $\lambda,q$，变换
$$
  (\lambda,q,t)\mapsto
     (\lambda,q-\lambda t/N,-qt+\lambda t^2/(2N))
$$
的 Jacobian 绝对值为 $|q|$，紧支上离零。切成有限个小片后推前对参数光滑。余项与有界带上的应力点型配对只多付 $N$。零阶项即右侧主项。一次项中 $T_{vv}$ 的测试仍在 $(\xi,y)$ 的 Schwartz 空间，故配对一致有界。这里慢纵窗 (1) 可平移到任何单位方片而常数不变，用单位方片分割后按任意高阶衰减求和。$h'$ 可用固定带上法向平移导数读取。一次项中另有 $T_{vy}$，其窗横频离零。写成一次 $y$ 导数，守恒把导数换成 $\partial_u T_{vv}+\partial_v T_{uv}$。第一项同前，第二项在窗上求导多付 $N^{-1}$，正好抵销体积。一次项乘回 $N^{-1}$ 即得 (1)。

## 有限角速率部分

取固定自由超滤，在 07 [能量紧空间][space]中用 $V_t=[U(R_{t/N})]$。取 $L/N$ 的谱上端紧，即
$$
    \mathcal R=\{[\psi_i]:\
       \lim_{C\to\infty}\lim_\omega
              \|\mathbf1_{\{|L_i|>CN_i\}}\psi_i\|=0\}.
$$
这里及下文的高端紧性均指原列谱尾，不以离散群表示的逐点连续性替代。令 $\rho_0$ 为慢纵窗 (2) 的实验室系正算子值测度，质量至多 $b$。在 $b$ 有界带上有
$$
 \boxed{\begin{aligned}
    &\mathcal R\ \text{约化 }H_g,\rho_0(F),\\
    &V_t H_g V_t^*=\rho_0\big(g(y-t\xi)\big)
                       &&\text{于 }\mathcal R,\quad g\in C_0(\mathbb R),\\
    &[\rho_0(F),\rho_0(G)]=0
                       &&\text{于 }\mathcal R .
 \end{aligned}}                                                      \tag{2}
$$
最后两测试为任意有界 Borel 函数。第一行中的 $g$ 先取 $C_0$。只对光面横坐标没有丢失质量的向量才把第二行延及常函数。

证明。$\mathcal R$ 约化物理平移，因共轭后的平移参数在有界 $t$ 上只相差 $O(N^{-1})$，可用紧频平均逼近角速率截断。原序列上以 $w(t)$ 平均的左端算子将 $\mathcal R$ 送入 $\mathcal R$。事实上把输入截到 $|L|/N\le C$ 后，先把 $U(R_{-t/N})$ 作用于输入所得函数在紧段逐片换为常向量，误差按 $C$ 乘网格长计。可取输入在能量紧带且有共同旋转连续模，具体先在能带上以紧支光滑角近似单位平均，能量仍在共同带，角导数范数一致有界。$H_g$ 在 $b$ 紧带有界且保持能量紧性。余下的单侧角积分为 $L/N$ 的衰减乘子。等价地，把整个积分在 $t$ 上平移并用 $w$ 的一次范数平移连续性。伴随同理。压到 $\mathcal R$ 后两端有共同连续模，故普通积分与超积可交换，给出 $V_t(P_{\mathcal R} H_g P_{\mathcal R})V_t^*$ 的 $w$ 平均。

由 (1)，相应的 $\rho_0$ 平均也约化 $\mathcal R$。令 $w$ 缩到点，用有限测度上的有界收敛得
$\rho_0(g(y-t\xi))=V_t(P_{\mathcal R}H_g P_{\mathcal R})V_t^*$ 于此处。由 Fourier 去掉零点邻域的代价至多为 Fourier 一次范数，推广到 $g\in C_0$。这些投影确定全部二元矩阵测度。确实 Fourier 变量 $(q,-tq)$ 覆盖 $q\ne0$，再用连续性。于是所有 $\rho_0(F)$ 均约化 $\mathcal R$。对非负 $g$，05 长窗 (1) 给 $\rho_0(g(y))\le H_g$。两者在 $\mathcal R$ 上压缩相等，正差因而消去 $\mathcal R$。故 $H_g$ 本身约化 $\mathcal R$。

同一 Fourier 唯一性给
$$
         V_s\rho_0(F)V_s^*=\rho_0(F(\xi,y-s\xi))
                                      \quad\text{于 }\mathcal R.     \tag{3}
$$
由慢纵窗 (2)，$\rho_0(F)$ 与每个 $H_g$ 对易。共轭后与全部 $V_s H_g V_s^*$ 对易，故由投影确定性得最后一行。这里只说诸读数强对易，不说 $\rho_0$ 为投影值测度。

## 去掉外变量

在内部超积中取 $M$ 与 $|J|/N$ 谱尾都紧的闭空间 $\mathcal K_0$。两量强对易，有限带连续演算给极限质量 $M_*$ 及极限有号角速率 $T=\lim J/N$，二者强对易。对原列的 $\mu_i$ 取紧支连续窗超积，再在 $\mathcal K_0$ 上读为正算子值测度 $\mu_*$。允许有总量亏损。则存在内部交换正算子值测度 $\rho(d\zeta,dx)$，满足
$$
 \boxed{\begin{aligned}
    \rho_0(F)&=b\int F(\zeta/b,Y+x)\,\rho(d\zeta,dx),\\
     \rho(f(x))&=\mu_*(f),\qquad \rho(1)\le1,\\
   e^{itT}\rho(F)e^{-itT}&=\rho(F(\zeta,x-t\zeta)),\\
         [M_*,\rho(\chi(\zeta))]&=0
                        &&\text{对任意有界 Borel 窗 }\chi .
 \end{aligned}}                                                      \tag{4}
$$
第一行在普通外波 $L^2(db\,dk/b)\otimes\mathcal K_0$ 上是作用相等，包括 $Y$ 的完整外部平移表示。带外先用 $b$ 正紧窗。尤其在 $\Lambda$ 谱尾紧的单位列上，$\rho$ 总质量严格为一，$x$ 边际的二阶矩在二次型意义不超过原列的 $\Lambda^2$ 矩下极限。

证明。普通外波的该张量空间嵌入 $\mathcal R$，其上
$$
                   V_t=e^{itT/b}.                                  \tag{5}
$$
在 $b,k$ 紧支光滑外波、$M,|J|/N$ 有界时，用 $L=i(k\partial_b+a\partial_k)+J/b$。Duhamel 公式中轨道项除以 $N$ 后为 $O(1/N)$，作用于 $e^{itJ/(Nb)}$ 乘外波仍同阶。可先按每一项截自旋，估计只读 $|J|/N$。稠密性给 (5)。反过来，对有质量上截的普通外波，原列 $L/N$ 紧即要求内部 $J/N$ 紧。为见此，先以固定光滑 $b,k$ 外波乘内部向量。若 $|J|/N>C$，角积分中的相位导数是 $J/(Nb_t)$，$b_t$ 在固定正紧段，$b_t'$ 为 $O(1/N)$，对 $t$ 分部给 $O(1/C)$。故紧角谱平均消去该尾。有限和先正交化外波，再以稠密性传递。

此张量空间约化 $H_g$。对 $g\in C_c^\infty$，作用于上述外波后，在 $Y$ 表示中按普通函数 $g(Y+x)$ 的有限积和逼近，先截外波的 $Y$ 尾即可。或在 $k$ 表示中用 Fourier 平移及离散求积，系数取原列 $\mu_i(e^{iqx})$，后者对 $q$ 不要求一致连续，故只将**外波**的平移离散化。输出属于普通外波张量内部超积，且质量紧由质量型 (1)–(2) 及有限频带给出。由 $\mathcal R$ 约化性和上段逆向判别，输出内部角速率紧。取有限 $Y$ 点的连续窗逼近可见 $\mu_i(f)$ 的超积本身约化 $\mathcal K_0$，$f\in C_0$。由 (2)、(5) 和投影确定性，普通张量空间约化全部 $\rho_0(F)$。

对有限外窗，以 $(\xi,y)\mapsto(b\xi,y-Y)$ 将 $\rho_0/b$ 去掉外变量，合法性由 (2)、(5) 给 $\rho_0$ 与 $b,Y$ 对易。结果在每个投影 $f(x-t\zeta)$ 上恰为
$$
                      e^{itT}\mu_*(f)e^{-itT}.                       \tag{6}
$$
确实实验室斜率取 $bt$，先对 $b$ 细分为紧段内小片再用强连续性，$Y$ 平移同理。故该测度为外部恒等张量一份内部 $\rho$。这也给 (4) 的剪切式。这里可用任意两个外波的压缩和 Fourier 唯一性，免去超积空间的逐点直积分选择。

最后用 (6) 取 $f(x)=g(-x/t)$，$t\to+\infty$。左侧对应 $\rho(g(\zeta-x/t))$，按有界收敛趋于 $\rho(g(\zeta))$。对实紧支光滑 $g$，质量二次型给
$$
 \big|\langle v,[M_*^2,\mu_*(g(-x/t))]v\rangle\big|
                  \le 2|t|^{-1}\|g'\|_\infty\|M_*v\|\,\|v\| .
$$
先在有界质量带配对，故只传一次对易子，不传未截断的二次能量。$T$ 与 $M_*$ 强对易，故极限与 $M_*^2$ 的预解对易。单调类给 (4) 末行。总量和二阶矩断言由 $\mu_i(x^2)=\Lambda_i^2$ 的有界截断得到。

[null]: ../../20261211-ising-c4-05/action/null.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[spin]: ../../20261211-ising-c4-07-radial-comparison/commutator/spin.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[space]: ../../20261211-ising-c4-07-radial-comparison/massless/leak.md
