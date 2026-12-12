# 横相位再加根号频率纵移的二阶偏移

采用[横相位 (1)–(6)](intercept.md)的实际切线、光轴和候选前提。继续只用普通强收敛，不交换质量和长度投影。记
$$
   z=\sqrt b,\quad x=k/(2\sqrt b),\quad u=M/(2\sqrt b),\quad
   \rho=u/z,\quad D_x=-i\partial_x,\qquad
      \mathcal O=\mathbf1_{\{0<\rho<1\}}\mathcal H .
$$
对实 $\zeta,\ell$，置
$$
           U_t=\exp(i t x+i\zeta\sqrt t\, z),\qquad
           R_t=U_t^*\mathbf1_{\{2Z\le t+\ell\}}U_t .
$$

## 结论

令
$$
     B_+=D_x+\frac{\zeta^2}{2(1-\rho^2)},\qquad
     B_-=D_x+\frac{\zeta^2}{2(1+3\rho^2)} .
$$
两者在 $\mathcal O$ 上由强交换演算定义。则
$$
  \boxed{\quad
        R_t v\to v\quad(v\in\mathcal O,\ B_+\le\ell),\qquad
        R_t v\to0\quad(v\in\mathcal O,\ B_->\ell).
    \quad}                                                         \tag{1}
$$
若另外有 02 [内部质量速度 (3)][speed]的平方质量版本，即对一切有界连续函数 $f$，
$$
          e^{-iT M^2} f(\Lambda/|T|) e^{iT M^2}
                          \longrightarrow f(2M)
                   \quad\text{强，}\quad |T|\to\infty,              \tag{2}
$$
则
$$
   \boxed{\qquad
          R_t v\longrightarrow \mathbf1_{\{B_+\le\ell\}} v
                                      \quad(v\in\mathcal O).
      \qquad}                                                      \tag{3}
$$
在所引 02 工作稿中，整未来锥真空标准性可给 (2)。此处没有在一般切线上证明标准性或 (2)。$\zeta=0$ 时 (1) 已是无附加条件的[横相位 (1)](intercept.md)。

## 上端的二阶代价

