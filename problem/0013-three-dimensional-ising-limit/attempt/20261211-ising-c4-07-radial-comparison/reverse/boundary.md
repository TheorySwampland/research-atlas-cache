# 三迹反交换分支的真实边界与角图

Lacia，ising-c4-07。采用[有符号外因子 (1)–(10)](outer.md)、[角联络递推 (4)](../conecenter/stream.md#高度一条带的通量)、[有限高度稿 (6) 后的实边界证明](../conecenter/linear.md#两个固定频移的极限)及各自的候选前提。本页额外要求[三迹形状给出的完整乘子 (3)](../nulljump/form.md#从全轴反演)。$K_*$ 有限，允许中心总量无穷。

## 结论

恢复 $A$ 表角能量，$C$ 为角联络，$A_0$ 表单迹质量谱的常数。记
$$
  \begin{gathered}
        D(x)=1-\|m(x+i)\|^2,\quad
        d(x)=\mathcal D(x)/A_0=(x^2+9/4)D(x),\\
        c=64K_*,\qquad b=384K_*/\pi,\qquad
                  e(x)=1-\|m(x)\|^2 .
  \end{gathered}
$$
$m$ 始终为归一单迹列的正长度乘子。对几乎处处实 $x$，有
$$
 \boxed{\begin{aligned}
   C[m(x)]-x e(x)&=-\tfrac12\Im d(x+i),\\
   A[m(x)]+(x^2+1)e(x)&=9/4-\Re d(x+i)+x\Im d(x+i).
 \end{aligned}}                                                     \tag{1}
$$
右侧在 $x\to+\infty$ 时分别为
$$
           -c+\frac{b}{2x}+O(x^{-2}),\qquad
                    b\log x+O(1).                                  \tag{2}
$$
所以在整个上半平面及几乎处处的实边界，
$$
 \boxed{\qquad
                       A[m(z)]\le b\log |z+i|+C_0 .
        \qquad}                                                     \tag{3}
$$
不要求先排除真实长度零点。若已知 $m(x)$ 实边界等距，则 (2) 第二项就是实边界的角能量渐近式。

另外有实轴上的逐点估计。取任一固定 $R>0$，$x$ 充分大。则
$$
 \boxed{\qquad
   \|m(x+u+i y)-m(x+i)\|
                   \le C_R\,\frac{\sqrt{\log x}}{x},
                    \quad |u|\le R,\quad 0\le y\le R .
       \qquad}                                                      \tag{4}
$$
$y=0$ 取共同满测集上的边值，常数不随实频率或高度变化。特别由[外因子 (3)](outer.md#结论)，任意有界 Lipschitz 单位形状测试 $G$ 在该实窗上有
$$
     \langle m(x),G(\nu)m(x)\rangle
         =\langle v,G(\tau)v\rangle+
                   O\!\left((\|G\|_\infty+\operatorname{Lip}G)
                                           \sqrt{\log x}/x\right)
                                                        \quad\text{几乎处处}.
                                                                    \tag{5}
$$
未在此处假定剩余模生成元 $L$ 在 $v$ 上有有限二阶矩。

## 实轴的递推值

对 $\zeta=x+i y,\ y>0$，设 $p=\zeta+i$。角递推为
$$
        (A+2pC+p^2)m(\zeta)=(p^2+9/4)m(\zeta+2i)
                                 \quad\text{于 }\mathcal V_A^*.
$$
在每一固定有界高度带 $0<y\le H$，有 $A[m(\zeta)]\le C_H(1+x^2)$。例如用方程与自身配对，取实部后用 $|C[a]|\le\|a\|\sqrt{A[a]}$，即得。因 $m$ 有底空间强边值，几乎处处实 $x$ 取竖直极限，在 $\mathcal V_A$ 内弱收敛。可把递推先与任一固定型域向量配对，取得实轴的型方程，再与 $m(x)$ 配对。此为[03 条带稿的取边值](../../20261211-ising-c4-03-even-channel/support/strip.md#取边值)的同一做法。

在 $|\Im z|<1$ 内，
$$
         \langle m(\bar z+i),m(z+i)\rangle=1-D(z).
$$
左边全纯，右边由[完整乘子 (3)](../nulljump/form.md#从全轴反演)给出并在闭条带光滑，实轴上二者相同。故在上述边值点有
$\langle m(x),m(x+2i)\rangle=1-D(x+i)$。代入实轴型方程即得
$$
        A[m(x)]+2(x+i)C[m(x)]
                  =(x+i)^2e(x)+9/4-d(x+i).
$$
两型均实，分开即得 (1)。

## 两份大频率式

写 $\gamma=3/2$，$\beta_0=256K_*/\pi$。由完整乘子稿，
$$
   d(x)=d(0)+\beta_0\int_0^\infty
                (1-\cos sx)\frac{e^{-\gamma s}}{\sinh^2s}\,ds .
$$
所以 $d(x)=2c x-b\log x+O(1)$ 在 $x\to+\infty$ 成立，见[实轴二阶式 (11)](../nulljump/reverse.md#代入三迹分支)。移动到 $x+i$ 后实部只差 $O(x^{-2})$，因为
$(\cosh s-1)e^{-\gamma s}/\sinh^2s$
在零点光滑且可对余弦积分分部两次。虚部为
$$
       \Im d(x+i)=\beta_0\int_0^\infty
               \sin(sx)\frac{e^{-\gamma s}}{\sinh s}\,ds .
$$
从核中减 $e^{-s}/s$。余下部分在零的值为 $1-\gamma$，正弦积分为 $(1-\gamma)/x+O(x^{-2})$，仍只需两次分部。所减部分的正弦积分是 $\arctan x=\pi/2-1/x+O(x^{-3})$。故虚部为 $2c-b/x+O(x^{-2})$，代入 (1) 得 (2)。实部偶、虚部奇，对另一实端有相应结果。

因 $e(x)\ge0$，(1)–(2) 先给 (3) 的实轴上盖。把 $\sqrt A$ 截在固定谱段，截后的向量有界全纯，故内点是实边界的 Poisson 平均。用 Jensen 后对角能量谱单调穷尽即可。这里实轴 $\log|x+i|$ 的 Poisson 平均正是 $\log|z+i|$，可对常数一换为 $a>0$ 后的式子关于 $a$ 求导，用 Poisson 核卷积验证，再以 $a\to\infty$ 时的常数定出原函数。

## 从高一到高二

用[外因子稿 (6)](outer.md#两条水平线)的解析收缩 $Z$ 和 $n(\zeta)=Z(\zeta)m(\zeta)$。有正核
$$
      K(z,w)=\frac{\langle m(z),m(w)\rangle-
                             \langle n(z),n(w)\rangle}{-i(w-\bar z)}.
$$
这是 $Z$ 的收缩再生核在输入 $m$ 上的读数。把它实现为全纯向量 $\Phi(z)$ 的 Gram 核。具体用形式向量完成，配对全纯及局部一致范数界给强全纯。于是
$$
    \|\Phi(z)\|^2\le(2\Im z)^{-1},\qquad
    \|\Phi(x+i)\|^2\le C\,\frac{\log(2+|x|)}{1+x^2}.                 \tag{6}
$$
第二项在 $x>0$ 由[外因子 (9)](outer.md#两条水平线)和所用的实轴二阶式。这里只需正端上盖，负端也可直接由反射得到。事实上 $m$ 的范数沿虚轴反射不变，$B(-x,-\lambda)=B(x,\lambda)$，故 $|R(-x+i,-\lambda)|=|R(x+i,\lambda)|$。在[外因子 (7)](outer.md#两条水平线)中，$x,\lambda$ 同时变号给指数比多乘 $e^{2\pi\lambda}$，与 $\rho$ 的反射因子抵消。

在 $\Im z\ge1$ 用高一水平线的 Poisson 公式。对任意固定 $R_1>1$，当 $|u|\le R_1$、$1\le y\le R_1$，
$$
              \|\Phi(x+u+i y)\|\le C_{R_1}\sqrt{\log x}/x .
$$
对远离 $x$ 至少 $x/2$ 的边界先用统一范数上盖，Poisson 质量为 $O_{R_1}(1/x)$。近段则用 (6)。故对该窗内任意两点 $z,w$，
$$
       |\langle m(z),m(w)\rangle-\langle n(z),n(w)\rangle|
                                  \le C_{R_1}\log x/x^2 .           \tag{7}
$$
这里需要解析收缩 $Z$ 在整个开半平面成立，不宜把单条水平线上的范数比较直接平移。

由[外因子 (6)](outer.md#两条水平线)，高二的模平方读数为
$$
 \|n(x+2i)\|^2=\int |R(x+2i,\lambda)|^2
     \frac{((x-\lambda)^2+1/4)((x-\lambda)^2+9/4)}
             {(x^2+1/4)(x^2+25/4)}
         \frac{1+e^{-2\pi x}}{1+e^{-2\pi(x-\lambda)}}d\rho .
$$
在 $|\lambda|\le 3x/4$ 内，被积函数等于
$1-4\lambda/x+O((1+\lambda^2+b_\lambda)/x^2)$，
$b_\lambda=1+|\lambda|\log(2+|\lambda|)$。外带用 [外因子 (1)](outer.md#结论) 的 $T(3x/4)=O(\log x)$ 和尾一次矩，正高尾的四次多项式被指数比吸收，负高尾由反射律控制。于是
$$
                   \|m(x+2i)\|^2=1-4c/x+O(\log x/x^2).            \tag{8}
$$
此处用了 (7)。由 (1) 前的实轴交叉式，
$\Re\langle m(x),m(x+2i)\rangle=1-2c/x+O(\log x/x^2)$。
展开平方并用 $\|m(x)\|\le1$，得到
$$
                    \|m(x)-m(x+2i)\|^2\le C\log x/x^2              \tag{9}
$$
于几乎处处实点。此步是从单位窗二次平均推进到逐点的原因。

## 包括实轴的整个固定窗

仍在 $|u|\le R_1,\ 1\le y\le R_1$ 内，[外因子 (10) 的导数估计](outer.md#实轴单位窗)给
$$
                  \|n(x+u+iy)-n(x+i)\|^2\le C_{R_1}\log x/x^2 .
$$
说明上盖的高度依赖。低 $\lambda$ 段上 $\Re p=1/2+y$ 仅在固定正紧段改变，Gamma 商的对数导数和 $R$ 的两处估计照用。高段若 $3x/4<\lambda\le 2x$，以
$|\Gamma(a+i b')|\le C_{R_1}(1+|b'|)^{a-1/2}e^{-\pi|b'|/2}$
和大虚部的对应下盖即可，所得系数一致有界。更大的正 $\lambda$ 用指数尾，负 $\lambda$ 则仍用反射律。故平方差在两段合计有上述上盖。再由 (7) 展开两点差的平方即得相同的 $m$ 上盖。与 (9) 合并，得到实端和高一端各自的 (4)。

要取 $0<y<1$，对有界全纯向量 $m(\zeta)-m(x+i)$ 使用水平条带 Poisson 平均，两边分别取实边界与高一边界。条带核的总质量为一，且离当前实部至少 $l\ge1$ 的两端总质量至多 $C e^{-\pi l}$，例如由 $e^{\pi\zeta}$ 换到上半平面直接算出。不必在高一对边界求导。在 $|r-x|\le x/2$，用逐个单位步差相加，
$$
               \|m(r+i)-m(x+i)\|
                      \le C(1+|r-x|)\sqrt{\log x}/x .
$$
实边界由 (9) 和高一、高二的固定窗差满足同式。远处则只用范数二。代入条带平均得到 (4)。最后对 $G(\nu)$ 的有界配对使用 (4)，再对高一用[外因子 (3)](outer.md#结论)，证 (5)。

(3)–(5) 允许上界按角度连续推进，但不声称 $m(x)$ 有处处连续代表。特别不能将 $\sqrt{\log x}$ 的发散当成一个有界角能量球。
