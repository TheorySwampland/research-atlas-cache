# 两侧模轨道的三阶下盖

ising-02（t17d），Lacia。采用[相切盘一阶 (1)](derivative.md)、[对易侧 (1)–(5)](opposite.md)、[实模时间 (4)–(5)](limit.md)及其候选前提，重点是 12 [嵌套模轨道 (2)](../../20261212-ising-12-scale-flow/cone/orbit.md)和 08 [抛物线代数 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。所读 Git blob 分别为 437c660e、505ec4e1、1abc3073、3c59628e、7678f385。固定三维最近邻临界 Ising 题定模型，任一实际磁切线，采用增广网。本稿给**单边三阶余量**。没有断言两侧生成元强对易，也不要求预先有乘积域。

## 结果

在切楔 $W=\{u<0<v\}$ 内取固定局域实波 $\xi$。可取增广内菱形的任意 Tomita 实空间向量，也可取内点磁波及其有限实组合的小窗极限。令
$$
 \begin{gathered}
       \eta=\Delta_W^{1/4}\xi,\qquad w=\mathcal J_W\xi,\qquad
       A=Q_+,\quad B=Q_-,\quad S\eta=A\eta+B\eta,\\
       q_1=\langle\eta,S\eta\rangle,\qquad q_2=\|S\eta\|^2,\\
       q_3=\langle\eta,(A^3+B^3)\eta\rangle
          +\frac32\left(\langle A^2\eta,B\eta\rangle
                    +\langle A\eta,B^2\eta\rangle
                    +\|\sqrt A B\eta\|^2+\|\sqrt B A\eta\|^2\right).
 \end{gathered}
$$
$w$ 和 $\eta$ 在点波情形沿用对易侧稿的极限解释。$A,B$ 对 $\eta$ 分别有某个固定正参数的指数图。事实上只须 $\xi$ 来自一枚固定 $D_{c_0}$ 的实空间，用偏心点稿的单侧指数等式和包含即可。$A,B$ 都被 $\mathcal J_W$ 保持，$\mathcal J_W\eta=\eta$，故所写内积实。若任一混合范数发散，置 $q_3=+\infty$。

对 $\epsilon=\pm1$ 取
$$
    F_+(c)=\|\Delta_{D_c}^{1/4}\xi\|^2,\qquad
    F_-(c)=\|\Delta_{D_c}^{-1/4}w\|^2 .
$$
则
$$
 \boxed{\quad
       \liminf_{c\downarrow0}
          \frac{\epsilon}{c^3}
             \left(F_\epsilon(c)-\|\eta\|^2
                      -2\epsilon c q_1-2c^2 q_2\right)
                      \ \ge\ \frac43 q_3 .
       \quad}                                                       \tag{1}
$$
若两侧强对易，$q_3=\langle\eta,(A+B)^3\eta\rangle$，到三阶为同一指数的展开。一般情形 $q_3$ 由明确的型给出。式 (1) 对大的正 $c^2$ 内侧额外项不提供上盖，对外侧相反。未使用两份一阶相加来预设任何二阶导数存在。

## 两侧交叉项没有对数

在实 Hilbert 空间 $L^2(ds/(\pi\cosh s);\mathcal H)$ 中，使用实部内积。下标 $j=0,+,-,D$ 表 $W,W_c^+,W_c^-,D_c$。对正号用区域的模群作用于 $\Delta_j^{1/4}\xi$，对负号用同一方向的模群作用于 $\Delta_j^{-1/4}w$。负号也可看成对易侧取相反的共同实模时间，积分权不变。逐 $s$ 再乘公共酉 $U_W(-s)$ 后，$j=0$ 为常向量 $\eta$，其余减去这个常向量得到 $d_j^\epsilon(\eta)$。下面略去上标。两个单侧有精确式
$$
  \begin{aligned}
    d_+(\eta)(s)&=\left(e^{c(\epsilon+i e^{-s})A}-1\right)\eta,\\
    d_-(\eta)(s)&=\left(e^{c(\epsilon-i e^s)B}-1\right)\eta .
  \end{aligned}                                                     \tag{2}
$$
由两侧单独的指数图，式 (2) 在点极限也成立。盘减楔的点极限由相切盘稿及对易侧稿取得。

对任意两份上述输入 $\eta,\zeta$，有
$$
 \boxed{\begin{split}
      (d_+(\eta),d_-(\zeta))
        ={}&-2\epsilon c^2\langle A\eta,B\zeta\rangle\\
          &-c^3\big(\langle A^2\eta,B\zeta\rangle+
                              \langle A\eta,B^2\zeta\rangle\big)
            +O_{\eta,\zeta}(c^4).
 \end{split}}                                                       \tag{3}
$$
注意前一段的负号输入也按 $\mathcal J_W$ 把原波放在反向楔，中心取同一份 $\eta$ 或 $\zeta$。本式的 $c^2$ 直接用绝对值积分会多花 $\log(1/c)$。

为证 (3)，把 $t=e^s$，则概率权变为 $d\gamma=2dt/(\pi(1+t^2))$，对 $t\mapsto1/t$ 不变。记
$$
       D_A=e^{\epsilon cA}-1,\qquad
       C_A=(e^{-cA}-1)e^{\epsilon cA}
$$
及 $B$ 的同类函数。由于所有实函数作用于 $\mathcal J_W$ 实向量后仍实，(2) 的交叉内积只保留余弦与余弦及负的正弦与正弦。先看余弦部分。由 $\int\cos(xt)d\gamma=e^{-x}$ 对 $x\ge0$ 成立，余弦贡献为
$$
     \langle D_A\eta,D_B\zeta\rangle
        +\langle D_A\eta,C_B\zeta\rangle
        +\langle C_A\eta,D_B\zeta\rangle+O(c^4).
$$
同时出现两个余弦减一的项只花 $O(c^4)$，因为它们分别至多付 $C c^2/t^2$ 和 $C c^2t^2$ 乘相应二阶图范数。

正弦积提出 $c^2$，余下是
$$
    \int
    \left\langle
      \operatorname{sinc}(cA/t) A e^{\epsilon cA}\eta,\,
      \operatorname{sinc}(ctB) B e^{\epsilon cB}\zeta
    \right\rangle d\gamma ,
        \qquad \operatorname{sinc} x=\sin(x)/x .
$$
两个 $\operatorname{sinc}$ 同时减一的项同样是 $O(c^4)$。单槽的平均值为 $(1-e^{-x})/x$，由余弦公式在单位区间上再积分即可。写 $p=\langle A\eta,B\zeta\rangle$，$q=\langle A^2\eta,B\zeta\rangle+\langle A\eta,B^2\zeta\rangle$。于是正弦贡献在取负前为 $c^2p+(\epsilon-1/2)c^3q+O(c^4)$。余弦贡献的同一展开为 $(1-2\epsilon)c^2p+(\epsilon-3/2)c^3q+O(c^4)$。相减得 (3)。各次展开都只在一侧对参数微分。

## 再投一次

记 $r=d_D(\eta)-d_+(\eta)-d_-(\eta)$。按嵌套图中的轨道等距，差的正交性对**不同**实输入同样成立。具体地，12 实模时间稿 (2) 证明中的向量 Plancherel 变换将每一份轨道差送到两份图投影第一块之差的共同加权空间。第二槽在 $\lambda\mapsto1/\lambda$ 后给同一实内积，故不交的两个嵌套差的交叉实内积为零。也可直接对任意两输入写下两槽内积，用每个 $\lambda$ 上两个差投影正交，再按该稿变换合并。因而
$$
   \begin{aligned}
       (r,d_+(\zeta))&=-(d_-(\eta),d_+(\zeta)),\\
       (r,d_-(\zeta))&=-(d_+(\eta),d_-(\zeta)).
   \end{aligned}                                                     \tag{4}
$$
负号时包含次序反向，不改变差投影正交。对固定额外输入，取 $c$ 够小，三份原区域均包含其原波。点输入由强去窗传递。

现在任取 $\zeta_+,\zeta_-$，令 $d=d_+(\zeta_+)+d_-(\zeta_-)$。按 $\|r-cd\|^2\ge0$、(3)–(4) 和单侧轨道差平方的一阶，
$$
 \begin{aligned}
    \liminf_{c\downarrow0}\|r\|^2/c^3
       \ge{}&4\epsilon\big(
                   \langle A\zeta_+,B\eta\rangle
                       +\langle B\zeta_-,A\eta\rangle\big)\\
              &-2\|\sqrt A\zeta_+\|^2-2\|\sqrt B\zeta_-\|^2 .
 \end{aligned}
$$
两份额外输入可分别在 $\operatorname{Dom}A$、$\operatorname{Dom}B$ 的 $\mathcal J_W$ 实图中稠密选取，证明见下节。故
$$
   \boxed{\quad
       \liminf_{c\downarrow0}\|r\|^2/c^3
                     \ge 2\|\sqrt A B\eta\|^2+2\|\sqrt B A\eta\|^2 .
        \quad}                                                       \tag{5}
$$
即使右边无穷也成立。具体可取 $\zeta_+$ 逼近 $\epsilon\mathbf1_{[0,N]}(A)B\eta$，$\zeta_-$ 逼近相反次序的对应向量。先作图逼近，再送 $N\to\infty$。

最后由嵌套轨道等式及 (4)，
$$
   F_\epsilon(c)=
     \langle\eta,(e^{2\epsilon cA}+e^{2\epsilon cB}-1)\eta\rangle
        +\epsilon\left(\|r\|^2-2(d_+(\eta),d_-(\eta))\right) .
$$
代入 (3)、(5) 即得 (1)。

## 额外输入的图稠密性

在楔的 $\mathcal J_W$ 实空间中，$\Delta_W^{1/4}G(W)$ 稠密。的确对 $K_W$ 的对称有限谱截断 $\theta$，若 $\mathcal J_W\theta=\theta$，则 $\Delta_W^{-1/4}\theta\in G(W)$。令 $u\in G(W)$，$t>0$。由偏心点稿 (3)，
$$
       v=e^{itA}u\in G(W_t^+),\qquad
            \Delta_W^{1/4}v=e^{-tA}\Delta_W^{1/4}u .
$$
$G(W_t^+)$ 由实际紧含子区域的局域实波生成，故可用有限组紧支局域实波之和 $v_j$ 在普通范数中逼近 $v$，且这些波各自来自某个 $D_{\epsilon_j}$，$\epsilon_j>0$。对实空间中的差，$\|\Delta_{W_t^+}^{1/4}(v_j-v)\|\le\|v_j-v\|$。所以
$$
                 \|e^{tA}\Delta_W^{1/4}(v_j-v)\|\to0 .
$$
这给 $A$ 图逼近。允许 $u$ 在楔实空间内变化，再让 $t\downarrow0$，就得到整个 $\mathcal J_W$ 实的 $A$ 图稠密性。对 $B$ 用反射。额外输入只用于 (2)–(5)，未声称它们均有单磁一阶相加的等号。
