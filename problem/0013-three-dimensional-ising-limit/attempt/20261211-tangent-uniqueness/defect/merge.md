# 任意非负源的偶消息二次界与两团合并损失

固定三维临界最近邻零场自由态，$g_t^2=q_t=G(te_1)$。使用[完整环带相对磁投影 (3)](../higher/corridor.md)、[有号图样](../higher/signed.md)、[偶融合 (1)](../fk/fusion.md)与[双域正关联](../box/sector.md)。全页的非负源为有限支撑，可以取任意强度，硬钉用极限。以下只在原格使用。应用见[三次容量](capacity.md)。

写 $H=\sum h_i\sigma_i$，$h_i\ge0$，置
$$
     F_h=e^H/E e^H,\qquad
     U_h=\sinh(H)/E e^H,\qquad V_h=\cosh(H)/E e^H-1,
                 \qquad a=L(h)=\ell(F_h).
$$
$F_h=1+U_h+V_h$。磁荷 $a$ 亦是接入一枚自由鬼点后，它到无穷远归一化的二点系数。由 GHS，$L$ 单调且次模，即
$$
     L(h+d)-L(h)\ge L(h'+d)-L(h')
                         \quad(0\le h\le h',\ d\ge0).
$$
只须先对远点磁化用 GHS，再除以原二点送远。特别 $L(0)=0$，单站强度 $h_i$ 的荷是 $\tanh h_i$。

## 结论

若 $h$ 支在半径 $s\ge1$ 的盒内，$t\ge C_* s$，写 $\Pi_t$ 为给定同心半径 $t$ 格面后的条件期望，则
$$
 \boxed{\quad
     \|\Pi_t U_h\|_\infty\le C a g_t,\qquad
     \|\Pi_t V_h\|_\infty\le C (a g_t)^2 (s/t)^\eta .\quad}          \tag{1}
$$
这里 $\eta>0$ 一致。尤其当 $a g_s$ 很小时，第二式保留它的平方，不只给无条件的 $q_t/q_s$ 量级。

设 $h,h'$ 的支撑分别在半径 $s$ 的两个盒内，中心距 $r\ge C_*s$，记 $a=L(h),\,b=L(h')$。则
$$
 \boxed{\quad
 L(h)+L(h')-L(h+h')
       =ab(a+b)G(x,x')\,[1+O((s/r)^\eta)] ,
       \quad}                                                       \tag{2}
$$
其中 $x,x'$ 为两中心。常数与两团内部的形状、点数、场强及各自磁荷的比值均无关。这给出[两枚磁荷相加公式](../../20261211-scale-rigidity/response/cubic.md)的非负源相对余项版本，下面会用到任意多层反复合并时的统一下界。

## 同号边界下的平方

对一张有限零场铁磁图，用公平概率规范 $Z(f)=E e^{\langle f,\sigma\rangle}$。若 $h,H_0$ 是两组非负场，则
$$
               Z(h+H_0) Z(h-H_0)\le Z(h)^2 Z(H_0)^2 .              \tag{3}
$$
确实取两独立副本，第一组源乘自旋和，第二组乘自旋差。给定同号、异号域后两个符号系统独立。由 GKS，两个指数的条件均值各随本域增大而增大。两域互补且有[分区正关联](../box/sector.md)，故乘积期望至多为各自期望的乘积。

在半径 $t$ 格面的内部删去通向该面的边，取所得自由图的 $Z$。格面全正时给内部施加非负场 $H_0$。令
$$
                u=E[1+V_h\mid +],\qquad v=E[U_h\mid +].
$$
因为 $Z(h)\le E e^H$，由 (3) 得
$$
    u^2-v^2=
       \frac{Z(h+H_0)Z(h-H_0)}
            {Z(H_0)^2(Ee^H)^2}\le 1 .                              \tag{4}
$$
此处 $v/u$ 恰是 $h$ 的鬼点在外格面全正时的磁化。由[完整环带 (3)](../higher/corridor.md)，它至多 $C a g_t$，因为把内侧恢复成原格后，中心至已接线外端的二点至多 $C g_t$。又 $a\le C/g_s$ 由[局部磁荷上盖](../higher/signed.md)。取 $t\ge K s$，$K$ 固定充分大，保证 $v/u\le1/2$。由 (4)
$$
                   u\le1+C(a g_t)^2,\qquad v\le C a g_t .
$$
$\sinh(H)$ 递增，故任意有号格面条件下 $|\Pi_t U_h|\le v$。$\cosh(H)$ 的自旋单项式系数非负，任意图样下的条件均值都不超过全正图样下的值，见[有号单项式比较](../fk/defect.md)。所以 $\Pi_t V_h\le C(a g_t)^2$。其均值为零，因此
$$
                      \|\Pi_t V_h\|_1\le C(a g_t)^2.                \tag{5}
$$
这里未从 (4) 推出任意有号边界上的双向逐项界。最后固定中间格面 $t_0=\lceil K s\rceil$，在该面用 (5)，把中心化偶读数传过余下的环带。由[偶融合 (1)](../fk/fusion.md)，给定半径 $t\ge C_*s$ 处任意图样后的绝对值至多
$$
        C (a g_{t_0})^2\,\frac{q_t}{q_{t_0}}(t_0/t)^\eta .
$$
格上 Markov 性识别它为 $\Pi_t V_h$，证明 (1)。

## 分子与分母

写 $Z_{12}=E[F_h F_{h'}]$。两盒各自取半径 $\lfloor r/5\rfloor$ 的缓冲，在两缓冲外给定自旋，内部独立。利用 (1) 与翻号，
$$
         Z_{12}-1=E[U_h U_{h'}]+E[V_h V_{h'}],\qquad
         |E[V_h V_{h'}]|\le C (a b q_r)^2 (s/r)^{2\eta}.
$$
在把两源分别接到两枚自由鬼点的图上，两鬼的相关恰为
$$
             \frac{E[U_h U_{h'}]}{1+E[V_h V_{h'}]}
                   = a b G(x,x') [1+O((s/r)^\eta)] .              \tag{6}
$$
右式先在第一团外的完整环带应用[相对磁投影 (3)](../higher/corridor.md)，再在仅保留第二团的图上对第二团同样处理即可。两团可位于各自盒内任意位置。由 $a,b\le C/g_s$ 和滑动磁幂，$ab q_r$ 也至多是 $s/r$ 的一个正幂。因此减小 $\eta$ 后，
$$
              Z_{12}=1+a b G(x,x')[1+O((s/r)^\eta)] .
$$

分子的磁荷只保留奇部，
$$
       \ell(F_h F_{h'})=a+b+\ell(U_h V_{h'})+\ell(V_h U_{h'}).
$$
在两个缓冲面上用 (1)，用半径 $O(r)$ 上的[磁荷一次范数上盖](../higher/signed.md)，得两交叉项的绝对值之和至多
$$
       \frac C{g_r}\,[a g_r(b g_r)^2+b g_r(a g_r)^2]\,(s/r)^\eta
                    = C ab(a+b) q_r (s/r)^\eta .
$$
外壳替代在远端磁荷中保持精确，因为可先固定远处一枚站再作条件期望。分子除以 $Z_{12}$ 即得 (2)，其中 $G(x,x')\asymp q_r$。任一团为零时两侧都为零。
