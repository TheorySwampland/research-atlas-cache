# 嵌套实空间的模轨道与全部切楔的下盖

ising-12，Lacia。固定题定三维最近邻单位键、精确临界、零场、无限体积自由态的一枚实际磁切线，沿用[质量稿](mass.md)中的 $K_X(1)=1$、增广盘 $\mathsf L$、楔实交 $\mathsf H$ 及全部候选输入。与[原格多镜](../exchange/mirror.md)及 02 的[一阶切楔](../../20261211-ising-c4-02-entropy/glide/tangent.md)不同，以下在极限的同一 Hilbert 空间上保留所有实模时间。

## 结论

置 $d\mu(y)=dy/(\pi\cosh y)$，是概率。记

$$
        A_X(y)=\int_0^{2\pi}
           K_X\left(2\sqrt{1+\sin^2(\theta/2)\cosh^2 y}\right)
                               \frac{d\theta}{2\pi}.
$$

则有

$$
 \boxed{\quad
    \gamma(X)\ \ge\ q_{\mathsf H}\ \ge\
       \frac{K_X(2)^2}{(\int\sqrt{A_X(y)}\,d\mu(y))^2}
       \ \ge\ c_* K_X(2),\qquad c_*>\tfrac32 .
       \quad}                                                       \tag{1}
$$

