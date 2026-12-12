# 软磁源下同时表示原自旋和远端磁荷

本稿是有限图的独立恒等式。起点为[子图换源](../extension/third.md)中的双色电流。允许原层读数的自旋 Fourier 系数有负号。用第二份电流接一枚鬼点，在内部的每个分量上分别汇总第一份的可能源。下文 $B$ 表实际读自旋的有限站集。

## 共同表示

在零场铁磁图 $L$ 取 $o\notin B$。记 $K(i,j)=E\sigma_i\sigma_j$。第二张图 $L_h$ 在 $L$ 外加一站 $g$，以 $h_i>0$ 连接 $i\in B$ 和 $g$，令
$$
             v_i=\tanh h_i,\qquad
             k_h(o)=\langle\sigma_o\sigma_g\rangle_{L_h}>0 .
$$
允许 $h_i=+\infty$，按极限理解。取 $0\le t_i\le v_i$，给第一层原自旋作独立读出 $W_i=\epsilon_i\sigma_i$，其中 $\epsilon_i$ 是独立于一切原变量、彼此独立的符号，$E\epsilon_i=t_i$。

另作下述抽样。

1. 在 $L$ 取无源电流 $n$，独立在 $L_h$ 取 $og$ 两源电流 $m$。记内部多重边 $T=n+m|_L$，只用 $L$ 内部正流量边取分量，孤立站单列。$C_i$ 为 $i$ 的分量，$H=C_o$，记
   $$
             D=\partial T\mathbin\triangle\{o\}\subset B .
   $$
   它恰为鬼边上流量为奇数的站集。
2. 给内部每个分量 $C$ 独立公平符号 $\xi_C$。给定电流再独立取符号 $\eta_i$，与 $\xi$ 独立，均值为
   $$
                 r_i=t_i v_i^{\,1-2\mathbf1_{\{i\in D\}}}\in[0,1].
   $$
   写 $\widehat W_i=\eta_i \xi_{C_i}$。

则对 $B$ 上任意实读数 $F$，
$$
 \boxed{\qquad
   E F(W)=E F(\widehat W),\qquad
   E[\sigma_o F(W)] = k_h(o) E[\xi_H F(\widehat W)] .
 \qquad}                                                          \tag{1}
$$
右边的符号期望包括上述各步。$H$ 必交 $B$，因为 $og$ 电流有一段到首个接点的内部路。若各 $v_i=t_i=1$，(1) 没有读出噪声，分量直接给原律的一次着色。$k_h(o)$ 此时是 $B$ 全正条件下的 $o$ 磁化。

## 固定内部多重边

记 $A\subset B$，$b=|A|\bmod2$。在 (1) 对应奇偶的一式中取 $F(w)=\prod_{i\in A}w_i$，另一式自动为零。左边除去 $\prod_{i\in A}t_i$，是 $L$ 上源 $A\triangle b\{o\}$ 与无源的配分比。右边的分量符号平均给出
$$
       \mathbf1_{\{|A\cap C|\equiv b\mathbf1_{\{C=H\}}
                                      \pmod2,\ \forall C\}}
                       \prod_{i\in A} r_i .                         \tag{2}
$$

给定 $T$，内部各单位边编号着双色。任意指定第一色源，若每个分量上为偶数，都有同样多的分法。这由在每分量内取路径模二和，沿路径交换颜色得到。故可把 $n$ 的无源改为 $A\triangle b\{o\}$，其可行条件恰为 (2) 的指示。若 $b=0$，保持 $m$ 的 $og$ 源，若 $b=1$，把 $m$ 改为无源。两种情形都把鬼边的奇站集从 $D$ 改为 $D\triangle A$，反向操作也成立。逐边求和后，鬼边偶权与奇权分别为 $\cosh h_i$ 和 $\sinh h_i$。新旧权比为
$$
                  \prod_{i\in A}v_i^{1-2\mathbf1_{\{i\in D\}}}.
$$
再乘 $\prod_{i\in A}t_i$ 正是 (2) 的乘积。$b=1$ 时第二色改为无源，配分比多出 $1/k_h(o)$。这证 (1)。硬接极限也可直接对鬼边奇偶权先同除以 $\cosh h_i$。

