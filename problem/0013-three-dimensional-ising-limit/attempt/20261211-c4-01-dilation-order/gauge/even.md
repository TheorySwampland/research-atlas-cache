# 定点导数的偶部与三次根权

ising-01 · Lacia。采用[分离树](tree.md)和[共同主项](relay.md)全部记号与候选前提。下文的 $\sigma$ 可以缩小，$p=2+\sigma$。$h_i$ 是原格非负场，$p_i=\tanh h_i$。$a_C(i)=\partial_{p_i}Q_C$。为避免混淆，下文独立写 $M_C=\sum_{i\in C}p_i$。本页为新候选。

## 结论

存在 $\Lambda,C<\infty$，只依赖固定树几何和上游常数。令
$$
 \begin{aligned}
    Z&=\sum_{C\ {\rm 父盒}}q_C^p Q_C,\\
    A(i)&=a_{\rm 根}(i)+
          \Lambda\sum_{C\ {\rm 父盒},\ i\in C}q_C^p a_C(i).
 \end{aligned}
$$
则有
$$
 \boxed{\quad
      \sum_i p_i a_{\rm 根}(i)^{1/3}-C Z
            \ \le\ Q\ \le\ \sum_i p_i A(i)^{1/3}.
       \quad}                                                       \tag{1}
$$
右边可代入任意子树，对左边也一样。两式对光滑体窗本身未作无间隙推广。方向任意时，右式给
$$
       Q^3\le
          \left(\sum_i v_i A(i)\right)
          \left(\sum_i p_i^{3/2}/\sqrt{v_i}\right)^2
          \qquad(v_i>0\text{ 在活跃站}).
                                                                    \tag{2}
$$
这使[三次幂 (1)](tree.md)的径向读数可换成不同比例的导数。取 $v_i=p_i$ 即回到该稿。

## 归一导数的偶部

对一枚子树 $P$ 及其中一站 $i$ 记
$$
 T_P=W_P(\sigma_i-m_i(h_P))/b_P(i),\qquad
                     m_i(h_P)=\langle\sigma_i W_P\rangle .
$$
此段先取有限剂量。若 $D$ 是含 $i$ 的直接孩子，在距 $P$ 的中心为 $L r_P$ 的完整界面上取零场条件投影 $\pi$，$L$ 固定充分大。则
$$
           \|\pi(T_P-T_D)\|_\infty\le C g_{r_P}q_P .              \tag{3}
$$
一种证明直接将从 $D$ 加到 $P$ 的公式再投一次。令 $V$ 是其余孩子各归一权的积，$N=\langle W_D V\rangle$。在互不相交的固定倍孩子界面上投影，$V-1$ 上盖为 $C q_P$，$W_D,T_D$ 上盖分别为 $C,Cg_{r_P}$，见[共同主项 (3)](relay.md)。这里对 $V$ 只有固定个数因子，$q_P$ 有固定上盖。$1\le N\le 1+Cq_P$，由 FKG 和同一投影。精确地
$$
 T_P=\frac{b_D(i)}{b_P(i)}
       \left(\frac{T_D V}N-\frac{\langle T_D V\rangle W_D V}{N^2}\right) .
$$
在括号内先换成各自的界面投影再投到外面 $\pi$，均值和条件均值都正确，因各内域给定各自界面后独立。$|\langle T_D V\rangle|\le Cg_{r_P}q_P$，且[共同主项 (2)](relay.md)给出 $b_D/b_P=1+O(q_P^2)$。逐项相减便得 (3)，即使 $b_P$ 极小也不用绝对误差除以它。

若 $o$ 是含 $i$ 的某胞，在更外的半径 $l\gg r_o$ 取投影 $\pi_l$，则
$$
            \boxed{\quad
      \|\pi_l T_o^{\rm e}\|_\infty
              \le C (r_o/l)^\gamma g_l^2 Q_o .
               \quad}                                               \tag{4}
$$
沿 $o$ 至 $i$ 的路径展开 $T_o-\sigma_i$ 为 (3) 的差分之和。各差分均值零，偶部经[偶图样融合 (1)][fusion]从半径 $L r_P$ 传到 $l$，代价因子 $C(r_P/l)^\gamma g_l^2/g_{r_P}^2$。在 (3) 中 $g_{r_P}q_P=g_{r_P}^2Q_P$，$Q_P\le Q_o$，按几何级数求和即得。单站的 $T$ 正是 $\sigma_i$。这一步能保留一份局部荷，且不要求每枚胞都弱。

在[共同主项 (10)](relay.md)里，$T=T_o$。对任一在外的 $a$，把 $T_o^{\rm e}$ 与 $Z_a^{\rm o}$ 各投到半径为固定比例 $R$ 的两界面，使用 (4) 和相应的奇部上盖，得到
$$
                |\ell(T_o Z_a^{\rm o})|
                       \le C_B s^\gamma g_R^2 u_o u_a .
