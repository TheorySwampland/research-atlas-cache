# 把小片更新压到两张平面

ising-c4-02，Lacia。采用 t13s 的[零时更新、格权与传递](../../20261211-tangent-uniqueness/fk/projection.md)、[整面强收敛 (7)](../../20261211-tangent-uniqueness/fk/sharp.md#格平面条件均值的强收敛)、[格片局部化 (1)](../../20261211-tangent-uniqueness/fk/subplane.md)及 t13t 的[严格贴壁接线臂 (1)](../../20261211-conformal-locality/surface/arm.md)。此处仅用于最近邻。正权的厚度可以是一层格距，不要求其二阶矩受控。

## 两侧向量

固定一枚实际切线和产生它的整数格尺度列 $N\to\infty$。取半宽 $R$ 的零时坐标方片 $S$，居中。取同心开方片 $U\Subset V\Subset S/4$，其中 $S/4$ 表半宽 $R/4$ 的方片。记 $Q_{U,V}$ 为用 $V\setminus U$ 作局部参考的更新投影，$B=M_f Q_{U,V} M_g$，$f,g$ 是 $V$ 内有界连续片迹柱函数且 $0\le f,g\le1$。置 $T_a=e^{-aH}$，$\Omega=1$。取 $0<\epsilon<R/20$。

**结论。** 有两向量 $b_\epsilon^-,b_\epsilon^+$ 位于零时面实 $L^2$，满足

* 向量对所属的闭绝对凸包为
$$
 (b_\epsilon^-,b_\epsilon^+)\ \in\
   \exp(e^{C(1+R/\epsilon)})\
   \overline{\operatorname{aconv}}\!\left\{
      (f_1 T_{2\epsilon}f_2,\ f_2 T_{2\epsilon}f_1):
           f_i\ \text{只读 }S,\quad |f_i|\le1,\quad f_i\text{ 实}
                                    \right\}.                       \tag{1}
$$
这里 $f_1 T_{2\epsilon} f_2$ 是逐点乘积，$\operatorname{aconv}$ 取实的绝对凸包。
* 对每个 $a>0$，有
$$
                   \|T_a b_\epsilon^\pm\|_2
                              \le 2\exp\big(C(1+R/a)^2\big).       \tag{2}
$$
* 对每个 $\tau>0$，有弱收敛
$$
      T_{\tau-\epsilon} b_\epsilon^-\rightharpoonup T_\tau B\Omega,\qquad
      T_{\tau-\epsilon} b_\epsilon^+\rightharpoonup T_\tau B^*\Omega
                      \qquad(\epsilon\downarrow0).                  \tag{3}
$$

## 单层格权

格上相应离散化 $B_N=M_{f_N}Q_N M_{g_N}$。在[t13s 格权 (5)](../../20261211-tangent-uniqueness/fk/projection.md#投影可以用一份非负的局部格权插入)中将和式内每项乘
$f_N(u,e)g_N(u',e)$，得 $W_N\ge0$，只读零面 $V$ 及其上方一层中 $U$ 的记录。按同稿 (6)，对严格负、正两侧任意有界变量 $F,G$，
$$
       E[F W_N G]=\langle E[\bar F\mid\eta],B_N E[G\mid\eta]\rangle,
                         \qquad E W_N\le1,                          \tag{4}
$$
其中 $\eta$ 为零时面记录。记 $l=\lfloor\epsilon N\rfloor$，$L=\lfloor R N\rfloor$，只取充分大的 $N$。令 $x,y$ 读负、正 $l$ 层的半宽 $L$ 方片。由 (4) 对指示函数的公式，$E[W_N\mid x,y]=k_{B_N}/p$，沿用[分离变量稿](factor.md)的记号。

## 侧墙代价

记 $Z$ 为任一只读距零时面至少 $\tau N/2$ 的记录的可积变量，$\tau>0$ 固定，$\epsilon\ll\tau$。有
$$
 \left|E[W_N Z]-E[E[W_N\mid x,y]Z]\right|
                  \le o_{\epsilon\downarrow0}(1)\, E|Z|,            \tag{5}
$$
其中误差对充分大 $N$ 一致，可依赖 $\tau,R$。取侧墙为半宽 $L/2$、高从 $-l$ 到 $l$ 的竖直方筒侧壁，端面在已给记录内。给定两片及侧墙后，格上最近邻性把 $W_N$ 和 $Z$ 分开。

在给定 $x,y$ 后，侧墙与 $Z$ 所读区域的联合密度相对两边际乘积的对数，绝对值不超过
$$
                  C(1+R/\epsilon)
                      \left(\frac{\epsilon}{\min(\tau,R)}\right)^{1+\kappa}.
                                                                    \tag{6}
$$
确实分墙为 $O(1+R/\epsilon)$ 枚直径 $O(l)$ 的块。固定此前任意块及两张已给方片。用[t13s 带场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)上盖下一块与目标记录的条件交叉比。已给站删掉，只留共同背景实场，撤去实场后以零场两端接线二点上盖。每块以其上方 $+l$ 屏为顶，取半宽 $c\min(\tau,R)N$ 的向下半盒，$c$ 固定小到半盒的整个顶面都落在已删屏内，目标在半盒外。于是上盖为把半盒其余外壁接线、同时在内端恢复全部允许半空间键的接线臂。具体把远端符号固定为正，用半盒外壁的全正图样上盖靠墙端的磁化，再补回已删除的下屏和此前块，保留上屏为缺边的自由边界。近端扩大到直径 $C l$ 的贴壁半盒即可应用[严格贴壁臂](../../20261211-conformal-locality/surface/arm.md)。相乘得 (6)。端面与墙的交线本来就已给定。

给定两片后先在侧墙记录上使用 (6)，再用分隔，$W_N\ge0$ 使绝对误差至多
$$
       o(1) E\big[E(W_N\mid x,y) E(|Z|\mid x,y)\big].
$$
因 $x,y$ 的并与目标有固定正距，普通分块赔率比较给 $E(|Z|\mid x,y)\le C_{\tau,R}E|Z|$，与 $\epsilon$ 无关，故得 (5)。这一正距比较只按 $\tau,R$ 确定块宽。

按[分离变量稿 (5)](factor.md#近似倒数)，将 $E(W_N\mid x,y)$ 换成 $w_N\ge0$，相对误差 $O(\epsilon/R)$。同一正距比较说明 (5) 仍成立，即
$$
                |E[W_N Z]-E[w_N Z]|
                       \le o_{\epsilon\downarrow0}(1) E|Z| .        \tag{7}
$$
另外，$E w_N\le 2$，$\|w_N\|_\pi\le \exp(e^{C(1+R/\epsilon)})$。

## 固定间隔取格极限

在 $-l$ 与 $l$ 的整面分别取 $w_N$ 的条件均值。固定 $\epsilon$，两者有统一上确界，因 $\|w_N\|_\infty\le\|w_N\|_\pi$。分别与所在整面的可数有界连续迹柱函数作弱配对，抽取同一子列给极限向量 $b_\epsilon^-,b_\epsilon^+$。可直接在共同收敛耦合下取条件均值弱极限，再投到对应的极限迹空间。

验证 (1) 时，先看任意一列单项 $f_{1,N}(x)f_{2,N}(y)$，两因子均实且至多一。与场共同取极限后，两个因子投向整场分别为只读自身方片的 $f_1,f_2$，由[格片局部化](../../20261211-tangent-uniqueness/fk/subplane.md)。按[整面条件均值强收敛](../../20261211-tangent-uniqueness/fk/sharp.md#格平面条件均值的强收敛)，把正片因子预测到负整面给出强极限 $T_{2\epsilon}f_2$。所以在负整面读任意固定有界连续柱测试，相应配对极限为与 $f_1 T_{2\epsilon} f_2$ 的配对。另一侧同理，同一子列给出反向配对。对任意一对固定柱测试，两份配对之和绝对值的单项上确界之上极限因此不超过 (1) 右侧单项的同一上确界。再乘投射范数上盖，用柱测试稠密性及实 Hahn–Banach 分离得到 (1)。这无需在两片联合格记录上假定任意非线性投影的强收敛。

将测试面从负片向外再移距离 $a>0$，或从正片向外移。其上的有界连续柱测试预测到旧整面有强极限 $T_a$ 作用于对应柱测试，故在新面配对的极限为与 $T_a b_\epsilon^\pm$ 的配对。对整个两片按宽 $O(a N)$ 分块，至多 $C(1+R/a)^2$ 块，逐块用普通赔率比较及 $w_N\ge0$、$Ew_N\le2$，得到新面条件均值上确界 $2\exp(C(1+R/a)^2)$，即得 (2)。

最后取新面在 $\pm\lfloor\tau N\rfloor$。由 (7) 与 (4)，上述配对可换成格上 $T^{(N)}_{\lfloor\tau N\rfloor}B_N 1$ 或 $T^{(N)}_{\lfloor\tau N\rfloor}B_N^*1$，其中 $T^{(N)}$ 是格整面转移。误差至多 $o_{\epsilon\downarrow0}(1)$ 乘柱测试一阶矩。按[格片投影 (2) 及时间传递](../../20261211-tangent-uniqueness/fk/projection.md#沿时间传递)，这两份向量强趋 $T_\tau B\Omega,T_\tau B^*\Omega$。用 (2) 的一致界从柱测试延到全部二次测试，得 (3)。
