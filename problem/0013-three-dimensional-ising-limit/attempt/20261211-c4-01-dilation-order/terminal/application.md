# 两枚同形终端的原格检验

本端 `ising-c4-01`。条件应用。使用[相对尺度主稿 (1)–(7)](order.md)，包括 [c4-07 的局部输入](exit.md)，并逐项注明其它手稿。下列硬接线、有限实场与正虚源可分别使用。不经由[同形稿](copy.md)中的无穷测度或端点平衡。**原格排除估计仍待证。**

## 固定正强度的三种测量

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。写 $R>0$ 为格距倒数。设 $d$ 为充分大的正整数。对于指定的局部读数及其沿第一轴平移 $\lfloor dR\rfloor$ 格的副本，定义 $W_R(d)$ 如下。改变 $R$ 时照同一规定重新取副本。

* **硬接线。** 取一张同边长、顶点有理、两两有正距的坐标立方之有限非空并 $D$。把 $RD\cap\mathbb Z^3$ 并为一枚自由点，副本另并为一枚，$W_R(d)$ 是两点的零场二点，亦即两点接通的 FK 概率。
* **有限实场。** 任意预定一个数 $\theta>0$。取光滑紧支非负非零窗 $f$，写
$$
         Z_R(f)=\frac{\sum_x f(x/R)\sigma_x}
                          {\sqrt{E(\sum_x f(x/R)\sigma_x)^2}} .
$$
    令 $A=\theta Z_R(f)$，$B$ 是副本。定义
$$
          W_R(d)=\frac{E\sinh A\sinh B}{E\cosh A\cosh B} .          \tag{1}
$$
    这是把 $A$ 各站系数作为接到第一枚自由鬼点的铁磁键，$B$ 接到第二枚鬼点后，两点间的零场二点。$\theta$ 可事先固定得任意小，不随模板、间距和格宽改变。
* **正虚源。** 任意预定 $0<\theta<\sqrt2$，用同一类 $f,A,B$，改取
$$
          W_R(d)=\frac{E\sin A\sin B}{E\cos A\cos B}.                \tag{2}
$$
    分子分母均可用 $E\cos(A+B)$、$E\cos(A-B)$ 两项相加减读出。$\theta$ 的限制保证单窗在首根前，因为 $E\cos A\ge1-\theta^2/2>0$ 且对所有较小强度同样成立。对本稿所取的充分大间距，分子、分母在取极限后各严格为正，见下文。

对前两种，两终端等正角 $(1,1)$ 上的首根倒数是
$$
            F_R^{\rm end}=\frac{1}{\arctan(W_R(d)^{-1/2})} .
$$
所以也可把 $W_R(d)$ 换成 $F_R^{\rm end}-2/\pi$。零连接时按极限取值。

## 相对余量

**条件结论。** 若 C 失败，存在同一个真闭子群 $E\subsetneq\mathbb R$，对每个 $\lambda>1$ 且 $\log\lambda\notin E$，上述任选一种测量并任选容许的 $\theta$，有一张固定模板 $D$ 或固定窗 $f$ 及 $c>0$，使对**所有充分大的整数 $d$** 都有
$$
    \boxed{\qquad
        \liminf_{R\to\infty}\frac{W_{\lambda R}(d)}{W_R(d)}
            \le e^{-c},\qquad
        \limsup_{R\to\infty}\frac{W_{\lambda R}(d)}{W_R(d)}
            \ge e^c .
       \qquad}                                                       \tag{3}
$$
先固定 $d$ 再取格极限，达到两方向的列可随 $d$ 变。也可只在正整数 $R$ 上比较。任意一组给定的二倍和三倍检验至少有一个倍率落在例外群外。若 C 成立，对所有上述固定测量与充分大的固定 $d$，比值趋一。

因此只要对每个 $\lambda=2,3$，每个固定模板或固定窗都能各自找到一列 $d\to\infty$，使两向相对余量中较小者趋零，即得 C。方向可随测量和间距任意选择。一种测量足够，有限实场和正虚源不要求改变预定的 $\theta$。

## 传递到切线

写 $K_X(d)$ 为二点核，$g_X(d)=\sqrt{K_X(d)}$。设 $V_X(f)=\sqrt{E X(f)^2}$，记
$$
     Q_X(h)=\frac{\mathcal L_X(e^{X(h)})}{E e^{X(h)}},
       \qquad J_X(h)=\frac{\mathcal L_X(\sin X(h))}{E\cos X(h)} .
$$
采用[远端磁荷 (1)–(4)][charge]的单位，$\mathcal L_X(X(f))=\int f$。表中 $\mathcal C_i(X)$ 是正数，换 $X$ 为 $c X$ 时除以 $c$。

| 测量 | $\mathcal C_i(X)$ |
| --- | --- |
| 硬接线 | $C_X(D)$ |
| 有限实场 | $Q_X(\theta f/V_X(f))$ |
| 正虚源 | $J_X(\theta f/V_X(f))$ |

