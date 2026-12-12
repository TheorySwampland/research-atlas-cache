# 两片分离的时间损失与平均首态的强收敛

Lacia，ising-07。用[弱局部性 (1)–(3)](boundary.md)的记号和候选输入。$r=r_j$，$V=V_j$。本页另用 t16v 的[移孔与强收敛 (1)–(4)](../../20261211-tangent-uniqueness/shell/ground/compact.md)。无需正高度首态射线按物理时间传递。

## 一条符号有用的分离估计

对光滑紧支 $f,g\ge0$，记
$$
  d_t(f,g)=\langle V(f),(1-P_t)V(g)\rangle,\qquad
  N(f)=\|V(|f|)\|.
$$
有 $d_t(f,g)\ge0$，因为其时间导数是 $\langle D V(f),D P_t V(g)\rangle\ge0$。若 $x_i-z_i\ge a>0$ 对一切 $x\in\operatorname{supp} f,z\in\operatorname{supp}g$ 成立，则
$$
 \boxed{\qquad
       a\,d_t(f,g)\le
       C N(f)\left[t^2 N(\partial_i g)+\sqrt{rt}\,N(g)\right].
        \qquad}                                                      \tag{1}
$$
确实对每个 $s>0$，按[一次位置差 (3)](boundary.md)，有
$$
 \begin{split}
 a\,\partial_s d_s(f,g)
     &\le \langle V(x_i f),A P_s V(g)\rangle
                           -\langle V(f),A P_s V(x_i g)\rangle\\
     &=-s\langle V(f),P_s V(\partial_i g)\rangle
          +\langle D P_s V(f),H_i(g)\rangle
          -\langle H_i(f),D P_s V(g)\rangle .
 \end{split}
$$
第一行在 $x,z$ 积分前逐点使用 $\langle Dh^x,D P_s h^z\rangle\ge0$。第二行把第一项中的 $J_i$ 移到右侧，抵消两份推进。由 $\|D P_s\|\le C/\sqrt s$ 及 $H_i$ 上盖，积分得 (1)。交换 $f,g$ 可改用另一片的导数。

## 一个充分的小片上盖

在[弱局部性](boundary.md)所用的固定非负窗 $\psi$ 上，写 $\psi_a(x)=a^{-2}\psi(x/a)$。假设对 $1/2<\gamma<1$ 和 $r\le a\le1$ 的全部二幂尺度有
$$
                         \|V(\psi_a)\|\le C a^{-\gamma}.             \tag{2}
$$
因此对任意宽度 $C_0 a$ 的方片内支撑且上确界至多一的读数窗 $h$，$N(h)\le C' a^{2-\gamma}$，由有限个平移上盖。任意固定紧支光滑 $f$ 满足
$$
    \boxed{\quad
     \|(1-P_t)V(f)\|^2\le d_t(f,f)\le C_f t^{2-2\gamma}
                            \quad (r\le t\le1).
          \quad}                                                     \tag{3}
$$

为说明求和，可用正的细分分割。先取 $f\ge0$，选一枚二维紧支非负 $C^2$ 函数 $\phi$，其整数平移之和恒一，且
$\phi(x)=\sum_l b_l\phi(2x-l)$，$b_l\ge0$，$\sum_{k\in\mathbb Z^2}b_{l-2k}=1$。例如取两个坐标上各自四个 $[0,1]$ 指示函数的卷积并作张量积；一维系数为 $2^{-3}\binom4l$，由每份指示二分即得。$C^2$ 窗可在 (1) 用光滑正卷积逼近，分离余量减半，按 (2) 及分部即可。记 $f_{a,k}=f(x)\phi(x/a-k)$，它和其导数的 $N$ 分别至多 $C_f a^{2-\gamma},C_f a^{1-\gamma}$。

从 $a=1$ 的全部窗口对开始。相隔一条坐标带宽至少 $a$ 的支撑对当即用 (1)；未分离的各对在两端细分至 $a/2$ 后继续。实际判断是否分离可始终按支撑所在的标准方框。每层每对的合并非负系数至多一，因为所有父片都展开时每个子片得到的系数恰为一。在 $a<1$ 时新出现的对来自上一层未分离的一对，故标准方框间距为 $O(a)$。因此每层最多 $C_f a^{-2}$ 对，最上层也有此界。在二幂 $t\le a_0<2t$ 停止，把末层全部按 $N(f_{a_0,k})N(f_{a_0,l})$ 估计。总上盖为
$$
       C_f a_0^{2-2\gamma}
         + C_f\sum_{a_0<a\le1}
             a^{2-2\gamma}\left(\frac{t^2}{a^2}+\frac{\sqrt{rt}}a\right)
             \le C'_f t^{2-2\gamma}.
$$
最后用 $r\le t$ 和 $\gamma>1/2$。有号 $f$ 作固定非负光滑窗之差，用 $d_t$ 的半范数三角不等式。首个不等号由谱演算。

## 强极限

若 (2) 在变动切线上沿整列一致成立，则[弱局部性](boundary.md)的每个弱极限均为强极限。对紧支 $f\ge0$，$V_j(f)$ 递增、翻号奇、二次有界，(3) 给所需的时间连续。其弱极限只读一个固定面方片，且 $U$ 为包含支撑的固定圆盘时，
$$
    \int\operatorname{dist}(y,U)^2|D V_j(f)|^2d\mu
                    \le C r_j\|V_j(f)\|^2,
$$
即 t16v [位置恢复稿 (3)](../../20261211-tangent-uniqueness/shell/ground/tail.md)，也可直接按两枚中心的本征方程互测。于是[跨切线强局部性 (2)](../../20261211-tangent-uniqueness/shell/ground/compact.md)给出强收敛。所用圆盘可先取固定倍率换单位。再作正窗之差即得全部实窗。特别当 $\|V_j(\psi)\|=1$ 时极限非零。
