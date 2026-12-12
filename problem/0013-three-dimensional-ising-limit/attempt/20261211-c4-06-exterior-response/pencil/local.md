# 二原子角读数的局部约化

Lacia，ising-06，v1，2026-12-12 07:19 UTC。采用[单条切线的循环外余项](../invariant/alternative.md)与[角振荡 (2)–(7)](../invariant/angular.md)的候选输入，分别取 Git blob `2f536471`, `f1d4795b`。第一阶对易子的局部化照 02 [二原子角型引理 (1)](../../20261211-ising-c4-02-entropy/seam/connection.md)（`142d92ec`），将同一证明用于物理质量 $M^2$。本页在一枚实际切线上工作，不要求该切线有尺度律。

## 结论

沿用循环外余项稿中的开矩形 $O\subset(0,\infty)\times(0,\pi)$、$\mathcal I,R,V$ 与
$$
 \begin{gathered}
       D=(1+M^2)^{1/2},\qquad K=1-\partial_\lambda^2+V,\qquad
                     V=R_{\lambda\lambda}/R,\\
       \mathfrak A f=D^{-1}\mathcal I K f-D\mathcal I f ,
                    \qquad f\in C_c^\infty(O).
 \end{gathered}
$$
则对每个这样的复测试，
$$
    \boxed{\qquad
      \mathfrak A f\ne0\quad\Longrightarrow\quad
           \sqrt n\,\|\mathfrak A(e^{in\theta} f)\|
                             \longrightarrow\infty .
          \qquad}                                                  \tag{1}
$$
若 $\mathfrak A f=0$，则左侧的调制余项对每个 $n$ 都为零。于是若在某个 $O$ 内，每一对紧支光滑实测试 $\xi(\lambda),\eta(\theta)$ 的支撑乘积在 $O$ 中时，都有
$$
     \liminf_{n\to\infty}\sqrt n\,
                   \|\mathfrak A(\xi\eta e^{in\theta})\|<\infty ,
$$
便有真正的算子结论
$$
       \boxed{\quad
         \mathcal I f\in\operatorname{Dom}M^2,\qquad
         M^2\mathcal I f=\mathcal I(-\partial_\lambda^2+V)f
                         \qquad(f\in C_c^\infty(O)).
           \quad}                                                  \tag{2}
$$
特别，对每个径向测试都有该开片的角向 Hilbert–Schmidt 上界时亦然。式 (2) 只在所测开片的紧支测试上使用，未断言任意自伴延拓的整体约化。

## 质量型的局部化

令 $\mathcal V=\operatorname{Dom}D$，对 $\mathcal V^*$ 用 $D^{-1}$ 的范数。取有限个光滑有界位置读数的光滑实函数 $F$，所用的剖面及各阶导数均有界。记
$$
      Q_F=\Gamma(F,F)=\tfrac12[F,[M^2,F]].
$$
按内部质量型和乘子链式法则，这些乘子保持 $\mathcal V$，其 $Q_F$ 是有界非负乘子，仍在这类代数中。具体地，若 $F=\Psi(p(g_i))$，则 $Q_F$ 等于 $\sum_i \Psi_i g_i'$ 在 $p$ 下的方差。相应的 $\Gamma(F,H)$ 为协方差。光滑链式可先在共同读数盒上作多项式和一阶导数的一致逼近，再用互补平方根的图估计传递。所有下文的对易子都按 $\mathcal V\to\mathcal V^*$ 读。

对 $u\in\mathcal V$，
$$
           Q_F u=0\quad\Longrightarrow\quad [M^2,F]u=0 .            \tag{3}
$$
确实由二重对易子和乘子交换，
$$
      e^{-it F}M^2 e^{it F}=M^2+it[M^2,F]+t^2 Q_F .
$$
对角非负性给
$|\langle z,i[M^2,F]z\rangle|\le2\|Mz\|\|\sqrt{Q_F}z\|$。代 $u+\epsilon e^{i\alpha}z$，令 $\epsilon\downarrow0$ 再取相位，得到
$$
     |\langle z,[M^2,F]u\rangle|
                   \le \|M u\|\,\|\sqrt{Q_F}z\| .
$$
令 $H_s=e^{-s Q_F}$，则 $H_su=u$，且
$[H_s,[M^2,F]]u=2\Gamma(H_s,F)u=0$，最后一步用协方差的 Cauchy 不等式。故可在上式左侧以 $H_s z$ 代 $z$ 不改值，而右侧至多 $\|M u\|\,\|\sqrt{Q_F}e^{-sQ_F}z\|\to0$。这证明 (3)。全程只需对每个固定 $s$ 有乘子图界。

