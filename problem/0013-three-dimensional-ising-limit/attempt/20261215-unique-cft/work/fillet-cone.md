# 从截锥高度到角平均与平移公式

对[两个盘 (6)][two]满足的同一枚实际切线，只需一次圆周平均即可得到[截锥 (A)][cap]。下文也给出[菱形模平移 (1)][diamond]末步的纯代数证明。先保留下顶方向、域、模期望的共同前件。尚未从原格推出这些前件。

## 固定截断的圆周平均

设 $\lambda$ 为圆周均匀概率，$z(\theta)=(1+\cos\theta)/2$。定义

$$
              z_\epsilon(\theta)=\epsilon+(1-\epsilon)z(\theta),
                       \qquad 0<\epsilon\le1 .
$$

取任意有限测度 $\mu$ 和可测函数 $s:V\to(0,\infty)$、$\phi:V\to\mathbb R$。则对每个 $t>0$，

$$
 \int\mu\{v:s(v)\le z_\epsilon(\theta-\phi(v))/t\}\,d\lambda(\theta)
  =\int\mu\{v:s(v)\le z_\epsilon(\theta)/t\}\,d\lambda(\theta).       \tag{1}
$$

由 Tonelli 先固定 $v$，两侧内积分相等是圆周旋转不变性。也可直接在单位向量上写 $(1+n\cdot m(v))/2$，这时无需选可测角度，只需每个固定 $m$ 都能旋到第一基向量。等式不要求测度对斜曲线无原子。

把下顶固定在 $T e_0$，按 $+--$ 度规。设 $t>10\rho$，$n\in\mathbb S^1$，$\beta\ge0$，

$$
 \begin{aligned}
 q_{\beta,n}&=t e^\beta(\cosh\beta,\sinh\beta\, n),\\
 k_{\beta,n}&=q_{\beta,n}/(q_{\beta,n},q_{\beta,n})
               =\frac1{2t}(1+\epsilon,(1-\epsilon)n),
                            \qquad\epsilon=e^{-2\beta}.
 \end{aligned}                                                       \tag{2}
$$

记 $H(q)$ 为该下顶、上顶相对坐标 $q$ 的菱形模生成元在固定向量上的期望，$L(T,a)=H(ae_0)$。所有这些菱形都含竖直高度为 $t$ 的菱形。用[两个盘 (6)][two]的轮廓，按光轴选取 $m(y)\in\mathbb S^1$ 使

$$
 \frac{Q_{k_{\beta,n}}(y)}{1+y^2}
   =\frac1t\left[\epsilon+(1-\epsilon)\frac{1+n\cdot m(y)}2\right].
$$

例如 $k_v=k^0+k^1,\ k_s=k^0-k^1,\ k_x=k^2$ 时可取 $m(y)=((1-y^2),-2y)/(1+y^2)$。这里 $k^2$ 表第二个空间坐标。

固定 $\epsilon$ 后选择 $0<c_0<\epsilon/t$。把该稿高度测度 $\nu(dy\,du)$ **先限制**于

$$
                      c_0<u\le(1+y^2)/t .
$$

所得 $\mu$ 有限，恰由 $H(c_0\text{ 的常轮廓})-L(T,t)$ 给出。取 $s(y,u)=u/(1+y^2)$，则 (1) 同时适用于所有当前的阈值。共同截距相消，得到

$$
 \boxed{
  \int_{\mathbb S^1} H(q_{\beta,n})\,d\lambda(n)
       =\int_0^{2\pi} L(T,t/z_\epsilon(\theta))\frac{d\theta}{2\pi}.
 }                                                                  \tag{3}
$$

这个论证没有要求 $c_0\downarrow0$ 时的总测度有限。特别不能在这一阶段使用整个未来锥已经标准的结论。

## 去掉截断

令 $\beta\uparrow\infty$。在沿 $n$ 的光坐标，$q_{\beta,n}$ 的两个分量是 $t$ 与 $t e^{2\beta}$。相应菱形递增穷尽 $C^+_n(T,t)$。具体地，对任一位于该截锥内部的点，其第一光分量严格小于 $t$，故未来顶减该点的闵氏平方最终严格为正，时间分量也为正。由[共同域和嵌套收敛][domain]得相应模期望收敛。左边减去 $L(T,t)$ 后非负单调，其极限有限可由包含于同一方向的楔及楔模公式给出，或直接用[截锥 (2)][cap]。

