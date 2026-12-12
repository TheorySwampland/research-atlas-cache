# 镜面条件协方差的单站翻转和有向边

固定一张有限横截面，上下有相同的若干自由层，竖键强度 $J>0$，横向为非负有界键且每站总强度有固定上盖。最近邻临界原格取 $J=\beta_c$。记零层为 $\xi$，上一层为 $\eta$，$\pi$ 为 $\xi$ 的边际，$T$ 把上一层的读数预测到零层。结论也适用于平稳有限横截面柱。当两端是层号不同的有限图时，$T$ 只指一步条件核。

下面得到显式的辅助可逆动力学和逐项非负的梯度传递。有限图代数不需要尺度输入。无限体积后的磁差极限引用[三层比较](ratio.md)。与 t16v 的[热浴梯度 (1)][heat]相比，下文允许非均匀的可逆单调速率，专取与反号两端有关的一种速率。普通速率一的格上结果亦见 05 [边提升 (1)–(4)](../../20261211-ising-c4-05/evolution/heat-edge.md)和 07 [整面热浴 (3)](../../20261211-ising-c4-07-radial-comparison/shell/spin.md)。没有假设微观 $T$ 的梯度可逆，[07 端 (3)][reverse]已指出这一假设的问题。

## 条件核给出的翻转速率

写 $U(\xi)$ 为零层横键指数的和，$h_i=\sum_j J_{ij}\xi_j$ 为该层给第 $i$ 站的场。用 $Z(\xi)$ 表上半配分，已含从 $\xi$ 接上去的竖键。置
$$
 \begin{gathered}
       \pi(\xi)\propto e^{U(\xi)}Z(\xi)^2,\quad
       r_i(\xi)=Z(\xi^i)/Z(\xi),\quad
       s=1/\sinh(2J),\quad c=\coth(2J),\\
       m_i=E[\eta_i\mid \xi],\qquad
       K_{ij}=\operatorname{Cov}(\eta_i,\eta_j\mid\xi).
 \end{gathered}
$$
$\xi^i$ 表翻转第 $i$ 站，$F_i$ 表相应翻转算子，$D_i f=(f(\xi^{i,+})-f(\xi^{i,-}))/2$。直接换场得到
$$
   r_i=\cosh(2J)-\xi_i m_i\sinh(2J),\qquad
   B_i=2s r_i D_i,\qquad
   B_i T f=\operatorname{Cov}(\eta_i,f(\eta)\mid\xi).
                                                                    \tag{1}
$$
实际可用任意上半读数，$T f$ 换为对应预测即可。验证时用
$E_{\xi^i}f-E_\xi f=-\xi_i K_{i,f}/(s r_i)$。于是 $B_i m_j=K_{ij}$。由两侧条件独立，给定镜面后的两枚反对称半差乘积期望为 $K_{ij}/2$。

在 $L^2(\pi)$ 上有
$$
 \begin{split}
 B_i^*&=s\,\xi_i r_i(I+e^{-2\xi_i h_i}F_i),\\
 H_i=B_i^* B_i&=a_i(I-F_i),\qquad
            a_i=s^2(r_i^2+e^{-2\xi_i h_i}),\qquad H=\sum_i H_i .
 \end{split}                                                       \tag{2}
$$
这是 $\pi(\xi^i)/\pi(\xi)=e^{-2\xi_i h_i}r_i^2$ 的直接代入。故 $H$ 非负自伴，$-H$ 是速率双侧有界的可逆单站翻转生成元。特别有精确公式
$$
   \left\langle T f,H_i T g\right\rangle_\pi
                =E_\pi[K_{i,f}K_{i,g}],\qquad
        \langle H_j T\eta_i,P\rangle_\pi
                =2s E_\pi[K_{ij}r_j D_j P] .                      \tag{3}
$$
首式之和是 05 端[标定 (1)][cal]中的 $\mathcal C$，无需额外端点系数。次式有 $2sr_j$，不能直接去掉。若要精确读出[三层比较](ratio.md)中未加此权的项，可用
$$
   E_\pi[K_{ij}D_j P]=E_\pi[K_{ij}L_j P],\qquad
       L_j=(\xi_j-\tanh h_j)\cosh^2 h_j ,                          \tag{4}
$$
其中 $L_j P$ 表普通乘法。事实上 $K_{ij}(\xi^j)=r_j^{-2}K_{ij}(\xi)$，故 $K_{ij}\pi$ 下第 $j$ 站条件律只受 $h_j$ 作用。对这份二点表分部积分即得 (4)。

## 单调性及精确强度

