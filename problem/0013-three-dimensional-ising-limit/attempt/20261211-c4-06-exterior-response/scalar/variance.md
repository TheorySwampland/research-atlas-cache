# 两次位置差的倒数关系

本端 ising-c4-06，Lacia。以[三变量式](triple.md)、该稿的剪切参照及 [07 完整向量等式](../../20261211-ising-c4-07-radial-comparison/global/vector.md)为候选输入。仍用伸缩不变概率。记 $A_t=G(e^{itu})$，$u$ 是位置，$A=\pi D/4$ 不带下标。所有 $\mu$ 值相互交换。定义

$$
        V(t)=\langle Z_1,(1-|A_t|^2)Z_1\rangle ,
        \qquad L(t)=A t^2-V(t)\qquad(t>0).
$$

本页只在正长度带上使用 $Z_1$。差的单次模平方受 $t^2\Lambda^2$ 控制，故定义有限。

## 结果

$$
 \boxed{\quad
       V(t)-t^5 V(1/t)=A t^2(1-t),\qquad
       L(t)=t^5 L(1/t)\ \ge0 .
       \quad}                                                       \tag{1}
$$

$V$ 是对同一谱点上的标量概率 $p$ 作两次独立抽样，读取 $1-\cos(t(u-u'))$ 后用 $Z_1$ 的模平方积分。这一用法不把 $p$ 换成平均边际。

另记
$J_0=\langle Z,(1-|A_1|^2)Z\rangle=2B-\|\nu(1)Z\|^2$，$B$ 见[三变量 (1)](triple.md)。则

$$
 \boxed{\begin{aligned}
      B&\le J_0\le 2B,\\
      L(t)&=A t^3-J_0 t^4+O(t^{9/2})\qquad(t\downarrow0),\\
      \tfrac14\|\Lambda^2 Z_1\|^2&=3A/4+2 F(1,0,-1)-J_0 .
 \end{aligned}}                                                     \tag{2}
$$

最后一行是与[全范数式 (2)](../../20261211-ising-c4-08-even-spectrum/norm.md)相容的软端读数。(1) 给所有动量，证明先给有相同总动量的交叉式。

## 同一总动量的条件协方差

取非零实数 $a,b,c,d$，满足 $a+b=c+d=v$。定义

$$
 \begin{split}
   W(a,b)&=\nu(a)Z_b/a^2,\qquad
   K(a,b;c,d)=\langle W(a,b),W(c,d)\rangle,\\
   C(a,b;c,d)&=
       \frac{\langle Z_b,(A_{c-a}-A_{-a}A_c)Z_d\rangle}{a^2c^2}.
 \end{split}
$$

分子内部的算子就是 $e^{iau},e^{icu}$ 在 $p$ 下的协方差。其模至多 $|ac|\Lambda^2$。故 $C$ 可作为整个差来积分；固定 $v$ 时它也为正半定核。加下标零表示[剪切参照](triple.md#只含剪切的参照)的量，$\Delta$ 表真实量减此参照。则

$$
     \boxed{\quad
          \Delta C(a,b;c,d)=\Delta C(b,a;d,c).
          \quad}                                                   \tag{3}
$$

**代数。** 记 $F$ 为三变量余项。由
$\nu(a)^*\nu(c)=\nu(-a)+\nu(c)-\nu(c-a)-(A_{c-a}-A_{-a}A_c)$
及 $b-d=c-a$ 得

$$
   \Delta K(a,b;c,d)
       =F(b,c,-d)+F(d,a,-b)-\Delta C(a,b;c,d).                     \tag{4}
$$

确实 $c-a$ 那一项的三变量余项为零，另两项的前因子都是 $a^2c^2$。内积按第二槽线性，所有这些矩阵元由反射和实结构的复合保持，均为实。

另一方面，完整向量式给 $W(a,b)=\mathscr R(v) W(b,a)+\mathcal E(a,b)$。参照中 $\mathscr R$ 可直接取两列内部的自伴酉，因为参照只含这两列。故

$$
 \begin{split}
   K(a,b;c,d)-K(b,a;d,c)
     ={}&\langle \mathcal E(a,b),W(c,d)\rangle
          +\langle W(a,b),\mathcal E(c,d)\rangle\\
        &-\langle\mathcal E(a,b),\mathcal E(c,d)\rangle .
 \end{split}                                                       \tag{5}
$$

最后一项在两套数据相减时消失。看第一项。按真实正行除以 $D$，置 $m=iM$，$\mathcal E(a,b)$ 的系数为

$$
          \frac{v m}{(v+m)^2(a-m)(b+m)} .
$$

先设 $v\ne0,\ v+a\ne0$。将此式按 $m/(h+m)$ 的基在 $h=b,-a,v$ 以及 $h=v$ 的一阶参数导数分解。前两个系数分别为 $a^{-2}$ 和 $-(v+a)^{-2}$，从两个单极点直接读出。$v$ 的两项在与 $W(c,d)$ 配对并减去参照后为零，因 $c+d=v$，可用[三变量 (3)](triple.md#定义与低阶信息)。负行按 $m\mapsto-m$ 同时成立。广义波的配对可按[三变量稿的偶质量截断](triple.md#交换两个动量)逐项取极限。于是

$$
 \begin{aligned}
   \Delta\langle\mathcal E(a,b),W(c,d)\rangle
        &=\frac{\Delta Q(b,c,-d)}{a^2c^2}
                 -\frac{\Delta Q(-a,c,-d)}{(v+a)^2c^2}\\
        &=F(b,c,-d)-F(a,d,-c).
 \end{aligned}
$$

同理第二项给 $F(d,a,-b)-F(c,b,-a)$。在 (5) 中代入两份 (4) 即消去全部 $F$ 项，得到 (3)。所略超平面由连续性恢复，可直接用 (4) 及 $W$ 的强连续性传递，无须在退化极点处另作部分分式。

## 对角

令 $a=c=t>0,\ b=d=1$。由伸缩，$\langle Z_t,(1-|A_1|^2) Z_t\rangle=t V(1/t)$。于是 (3) 等价于

$$
              V(t)-V_0(t)=t^5(V(1/t)-V_0(1/t)).
$$

参照中按两份径向波直接积分，

$$
       V_0(t)=\pi D\int_0^\infty e^{-2\lambda}
                      \left(1-(1+t\lambda)^2e^{-2t\lambda}\right)
                                  d\lambda
                    =A\,\frac{t^2(1+2t)}{(1+t)^3}.
$$

代回即得 (1) 的等式。条件差 $u-u'$ 的二阶矩为 $2\Lambda^2$，且 $\|\Lambda Z_1\|^2=A$。故不等式来自 $1-\cos s\le s^2/2$。

## 两端与一阶距离

在 $\Lambda>0$ 的径向表示中，$Z$ 为 $\lambda^{-1}$ 乘固定角向量，标量位置概率为一份固定于角变量的概率在 $x\mapsto\lambda x$ 下的推前，见 [08 径向表示](../../20261211-ising-c4-08-even-spectrum/radial.md)。用
$\int_0^\infty (1-\cos(\lambda x))d\lambda/\lambda^2=\pi |x|/2$，
$B$ 和 $J_0$ 因而分别积分一次样本的 $|x|$ 和条件独立两样本的 $|x-x'|$，权重完全相同。对均值零概率，后者的均值在前者和前者的两倍之间，由条件 Jensen 与三角不等式即可。若 $B>0$，上界严格；下界取等当且仅当角向量所见的标量概率几乎处处支在至多两点。确实 Jensen 要求几乎每个样本 $x$ 都不在支撑上下端点之间的开区间，若有三个不同支撑点则在中间一小段上严格。

用 $\|v_t\|=O(\sqrt t)$，$1-|A_1|^2$ 为正压缩，得
$t V(1/t)=J_0+O(\sqrt t)$。代入 (1) 即得 (2) 第二行。最后

$$
        \|\nu(t)Z_1\|^2=2 Q(1,t,-1)-V(t).
$$

参照部分 $2Q_0(1,t,-1)=4A t^2/(2+t)^2$，四阶系数为 $3A/4$。用 $Q$ 的连续余项及 $t^{-2}\nu(t)Z_1\to\Lambda^2 Z_1/2$ 的强极限，得 (2) 最后一行。

## 分数阶矩

记 $\sigma$ 为上述两样本差在 $Z_1$ 下离零的测度，具体先在正长度紧带取样再穷尽。对 $2<p<3$，定义
$K_p=\int_0^\infty(\cos t-1+t^2/2)t^{-1-p}dt$，它有限且严格正。由 (1) 及 (2) 的两端上盖，

$$
     K_p\int |u|^p\,d\sigma(u)
            =\int_0^\infty L(t)t^{-1-p}dt
            =K_{5-p}\int |u|^{5-p}\,d\sigma(u)<\infty .             \tag{6}
$$

第一步用非负积分，第二步用 $t\mapsto1/t$。若用一枚位置的测度 $m(E)=\langle Z_1,\mu(E)Z_1\rangle$，还有

$$
         2\int |u|^p\,dm(u)
            \ \le\ \int |u|^p\,d\sigma(u)
            \ \le\ 2^{p-1}\int |u|^p\,dm(u).
$$

下界由 $L(t)-2\langle Z_1,G(\cos(tu)-1+t^2u^2/2)Z_1\rangle=\|\nu(t)Z_1\|^2\ge0$ 积分得出。上界对每份标量概率使用
$|x-y|^p\le2^{p-2}(x-y)(x|x|^{p-2}-y|y|^{p-2})$，再由一次矩零积分。标量不等式可假设 $x>y$ 且差固定，右侧括号在 $x=-y$ 处取最小，直接求导即可。

式 (3) 只给两次条件读数的对称余项。它没有消除这份余项，也没有排除 $J_0>0$。