右边 $t/z_\epsilon(\theta)$ 单调增至 $t/z(\theta)$，在 $z=0$ 的单点上任意赋值不影响积分。竖直菱形由内穷尽，减去同一常数后用单调收敛。圆周上 $z$ 的像测度为 $dx/(\pi\sqrt{x(1-x)})$，在两个半圆上分别换元即得。故

$$
 \int_{\mathbb S^1}\langle \xi,K(C_n^+(T,t))\xi\rangle\,d\lambda(n)
       =\int_0^1 L(T,t/x)\frac{dx}{\pi\sqrt{x(1-x)}}.              \tag{4}
$$

对时间反射下的测试作同样论证，右边换成 $L(T-t/x,t/x)$。这就是[截锥 (A)][cap]的两式。因而只要已有高度表示，用到的[双曲均值][mean]、波方程的分布变换及能量唯一性均可跳过。后面的两端 Abel 引理仍是另一项输入。

## 有限差分代替分布微分

下面的命题在任意实向量空间 $V,W$ 上成立。设 $C\subset V$ 满足

$$
   \forall E\subset V\text{ 有限},\quad
                \exists z\in V,\quad z+E\subset C .                \tag{5}
$$

若 $C$ 是时间方向的一个开锥中充分长的向量，取 $z=T e_0$，由每个固定 $a$ 都有 $e_0+a/T\to e_0$ 即得 (5)。假设 $L:V\times V\to W$ 关于第一变量线性，并满足

$$
                          L(a,x+a)=L(a,x)\quad(a\in C).            \tag{6}
$$

则 $L(a,x)=L(a,0)+A(a,x)$，其中 $A$ 为反对称双线性映射。完全不需对第二变量假定正则性。

固定 $a$ 和任意有限测试点集 $B$。用 (5) 选 $z$ 使所有 $x\in B$ 都有 $z-x,z+a-x\in C$。将 (6) 分别用于从 $x$ 到 $z$ 与到 $z+a$ 的位移，得

$$
 \begin{aligned}
 L(z,x)-L(x,x)&=L(z,z)-L(x,z),\\
 L(z+a,x)-L(x,x)&=L(z+a,z+a)-L(x,z+a).
 \end{aligned}
$$

相减即

$$
          L(a,x)=L(z+a,z+a)-L(z,z)-L(x,z+a)+L(x,z).                \tag{7}
$$

右边对 $x$ 仿射，且允许同时包含任意有限多个 $x$。分别取 $B=\{0,x,y,x+y\}$ 与 $B=\{0,x,\lambda x\}$，得到 $A(a,x)=L(a,x)-L(a,0)$ 的第二变量加性和实齐次性。第一变量线性已知。由 (6)，$A(a,a)=0$ 在 $C$ 上成立。再取 $z,z+x,z+y,z+x+y$ 全在 $C$。对这四处的对角式作二重差，得到

$$
                             A(x,y)+A(y,x)=0 .
$$

在[菱形模平移 (5)][diamond]的记号中，设 $Q(a,x)$ 已对 $a$ 线性，取

$$
 L(a,x)=Q(a,x)+(a,x)D-(a,x)P(x)+\tfrac12(x,x)P(a).
$$

该稿 (5) 直接给 (6)。于是由上述代数命题得到反对称项，对 $a=e_0$ 用趋向右楔的菱形识别 $A(e_0,e_j)=-B_j$ 即可。这一部分可逐个共同域向量应用，亦不必将模生成元之差预先视为闭算子。

[two]: ../../20261214-fixed-point-subtraction/work/twodisk.md
[diamond]: ../../20261214-absolute-magnetization/work/diamond.md
[cap]: ../../20261211-ising-c4-02-entropy/cap.md
[domain]: ../../20261211-ising-c4-02-entropy/domain.md
[mean]: ../../20261212-ising-11-scale-rigidity/cone/mean.md
