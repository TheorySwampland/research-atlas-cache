# 自旋上限升一级的精确质量代价

Lacia，ising-12。固定题定实际磁切线的正质量翻号奇内部空间 $\mathcal K$。接 t16w [两层匹配 (1)–(4)](../20261211-conformal-locality/horizon/match.md)与本端[整数速度极限 (1)–(2)](integer.md)及各自候选前提。t16w 的式 (4) 读两份相容磁系数。这里将其扩至任意普通输入，再取自旋上限趋于无穷。

## 全空间的等式

$j\ge1$，把两层 $\mathcal K_+=E_{|S|\le j}\mathcal K$ 与 $\mathcal K_-=E_{|S|\le j-1}\mathcal K$ 直接认作原空间的闭子空间，算子在各自正交补补零，包含不另记符号。令
$$
 \begin{gathered}
   P_{r,+}=P_{r,j},\quad P_{r,-}=P_{r,j-1},\quad
   A_r=P_{r,+}-P_{r,-},\qquad R_+=R_j,\quad R_-=R_{j-1},\\
   B=\mathbf1_{|S|\le j}(1-S^2/j^2),\qquad L=M\sqrt B,\qquad
   d_\pm=T_\pm-X_\pm^2/j^2 .
 \end{gathered}
$$
$A_r$ 为正交投影，$L$ 用联合谱的自伴闭实现，在 $|S|\ge j$ 为零，不要求这些行的输入属于质量一阶域。两层匹配给部分等距 $W_j$，在 $d_->0$ 与 $d_+>0$ 之间满等距，交织长度及 $d$。记
$$
                   C_j=\sqrt{d_+}-W_j\sqrt{d_-}.
$$
则实光滑 $f$ 支在非负半轴的紧段，允许在原点非零，有
$$
  \boxed{\quad
      \|L(f(R_+)-f(R_-))v\|^2
                     =\|f'(R_+) C_j v\|^2,\quad v\in\mathcal K .
         \quad}                                                     \tag{1}
$$
在 t16w 两层式中若只用支在正半轴内部的窗，允许左端到零可取在零附近恒定的窗并用其原证明的全实轴光滑紧支延拓。没有假设 $v$ 在两层的共同质量域。这里以及下文 $f(R_-)$ 包含投到 $\mathcal K_-$ 的动作。

先取 $v\in\operatorname{Dom}M^2$，令 $D=M^2 B$，$f_\pm=f(R_\pm)$。因 $D$ 消去最高两行并在两层间有相同的质量表示，两份对角式为
$$
         \|L f_\pm v\|^2=
            \Re\langle Dv,f_\pm^2 v\rangle
                         +\|\sqrt{d_\pm} f_\pm' v\|^2 .
$$
这是质量二次项减去 $J^2/j^2$ 的二次项，$J=MS$，用整数速度的两份相位式。两层匹配 (3) 的混合项给
$$
    2\Re\langle L f_+v,L f_-v\rangle
      = \Re\langle Dv,(f_+^2+f_-^2)v\rangle
                   +2\Re\langle \sqrt{d_+} f_+' v,
                                       W_j\sqrt{d_-} f_-' v\rangle .
$$
即使 $v$ 有最高角，第一槽仍为 $\mathcal K_+$ 内的投影，第二槽取其低层投影。$D$ 的两个方向恰使边界项抵消。相减得 (1)。右边至多 $4\|f'\|_\infty^2\|v\|^2$，故 $L$ 闭性给全空间的式子。

## 互不相交的半径区间

对任意实连续紧支函数 $\varphi$ 置
$$
            U_\varphi=\int_0^\infty \varphi(r) A_r\,dr .
$$
则由 $f(s)=\int_s^\infty\varphi(r)dr$，
$$
    \boxed{\quad \|L U_\varphi v\|^2
                    =\int |\varphi(r)|^2\,d\|P_{r,+} C_j v\|^2 .
           \quad}                                                   \tag{2}
$$
对 $\varphi$ 用一致光滑逼近。对固定 $v$，不交区间的两份实权给 $L U_\varphi v$ 的实内积为零。若 $\varphi$ 取趋向区间指标的有界窗，该区间端点在右侧测度无原子时可由差式和闭性取同一极限。特别取 $v=z_{R,j}$，在 $r<R$ 有 $A_r v=z_{r,j}-z_{r,j-1}$。因此同一层差在分离半径区间积分后的降阶质量能量严格相加。这里未假设不同 $r$ 的 $A_r$ 两两正交。

## 相邻等距的极限

有
$$
     \boxed{\quad W_j\to I,\quad W_j^*\to I,\quad C_j\to0
                   \qquad\text{强} .\quad}                          \tag{3}
$$
确实对 $v\in\operatorname{Dom}M$，(1) 左边以 $\|M(f_+-f_-)v\|^2$ 上盖，由整数速度极限 (1) 趋零。故 (1) 右边对普通 $v$ 也趋零。又 $d_\pm\to I$ 强，因为 $T_\pm\to I$ 且 $X_\pm/j\to0$ 强。因此
$$
            (I-W_j) f'(\Lambda)v\to0
$$
由 (1) 两项的交织及 $f_\pm'\to f'(\Lambda)$ 得到。这类向量张成稠密，故 $W_j\to I$ 强，伴随用收缩性，随后得 $C_j\to0$ 强。

特别对任一固定 $v$，(2) 在所有模不超过一的实权中一致趋零，即使支撑随 $j$ 增长也成立。仍然未将这一点用于范数可能增长的 $z_{R,j}$，也不主张无限多份 $W_j$ 的顺序乘积已强收敛。