$c_*$ 是下文给出的绝对常数。由[原格半径夹逼 (2)](radius.md#固定切线上的夹逼)，沿任何实现 $X$ 的整数列，

$$
           \liminf_R\frac{\operatorname{tr}
             (\sqrt{\rho_R}\,S\sqrt{\rho_R}\,S)}{G(2Re_0)}
                                       \ge c_* .
$$

这里沿列取整半径的归一与 (1) 相差 $K_X(2)$。然而真正的目标分母是 $G(Re_0)$。质量稿的上盖说明 (1) 的楔实交仍不足。

## 模轨道距离的精确等式

本节与 Ising 无关。取同一复 Hilbert 空间中的两个标准实空间 $V\subset W$。对 $v\in V$ 和 $L=V,W$，置

$$
     w_L(v;y)=\Delta_L^{1/4+i y/(2\pi)}v,\qquad
                     Q_L(v)=\|w_L(v;0)\|^2 .
$$

每个 $w_L(v;y)$ 的模与 $y$ 无关。则

$$
     \boxed{\quad
       Q_V(v)-Q_W(v)
          =\int_{\mathbb R}\|w_V(v;y)-w_W(v;y)\|^2\,d\mu(y) .
            \quad}                                                  \tag{2}
$$

等价地，在以实部为内积的 $L^2(\mu;\mathcal H)$ 中，$w_V(v)$ 与 $w_W(v)$ 的内积恰为 $Q_W(v)$。特别在任意嵌套链上，沿同一实向量得到的轨道差两两实正交。需保留同一个 $v$，且最小实空间包含 $v$。

证明。用[质量稿的图投影公式](mass.md#方向与端点)，令 $R_{L,c}=(1+c\Delta_L)^{-1}$。$\Pi_{L,c}(v,0)$ 的两槽还原共轭记号后是

$$
         R_{L,c}v,\qquad S_L R_{L,c}v=(1-R_{L,1/c})v .
$$

这里 $S_L=J_L\Delta_L^{1/2}$，用 $S_L v=v$ 且 $J_L\Delta_LJ_L=\Delta_L^{-1}$。对嵌套图用勾股，在第二槽令 $c\mapsto1/c$，得

$$
      Q_V(v)-Q_W(v)
       =\frac2\pi\int_0^\infty
              c^{-3/2}\|(R_{V,c}-R_{W,c})v\|^2\,dc .
$$

令 $u=\log c,\ h(u)=e^{3u/4}/(1+e^u)$，则

$$
           c^{-1/4}(1-R_{L,c})v
                     =h(u+\log\Delta_L)\Delta_L^{1/4}v .
$$

取 Fourier 变换 $\widehat h(s)=\int e^{-isu}h(u)du$，Beta 积分给
$\widehat h(s)=\pi/\sin(\pi(3/4-is))$，$|\widehat h(s)|^2=2\pi^2/\cosh(2\pi s)$。由谱演算与向量 Plancherel，先限于紧谱带再取二次极限，右端为

$$
        \frac2\pi\frac1{2\pi}\int_{\mathbb R}
            \frac{2\pi^2}{\cosh(2\pi s)}
            \|(\Delta_V^{1/4+is}-\Delta_W^{1/4+is})v\|^2\,ds.
$$

取 $y=2\pi s$ 即 (2)。整条论证没有使用 $V,W$ 两个模算子对易。

## 实际磁点的极限

由[质量稿](mass.md)，$\Delta_{\mathsf H}^{1/4}v_\epsilon$ 在面窗缩至中心时有强极限，故 $w_{\mathsf H}(v_\epsilon;y)$ 在 $y$ 上一致强收敛，记极限为 $w_{\mathsf H}(y)$。固定单位空间方向 $n$，取楔 $W_{n,s}=\{n\cdot x+|t|<s\}$，$s>1$。$\mathsf H$ 在相应的标准实空间内。同样可取该楔的点极限 $w_{n,s}(y)$。

为核实楔侧公式，楔模群绕棱推进。沿 $n$ 的坐标记 $x_\parallel$，楔的正向空间坐标为 $s-x_\parallel$。复推进角 $i\pi/2$ 将原点送到时间 $is$、空间 $sn$ 的点。按模参数的共同方向取 $\pm$，于是

$$
             w_{n,s}(y)
            =\Psi\left(is\cosh y,\ sn\pm i s n\sinh y\right).       \tag{3}
$$

$\Psi$ 是未来管内磁点波。可先从严格内含的零时面窗出发，沿虚角 $0<\lambda\le\pi/2$ 时每一点的虚时间为 $(s-x_\parallel)\sin\lambda>0$，实空间坐标为 $s-(s-x_\parallel)\cos\lambda$，横向不变。先配楔模生成元紧谱窗从实推进延到复角，或用 02 [切楔复推进](../../20261211-ising-c4-02-entropy/glide/edgeweight.md#正端的分数矩)的同一延拓。为避免在实点边界使用解析向量，可将原面窗先向正虚时移小量 $\eta$，复推进后的虚时间为 $\eta\cos\lambda+(s-x_\parallel)\sin\lambda$，在整个角段严格为正。到 $\pi/2$ 后令 $\eta\downarrow0$，左侧用闭性，右侧仍在开管内，随后缩面窗。加上实推进即得 (3)。楔推进方向的符号对下文没有影响。

在 (2) 取 $V=\mathsf H,\ W=W_{n,s}$ 的实空间。先去窗，再令 $s\downarrow1$，(3) 的点波逐点强收敛，模平方 $K_X(2s)$ 有界。写 $w_n=w_{n,1}$，得

$$
     \int \Re\langle w_{\mathsf H}(y),w_n(y)\rangle\,d\mu(y)
                         =K_X(2).
$$

两方向 $n,m$ 夹角为 $\theta$。由真空二点的 Lorentz 管延拓，(3) 的两点内积为 $K_X(2\sqrt{1+\sin^2(\theta/2)\cosh^2y})$。确实复空间差为 $n-m\pm i(n+m)\sinh y$，实虚部正交，加入两份虚时间和的平方 $4\cosh^2 y$ 得 $4+4\sin^2(\theta/2)\cosh^2 y$。可在每一质量壳上先对实空间差和纯虚时间差用欧氏旋转，再在管内解析延拓，沿上述路径所取平方根恒为正。故 $w_n(y)$ 对方向均匀平均后的模平方为 $A_X(y)$。先平均配对，再逐 $y$ 用 Cauchy，得到

$$
        K_X(2)\le \sqrt{q_{\mathsf H}}
                             \int\sqrt{A_X(y)}\,d\mu(y).
$$

## 显式几何常数

由质量表示，$K_X(2r)\le K_X(2)/r$ 对 $r\ge1$ 成立。Jensen 后以 $\sin\alpha=\operatorname{sech}y,\ \alpha=2\arctan e^y$ 换元，$\varphi=\theta/2$，得到

$$
 \begin{aligned}
     \frac{(\int\sqrt{A_X}\,d\mu)^2}{K_X(2)}
       &\le\frac1{\pi^2}\int_0^\pi\int_0^\pi
             \frac{\sin\alpha}{\sqrt{\sin^2\alpha+\sin^2\varphi}}
                               \,d\alpha\,d\varphi\\
       &=1-\frac4{\pi^2}\int_0^{\pi/2}\arctan(\sin\varphi)\,d\varphi
        =1-\frac4{\pi^2}\int_0^{\operatorname{arsinh}1}
                                      \frac{t}{\sinh t}\,dt
         =:c_*^{-1} .
 \end{aligned}
$$

第一次用 $\cos\alpha$ 积分。第二次在反正切里加参数 $u\in[0,1]$，关于 $u$ 的导数积分为 $\operatorname{arsinh}u/(u\sqrt{1+u^2})$，再用 $u=\sinh t$。在 $\sinh(7/8)$ 幂级数中单列一次项，其余相邻比至多 $(7/8)^2/20$，故
$\sinh(7/8)\le 7/8+(7/8)^3/[6(1-(7/8)^2/20)]<1$。于是 $\operatorname{arsinh}1>7/8$。对 $0<t\le7/8$，从一次项起用相邻比 $\le t^2/6$，得到 $t/\sinh t\ge1-t^2/6$。所以积分严格大于 $7/8-(7/8)^3/18>5/6>\pi^2/12$，得 $c_*>3/2$。

## 与逐质量上盖对照

(1) 只给严格改善，因同一公式在 $\mathsf H$ 已成立，故无法跨越[逐质量上盖](mass.md#结论)。要从 (2) 补足实际阈值，需用真实盘独有的向量或实际局域性。若把 $V=\mathsf L$，$W=\mathsf H$ 代入 (2) 并去窗，则[图损失 (3)](mass.md#必须保留的图损失) 的常数正是两份模轨道在上述加权空间中的距离平方。
