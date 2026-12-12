# 重叠投影的动量带极限决定二点切线

沿用[投影稿](projection.md)的 $g,b=g*g,M=g^2/b$ 及[全尺度估计](overlap.md)。本页 $|\,\cdot\,|$ 取欧氏范数，环面和连续空间的 Fourier 积分均用 $d_*k=(2\pi)^{-3}d^3k$。考虑任意支撑于穿孔空间 $\mathbb R^3\setminus\{0\}$ 的光滑紧支函数 $\varphi$，定义
$$
        H_R(\varphi)=\int_{\mathbb T^3}\varphi(Rk)
                           \frac{g(k)^2}{(g*g)(k)}\,d_*k .         \tag{1}
$$
这是重叠投影中的动量带读数。它不含磁窗方差、磁化率或点态二点规范，给 $g$ 乘任意正常数都不改变它。

**定理。** 下列两个命题等价。

1. 原格方差归一磁场的二点在全部实半径 $R\to\infty$ 有同一个分布极限。
2. 对每个 $\varphi$，$H_R(\varphi)$ 在全部实半径上有极限。

若另知每条二点切线都径向对称，第 2 项只须检验**一个实数读数**
$$
      h_R=\int_{\mathbb T^3} R^2|k|^2 e^{-R^2|k|^2}M(k)\,d_*k .       \tag{2}
$$
完整的等价性不需要径向性。证明的关键是相同的动量带极限会排除不同衰减幂，即使两条假想切线的角分布也不同。这里没有证明 (1) 或 (2) 的原格收敛，也没有从二点唯一性推导高阶唯一性。

## 切线上的非线性等式

在 $R\mathbb T^3$ 置 $s_R(k)=g(k/R)/\chi_R$。由[谱引理](../../20261211-critical-magnetic-path/paper/scale.tex)的坐标单调性和[统一泡界](../higher/bootstrap.md)，可沿任何发散半径列抽至 $s_R\to s$ 在开卦限局部一致。具体地每个坐标上 $g$ 非增、$\omega(k_i)g(k)$ 非减，$\omega(t)=2(1-\cos t)$，在远离各个坐标面的紧集上给一致连续性。存在 $p_0>3/2$ 使所有这些正偶极限及 $s_R$ 满足
$$
 \begin{array}{lll}
 c|k|^{-2}\le s(k)\le C|k|^{-p_0} & (|k|\ge1),\\
 c|k|^{-p_0}\le s(k)\le C|k|^{-2} & (0<|k|\le1).
 \end{array}                                                       \tag{3}
$$
采用 (3) 时可随时给每个谱乘一个常数，使在 $1\le|k|\le2$ 的积分为一，比较常数只需统一调节一次。以下 $\mathcal S$ 表示如此归一的所有切线谱，是开卦限局部一致拓扑中的紧集。它在任意正倍率的伸缩后再归一时保持不变。确实，$s_R(\lambda k)$ 与 $s_{R/\lambda}(k)$ 只差常数。因而 (3) 在每个尺度都有相同的相对版本，例如
$$
 c\lambda^{-2}\le s(\lambda k)/s(k)\le C\lambda^{-p_0}
                          \quad(\lambda\ge1,\ k_i\ne0).
$$
高斯参考窗的方差给另一种等价归一。其比例由 $s$ 对参考窗 Fourier 模平方的积分决定。对所有 Schwartz 窗的协方差收敛，按[频谱收敛论证](../../20261211-critical-magnetic-path/paper/energy.tex)由 (3) 与 Poisson 求和得到，反过来全部协方差也确定谱。因此命题 1 等价于 $\mathcal S$ 只有一个元素。

对固定 $k\ne0$，沿上述子列，
$$
 \frac{R^3}{\chi_R^2} b(k/R)
  = \int_{R\mathbb T^3}s_R(p)s_R(k-p)\,d_*p
       \ \longrightarrow\ (s*s)(k),                                \tag{4}
