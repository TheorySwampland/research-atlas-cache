# 天球点数的三角选择式

ising-max-03，Lacia。采用[保留映射 (1)–(5)](thin.md)、[两端测量 (1)–(4)](channel.md)、[物理正质量][mass]及各自的逐条候选前提。$P_I$ 表**全部**能量支在 $I$，$P_{I,j}$ 仅表 $I$ 内的方向数等于 $j$，后者不限制区外。可取有限弧并，端点照保留稿处理。$P_{I,0}$ 表能量全在补弧。在整锥标准部分，位置都是天球能量方向，按不同支撑点计数。$N$ 为标准整锥代数。

## 定理

固定整数 $j,k\ge0$。对任意 $X\in N$，$\xi=P_{I,j}\xi,\ \eta=P_{I,k}\eta$，有
$$
        \boxed{\quad
          \langle\xi,D_{I,z}(X)\eta\rangle
                =\sum_{l=|j-k|}^{j+k} a_l z^l,\qquad 0\le z<1 ,
            \qquad \sum_l a_l=\langle\xi,X\eta\rangle .
            \quad}                                                 \tag{1}
$$
特别，对每个 $l$，
$$
  \boxed{\begin{split}
     P_{I,l} X\Omega=0&\ \Longrightarrow\ a_l=0,\\
     \Big(\sum_{l=|j-k|}^{j+k} P_{I,l}\Big) X\Omega=0
                  &\ \Longrightarrow\ P_{I,j} X P_{I,k}=0 .
  \end{split}}                                                      \tag{2}
$$
推广到 $N'$ 只要交换两代数。在保留稿 (5) 的稠密测试上，$a_l$ 还是 $P_{I,l}X\Omega$ 的有界线性泛函，常数可取该处右端的 $n_4$ 乘积及 $10^{j+k}$。没有声称此界只依赖两测试的普通范数。

## 两侧分别计数

对有限格表按哪些开格有能量作正交分解。先截 $\xi$ 至有能量的格恰有 $j$ 个，截 $\eta$ 至恰有 $k$ 个。两次截断在加密极限的向量误差都趋零。取一对分量 $\xi_S,\eta_T$，其中 $S,T$ 各有 $j,k$ 格。对保留格表 $R$ 写 $F_R$ 为保留全部外部及 $R$ 的条件期望。则

* $S\triangle T\not\subset R$ 时 $\langle\xi_S,F_R(X)\eta_T\rangle=0$。因为至少有一枚不保留格的零能投影区别两槽，而 $F_R(X)$ 与该投影交换。这一投影可以用支在格内的非负连续角测量的零空间读出。
* 两槽都在保留 $S\cup T$ 的投影像内。对任意 $B\in N$，在该投影 $P$ 两侧压缩后，$PBP=P F_{S\cup T}(B)P$。事实上该子空间由条件期望像内有界元作用真空闭张成，用双模性和保真空即可。故矩阵元仅依赖 $R\cap(S\cup T)$。

独立保留每格的概率为 $z$。非零项因此含因子 $z^{|S\triangle T|}$，其余因子为 $S\cap T$ 内每格的一次多项式。总次数至多 $|S\cup T|$，最低次至少 $|j-k|$。对有限个分量求和，在 $z=1$ 取值正好是原压缩。取逐次细分极限，$0\le z<1$ 由保留稿 (1) 及算子范数不增收敛，$z=1$ 则由输入截断收敛。固定次数的多项式逐点收敛使各系数都收敛，得到 (1)。

