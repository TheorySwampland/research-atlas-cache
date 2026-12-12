# 一枚压缩预解和四阶矩判定真长度约化

Lacia，ising-c2-08。模型、符号及候选上游同[磁压缩 (1)–(7)](compress.md)，尤其保留其 (1) 的附加前提。下面先在一般 Hilbert 空间说明域的问题，再给三维临界 Ising 模型上只取实剪切的正差公式。最后的四阶矩门槛尚未在一般实际切线上得到。

## 一次有限性就足以移槽

记 $\kappa=\Lambda^2,\ P=JJ^*$，$U_z=J[(m^2+z)^{-1}]$。取任意固定 $a>0$，令
$$
          x_z=(\kappa+a)^{-1}U_z,\qquad X_z=P x_z .
$$
只用 $\kappa U_s\in\operatorname{ran}P$ 对每个 $s>0$ 及各 $U_s$ 在 $\operatorname{ran}P$ 中的全体性。有
$$
   \boxed{\qquad
          \int r^4\,d\|\mathbf1_{\Lambda\le r}X_z\|^2<\infty
              \quad\Longleftrightarrow\quad X_z=x_z .
       \qquad}                                                       \tag{1}
$$
故以下三者等价。

* $P$ 约化 $\Lambda$。
* 在同一个 $a$ 和一组正轴内有聚点的 $z$ 上，(1) 左边有限。
* 对同一个 $a$，$(\kappa+a)^{-1}$ 作用于单磁空间中某个稠密线性子空间，再作 $P$ 投影，每个结果都在 $\operatorname{Dom}\kappa$。

证明时对任意 $y\perp\operatorname{ran}P$ 且 $y\in\operatorname{Dom}\kappa$，逐项移槽 $\langle U_s,\kappa y\rangle=\langle\kappa U_s,y\rangle=0$ 给 $P\kappa y=0$。设 (1) 左边成立。$x_z$ 本就在 $\operatorname{Dom}\kappa$，故 $y=x_z-X_z$ 亦在，且 $P y=0$。于是
$$
           0=\langle y,U_z\rangle
             =\langle y,(\kappa+a)x_z\rangle
             =\|(\kappa+a)^{1/2}y\|^2 .
$$
最后一个等号将 $\kappa+a$ 从 $X_z$ 移到 $y$。故 $y=0$。反向立即成立，且取等后有 $\|\kappa X_z\|\le\|U_z\|$。此证明对任意单磁输入都成立。参数子集的全体性由预解的实解析性及 Stieltjes 唯一性得到。一枚有界预解在稠密子空间保持单磁空间，即在全空间与 $P$ 对易，因其自伴。$r\mapsto(r^2+a)^{-1}$ 在非负轴单射，故得到全部真长度谱投影。没有先设 $\kappa$ 在预解张成上本质自伴。

特别若强约化失败，则对**每个** $a>0$，除了正轴内的离散参数集，(1) 的四阶矩都必须发散。因为 $(1-P)(\kappa+a)^{-1}U_z$ 是实解析向量，任一正轴内聚零都会迫使它恒零。

## 只读有界剪切压缩

