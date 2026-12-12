# 用逐切线的变化测量高质量代价

沿用[高质量带](band.md)的候选前提，$d=-u_\ell(1)/2$，$c=\sqrt{\pi/2}\,d$，$\mathsf M$ 为质量算子，$\Lambda$ 为真长度。以下对 $m(S)=\infty$ 仍成立。额外用 02 [单纤维共同零值判据](../../20261211-ising-c4-02-entropy/balance/fiber.md)、[混合可积界](../../20261211-ising-c4-02-entropy/balance/mixed.md)和[调和波上盖](../../20261211-ising-c4-02-entropy/balance/energy.md)。

## 正密度

对非固定切线 $X$ 取
$$
 \begin{gathered}
       g(\lambda)=(1-e^{-\lambda/3})^3,\qquad
       w(\lambda)=(1-e^{-\lambda})g(\lambda),\\
       U_X=\langle Z_X,w(\Lambda_X)Z_X\rangle,\qquad
       Z_X=J_{t,X}1=-\tfrac12J_{\ell,X}1
                                  \quad(\Lambda_X>0).
 \end{gathered}
$$
配对用正长度二幂段。$U_X$ 在 $S$ 的每一点严格正，沿流光滑，且
$$
        \int\sqrt{U_X}\,dm(X)<\infty,\qquad
        \int U_X\,dm(X)=\|c\|^2\int_0^\infty
                             w(\lambda)\frac{d\lambda}{\lambda^2}.
$$
对任意 $0\le a<b<\infty$，有
$$
 \boxed{\quad
      \liminf_{R\to\infty}
       \frac1{(b-a)R}\int_{aR}^{bR}s^4\|N_1(s)\|^2ds
           \ \ge\ \|d\|^2+\frac8\pi
                    \int_S\left|\frac d{dt}\sqrt{U_{\sigma_t X}}
                                    \bigg|_{t=0}\right|^2 dm(X).
        \quad}                                                       \tag{1}
$$
不要求 [质量差稿](phase.md) 的联络域条件。在没有非固定不变概率的分支，(1) 末项必严格正，允许为无穷。

确实 $w$ 在正轴严格正，平方根受 $C\min(1,\lambda^2)$ 控制，因此用混合可积界及单纤维的全部半径共同零值判据得到前两项断言。总积分由 $Z=c/\lambda$。沿流使用
$$
       U_{\sigma_t X}
          =e^t\langle Z_X,w(e^{-t}\Lambda_X)Z_X\rangle .
$$
$w$ 的任意阶对数导数均受 $C_j\min(1,\lambda^4)$ 控制，故可逐次求导。若 (1) 末项为零，由不变性、Fubini 和沿流连续性，$U_{\sigma_t X}=U_X$ 对几乎每个 $X$ 和所有实 $t$ 成立。将 $U_X\,dm$ 除以其总质量即为与 $m$ 等价的不变概率。

## 主项与中心

只需处理左侧有限的情形。此时[质量带 (2)](band.md)给出质量常向量 $e$。记 $H_*=1+\mathsf M^2$，
$$
      D_*=e-H_* v_c,\qquad
      \varepsilon_X=\|(H_*^{-1/2}D_*)_X\|^2,\qquad
      \varepsilon_X^0=\|(H_*^{-1/2}e)_X\|^2 .
