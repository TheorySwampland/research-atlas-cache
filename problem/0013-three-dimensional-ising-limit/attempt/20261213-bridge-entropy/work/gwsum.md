# 位移谱支付磁幅在不同尺度间的正平方

## 1　实际尺度不等式

采用[正半轴 Hardy 平方 (1)–(7)](gwhardy.md)、[真空减镜像 (1)](ehyperbolic.md)、[混高二点](dlpair.md)、[位移与低磁点替代](dfield.md)、[水平转动和质量谱 (1)、(4)](esignal.md)及其候选上游。以下为纸面候选。只需单张正硬壁和题定临界格的任一实际磁切线 $X$，**不假设伸缩固定、回归、形状取等或体迹符号**。

沿用前篇 $T=\log t,\ g(t)=\sqrt{G(t)},\ W_X,\mathscr J_X$。正壁下的磁点均值为 $m(t)$，$b(t)=-m'(t)$。$K_X(r)$ 记两枚位移的协方差，$H_t(x)$ 为一枚位移与高度 $t$ 处磁点的协方差。定义
$$
 \begin{split}
     M(t)&=\int_{\mathbb R^2}|x|^2 H_t(x)\,d^2x,\\
     \gamma_X(T)&=\frac{M(t)}{t g(t)},\qquad
               \mathsf D_X(T)=t^6 K_X(t).
 \end{split}
$$
$\gamma_X,\mathsf D_X$ 都可比于一，且为在状态 $X[t]$ 处读出的连续量。对任意对数区间 $I=[A,B]$ 和任意固定 $L>0$，
$$
 \boxed{\begin{split}
  \int_I W_X(T)\gamma_X(T)^2\,dT
      &+c_L\!\!\iint_{\substack{T,U\in I\\|T-U|\le L}}
                    |\gamma_X(T)-\gamma_X(U)|^2\,dT\,dU\\
   &\le \frac{\pi}{2}\int_I\mathsf D_X(T)\,dT+C_L .
 \end{split}}                                                       \tag{1}
$$
$C_L$ 不随区间长度或状态变化。第 4 节还有任意实 Mellin 波数的版本。$W_X(T)$ 全由真空磁二点确定。与[形状平方](flshape.md)的区别在于这里的差发生在**不同物理尺度**；正平方即使在每个高度都有精确 Poisson 形状时，也可以看见 $t b(t)/g(t)$ 的变化。

## 2　投到水平位移谱

采用下面质量规范。对下壁位移 $D$ 及任意有限个不同正高度、减过均值的磁点 $\phi_t$，其壁内水平距离 $r>0$ 的协方差矩阵 $C_{ij}$ 满足
$$
          C_{ij}(r)=\frac1{2\pi}\int_{(0,\infty)}
                               K_0(\mu r)\,d\rho_{ij}(\mu),
                \qquad (d\rho_{ij})\succeq0 .                     \tag{2}
$$
$K_0$ 为修正 Bessel 函数。也可以把高度磁点换成光滑紧支于开半轴的有号磁窗 $\phi_f=\int f(t)\phi_t\,dt$。记 $\rho_{DD}=\rho_D,\ \rho_{D,t}=\nu_t$。$\nu_t$ 允许有符号。

具体按[膜谱第 2 节](esignal.md)单壁应用。用水平时间反射正性及另一水平坐标的平移，正时间核给联合正测度。双曲转动不变性使它在正质量轨道上为 $d k/\sqrt{k^2+\mu^2}$ 乘质量测度；按 Fourier 反演即为 (2)，常数吸入 $\rho$。零质量的非零光锥轨道若带正质量，在原点附近将有无穷 $dk/|k|$ 质量，与局部有限性冲突；原点原子由大距离衰减排除。矩阵版本用有限线性组合极化。位移自配对只在正时间作，低点替代允许传入反射正性。磁槽间的水平 Fourier 在零动量有
$$
        \int_{\mathbb R^2}C_{ff}(|x|)\,d^2x
                               =\int\mu^{-2}\,d\rho_{ff}(\mu).
                                                                    \tag{3}
