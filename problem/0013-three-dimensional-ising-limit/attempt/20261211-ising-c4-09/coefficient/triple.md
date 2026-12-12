# 一枚正窗的磁荷立方与两个相同窗口的差

采用 [对数积分](entropy.md) 的候选输入。前三节只需远端磁荷加法、局部上盖与全律恢复，不需两窗的三次精确修正。设 $f\ge0$ 为非零光滑紧支窗，
$$
       A_X(f)=\int_0^\infty Q_X(tf)^3\,\frac{dt}{t^2},\qquad
       A(\mu)=\int_0^\infty Q(t\mu)^3\,\frac{dt}{t^2}.             \tag{1}
$$
第二式在题定原格上取有限支撑非负站权。对实格宽分母 $R$ 使用 [格胞站权](entropy.md#原格判据) $\mu_R^f$。

## 无需场单位的两项判据

固定任一非负光滑紧支概率窗 $p$。以下两项各自等价于 Comparator C。

1. 对每枚非负光滑紧支概率窗 $f$，
   $$
          A(\mu_R^f)/A(\mu_R^p)
                  \quad\text{在 }R\to\infty\text{ 时有极限}.        \tag{2}
   $$
2. 固定一枚边长 $1/10$ 的开立方 $D$。对每枚非负光滑紧支于 $D$ 的概率窗 $f$，下式在 $R\to\infty$ 时有极限，
   $$
       B_R(f)=\tfrac12 E(\mu_R^f)+\tfrac12 E(\mu_R^{\tau_{e_1} f})
             - E\!\left(\tfrac12\mu_R^f+
                         \tfrac12\mu_R^{\tau_{e_1} f}\right).
                                                                    \tag{3}
   $$
   这里 $E$ 是 [原格对数积分](entropy.md#原格判据)，$\tau_y f(x)=f(x-y)$。总有 $0\le B_R(f)\le\log 2$，由 [Markov 核稿 (6)](kernel.md#与通常相对熵的比较)。这两枚窗在连续坐标中完全相同，只平移一个固定单位。$R$ 非整数时不要求原格的两表恰为整数平移。

## 一枚窗的立方确定全律

$A_X$ 严格正有限，因 $0\le Q_X(tf)\le\min\{t m(f),C_D\}$ 且在零处斜率为 $m(f)>0$，其中临时用 $D$ 表任一固定的支撑盒。换元得
$$
         A_X(a f)=a A_X(f),\qquad A_{c X}(f)=c^{-2} A_X(f).        \tag{4}
$$
沿 $X_R=u_R\sigma(\mu_R^\cdot)\Rightarrow X$ 的格列，格上同样的局部上盖与 [远端传递 (3)](../../20261211-tangent-uniqueness/transport/charge.md) 给
$$
                       u_R^{-2} A(\mu_R^f)\longrightarrow A_X(f).
                                                                    \tag{5}
$$

若 (2) 成立，任意两枚方差一切线有 $A_Y(f)=d A_X(f)$，其中 $d=A_Y(p)/A_X(p)>0$。用 (4) 推至全部非负光滑紧支窗。三枚窗 $f_1,f_2,f_3$，取平移 $y_j=j L e_1$。用三次极化，
$$
 \lim_{L\to\infty}
 \sum_{I\subset\{1,2,3\}} (-1)^{3-|I|}
        A_X\left(\sum_{j\in I}\tau_{y_j} f_j\right)
   =6\int_0^\infty\prod_{j=1}^3Q_X(tf_j)\,\frac{dt}{t^2}.          \tag{6}
$$
对每个固定 $t$，两两远隔使各子集磁荷趋于对应单项之和，见 [t13w 多盒加法 (4)](../../20261211-scale-rigidity/response/addition.md)。GHS 和各单项上盖使所有子集共用 $O(\min(t,1))$ 的磁荷上盖，故可作支配收敛。于是 $T_Y=d T_X$，$T$ 为 [对数积分稿 (7)](entropy.md#极化与双-fourier-变换) 的三重积。该稿 (8) 的双 Fourier 论证即给 $Y$ 和 $d^{-1/2} X$ 同律。因方差一，$d=1$。由切线紧性、矩传递与换单位得 C。反向由 (5) 直接成立。

## 同一模板的等权平移

(2) 可只取一枚固定非负光滑紧支概率窗 $\psi$ 的等权、等尺度、有限多个不交平移构成的 $f$。取 $p=\psi$，允许中心任意实数。为说明该限制，先用 $\psi_\epsilon(x)=\epsilon^{-3}\psi(x/\epsilon)$，$\epsilon>0$。由 $\mu_R^{f_\epsilon}=\mu_{\epsilon R}^f$，所有同尺度模板与同尺度参考之比仍有极限。注意这一步只比较同尺度的比，尚未对不同 $\epsilon$ 的分母作同一归一化。

对任意概率窗 $f$，在有界盒内用网距 $C\epsilon$ 的候选点，$C$ 固定到各 $\psi_\epsilon$ 支撑两两分离。取固定小数 $\lambda>0$ 使 $\lambda C^3\|f\|_\infty<1/2$。以边长 $\asymp\sqrt\epsilon$ 的小盒分组，每盒选近似 $\lambda\epsilon^{-3}\int_{\rm 盒} f$ 个候选点，取整总误差为 $O(\epsilon^{-3/2})$，选择可行。将入选的 $\psi_\epsilon$ 等权平均为 $f_\epsilon^*$。它们支撑在固定盒，密度有共同上盖，且作为测度弱收敛到 $f\,dx$。

对任一固定实际切线，$X(f_\epsilon^*)\to X(f)$ 在均方成立。由二点核在分离点连续、对角附近有 $C|x-y|^{-2b}$ 的可积上盖且各密度一致有界即可，见 [滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md) 及 [分离点传递](../../20261211-tangent-uniqueness/field/point-zero.md)。共同指数矩上盖和 $\mathcal L_X$ 的固定盒 $L^1$ 上盖再给 $Q_X(t f_\epsilon^*)\to Q_X(tf)$ 对每个固定 $t$ 成立。故 $A_X(f_\epsilon^*)\to A_X(f)$。

同时逼近任意另一概率窗 $g$，对每个 $\epsilon$ 先用同尺度参考比相除，
$$
       \frac{A_X(f_\epsilon^*)}{A_X(g_\epsilon^*)}
         = \frac{A_Y(f_\epsilon^*)}{A_Y(g_\epsilon^*)}.
$$
再送 $\epsilon\downarrow0$ 即得所有 $f,g$ 的比相同，完成限制版证明。模板数允许增长，此处没有证明只用三个模板就足够。

## 两个相同的远隔窗口

若 (3) 有极限，则每枚允许的 $f$ 在全部方差一切线上满足
$$
       E_X(f)- E_X\big((f+\tau_{e_1} f)/2\big)
       =E_Y(f)- E_Y\big((f+\tau_{e_1} f)/2\big).
$$
先按固定位置的原格极限传递，再用平移不变性。对任意光滑紧支概率窗 $g$ 及充分大 $L$，在 (3) 中用 $L^3 g(L\cdot)$ 再平移到 $D$。换格宽分母后，得到同一等式适用于 $g$ 和 $\tau_{Le_1}g$。这里平移到 $D$ 若依赖 $L$，换元后整对窗也只是共同的固定物理平移，沿切线取极限即可去掉。

令左边相应读数为 $B_X(g,L)$。由 [远隔两窗对数式 (6)](entropy.md#远隔两窗) 和齐次式，
$$
       \boxed{\quad
          \log2-B_X(g,L)
                =K_X(Le_1)[A_X(g)+o(1)]\qquad (L\to\infty).
       \quad}                                                      \tag{7}
$$
在 $g$ 和 $p$ 上各取一次比值，$K_X(Le_1)$ 抵消。由两场 $B$ 的相等得 $A_X(g)/A_X(p)=A_Y(g)/A_Y(p)$，前节给 C。反向由 [格上传递 (4)](entropy.md#归一化和传递)。目前 (2)、(3) 在原格的全尾收敛均待证。
