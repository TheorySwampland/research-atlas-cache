# 预解式给出两份质量之间的整轴跳跃

Lacia，t16v。沿用[反向 (1)–(4)](return.md)及其实际切线与候选前提。另用 t16y [缩盘时间轴](../../../20261211-scale-rigidity/traceprobe/tiny.md)、[有限谱宽 (2)](../../../20261211-scale-rigidity/traceprobe/width.md)的输入带结论。只取普通转角和静止自旋都为零的单磁输入。质量变量 $M>0$，测度 $\nu=2\pi\rho_X$ 可以奇异。$\Phi$ 为常数列。正支 $U(r)$ 取[两侧内函数 (2)–(3)](inner.md)在这一行的限制；负质量支 $V(r)$ 是[反向稿 (1)](return.md)中 $\mathcal G_\pm$ 的收缩，负半轴按同一 $-i$ 规范。这里正负质量指 $H_0(r)-r^2$ 的两种符号，物理质量始终为正。

## 非正频率

取复函数 $h\in C_c^\infty(0,\infty)$，或其零延拓为 Schwartz 函数并在零点无限阶消失。作
$$
      f(w)=\int_0^\infty\frac{h(\lambda)}{w+\lambda}\,d\lambda ,
                \qquad w\notin(-\infty,0] .
$$
则
$$
 \boxed{\begin{aligned}
       B_f(r)={}& U(r)f(M)\Phi\\
                 &+ V(r)\mathbf1_{2M<r^2}
                         f(-M+i0\operatorname{sgn}r)\Phi ,\\
       &\operatorname{supp}\widehat B_f\subset(-\infty,0].
 \end{aligned}}                                                     \tag{1}
$$
$B_f$ 是下半面有界全纯向量的边值，正负两项在同一个实点 $r$ 正交。实轴傅里叶核为 $e^{-ipr}$。两个边值分别为
$$
       f(-M\pm i0)=\operatorname{pv}\int
                     \frac{h(\lambda)}{\lambda-M}\,d\lambda
                                        \mp i\pi h(M).              \tag{2}
$$
故从未将任意固定的 $\delta(M-\lambda)$ 与未知的物理测度相乘。常数及主值可取通常光滑代表。用质量的滑动幂，$\int (1+M)^{-2}d\nu<\infty$，而 $f$ 在闭切口两侧都至多为 $C/(1+|w|)$，由快速衰减及局部一次相减即可。

特别可取
$$
 \boxed{\quad
        f(w)=w^{-i\xi}e^{-c w^\delta-d w^{-\delta}},
        \quad \xi\in\mathbb R,\quad c,d>0,\quad 0<\delta<1/2 ,
       \quad}                                                       \tag{3}
$$
幂取主支。沿切口作 Cauchy 积分，$h(\lambda)$ 为下岸减上岸再除 $2\pi i$。两端圆弧消失，所得 $h$ 满足上述平坦条件。也允许乘其它保持两端平坦的有限个实幂的线性组合。(3) 在两岸的虚幂分别有 $e^{\pm\pi\xi}$。02 同期的非零角计算使用一个平坦窗族。

## 移动能量测试的严格指数余量

先取紧支 $h$。令 $z=x-iy,\ y>0$，以
$$
          v_z(M,E)=f(E-z^2)\Phi
$$
为物理单磁输入，$E\ge M$。当 $x\ne0$ 时 $E-z^2$ 不在负实轴；当 $x=0$ 时严格为正。作为物理向量全纯。它对实 $x$ 有连续的下半面边值 $v_x$，因为在 $E=x^2$ 的邻近亦无奇性，且 $1/E$ 在远处有足够二次可积性。具体地，平方范数的能量权为 $dE\,\nu((0,E])$，高端 $\nu((0,E])\le C E^{2\beta-1}$，$2\beta-1<1$。对 $|E|\le2(1+|z|^2)$ 用 $f$ 在整张切面两岸的有界性，对其余能量用 $1/E$，可得闭下半面上的多项式上盖。

设 $w=\sqrt{\lambda-z^2}$，$a=\Re w>0$。则
$$
     a>y,\qquad
     (a^2-y^2)(a^2+x^2)=\lambda a^2,\qquad
     \frac1{E+w^2}=\frac1w\int_0^\infty
                               e^{-wu}\cos(u\sqrt E)\,du .         \tag{4}
$$
前两式由 $a\Im w=xy$ 直接得。$\lambda$ 遍历 $\operatorname{supp}h$ 时，
$\inf(a-y)$ 的倒数至多为 $C(1+|z|+1/y)^N$，见第二式。记 $a_*$ 为 $a$ 的下确界。对 $b\ge1$ 有
$$
        \|\mathbf1_{A>b}v_z\|
          \le C(1+|z|+1/y)^N e^{-a_* b},\qquad A=2\sqrt P.          \tag{5}