$$
这里右边的 $s$ 使用未作环带再归一的谱，左边第二因子按周期延拓。靠近 $0,k$ 由 $|p|^{-2}$ 型可积界控制，远处用 $2p_0>3$。对后一步，周期距离满足 $|k-p|_{R\mathbb T^3}\ge |p|-|k|$。由 (3)–(4)，在穿孔空间几乎处处
$$
        R^{-3} M(k/R)\longrightarrow m_s(k)
                  :=\frac{s(k)^2}{(s*s)(k)} .                      \tag{5}
$$
式 (5) 对 $s$ 的任意常数规范相同。左边由 $C|k|^{-3}$ 支配，故也有对 (1)、(2) 的积分收敛。这证明 1 推 2。

反向，若 2 成立，则各 $s\in\mathcal S$ 得到的 $m_s$ 是同一个 $m$，且 $m(\lambda k)=\lambda^{-3}m(k)$，由 (1) 中更改半径即得。因而每个 $s$ 和每个 $\lambda>0$ 的伸缩谱 $s(\lambda\,\cdot)$ 都满足同一个等式
$$
                         s^2=m(s*s).                              \tag{6}
$$
若 $s,t$ 同时满足 (6)，则比值 $h=t/s$ 对几乎每个 $k$ 都满足
$$
 h(k)^2=\int h(p)h(k-p)\,K_s(k,dp),\qquad
 K_s(k,dp)=\frac{s(p)s(k-p)}{(s*s)(k)}\,d_*p .                       \tag{7}
$$
$K_s$ 是概率核。在任何固定 $0<a\le |k|\le b<\infty$ 上，其对 $|p|\le L$ 的密度有依 $a,b,L$ 的正下界，对 $\mathcal S$ 一致。分母有一致上界、分子有一致正下界，都由 (3)。

## 倍率比取到极端值时的齐次性

固定 $\lambda>1$。在全部 $s\in\mathcal S$ 及几乎所有 $k$ 上取 $s(\lambda k)/s(k)$ 的上确界 $A$ 与下确界 $a$，有 $0<a\le A<\infty$。取 $s_n,k_n$ 使比值趋于 $A$，且 (7) 在 $k_n$ 成立。伸缩谱至 $k_n$ 变为单位方向 $\omega_n=k_n/|k_n|$，再作环带归一，仍记作 $s_n$。由变量代换，(7) 在 $\omega_n$ 成立。记 $h_n(p)=s_n(\lambda p)/s_n(p)$。则
$$
 A^2-h_n(\omega_n)^2
 \ge A\int [A-h_n(p)]\,K_{s_n}(\omega_n,dp)\longrightarrow0 .
$$
由密度下界，$h_n\to A$ 在任意有界集上依 $L^1$ 收敛。抽谱收敛子列得到 $s_+\in\mathcal S$ 满足 $s_+(\lambda p)=A s_+(p)$ 几乎处处。对下确界同理，用 $h_n(p)h_n(k-p)-a^2\ge a(h_n(p)-a)$。

任一这样的离散齐次谱 $s_*$ 都全齐次。事实上对于任意 $b>0$，$h(p)=s_*(bp)/s_*(p)$ 满足 $h(\lambda p)=h(p)$，所以其本质上确界可在 $1\le|p|\le\lambda$ 中逼近。用 (7) 和同一密度下界即可推出 $h$ 几乎处处为常数。这个常数依 $b$ 可测且乘法，故等于 $b^{-\alpha}$，且 $p_0\le\alpha\le2$。在极坐标中由 Fubini 可取
$$
                  s_*(k)=|k|^{-\alpha}\phi(k/|k|),                 \tag{8}
$$
其中 $\phi$ 偶，且有正的上下界。比如对 $|k|^{\alpha}s_*(k)$ 的径向变量取对数后，函数在几乎处处意义下对每个平移不变，故沿几乎所有方向为常数。两条指数相同的齐次谱若满足 (6)，其比值在环带中也可逼近本质上确界，再用 (7) 得它们只差一个正常数。

## 角向平稳律与半径的漂移

下面证明两个满足 (6) 的齐次谱不可能有不同指数。先固定一条 (8)，以单位方向 $\omega$ 作起点，在 (7) 的核中写
$$
   p=r\nu,\qquad \omega-r\nu=t\xi,\quad
   t=|\omega-r\nu|,\qquad \nu,\xi\in\mathbb S^2 .
