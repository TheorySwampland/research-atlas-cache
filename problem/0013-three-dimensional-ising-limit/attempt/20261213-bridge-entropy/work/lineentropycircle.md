# 三维临界固定端上磁性圆线的严格 g 定理与有限强场常数

## 1　结果

取任一实际固定切线 $Q$，$G_Q(x)=|x|^{-2d}$，$1/2<d<3/4$，$p=1-d$。采用[磁线整函数](lineentropyfield.md)、[两弧总量 (1)–(3)](lineentropysum.md)和[固定端共形提升](radialnull.md)所用的分离磁点 Möbius 协变及其候选前提。以下为纸面候选。这里是一维磁性缺陷，不预先把它看成有普通概率密度的圆线场。记 $z(\theta)=(\cos\theta,\sin\theta,0)$，弧长测度为 $d\theta$。对光滑实函数 $f$，定义圆线对数配分的有限部分
$$
 \begin{split}
   \mathcal P(f)&=\log Z_Q(z_*(f\,d\theta))+\tfrac12 K(f,f),\\
   K(f,f)&=\lim_{\varepsilon\downarrow0}
       \left\{
        \int_{|\theta-\psi|_{\mathbb S^1}>\varepsilon}
               \frac{ f(\theta)f(\psi)}{|z(\theta)-z(\psi)|^{2d}}
                   d\theta\,d\psi
        -\frac{2\varepsilon^{1-2d}}{2d-1}\int f^2 d\theta\right\}.
 \end{split}                                                       \tag{1}
$$
差在近对角由 $O(|\theta-\psi|^{1-2d})$ 可积。取
$$
       H(R)=\mathcal P(R^p\mathbf1),\qquad D=R\partial_R,\qquad
       \log g(R)=(1-D)H(R).
$$
由固定端伸缩，$H(R)$ 是半径 $R$ 的圆上线密度一的有限部分。$C_t$ 表两弧稿的均匀正场 $t$ 的协方差测度。

**定理。** 对任意 $R>0$，
$$
 \boxed{\quad
    -D\log g(R)=p^2 R^{2p}
       \int(1-\cos(\theta-\psi))\, C_{R^p}(d\theta\,d\psi)>0 .
     \quad}                                                        \tag{2}
$$
存在有限正常数 $B_Q,c_Q$ 使
$$
 \boxed{\begin{aligned}
       &g(0+)=1,\qquad g(+\infty)=e^{-B_Q},\\
       &B_Q=p\int_0^\infty t\,dt
                 \int(1-\cos(\theta-\psi))\,C_t(d\theta\,d\psi),\\
       &H(R)=-c_Q R-B_Q+o(1),\qquad
           DH(R)=-c_Q R+o(1)\qquad(R\to\infty).
 \end{aligned}}                                                     \tag{3}
$$
$B_Q$ 不受有限线张力项 $H\mapsto H+aR$ 的影响，但 (1) 已经选定 $c_Q$ 的约定。$\log g$ 在 $R$ 趋于零时从零开始严格下降，且下降总量有限，未假定大圆上已有共形缺陷极限。$\log g$ 是由配分与伸缩导数组成的缺陷熵。

## 2　有限部分的换元

取保持圆的 Möbius 变换 $\phi$，在圆周上的长度倍率为 $\lambda(\theta)>0$。对于 $\phi$ 的极点不在圆上的情形，
$$
          \mathcal P(f)=\mathcal P\big((f\circ\phi)\lambda^p\big).
                                                                    \tag{4}
$$
先对 $\log Z_Q$，在小剂量用[磁线稿 (3)](lineentropyfield.md)的分离累积核和共形协变，作普通换元。四阶以上绝对可积；二阶整个扣掉。整函数恒等式及实轴正性推广到任意实剂量。

对 $K$ 使用
$$
   |z(\phi(\theta))-z(\phi(\psi))|
    =\sqrt{\lambda(\theta)\lambda(\psi)}\,|z(\theta)-z(\psi)|.