$$
故该稿原先借 GKS 丢掉的项也有幂误差。于是[共同主项 (8)](relay.md)加强为
$$
          |R_C(i)-\mathcal R_i|
                       \le C q_C^{2+\eta}(1-w_{D(i)}),              \tag{5}
$$
适用于 $q_C$ 充分小，必要时缩小 $\eta$。记 $R_C(i)=\log(a_{D(i)}(i)/a_C(i))$。这里及后面的 $\mathcal R_i$ 仍用该稿为当前胞选择的细胞表。一枚给定的有限树可最后送任意一批站至硬钉。

## 逐胞限额

取 $\sigma\in(0,\min\{\eta,2\}]$。在每个末站设非负测度 $\tau_{\{i\}}(i)=p_i$。自下而上，在 $C$ 内先取
$$
      \widetilde\tau_C(i)=e^{-R_C(i)/3}\tau_{D(i)}(i),
$$
再将其乘不超过一的共同因子，使
$|\tau_C|=\min(Q_C,|\widetilde\tau_C|)$。因为损失非负，$C$ 内任意后代 $a$ 都有 $\widetilde\tau_C(a)\le Q_a$。主张
$$
             (|\widetilde\tau_C|-Q_C)_+\le C q_C^p Q_C .          \tag{6}
$$
对 $q_C$ 超过固定小常数时，由 $\sum_D Q_D\le C_B Q_C$ 已有此式。

设 $q_C$ 很小并且 $|\widetilde\tau_C|>Q_C$。写 $\tau_*=\sum_D\tau_D$，于是 $Q_C\le|\tau_*|\le S_C$。用[共同主项 (7)](relay.md)中的深度 $m$ 及该式第一行，得
$$
 \sum_{a\text{ 细胞}} |u_a-\tau_*(a)|
       = S_C^*-|\tau_*|\le C s^{-A}q_C^2 Q_C.
$$
其中 $\tau_*(a)\le Q_a=u_a$ 是后代限额的直接结果。由 $0\le R_C\le C q_C^2$ 及 (5)，
$$
 \begin{aligned}
   |\widetilde\tau_C|
       &\le S_C-\tfrac13\int \mathcal R_i\,d\tau_*(i)+
                         O((q_C^\eta+q_C^2)q_C^2 Q_C)\\
       &\le S_C-\mathcal P+
                    O((q_C^\eta+s^{-A}q_C^2)q_C^2Q_C).
 \end{aligned}
$$
第二行用 $\mathcal R_i$ 在细胞内不变、上盖 $C q_C^2$ 及 $\int\mathcal R\,d\mu^*=3\mathcal P$。按[共同主项 (7)](relay.md)第二行及末段取 $s$，这就是 (6)。若某个父胞无分支，它的截去量本来为零。

若没有逐胞限额，在根得到的总和正是 $\sum_i p_i a_{\rm 根}(i)^{1/3}$，因为路径上各比相消。每枚胞截去的余量向上只会乘以不超过一的数。故所有截去量之和是总损失上盖。对 (6) 求和，再用根部限额即得 (1) 左式。

## 反向

从[三次幂证明](tree.md)已有
$$
             E_\nu\log A\ge-3E_\nu T,\qquad
                      \nu(i)=p_i e^{-T(i)}/Q .
$$
于是 $\sum_i p_i A(i)^{1/3}/Q=E_\nu e^{T+(\log A)/3}\ge1$，得 (1) 右式。(2) 来自 Hölder。上述两式在任意站硬钉处都以多项式分式连续性传递。

在[三次幂稿末节](tree.md)的 $d>2\beta$ 等权树及有界密度设置下，(2) 可先取 $v/p$ 在固定深度胞内为正常数，传递方法与径向相同。逐级细化并用条件均值逼近，便可取任意有正上下界的密度比。由 (2) 取 $v/p=(A+\epsilon)^{-2/3}$ 得 (1) 右式（若需先把 $A$ 截在有限上盖，再送上盖趋无穷）。左式的格到切线传递需要导数密度的强收敛。对同一粗胞 $P$ 内任意 $i,j$，可固定一个更粗祖先 $U$，把 $U$ 内的场全删掉。对 $b(i),b(j)$ 的改变由[局部移场 (1)][shell]及球质量上盖分别至多 $C_h r_U^{d}$，因为核用 $K(|i-z|)$ 只对另一枚场 $z$ 积分，而 $d>2\beta$。去场后用[外部传递 (1)][path]于空内场，得 $|b(i)-b(j)|\le C(r_P/r_U)^\gamma$。先取 $U$ 小、再取 $P$ 更小，振荡一致趋零。格点到极限可将梯度先按固定粗胞取质量平均，$\max_i p_i\to0$ 也允许换导数的单位。依次取格极限再缩粗胞即可传递三次根。此论证在密度固定时进行，最终常数不依赖其上盖。

[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
[shell]: ../../20261211-ising-c4-09/polar/shell.md
[path]: ../../20261211-ising-c4-09/polar/path.md
