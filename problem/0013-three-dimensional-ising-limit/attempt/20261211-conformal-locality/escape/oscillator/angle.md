# 磁权热波在圆盘中的能量递推

采用 02 [磁权概率 (1)–(2)](../../../20261211-ising-c4-02-entropy/weight.md)、[内部伸缩及参考磁波](../../../20261211-ising-c4-02-entropy/scalar.md)、[内部质量型 (1)–(5)](../../../20261211-ising-c4-02-entropy/review/internal.md)、[磁支撑](../../light/scalar.md)及 12 [解析热窗 (2)–(3)](../../../20261212-ising-12-scale-flow/cone/fiber.md)的候选前提。在相应磁权直积分中工作，指数 $d=1/2+\delta$，$0<\delta<1/4$。本文的磁权概率 $\pi$ 不同于[回归测度](../double/choice.md)，不要求其支撑覆盖所有实际切线。

记 $J$ 为磁质量嵌入，输入测度为 $c_\delta m^{2\delta-1}dm$。归一常数 $c>0$ 使
$$
     u_z=c\,J\!\left[e^{-m^2/(4z)}\right],\qquad
            \|u_1\|=1,\qquad \|u_s\|^2=s^\delta\quad(s>0).
$$
取内部质量 $M$，$P=M^2/4$，$Q=\Lambda^2$，$\Omega=P+Q$ 按二次型和理解。长度另换 $\lambda\mapsto\sqrt2\,\lambda$ 时，$\Omega$ 即[径向试腿稿](../../midpoint/radial.md)的 $(M^2+\Lambda^2)/2$ 经酉伸缩换元。以 $U_t=e^{itD}$ 记内部几何伸缩，约定
$$
       U_t P U_t^*=e^{2t}P,\qquad
       U_t Q U_t^*=e^{-2t}Q,\qquad
       U_t u_z=e^{\delta t}u_{e^{-2t}z}.
$$
以下 $D$ 是伸缩生成元，不是截锥压力。定义
$$
 \begin{gathered}
     a(w)=\frac{1+w}{1-w},\qquad
     G(w)=\left(\frac{1-w}{2}\right)^\delta
                e^{a(w)Q}\,u_{2/(1-w)}
                       =\sum_{n\ge0}g_n w^n .
 \end{gathered}
$$
先在单位盘取幂的实正支。实结构为楔反酉所给的内部共轭。系数 $g_n$ 均为实向量。

## 结论

$G$ 是向量值内函数。$g_n$ 属于 $\operatorname{Dom}\sqrt\Omega\cap\operatorname{Dom}D$。写 $a_n=\|g_n\|^2$，$S_n=\sum_{k\ge n}a_k$。则
$$
 \boxed{\begin{aligned}
          &S_0=1,\qquad
             \sum_{n\ge0}\langle g_n,g_{n+j}\rangle=0
                                         &&(j\ge1),\\
       \|\sqrt\Omega g_n\|^2
            &=2S_n-(2n+1-\delta)a_n
                         -\sum_{k>n}\|g_k-g_{k-1}\|^2
                                         &&(n\ge0),\\
       2\|\sqrt Q g_n\|^2
            &=(\delta-2n)a_n+2(n+1)\langle g_n,g_{n+1}\rangle
                                         &&(n\ge0).
 \end{aligned}}                                                      \tag{1}
$$
特别 $\|\sqrt\Omega g_0\|^2=\delta\|g_0\|^2$。若 $\pi$ 支撑中有一枚未按 $d$ 伸缩固定的实际切线，则有 $c_\pi>0$，
$$
      \boxed{\qquad S_n\ge c_\pi/n\quad(n\ge1),\qquad
                          \sum_{n\ge1}n\|g_n\|^2=+\infty .
              \qquad}                                               \tag{2}
$$
这里只是系数的尾下界，尚未排除这种尾。谱变量上的另一份逐频率下盖见 03 [抛物线约束 (1)–(3)](../../../20261211-ising-c4-03-even-channel/support/parabola.md)。

## 指数与型域

令 $w=(iT-1)/(iT+1)$。单位盘对应 $\Im T<0$，
$$
                  G(w)=(1+iT)^{-\delta} e^{iTQ} u_{1+iT}.
$$
实 $T$ 上 $\|u_{1+iT}\|^2=(1+T^2)^\delta$。按 12 逐动量稿的解析收缩证明，换用共同磁谱的外函数 $(1+iT)^\delta$，得到单位盘上范数至多一，除 $w=1$ 外连续到圆周且范数一。故 Parseval 给 (1) 首行。

实际 $G$ 在整个 $\Re w<1$ 全纯，取值于上述共同型域的图。先说明无 $D$ 的部分。带热参数及其任意固定次微分的输入波按参考长度平方 $s$ 的剖面是
$$
         \text{常数}\cdot s^{\delta-1}
                   \exp\!\left(-\frac{2s}{1-w}\right)