对于 $i\ne j$ 写 $J_{ij}=0$ 包含无直接横键的情形。由 (1)，
$$
 \begin{aligned}
 r_i(\xi^j)-r_i(\xi)&=\frac{\xi_i\xi_j}{s^2 r_j}K_{ij}(\xi),\\
 \xi_i\xi_j[a_i(\xi^j)-a_i(\xi)]
    &=\frac{r_i(\xi^j)+r_i(\xi)}{r_j(\xi)}K_{ij}(\xi)
      +s^2 e^{-2\xi_i h_i}\xi_i\xi_j(e^{4 J_{ij}\xi_i\xi_j}-1)\\
    &\asymp K_{ij}(\xi)+J_{ij}.
 \end{aligned}                                                     \tag{5}
$$
所有量非负，最后等价常数只依赖固定键界及 $J$。因此上翻速率随其余站增加而增加，下翻相反。该身份也给任意一张两站小方格内各角的 $K_{ij}$ 双向常数比较。

## 一般可逆翻转的有向边延拓

这节可另取任何有限自旋集、满支撑概率 $\pi$ 和严格正可逆速率 $a_i$，仅要求 (5) 左侧非负。下式用完整差 $\nabla_i=2D_i$。每条有向边从 $-1$ 指向 $+1$，其权为
$$
               w_i(\xi_{\ne i})=\pi(\xi)a_i(\xi)
                               =\pi(\xi^i)a_i(\xi^i) .
$$
以此权取边函数空间 $\mathcal E$，点上使用 $\pi$，于是 $\nabla^*\nabla=H$。在固定 $i<j$ 和两者以外的配置上，记四个角为 $s,t\in\{-1,1\}$（仅本节用 $s$ 作符号），令
$$
    A_{st}=\frac{w_i(t)w_j(s)}{\pi(s,t)}
             =\pi(s,t)a_i(s,t)a_j(s,t).
$$
按单调性，
$$
        \max(A_{++},A_{--})\le \min(A_{+-},A_{-+}) .
$$
例如同一 $t$ 下 $A_{st}=w_i(t)a_j(s,t)$，故错号角不小于同号角。同一 $s$ 亦然。给每张方格选择闭区间内的任意权 $\lambda$。在边函数上定义非负自伴 $\mathcal L$，二次型为
$$
 \boxed{\quad
   \langle v,\mathcal L v\rangle_{\mathcal E}
       =\|\nabla^*v\|_{L^2(\pi)}^2+
        \sum_{\text{方格}}\lambda
            |v_i(+)-v_i(-)-v_j(+)+v_j(-)|^2 .
 \quad}                                                            \tag{6}
$$
方格项消灭每个真实梯度，故 $\mathcal L\nabla=\nabla H$。更强地，$\mathcal L$ 在逐边基中的非对角元都非正。同方格两条平行对边的交叉系数（双线性型）为 $-\lambda$。在角 $(s,t)$ 相交的两边，前项给 $st A_{st}$，方格项给 $-st\lambda$，和非正。无公共角或方格的边不相互作用。因此
$$
        e^{-u\mathcal L}\ge0\quad\text{逐项},\qquad
        e^{-u\mathcal L}\nabla=\nabla e^{-uH}\quad (u\ge0).         \tag{7}
$$
这给一整族可逆的正传递，均在同一真实梯度上给相同作用。这里“可逆”指关于 $w$ 对称，未声称行和为一。任意有界柱函数的动态协方差可用它的梯度两两配对，在 $u$ 上积分，从零到无穷恢复静态协方差。

回到 (2)，选闭区间的中点。每个错号角与每个同号角共一条边，差恰为固定一条边的权乘另一方向速率差。因此由 (5)，
$$
 \begin{gathered}
     \lambda\asymp\pi(s,t),\qquad
       |A_{st}-\lambda|\asymp
           \pi(s,t)\big(K_{ij}(s,t)+J_{ij}\big).
 \end{gathered}                                                     \tag{8}
$$
常数与方格和全图大小无关。把双线性型的交叉系数除以出发边的 $w$ 即得矩阵元。特别地，位置从 $i$ 换到无直接横键的 $j$ 的两种去向，各自的转移系数都与**同一镜面下的条件协方差**双向可比。

## 单位和缺口

无限体积中 (1)–(5) 在有限站测试上由耗尽成立。可先固定底面，上半空间的局部预测对远壁依赖一致趋零，再对面律取极限。(6)–(8) 作为有限图的型恒等式可直接使用，未在本页断言其连续闭型的型核。

05 端[原格校准][cal]对有清洁正高度余量的预测给出 $\mathcal D=c_D\sum_i\langle T f,H_i T g\rangle+O(R^{-1-\delta})$，其中 $\mathcal D$ 的输入为零层预测，$c_D$ 是同一模型常数。这只校准了双线性型。不能将 (7) 的 $e^{-uH}$ 换为物理 $T$，也没有据此证明 07 端[联合入域][transfer]。

[heat]: ../../20261211-tangent-uniqueness/scale/gradient.md
[cal]: ../../20261211-ising-c4-05/evolution/calibration.md
[reverse]: ../../20261211-ising-c4-07-radial-comparison/shell/reverse.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
