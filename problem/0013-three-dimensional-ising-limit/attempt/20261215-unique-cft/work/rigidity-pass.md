# 从带核误差的标记传到分块导数

本页把[分离 Ward 检验](rigidity-ward.md)与[实际步骤 (7)](rigidity-actual.md)、[固定环 (3)](rigidity-jet.md)相接。即使标记多于中心维数、粗化还带有核方向误差，也能直接传配对。末节在有限环里只解**一枚固定点**的核方程，不构造整个流的共轭。

## 实际步骤

记 $A_i=DT(q_i)$，$r_i=\|T(q_i)-q_i\|$。取 $1$ 旁的有限谱读出 $P_i$ 到 $\mathbb R^m$，使 $P_i A_i=B_i P_i$。读出坐标固定为先投到该谱空间，再用基点中心投影读出。于是 $B_i$ 接近恒等，$P_i$ 在邻域有界且 $\|P_{i+1}-P_i\|\le C r_i$。以下只用这三条及 $P_i$ 在原中心上的可逆性。

允许另一标记空间 $\mathbb R^k$，$k\ge m$，一步矩阵 $F_i$。设有标记到分块扰动的映射 $M_i$ 以及核方向 $I_i$，并有

$$
\begin{aligned}
 A_i M_i &= M_i F_i+I_i E_i+O(r_i),\\
 A_i I_i &= I_i C_i+O(r_i).
\end{aligned}                                                       \tag{1}
$$

要求各算子一致有界，$(1-C_i)^{-1}$ 一致有界。核参数可在 Banach 空间中。令 $W_i=P_i M_i$，假设 $W_i$ 有一致有界的右逆，且 $|W_{i+1}-W_i|\le C r_i$。若 $M_i$ 有该逐步估计则后一条件自动成立。只在投影后有 (1) 的误差界也足够。

设标记配对 $H_i$ 对称正定，$H_i,H_i^{-1}$ 一致有界，且

$$
             |H_i F_i-F_i^{\mathsf T} H_i|+|H_{i+1}-H_i|
                                                 \le C r_i.        \tag{2}
$$

例如 $F_i$ 与 $H_i$ 可由[十项消元 (4)](rigidity-ward.md)取得。取

$$
              R_i=W_i H_i^{-1}W_i^{\mathsf T},\qquad
                              \widehat H_i=R_i^{-1}.
$$

则 $\widehat H_i,\widehat H_i^{-1}$ 有统一上盖，而且

$$
    |\widehat H_i B_i-B_i^{\mathsf T}\widehat H_i|
                       +|\widehat H_{i+1}-\widehat H_i|\le C' r_i.    \tag{3}
$$

**证明。** 置 $Y_i=P_i I_i$。由 (1) 得 $B_iY_i-Y_i C_i=O(r_i)$，即

$$
           Y_i(1-C_i)=O(r_i)-(B_i-1)Y_i .
$$

右乘 $(1-C_i)^{-1}$，缩小邻域使末项吸收，得 $Y_i=O(r_i)$。故 $B_i W_i=W_i F_i+O(r_i)$。条件 (2) 给 $F_i H_i^{-1}-H_i^{-1} F_i^{\mathsf T}=O(r_i)$。所以

$$
         B_i R_i-R_i B_i^{\mathsf T}
                =W_i(F_i H_i^{-1}-H_i^{-1} F_i^{\mathsf T})W_i^{\mathsf T}
                     +O(r_i) = O(r_i).
$$

$W_i$ 的有界右逆使 $W_i^{\mathsf T}$ 有统一正下界，故 $R_i$ 一致正定。左右各乘 $R_i^{-1}$ 得 (3) 的第一项。对 $R_i$ 的逐步差展开并用逆矩阵差公式即得第二项。证毕。

这样 $P_i,B_i,\widehat H_i$ 已给[实际步骤 (7)](rigidity-actual.md)。这里没有要求标记坐标唯一，也无需实际求出使核误差变零的基变换。

## 有限阶不动点