$$
这里按中心拆的对象是两个实际二次向量，故没有假设质量表示的常向量在每枚切线上也为常数。由[角域 (6)](angle.md#端点和对偶)和[质量带 (3)](band.md)，
$$
    D_*=-2(1-e^{-\lambda})T c/\lambda,\quad
    \int\varepsilon_X\,dm=\tfrac\pi2(\|e\|^2-\|d\|^2),\quad
    \int\varepsilon_X^0\,dm=\tfrac\pi2\|e\|^2 .
                                                                    \tag{2}
$$
首条按质量型域的对偶解释。取沿流光滑、实、有界、紧中心支撑的测试 $f$，中心乘法写为 $Q_f$。记 $G$ 为实径向乘子 $g(\lambda)$ 或实有界光滑位置读数 $\mu(\psi)$。它们在每个紧正长度带上保持角型域，且 $[T,G]=0$。若用位置读数，$\psi$ 先取紧支。由[中心导数 (7)](virial.md#中心导数与图域)，$[T,Q_f]=Q_{\dot f}$，因此
$$
        -2\Re\langle TZ,Q_f G Z\rangle
                       =\langle Z,Q_{\dot f}GZ\rangle .
                                                                    \tag{3}
$$
此式先以任意径向紧带截断读，左端移 $T$ 用其斜 Hermitian 性即得。以下只在质量图收敛时使用去带后的式子。

取 $G=g(\lambda)$，再对 (3) 插入一个 $1-e^{-\lambda}$，即
$$
           \Re\langle D_*, Q_f g(\Lambda)Z\rangle
                                =\int\dot f\,U_X\,dm(X).
                                                                    \tag{4}
$$
说明图收敛。对任一实光滑正长度紧支 $k$，逐纤维有
$$
     \|H_*^{1/2}(k(\Lambda)Z)_X\|^2
             =\langle Z_X,(k^2+(k')^2)(\Lambda_X)Z_X\rangle .
$$
由 $Z$ 的局部质量调和性及长度的双对易子即得，先乘紧中心截断亦可。对 $k=g$ 用两端平滑截断，$g=O(\lambda^3)$ 于零点，$g'=O(\lambda^2)$，长端有界。因此按混合界及 $Z=c/\lambda$ 在全空间的图范数中收敛。右端亦收敛于 $L^1(m)$，所以 (4) 成立。令 $r=e^{-\lambda/3}$，则
$$
  g^2+(g')^2=(1-r)^4\big((1-r)^2+r^2\big)
                           \le(1-r)^4(1+r+r^2)=w .
$$
故 $\|H_*^{1/2}(g(\Lambda)Z)_X\|^2\le U_X$。对 (4) 沿流分部，两边均为 $L^1(m)$ 密度的配对，测试沿流磨光后稠密。由逐纤维 Cauchy，
$$
      |\dot U_X|^2\le\varepsilon_X U_X,\qquad
                  4|\partial_t\sqrt{U_X}|^2\le\varepsilon_X .
$$
与 (2) 及 $L_{a,b}\ge\|e\|^2$ 合并得 (1)。

## 一个位置读数的导数

对 $B_X=\langle Z_X,\mu_X(1-\cos x)Z_X\rangle$，记 $B=\int B_Xdm$。若有一个 $L_{a,b}<\infty$，则
$$
      \boxed{\quad
           \dot B_X\in L^1(m),\qquad
           \int_S\frac{|\dot B_X|^2}{B_X}\,dm
                           \le\pi\|e\|^2-B .
                \quad}                                              \tag{5}
$$
导数先按沿流分布理解。由位置读数的定义，每个 $X$ 的 $B_X(p)=\langle Z_X,\mu_X(1-\cos(px))Z_X\rangle$ 对 Lebesgue 几乎处处 $p>0$ 严格正。确实若零外的位置测度为零，则其二阶矩与正长度处 $\Lambda^2$ 的定义矛盾。在任意零外非零有限测度片上，对每个 $x\ne0$，$1-\cos(px)$ 几乎处处正。由伸缩换元、Fubini 及 $m$ 不变，得到 $B_X>0$ 几乎处处。

令 $N^c=\mu(1-\cos x)Z$。在 (3) 取此位置乘子时，利用 $e=Z-2TZ$ 的正长度式，得
$$
         \Re\langle e,Q_f N^c\rangle
                 =\int(f+\dot f)B_X\,dm .
$$
在紧长度带截掉位置大端后去截断，由[循环压缩 (1)–(2)](../ward/cyclic.md)的一阶梯度控制可在角图中取极限。长度两端的去带由[质量差稿末段](phase.md#主项的严格代价)在质量图中的逼近，$Q_f$ 保持此图。于是 $B_X-\dot B_X$ 是普通 $L^1(m)$ 密度。逐纤维 $\|H_*^{1/2}N_X^c\|^2\le2B_X$ 由 02 调和波上盖，余弦与正弦两份在实部正交，故
$$
       |B_X-\dot B_X|^2\le2B_X\varepsilon_X^0 .
$$
最后用 $B_X$ 和 $\dot B_X$ 的可积性得 $\int\dot B_Xdm=0$，可用[中心平滑截断](virial.md#可积的角型)验证。上式除以 $B_X$ 积分并用 (2) 即得 (5)。

**未闭合处。** (1) 定量记录了沿流变化所需的高质量。只知 $\int\sqrt b\,dm<\infty$ 并未给出这份高质量读数的上界。(5) 也不直接推出 $\dot B_X=0$。
