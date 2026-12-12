# 两个独立参数的二次相位平均

同题核对。07 的[长度振荡 (1)–(8)](../20261211-ising-c4-07-radial-comparison/metric/front.md)同期已在不变概率上独立采用双参数平均得到应力标签的解析核极限。复用该稿处理有限应力列各参考相位。本页保留全重数的酉 $T_x$、不预设因果支撑的余弦乘子，以及总量无穷的情形。

ising-03，Lacia。2026-12-12 UTC。采用[送远光面 (3)–(4)](outgoing.md)中的模群收敛、[两次包含稿 (3) 前](cone.md#不对无界生成元作差)的外部 Gaussian 恒等式。以下**不使用**第二次半侧包含或整锥等号。还用 02 [任意总量的截锥 (2)–(3)](../20261211-ising-c4-02-entropy/balance/cone.md)、[正质量平凡化](../20261211-ising-c4-02-entropy/balance/angular.md)及 07 [标准部分](../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)。固定题定实际切线族上的伸缩不变测度，容许总量无穷。下文都在 $b>0$、正质量部分计算。对偶扇区可用 02 [零壳排除](../20261211-ising-c4-02-entropy/balance/massless.md)，以免涉及和零质量之间的混合。沿用全部候选前提。

## 一份作用在全部重数上的极限

取内部表示 $\mathscr K=L^2(dM;\mathcal W)$，$H=\mathsf M^2$，$\mathcal U_a f(M)=\sqrt a f(aM)$，$\kappa=\Lambda^2$。定义酉算子
$$
    T_x=e^{i\pi/4} e^{-ix\kappa}\mathcal U_{2x}^{-1} e^{-ixH},
                    \qquad x>0 .
$$
$E$ 是整锥标准部分的投影，$V(t)$ 是倍率 $e^t$ 的几何伸缩，$K_0(t)$ 是该标准部分上的未来锥模群。写
$$
                W(t)=K_0(t)V(-t)=e^{itL}
                     \quad\text{在 }E\mathcal H\text{ 上}.
$$
由 02 [剩余生成元](../20261211-ising-c4-02-entropy/loss/residual.md#剩余生成元)的论证，$E$ 与 $W(t)E$ 约化全部平移、Lorentz 群和几何伸缩。只要在标准部分使用 Borchers 关系，便无需假定任何点波的模期望有限。由外部 Weyl 表示与正质量平凡化，二者分别是外部变量及质量轴上恒定的重数算子，仍记 $E,W(t)E$。特别 $L$ 与静止自旋强对易。

对每个 $c>0$，
$$
  \boxed{\quad
     \|(T_{cx}-T_x W(\log c))v\|\longrightarrow0
                        \quad(v\in E\mathscr K,\ x\to\infty).
    \quad}                                                        \tag{1}
$$
对整个内部空间的 $v,w$ 有
$$
 \boxed{\quad
   \langle T_{Np}v,T_{Nq}w\rangle\longrightarrow
       \langle v,W(\log(q/p))Ew\rangle
   \quad\text{弱星于 } L^\infty((0,\infty)^2),\quad N\to\infty .
      \quad}                                                       \tag{2}
$$
所以若 $v\in(1-E)\mathscr K$，对任意 $h\in L^1(0,\infty)$ 有
$\|\int h(p)T_{Np}v\,dp\|\to0$。不要求 $T_{Np}$ 在 $v$ 上有逐参数弱极限。

## 由模群得到强收敛和平均收敛

令 $K_s(t)=K_{s,0}(t)$ 指 $V_+\cap\{u<s\}$ 的模群，$c=e^t$。按所引外部 Gaussian 恒等式，$K_s(t)V(-t)$ 在 $b,k$ 上是乘法算子，内部值恰为
$$
 \begin{aligned}
      e^{ixH} e^{i(1-c)\kappa/(4x)}
                  e^{-ixH/c}\mathcal U_{1/c}
                  &=T_x^* T_{cx},\qquad x=s/(2b).
 \end{aligned}                                                       \tag{3}
$$
右边由 $\mathcal U_r H\mathcal U_r^{-1}=r^2 H$ 和 $\mathcal U_r\kappa\mathcal U_r^{-1}=\kappa/r^2$ 直接相乘。取任一单位外波 $\phi(b,k)$，等距嵌入
$$
          (\mathscr I v)(b,k)=\phi(b,k)\mathcal U_{1/\sqrt b}v.
$$
以 $s=2x$ 使用 (3)，得精确等式
$K_{2x}(t)V(-t)\mathscr I=\mathscr I T_x^*T_{cx}$。由[标准部分上的强收敛 (3)](outgoing.md)及 $W(t)E$ 的恒定性即得 (1)。

设 $\chi\in L^1(\mathbb R)$。在全空间，
$$
 \int \chi(t)K_s(t)\,dt\ \longrightarrow\
             \int\chi(t)K_0(t)E\,dt\qquad\text{强收敛}.
$$
这是因为 $R_s=(1+\Delta_s)^{-1}$ 强收敛到整锥第一图块，而
$\int \chi(t)\exp\{it\log(u/(1-u))/(2\pi)\}dt$ 连续到 $[0,1]$ 的两个端点且端值均为零。故在 $1-E$ 上极限为零。加上 $V(-t)$ 在右也成立，对固定输入把 $V(-t)v$ 按 $|\chi|dt$ 做简单函数逼近。用 $\mathscr I$ 限制回来，固定 $p>0$ 取 $x=Np$，再对 $p$ 积分。由 $q=p e^t$ 的换元和简单张量稠密性即得 (2)。

## 只用有界乘子的相位平均

令 $\mathcal C$ 为逐重数的酉余弦变换。用 $r$ 记它的长度变量，另用 $\lambda$ 记真长度 $\Lambda$ 的正谱。正长度输出取
$L^2(d\lambda;\mathcal N)$，$\mathcal U_a f(\lambda)=a^{-1/2}f(\lambda/a)$。把源和目标分别按 $\log r,\log\lambda$ 作酉换元。由伸缩交织，$\mathbf1_{\Lambda>0}\mathcal C$ 是以 $e^{-i\xi x}$ 为 Fourier 核的收缩乘子 $m_{\rm c}(\xi):\mathcal W\to\mathcal N$。这里 $\mathcal C$ 的输出先按质量轴读成物理向量，后在真长度上分解。尚未使用任何长度支撑，故也不要求乘子在实轴上连续或向上半平面延拓。

令 $h\in L^1(0,\infty)$，$v\in L^2(dM;\mathcal W)$。有
$$
 \boxed{\quad
  \int_0^\infty h(p)T_{Np}v\,dp
      =\left[\lambda\longmapsto
           \int_0^\infty h(p)m_{\rm c}(2Np\lambda^2)v(\lambda)\,dp
                                                    \right]+o(1).
       \quad}                                                       \tag{4}
$$
右侧在 $\Lambda=0$ 处填零，误差按物理 Hilbert 范数。这里 $v(\lambda)$ 是输入质量函数改变量名。单一 $p$ 上的向量逼近可能不成立，这是与 02 [单相位估计 (4)](../20261211-ising-c4-02-entropy/loss/symbol.md#快速二次相位)的区别。

先在输入轴施加 $\mathcal C$。由全轴 Fourier 等距及二次相位，
$$
    \mathcal C[\mathcal U_{2x}^{-1}e^{-ixH}v](r)
        = e^{-i\pi/4}e^{ixr^2} v(r)+o_{L^2}(1).
$$
具体将 $v$ 偶延拓，左边提出 $e^{ixr^2}$ 后是核
$\sqrt{x/\pi}\exp(-ix(r-M)^2)$ 的卷积。其乘子 $e^{-i\pi/4} e^{i\xi^2/(4x)}$ 由加正 Gaussian 阻尼再取极限得到。再用 $\mathcal C^2=1$，所需平均可换成
$$
          \int h(p)e^{-iNp\kappa}\mathcal C[e^{iNp r^2}v(r)]\,dp.
$$
在零长度处，$\int h(p)e^{iNp r^2} dp\to0$ 对每个 $r>0$ 成立，由支配收敛该部分趋零。

在正长度上先取 $h\in C_c^\infty(0,\infty)$ 和光滑紧支的对数输入 $f(y)=e^{y/2}v(e^y)$，取有限个重数方向。令 $x=\log\lambda,\ \varphi(x)=e^{2x}$，
$H_0(t)=\int h(p)e^{ipt}dp$。若 $K$ 是 $m_{\rm c}$ 的 Fourier 逆分布，平均后输出在 $x$ 处为
$$
       \int K(x-y)
                  H_0(N(\varphi(y)-\varphi(x))) f(y)\,dy .
$$
分布读法是先对光滑紧支测试取配对，用 Fourier 反演即可。只需在严格包含 $\operatorname{supp} f$ 的一个固定紧区间内计算。确实外面两段与输入的 $\varphi$ 值有正距。在任一段的输出投影下，代入 Schwartz 函数 $H_0(Nt)\chi(t)$，其中 $\chi$ 在所有有关差上为一且在零附近消失，积分不变。此函数的 Fourier $L^1$ 范数为 $O_j(N^{-j})$，由 $L^2$ 及一阶导数的 $L^2$ 界得到。按其 Fourier 表示，算子范数有相同上盖。

在紧区间中，把被积的光滑因子换为
$$
              H_0(N\varphi'(x)(y-x)) f(x).
$$
此替换在 $y$ 的 Fourier $L^1$ 中一致为 $o(1)$。令 $q=N(y-x)$，换元不改变该范数。于每个固定 $q$，因子及一阶 $q$ 导数均一致逼近。对含 $f(y)$ 或其导数的非零项，$x,y$ 落在同一固定紧区间，$N|\varphi(y)-\varphi(x)|\gtrsim|q|$，所以误差与一阶导数在 $L^2(dq)$ 均趋零，得到所述 Fourier 界。与有界乘子配对便控制了全部误差。替换后的值为 $\int h(p)m_{\rm c}(Np\varphi'(x))f(x)dp$。最后两边都由 $\|h\|_1\|v\|$ 控制，稠密延拓证明 (4)。

## 乘子的弱星极限

由 (2)、(4)，任意 $\alpha,\beta\in\mathcal W$ 都有
$$
 \boxed{\quad
    \langle m_{\rm c}(Np)\alpha,m_{\rm c}(Nq)\beta\rangle
       \longrightarrow
             \langle\alpha,W(\log(q/p))E\beta\rangle
             \quad\text{弱星于 }L^\infty((0,\infty)^2).
      \quad}                                                       \tag{5}
$$
取 $v(M)=f(M)\alpha,w(M)=f(M)\beta$，$\|f\|_2=1$。用两个独立测试分别对 (4) 配对，得到 (5) 左侧在 $(2\lambda^2p,2\lambda^2q)$ 处以 $|f(\lambda)|^2d\lambda$ 平均后的极限。将 $f$ 支撑缩在 $1/\sqrt2$ 附近。因 $L^1$ 测试的伸缩强连续，平均与原测试的误差对 $N$ 一致趋零，而 $q/p$ 未变，故得证。
