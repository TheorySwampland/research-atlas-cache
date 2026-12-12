# 盘外双曲线给出长热时点的强模极限

固定任一实际切线，沿用[盘外磁点 (1)–(4)](outlet.md)的记号、上游候选前提及 t16x [楔半圈][wedge]。以 $\Psi(iR)$ 表时间轴热时 $R>0$ 的原点磁波，所以 $\|\Psi(iR)\|^2=K(2R)$。$L=\log\Delta$ 是增广单位盘模算子的对数，符号与 02 [半圆轨道][orbit]的 $K_{\rm mod}$ 相差因子 $-2\pi$。

## 结论

任取 $I\Subset(0,1/2)$ 和 $m\ge0$，有 $\eta>0$，对充分大的 $R$，
$$
   \boxed{\qquad
    \sup_{p\in I}
       \left\|(1+|L|)^m\left(
          \Delta^{-p}\frac{\Psi(iR)}{K(R)}
                          -\Delta^{1/4-p}z\right)\right\|
                       \le C_{I,m} R^{-\eta}.
      \qquad}                                                       \tag{1}
$$
这里的 $\eta$ 可取[盘外磁点 (1)](outlet.md)的任一严格较小正幂，起始长度可依赖紧段。式 (1) 在实际切线间一致。不假设二点幂律或全场伸缩固定。

特别，令 $\phi_R=\Psi(iR)/\sqrt{K(2R)}$，$\mathfrak m_R$ 是 $L$ 在 $\phi_R$ 的概率谱，$\mathfrak n$ 是 $L$ 在 $z$ 的谱，$|\cdot|$ 对有号测度表总变差。对每个 $0\le c<1/2$，
$$
      \int e^{c|s|}\left|
          \frac{K(2R)}{K(R)^2}e^{-s/2}\,d\mathfrak m_R(s)
                           -d\mathfrak n(s)\right|
                             \le C_c R^{-\eta}.                    \tag{2}
$$
$\mathfrak n$ 是偶测度，质量为 $\xi_X(1)$。故在外侧强倾斜后模能均值趋零。没有声称原概率 $\mathfrak m_R$ 的模能均值趋零。

## 矩形的两条实边

令 $z_0$ 是复变量，$|\Re z_0|<A,\ 0<\Im z_0<\pi$，其中 $A$ 将取为充分大的固定数。考虑两水平坐标中的第一轴，令
$$
    F_R(z_0)=
      \frac{X(R\sinh z_0,R\cosh z_0,0)\Omega}{K(R)} .              \tag{3}
$$
这里用真空磁点波的前向管延拓。由[楔半圈][wedge]，内点全纯，$z_0=a+i\theta$ 时
$$
         \|F_R(a+i\theta)\|=\frac{g(2R\sin\theta)}{K(R)}
                     \le C R^\beta(\sin\theta)^{-\beta}.
$$
两条水平边分别是沿第一轴推进 $a$ 后的两个实盘外点 $\pm R e_1$。当 $R\gg e^A$，可同时用[盘外磁点 (4)](outlet.md)。矩形中心 $z_0=i\pi/2$ 则正是 $\Psi(iR)/K(R)$。

以下先将 (3) 中起点用支在 $R e_1$ 附近的实光滑概率面窗平均，窗宽至多 $R^{-2}$，每点用自己的二点归一。在条带内对 $(0,x,y)$ 作复推进。两条实边是第一轴坐标保留或取反后再实推进，它们有普通二次边值。上述内点上盖在这一步不变，因 $x\asymp R$；[盘外磁点 (4)](outlet.md)对两边的共同上盖也不变，可直接对位置积分，或按该稿的楔比较由一个点到邻近各点。以下都用 $F_R$ 记这份平均。最终只在中心去窗。

## 模频率分带

令 $\Pi_j={\bf1}_{[j,j+1)}(L)$，$j\in\mathbb Z$。固定 $\delta>0$ 使 $I+[-2\delta,2\delta]\Subset(0,1/2)$。取
$$
       G_{j,p}(z_0)=
              \Pi_j\big(\Delta^{-p} F_R(z_0)-\Delta^{1/4-p}z\big).
$$
先投影使模乘子有界。若 $j\ge0$，在水平边用 $p-\delta$ 的估计；若 $j<0$ 则用 $p+\delta$。故
$$
 \begin{aligned}
     \|G_{j,p}(a)\|+\|G_{j,p}(a+i\pi)\|
                        &\le C_{I,A} R^{-\nu}e^{-\delta |j|},\\
     \|G_{j,p}(\pm A+i\theta)\|
                        &\le C_I R^\beta e^{|j|}
                                                 (\sin\theta)^{-\beta}.
 \end{aligned}                                                       \tag{4}
$$
第一行用了紧段共用的 $\nu$。第二行只需内点上盖和 $z$ 的[开模域][charge]。

记矩形中心看两条竖边的调和测度之和为 $\omega_A$，有 $\omega_A\to0$ 当 $A\to\infty$。例如在高为 $\pi$ 的矩形中分离变量，左右边值一、上下边值零给中心值
$$
             \sum_{k\ {\rm odd},\,k>0}
                  \frac{4\sin(k\pi/2)}{\pi k\cosh(kA)} .
$$
给 $G_{j,p}$ 乘以在四个角各有一阶零点、中心值一的多项式。因 $\beta<1$，这使 (4) 竖边的正弦代价消失；固定的 $A$ 只改常数。对任意单位向量的配对取对数次调和上盖，得
$$
      \|G_{j,p}(i\pi/2)\|
         \le C_{I,A}
            R^{-\nu+(\nu+\beta)\omega_A}
             e^{[-\delta+(1+\delta)\omega_A]|j|}.
$$
选 $A$ 使第一幂小于 $-\eta$、第二指数小于 $-\delta/2$。固定每个 $j$ 在中心去窗，因内点前向管的普通范数连续，估计仍成立。逐带平方求和并保留任意固定阶的 $1+|j|$ 权，即得 (1)，同时验证了未作谱截断的模幂定义域。调和测度只在竖边使用原始未倾斜的热波范数，不需要类时实点也属盘外。

## 模谱的识别

取 $p=1/4$，再对两半轴用 $p=1/4\pm c/2$。以 $w_R=\Delta^{-1/4}\Psi(iR)/K(R)$ 记中心波。由 (1)
$$
      \|e^{c|L|/2}(w_R-z)\|\le C_c R^{-\eta}.
$$
对任意有界标量测试取 $L$ 的谱函数，展开二次配对之差即得 (2)。由[03 磁荷 (3)][charge]的实性 $Jz=z$，以及 $J L J=-L$，得偶性。$\|z\|^2=\xi_X(1)$ 见 02 [盘外及内外配对 (1)][dual]。特别对 $B(X)$ 为 02 [中心几何平均 (1)][middle]所用量，
$$
     B(X)\lim_{R\to\infty}
             \frac{\|\Delta^{-1/4}\Psi(iR)\|^2}{K(R)^2}
                      =B(X)\xi_X(1)\ge1 .                         \tag{5}
$$
两因子的乘积在非固定切线上严格大于一，由 $\gamma(X)\le B(X)$ 的严格性和 $\gamma(X)\xi_X(1)\ge1$。下一步所需的**反向**尚未取得。

[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[orbit]: ../../20261211-ising-c4-02-entropy/front/orbit.md
[charge]: ../../20261211-ising-c4-03-even-channel/charge.md
[dual]: ../../20261211-ising-c4-02-entropy/front/dual.md
[middle]: ../../20261211-ising-c4-02-entropy/front/middle.md