$$
原点无接触项，由 $G$ 的二维可积性指局部 $2\beta<2$；无穷端用混高尾 $O_f(r^{-6})$。等式由 $\int_0^\infty r K_0(\mu r)dr=\mu^{-2}$。对复窗自配对取共轭。

在质量二幂段 $[p,2p]$，
$$
 \begin{split}
  \rho_D([p,2p])&\le C p^6,\\
  |\nu_t|([p,2p])&\le C p^3\min\{g(1/p),\ (p t)^3g(t)\}
                                  \qquad (p t\le1),\\
  |\nu_t|([p,2p])&\le C p^3g(1/p)\qquad (p t>1).
 \end{split}                                                       \tag{4}
$$
确实 $K_0$ 在固定正紧段有正下盖，用 $r=1/p$ 的两个自配对及谱 Cauchy 即得。磁自配对由 GHS 撤场上盖 $G(1/p)$；$r\ge t$ 时由[混高二点](dlpair.md)的两低端传递或直接各在半径 $cr$ 预测，另有 $C(t/r)^6 G(t)$ 上盖。各 $t$ 的测度可取为弱连续，因质量紧段有共同上盖，(2) 的两端尾由 (4) 或磁自配对的同类界控制，取极限用谱唯一性。故可与高度测试交换积分。

取任意紧支于正质量区的有界可测复函数 $a(\mu)$，定义
$$
                    v_a(t)=\int a(\mu)d\nu_t(\mu).
$$
则对每个紧支光滑高度窗 $f$，
$$
 \boxed{\quad
   \left|\int\overline{f(t)}v_a(t)\,dt\right|^2
          \le\left(\int \mu^2|a(\mu)|^2d\rho_D(\mu)\right)
                         \int\Phi(p)|\mathcal S f(p)|^2\,dp .
          \quad}                                                   \tag{5}
$$
第一步对 $\rho_{D,f}$ 用谱 Cauchy，给第一因子和 (3)。第二步，[真空减镜像 (1)](ehyperbolic.md)把 (3) 上盖为相同零动量下的真空减镜像。可先取大水平方片常数测试除以面积，再送边长；真空差在无穷为 $O_f(r^{-2}G(r))$，可积。对这一真空差用高度奇延拓或[前篇 (2)](gwhardy.md)的 Yukawa 核逐个质量计算，就是 (5) 的第二因子。整个过程没有给 $D$ 同点的欧氏协方差任意填补接触项。

## 3　逆四次权与单个区间的端点代价

按 (2)、(4) 绝对积分，
$$
                  M(t)=4\int_0^\infty \mu^{-4}d\nu_t(\mu).
$$
用 $\int_0^\infty r^3 K_0(r)\,dr=4$。取 $a=4\mu^{-4}$ 限于 $e^{-B}\le\mu\le e^{-A}$，令 $\gamma_I(T)=v_a(t)/(t g(t))$。则
$$
         |\gamma_I(T)-\gamma_X(T)|
                  \le C(e^{-c(T-A)}+e^{-c(B-T)})\qquad(T\in I).
                                                                    \tag{6}
$$
确实 $pt\le1$ 档归一后至多 $C(pt)^2$，$pt\ge1$ 档至多 $C(pt)^{\beta-1}$。这里两个端点的余幂都严格正。

(5) 第一因子满足
$$
        16\int_{e^{-B}}^{e^{-A}}\mu^{-6}d\rho_D(\mu)
                  =\frac{\pi}{2}\int_I\mathsf D_X(T)\,dT+O(1).
                                                                    \tag{7}