$$
用通常球面积 $d\nu$，把常数吸收入 $C(\omega)$。条件于 $\omega$ 的 $(\nu,r)$ 律是
$$
          \frac{r^{2-\alpha}t^{-\alpha}\phi(\nu)\phi(\xi)}
               {C(\omega)}\,d\nu\,dr.                              \tag{9}
$$
$C$ 有一致正上下界，$(r,\nu)$ 与 $(t,\xi)$ 同分布。取 $\nu$ 的边际作为从 $\omega$ 出发的球面转移核。限制 $2\le r\le3$ 给固定正下界，所以该核在全变差距离中严格收缩，存在唯一平稳律 $w(\omega)d\omega$。其密度有正下界，且 $w\in L^{3/2}$。确实 (9) 对 $r$ 积分的结果至多为 $C'(1+|\omega-\nu|^{-1})$，因为 $r\asymp1$ 时 $t^2=(r-1)^2+r|\omega-\nu|^2$，而 $\alpha\le2$。这个上界在球面上的 $L^{3/2}$ 范数一致有界，取平稳混合即得。

将平稳律乘 (9)，记联合律为 $\mathbb P$。取对合
$$
              T(\omega,\nu,r)=(\nu,\omega,1/r).
$$
此时 $t$ 变为 $t/r$，$\xi$ 变为 $-\xi$。由 $\phi$ 偶，
$$
 \frac{d\mathbb P}{d(T_*\mathbb P)}
        =r^{6-3\alpha}
          \frac{ w(\omega) C(\nu) \phi(\nu)}
                { w(\nu) C(\omega) \phi(\omega)} .
$$
对数可积。关于 $r$ 的两端分别用 $O(r^{2-\alpha})$ 和 $O(r^{2-2\alpha})$，关于 $w$ 用上段的 $L^{3/2}$ 界。因 $\omega,\nu$ 同分布，相对熵为
$$
       0\le D(\mathbb P\Vert T_*\mathbb P)
           =(6-3\alpha)E_{\mathbb P}\log r .
$$
若 $\alpha<2$，得到 $E\log r\ge0$。若 $\alpha=2$，相对熵为零，两律相同，故 $E\log r=0$。

## 不同幂的排除

设 $s_1,s_2$ 都是齐次解而 $\alpha_1<\alpha_2\le2$。写 $\delta=\alpha_2-\alpha_1>0$、$H=\phi_1/\phi_2$，在 $s_2$ 的 (9) 中用 (7) 得
$$
            H(\omega)^2=E_\omega\big[(rt)^\delta H(\nu)H(\xi)\big]
$$
对几乎每个方向成立。可先在几乎每个非零 $k$ 代入齐次表达，再以 $|k|$ 缩放积分。因为 $H$ 有正下界且 $r$ 可任意大，括号内变量并非常数。严格 Jensen 及两条腿可交换给
$$
             \log H(\omega)> E_\omega\log H(\nu)
                                   +\delta E_\omega\log r .
$$
按平稳律积分，左侧与右侧第一项相消，得 $0>\delta E\log r$，矛盾。

回到固定 $\lambda$ 的两个极端谱。它们必有同一指数，所以 $A=a$。这对每个 $\lambda>1$ 成立，故所有谱都齐次，且按 (7) 的极值论证都相同。这证明 2 推 1。

## 径向情形只需一枚热核

若每一条 $s$ 都径向，则 $m_s$ 径向。由 (2)、(5)，沿任一切线并将 $R$ 换成 $aR$，得到
$$
 \int_{\mathbb R^3} a^2 |k|^2 e^{-a^2|k|^2}m_s(k)\,d_*k
          =\lim_{R\to\infty} h_R
                 \qquad(a>0)
$$
只要原格实数极限存在。按 $u=|k|^2$ 换元并用 Laplace 变换唯一性，$u^{3/2}m_s(\sqrt u)$ 几乎处处是同一个常数，因 $m_s\asymp |k|^{-3}$ 给出有界性。这就回到 (5) 的唯一极限条件。反向同样由 (5) 及热核支配积分立即得到。
