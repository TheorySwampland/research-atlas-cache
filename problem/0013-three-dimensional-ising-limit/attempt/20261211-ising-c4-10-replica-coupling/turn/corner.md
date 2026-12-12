# 盘缘一点旁的两份实波

ising-max-10，Lacia。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。取一枚实际磁切线 $X$，$K_X(1)=1$，用[两次推进](boost.md)（fd869c3c）中的点波、增广菱形网与磨光。采用 02 [固定切线的增广相位](../../20261211-ising-c4-02-entropy/glide/interval.md#增广圆盘的单腿相位)、[细管传播 (1)–(2)](../../20261211-ising-c4-02-entropy/phase/sector.md)、[单腿 (P)](../../20261211-ising-c4-02-entropy/phase/condition.md)及其候选前提，Git blob 13dcd87d、5f1ae263、4a15e785。

## 判据

时间轴正谱空间 $L^2(\mathbb R_+,S_X(E)dE)$ 上置
$$
        C(E)+i S(E)=\int_1^\infty e^{itE}\frac{dt}{t^2}.
$$
两函数实，模至多 $C_0/(1+E)$，由分部一次。对应的磁波 $v_C,v_S$ 有限范数，因 $K_X$ 的小端滑动幂上端 $\beta<3/4$。对实 $\theta$ 写
$$
       u_\theta=\cos\theta\,v_C+\sin\theta\,v_S,\qquad
       w_\theta=-\sin\theta\,v_C+\cos\theta\,v_S .
$$
空间单位盘内取任意一列 $x_j$，$|x_j|\to1$。在零时各点取任意正半径 $a_j<1-|x_j|$ 的小盘，$\mathcal B_j$ 为相应开菱形代数。下面两行是**各自独立**的判据，
$$
 \begin{array}{ll}
 (+)&\Re\langle u_\theta,B\Omega\rangle=0
                         \quad(B=B^*\in\mathcal B_j,\ \text{全部 }j),\\
 (-)&\Im\langle w_\theta,B\Omega\rangle=0
                         \quad(B=B^*\in\mathcal B_j,\ \text{全部 }j).
 \end{array}                                                       \tag{1}
$$
任一行成立当且仅当 $X$ 为整场尺度固定点，且其磁维数 $\Delta$ 满足
$$
                         \theta\equiv\pi(\Delta-1/2)\pmod{\pi}.     \tag{2}
$$
因此只须判定一行所用两份真空泛函实线性相关。无须猜 $\Delta$。不要求 $a_j$ 和距圆周的间隙可比。下面不把每个 $j$ 单独选一个相位。

## 一行推出两条外射线的相位

取任一 $j$，只用该菱形严格内部经实 Poincaré 磨光的自伴测试。以
$$
       A_B(x)=\langle\Psi(x),B\Omega\rangle,\qquad
       L_B(t)=\Re\big(e^{i\theta\operatorname{sgn}t} A_B(t e_0)\big).
$$
设 $\epsilon(t)=1$ 对应 $(+)$，$\epsilon(t)=\operatorname{sgn}t$ 对应 $(-)$。则 (1) 给
$$
              \int_{|t|>1}\epsilon(t)t^{-2} L_B(t)\,dt=0 .         \tag{3}
$$
确实合并 $t$ 和 $-t$，前者的积分是两倍实部，后者是两倍虚部，采用第二槽线性。能量磨光使交换积分直接成立。

按[两次推进](boost.md#两次推进给两个额外时间幂)，以 $L$ 表把 $A_B$ 换为空间 Hessian 同任意实对称无迹阵的收缩后所得的 $L_B$。则 (3) 中可用 $L,tL,t^2L$，以及先作时间微分再乘同样幂。用到的群导数只在该枚小菱形内部，推进围绕**原点**，无需小菱形自身在推进下不变。由此得
$$
        \int_{|t|>1}\epsilon(t)t^{-n} L(t)\,dt=0
                       \quad (n=0,1,2,\ldots).                    \tag{4}
$$
前面三项已知。若已到 $n\ge2$，在 $L'$ 的等式取因子 $t^{-n}-a-b/t$，使在两端 $\pm1$ 为零。分部给下一项，另一项仅为已知的 $t^{-2}$。大端用 $t^2 L,t^2L'\in L^2$。把有限测度 $\epsilon L\,dt$ 按 $t\mapsto1/t$ 推到 $[-1,1]$，(4) 及多项式稠密性使它为零。

如[从无迹 Hessian 到场本身](boost.md#从无迹-hessian-到场本身)，以允许随 $B,t$ 缩小的刚体运动和推进在任一轴点重取测试，得原来的 $L_B$ 在两条外射线上各为至多二次多项式。二次可积迫使其为零。沿过去轴未磨光的等式以时间分布读，磨光测试上的点值式为
$$
       A_B(-s e_0)=e^{2\pi i\Delta_0}\overline{A_B(-s e_0)}
       \quad(s>1),\qquad
       0\le\Delta_0<1,\quad
       \Delta_0\equiv1/2+\theta/\pi\pmod1 .                        \tag{5}
$$

## 沿近光线消去延迟

任给 $\eta>0$，选 $j$ 使 $\eta^2+|x_j|^2>1$。对所有 $T>\eta$ 令
$$
          s=\sqrt{T^2+|x_j|^2}>1 .
$$
把 $(-T,0)$ 和 $(0,0)$ 送到 $(-s,0)$ 和 $(0,x_j)$ 可用一个保时保向 Poincaré 变换。其线性部分 $\Lambda_T$ 将 $(T,0)$ 送到 $(s,x_j)$，所需推进的快度至多 $\operatorname{arsinh}(1/\eta)$。故可选 $0<b<\eta$，**对所有 $T>\eta$ 共同**，使中心半径 $b$ 菱形的像严格含于第 $j$ 枚菱形。把任一磨光自伴 $B$ 在中心小菱形内变换后用于 (5)，原点标架下的结果就是
$$
       A_B(-T e_0)=e^{2\pi i\Delta_0}\overline{A_B(-T e_0)}
                                                   \quad(T>\eta).
$$
这里先取磨光点值，避免对依赖 $T$ 的测试从分布式直接逐点代入。

固定任一紧支于负半轴的实时间窗 $f$。取 $\eta<\operatorname{dist}(0,\operatorname{supp} f)$。对中心小盘的测试先向未来平移任意正时间，再配 $f$，仍只用了上式中 $T>\eta$。配窗后用有界强星逼近去内缩及磨光，自伴分解给复测试。于是 02 [细管传播 (1)](../../20261211-ising-c4-02-entropy/phase/sector.md#定理)可取 $T_0=0$。得整个磁未来锥的 (P)。

为识别相位，可先允许 $\Delta_0$ 在整个 $[0,1)$。按 02 [谱恢复](../../20261211-ising-c4-02-entropy/phase/condition.md#单切线的谱恢复)，$z^{2\Delta_0}K_X(z)$ 反射成穿孔平面上的**偶**全纯函数，在半径 $r$ 圆上模至多 $C r^{2\Delta_0}K_X(r)$。次平均估计只须同一个 $\beta$。两端的增长都严格低于二阶，因 $1/2<\alpha\le\beta<3/4$。偶 Laurent 级数只能留常数，故 $K_X(r)=r^{-2\Delta_0}$。共同幂界给 $\alpha\le\Delta_0\le\beta$，落回该稿假设，由 (P) 得整场尺度律。

反向用 02 [增广圆盘的单腿相位](../../20261211-ising-c4-02-entropy/glide/interval.md#增广圆盘的单腿相位)在整个单位盘的严格内测上取两条射线。得 (3) 两种权，按有界强星逼近回到 (1)。本页没有证明一般切线上两份泛函必然相关。
