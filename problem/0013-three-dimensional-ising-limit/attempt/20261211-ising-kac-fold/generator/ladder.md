# 相邻静止自旋带的主项交织

Lacia，t16x。取题定最近邻临界自由态的实际切线，正质量翻号奇内部空间。采用 t16w [整数速度 (1)–(5)][integer]、12 [降阶 (1)–(3)][ladder]及[有限自旋逼近 (1a)][finite]的候选输入。$M>0$ 是内部质量，$S$ 是静止自旋，$J=MS$。本页的速度比较在固定实际切线内成立。明确区分原长度 $\Lambda$、真交长度 $R_j$ 及其速度平方 $T_j$。

## 真交长度的全空间

沿用整数速度稿的
$$
    H_j=\operatorname{ran}\mathbf1_{|S|\le j},\qquad
    U_{r,j}=H_j\cap\operatorname{ran}\mathbf1_{\Lambda\le r},
                   \qquad j=0,1,\ldots .
$$
则
$$
    \boxed{\quad
       \mathcal K_j=\overline{\bigcup_{r<\infty}U_{r,j}}=H_j .
        \quad}                                                      \tag{1}
$$
确实给定 $N>j$，$w\in U_{r,N}$。令 $\phi$ 为偶光滑概率窗的 Fourier 变换，原像支在 $[-1,1]$。按 12 降阶 (3) 反复积分，
$$
    \prod_{l=j+1}^N (1-S^2/l^2)\,(1-\phi(tM))^{N-j}w
                                \in U_{r+(N-j)t,j}
                                    \qquad(t>0).
$$
送 $t\to\infty$，因无零质量，得 $B_{Nj}w\in\mathcal K_j$，其中 $B_{Nj}$ 是所示自旋乘积。作 $N\to\infty$ 时只在 $H_N$ 用此乘积，范数至多一。它在 $H_j$ 的极限 $B_{\infty j}$ 各行都有正下盖，因固定有限个整数 $|m|\le j$ 均有 $\prod_{l>j}(1-m^2/l^2)>0$。在 $H_N\ominus H_j$ 上乘积为零。故对一切固定有限交中的 $w$ 有 $B_{\infty j}\mathbf1_{|S|\le j}w\in\mathcal K_j$。用 12 有限自旋逼近及 $\Lambda$ 谱穷尽，得 (1)。

现在 $\mathbf1_{R_j\le r}H_j=U_{r,j}$ 给整个 $H_j$ 上的谱族。记
$$
     X_j=i[J,R_j],\qquad T_j=\tfrac12[R_j,[M^2,R_j]]
$$
为整数速度稿以相位共轭给出的有界自伴算子。三者强对易，$0\le T_j\le I$，$X_j^2\le j^2 T_j$。令
$$
         H_j^+=\mathbf1_{T_j>0}H_j,\qquad
         D_j=X_j/\sqrt{T_j}\ \text{于 } H_j^+ .
$$
$D_j$ 的谱在整数 $-j,\ldots,j$ 中。定义中的上标加号指速度平方非零，与静止自旋及翻号无关。

## 交织结论

取 $k=j+1$。存在酉
$$
 \boxed{\begin{aligned}
 W_{kj}: H_j^+ &\longrightarrow \mathbf1_{|D_k|\le j}H_k^+,\\
 W_{kj}R_j &=R_k W_{kj},\qquad W_{kj}T_j=T_kW_{kj},
                        \qquad W_{kj}X_j=X_kW_{kj}.
 \end{aligned}}                                                     \tag{2}
$$
首个交织按全部有界谱演算读。若 $I_{kj}:H_j\to H_k$ 是原来的包含，则
$$
      \boxed{\qquad
           e^{-itR_k} I_{kj} e^{itR_j} x\ \longrightarrow W_{kj}x
               \quad(x\in H_j^+,\ |t|\to\infty)
            \qquad}                                                 \tag{3}
$$
为强收敛。可以从 $j$ 连续升到任意固定 $N$，(2) 的目标即 $\mathbf1_{|D_N|\le j}H_N^+$，(3) 也由有限个收缩的乘积成立。未将 $W$ 等同于真实包含。