$$
将 $s=-\log\mu$，用 $d\lambda(s)$ 表 $\mu^{-6}d\rho_D(\mu)$ 的像，由 (4) 每单位段质量有界。则 $\mathsf D_X$ 是此测度和
$\kappa(x)=e^{6x}K_0(e^x)/(2\pi)$ 的卷积。$\int\kappa=64/(2\pi)$，由 $\int r^5K_0(r)dr=64$。核有有限一阶绝对矩，平移区间时两端共损至多 $C(1+|x|)$ 的测度质量，故 (7) 成立，端点原子也只给常数。所用 Bessel 积分均可将 $K_0(r)=\tfrac12\int_0^\infty e^{-u-r^2/(4u)}du/u$ 代入求得。

将 (5) 送入[前篇 (7)](gwhardy.md)。局部项只留 $I$，双积分只留 $T,U\in I,\ |T-U|\le L$ 并把核下估为 $2c_L$。此后两项都可将 $\gamma_I$ 换为 $\gamma_X$，因 (6) 误差的一次积分有共同上盖，两函数一致有界，双积分每个端至多付 $2L$ 倍。结合 (7) 即 (1)。

## 4　全部实 Mellin 波数和更细的正核

同一个上盖 (1) 还可用于
$$
 \begin{split}
 \gamma_{X,\omega}(T)
    &=\frac4{2^{2+i\omega}\Gamma(2+i\omega/2)^2}
         \frac{1}{t g(t)}
          \int_{\mathbb R^2}|x|^{2+i\omega} H_t(x)\,d^2x ,
                          \qquad \omega\in\mathbb R .
 \end{split}                                                       \tag{8}
$$
第一项取模平方，第二项取复差模平方，右侧和全部常数与 $\omega$ 无关。直接将 $a$ 换为 $4\mu^{-4-i\omega}$ 作同一截断；(4)、(6)、(7) 一字不变，实空间 (8) 由同一 Bessel 积分。特别 $\gamma_{X,\omega}$ 一致有界，因为每个质量档在 (6) 给出的绝对上盖与 $\omega$ 无关。除去 $e^{i\omega T}$，其余部分就是在 $X[t]$ 读出的连续量。

若要保留完整的 $\mathscr J_X$，先把第二项换成
$$
   \frac12\iint_{\substack{T,U\in I\\ \epsilon<|T-U|<L}}
         \mathscr J_X(T,U)
           |\gamma_{X,\omega}(T)-\gamma_{X,\omega}(U)|^2dT\,dU .
$$
端点代价允许依赖 $\epsilon,L$，由[前篇核估计](gwhardy.md)同证。以任意伸缩不变概率 $\lambda$ 取均值再除长度，先送长度到无穷，再以单调收敛撤掉两个截止。由真空的换单位公式，$W_X(T)=W_{X[t]}(0)$、$\mathscr J_X(T,T+y)=\mathscr J_{X[t]}(0,y)$，可在 (2)–(4) 缩放验证。得
$$
 \boxed{\begin{split}
 E_\lambda[W_X(0)|\gamma_{X,\omega}(0)|^2]
 &+\tfrac12 E_\lambda\!\int_{\mathbb R}\mathscr J_X(0,y)
       |\gamma_{X,\omega}(0)-\gamma_{X,\omega}(y)|^2dy\\
 &\le\tfrac\pi2 E_\lambda K_X(1).
 \end{split}}                                                       \tag{9}
$$
权核的可测性也由 Stieltjes 唯一性及紧段弱逼近给出。零波数时第二项为零，恰当且仅当该概率下几乎每条轨道的 $M(t)/(t g(t))$ 恒定，因核离对角严格正且该标量连续。这份平方没有把固定端本来就有的磁化响应当成损失。

## 5　离 C 还有哪一步

若 $\gamma_X$ 在两个分离的小对数段相差固定量，则 (1) 的第二项有固定正代价。相同差异反复出现时这些代价相加。右边仍可能线性增长，必须比较同一实际模型的位移幅与第一项，才能据此阻止运动。尤其 (5) 中的真空减镜像和谱投影均为不等式，[固定端位移后代谱](ehyperbolic.md)已有其它能级的贡献。不能把剩下的差额设为零。对 $H_t$ 具有 Poisson 平方形状的情形，[投影稿](gwchannel.md)给出更直接的算子说明。
