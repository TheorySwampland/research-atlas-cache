# 七次模型的四十二维

**定理。** $q=7$ 时 $N=42,43$ 均成立完整 RC。证明使用 [七次四十维](septic.md) 已有的两个强块及该文的各项输入，增加[十三维](bridge.cpp)和[十七维](restricted.cpp)上的精确小矩阵。验证说明见[限制映射的有限域证明](restricted.md)。

## 需要修复的两个核

仍按低到高记强块六层为 $A,J,K,S,V,T$。下标区分两块。十九维取五次 $P$、三次 $D$，设

$$
W_P=\ker(P:A_{19}\to T_{19}),\qquad
W_D=\ker(D:J_{19}\to V_{19}).
$$

假设 $P,D$ 在 $A_{19}$ 上联合单射，且有三个三次 $D_i$ 和五个四次 $N_j$ 给出单射

$$
W_D^{\oplus3}\oplus W_P^{\oplus5}\to V_{19},\qquad
(h_i,b_j)\mapsto\sum_i D_i h_i+\sum_j N_j b_j .
\tag{1}
$$

二十三维取[四十维条件 (2)](septic.md)的 $L,M,M_1,M_2,M_3$，并要求五个三次 $R_j$ 给联合单射

$$
J_{23}\to(V_{23}/M A_{23})^5.
\tag{2}
$$

令作用于两块的实际七次形式为

$$
F_0=P L+D M,\qquad
F_1=\sum_i D_i M_i+\sum_j N_j R_j .
$$

底层为物理次数 $7+9=16$，总相对支撑 $0,\ldots,10$。因 $L,M$ 底层单射、$P,D$ 联合单射，$F_0$ 在相对次数零单射。次数一的两份输入按下表映射，表中省略不影响核的整体符号。

| 输入 | $PL$ 的靶 | $DM$ 的靶 |
| --- | --- | --- |
| $A_{19}J_{23}$ | $T_{19}S_{23}$ | $S_{19}T_{23}$ |
| $J_{19}A_{23}$ | 零 | $V_{19}V_{23}$ |

所以核包含于 $(W_P\otimes J_{23})\oplus(W_D\otimes A_{23})$。投到 $V_{19}\otimes(V_{23}/M A_{23})$，旧像为零。$F_1$ 对第一份只有 $N_j R_j$ 进入这一投影，对第二份只有 $D_i M_i$ 进入。由 (1) 的直和单射及二十三维的两组商单射，$F_1$ 在上述整个较大空间上投影单射。来自第二块的奇因子在第一份上仅有一个固定符号。于是一般 $t$ 使 $F_0+t F_1$ 在低两层单射。再按[一阶秩判据](triple.md)及对偶性，实际扰动两个旧微分之和，得到支撑 $[18,24]$。添旁观变量给 $43$ 维的 $[18,25]$。最后在全系数空间取开集，欧拉数给出全部指定重数。

## 十九维输入

在[十七维块](septic-input.md)上记五次同构为 $P_0$，三次为 $r$，另取一次 $v$。定义

$$
\begin{aligned}
 W&=\ker(r:J\to V),\\
 H&=\ker(r:K\to T),\\
 G&=\{k\in H:v k\in r A\}.
\end{aligned}
$$

[有限域证明](restricted.md)给出以下输入。

* $r:A\to S$ 单射。
* 六个二次 $Q_i,Q_i'$，$1\le i\le3$，在 $W$ 上直和映到 $S$ 单射，即六个像直和且各自单射。
* 同样的二次形式和两组三次 $r_i,r_i'$，$1\le i\le3$，给出单射
  $$
  \begin{aligned}
  G^{\oplus3}\oplus W^{\oplus6}&\to V^2,\\
  (k_i,b_i,c_i)&\mapsto
  \left(\sum_i Q_i k_i+\sum_i r_i b_i,\
  \sum_i Q_i' k_i+\sum_i r_i' c_i\right).
  \end{aligned}
  \tag{3}
  $$

添两个旁观变量 $x,y$，$\theta=xy$。取

$$
P=P_0+\theta r,\qquad D=r+\theta v,\qquad
D_i=xQ_i+yQ_i',\qquad (N_j)_{j=1}^6=(x r_i,y r_i')_{i=1}^3 .
$$