$$
原截断换元后在固定 $\theta$ 的两侧为 $\varepsilon/\lambda(\theta)+O(\varepsilon^2)$，误差为 $O(\varepsilon^{2-2d})$。新局部发散项含 $\lambda^{2p}\lambda^{2d-1}=\lambda$，与原扣项换元完全相同。将阈值复原到 $\varepsilon$ 即得 (4)。没有把发散的二点本身当成圆上的协方差。

## 3　一阶球谐的 Ward 方程

记 $z_1=\cos\theta,z_2=\sin\theta$。可取保持圆的共形一参数变换，长度倍率为 $(\cosh a+z_i\sinh a)^{-1}$。例如圆周上用 $\tan(\theta/2)\mapsto e^{-a}\tan(\theta/2)$，由立体投影伸缩再逆投影得到，第二项通过旋转获得。置 $t=R^p$。对 (4) 以常数源 $t$ 在 $a=0$ 作两次微分，
$$
    0=p^2 t^2\mathcal P''(t)[z_i,z_i]
            +p t\,\mathcal P'(t)[(p+1)z_i^2-1] .
$$
微分按光滑源方向进行，由整函数的一致上盖和 (1) 连续二次型成立。将两项相加并用 $z_1^2+z_2^2=1$ 得
$$
     D(D-1)H
         =p^2 t^2\left(\mathcal P''(t)[1,1]
                    -\sum_{i=1}^2\mathcal P''(t)[z_i,z_i]\right).
$$
差的接触部分正好相消，$K$ 的有限部分留下权 $1-z(\theta)\cdot z(\psi)$。[两弧总量第 1 节](lineentropysum.md)对校正 Hessian 也允许同样的配对。得 (2)，严格性由任意一对互离开弧的严格正协方差得到。

## 4　控制强场尾与线张力

$R\downarrow0$ 时 $H,DH=O(R^{2p})$。按 $dR/R=dt/(pt)$ 积分 (2)，用[两弧总量 (2)](lineentropysum.md)的 $\lambda=2$ 情形得 (3) 前两行。于是
$$
             (H(R)/R)'=-\log g(R)/R^2 .
$$
右边在无穷远可积，$H(R)/R$ 有有限极限，记作 $-c_Q$。对该式从 $R$ 至无穷积分即得 (3) 末行，包括对数导数的余项。

说明 $c_Q$ 严格正。在 (2) 的两侧除以 $t^2$ 并送 $t\downarrow0$，用 (1) 和[磁线稿 (4)](lineentropyfield.md)得
$$
       p(2p-1)K(1,1)=p^2\int (1-\cos(\theta-\psi))
                              |z(\theta)-z(\psi)|^{-2d}d\theta\,d\psi>0 .
$$
故 $K(1,1)<0$。在半径 $R$ 的实圆上，把圆分为 $\asymp R$ 条长度在 $[\delta,2\delta]$ 的弧，$\delta>0$ 充分小。对非负源，[格上 GHS](lineentropysum.md)给跨两组源的对数配分增量至多其真空协方差，扣完整二次型后即 $\log Z_Q$ 对和次可加，允许相接。也可对格上联合表沿两正剂量积分再传极限。故 $H(R)$ 至多是这些单弧 $\log Z_Q$ 的和。

单弧拉伸至长度一，剂量为 $\delta'^p$，$\delta'\in[\delta,2\delta]$。在长度一的直弧上，零源四累积量的积分严格负。确实分离四点非正由 Lebowitz。把其中两点靠拢而其余互离，按[磁点近对 (3)](quartic.md)所用的热余幂，极限为两份负的交叉二点乘积之和。亦可直接以固定端的热首能量 $>2d$ 作近对展开。由连续性在直线有一块严格负区域。大 $R$ 时归一小弧趋于直弧，[磁线稿](lineentropyfield.md)的系数收敛及一致整函数上盖，给小固定 $\delta$ 时每条弧 $\log Z_Q\le-c\delta^{4p}$。所以 $c_Q>0$。

[直线压力](lineentropypressure.md)将 $c_Q$ 与真实原格线张力相接。此处的单调性是固定体理论上的缺陷方向，尚未给出在所有移动体切线上连续且只随体 RG 严格变化的函数。

