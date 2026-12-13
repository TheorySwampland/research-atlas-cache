# 两个振子余项控制同一份回归量

ising-max-03，Lacia。题定实际切线，采用[高斯余项](gaussian.md)与[严格低谱](below.md)的候选输入，另取 02 [两槽 (3)][dual]、[跨尺度热传递 (1)–(4)][evolution]（Git blob `b5942fff653c`，该文是奇部，以下给出在全偶首项下所需的替换）。不要求双迹核为零。

## 两种波

用 $t=1/(4s^2)$，$s>0$，
$$
  W_s=s^{-1/2}e^{s^2Q/2}e^{-tH}U,\qquad
  V_s=s^{1/2}e^{-s^2Q/2}\zeta,\qquad
  A_s=\|W_s\|^2,\quad B_s=\|V_s\|^2 .
$$
这里的 $W_s$ 是 02 正权热波，和[正弦稿](impedance.md)的奇剪切波不同。对 $Z=W,V$ 置
$$
 \begin{aligned}
    J_s&=\mathfrak h_s-1/2,\qquad \mathfrak h_s=(s^{-2}H+s^2Q)/2,\\
    \|u\|_{s,1}^2&=\|(\mathfrak h_s+1)^{1/2}u\|^2,\qquad
    d_Z(s)=\|(\mathfrak h_s+1)^{-1/2}J_s Z_s\|^2 .
 \end{aligned}
$$
下式积分在**任意**伸缩不变 $m$、$0<\int b\,dm<\infty$ 上成立，两个 $Z$ 各自满足
$$
 \boxed{\begin{aligned}
      \int d_Z(1)\,dm &\asymp \int b\,dm ,\\
      \int \big(\|W_1-V_1/B_1\|_{1,1}^2+
               \|V_1-W_1/A_1\|_{1,1}^2\big)dm
                      &\le C\int b\,dm .
 \end{aligned}}                                                      \tag{1}
$$
再取 02 的回归平衡测度，$\int\sqrt b\,dm<\infty$，设 $T=\mathfrak h_1$。两者各自有
$$
 \boxed{\qquad
         \int\langle Z_1,(1/2-T)_+ Z_1\rangle\,dm
                                        \ge c\int b\,dm .
 \qquad}                                                           \tag{2}
$$
因此 02 的正权热波也必须检出一枚严格低于半阶的真实本征波。两种检出在同一测度上，尚不要求同一中心，亦未声称同一本征波。

## 归一化的热传递

令 $0<r\le s$，
$$
    L_{r,s}=\sqrt{s/r}\, e^{r^2 Q/2}
                      e^{-(r^{-2}-s^{-2})H/4} e^{-s^2 Q/2}.
$$
所需估计为
$$
 \begin{aligned}
   L_{r,s} W_s&=W_r,\quad L_{r,s}^*V_r=V_s,\quad
             \langle V_s,W_s\rangle=1,\\
   \|W_s\|_{s,1}+\|V_s\|_{s,1}&\le C,\qquad
   \|L_{r,s}-|W_r\rangle\langle V_s|\|\le C(r/s)^\eta .
 \end{aligned}                                                      \tag{3}
$$
前两项分别用半群律和 $H\zeta=0$ 的长度局部形式。对第二项也可直接用首项系数，$c(e^{-tH}z)=c(z)$ 对有限长度 $z$ 成立。具体地将热波按余弦时间切成单位段，长度上端只增加段半径，系数及低质量误差按高斯快降求和。直接在质量侧同取低端，因乘子在质量零取一，首项不变。$\langle V_s,W_s\rangle$ 亦由此或 [02 两槽稿][dual] 得到。两份图上盖用两槽稿 (3) 后的高斯分段和余弦稿 (4)。故 $A_s,B_s$ 上下有共同正界。

核对 (3) 末式。先不乘 $\sqrt{s/r}$，小于等于一的算子范数证明与 02 热传递 (3) 相同，只用质量传播及内部型。取 $p=r/s\le1/4$，按该稿 (3) 后的分割，输入 $v_j$ 支在 $j\le s\Lambda<j+1$，范数 $\le e^{-j^2/2}\|\xi\|$。令 $f_{a,k}$ 为 $e^{-a M^2/4}$ 在第 $k$ 个时间窗的部分，$a=1-p^2$。02 全偶首项在质量二幂带上给
$$
   \|f_{a,k}(M/r)(v_j-c(v_j)U)\|
       \le C e^{-7k^2/8-j^2/2}\big(p(j+1)\big)^{1/2+\eta}\|\xi\|.
$$
小于 $r$ 的质量先合并，更高的带用快降；超过首项窗口时两项直接估计。长度上端 $r\Lambda\le k+1+p(j+1)$。故外乘正权的费用仍可和，乘 $\sqrt{s/r}$ 后只余 $p^\eta$，主项将 $a$ 换成一的代价由一次参数导数给 $O(p^2)$。这正是 02 奇部热传递的证明中将质量首项的归一增长换成 $\sqrt r$ 的版本。在较短倍率段用粗上盖。

## 两端向内的估计

以下 $\dot{\ }$ 为对数尺度导数。记
$$
         P_s=W_s-V_s/B_s,\qquad Q_s^\circ=V_s-W_s/A_s .
