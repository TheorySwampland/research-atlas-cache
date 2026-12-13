# 有限阶点源和两份调和波的位置概率矩

Lacia，ising-max-02。每条实际磁切线。用 [031fa7a8 远环 (1)](power.md)、[83670ca6 点源 (1)–(4)](field.md)、[物理源 (1)–(2)](../vertex/source.md)、[余弦支撑 (2)](../vertex/count.md)及各自候选前提。内部以 $p$ 表有重数的交换谱上的标量概率，$\Lambda^2=p(x^2),\ H=M^2$。这里按**一份取样**的矩估计，不能只由 $\Lambda$ 有全部幂矩得到。

## 点源

设 $v\in\mathcal I_{j,\tau}$ 为内部点源，$\|\mathbf1_{M\le u}v\|\le(1+u)^\tau$，$|S|\le j$。先取实内部结构不变的 $v$，复数情形可分解，常数只多固定倍。写
$$
       T_R=p(x^2\mathbf1_{|x|>R}),\qquad U(t)=e^{-tH}v.
$$
对每个固定 $j,\tau$，存在 $\epsilon>0$ 使得
$$
  \boxed{\qquad \|T_R^{1/2}U(t)\|\le C R^{-\epsilon}
                 \qquad(R\ge1,\ 1/2\le t\le2).\qquad}              \tag{1}
$$
常数对所有切线和所列源共同。在 $t$ 的任一正紧段也成立。于是对某个 $\nu>0$ 有 $\langle U(1),p(|x|^{2+\nu})U(1)\rangle\le C$。

事实上物理波 $w=(ib)^j v$ 是普通能量增长阶 $d=j+1/2+\tau$ 的实点源，定位倍率和增长常数统一。按[实制备 (4)](restore.md)，对小二幂 $s$ 取单位菱形内的 $A_s$，$\|A_s\|\le C s^{-d}$，有
$$
           \|e^{-a-b}(A_s\Omega-w)\|\le C s
$$
只需取 $n>d+1$，热时的固定常数倍率无影响。令 $G_R=H_{y^2\mathbf1_{|y|>R}}$，由远环稿 (1) 和 $b$ 与 $G_R$ 的强对易，
$$
  \|(1-e^{-G_R})^{1/2}e^{-a-b} w\|
                 \le C(s^{-d}R^{-\epsilon_0}+s)
                 \le C R^{-\epsilon_1}                              \tag{2}
$$
取 $s\asymp R^{-\epsilon_0/(1+d)}$。该步可直接对任意实物理点源用，不须它是最高权。对最高权，在 $b>0$ 标架把外横动量 $k$ Fourier 变到 $Y$，所得波除固定常数为
$$
                (ib)^j e^{-b}\sqrt b\, e^{-bY^2/2} U(1/(2b)).
$$
在 $1/8\le b\le 2,\ |Y|\le1$（如需可扩到任何固定正紧带），$G_R=b\,p((Y+x)^2\mathbf1_{|Y+x|>R})\ge cT_{2R}$。所得
$\|(1-e^{-T_{2R}})^{1/2}U(t)\|$ 在稍大正紧段的 $L^2(dt)$ 范数至多 $C R^{-\epsilon_1}$。在该段有共同 Lipschitz 界，因 $\|H U(t)\|$ 一致有界。故内段上确界仍有严格负幂。最后 $0\le T_R\le\Lambda^2$，$\|\Lambda^2 U(t)\|$ 由余弦时间核的光滑整数分片与点源支撑一致控制。具体每片在质量上有带 Gaussian 小因子的任意快降界，在长度上支到该片余弦时宽的最大值。由 $T_R\le C(1-e^{-T_R})^{1/2}(1+T_R^2)^{1/2}$ 和 Cauchy 得 (1)。二幂求和给所列矩。

## 应力迹的逆质量和

采用[迹真空谱 (3) 前](../balance/ward.md)、[正长度接触 (1)](../balance/zero.md)和 t16w [固定截断 (3)][bridge]（Git blob 49d4cf4c64b1、404f95dcc420、33e3d72580bc）。$J_\ell$ 表欧氏符号下除去质量平方的真空迹标记，$Z=J_t1$ 是剪切波在正长度上的相容代表。$\Theta$ 为局域迹场，故 $v=M^2 J_\ell1$ 在不计固定 Wick 符号时是标量内部点源，有
$$
           \|\mathbf1_{M\le u}v\|\le C u^{5/2}\qquad(u>0).
