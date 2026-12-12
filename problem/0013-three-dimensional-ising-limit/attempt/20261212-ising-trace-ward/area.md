# 只用真正最近邻键的定量检验

Lacia，`ising-trace`。固定题定原格及[比值稿](ratio.md)的最近邻 $D=P_3-(P_1+P_2)/2$。采用[迹导数](force.md)、[原函数 (1)–(8)](primitive.md)、`t16w` [峰列插入 (1)–(7)][peak]和 `t16y` [磁偶高角阶 (3)][angle]的候选前提。无需 07 固定点选择的结论会明列。这里从原格的非负横向和恢复**衰减速度**。只有定性的切线配对不足以作这一步。

## 主结论

写
$$
   S_D(n)=\sum_{y\in\mathbb Z^2} E[D(0)D((y,n))],\quad
   s_j=2^{2j}\sqrt{S_D(2^j)},\quad
   c_j=2^{3j}\sqrt{C_{\rm tr}(2^j,0)} .
$$
取 $j\ge j_0$ 充分大。存在 $C,\rho>0$ 使
$$
 \boxed{\begin{aligned}
    c_j&\le C\left(2^{-\rho j}
                 +\sup_{k\ge j_0}2^{-\rho |j-k|}s_k\right),\\
    s_j&\le C\left(2^{-\rho j}
                 +\sup_{k\ge j_0}2^{-\rho |j-k|}c_k\right).
 \end{aligned}}                                                      \tag{1}