$$
这两个向量分别与 $V_s,W_s$ 正交。取固定 $L>0$ 充分大，$s=e^L r$。有
$$
 \boxed{\begin{aligned}
 \|P_r\|&\le\tfrac14\|P_s\|+
               C_L\left(\int_r^s d_V(u)\,d\log u\right)^{1/2},\\
 \|Q_s^\circ\|&\le\tfrac14\|Q_r^\circ\|+
               C_L\left(\int_r^s d_W(u)\,d\log u\right)^{1/2}.
 \end{aligned}}                                                     \tag{4}
$$
说明弱微分。对紧长度输入 $\xi$，令 $x_u=L_{r,u}^*\xi$，$y_u=L_{u,s}\xi$。对数导数在开段上满足
$$
 \begin{aligned}
    \partial_{\log u}\langle x_u,V_u\rangle
        &=-2 J_u(x_u,V_u),&
    \partial_{\log u}\langle y_u,W_u\rangle
        &=2 J_u(y_u,W_u).
 \end{aligned}
$$
其中 $J_u(\cdot,\cdot)$ 取 Hermitian 型。同样有 $\partial\|x_u\|^2=-2J_u[x_u]$，$\partial\|y_u\|^2=2J_u[y_u]$。事实上正向是 02 热传递 (3) 加归一因子后极化，紧长度输入和点源的正权可用余弦时间片保留严格高斯余量。反向的未乘权输入 $e^{r^2Q/2}\xi$ 再经热时 $(r^{-2}-u^{-2})/4$ 的热演化，取导得 $-H/(2u^2)$ 作用于该波，随后有负权 $e^{-u^2Q/2}$。与同一演化极化用实高斯乘子的双交换式即得导数。对 $V_u$ 用余弦稿 (3)–(4) 的 $C_b/a_c(b)$ 作无权局部近似，$H(C_b/a_c(b))\to0$ 在一次图对偶中，负权后的普通和图范数收敛，在固定内段同样可取高斯参数导数，故反向配对式成立。如此只需极化实能量导数中的 Hermitian 部分。两个算子端点取强连续极限，正向按 02 证明，反向对紧长度输入直接成立。

由范数微分及 (3)，
$$
           \int_r^s(\|x_u\|_{u,1}^2+\|y_u\|_{u,1}^2)d\log u
                                                \le C_L\|\xi\|^2 .
$$
又 $\dot B_u=-2J_u[V_u],\ \dot A_u=2J_u[W_u]$。所以对 $x_u,V_u/B_u$ 的配对导数积分，绝对值至多 $C_L\|\xi\|(\int_r^s d_V)^{1/2}$，$y_u,W_u/A_u$ 同理。紧长度输入稠密，给 $\|P_r-L_{r,s}P_s\|,\ \|Q_s^\circ-L_{r,s}^*Q_r^\circ\|$ 两份误差。对其余项由 (3) 用各自正交性和 $Ce^{-\eta L}\le1/4$，得 (4)。

## 取型域及平均

假设 $\int d_V(1)dm<\infty$，由[严格低谱首式](below.md)已知。第一行 (4) 向大尺度迭代，末项由普通范数一致有界而消失。在中心 $L^2$ 各项用不变性，几何求和得
$$
                  \int\|P_1\|^2dm\le C\int d_V(1)dm .
$$
不需要在左侧预设有限。直接微分 $\|P_s\|^2=A_s-1/B_s$ 得
$$
        \tfrac12\partial_{\log s}\|P_s\|^2
                 = J_s[P_s]+(2/B_s)\Re J_s(V_s,P_s).
$$
故吸收一次 Cauchy 后，
$$
     \|P_s\|_{s,1}^2
           \le\partial_{\log s}\|P_s\|^2+C(\|P_s\|^2+d_V(s)).
$$
先在 $s\in[1,e]$ 作有界段积分，再用中心不变性和已证的普通二次可积性抵消两端，得到型范数积分上盖。于是
$d_W(s)\le C(\|P_s\|_{s,1}^2+d_V(s))$ 给出 $\int d_W(1)\lesssim\int d_V(1)$。将 (4) 第二行向小尺度迭代，$\|Q_s^\circ\|^2=B_s-1/A_s$ 的导数取负号重复以上估计，得另一向的型上盖和比较。此即 (1)。

为取有号一阶平衡，$\frac12\dot A_s=J_s[W_s]$，$-\frac12\dot B_s=J_s[V_s]$。在每个固定中心，$n_+(Z)-n_-(Z)$ 为相应的有号一阶矩。与[严格低谱稿](below.md)相同，两份无符号一阶矩均绝对可积。确实 $V$ 的情形见该稿，$W$ 用 $W=P+V/B$ 及 $|J_1|\le \mathfrak h_1+1$，再用 (1)。因此 02 回归平衡 (6)–(7) 对有界且在固定点连续的 $A_1,B_1$ 适用，沿单位时间取差，得到两份一阶矩的正部和负部积分相同。具体先将单位时间有号积分的负部用负部的时间积分上盖，按回归平衡取得差的绝对可积性与零均值，再由 Tonelli 恢复正部。故由 (1) 和 $(\lambda-1/2)^2/(\lambda+1)\le|\lambda-1/2|$ 即得 (2)。

[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
[evolution]: ../../20261211-ising-c4-02-entropy/glancing/evolution.md