按[六层旁观分解](septic.md)，$A_{19}=J+xA+yA$，$J_{19}=K+xJ+yJ+\theta A$。$P$ 在 $xA+yA$ 上由 $P_0$ 同构检测，故 $W_P=W\subset J$。$W_D$ 恰为

$$
xW+yW+\{k+\theta a:k\in G,\ r a=-v k\}.
$$

这里 $a$ 由 $k$ 唯一确定。每一份 $D_i$ 把 $x b+y c$ 送到 $\theta(Q_i c-Q_i' b)$，把 $k+\theta a$ 送到 $x Q_i k+y Q_i' k$。所以在 $\theta S$ 中首先由六个二次的直和单射检测三份 $xW+yW$，在 $x V+y V$ 中由 (3) 检测其余输入。于是 (1) 甚至对六份 $N_j$ 成立，可以删去任意一份。

还要保证 $P,D$ 在 $A_{19}$ 上联合单射。这个要求可分开特化。仍用同一 $P$，其核 $W\subset J$。选择 $D$ 为 $xQ_1$，用上面的 $Q_1$ 在 $W$ 的单射，得到 $xQ_1 W\subset xS$ 上的检测。两个要求都是全系数参数上的非空开条件。(1) 可写为在直和上的一个联合检测，同时列出每份 $P,D$ 的零方程即可。六层在添两个旁观变量的特化处均已达一般维数，故这些开集与十九维强开集可相交。后面不要求继续沿用某个特化时的 $P,D$。

## 二十三维输入的准备

对 $n=13,15,17,19$ 仍取[四十维证明](septic.md)的深度二次形式 $L$，$U=L^2$。以下要求四个一般三次形式 $r_i$ 分别在三处联合单射

$$
K\longrightarrow T^4,\qquad
J\longrightarrow(V/UA)^4,\qquad
A\longrightarrow(S/LJ)^4 .
\tag{4}
$$

为递推，另设 $r,s$ 为一般三次、$v$ 为一般一次、$Q$ 为一般二次。依次使用下列辅助单射，括号中为各分量的像

$$
\begin{array}{ll}
\text{(i)} & J\to V^2,\quad (rj,sj),\\
\text{(ii)} & K\to T^2\oplus V,\quad (rk,sk,Lk),\\
\text{(iii)} & A\to S,\quad s a,\\
\text{(iv)} & K\to T^2\oplus S,\quad (rk,sk,vk),\\
\text{(v)} & J\to V\oplus K,\quad (sj,vj),\\
\text{(vi)} & K\oplus J\to T^2\oplus V^2,\quad (rk,sk,sj,Q k+r j).
\end{array}
$$

十三维的 (4) 和 (iii) 至 (vi) 见[十三维联合子式](restricted.md)。令 (vi) 中 $k=0$ 得 (i)，令 $j=0$ 并把一般 $Q$ 作为一般 $L$ 得 (ii)。以下每一次提到的“取交”均在全系数不可约参数空间中，二次、三次或一次参数可以自由选取。

### 辅助条件的升维

使用[添两个旁观变量的分解](septic.md)，记 $X=\langle x,y\rangle$ 和 $L'=L+\theta$，$\theta=xy$。

* (i) 至 (iv) 给新 (i)。在 $J'=K+XJ+\theta A$ 上取 $r+\theta v,s$。一次辅助分量由 (i) 检测，$\theta A$ 由 $s$ 经 (iii) 检测，余下 $K$ 由 (iv) 检测。
* (i)、(ii) 给新 (ii)。在 $K'=S+XK+\theta J$ 上取纯旧 $r,s$ 及 $L'$。$\theta J$ 由 (i) 检测，$XK$ 由 (ii) 检测，剩余的 $S$ 由 $L'$ 的 $\theta$ 项检测。
* (iii)、(v) 给新 (iii)。取 $s+\theta v$，在 $A'=J+XA$ 上用 (v) 检测 $J$，用 (iii) 检测 $XA$。
* (vi) 给新 (iv)。取 $r-yQ,s$ 和一次形式 $x$。在 $K'$ 中被 $x$ 消去的恰为 $x k+\theta j$。两条三次方程分别为 $-x r k+\theta(r j+Q k)=0$ 和 $-x s k+\theta s j=0$，正是 (vi)。

所以十五维具备 (i) 至 (iv)，十七维具备 (i)、(ii)。这些升维均只使用中间六层，秩开性同前。

### 保持三处联合单射

对 $13\to15\to17\to19$ 的每一步，旧块都具备 (i)、(ii)。下面从旧 (4) 得新 (4)。

1. 对 $K'=S+XK+\theta J\to T'$，先用两份纯旧 $r,s$。它们把 $\theta J$ 清零，并使 $XK$ 的两个系数均在 $F=\ker(r,s)|_K$。另两份取 $xQ+yR,\ xQ'+yR'$。两者的 $\theta$ 行在 $XF$ 上联合单射可由 $Q=R'=L,\ R=Q'=0$ 证明，此时用 (ii)。对 $S$，其一次辅助行需要 $Q,R,Q',R'$ 在 $S\to T$ 联合单射，即[检验甲](septic.md)。两项均为非空开条件，故可同时选取。
2. 对 $J'=K+XJ+\theta A\to V'/L'^2 A'$，用四份纯旧三次 $r_i$。$XJ$ 处是旧 (4) 的第二项。其余输入 $k+\theta a$ 在联合核中，便有 $r_i k=U j_i,\ r_i a=2L j_i$。于是 $r_i(2k-L a)=0$，由旧 (4) 第一项得 $2k=L a$，再由第三项得 $a=0$，继而 $k=0$。
3. 对 $A'\to S'/L'J'$ 也用纯旧三次。由 $(b,d)\mapsto b-Ld$ 作用于 $V+\theta K$，得到
   $$
   S'/L'J'\simeq (V/UA)\oplus X(S/LJ).
   $$
   因为 $L'(k+\theta a)$ 的两分量为 $L k,k+L a$，正好商去 $UA$。现在输入 $J+XA$ 分别由旧 (4) 的第二、三项检测。

这证明十九维的 (4)。

### 添四个旁观变量

在十九维取以上数据，添 $Y=\langle y_1,\ldots,y_4\rangle$，取[四十维证明](septic.md)中的 $\omega,H_0=t_0 L,\ M=U+\omega H_0+\omega^2$，$t_0\ne0,\pm1$。为得到 (2)，取四份纯旧 $r_i$ 和第五份 $\sum_i y_i Q_i$，其中四个 $Q_i$ 通过检验甲。

输入 $J_{23}$ 按相对旧底层次数三写作

$$
S+Y K+\Lambda^2Y J+\Lambda^3Y A.
$$

四份纯旧三次在 $S$ 上均为零。$\Lambda^2Y J$ 分成原始二次与 $\omega$ 方向。若落在 $M A_{23}$，原始各行必在 $UA$，而 $\omega$ 行因 $\omega^2$ 输出为零也必在 $(U-H_0^2)A=UA$，见[四十维的消元](septic.md)。由 (4) 第二项，$\Lambda^2Y J$ 全零。

将另两项逐个 $y\in Y$ 的基向量写成 $y(k+\omega a)$。两个输出来自同一份 $Y J$ 的原像，故在商中消失要求 $r_i k=U j_i,\ r_i a=t_0 L j_i$，将同时出现的负号吸收到 $j_i$ 中。于是 $r_i(t_0 k-L a)=0$，再用 (4) 第一、三项得 $a=k=0$。

最后仅余 $S$。第五份输出只有 $Y T$ 行。它若属于 $M A_{23}$，其 $Y J$ 原像必须满足 $\omega H_0 j=0$，故 $j=0$。于是全部 $Q_i$ 都消去这个 $S$ 元素，由甲它为零。

此处的靶 $V_{23}$ 在相对次数六，已为最小维数。底层 $A_{23}$ 在特化时可能更大，将五份 $M$ 原像与 $J_{23}$ 同时作为源，刚才证明的是该整张上同调矩阵单射，因 $M$ 本身也底层单射。由[开性判据](chain.md)转到一般系数。这个开集与二十三维已有的所有条件相交即给 (2)。