$$
为说明指数恰保留，先对单个 $w$。将 (4) 的 $u$ 积分在 $b$ 前宽 $[2(1+|w|)]^{-1}$ 的一小段内光滑截断，于 $b$ 前严格消失。被切去部分的模由不分部或两次分部，分别得上述多项式乘 $e^{-ab}$ 或再除 $E$；每次微分的费用为多项式，丢失的指数至多常数。所得余项有物理二次范数上盖。保留的部分是偶的 $\sqrt E$ 函数，两维辅助平面 Fourier 支在半径小于 $b$ 处。可从 $\cos(u\sqrt E)$ 的平面余弦波支撑得到。该函数的高能端至少按 $1/E$ 衰减，乘一枚趋一、频宽足够小的辅助径向 Schwartz 窗，成为 t16y 输入的测试，再以普通二次收敛撤窗，故其 $A$ 谱至多为 $b$。积分 $\lambda$ 即得 (5)。

## 先在输出频率上磨光

实边 $r$ 和物理输入参数 $x$ 即将取成同一点。为使对角限制有据，取 $\chi\in C_c^\infty(\mathbb R)$，零点附近为一，$L\ge1$。定义
$$
   b_L(z)=\frac1{\sqrt{2\pi}}
           \int_{\mathbb R} e^{ipz}\chi(p/L)
                                    \widehat k_{v_z}(p)\,dp .
$$
这是下半面全纯向量，连续到实轴，固定 $L$ 在每条有限高闭条带上按横变量至多多项式增长。由 (5) 及反向稿 (3)，在 $y\ge1$ 还有
$$
                    \|b_L(x-iy)\|\le C(1+|z|)^N .                  \tag{6}
$$
确实负频用 $e^{py}$ 做 Cauchy，正频按宽 $(1+y)^{-1}$ 分段，每段以左端点的谱尾上盖相乘，$e^{py}$ 的段内比至多 $e$。大于一的部分按 $a_*-y>0$ 求和。该证明不需要 $L$ 随 $y$ 增长。将实边配对支在严格正频率的光滑紧窗，沿 $x$ 移线到 $x-iy$，指数压掉 (6)，故每个 $b_L$ 的实边 Fourier 支于非正半轴。

写 $\sqrt{2r}$ 取下半支，按 (1) 的逐纤维分解，在两个实参数下有代表
$$
  \begin{aligned}
     k_{v_x}(r)=\sqrt{2r}\big[&
       U(r) f(r^2+M-x^2+i0\operatorname{sgn}x)\Phi\\
           &+V(r)\mathbf1_{2M<r^2}
                    f(r^2-M-x^2+i0\operatorname{sgn}x)\Phi\big] .
  \end{aligned}                                                     \tag{7}
$$
$x=0$ 时两参数均在非负实轴。固定 $x$ 的光滑性无需由 $U,V$ 提供。对 $x$ 取一次导数，(7) 的范数仍受 $1+|x|+|r|$ 的固定多项式上盖。事实上第一项在质量大于 $2(1+|x|^2+|r|^2)$ 后按质量倒数或更快衰减，第二项本已在有界质量段。$x$ 的正负切换在零处不穿切口。各条带上因而可按同一公式在同一个 $r$ 零测集外取代表。

$b_L(x)$ 是 (7) 沿 $r$ 用 Fourier 截窗的近似单位卷积后取 $r=x$。可先在积分中把参数 $x$ 换成 $r$，范数误差至多 $C(1+|x|)^N/L$，由刚才的导数上盖。余下是真正的单变量卷积。因此在温和分布中 $b_L\to\sqrt{2r}\, B_f(r)$，此极限也只有非正频率。乘 $(2r-2i\epsilon)^{-1/2}$ 保非正频率，可直接用负频 Laplace 积分。令 $\epsilon\downarrow0$，由 $B_f$ 有界和支配收敛得 (1)。取 Poisson 延拓即得有界全纯性。

一般两端平坦的 $h$ 用紧支截断在 Schwartz 拓扑逼近。(2) 及一次相减给 $(1+M)^{-1}$ 的共同界，两端质量积分支配后在温和分布中取极限即可。

## 使用范围

若 $V$ 在该磁角行上消失，(1) 与 $U$ 的上半面性迫 $U(r)f(M)\Phi$ 为常值。由 (3) 的虚幂在有限加权测度中的 Fourier 唯一性，这批 $f$ 张成稠密，故 $U$ 在整个磁角零行恒定。t16x [零阶跳跃](../../../20261211-ising-kac-fold/mellin/jump.md)还处理了不预先令 $V$ 消失时的常数列。式 (1) 给两个实岸的相对约束，不把其中一岸单独当作下半面值，也不要求 $V$ 为等距。