$$
乘有限次多项式，常数随内紧参数有界。由[单侧长度支撑](../../../20261211-ising-c4-02-entropy/scalar.md#支撑)，在 $Q>L$ 的投影范数不超过共同参考尾范数，后者用参考磁 Gaussian 的等距 Bessel 表示积分。因 $\Re(2/(1-w))=\Re a(w)+1$，普通范数、任意固定正次 $Q$ 权及同一指数乘输入的 $P$ 均有局部一致上盖，且指数可稍加厚。因而普通及 $Q$ 图全纯性由截断谱窗直接得到。

在 $P$ 型域中，对实光滑紧支乘子 $F=F(Q)$ 有
$$
       \|\sqrt P F u\|^2
          =\Re\langle F P u,F u\rangle+\|\sqrt Q F' u\|^2
                          \qquad (u\in\operatorname{Dom}P).
$$
由[内部质量型 (3)](../../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)先对指数群，再以 Fourier 积分作乘法链式即可，$\Gamma_P(Q,Q)=Q$。取 $F=e^{\Re a\,Q}$ 乘光滑上截断，指数余量使截断为图 Cauchy。虚部乘子按同一稿 (3) 作用在图上，图范数至多多付 $C|\Im a|\|\sqrt Q\,\cdot\|$。以上局部图上盖和普通全纯性给图全纯性，可先截质量谱再用弱全纯和闭图。对 $D$ 用精确换元
$$
     U_t G(w)= e^{-\delta t} e^{(1-e^{-2t})Q}
                              G(1-e^{2t}(1-w)).
$$
右侧对 $t$ 在零点强可微，因此
$$
          iD G(w)=(-\delta+2Q)G(w)-2(1-w)G'(w) .                   \tag{3}
$$
这也给 $D$ 图全纯性。取系数后以 $g_n$ 配对，$iD$ 实斜对称，得到 (1) 末行。

## 只用角联络的型

记 $\mathfrak d=i[P,Q]$ 为 02 内部质量稿 (3) 的连续型，$C=D+\mathfrak d$，均在用到的槽上对称。实结构下 $iC$ 斜对称。无须一般角算子的自伴实现。对实 $w<1$，
$$
    2G'=(\Omega-\delta)G+a(w)(2Q-\delta+i\mathfrak d)G .           \tag{4}
$$
确实直接求导，热参数贡献 $e^{aQ}P u_{2/(1-w)}$ 乘 $((1-w)/2)^\delta$。在型配对中把它写为 $(P+i a\mathfrak d-a^2Q)G$，因为
$e^{itQ}P e^{-itQ}=P-t\mathfrak d+t^2 Q$。为避免直接移无界指数，可先把实参数 $a$ 看成复变量，固定热波，测试槽取长度紧窗。在热指数余量内两侧全纯，从虚轴延拓即可。对实 $a<0$ 无须正指数，沿左半面继续。长度紧窗测试在 $\operatorname{Dom}\sqrt\Omega$ 图中稠密，取 $Q$ 的光滑上截断即可，见同一内部型的截平估计。综合 $4/(1-w)^2-a^2=1+2a$ 及 $2/(1-w)=1+a$ 得 (4)。

由 (3)–(4) 消掉 $2Q-\delta$，
$$
         2w G'(w)+(\Omega-\delta)G(w)+i a(w)C G(w)=0 .
$$
乘 $1-w$ 后比较系数得
$$
         (A_n+i C)g_n=(A_{n-1}-i C)g_{n-1},
                 \qquad A_n=\Omega+2n-\delta ,
                                                                    \tag{5}
$$
$n=0$ 时右侧为零，等式按型域读取。特别
$\langle g_0,A_0g_0\rangle=0$。与 $g_n+g_{n-1}$ 作实配对，$C$ 项整份消去。若 $b_n=\langle g_n,A_n g_n\rangle$，则
$$
      b_n-b_{n-1}=-2\langle g_n,g_{n-1}\rangle,
      \qquad b_n=2\sum_{k>n}\langle g_k,g_{k-1}\rangle .
$$
第二式用 (1) 的 $j=1$。把内积改写为两份平方减差平方即得 (1) 中行。

## 尾下盖

按 $A_n\ge 2n-\delta$，有
$$
        S_{n+1}\ge \frac{2n-1-\delta}{2n+1-\delta} S_n
                                                    \qquad(n\ge1).
$$
故 $S_n\ge (1-\delta) S_1/(2n-1-\delta)$。若 $S_1=0$，则 $G$ 恒定。于是一份实边热波恰按参考长度变换。直接地，对全部实 $T$ 有
$$
          e^{-iTQ}u_1=(1+iT)^{-\delta}u_{1+iT}.
$$
与单磁热波配对，右端恰为参考 $e^{-iTQ_0}$ 的同一作用，$Q_0$ 为参考长度平方。只与 $u_1$ 自身配对已给两份长度谱相同。由 02 [单列等号 (1)–(2)](../../../20261211-ising-c4-02-entropy/loss/threshold.md) 及其候选前提知支撑上所有切线都按 $d$ 固定。因而非固定时 $S_1>0$，尾和发散用 Tonelli 得 (2)。