为证 (2)，先取保留稿 (5) 的测试。由 Riesz 表示，有一枚 $u$ 使
$\langle\xi,B\eta\rangle=\langle u,B\Omega\rangle$ 对每个 $B\in N$ 成立。于是
$$
   \sum_{l=|j-k|}^{j+k} a_l z^l
        =\langle u,z^{\#_I} X\Omega\rangle
        =\sum_{l\ge0}z^l\langle u,P_{I,l}X\Omega\rangle .
$$
绝对收敛和幂级数唯一性给 (2)。由于固定阶系数可从有限个实 $z$ 的取值恢复，零式延至任意两槽。这个步骤需要四阶输入或其它可把非真空配对移到真空腿的理由。只对有界元的真空腿直接求系数不足以给 (2)。

## 一枚孤立方向只能读真空和两方向

取 $I$ 为[两尖稿](separate.md)中的闭弧，令 $P_{(2)}=\mathbf1_{\#_{S^1}=2}$，$S=P_{I,1}$。对任意 $A\in M=\mathcal M(V_+)$ 置 $X=\mathbb E_I(EAE|_E)$。$X\Omega=P_I A\Omega$，这份波中没有全体能量仅支在一条方向上的非真空部分，否则 $\mathcal P^2=0$。于是
$$
 \boxed{\begin{gathered}
   S D_{I,z}(X) S=(1-z^2)\omega(A) S+z^2 S X S ,\\
   P_{(2)} P_I A\Omega=0
             \quad\Longrightarrow\quad S X S=\omega(A) S .
 \end{gathered}}                                                     \tag{3}
$$
常数项由 $D_{I,0}(X)\Omega=\omega(A)\Omega$ 和分离性识别。对预定的紧局域 $A$，用固定时间平移进入 $M$ 再移回，因 $P_{(2)},P_I,S$ 约化平移，得到
$$
      P_{(2)}P_I A\Omega=0
         \quad\Longrightarrow\quad
               S\mathcal T_I(A) S=\omega(A) S .                    \tag{4}
$$
特别若天球测量没有恰好两个方向的谱分量，任何一侧恰有一个方向的标准波在该端的全部固定局域测量都趋于真空。另一侧可以有任意多方向。若 $P_{(2)}\ne0$，则在稠密两槽上 (3) 的非真空项满足
$$
   |\langle \xi,(X-\omega(A))\eta\rangle|
        \le 100\, n_4(\sigma_{-i/4}Z)\, n_4(\sigma_{i/4}Y)\,
                         \|P_{(2)}P_I A\Omega\|
                                                                    \tag{5}
$$
其中 $\xi=S Y\Omega,\eta=S Z\Omega$，$Y,Z$ 为整模解析对易侧元。$A$ 在此式中取整锥内。此处的两方向为**真实天球测量上全支撑**，与有限光面上的近两团不是同一个事件。

## 两个不同角区

另设 $I_1,I_2\subset I$ 为隔开的小闭弧。取 $\xi,\eta$ 在 $S$ 内并分别要求弧内唯一方向在 $I_1,I_2$。则 (5) 右侧的两方向投影可进一步限到 $I_1,I_2$ 各一。确实取含这两端点分隔的网格，前述 $S\triangle T$ 由两个不同的格组成。单独在 $I_1,I_2$ 内各作概率 $z_1,z_2$ 保留，其余 $I$ 内的格不保留。真空项在这两槽间为零，只剩 $z_1z_2$ 的系数。应用同一 Riesz 表示即可，测试可先以角条件期望删去 $I\setminus I_i$ 后再取次数，代价不增。

因此对 $A\in M$，这类两槽下的 $x\mapsto\langle\xi,\mathcal T_I(\tau_x A)\eta\rangle$，在 $x$ 为未来平移时有两种表示。一边由 (5) 的向量 $u$ 及真空腿给出**两枚未来零动量之和**的 Fourier 变换，另一边用平移协变及 $\mathcal T_I(A)$ 与区外角能量对易，只有**两枚未来零动量之差**。若还将两方向在彼此上施加独立非负的平移剖面，对 $X$ 用同一证明也有对应的两变量式，见[分角边值](crossing.md)。后一种表示的谱严格类空，不能单凭在未来开区一致就把两种有号支撑直接取交。

[mass]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