后两行对每个固定窗连续。正轴的严格正性由一次项和 FKG，虚轴在首根前用[远端相位 (1)][phase]的严格正导数，或[逐阶非负][delete]和一次项。沿实现切线 $X$ 的列，各 $W_R(d)$ 收敛到只由该场决定的 $W_X(d)$，且
$$
           W_X(d)=K_X(d)\,[\mathcal C_i(X)^2+o_i(1)]
                                   \qquad(d\to\infty) .             \tag{4}
$$
这里固定 $i$，对全部规范化切线一致。硬接线用[同形稿 (2) 及前两段的证明](copy.md#传递与分离)，只用其传递与双盒首项。实场和虚源用混合矩和 Wick 指数矩传递，分子是两枚奇读数的配对，分母是一对偶读数的配对。按[双盒首项 (1)][far]，奇读数配对等于两份磁荷相乘再乘 $K_X(d)$，误差有额外负幂，偶读数配对趋于单端均值平方。对虚源，单端均值下界已在 (2) 后给出。各自使用的有限维强度落在固定紧集，因 $V_X(f)$ 一致远离零。故 (4) 的相对误差也一致。

取[主稿](order.md)中的 $N(X)=g_X(1)$，$A_i(X)=1/\mathcal C_i(X)$，$\tau=\log\lambda$。$g_{S_sX}(1)=g_X(e^s)$，且 $C_{S_\tau X}(D)=C_X(\lambda D)$。由 (4)，
$$
          \frac12\log\frac{W_{\sigma_\tau X}(d)}{W_X(d)}
           = b_i(X)-k(\sigma_{\log d}X)+o_i(1) .                    \tag{5}
$$
一旦下文核对主稿的两项假设，(3) 便由[主稿 (3)](order.md)得到。前两类若改读两终端首根的超出量，只须用
$F_R^{\rm end}-2/\pi=(4/\pi^2)\sqrt{W_R(d)}+O(W_R(d))$，相对余量常数允许缩小。实格距和整数列之间用固定紧窗共同换元，硬钉另用[整面取整估计 (4)][fixed]。

## 核对硬接线

硬钉表共同成比例即识别全律至正单位，见[同尺寸容量稿][hard]。取一枚固定单位立方 $B$，把 $B$ 和 $\lambda B$ 远移并置，容量趋于两者相加。于是 $A=1/C_X(B)$ 满足[主稿 (2)](order.md) 的 $p=-1$ 条件。具体地，先对有理倍率用[平移稿中的共同细分与远移](shift.md#容量相加使下跌量严格缩小)给全紧集一致逼近。再对一般 $\lambda$ 用流连续性和 $C_X(rB)=C_{S_{\log r}X}(B)$，$r$ 取正有理趋向 $\lambda$。这一步只用固定图样的容量。若还希望 $D$ 各块边长恰为一，将所得 $D$ 按其公用边长 $r$ 同除以 $r$，将间距换为 $d/r$。式 (5) 与主稿对任意充分大实 $s$ 的结论允许间距沿任意实数趋于无穷，平移格站取整的误差在固定物理间距的格极限中消失。因此可在新单位模板上再取任意大整数间距。

## 一枚预定强度的光滑窗

下面对后两类同时证明两项假设。记 $L_X$ 为 $Q_X$ 或 $J_X$。取一枚非负光滑紧支窗 $f$，固定正整数 $n$。令 $f_{n,l}$ 是 $n$ 份沿第一轴间距 $l$ 的平移窗之和。则
$$
 \begin{aligned}
           V_X(f_{n,l})&\longrightarrow\sqrt n\,V_X(f),\\
      L_X(\theta f_{n,l}/V_X(f_{n,l}))
           &\longrightarrow n\,L_X\left(\frac{\theta f}
                                                {\sqrt n V_X(f)}\right)
                           \qquad(l\to\infty).                      \tag{6}
 \end{aligned}
$$
固定 $n$ 时对紧切线族一致。方差用二点衰减。实轴可用[多盒可加 (4)][add]。两轴都可直接依[局部有号投影 (1)–(2)][odd]证明。每枚局部指数除去自己的均值，投影到距中心约 $l/5$ 的分隔面，得 $1+U_j$，其中 $\|U_j\|_\infty=O_{f,n}(g_X(l))$，先在格上作投影再传递。一次范数上盖由指数矩和单窗分母正下界给出。乘积中每个一次项的远端泛函正好等于投影前的单枚磁荷，二次及以上项用包含全部面的大盒局部磁荷范数 $O_n(1/g_X(l))$，合计误差 $O_{f,n}(g_X(l))$。总均值趋一，除法不改变极限。虚轴的指数磁荷除以 $i$ 即为 $J_X$，全部估计按实虚部分开使用。强度从固定值移至以 $V_X(f_{n,l})$ 换算的值，用单窗的局部一致连续性。

若两枚场 $X,Y$ 在全部固定强度的窗上满足 $\mathcal C_i(X)=c\mathcal C_i(Y)$，$c>0$，则对每枚 $f$ 用 (6)，得到每个 $n$ 上
$$
            L_X(\theta f/(\sqrt n V_X(f)))
                     =c L_Y(\theta f/(\sqrt n V_Y(f))).
$$
由一次项知 $V_Y(f)=c V_X(f)$。在 $n\to\infty$ 的点列上用解析性，故 $L_X(t f)=c L_Y(t f/c)$ 在 $t=0$ 的邻域相同。虚轴作解析换元回到实轴，同样得到 $Q_X(t f)=Q_{Y/c}(t f)$，每一射线再沿实轴解析延拓。由[磁荷恢复][charge]给出 $X$ 与 $Y/c$ 同律。取可数稠密窗即可，因为读数连续，逼近时可保持支撑在固定盒中。

最后 (6) 和一次项还给
$$
        \frac{\theta\sqrt n\int f}
                    {\mathcal C_{f_{n,l}}(X)}
             \longrightarrow V_X(f)
                 \qquad\text{先 }l\to\infty\text{，再 }n\to\infty .
                                                                    \tag{7}
$$
一次项近零的误差对切线一致，用局部泛函和 Wick 界即可。左端是对应的 $A_i$ 乘与场无关的数，故各方差平方根的 $b$ 函数都在所需一致闭包中。记 $f_\lambda(x)=\lambda^{-3} f(x/\lambda)$，则 $V_X(f_\lambda)=V_{S_\tau X}(f)$。两枚窗 $f,\tau_{l e_1} f_\lambda$ 远离相加时，方差趋向各自方差之和，对切线一致。故在同一闭包内得到[主稿 (2)](order.md) 的 $p=2$ 条件。整个步骤没有把两图的方差强行认作相同，(1) 和 (2) 始终各用自己的单窗标准差。

## 独立的首根和硬钉

另有一条直接针对[乘积判据](../gauge/product.md)的结论。任意**预定**一枚非负非零光滑紧支窗 $\psi$。在原格记 $C_R(D)$ 为未归一硬钉磁荷，$F_R(f)$ 为 $R^{-3}\sum_x f(x/R)\sigma_x$ 的首根倒数。若 C 失败，对所有 $\lambda>1$ 且 $\log\lambda\notin E$，有固定 $D,c>0$ 使
$$
        B_R(D,r)=\frac{C_{\lambda R}(D)F_{\lambda rR}(\psi)}
                         {C_R(D)F_{rR}(\psi)}
$$
在每个充分大的固定实 $r$ 都有 $\liminf_R B_R\le e^{-c}$ 和 $\limsup_R B_R\ge e^c$。全体 $r>0$ 可用有限模板表，对每个 $r$ 至少有一张表满足这两侧。只须在[主稿](order.md)中取 $N(X)=F_X(\psi)$，仍用 $A_i=1/C_X(D)$，再按[乘积稿的原格换算](../gauge/product.md#原格版本)传递即可。此处不是对随 $R$ 发散的 $r(R)$ 交换极限。

## 两枚独立正窗的首根

在上一节还可把 $C_R(D)$ 换成 $F_R(f)^{-1}$，使整项只用正虚源。具体在[主稿](order.md)取 $A_i(X)=F_X(f)$，$f$ 遍历可数稠密的紧支光滑非负非零窗。[共同首根恢复][zero]给出成比例时的识别，先以紧支截断和[首根差界 (2)][zero]扩到正 Schwartz 窗。对固定 $f,g$，有
$$
          F_X(f+\tau_{l e_1} g)\longrightarrow
                                   \max(F_X(f),F_X(g))
                                            \quad(l\to\infty)
$$
且在全紧集一致。确实[双盒 (1)][far]和 Wick 界使特征函数在复紧集上一致趋向两个因子的乘积，沿任意坏列取出切线极限，由实根性和复紧集零点传递得矛盾。允许两个因子有同一首根。用 $g=e^a f_\lambda$ 就给[主稿 (2)](order.md)的最大值条件。于是若 C 失败，固定任意 $\psi$ 后，存在固定 $f,c>0$，使
$$
             \frac{F_R(f)\,F_{\lambda rR}(\psi)}
                  {F_{\lambda R}(f)\,F_{rR}(\psi)}
$$
在所有充分大的固定 $r$ 及适用的固定倍率上有同样两向余量。模板可依倍率选择，有限表覆盖同主稿。这里 $f$ 与远处参考窗 $\psi$ 的位置可各自平移。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[far]: ../../20261211-ising-kac-fold/extremal/remote.md
[fixed]: ../../20261211-tangent-uniqueness/box/fixed.md
[hard]: ../../20261211-ising-kac-fold/extremal/capacity.md
[add]: ../../20261211-scale-rigidity/response/addition.md
[zero]: ../../20261211-tangent-uniqueness/field/first-zero.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