$$
特别 $S_D(n)=O(n^{-4})$。在[速度 (1)–(5)](speed.md)的相应条件下，
$$
  \boxed{\begin{aligned}
      \sum_j s_j<\infty&\quad\Longrightarrow\quad \text{完整 C},\\
      \sum_j j s_j<\infty&\quad\Longrightarrow\quad
                                        \text{完整 C 和 Atlas \#13}.
  \end{aligned}}                                                      \tag{2}
$$
两式不使用 07 的排漂移。若只求幂余量的充分条件，$S_D(n)=O(n^{-4}(\log n)^{-p})$ 中 $p>2$ 或 $p>4$ 分别足够。加上 07 等[速度稿第 3 项](speed.md)前提，C、$s_j\to0$、$\sum s_j<\infty$、$\sum n^3 S_D(n)<\infty$ 等价。当前未证任一小量。式 (2) 的给定数据只有真最近邻键，未涉及未知单位或其它方向的面元。

## 精确横向求和

先有恒等式
$$
         \sum_y C_{\rm tr}(n,y)=\frac{4}{l_D^2} S_D(n+2d-2),
                           \qquad n\gg1,                            \tag{3}
$$
$d$ 是[原函数 (1)](primitive.md)中固定的起始高度。按该稿 (2)，两端的 $W=-3\sum_i\delta_i B_{i3}$，横向整面和抛去含横向差分的项，剩下 $(2/l_D)\delta_3 D$。对每一个高度，差分求和由 $B$ 的 $O(|x|^{-6})$ 界合法。$K$ 在横面内绝对和为 $O(n^{-6})$，所以还可交换原函数中的正整数求和与横向求和。因
$$
    \sum_y K(t,y)=(4/l_D^2)\delta_t^2 S_D(t),\qquad
    4\sum_{k\ge1}k\delta_t^2 S_D(t+2k)=S_D(t),
$$
即得 (3)。最后一步的远端由 $S_D(t)=O(t^{-4})$ 消失，后者亦由 $B$ 的点界积分直接得出。$S_D$ 在大整数上非负且非增，先以有限横面方片的单位面积配对计算，关于时间反射 $D$ 为偶，隔开支撑后有正自伴转移表示，再送方片到整面。

由[原函数 (3)](primitive.md)，记 $L=\max(n,|y|_\infty)$。在 $\mathcal A_L(I)$ 的自配对上，沿最大位移的一轴用中垂面反射和 Cauchy，立方不变性给
$$
          |C_{\rm tr}(n,y)|\le C_{\rm tr}(L,0)+C L^{-6-\epsilon}.
                                                                        \tag{4}
$$
截断支撑 $o(L)$，故可以用站镜或键镜。取 $n=2^j-2d+2$，用 (3)–(4)、$C_{\rm tr}$ 的法向单调性，把 $L$ 分二幂段，每段至多 $C L^2$ 项，得 (1) 第二式。

## 原格峰列

写 $A_R=\mathcal A_R(I)$ 为幂宽迹单元。对 $t\ge t_0$ 令
$$
     a(t)=\sup_{\|H\|_{C^6}\le1}
        \left\|Q_{4R}\sum_z H(z/R)A_R(z)\right\|_2 ,
      \quad R=e^t,\quad H\in C^\infty_c((-1,1)^3).
$$
$a$ 有界。由[固定定标 (4)](unit.md)，在固定比例的任一片改用该片自己的模板，只付 $O(R^{-\tau})$。在 $|x|\asymp R$ 上两个窗口各取宽 $\epsilon_1 R$，$\epsilon_1$ 充分小固定，同[迹导数稿的两端去窗](force.md)，用八阶原函数的 $C^6$ 窗得到
$$
  R^6 |E A_R(0)A_R(x)|
           \le C \left(a(\log(\epsilon_1 R))+R^{-\tau}\right)^2 .    \tag{5}
$$
相同右侧上盖任一固定阶缩放差分。重用 (3) 的点值近似时，另加 $O(R^{-\epsilon})$。这里点值近似指[原函数 (3)](primitive.md)，没有直接对 (3) 的横向求和取绝对值作小量推断。

要证对某个 $\rho>0$，
$$
          a(t)\le C\left(e^{-\rho t}
                   +\sup_k e^{-\rho|t-k\log2|}s_k\right).           \tag{6}
$$
若不然，取 $\rho_i\downarrow0$，$t_i\to\infty$，使左端超过相应括号的 $i$ 倍。取 $a(u)e^{-\rho_i|u-t_i|}$ 在 $u\ge t_0$ 的一半上确界实现点 $u_i$。记 $R_i=e^{u_i},a_i=a(u_i)$。则 $u_i\to\infty$ 且
$$
   a_i\ge (i/2)e^{-\rho_i u_i},\quad
   a(u)\le 2 a_i e^{\rho_i|u-u_i|},\qquad
   s_k\le (2/i) a_i e^{\rho_i|k\log2-u_i|}.                         \tag{7}
$$
三式由三角不等式。故任何固定负幂误差除以 $a_i$ 或 $a_i^2$ 仍趋零。

沿取得实际磁切线 $X$ 的子列，[峰列稿 (2)–(7)][peak] 给出非零相容点插入 $O(0)$。说明适用范围。用 (7) 和幂宽换单位代替原稿 (1) 的对数阈值，每个固定倍率后的窗外二次费用仍至多二乘该窗单位下的 $C^6$ 范数上盖。沿原格，给每枚窗取近旁的固定立方边界代表。强核把弱极限转成外预测强极限，[峰列稿 (4)][peak] 用 $\tau^{-3}(\delta+\tau^6)$ 截去实现窗的不稳定高频，保证非零。去窗后，$O$ 翻号偶、立方不变，且对半径 $h$ 的开球外有任意薄壳代表 $o_h$，$\|o_h\|_\infty\le C h^{-3}$。这些步骤只用固定倍率的比较，(7) 相对原稿的额外常数二不影响收缩到点。对互离的两个窗也可沿同一列用两枚弱代表与强核传到极限，因为一侧预测已强收敛。再用 (5) 的任意阶导数界去窗，得到
$$
     R_i^6 E[A_{R_i}(0)A_{R_i}([R_i x])]/a_i^2
                  \longrightarrow \langle O(0)O(x)\rangle
                             \quad (x\ne0)                          \tag{8}
$$
在分离紧集上一致。

## 为什么零横动量能看见整个峰

**立方标量在这个峰上必为旋转标量。** 对 $o_h$ 取中心 $SO(3)$ 平均 $\Pi_0 o_h$。$o_h-\Pi_0 o_h$ 没有角阶一或二，因为这两阶没有立方固定向量。使用[磁偶高角阶 (3)][angle]，取 $j=3$、$3<q<4$，在 $R'>4h$ 的球外有
$$
    \|E[o_h-\Pi_0 o_h\mid\mathcal E_{R'}]\|_2
                   \le C (2h/R')^q h^{-3}\longrightarrow0
                                                   \quad(h\downarrow0).
$$
$o_h$ 可以读自 $2h$ 球内的薄壳。固定 $R'$ 后，由外预测相容且球外资料旋转不变，左侧就是 $\|o_{R'}-\Pi_0 o_{R'}\|_2$。故 (8) 右侧是径向函数 $b_O(|x|)$。它非负、非增、严格正于所有正距离。非负与单调性可用 (8) 的格反射或 $O$ 的反射范数。若某距离为零，用[速度稿中 (3) 后](speed.md)的同一反射 Cauchy、分离磁矩解析延拓和磁多项式稠密性，使所有外配对为零，违反峰的非零性。这个论证不假定 $X$ 有尺度律，也没有将 $O$ 认作 $X$ 自己的应力迹。

(8) 对 $C_{\rm tr}$ 同样成立，因[原函数 (3)](primitive.md)的幂误差除以 $a_i^2$ 消失。对 $n_i=\lceil R_i\rceil$，横向尾可积。事实上 $L=\max(n_i,|y|_\infty)$ 时，将 (5) 用于尺度 $L$，再由 (7) 和原函数近似，得
$$
        R_i^6 |C_{\rm tr}(n_i,y)|/a_i^2
                         \le C (L/R_i)^{-6+2\rho_i}.
$$
由 (3) 及支配收敛，
$$
        \frac{4 R_i^4 S_D(n_i+2d-2)}{l_D^2 a_i^2}
                \longrightarrow
                  2\pi\int_1^\infty t b_O(t)\,dt>0 .               \tag{9}
$$
但左侧至多 $C(s_{\lfloor\log_2 R_i\rfloor}/a_i)^2$，由 (7) 趋零。矛盾。故 (6) 得证，结合 (5) 及原函数比较给 (1) 第一式。几何核在带一次矩时仍可和，(1) 给 (2)。用下上二幂夹持和单调性还可在结论中任换全整数格距。

[peak]: ../20261211-conformal-locality/choice/drift/peak.md
[angle]: ../20261211-scale-rigidity/mirror/twist.md
