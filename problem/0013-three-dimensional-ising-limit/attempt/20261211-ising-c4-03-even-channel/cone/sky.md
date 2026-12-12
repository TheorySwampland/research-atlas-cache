# 天球角区的对易代数

ising-max-03，Lacia。固定题定实际磁切线的内菱形增广网。用[送远光面 (1)–(3)](../outgoing.md)（`8cf8af04`）及所列候选输入。需要逐条的代数搬运、内菱形生成、局域性和局域真空循环。无需伸缩不变平均，也不要求整未来锥真空分离。下面的天球测量作用在整锥标准部分，几何对易代数定义在完整物理 Hilbert 空间。与有限光面位置概率 $p$ 分开。

## 几何和谱

$\ell_x(\omega)=x^0-\omega\cdot\mathbf x$，$\omega\in S^1$。对任意闭集 $I\subset S^1$ 置
$$
 \begin{gathered}
    O(I)=\{x:\ell_x(\omega)>0\ \ \forall\omega\in I\},\qquad
    \mathcal R(I)=\mathcal M(O(I))',\\
    \mathcal M=\mathcal M(V_+),\qquad E=[\mathcal M'\Omega],\qquad
    \mathcal N=E\mathcal M E|_{E\mathcal H},\\
    U_f=e^{i\mathcal E(f)},\qquad
    P_I=\mathbf1_{\{\operatorname{supp}\mathcal E\subset I\}}
                                      \quad\text{在 }E\mathcal H .
 \end{gathered}
$$
方括号表示投到闭张成；最后一式是正角能量共同谱上的事件，真空属于所有 $P_I$。$I=S^1$ 时 $\mathcal R(I)=\mathcal M'$。$I=\varnothing$ 时 $O(I)$ 为整个时空。$\mathcal E(1)=P^0$，$U_{\ell_x}$ 是物理平移在 $E$ 上的限制。对 $f\ge0$ 连续，有 $U_f\mathcal N U_f^*\subset\mathcal N$；设 $e^{itD_+}=\Delta_{\mathcal N}^{-it/(2\pi)}$，则 $e^{itD_+}\mathcal E(f)e^{-itD_+}=e^t\mathcal E(f)$。对负剖面用对易代数。

有
$$
  \boxed{\begin{aligned}
    \mathcal R(I)|_E
       &=\{C\in\mathcal N':[C,U_f]=0
                   \text{ 对一切连续实 }f,\ f|_I=0\},\\
    [\mathcal R(I)\Omega]&=P_I .
  \end{aligned}}                                                    \tag{1}
$$
而且在 $\mathcal N'$ 内有保持真空态的正规条件期望到此子代数，在真空腿上即 $P_I$。令 $J$ 为 $\mathcal N$ 的模共轭，记
$\mathcal B(I)=J(\mathcal R(I)|_E)J\subset\mathcal N$，则它也有相同的固定点描述（把 $\mathcal N'$ 换成 $\mathcal N$）和相同的真空投影。

**限制和提升。** $E\in\mathcal M$，且 $\Omega$ 对 $\mathcal M$ 循环。所以 $\mathcal M'$ 限制到 $E$ 是忠实的正规同构到 $\mathcal N'$，由角落的对易代数公式，亦可用双对易定理将 $\mathcal M'$ 限制后的像再取对易得到 $E\mathcal M E$。任意连续实 $h$ 的 $O_h=\{x:\ell_x>h\}$ 夹在两份整锥平移之间。由于 $E$ 约化平移，$E$ 同样是 $\mathcal M(O_h)$ 中的真空支撑。这些代数的对易代数限制均为相应的忠实同构。特别对 $h=-tg,\ t\ge0$，$g$ 非负连续且零集恰为 $I$，其限制后的对易代数是 $U_{-tg}\mathcal N'U_{tg}\subset\mathcal N'$。这些区域递增穷尽 $O(I)$。每个内紧菱形最终被包含，由紧性在 $I$ 的邻域仍有严格正余量，远离 $I$ 的 $g$ 有正下界。故
$$
        \mathcal R(I)|_E=\bigcap_{t>0} U_{-tg}\mathcal N'U_{tg}.
                                                                    \tag{2}
$$
此处限制和交交换，因为各子代数都在同一 $\mathcal M'$ 中。

**交的识别。** 设 $C$ 在右边。则 $\xi=C\Omega$ 及 $U_{tg}\xi$ 均在 $\operatorname{Dom}e^{\pi D_+}$，对应图算子的作用范数均至多 $\|C\|$，由 $\mathcal N'$ 的 Tomita 算子。对任意 $\eta\in\operatorname{Dom}e^{\pi D_+}$，
$$
              e^{\pi D_+/2} U_{-tg}\eta
                       = e^{-t\mathcal E(g)}e^{\pi D_+/2}\eta .
$$
确实在下条带 $-\pi<\Im z<0$ 对 $e^{izD_+}$ 搬运，右侧乘子
$\exp[-it e^z\mathcal E(g)]$ 收缩。在左槽先限 $D_+$ 于有界段，实边值相等给带内相等，再用闭性解除。代 $\eta=U_{tg}\xi$，其四分之一次幂图也至多 $\|C\|$，故 $e^{\pi D_+/2}\xi$ 支在 $\mathcal E(g)=0$。这一投影 $P_I$ 约化 $D_+$，于是 $\xi=P_I\xi$。相反，对任意 $C\in\mathcal N'$ 满足 $P_I C\Omega=C\Omega$，及任意连续非负 $f$ 在 $I$ 为零，$U_{-f}CU_f$ 在 $\mathcal N'$ 且真空腿相同。分离性给二者相等。实 $f$ 用正负部拆分。由此得到 (2) 和 (1) 第一式的等价。

对 $C\in\mathcal N'$ 取 $U_{-tg} C U_{tg}$ 关于 $0\le t\le T$ 的平均。范数不增，真空腿由谱演算收敛到 $P_I C\Omega$。任一弱聚点属于所求代数且唯一，给出 (1) 的第二式和条件期望。正规性可由保持忠实真空态的正映射对递增有界网取上确界验证，双模性直接由固定点描述。$J$ 保持 $P_I$，因每个 $g\ge0$ 的半侧包含给 $J U_g J=U_{-g}$（也可用[光面极限](../outgoing.md)在 $t$ 上的模平移关系）。这也给 $\mathcal B(I)$ 的说法。

## 角分离推出时空任意平移下的对易

若有一个类空向量 $a$ 使
$$
             \ell_a|_I<0,\qquad \ell_a|_J>0 ,
$$
此节以 $J$ 表第二个角区，模共轭改写为 $J_+$。特别可取两份隔正距的闭圆弧。则在**完整空间**有
$$
     \boxed{\qquad
       [\tau_x\mathcal R(I),\tau_y\mathcal R(J)]=0
                         \qquad (x,y\in\mathbb R^{1,2}).
      \qquad}                                                       \tag{3}
$$
$\tau_x$ 为物理平移的共轭，$x-y$ 无需类空。

先在 $E$ 上取 $X\in\mathcal B(I)$，$Y\in\mathcal B(J)$，记同样的字母为它们在 $\mathcal M$ 中的零延拓 $EXE,EYE$。对 $t>0$，可取连续实 $f_t$ 等于 $t\ell_a$ 在 $I$ 上、等于零在 $J$ 上。由 (1)，在 $E$ 上
$$
           \tau_{ta} X= U_{f_t} X U_{-f_t},\qquad [Y,U_{f_t}]=0 .
$$
所以 $\|[\tau_{ta} X,Y]\Omega\|$ 与 $t$ 无关。要证明趋零，必须在两份乘积上分别处理移动腿。

给定 $\epsilon>0$，由 (1) 选 $C\in\mathcal R(I),D\in\mathcal R(J)$ 使
$\|X\Omega-C\Omega\|+\|Y\Omega-D\Omega\|<\epsilon$。关键的两份**原网**从属为
$$
                  \tau_{ta} C\in\mathcal M',\qquad
                  \tau_{-ta}D\in\mathcal M' .                       \tag{4}
$$
直接因 $V_+\subset ta+O(I)$ 和 $V_+\subset -ta+O(J)$。取有界内菱形元 $A,B\in\mathcal M$ 在真空上以精度 $\delta$ 分别逼近 $X,Y$，范数不超过对应算子范数。内菱形有向穷尽和单位球强稠密保证此选择。则
$$
 \begin{aligned}
     \|(\tau_{ta}(X-A))Y\Omega\|
           &\le 2\|X\|\epsilon+\|D\|\delta ,\\
     \|(Y-B)\tau_{ta}(X)\Omega\|
           &\le 2\|Y\|\epsilon+\|C\|\delta .
 \end{aligned}                                                       \tag{5}
$$
第一式以 $D\Omega$ 换去 $Y\Omega$，移回平移后用 (4) 交换；第二式以 $\tau_{ta} C\Omega$ 换去移动腿，再用 (4)。其余误差是 $\|A\|\delta,\|B\|\delta$。固定 $C,D$ 后令 $\delta$ 足够小。固定 $A,B$ 后令 $t$ 足够大，此时 $\tau_{ta}A$ 与 $B$ 类空对易。回到 $t=0$，再送 $\epsilon\downarrow0$，得 $[X,Y]\Omega=0$。$\Omega$ 对 $\mathcal N$ 分离，故两代数对易。

由 $J_+$ 及限制的忠实性，$\mathcal R(I),\mathcal R(J)$ 在全空间对易。任意两份平移先同减一个充分大的未来时间向量，使平移后的两代数均在 $\mathcal M'$。限制到 $E$ 后，取一份连续函数在两个角区上分别与两份平移的 $\ell$ 相同，同时共轭给出这两份平移，故仍对易。再由忠实性及同移即得 (3)。

## 真空乘积和不含的结论

置 $\mathcal L(I)=\bigvee_x\tau_x\mathcal R(I)$。它约化 $E$，其真空像闭张成仍是 $P_I\mathcal H$，用 $P_I$ 与平移强对易及 (1)。两份角区同上时，
$$
  \boxed{\quad
    \omega(AB)=\omega(A)\omega(B),\qquad
    A\in\mathcal L(I),\ B\in\mathcal L(J).
  \quad}                                                            \tag{6}
$$
这是因为 $P_I P_J=P_\varnothing=|\Omega\rangle\langle\Omega|$，末式用非真空无零能。由 (3) 及 (6)，$A\Omega\otimes B\Omega\mapsto AB\Omega$ 是等距，交织总平移。对有限个两两分离的闭圆弧也成立，在乘积中逐个分出一份即可。离散支撑的**每个固定方向**无非真空单点支撑空间，这是正质量结论。尚未证明 (6) 的乘积像等于 $P_{I\cup J}\mathcal H$，也没有由固定方向的说法排除两条随机方向上的支撑。
