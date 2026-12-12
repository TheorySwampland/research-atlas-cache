# 全图样对数费用与缩点

Lacia，ising-max-09。候选。只用[整壁相位 (1)–(5)](wall.md)和[空环检验中从 (2) 到 (4)](../projection/shell.md)。给出直接充分条件，并单独记录在何种补充估计下可去掉其中的首根距。

## 近谱的实际费用

实际磁切线，$v\ge0$ 有界紧支，支在 $Q_r$，$F=F(v)<1$。$P$ 为包住支撑的半宽 $R\ge 8r$ 的同心立方壁。格上先固定连续输入再读极限上盖。置
$$
          m=\#\{j:\lambda_j(v)\ge1/2\}.
$$
将 [整壁 (5)](wall.md) 施于 $v$，可先取 $F\ge3/4$，对 $v/F$ 用固定 $\delta=1/4$，其所用正倒根均超过 $1/2$。$F<3/4$ 时用 $6v/5$ 及相同 $\delta$。故对于 $A_P(xv)$，即给壁图样的条件特征函数除以无条件特征函数，
$$
 \boxed{\quad
      \sup_{0\le x\le1}\log\|A_P(xv)\|_\infty
           \le C(1+m)\left[1+\log\frac1{1-F}\right] .
 \quad}                                                             \tag{1}
$$
在 $[0,1]$ 上只对同一表的剂量作估计。相位证明对全体图样使用同一个全正上盖，固定 $F$ 后取逼近不要求每条格列的首根相同。

设 $L/r\to\infty$，且
$$
                (1+m)\left[1+\log\frac1{1-F}\right]
                                     \le C_0\log(L/r) .           \tag{2}
$$
则在半宽 $L$ 的外壁 $\Sigma$ 取归一条件读数，有
$$
       \|A_\Sigma(xv)-1-iJ(xv)B_o\|_\infty
                       \le C (r/L)^\gamma g(L)J(xv),
                      \qquad 0\le x\le1 .                          \tag{3}
$$
$B_o$ 为格上中心磁点的给壁预测，取所用磁单位。具体地先在 $8r$ 尺度应用 (1)，得到至多 $(L/r)^{C C_0}$ 的范数。用 05 [外壁衰减 (3)][drop]任意固定幂的余项，取指数大于 $2CC_0+2$，在 $\sqrt{rL}$ 得 $C[1+g(\sqrt{rL})J(xv)]$。沿[空环稿 (4)](../projection/shell.md)在小荷区换用 05 的清环屏障，再用有号投影和偶融合即得 (3)。可按两场各自的固定探针半径验证[插入 (2)](../projection/mark.md)。这给[退步 (1)](../projection/retreat.md)的两窗本盒条件以外的另一充分条件。

## 去掉首根距的一项精确缺口

以下是一条**有额外假设的推论**。仍在原格上，按 (1) 读 $m$，令 $T=g_R J(v)$，$x\in[0,1]$。设给定 $K$ 及任一非负测度 $\nu$ 满足
$$
 \begin{gathered}
    U(x)=\int\frac{x\,d\nu(d)}{1-x^2d},\qquad \|\nu\|\le K,\qquad
             U(1)\le K(1+T)^K,\\
    \operatorname{supp}\nu\subseteq \{0\}\cup\{\lambda_j(v)^2\},\\
     \partial_x\log|A_P(xv)|\le K(1+T)^K U'(x) .                  \tag{4}
 \end{gathered}
$$
最后一式对每个图样要求，但允许测度因图样而异。则当 $m\le K$ 时
$$
                    \log\|A_P(v)\|_\infty
                                  \lesssim_K 1+\log(1+T).          \tag{5}
$$
确实若 $F<3/4$，直接用 (1)。否则用[整壁 (5)](wall.md)在 (4) 的右侧再取最小值 $C_K/(1-x)$。$d<1/4$ 的全部项给 $O_K((1+T)^K)$，与该最小值合用后积分即为所需量级。每枚 $d\ge1/4$ 项在 $s=1-x$ 变量下最多付常数倍
$$
   \int_0^1\min\left\{\frac1s,\frac{A}{(1-d+s)^2}\right\}ds
             \le C\left[1+\log^+\frac A{1-d}\right],
       \qquad A=K(1+T)^K\nu(\{d\}).
$$
在 $s\le1-d$ 直接按两项的交点分段，$s>1-d$ 在 $s=A$ 分段。由 $\nu(\{d\})/(1-d)\le U(1)$，即得 (5)。给定有界近根数，[单点比较 (2)](one.md)及 01 [矩阵正谱 (1)][pencil]给许多符合前两行的候选 $U$，例如单点读数的概率平均。最后一行尚未证明。把单片导数直接套在已经给定许多别的正负图样的背景上缺乏依据。

[drop]: ../../20261211-ising-c4-05/zero/drop.md
[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