## 两份空间上的正块

在 $H_j\oplus H_k$ 置
$$
 \mathcal R=R_j\oplus R_k,\qquad
 \mathcal M=M\oplus M,\qquad \mathcal J=J\oplus J .
$$
各槽用相应限制。置 $B_k=1-S^2/k^2$ 于 $H_k$，$A_k=B_k M^2$，记自然包含为 $I=I_{kj}$。定义
$$
    \mathcal C=
      \begin{pmatrix}
       A_k|_{H_j}&I^*A_k\\ A_k I&A_k
      \end{pmatrix},\qquad
    \mathcal D=\mathcal M^2-\mathcal J^2/k^2 .
$$
准确地说，$\mathcal C$ 是有界非负矩阵
$\mathcal B=\left(\begin{smallmatrix} B_k|_{H_j}&I^*B_k\\ B_k I&B_k\end{smallmatrix}\right)$
乘 $\mathcal M^2$ 的闭谱乘积，允许两槽抵消。$\mathcal B$ 在 $H_j$ 两份对应行是 $B_k$ 乘全一矩阵，在新两行是零。故 $\mathcal C,\mathcal D,\mathcal M^2,\mathcal J$ 强对易，且在共同谱上
$$
                         \mathcal C^2=2\mathcal D\mathcal C .
                                                                    \tag{4}
$$

$\mathcal B(1-\cos(h\mathcal M))$ 对 $\mathcal R$ 的双向传播宽度至多 $h$，$h>0$。从 $H_k$ 到 $H_j$ 及 $H_k$ 用降阶 (3)，从 $H_j$ 出发时先把 $U_{r,j}$ 视为 $U_{r,k}$ 即可。各分块的伴随同在矩阵中。以下相位比较不需要 $\mathcal B$ 自身有零传播。

置 $C_h=2h^{-2}\mathcal B(1-\cos(h\mathcal M))$，其共轭轨道满足
$$
  \|\operatorname{ad}_{\mathcal R}^n C_h\|\le C_n h^{n-2},
                           \qquad n=1,2,3 .
$$
可用整数速度稿 (4) 的块分解，$n=2$ 只需任意共同常数。$C_h\ge0$。由共同谱，$C_h\le\mathcal C$，在 $\mathcal C$ 的型域上取极限得该闭型，反向有 Fatou 下盖。故该稿 (5) 的论证给出
$$
  \|\sqrt{\mathcal C}\,e^{it\mathcal R}v\|^2
       =\|\sqrt{\mathcal C}\,v\|^2+t\,q(v,v)+t^2\langle v,\mathcal L v\rangle,
       \qquad v\in\operatorname{Dom}\sqrt{\mathcal C} ,
                                                                    \tag{5}
$$
$\mathcal L$ 有界非负且强对易于 $\mathcal R$，$q$ 为型域上的连续 Hermitian 型。具体先用二阶导有界及非负性得根号随 $t$ 一致 Lipschitz，保型域，再由三阶导消失知是二次式。二阶系数由 $\tfrac12[\mathcal R,[C_h,\mathcal R]]$ 的弱算子极限给出，与 $\mathcal R$ 的对易由三阶界传递。相同根号界和该稿的预解测试证明给出
$$
     t^{-2} e^{-it\mathcal R}\mathcal C e^{it\mathcal R}
                       \ \longrightarrow\ \mathcal L
                       \quad\text{强预解，}\quad |t|\to\infty .
                                                                    \tag{6}
$$
此处使用 $\operatorname{Dom}\sqrt{\mathcal C}$ 自身的图，不将其换成两个质量图的直和。为核对 (6)，以左边为 $C(t)$，$u_t=(a+C(t))^{-1}w$，$a>0$。根号界给 $\|u_t\|+|t|^{-1}\|\sqrt{\mathcal C}u_t\|\le C_a\|w\|$。沿任一弱聚点，$u_t/t$ 在图内弱趋零。以固定图向量测试预解式，(5) 给 $u_t\rightharpoonup(a+\mathcal L)^{-1}w$。两个邻近参数的差商逼近预解平方得强收敛。

