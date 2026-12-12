# 任意实场下的加权二访

参考[零场二访 (4)](../../harnack/local.md#两个有限图输入)、[清洁中转盒 (1)](../../../20261211-ising-c4-05/relay.md)和 [09 端实场三阶 (1)、(6)](../../../20261211-ising-c4-09/third.md)。以下仅引用最后一稿的三阶估计作为输入。图可为任意有限铁磁 Ising 图，所有站均可有实场。中转站无需无场缓冲。只处理自旋和非负线性组合两端。

## 结论

记 $G$ 为同一组键在零场下的二点矩阵，$\Gamma$ 为当前实场的截断二点，亦用作协方差双线性型。取 $X,Y$ 为任意非负系数的自旋线性组合，$w_i\ge0$。记
$$
  a_i=\Gamma(X,\sigma_i),\qquad b_i=\Gamma(Y,\sigma_i),\qquad
  C=\sum_i w_i a_i b_i,\qquad
  M=\sum_{i,j} w_i w_j a_i G_{ij} b_j .
$$
则有
$$
  \boxed{\qquad
      C^2\le 192\,\Gamma(X,Y)\,M .
  \qquad}                                                          \tag{1}
$$
特别，对任意中转站集 $V$，若其上 $b_i\in[b_*,K b_*]$，$b_*>0$，则
$$
  \Gamma(X,Y)\ge \frac{b_*}{192K}
             \frac{\sum_{i\in V}a_i}
                        {\max_{i\in V}\sum_{j\in V}G_{ij}} .          \tag{2}
$$
取 $w_i=\mathbf1_V(i)$，对 $M$ 的右腿和 $C$ 的右腿分别用上下盖即得。因而跨一串中转盒传递时，远端这条 $a$ 腿的损失可按步数取指数。右端的 $G$ 也可用逐项更大的非负对称矩阵。允许有限个钉点，先以有限场逼近再取极限即可。

## 一次弱观测

全程在固定图上操作，保留 $G$ 不变。置 $W=\sum w_i>0$。给定当前实场 Ising 律，独立选 $l$，概率为 $w_l/W$。再由隐藏自旋读出一位符号 $\varepsilon$，
$$
  \Pr(\varepsilon=e\mid\sigma,l)
         =\tfrac12(1+e\theta\sigma_l),\qquad
    \theta=\sqrt{W\,d},\qquad 0<\theta<1/2 .
$$
更新后验即在 $l$ 上增加实场 $\operatorname{arctanh}(\varepsilon\theta)$，故可反复作此观测，FKG 和三阶界在每一步都适用。下标 $+$ 表一步之后。给定 $l$，设 $m_l=E\sigma_l$，$z=\varepsilon\theta/(1+\varepsilon\theta m_l)$，则
$$
  E(z\mid l)=0,\qquad E(z^2\mid l)=\theta^2/(1-\theta^2m_l^2).
$$
任意两读数 $U,V$ 的协方差满足精确更新
$$
  \Gamma_+(U,V)=\Gamma(U,V)
     +z\kappa(U,V,\sigma_l)
     -z^2\Gamma(U,\sigma_l)\Gamma(V,\sigma_l),                       \tag{3}
$$
其中 $\kappa$ 为当前三阶联合累积量。这由后验密度 $1+z(\sigma_l-m_l)$ 得到。

以下 $D$ 表一步条件期望增量除以 $d$ 的极限。由 (3)
$$
 \begin{aligned}
    D\Gamma(X,Y)&=-C,\\
    D(a_i b_j)&=
     -\sum_l w_l\left[
        a_l\Gamma_{il} b_j+a_i b_l\Gamma_{jl}
              -\kappa(X,\sigma_i,\sigma_l)\kappa(Y,\sigma_j,\sigma_l)
                 \right].
 \end{aligned}                                                      \tag{4}
$$
固定图、读数和权时，去极限前的差商误差一致为 $O(\sqrt d)$，常数独立于当前实场。确实所有自旋有界，(3) 乘积的三次以上项由 $|z|\le2\theta$ 控制。

## 控制两项导数

令 $P=\operatorname{diag}(w)$，$K_0=\|\sqrt P G\sqrt P\|_{2\to2}$。由 [09 端三阶界 (6)](../../../20261211-ising-c4-09/third.md) 和实场比较，
$$
  |\kappa(X,\sigma_i,\sigma_l)|\le 2\sqrt{a_i a_l G_{il}},
       \qquad 0\le \Gamma_{il}\le G_{il}.
$$
于是 (4) 给
$$
       DC\ge-6 M,\qquad DM\le4K_0 M .                               \tag{5}
$$
第一式的两项漂移各损至多 $M$。交叉项的绝对值至多
$$
  4\sum_{i,l}w_i w_l G_{il}\sqrt{a_i b_i a_l b_l}\le4 M
$$
用 $a_i b_l,a_l b_i$ 的算术平均即可。第二式中漂移非正。对每个 $l$ 令 $A_l=(GPa)_l,B_l=(GPb)_l$，对两枚三阶向量作矩阵范数估计，得
$$
 \begin{aligned}
   DM
     &\le K_0\sum_l w_l
      \left(\sum_i w_i\kappa(X,\sigma_i,\sigma_l)^2\right)^{1/2}
      \left(\sum_j w_j\kappa(Y,\sigma_j,\sigma_l)^2\right)^{1/2}\\
     &\le 4 K_0\sum_l w_l\sqrt{a_l B_l\,b_l A_l}
      \le 4K_0 M .
 \end{aligned}
$$
最后用 $\sum_l w_l a_l B_l=\sum_l w_l b_l A_l=M$。

## 只在观测前删权

若初值 $C=0$ 则 (1) 成立。否则 $M>0$。记 $u_i=\sqrt{a_i b_i}$。在初始表中只留
$$
        w_i>0,\qquad u_i>0,\qquad
        (GPu)_i\le (2M/C)u_i
$$
的站，其余观测权改为零。新权及其对应量加帽。由 $u^\top PGPu\le M$ 得 $\widehat C\ge C/2$，且 $\widehat M\le M$。保留站上的正向量 $\sqrt{w_i}u_i$ 给出 Schur 检验
$$
                 \widehat K_0\le 2M/C .
$$
此后始终用这组固定新权，$C,M$ 无帽只指原初值。

取 $t=C/(48 M)$，以 $d=t/n$ 做 $n$ 步。由 (4)–(5) 及一步余项一致性，对 $0\le j\le n$ 有
$$
  E\widehat M_j\le M e^{8Mt/C}+o(1),\qquad
  E\widehat C_j\ge C/2-6 t M e^{8Mt/C}-o(1)\ge C/4-o(1)
$$
当 $n\to\infty$。第一步迭代 $1+4\widehat K_0 d$ 的上盖，第二步累加即可，累积误差为 $O(n d^{3/2})$ 乘固定常数。最后 $\Gamma_n(X,Y)\ge0$，由 (4) 的第一行得到
$$
    \Gamma(X,Y)\ge d\sum_{j=0}^{n-1}E\widehat C_j-o(1)
                 \ge C^2/(192 M)-o(1).
$$
送 $n\to\infty$ 得 (1)。取无限自由耗尽时可先固定有限支撑，再沿实场局部矩收敛的任意列传递。
