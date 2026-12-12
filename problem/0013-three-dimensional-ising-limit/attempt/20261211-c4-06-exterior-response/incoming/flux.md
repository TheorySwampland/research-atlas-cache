# 质量波在特征面上的能量

Lacia，ising-max-06，2026-12-12 UTC。使用[远尾能量 (3)](../pencil/energy.md)的长度链式法则（Git blob `cc8c6d37`）。应用部分再取[两偏振 (1)–(4)](pair.md)（`30634546`）的单枚实际切线、有限高端假设及所引候选前提。$H=M^2,\ \mathcal V=\operatorname{Dom}M$，内积右线性。

## 特征面估计

取 $h=h(\Lambda)$，先令标量函数光滑有界、在大端恒定，$|h'|\le1$。写
$$
   \Gamma=(1-P_0)h'(\Lambda)^2,\quad P_0=\mathbf1_{\Lambda=0},
       \qquad D_h=[H,h],\qquad [h,D_h]=2\Gamma .
$$
若 $v(t)=\cos(tM)a+\sin(tM)b$，$a,b\in\mathcal V$，按 $\Lambda$ 谱测度在左的次序取
$$
  U_s=v(s h)=\int E_\Lambda(d\lambda)\,v(s h(\lambda)),\qquad
             0\le s\le1 .
$$
则
$$
 \boxed{\quad
    \|M U_1\|\le A,\qquad
    \|F(U_1-v(0))\|\le(\pi/2)\|F h\|_\infty A,
       \qquad A^2=\|Ma\|^2+\|Mb\|^2
        \quad}                                                      \tag{1}
$$
对有界长度乘子 $F$ 成立。没有给 $v'(h)$ 本身的普通范数界。

先将 $a,b$ 限于有界质量段。令 $V_s=v'(s h), W_s=v''(s h)$。按 $t$ 作幂级数，可在 $\mathcal V$ 中取和并微分，因为 $h$ 是有界图乘子，质量窗固定。按型有
$$
         H U_s=-(1-s^2\Gamma)W_s+s D_h V_s .
$$
确实 $[H,h^n]=n D_h h^{n-1}+n(n-1)\Gamma h^{n-2}$，导数的位置决定二次项的号。由 $\partial_s U_s=hV_s,\ \partial_s V_s=h W_s$ 和
$2\Re\langle h V_s,D_h V_s\rangle=2\langle V_s,\Gamma V_s\rangle$ 得
$$
          \|M U_s\|^2+\langle V_s,(1-s^2\Gamma)V_s\rangle=A^2 .     \tag{2}
$$
积分 $\|V_s\|\le A(1-s^2)^{-1/2}$ 到端点即给 (1)。对初值的质量截断取差得一般结论。普通积分的定义无歧义，也可在有界时间段将 $v$ 用一阶 Sobolev 逼近，因每一长度谱点处的一维点值误差由该时间段的 $H^1$ 范数控制。

现在把 $h$ 取成长度在远端光滑截平，逐段得到相容的 $v(\Lambda)$。对 $F=F(p\Lambda)$，$F(x)=e^{-x}$ 或 $xe^{-x}$，有
$$
 \begin{aligned}
  \|F(p\Lambda)(v(\Lambda)-v(0))\|&\le C A/p,\\
  \|M F(p\Lambda)(v(\Lambda)-v(0))\|&\le C A .
 \end{aligned}                                                       \tag{3}
$$
第一行直接用 (1)，截平取 $0\le h(\lambda)\le\lambda$。第二行需把第一行同时用于 $e^{-p\Lambda/2}$。取常数 $c>0$ 使 $|c F|\le1/2$，由互补平方对 $cF,\sqrt{1-c^2F^2}$，得
$$
      \|M F(p\Lambda)x\|^2\le C_F\big(\|Mx\|^2+
                 p^2\|(1-P_0)F'(p\Lambda)x\|^2\big).
                                                                    \tag{4}
$$
此处 $|F'|\le C e^{-x/2}$。故对 $x=v(h)-v(0)$，(1) 已足够。送截平端到无穷，局部相容和统一上盖给图内弱极限。此处不需要 $v(\Lambda)$ 本身在全区间平方可积。

## 两偏振误差在质量图中消失

写 $k$ 为两偏振稿 (4) 的两份自由质量波的差，故是 $e^{itM}a_++e^{-itM}a_-$，$a_\pm$ 为普通向量。对 $j=1,2$ 置
$$
       v_{j,p}(t)=\int_0^\infty \frac{p^{j+1}s^j}{j!}
                                     e^{-ps} k(t+s)ds .
$$
这是相同的自由波，两份初值分别乘 $(p/(p\mp iM))^{j+1}$。特别相应的 (1) 中 $A_{j,p}/p\to0$，由固定普通向量上有界乘子的支配收敛。$v_{j,p}(0)\to k(0)$ 普通强收敛，$P_0 k(0)=0$。由 (3)–(4)
$$
      \|F(p\Lambda)v_{j,p}(\Lambda)\|+
       p^{-1}\|M F(p\Lambda)v_{j,p}(\Lambda)\|\longrightarrow0 .
                                                                    \tag{5}
$$
把两偏振稿 (4) 的积分置 $r=\lambda+s$，正好得
$$
   g(p\Lambda)Z-Y_p
              =e^{-p\Lambda}\big(v_{2,p}(\Lambda)
                                     +p\Lambda v_{1,p}(\Lambda)\big).
$$
可先把 $a_\pm$ 限于有界质量段，再在普通积分和 (3) 内各自取极限。这就证明
$$
 \boxed{\quad
    \|Y_p-g(p\Lambda)Z\|+
      p^{-1}\|M(Y_p-g(p\Lambda)Z)\|=o(1).
       \quad}                                                       \tag{6}
$$
不对原本只有普通范数的 $k$ 作无权质量微分。

## 两次取样

令 $d\rho_Z$ 为正长度上 $Z$ 的平方测度，$\mu_\omega$ 为条件位置概率，$\widehat\mu_\omega(p)=\mu_\omega(e^{ipx})$。按[严格正定稿末段](strict.md#全质量图的高频检验)使用精确质量型。对 $g(p\Lambda)Z$，由 $HZ=0$ 在内部及长度链式得到
$$
     p^{-2}\|M g(p\Lambda)Z\|^2=
                      \int (p\lambda)^2 e^{-2p\lambda}d\rho_Z .
$$
具体先用支撑离零的光滑紧截断，二重对易子只留导数的平方。撤去截断时零端有 $g(p\lambda)=O_p(\lambda^2)$，大端有 $Z$ 的平方尾 $C/R$，截断导数项按二幂带趋零。由 (6) 及换轴酉，
$$
 \begin{aligned}
 \left(\int |1-\widehat\mu_\omega(p)|^2 d\rho_Z\right)^{1/2}
   &=\left(\int g(p\lambda)^2d\rho_Z\right)^{1/2}+o(1),\\
 \left(\int (1-|\widehat\mu_\omega(p)|^2)d\rho_Z\right)^{1/2}
   &=\left(\int(p\lambda)^2e^{-2p\lambda}d\rho_Z\right)^{1/2}+o(1).
 \end{aligned}                                                       \tag{7}
$$
因此若 $\mathscr B<\infty$ 且 $Z$ 为普通向量，则第二行右端趋零，左端平方在频率平均下读到两次条件采样异点的概率积分，只能 $Z=0$。对可能奇异的 $Z$，再用[外侧配对 (2)–(5)](rigidity.md)去掉零端奇性。特别 (7) 中误差在根号之外，不能在平方后自动保留绝对小量。