沿用横相位稿的 $A,B$ 和 $(\tau,s)$。将该稿的微小零旋转 $\zeta'/t$ 换成 $\zeta'/t-\zeta/\sqrt t$，$\zeta'$ 留在固定紧集供两波分离。对 $\gamma=\theta/2$，$d=\sin\gamma,\ c=\cos\gamma$，需要上盖
$$
      A|c|+B|d|+(t+s)
           \sqrt{(c+(\zeta/\sqrt t-\zeta'/t)d)^2+\tau^2 d^2}.
$$
最大处 $|d|=O(t^{-1/2})$。确实根式至多 $1-c_0 d^2+C |d|/\sqrt t$，可与 $d=0$ 比。写 $d=y/\sqrt t$，$\gamma$ 选在 $[-\pi/2,\pi/2]$，上式于是至多
$$
     t+s+A+\zeta y-\tfrac12(1-\tau^2)y^2+O(t^{-1/2})
        \le t+s+A+\frac{\zeta^2}{2(1-\tau^2)}+O(t^{-1/2}).
                                                                    \tag{4}
$$
所有估计在固定参数紧段上一致，尤其 $\tau$ 远离一。

在驻相积分中，$x$ 的替换为 $x+\zeta z/\sqrt t-\zeta' z/t$。对固定 $z,x\ne0$，当 $t$ 足够大，符号不变，故横相位稿 (3) 的两项只须把 $e^{itx},e^{-itx}$ 换成 $U_t,U_t^*$。支配仍为该稿的 $C/\sqrt b$，因为振荡积分估计对全部替换值一致。用 $\zeta'$ 分离出第一项，得到该稿 (4)–(5) 的相同结论，只需把谱预算换为
$$
     A+\sup\operatorname{supp}g
               +\sup_{\tau\in\operatorname{supp}w}
                     \frac{\zeta^2}{2(1-\tau^2)}<\ell .
$$
这里 $g$ 为 $s$ 窗，$w$ 为 $\tau$ 窗。按 $\rho$ 的小区间分块，逐段以相应的严格上盖使用该稿 (6) 和正半幂的稠密性，即得 $B_+<\ell$ 子空间上的强趋一。可先在 $(\rho,D_x)$ 平面用严格包含在该开区的小矩形，再由可数并稠密。$B_+$ 没有原子，因为 $D_x$ 取普通 Lebesgue 谱且与内部及纵动量分开。得 (1) 第一式。

## 转动一根检验轴

取任一实 $\xi$，把输入整体转过角 $2\theta,\ \theta=\xi/\sqrt t$，用旋转不变的 $Z$，再用单轴 $2\sqrt Q$ 下盖。选择转向使原动量在新坐标的表达为
$$
 \begin{aligned}
      z'&=\big((z\cos\theta+x\sin\theta)^2+
                            u^2\sin^2\theta\big)^{1/2},\\
      x'&=\frac{(z\cos\theta+x\sin\theta)(-z\sin\theta+x\cos\theta)
                            +u^2\sin\theta\cos\theta}{z'} .
 \end{aligned}
$$
这是把两实行 $(z,0),(x,u)$ 旋转后取首行长度和次行在首行方向的投影。两行的 Gram 矩阵为 $\left(\begin{smallmatrix}b&k/2\\ k/2&a\end{smallmatrix}\right)$，所以确为物理旋转。输入波去相位后的转动以强连续趋恒等，含静止自旋标架在内。按每个固定 $z>0,x,M$ 展开，
$$
   z'=z+\theta x+O(\theta^2),\qquad
   x'=x+\theta(u^2/z-z)-\tfrac12\theta^2 x(1+3\rho^2)+O(\theta^3).
$$
故对任一固定输入，转后波在普通范数中与
$$
     e^{itx}e^{i\sqrt t G}e^{i L x}v,\qquad
      G=(\zeta-\xi)z+\xi M^2/(4z^3),\qquad
      L=\zeta\xi-\tfrac12(1+3\rho^2)\xi^2
                                                                    \tag{5}
$$
之差趋零，由模为一及支配收敛。单轴式 $2\sqrt Q\ge|D_x|$ 的两边还强交换。丢去内部项并只用 $D_x\le t+\ell$，由 (5) 得
$$
              \limsup_{t\to\infty}\|R_t v\|
                          \le\|\mathbf1_{\{D_x+L\le\ell\}}v\| .
$$
对 $\xi$ 取最优值需在联合谱上分块。对每个有理 $\xi$，$D_x+L>\ell$ 的子空间在趋零空间中。全部这些子空间的闭张成恰是 $B_->\ell$，因 $L$ 的上确界为 $\zeta^2/(2(1+3\rho^2))$。证 (1) 第二式。

## 保留内部项

取 $\xi\ne0$。在 (5) 中，先共轭去掉 $e^{itx}e^{i\sqrt t G}$。在 $\{2\sqrt Q\le t+\ell\}$ 的平方不等式中减 $t^2$ 并除 $2t$，所得谱投影为
$$
    \mathbf1\left\{
        D_x+\frac{D_x^2}{2t}+\frac{2b}{t}e^{-i\sqrt t G}\Lambda^2
                       e^{i\sqrt t G}
                  \le \ell+\frac{\ell^2}{2t}\right\}.
$$
按 $b$ 和 $D_x$ 的联合分解，每份内部项在 (2) 下强预解趋于
$$
             \frac{2b\xi^2}{16z^6}(2M)^2=2\rho^2\xi^2 .
$$
可以先用任一有界连续函数在每个固定 $b,D_x$ 上取极限，再用支配收敛合并。极限的完整和有无原子的 $D_x$，故可用所示变动门槛。此后才以 $e^{i L x}$ 共轭，得到
$$
       \limsup_{t\to\infty}\|R_t v\|
                \le \|\mathbf1_{\{D_x+L+2\rho^2\xi^2\le\ell\}}v\| .
$$
这里 $L$ 与 $\Lambda$ 未作任何交换。将 $\xi=0$ 的原式一并使用，在有理数上取上确界，
$$
      \sup_\xi (L+2\rho^2\xi^2)
                =\sup_\xi\big(\zeta\xi-(1-\rho^2)\xi^2/2\big)
                =\frac{\zeta^2}{2(1-\rho^2)} .
$$
在 $\mathcal O$ 内按同一谱分块即得 (3)。

[speed]: ../../20261211-ising-c4-02-entropy/ray/speed.md
