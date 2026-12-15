# 反馈正解的稳定余量

沿用[过线隙 (1)–(7)](majority-feedback.md)的 $\lambda,M,\phi,g$ 和四阶张量 $T$。令 $\theta=\Theta_c(\rho)$、$\delta=1-\theta/\lambda$，$h$ 为[原格正解](feedback.md#不用斜率符号的保序)，即 $h=D_\rho m(h)/\theta$，$\Gamma(h)$ 为该场下的协方差。写
$$
   x=\frac{D_{\sqrt\rho}^{-1}h}{\|D_{\sqrt\rho}^{-1}h\|_2},
   \quad t=\|D_{\sqrt\rho}^{-1}h\|_2,\quad
   H=D_{\sqrt\rho}\Gamma(h)D_{\sqrt\rho},\quad E_0=M-H ,
   \qquad
   \alpha_c=1-\lambda_{\max}(H)/\theta .
$$
$E_0$ 是逐项非负矩阵，不要求其半正定。源为 $t S_x$，$x$ 正是对偶的极大方向。$\alpha_c$ 是反馈迭代在正解处的线性化谱隙。

**结论。** 任意有限表若 $g\ge g_0>0$，则
$$
  \boxed{\quad \alpha_c=(2+O_{g_0}(\sqrt c))\,\delta,
                \qquad c\downarrow0.\quad}                        \tag{1}
$$
这个误差对四阶缺口任意小的表一致。对[题定模型](../../../problem.md)上 $\rho_i=R^{-3}f(i/R)$ 的全半径族，使用[过线隙的尺度输入 (6)](majority-feedback.md#真实格点的统一谱隙)，每一固定 $c>0$ 都有
$$
  \boxed{\quad
      \alpha_c\asymp_{c,f}\delta\asymp_{c,f}\sqrt{u_f(R)} .
       \quad}                                                      \tag{2}
$$
若限制 $0<c\le1$，则 $\alpha_c\asymp_f\delta\asymp_f\sqrt{c\,u_f(R)}$。共轭到欧氏坐标后，
$\|(I-H/\theta)^{-1}\|_{2\to2}=\alpha_c^{-1}$。因此同一份四阶量也控制反算的放大量。

## 真实场上的逐站余量

固定方向 $x$，记 $m_i(s)=\langle\sigma_i\rangle_{s S_x}$。对某个有限正测度 $\mu_i$，
$$
          m_i(s)=s\int\frac{d\mu_i(a)}{1+s^2a},\qquad s>0.         \tag{3}
$$
这里用[单腿正实部表示 (2)](../../20261211-conformal-locality/choice/magnetic/odd.md#离散的正权)的有限站论证。具体地，单站磁化在右半平面实部非负，因[多变量 Lee–Yang](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)使去掉本站的两项配分比模至多一。有零权站时先从严格正权逼近，再按固定支撑耗尽。于是将右半平面映到圆盘，用正实部的 Poisson 表示并合并共轭点，得到 (3)。奇性和实对称性使测度只能支在零与生成函数各正虚根的倒平方处，除零外无聚点。特别其支撑包含于**同一枚** $S_x$ 的根表，不必另找逐站的首根。

令 $V=E S_x^2$，沿[一维乘积](majority-feedback.md#一维读数的锐首项)写 $z=t^2V/2$、$y_j=p_j z$。正解的过线等式为
$$
       c=\sum_j\left[\log(1+y_j)-\frac{y_j}{1+y_j}\right].
$$
各项非负，故 $y_j\le e^{c+1}-1$。由 (3) 支撑结论，$y=t^2 a$ 也满足同一上盖。固定 $i$，$(Mx)_i$、$\theta x_i$、$(Hx)_i$ 分别是 $m_i'(0),m_i(t)/t,m_i'(t)$ 乘 $\sqrt{\rho_i}$，所以可在同一测度中比较被积函数
$$
                    1,\qquad \frac1{1+y},\qquad
                         \frac{1-y}{(1+y)^2}.
$$
因此，令 $b_i=(\theta x-Hx)_i$，有
$$
 \boxed{\quad
    \theta x\ge e^{-c-1}Mx,\qquad
     \frac{2}{e^{c+1}+2}E_0 x\le b\le \frac23 E_0x .
     \quad}                                                       \tag{4}
$$
这几项都是逐站不等式。另由 $1-(1-y)/(1+y)^2\le3y$，在 (3) 取三阶系数得对 $v\ge0$
$$
     0\le\langle v,E_0x\rangle
               \le \frac{t^2}2 T(v,x,x,x).                        \tag{5}
$$
左端由 GHS；亦可直接由 (3) 看出。

## 小水平的常数二

取 $g\ge g_0$，以下常数允许依赖 $g_0$。令 $u=u_\phi$。由[过线隙 (1)–(2)](majority-feedback.md)及零场 Rayleigh 商，
$$
 \delta=\sqrt{2cu/3}+O(c\sqrt u),\quad
 \|x-\phi\|\lesssim\sqrt c\,u^{1/4},\quad
 0\le\lambda-V\le\lambda\|x-\phi\|^2\lesssim c\lambda\sqrt u .
$$
由四次根比较 $u_x=u(1+O(\sqrt c))$。$y_j$ 的共同上界在小 $c$ 时可取 $C\sqrt c$，因为 $\log(1+y)-y/(1+y)=y^2/2+O(y^3)$。将过线等式求和并用 $\sum p_j^2=u_x/3$，
$$
          t^2 V=2z=2\sqrt{6c/u_x}\,(1+O(\sqrt c)).
$$
同一个逐站比较中 $y=O(\sqrt c)$ 也给
$$
  \langle x,E_0 x\rangle
      =(3+O(\sqrt c))(V-\theta)
      =(3+O(\sqrt c))\lambda\delta .                              \tag{6}
$$
由 (5) 与四次根 Hölder 界，$v\ge0$ 时
$$
     \langle v,E_0x\rangle
        \le (t^2/2)\,D(v)D(x)^3
        \lesssim\lambda \sqrt c\,u^{1/4}\|v\|_2 .
$$
对任意非负单位向量 $y$，
$$
    \langle y,E_0y\rangle
           \ge \langle x,E_0 x\rangle-2\langle |y-x|,E_0x\rangle .
$$
这是 $y\ge (x-|y-x|)_+$ 与 $E_0$ 逐项非负的结果。于是
$$
 \lambda-\langle y,Hy\rangle
 \ge \langle x,E_0x\rangle+
       \tfrac12 g\lambda\|y-\phi\|^2
         -C\lambda\sqrt c\,u^{1/4}
                        (\|y-\phi\|+\|x-\phi\|).
$$
对 $y$ 优化只损失 $O(c\lambda\sqrt u)$，反向在 $x$ 处试探也只差该量级。由 (6)，
$\lambda-\lambda_{\max}(H)=(3+O(\sqrt c))\lambda\delta$。把参考值从 $\lambda$ 换为 $\theta=(1-\delta)\lambda$，得到 (1)。

## 任意固定水平

现在取真实格表，$c>0$ 固定。由 $Hx\le\theta x\le Mx$、(4) 和 $\theta\asymp_c\lambda$，重复[过线隙的三次卷积论证](majority-feedback.md#真实格点的统一谱隙)，有
$$
                x_i\asymp_{c,f}\sqrt{\rho_i}\asymp_{c,f}\phi_i .
$$
因此 $M_{ij}\ge a_{c,f}\lambda x_i x_j$，$u_x\asymp_{c,f}u_f(R)$，且 $V\asymp_{c,f}\lambda$。由[一维损失 (3)](majority-feedback.md#一维读数的锐首项)及 $\mathcal N_c(S_x)^2=\theta$，
$$
              \lambda\delta\asymp_{c,f} V-\theta
                  \lesssim_c \sum_i b_i x_i\lesssim\lambda\delta . \tag{7}
$$
后两项比较用 (3) 里 $y$ 的上界，$2y/(1+y)^2$ 和 $y/(1+y)$ 在该区间可比。用 $x$ 作试探即得 $\alpha_c\lesssim_{c,f}\delta$。

反向写任意单位向量为 $y_i=x_i v_i$，$\pi_i=x_i^2$，$\bar v=\sum_i\pi_i v_i$，并记 $\mathcal E_A(v)=\tfrac12\sum_{ij} A_{ij}x_i x_j(v_i-v_j)^2$。则
$$
    \theta-\langle y,Hy\rangle
               =\mathcal E_H(v)+\sum_i b_i x_i v_i^2 .
$$
由 (4)，$\mathcal E_{E_0}(v)\le2\sum_i (E_0x)_i x_i v_i^2\lesssim_c\sum_i b_i x_i v_i^2$。故右端下盖住常数乘
$$
           \mathcal E_M(v)+\sum_i b_i x_i v_i^2
            \ \gtrsim_{c,f}\
           \lambda\operatorname{Var}_{\pi}(v)+\sum_i b_i x_i v_i^2 .
$$
又 $0\le b_i\le\theta x_i$，所以
$$
    \bar v^2\sum_i b_i x_i
          \le 2\sum_i b_i x_i v_i^2+
                        2\theta\operatorname{Var}_{\pi}(v).
$$
用 (7) 及 $\bar v^2+\operatorname{Var}_{\pi}(v)=1$ 就得 $\theta-\langle y,Hy\rangle\gtrsim_{c,f}\lambda\delta$。对紧正水平区间常数一致，结合 (1) 证明 (2)。

谱隙只说明这张原格正解可稳定反算。它本身不比较两张不同半径下的核。
