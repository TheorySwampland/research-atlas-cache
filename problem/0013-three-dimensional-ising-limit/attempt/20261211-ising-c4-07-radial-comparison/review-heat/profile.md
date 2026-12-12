# 二次位置第一谱点的传递公式

采用[第一谱点 (1)–(4)](ground.md)及其输入。固定一条实际切线。记 $Q=L_{|y|^2}$ 的型为 $\int |y|^2|Dv|^2 d\mu$，$B_r=rA+Q/r$，$B_1=A^\circ$。取共用最大加权型域，非真空谱底为 $\lambda_r$。令 $v_r$ 为 $h_r$ 在 $\lambda_r$ 本征空间的正归一投影，即投影除以其二次范数。它在水平转动下不变，且随翻号变号。$D v_r\ge0$。这一选择不需第一谱点为单根。由[换元](clock.md)，$\lambda_r=\lambda_{X_{[r]}}$。

## 不同半径

取 $r\ne s$，$K(r,s)=\langle v_r,v_s\rangle$。有精确式

$$
 \boxed{\begin{aligned}
     \langle D v_r,D v_s\rangle
             &= \frac{s\lambda_s-r\lambda_r}{s^2-r^2}\ K(r,s),\\
     \langle |y|D v_r,|y|D v_s\rangle
             &=rs\frac{s\lambda_r-r\lambda_s}{s^2-r^2}\ K(r,s).
 \end{aligned}}                                                     \tag{1}
$$

在两本征方程中互测，解二元线性系统即可。$K(r,s)\ge0$ 由两非负梯度在各自真面预测上的配对和物理半群积分得到，也可从 FKG 得到。$r\lambda_r$ 作为 $r^2$ 的函数单调且凹，因为它是单位中心化向量上 $r^2 A+Q$ 的型下确界。$\lambda_r/r$ 单调非增。因此 $\lambda_r$ 局部 Lipschitz，几乎处处有

$$
           \frac{d}{d\log r}\lambda_r=
                        2r\|D v_r\|^2-\lambda_r .
$$

在可导点以本征向量试探邻近的两个型，得到相同的导数。这里没有假设本征向量随参数可微。两份单调性不足以得到 $\lambda_r$ 自身单调。

## 水平动量的指数界

对任一单位第一本征向量 $v$，在半径 $r$、中心为零时，记 $\Phi$ 为 $Dv$ 在[谱下盖稿](gap.md)中的酉 Fourier 变换。对任意有界实 Lipschitz 乘子 $m(p)$ 有

$$
    \mathfrak a^{r+|y|^2/r}(m(\mathbf P)v)
                  -\lambda_r\|m(\mathbf P)v\|^2
            =\frac1r\int |\nabla m|^2\|\Phi\|^2\,d^2p .           \tag{2}
$$

$\mathbf P$ 的符号取与该 Fourier 变换相容。梯度的平移交织使两次乘法分别对应 $m\Phi,m^2\Phi$，都在 $H^1$。将本征方程与 $m(\mathbf P)^2 v$ 配对，再展开 $m\Phi$ 的位置二次能量即证。对任意 $0<\theta<1$，

$$
 \int e^{2r\theta|p|}
          [r\|\Phi(p)\|^2+r^{-1}\|\nabla\Phi(p)\|^2]\,d^2p
                  +\|e^{r\theta|\mathbf P|}v\|^2\le C_\theta .     \tag{3}
$$

按换元只证 $r=1$。取 $m=\exp(\theta\min(|p|,N))$，由 (2) 得
$$
         (1-\theta^2)\|m\Phi\|^2+\|\nabla(m\Phi)\|^2
                             \le\lambda_1\|m(\mathbf P)v\|^2 .
$$
在 $|p|\ge L$ 用前向谱锥，右边该段至多 $C L^{-1}\|m\Phi\|^2$，$L$ 固定足够大即可吸收。低频费用独立于 $N$。按乘积法则控制 $m\nabla\Phi$，再送 $N\to\infty$。故水平平移在 $|\Im x|<r$ 的管中有型范数解析延拓，绝无须先证 $v$ 在正高度有局部实现。

## 对真面磁窗的两个初值

令 $F_r(t;f)=\langle v_r,P_t\xi(f)\rangle$，$f$ 为光滑紧支面窗，$t\ge0$。记 $w_r(x)=r^2+|x|^2$、$\mathcal B f=-\operatorname{div}(xf)$。采用 t13v [逐槽强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)、[磁速度 (1)–(3)](../../20261211-ising-kac-fold/generator/velocity.md)，速度算子写作 $V(f)$。有

$$
 \boxed{\begin{aligned}
    \partial_t F_r(0+;w_r f)
        &=-r\lambda_r F_r(0;f),\\
    \partial_t^2 F_r(0+;w_r f)
        &=r^2\lambda_r^2 F_r(0;f/w_r)
                   +2F_r(0;\mathcal B f)+2\langle v_r,V(f)\rangle .
 \end{aligned}}                                                     \tag{4}
$$

第二行指右导函数的单边差商。磁点预测记为 $u_t^x$。按[仿射刚体通量](../../20261211-ising-kac-fold/generator/loss.md)，

$$
     L_{y_i}u_t^x=x_i A u_t^x+t\partial_{x_i}u_t^x .
$$

在 $|y|^2=|y-x|^2+2x\cdot y-|x|^2$ 代入，乘 $f$ 积分，再用 $r B_r$ 的本征方程得

$$
 \begin{aligned}
   r\lambda_r F_r(t;f)
       &=-\partial_t F_r(t;w_r f)+2t F_r(t;\mathcal B f)
                                     +\langle v_r,C_t(f)\rangle,\\
       C_t(f)&=\int f(x) L_{|y-x|^2}u_t^x\,d^2x .
 \end{aligned}                                                     \tag{5}
$$

说明为何本征向量只在最大加权域仍足够。先在紧支截断的光滑权上按[局部变速](speed.md)的型表示相乘。再撤截断，右边的型配对由二次位置能量与 Cauchy 收敛，正高度磁点端由强入口稿及其引用的[磁点通量尾 (7)](../../20261211-ising-c4-03-even-channel/plane/strong.md)在二次空间收敛。固定 $t>0$，这些费用在水平紧支内一致。故 (5) 不要求 $v_r$ 是预测域的加权型极限。

按强入口 $C_t(f)/(2t)\to V(f)$ 和面迹强连续性，(5) 先给导数的右极限，继而得第一行。再用 $f/w_r$ 版本的第一行取差商，得 (4) 第二行。特别第一行是第一模态与磁迹相关的 Robin 条件，不包含磁场维数参数。

## 与尺度判据的距离

取 $r=t$，将同一 $t$ 固定后再用 (5) 向中心作单位点窗逼近，等价于

$$
  2\langle v_r, L_{|y|^2}u_r^0/(2r)\rangle
        =\lambda_r\langle v_r,u_r^0\rangle
                                  - r\langle v_r,A u_r^0\rangle .
$$

若 $u_r^0$ 全部落在相应的第一本征空间，则[正高度磁点判据](../../20261211-scale-rigidity/lacunary/pole.md)及其上游推得尺度律。这里只对 $v_r$ 配对得式，(1) 的不同半径公式及 (3) 的水平解析性尚未排除磁点在其它谱段也有非零投影。