$$
低端同样成立。由 (1) 和单位换算，对全部 $l>0$，
$$
 \begin{aligned}
        \|U(l^2)\|&\le C l^{-5/2},\\
        \|T_R^{1/2}U(l^2)\|&\le C l^{-3/2}
                                 \min(1,(l/R)^\epsilon).
 \end{aligned}                                                      \tag{3}
$$
这里 $l^{5/2}$ 乘换单位后的内部源满足 (1) 的假设，原 $T_R$ 换成 $l^2 T_{R/l}$。$l\ge R$ 部分只用 $\Lambda$ 一阶图。

记 $A_R=(1-e^{-T_R})^{1/2}$，$W_s=J_\ell[e^{-s^2 M^2}]$。则对某 $\epsilon'>0$，
$$
 \boxed{\qquad
           \|A_R W_s\|\le C s^{-1/2-\epsilon} R^{-\epsilon}
                           + C R^{-\epsilon'},
                  \quad 0<s\le1,\quad R\ge1 .
       \qquad}                                                      \tag{4}
$$
事实上 $W_s=\int_s^\infty 2l U(l^2)dl$ 为普通范数积分。用 $A_R\le\min(1,T_R^{1/2})$，在 $l\le1$ 用 (3) 第二行。$1\le l\le R^{\epsilon/(1+\epsilon)}$ 仍用第二行，以上用首行，得 $\epsilon'=\epsilon/(2+2\epsilon)$。特别不能将积分到无穷的整段都用未截断的二次矩上盖。

取 $s=R^{-\delta}$，$\delta>0$ 足够小，则在任一固定 $\Lambda\in[c,C]\subset(0,\infty)$，
$$
               \|\mathbf1_{c\le\Lambda\le C}(W_s+2Z)\|
                                  =O_N(s^N)\qquad(\forall N).
$$
确实把 $e^{-s^2 M^2}$ 的 Gaussian 余弦原像平滑截至 $[-c/2,c/2]$，并把积分校准为一。所丢及校正各项在质量 Schwartz 范数任意幂小，普通波误差用质量累计界。截断后的等式由正长度接触给出。此窗内 $T_R\le C^2$，故 (4) 也控制 $T_R^{1/2}$。得到正数 $\nu$ 使
$$
  \boxed{\quad
        \langle Z,\mathbf1_{l\le\Lambda\le2l}
                         p(|x|^{2+\nu}) Z\rangle\le C l^{1+\nu},
                                 \qquad l>0 .
     \quad}                                                         \tag{5}
$$
先取 $l=1$ 作二幂求和。一般 $l$ 用 $s=l$ 的固定倍的正长度截断，换单位后 $l^{1/2}Z$ 为新单位的同类波。也可由 $\Theta$ 的三次单位换算及两次质量除法直接得到。所有量只在正长度窗内，未给 $\Lambda=0$ 的标记赋值。

## 奇磁调和方向

令 $\Phi$ 为内部单磁点，$h_X(u)=\sqrt{K_X(1/u)/u}$。对 [2442d899 统一首项 (1)](../glancing/uniform.md)的实长度磁代表 $Z^{\rm mag}$，同样有某 $\nu>0$，
$$
   \langle Z^{\rm mag},\mathbf1_{\Lambda\le l}
                  p(|x|^{2+\nu}) Z^{\rm mag}\rangle
                   \le C l^{2+\nu}/h_X(1/l)^2 .                    \tag{6}
$$
取 $l=1$。由[低质量对偶 (2)](../glancing/liouville.md)，$\mathbf1_{\Lambda\le1}$ 上可用
$$
           e^{-\lambda^2 H}\Phi/
                    \langle\Phi,e^{-\lambda^2 H}\Phi\rangle
$$
逼近，普通范数误差至多 $C\lambda^{-\eta}$，$\lambda\ge1$。对偶式可直接取输入为 $e^{-\lambda^2 H/2}\Phi$，另在 $\lambda M$ 上按二幂求和。分母可比 $h_X(1/\lambda)^2$。按磁点单位换算，(1) 给这枚逼近向量的 $T_R^{1/2}$ 范数至多 $C\lambda(\lambda/R)^\epsilon/h_X(1/\lambda)$，$1\le\lambda\le R$。因此取 $\lambda=R^\kappa$，$\kappa>0$ 充分小，利用长度带内 $T_R\le1$ 即得某个负幂。再求和及换单位。此处未追求单磁热波上 (1) 的最佳幂，磁预解另有[反馈稿 (1)](../pencil/feedback.md)的更强上盖。

[bridge]: ../../20261211-conformal-locality/shellflux/bridge.md
