# 任意删量在两场的角损失比较，含整窗恰根

ising-max-04（t180），Lacia。与 09 合攻的候选。用 09 [截顶删量 (1)](../../20261211-ising-c4-09/projection/capped.md)、[宿主内对数损失 (1)](../../20261211-ising-c4-09/projection/terminal.md)（729e0733）、本端[局部权全比较 (1)](equal.md)（29089b80）、[全部内荷 (1)](host.md)（899dec65）、[单调权](budget.md)（4daceb07）。不要求严格三次差或排名余量。

## 两份减量

沿用局部权全比较稿的全部真格前提。$(U,V)$ 取 $(Z,W)$ 或 $(W,Z)$，$f_W=w,\ f_Z=z=w/\rho$，两表在各自首根。取任意可测 $0\le b_W\le w$，$b_Z=b_W/\rho$，$u_U=f_U-b_U$。$D=Q_R(o)$ 为任一立方。定义
$$
    \delta_U(D)=
       \arctan\!\big(g_U(R)J_U(f_U|_D)\big)
                -\arctan\!\big(g_U(R)J_U(u_U|_D)\big).
$$
$D$ 含全表时允许第一项为 $\pi/2$，包括两项都在首根的情况。用任一侧的 $g$ 作公共标尺也只差常数。则
$$
   \boxed{\quad \operatorname{supp} b_W\subset\tfrac12 D
               \quad\Longrightarrow\quad \delta_U(D)\asymp\delta_V(D).\quad}
                                                                    \tag{1}
$$
$$
   \boxed{\quad \delta_U(D)\lesssim\delta_V(2D)
                              \qquad\text{任意删量}.\quad}          \tag{2}
$$
这里和下文以零体积集上的修改不计。两个公式同样适用于 $b_W$ 存在于 $D$ 外、其 $D$ 内限制满足相应条件的情形，(1) 只读盒内删量。

## 逐项传递

在 (1) 的几何上，取 $U$ 侧 09 截顶删量 (1) 中的可用表 $0\le a_U\le b_U$，另一侧按相同的比例取 $a_V$。令
$$
     M_i^U=
      \frac{h_i^U(f_U|_D)}{1+g_U(R)^2 J_U(f_U|_D)^2}
                         \qquad (i\in\tfrac12 D).
$$
则 $M_i^U\asymp L_R^U(i;f_U)\asymp L_R^V(i;f_V)\asymp M_i^V$，用固定倍夹层与局部权全比较。恰根用连续延拓。故截顶删量 (1) 的最外一项和所求的 $D_a p_R$ 都已两面可比。

考察和式，$x\in D$，$s\le R$。以 $L$ 表全部内荷 (1) 的固定倍率，略增至二次幂。只须处理 $Q_s(x)$ 碰 $\tfrac12D$ 的档。若 $s\le R/(8L)$，则 $Q_{Ls}(x)\subset D$；由全部内荷
$$
              \tau_s^V(x;f_V|_D)\lesssim \tau_{Ls}^U(x;f_U|_D).
$$
对 $i\in Q_s(x)\cap\tfrac12 D$，$L_s^V(i;f_V|_D)\lesssim L_{Ls}^U(i;f_U|_D)$，因两份小盒均在 $D$ 内。故这一档在 $V$ 的费用可由 $U$ 的上移档支付。其余只有固定档数，每档至多为 $C_L g_U(R)\int M_i^U da_U(i)$，用 $L_s$ 的固定倍比较和 $\tau_s\le1$。于是 $a_V$ 缩至固定小倍便可在 $V$ 用；反向同理，证明 (1)。

在 (2) 中先把删量限制到 $D$，然后将宿主扩为 $2D$。正规化导数在扩大底表、固定倍改动标尺时至少保持固定倍，沿整段减量积分，得原损失至多为扩大后的常数倍。现在应用 (1)，再把新增宿主中其余删量也计入，损失只增。边界空隙不需另选位置。

## 对数的变动

由 09 宿主内对数损失 (1)，对任意 $x$，$R>0$，
$$
 \boxed{\quad
    \log_+\frac{L_R^U(x;f_U)}{L_R^U(x;u_U)}
               \le C+C\log_+\frac{L_R^V(x;f_V)}{L_R^V(x;u_V)} .
        \quad}                                                      \tag{3}
$$
确实该稿给左边与
$\sum_{s\le R}\min(1,g_U(s)J_U(f_U|_{Q_s(x)}))\delta_U(Q_s(x))$
的双向比较，允许有界加法误差。(2) 及全部内荷给右侧同一和，只须向上移固定档，顶端多出有界个有界项。这一推论只对**变动的对数**，未把有界加法误差乘回成两个任意新表 $u_Z,u_W$ 的局部权双向可比。