同一证明可在[有限环 (2)](rigidity-jet.md)中逐字使用，把 $O(r_i)$ 改为零、可逆与正定只查常数项，并删去随步变化的要求。求 $Y_i=0$ 时可先看常数项，再看极大理想各次幂商。若 $B_i$ 常数项为恒等，$1-C_i$ 常数项可逆，每步都给零。谱读出在有限环中也可取解析谱读出先作有限次 Taylor 再取商，或按[固定环稿](rigidity-jet.md)中的分块消元逐次构造。

以下说明如何利用一份带核的局部读出在任意给定的有限环内取得 (1)。固定环记作 $R_n$，其极大理想记作 $\mathfrak n$，$\mathfrak n^n=0$。记通用固定点为 $\bar z$，基点取零，中心投影为 $P$。设给出有限阶公式

$$
       T(Q(g,l))=Q(B(g),\Gamma(g,l)),\qquad
            Q(0,0)=0,\quad B(0)=0,\quad\Gamma(0,0)=0 ,              \tag{4}
$$

等式只要求到 $n$ 阶。$g$ 在 $m$ 维空间中，$l$ 为核参数。要求 $DB(0)=1$，$P D_g Q(0,0)$ 为同构，$1-D_l\Gamma(0,0)$ 可逆。这是[旧一步核修正 (1)](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的代数情形。以下不使用该稿的共轭方程 (2) 或结论 (3)。

对 (4) 在核方向求导，得 $A D_l Q=D_l Q D_l\Gamma$ 于基点。因此 $P D_l Q=0$。在 $R_n$ 中只解

$$
                 P Q(g,l)=P\bar z,\qquad \Gamma(g,l)=l .           \tag{5}
$$

其关于 $(g,l)$ 的基点微分是下三角、对角可逆。按 $\mathfrak n^j/\mathfrak n^{j+1}$ 逐次线性求解，唯一得到常数项为零的 $(g,l)$。无需对任何邻近的普通实 $g$ 求解 (5)。

**此时必有 $Q(g,l)=\bar z$ 且 $B(g)=g$。** 写 $Y=Q(g,l)-\bar z$，$d=B(g)-g$。初始 $Y,d\in\mathfrak n$。若两者均在 $\mathfrak n^j$，则由 (4)–(5) 与 $T\bar z=\bar z$，

$$
              (A-1)Y=D_g Q(0,0)d \pmod{\mathfrak n^{j+1}} .
$$

投到中心，左侧为零，故 $d=0$ 在此层成立。又 $P Y=0$，在补空间 $A-1$ 可逆，故 $Y=0$ 在此层也成立。归纳到 $n$ 即得。

最后先对 (4) 微分再代入这枚固定点。恰有

$$
\begin{aligned}
         DT(\bar z) D_g Q &= D_g Q\, DB(g)+D_l Q\,D_g\Gamma,\\
         DT(\bar z) D_l Q &= D_l Q\,D_l\Gamma .
\end{aligned}                                                       \tag{6}
$$

因 $\mathfrak n^n=0$，微分只需 (4) 到 $n$ 阶。于是 $M=D_g Q$，$I=D_l Q$，$F=DB(g)$ 满足 (1)。若有[有限分离 Ward](rigidity-ward.md)给出的 $H F=F^{\mathsf T}H$，由上文得[固定环检验 (3)](rigidity-jet.md)。这一路只需 (5)–(6)，不解高阶形式核共轭。

## 依赖边界

[线性谱](rigidity-spectrum.md)给出单位圆半单与候选径向标记到中心的满射。[初级识别](rigidity-primary.md)可进一步给出 (5) 所需的中心同构。实际步骤的路线只需 (1)–(2) 与满射，无须同构。有限环的路线使用 (4) 和固定点上的标记 Ward 公式，其候选来源仍包括[局部插入](../../20261211-ising-c4-07-radial-comparison/sphere/insertion.md)、[换元](../../20261211-ising-c4-07-radial-comparison/sphere/change.md)、[有限程代表](../../20261211-ising-c4-07-radial-comparison/sphere/local.md)、[核修正](../../20261211-ising-c4-07-radial-comparison/sphere/dress.md)和[读出](../../20261211-ising-c4-07-radial-comparison/sphere/read.md)。这里没有宣称从原格直接证明上述物理输入。
