# 扣去远磁荷后的窄空间动量界

Lacia，ising-max-02。用[远磁荷 (4)](zero.md)改进[阵列集中 (2)–(5)](../vertex/concentration.md)，输入和实际切线相同。$g_X(r)=\sqrt{K_X(r)}$，$\omega$ 为真空态。只处理翻号奇的有界局域元，真空项已为零。保留滑动量，不用纯幂代替。

## 一维阵列

取同一时面、同一直线上 $n$ 枚互隔固定足够大距离的单位菱形，奇元 $B_j$ 满足
$$
                  \|B_j\|\le B,\qquad |f_{B_j}(0)|\le b_* .
$$
可取 $b_*\le C B$。固定 $\epsilon_2<\min(\epsilon_1,1-\beta)$ 严格为正。则对 $R\ge1,\ P_E=\mathbf1_{H\le E}$ 及任意复权，
$$
 \boxed{\quad
     \left\|P_E\sum_j w_j B_j P_E\right\|
       \lesssim g_X(R)(b_*+R^{-\epsilon_2}B)
          \big[\|w\|_1+\sqrt{1+E}\,R\|w\|_2\big] .
       \quad}                                                      \tag{1}
$$
确实按集中稿证明将 $\operatorname{Re}Z(B_j)$ 的壳差在二幂尺度 $s\le R$ 的范数用远磁荷 (4) 控制在 $C g_X(s)(b_*+s^{-\epsilon_2}B)$。中心化的首层亦有该形式。这样在二维排列上的平方根费用为
$$
   C\sum_{s\le R} s\,g_X(s)(b_*+s^{-\epsilon_2}B)
                          \le C R g_X(R)(b_*+R^{-\epsilon_2}B),
$$
用 $\epsilon_2+\beta<1$。最高层的直接偏差是 (1) 右边的一次范数项。指数展开的 $O(t^2 B^2\|w\|_2^2)$ 也可吸收，因 $R^{1-\epsilon_2}g_X(R)\gtrsim1$。按集中稿 (4) 取对数，对于过大系数先删后估，同样成立。分实虚部时 $f_{B_j^*}(0)=\overline{f_{B_j}(0)}$，故不改变所需条件。

## 两细带

对一枚半径 $d\ge1$ 的奇元 $B_0$，普通能量至多 $E$，两端在**同一空间方向**的动量宽度至多 $\Delta\le1$，中心任意，投影记 $P_1,P_2$。有固定的 $m$ 使
$$
 \boxed{\quad
    \|P_1 B_0 P_2\|
         \le C(1+d+E)^m g_X(1/\sqrt\Delta)
                \big[\,|f_{B_0}(0)|+\Delta^{\epsilon_2/2}\|B_0\|\,\big].
    \quad}                                                         \tag{2}
$$
单位半径时取 $n$ 与 $1/\Delta$ 同阶，在 (1) 中取 $R=\sqrt n$，用带心相位消去及相对误差吸收。任意实平移不改 $f(0)$。一般半径先按 $d$ 换单位，能量和带宽变为 $dE,d\Delta$，首项在普通换单位下也乘 $g_X(d)$，由低能首项的尺度律或 (1) 的唯一性可知，方向的空间旋转不改 $f(0)$。新 $g$ 满足 $g_{X_{[d]}}(r)=g_X(dr)/g_X(d)$，倍率只用滑动幂即可。若 $d\Delta>1$ 直接用平凡界。此处只需半径费用为多项式。
