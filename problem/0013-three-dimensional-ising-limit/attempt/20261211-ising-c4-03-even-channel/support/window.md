# 任意预定质量窗的零符号判据

ising-03，Lacia。版本 1，2026-12-12 UTC。固定[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，采用本端[单磁实窗 (3)](current.md#任意单磁窗)、[局部压力 (1)–(4)](local.md)、[回归平均 (3)](cost.md#回归平均的版本)及其候选前提。下文去掉局部压力判据的二点修正，改为**所有切线共用同一枚固定测试**。

## 判据

任取非零实 $g\in C_c^\infty(0,\infty)$，其支撑可以在任意指定的非空开质量带内，取定后不再改变。若对单位距离二点定标的全部实际磁切线 $X$ 有

$$
 \boxed{\displaystyle
      \ell_X[g]=8\pi^2\lim_{\epsilon\downarrow0}
       H_X\!\left[\frac{\epsilon\,g(m)g(n)}
                       {\epsilon^2+(m^2-n^2)^2}\right]\le0 ,}        \tag{1}
$$

则完整 C 成立。$H_X$ 是 02 [对角稿 (1)](../../20261211-ising-c4-02-entropy/glide/diagonal.md)的压力分布。允许 $\epsilon\downarrow0$ 使用任意一列，等价地可用

$$
       \liminf_{t\to\infty}
         \frac{\displaystyle\int|(e^{-it m^2}g)'|^2d\rho_X
                -\|\Lambda_X J_X(e^{-it m^2}g)\|^2}{4t}
                            \le0 .
$$

这里不假设 $g$ 在实际质量谱上有正平方质量。若 C 失败，则每枚预先选取的非零 $g$ 都须有某条实际切线使 (1) 左边严格正，可为正无穷。切线可依赖 $g$。尚未证明 (1)。

## 正常化的局部下盖

令 $\chi(x)=g(e^x)^2$，$d\lambda_X$ 为磁质量按 $x=\log m$ 的推前，定义

$$
   Z_X(s)=\int\chi(x-s)d\lambda_X(x),\qquad
   L(\xi)=\xi\tanh(\pi\xi/2).
$$

先只取一枚 $X$，假设 $Z_X(0)>0,\ \ell_X[g]<\infty$。依[标准部分的质量](current.md#磁质量的标准部分)记 $w(x)dx$ 为标准部分磁质量，$w>0$ 几乎处处。设

$$
      Z_{\rm s}(s)=\int\chi(x)w(x+s)\,dx,\qquad
      p_t(x)=\frac{\chi(x) w(x+t)}{Z_{\rm s}(t)} .
$$

则 $Z_X(s)\ge Z_{\rm s}(s)>0$ 处处成立且在零点取等。$Z_X$ 和 $Z_{\rm s}$ 都光滑。若 $X$ 非固定，则

$$
 \boxed{\displaystyle
             2\ell_X[g]/Z_X(0)>(L\log Z_X)(0).}                     \tag{2}
$$

具体地，令 $j(t)=\cosh t/(\pi\sinh^2 t)$。两端之差至少为

$$
      \int j(t)\left(
           \operatorname{Ent}(p_0\mid p_t)
                 +\log\frac{Z_X(t)}{Z_{\rm s}(t)}\right)dt
                   +\frac{\int\chi b_A}{Z_X(0)},                    \tag{3}
$$

其中 $A$ 是[局部压力稿 (2)](local.md#三种代价)的任一实外窗。

为证明，先取局部压力稿的 $\gamma=0$。其 (2) 给

$$
       2\ell_X[g]\ge
          \int w L_0^*\chi +\int\chi e_0 +\int\chi b_A .
$$

右端第一项等于 $(L Z_{\rm s})(0)$。把前两项中的 $t$ 先限在 $\epsilon<|t|<1/\epsilon$，则合并被积函数除去 $j(t)$ 后为

$$
  Z_{\rm s}(0)-Z_{\rm s}(t)+\int\chi(x)
                 h(w(x),w(x+t))dx
     =Z_{\rm s}(0)\left(\log\frac{Z_{\rm s}(0)}{Z_{\rm s}(t)}
                        +\operatorname{Ent}(p_0\mid p_t)\right).
$$

相对熵按扩展非负数读，$h(a,b)=a\log(a/b)-a+b$。$Z_{\rm s}$ 及 $Z_X$ 的正部增长由质量幂上盖给出。负对数的尾部可由 Jensen 对归一 $\chi$ 的平均以及 $\int e^{-|x|}|\log w(x)|dx<\infty$ 控制。近零处对光滑项取对称二阶差，$\log(Z_X/Z_{\rm s})$ 为非负且在零处消失，故为 $O(t^2)$。解截断得 (3)。

若 (3) 为零，则两份 $Z$ 在全轴相同，因而标准外质量为零。确实非负差测度在每个平移后的正窗上都为零，这些正窗可数覆盖全轴。相对熵为零则几乎每个 $t$ 上 $\log w(x+t)-\log w(x)$ 在 $\chi>0$ 的某个固定开区间上为常数。对 $x$ 作分布微分，再按测试平移连续性去掉 $t$ 零集。故 $(\log w)'$ 的所有平移在此区间相同。对平移参数微分可知 $(\log w)''$ 在全部平移区间上为零，即磁二点为纯幂。若 (2) 不严格，则末项对任意外窗 $A$ 也为零，按[局部压力稿的等号论证](local.md#条带损失和等号)即得整场尺度律。

## 对全体切线只需一个窗

若存在某枚 $Y$ 使 $\ell_Y[g]=+\infty$，(1) 已失败。以下假设所有实际切线在这一枚窗处有限。对任意 $X$，总有某个 $s$ 使 $Z_X(s)>0$，因磁质量非零且平移正窗覆盖全轴。由质量换元

$$
      Z_{\sigma_t X}(s)
             =\frac{Z_X(s-t)}{e^t G_X(e^t)}
$$

可将该正读数移到另一枚实际切线的零点。上一节给那一整条轨道上的 $Z$ 都严格正。故所有实际切线均有 $Z_X(0)>0$。$Z_X(0)$ 及对 $s$ 的每一阶导数均随切线连续，因为磁质量在正紧段模糊连续，由统一质量上盖和二点 Laplace 唯一性可知。因此在实际切线紧集上 $Z_X(0)$ 有共同正下盖。由换元，各 $\log Z_X$ 的全部正阶导数有全轴一致上盖并在紧段随切线连续。

由此 $(L\log Z_X)(0)$ 是连续有界函数的轨道导数。具体取 $\widehat J(\xi)=\tanh(\pi\xi/2)/\xi$，原函数为 $(J*(\log Z_X)')(0)$，见[整锥稿的原函数](cone.md#两端聚点)。若非固定切线存在，取 02 [原格回归稿 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)的非零测度 $m_*$，支在非固定部分。由 (1)–(2) 此导数严格负，正部为零从而可积，故导数本身可积且积分为零，矛盾。这里在不知 $m_*$ 有限时使用了该稿的单侧推广。于是全部切线均已固定。最后按 07 [有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得全正实格距的弱极限、全部混合矩及其它正确定单位下的非零弱极限唯一到正常数。