## 余项随角读数搬运

固定 $f$。按[角振荡稿](../invariant/angular.md#角振荡的图界)取紧支实剖面 $g$，在 $\operatorname{supp}f$ 对应的正位置附近为一，在负半轴为零。取光滑 $\psi$，使 $\Theta=\psi(p(g))$ 在该二原子片上为 $\theta=2\arcsin\sqrt w$，$w$ 为正位置的权重。置
$$
        Q=Q_\Theta=\psi'(p(g))^2\big(p(g'^2)-p(g')^2\big).
$$
有 $Q\mathcal I f=Q\mathcal I K f=0$，因为在所涉两位置上 $g'=0$，而 $K$ 不扩大支撑。另有
$$
                             \Gamma(Q,Q)\le C Q .                   \tag{4}
$$
确实令 $m=p(g),\ v=p(g'^2)-p(g')^2$，则 $v$ 的变分剖面的导数可取 $2(g'-p(g'))g''$，故 $\Gamma(v,v)\le4\|g''\|_\infty^2 v$。对 $\psi'(m)^2 v$ 用乘积法则及 $\Gamma(m,m)=v$，第一因子求导仍含 $\psi'(m)$，给出 (4)。

记 $T(f)=\mathcal I K f-D^2\mathcal I f\in\mathcal V^*$，故 $\|T(f)\|_{\mathcal V^*}=\|\mathfrak A f\|$。用 (3) 于 $Q$，由 (4) 得 $[M^2,Q]\mathcal I f=0$。再用 $Q\mathcal I f=0$，遂有
$$
                         Q T(f)=0 .
$$
同理对 $\cos(n\Theta),\sin(n\Theta)$ 用 (3)，得
$$
       T(e^{in\theta}f)=e^{in\Theta} T(f).                          \tag{5}
$$
这里用到了 $K$ 中没有角微分。式 (5) 已证明零余项的结论。

若 $T(f)\ne0$，取固定 $z\in\mathcal V$ 使 $\langle z,T(f)\rangle\ne0$。取实光滑 $h$ 支在 $(-2,2)$，在零附近恒一。令 $U_n=h(n Q)e^{in\Theta}$。按 (4) 及链式，
$$
      \Gamma(\overline{U_n},U_n)
                    \le C n^2 Q\,\mathbf1_{\{nQ\le2\}} .
$$
右端除以 $n$ 后一致有界且逐点趋零。对每个固定 $z\in\mathcal V$，
$$
        \|D U_n z\|\le C\|D z\|+
               C\left\|\sqrt{\Gamma(\overline{U_n},U_n)}z\right\|
                          =o(\sqrt n).
$$
前一界可对实虚两部分分别和互补平方根作平方和。具体对实乘子 $L$ 且 $\|L\|\le c$，以 $L$ 和 $\sqrt{4c^2-L^2}$ 同时应用二重对易子，质量图平方和至多 $4c^2\|Dz\|^2+C\|\sqrt{\Gamma(L,L)}z\|^2$。后一等式按支配收敛。

由 $Q T(f)=0$ 知 $h(n Q)T(f)=T(f)$，将 $(1-h(nt))/t$ 在零处光滑补值即可。故
$$
    0<|\langle z,T(f)\rangle|
       =|\langle U_n z,T(e^{in\theta}f)\rangle|
       \le o(\sqrt n)\,\|\mathfrak A(e^{in\theta}f)\| .
$$
这给出 (1)。

最后，(1) 使所述上盖下全部紧支张量测试的 $T$ 为零。若给的是 Hilbert–Schmidt 条件，对固定径向输入在角区间的 Fourier 基上求平方和，先右乘 $\eta$ 的有界乘子，并可将区间嵌入长度 $2\pi$ 的圆后作限制。若余项非零则平方和由 (1) 至少发散如调和级数。一般 $f$ 用较大矩形内的紧支张量逼近至二阶导数，由[质量压缩 (3)](../invariant/alternative.md#径向势的导数)和 $K$ 的表达，$T$ 在此逼近下连续。于是 $\mathcal I K f=D^2\mathcal I f$ 于质量型反对偶。左侧为底空间向量，按闭型的算子定义即得 (2)。
