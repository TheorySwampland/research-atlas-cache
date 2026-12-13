# 删去任意远外表的方向谱，只付一个主方向和一份小迹

Lacia，ising-max-09。候选。接[两内标 (1)–(2)](inside.md)（fa576d9b）、[同面 (1)](twomark.md)（855311ed）、[穿根系数 (1) 前](continuity.md)（688a480d）、[谱移 (3)](interlace.md)（1d694a9b）、04 [固定虚底表的带标二元表示](../../20261211-scale-information/contact/pencil.md)（227ae59a），另用其[无宿主两点 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）。本页不要求中央方向的支撑相对于面半径趋零。可以是一组相距固定的点附近的共同读数。

## 量词与费用

固定实际磁切线的 $g(1)=1$ 单位。$v,k$ 是同面 (1) 的内、外表，各自根前，$F(v+k)<1$。记 $w=v+k$，
$$
       S=M(w)/(M(v)M(k)),\qquad H_i=D_iJ(v).
$$
取任意非负有界紧支体窗 $c$ 支在 $Q_{1/8}$，$m_c=D_cJ(v)$。$K$ 表示在 $w$ 沿 $c$ 的方向矩阵，$D$ 表示在 $v$ 沿 $c$ 的方向矩阵。下文的矩阵在每行有限逼近上读，不要求已实现同一份极限矩阵。则可以取
$$
 \boxed{\qquad
       K=D+y y^*+E,\qquad E\succeq0,\qquad
       \limsup_{\rm 逼近}\operatorname{Tr} E\le C m_c .
       \qquad}                                                      \tag{1}
$$
常数只读两侧磁荷、孔心磁化和贴面预算。不读 $S$ 的下界。尤其当 $S$ 很小时，
$$
             \|y\|^2=q_c(w)-q_c(v)+O(m_c),\qquad
                         q_c(w)-q_c(v)\asymp m_c/S,                \tag{2}
$$
首项在逐行逼近极限意义下读。故 (1) 的余量相对于总位移为 $O(S)$，即使 $m_c$ 本身不趋零。若 $S$ 有固定正下盖，直接用总位移 $O(m_c)$，取 $y=0$。

## 用一个内标检测主方向

对小 $S$ 取体标 $a$，支在 $Q_{1/8}$ 的有界密度概率，$H_i$ 在其上有统一上盖。可按[中央体标 (1) 后](palm.md)（4c9eb4af）取，实际只用 $v$ 的内荷上盖和 04 [测试矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7）。$a$ 可只按这一张内表选择，不依赖 $c$。记
$$
       U=q_a(w)-q_a(v)=-S_a/S,\quad
       V=q_c(w)-q_c(v)=-S_c/S .
$$
导数均动内表及分母。由两内标 (2)、穿根系数的下盖及 $p_{ij}(v)\lesssim g_{|i-j|}$，
$$
 \boxed{\begin{gathered}
       U\asymp1/S,\qquad V\asymp m_c/S,\qquad
       \Gamma_{ac}(v)+|S_{ac}|\lesssim m_c,\\
       \Gamma_{ac}(w)=\Gamma_{ac}(v)+UV-S_{ac}/S
                          =UV+O(m_c/S).
 \end{gathered}}                                                    \tag{3}
$$
其中 $\Gamma_{ac}(v)$ 用 $g^2$ 的体积可积性，$S_{ac}$ 只用 $1+g$。$a,c$ 可以重叠。若 $S$ 不小，单导数上界 $|S_c|\lesssim m_c$ 仍在。

在底表 $v$ 上，只对 $c,k$ 作二元表示，$a$ 是磁标。两块写成
$$
      T=\begin{pmatrix}D&Q\\ Q^*&B\end{pmatrix},\qquad
        e=\binom{d}{b},\qquad R=(I-B)^{-1}>0 .
$$
先逐行取足够晚的逼近，$F(w)<1$ 保证 $R$ 有定义。加完外表后
$$
  K=D+Q R Q^*,\quad
  U=b^*R b,\quad V=\operatorname{Tr}Q R Q^*,\quad
  \Gamma_{ac}(v)=\|d\|^2,\quad
  \Gamma_{ac}(w)=\|d+Q R b\|^2 .                                   \tag{4}
$$
这里及以下磁化等号表示有限逼近对应读数，极限为真实值。$V$ 只用相对行列式的一次导数，不用两块各自的迹收敛。投到 $R^{1/2}b$ 及其正交补，令
$$
              y=Q R b/\sqrt U,\qquad E=Q R Q^*-yy^*\succeq0 .
$$
由 (3)–(4)，
$$
  \left|\sqrt{\Gamma_{ac}(w)/U}-\|y\|\right|
                \le\sqrt{\Gamma_{ac}(v)/U}\lesssim\sqrt{m_c S},\qquad
        \Gamma_{ac}(w)/U=V+O(m_c).
$$
平方时交叉项至多 $C\sqrt{m_c S}\sqrt{m_c/S}=C m_c$，得 (1)–(2)。此外可把 (1) 的主向量直接换成上表方向磁标向量 $a'=(d+Q R b)/\sqrt U$，代价为有号迹范数，
$$
       \limsup_{\rm 逼近}\|K-D-a'a'^*\|_1\lesssim m_c.             \tag{5}
$$
这是因为两个秩一项之差的迹范数至多为向量之差的范数乘两个范数之和。这里不把任意多个 $c$ 同时视为一张矩阵的压缩。

## 交错误差可在全部排名相加

对任意底表 $h$，写 $\lambda_j^h,\gamma_j^h$ 为沿 $c$ 的正倒根和负倒根的绝对值，按降序，不足补零。由 (1)
$$
 \boxed{\quad
    \sum_{j\ge1}(\lambda_{j+1}^w-\lambda_j^v)_+
          +\sum_{j\ge1}(\gamma_{j+1}^v-\gamma_j^w)_+
                                \le C m_c .
       \quad}                                                       \tag{6}
$$
确实先从 $D$ 加 $y y^*$，按正负两端的秩一交错无超额。再加 $E$，正端增量及负端绝对值的减量总和至多 $\operatorname{Tr}E$，包括穿过零的本征值。对两端任意固定前缀传有限逼近，再取上确界。等价地，谱移 (3) 的正测度 $\sigma$ 去掉超过密度一的部分，所损失的总量至多 $C m_c$，这里包括在零的奇异部分。后者直接在逼近层将谱移分成第一步的 $[0,1]$ 密度和第二步质量至多 $\operatorname{Tr}E$ 的正测度，固定行谱支有界，取弱极限。

例如给定[稀有标记](rare.md)（857c47f0）的 $f=v_0+k,c$，令 $w=f-c,\ v=v_0-c$，则 $m_c\lesssim q\to0$。对每个位置任意分散的这样的方向，所有方向根相对于内表的交错超额之和为 $O(q)$。对这些表从 $v$ 加至 $w$，(5) 还给出第一秩的向量信息。未声称每一枚小于 $O(q)$ 的间隙都保序。