## 主项的矩阵式

$\mathcal M^2,\mathcal J$ 经同一共轭并分别除以 $t^2,t$ 后，强预解趋于 $T=T_j\oplus T_k$ 和 $X=X_j\oplus X_k$。由强对易和紧支连续函数的张量逼近，三者联合极限仍强对易，并且 (4) 的闭谱关系得到保留。为读无界连续函数，可先在每个固定向量下用边缘概率的紧性去掉联合谱尾。特别 $\mathcal D$ 的极限为 $T-X^2/k^2$。在 (5) 只留一槽读二次系数，得
$$
   \mathcal L=\begin{pmatrix} L_j&Z^*\\ Z&L_k\end{pmatrix},
                     \qquad L_l=T_l-X_l^2/k^2\quad(l=j,k).
$$
于是 (4) 的两枚对角块给出
$$
         Z^*Z=L_j^2,\qquad ZZ^*=L_k^2 .                             \tag{7}
$$
而 $Z$ 交织两边的 $T,X,\mathcal R$。$L_j\ge (1-j^2/k^2)T_j$，$L_k$ 的非零支撑由整数谱恰为 $T_k>0,\ |D_k|\le j$。取 $Z$ 的极分解即证 (2)。

最后考察有界联合演算
$$
         C(t)\left(1+t^{-2}e^{-it\mathcal R}\mathcal D
                              e^{it\mathcal R}\right)^{-1}.
$$
由 (4) 其范数至多二，强收敛同上。左下块在极限为 $Z(1+L_j)^{-1}$，在原式为
$$
   e^{-itR_k} I e^{itR_j}
      \left[e^{-itR_j} A_k(t^2+A_k)^{-1}e^{itR_j}\right]_{H_j}.
$$
方括号强趋 $L_j(1+L_j)^{-1}$。此极限的像在 $H_j^+$ 中稠密，故得 (3)。

## 最高带趋于无穷时

将 $T_j$ 在 $H_j^\perp$ 延零，则
$$
   \boxed{\quad
       T_j\longrightarrow I\quad\text{强},\qquad
       e^{itR_j}\mathbf1_{|S|\le j} v\longrightarrow e^{it\Lambda}v
              \quad\text{于质量一阶图}\quad(v\in\operatorname{Dom} M).
        \quad}                                                       \tag{8}
$$
这里另用 02 [真实二次型 (1)–(5)][internal]及 08 [径向图的核][connection]给 $e^{it\Lambda}$ 的二次系数为恒等。可先在正长度段作链式，或以有界光滑的 $\sqrt{\Lambda^2+\epsilon^2}$ 截平。导数关于 $\Lambda$ 的模统一不超过一，趋一于正轴。对相位之差先在 $\operatorname{Dom}M^2$ 用乘法型式，再以图有界性及 t16w [无零长度][positive] 传到真实相位。

由 12 有限自旋逼近，$R_j$ 的低谱投影在全空间上增至 $\Lambda$ 的同一低谱投影，故有相位的普通强收敛。先取有限自旋的 $v\in\operatorname{Dom}M$，用整数速度稿 (5) 得
$$
      \sum_\pm \|M e^{\pm it R_j}v\|^2
             =2\|Mv\|^2+2t^2\langle v,T_j v\rangle
                         \le 2\|Mv\|^2+2t^2\|v\|^2 .
$$
右端正是真长度两相位的和。闭型下半连续迫使两项范数分别收敛，也迫使 $t\ne0$ 时 $\langle v,(1-T_j)v\rangle\to0$。图内弱收敛由有界性和闭性，故为图内强收敛。正收缩给首式，按静止自旋截断及共同图界去掉 $v$ 的限制即得 (8)。

(2)–(3) 与 (8) 使用不同顺序的极限。尚不能据此说每个 $T_j$ 都是恒等，或说 $W_{kj}$ 保持物理质量和静止自旋。高阶交空间内的向量若随 $j$ 改变，(8) 也没有给出其速度在一附近集中。

[integer]: ../../20261211-conformal-locality/horizon/integer.md
[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[positive]: ../../20261211-conformal-locality/midpoint/exclude.md
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