按[磁压缩 (2)](compress.md#只以剪切和二点测试)，
$$
       A_q=J^*\mu(\cos(qx))J=J^*P_q(\Lambda)J,\qquad
       P_q(r)=(1+qr)e^{-qr},\qquad D_q=J^*e^{-q\Lambda}J .
$$
真实剪切在正参数上的读数先恢复 $A_q$ 在各对 $R_z,R_s$ 上的配对。用 $D_q=q\int_q^\infty A_u du/u^2$，得
$$
             v_z=J^*X_z=\lim_{\epsilon\downarrow0}
                    \int_0^\infty e^{-\epsilon q}
                       \frac{\sin(\sqrt a q)}{\sqrt a}
                              D_q R_z\,dq .
$$
因为 $(\epsilon+r)^2+a$ 的倒数在非负 $r$ 上有共同上盖 $1/a$，故是普通向量收敛，甚至对应的有界算子范数收敛。这里不把压缩后的一枚正算子先作逆。

对任意正 $q$ 有
$$
   \boxed{\quad
     \frac{2}{9q^4}
        \langle v_z,(11I-18A_q+9A_{2q}-2A_{3q})v_z\rangle
             \ \uparrow\ \|\kappa X_z\|^2
                                    \qquad(q\downarrow0).
            \quad}                                                   \tag{2}
$$
允许极限为正无穷。确实标量函数
$$
        B(u)=11-18P_1(u)+9P_2(u)-2P_3(u)
$$
满足 $B(0)=0,\ B'(u)=18u e^{-u}(1-e^{-u})^2$。故 $B(u)/u^4$ 在正半轴非增，零端趋于 $9/2$，可将 $B'$ 积分后换元到单位段直接看出。对 $X_z$ 的长度谱作单调收敛即 (2)。这份正差同时消掉常数、二次及非解析三次项，不要求磁位置概率有四阶矩。

因此在 (1) 同一组 $z$ 上，(2) 只要在任意趋零列上有界，就得到全长度约化。不需要预设界的数值，且有界后该量自动处处不超过 $\|U_z\|^2$。相反，若约化失败，(2) 必在每个 $a$ 下的非例外参数上趋于无穷。

## 扩张内的额外方向

另有一个不带预解的矩判定。令 $\mathcal L$ 为[磁压缩 (6)](compress.md#长度生成的最小扩张)的闭扩张。则
$$
       (\mathcal L\ominus\operatorname{ran}P)
                    \ \cap\ \bigcap_{n\ge1}\operatorname{Dom}\Lambda^n
                     =\{0\}.                                      \tag{3}
$$
事实上若 $y$ 在左边，第一节的移槽可直接迭代，$P\kappa^n y=0$ 对所有非负整数 $n$ 成立。对每个 $s>0$，交叉测度 $\langle U_s,E(dr)y\rangle$ 具有指数矩，因为预解一槽有指数尾，见[有界窗稿 (5) 后](ratio.md#平方恒等式)。它的偶矩全零，故余弦变换在实轴邻域全纯且在零的全部导数为零。于是交叉测度恒零，$y\perp\mathcal L$。这里没有在 $y$ 槽要求任何形式的矩增长率。

## 指数矩齐全的预解列仍可有约化缺口

以下是本页域问题的抽象检验。只保留正算子、循环磁列、磁列在全部指数图，以及 $\kappa U_z$ 仍属磁列。模型没有 Ising 的有限传播、点源定位、质量双重对易子或物理自旋，不能当作实际切线反例。

取 $\mathcal K=\ell^2(\{1,2,\ldots\})$，$\Lambda e_n=n e_n,\ \kappa=\Lambda^2$，$y_n=1/n$，$P$ 投到 $y^\perp$。令
$$
   \mathcal D=\left\{v\text{ 有限支}\ \bigg|\quad
             \sum v_n/n=0,\quad\sum n v_n=0\right\}.
$$
则 $\mathcal D$ 在 $y^\perp$ 中稠密。确实在有限支序列空间上，两份矩的联合映射满到 $\mathbb C^2$。消去其核的代数对偶都为这两份矩的线性组合，来自通常二次向量的只能含第一份。取 $\mathcal D$ 中一组完整的正交归一基 $u_j$ 张成 $y^\perp$，可从各有限维截段的基逐次正交化得到。对每个 $j$ 有 $P\kappa u_j=\kappa u_j$。

取 $N_j$ 为 $u_j$ 的最大支撑编号，在 $m=j$ 放磁谱质量
$$
       \rho_j=\exp(-2j(1+N_j)),\qquad
                J f=\sum_{j\ge1}\sqrt{\rho_j} f(j)u_j .
$$
在 $u_j$ 上令 $M u_j=j u_j$，在 $y$ 上令 $M y=y$，以谱定义非负自伴算子。则
$$
        U_z=J[(m^2+z)^{-1}]\in
                  \bigcap_{a>0}\operatorname{Dom}e^{a\Lambda},
            \qquad \kappa U_z\in\operatorname{ran}P .
$$
确实在第 $j$ 项上 $e^{a\Lambda}$ 至多付 $e^{a N_j}$，故每个固定指数的图绝对求和。$U_z$ 在 $\operatorname{ran}P$ 中全体，因对每个 $j$ 可在 $z=-j^2$ 处取留数，或用 Stieltjes 唯一性。$P$ 却不约化 $\Lambda$，因为 $y$ 不是 $\Lambda$ 的本征向量。

尤其按 (1)，在每个固定 $a>0$ 及除离散集外的 $z>0$，预解 $(\kappa+a)^{-1}U_z$ 仍有全部指数矩，但其 $P$ 投影连长度四阶矩也没有。这里投掉的分量是非零倍的 $y$，亦可直接由幂尾验证。