## 正的标记及空间矩

给定内部多重边，$F$ 递增时 $E[\xi_H F(\widehat W)\mid T]\ge0$。事实上可先把每个 $\widehat W_i$ 改为独立二值变量的对应条件均值，在 $F$ 的多线性延拓上计算，得到 $F_{\mathrm{mult}}((r_i\xi_{C_i})_i)$。该延拓在立方内仍递增。固定其它分量符号后，$H$ 取正和取负的半差非负。由 (1) 可把这一非负量乘 $k_h(o)$ 作为归一前权重，不要求 $F$ 的 Fourier 系数逐项非负。

对于未用 $F$ 加权的分量本身，若 $t_i>0$，记 $R_i=r_i/t_i$，则由 (1) 得
$$
 \begin{aligned}
   E[R_i\mathbf1_{\{i\in H\}}]&=K(o,i)/k_h(o),\\
   E[R_iR_j\mathbf1_{\{C_i=C_j\}}]&=K(i,j)\quad(i\ne j),\\
   E[R_iR_jR_l\mathbf1_{\{i,j,l\in H\}}]
       &\le \langle\sigma_o\sigma_i\sigma_j\sigma_l\rangle_L/k_h(o)
                  \quad(i,j,l\ \text{互异}).
 \end{aligned}                                                     \tag{3}
$$
最后一项只保留 (2) 中三标全在 $H$ 的情形。上式第三行仅用原图四点，可再用 Lebowitz。特别在硬接下，$R_i=1$，两点连通率仍为原图二点，不是硬接后的二点。

在三维原格先取自由耗尽，再取远站。用 t13s [远端稿 (2)](../../20261211-tangent-uniqueness/transport/charge.md)及有限组抽样子列，将 (1)、(3) 除以相应远端单位，即得同一份表示
$$
                  \ell(E_\epsilon F(W))=L(h) E[\xi_H F(\widehat W)].
                                                                     \tag{4}
$$
硬接时 $\Pr(i\in H)=1/L(+B)$ 对每一站相同。只需要 $B$ 上的分划、$D$ 和 $H\cap B$ 的联合子列，不需要连续电流对象。若取 $N=|B|$，硬接下两枚互异点的连接率仍为 $K$，三枚互异点同时在 $H$ 内的概率不超过 $(K(i,j)+K(j,l)+K(l,i))/L(+B)$。若 $B$ 的无对角普通二点行和不超过 $A$，于是
$$
       E|H\cap B|=\frac{N}{L(+B)},\qquad
       E|H\cap B|^3\le 3E|H\cap B|^2+
                           \frac{3A N^2}{L(+B)} .                 \tag{5}
$$
消去二次矩即可得 $L(+B)\ge N/(3+\sqrt{3AN})$。原格上的更完整量级见[三次容量](../../20261211-tangent-uniqueness/defect/capacity.md)。

## 软场的一个观测

对每个 $i$，在 $n$ 无源、$m$ 为 $og$ 源的抽样中有
$$
       \Pr(i\in D)
           =v_i\,\partial_{v_i}\log
              \left(\frac{E[\sigma_o e^{\sigma(h)}]}
                               {\prod_j\cosh h_j}\right) .          \tag{6}
$$
先取有限 $h_j>0$。事实上右边的括号为鬼边奇偶权展开后各项的和，抽样概率即其归一化。式 (1) 对 $t_i=v_i$ 让 $D$ 上的站直接读出分量号，其余站只按 $v_i^2$ 的均值读出。$D$ 的大小与位置没有固定，不能径直用一个与场独立的稀疏取样代替。

## 与全图换源的差别

给 $H$ 改用 $E[\xi_H F(\widehat W)\mid T]$ 加权，虽有正律，但此时 (3) 不再是它的矩。特别在将一对内部源从 $n$ 移到 $m$ 后，即便 $m$ 有 $oi$ 两源，路径仍可能先走鬼点，再到 $i$。内部 $H$ 不必包含 $i$。这正是与[子图稿 (1)](../extension/third.md)的区别。此处只给出 (1)–(6)，尚未得出一般有号递增读数在两个格宽之间的比较。
