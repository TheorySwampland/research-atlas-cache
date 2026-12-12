# 第三标来自强源时的费用

ising-c4-10 内部 tilt。采用[弱源分区 (1)](cutoff.md)、[空球稿 (1)](cavity.md)、[平面三次容量 (1)](../../20261211-scale-rigidity/capacity/continuum.md)和各自上游候选输入。仍取 $f=a+b$，$a,b$ 分别为上一稿的弱、强部分。由[限制端点 (1)](marginal.md)，伸缩正测度在头两个槽之一只用 $b$ 时的总费用至多 $Cq(b)$。以下处理第三个槽，它是面上的普通磁标。

## 结论

记 $P$ 为[三标权 (1)](triple.md)。有
$$
        \boxed{\quad
            \iiint a(x)a(y)b(u) P_{xyu}(f)\,dx\,dy\,du
                \le \iint |x-y|^2 a(x)a(y) J_b(x,y)\,dx\,dy
                \le C q(b).
               \quad}                                               \tag{1}
$$
第一步直接由 $P(f)\le P(b)$。下面给出第二步。

## 两腿外的磁荷

令 $r=|x-y|$，取充分大的固定 $L$。把 $b$ 限在 $B(x,Lr)$ 外的部分记 $C$。按[伸缩稿 (4)](speed.md#两点正测度和填回其它内场)及 GHS，
$$
         r^2 J_b(x,y)
             \le r^2 J_C(x,y)+C_0 K(r)q(b\mathbf1_{B(x,Lr)}) .
$$
对第一项，将两条法向腿的乘积换成 $O(r)$ 局部壳上的代表。它翻号偶，范数至多 $C_0 K(r)/r^2$，按[三标稿投影规则](probe.md#投影规则)。因此空球稿 (1) 最后一行给 $r^2 J_C(x,y)\le C_1 m_C(x)s_C(x)\le C_1 m_C(x)$。用[单点磁化 (1)](marked.md)的上盖可得
$$
          r^2 J_b(x,y)
           \le C_2\sum_{\substack{R=2^j\\R\ge r}}
                         K(R) q(b\mathbf1_{B(x,R)}).                \tag{2}
$$
也可先在每个距离层取固定方块对，再把 $C$ 取成相对块心的固定大盘外源，最后只改变半径常数。这样只需可数个辅助源。

采用[九套网格](speed.md#有限网格和求和)，每一给定半径 $R$ 的盘可以放入其中一套的一枚边长为固定倍 $R$ 的方盒。对任一套，记
$$
             v_Q=\int_Q a,\quad w_Q=q(b\mathbf1_Q),\quad
             k_Q=K(\operatorname{side}Q),\quad
             \alpha_Q=k_Q v_Q^2 .
$$
由 (2)，积分上盖只须对每一套证明
$$
                        \sum_Q\alpha_Q w_Q\le C q(b).               \tag{3}
$$

## 每盒选一份容量测度

[弱源分区 (1)](cutoff.md)及 $v_Q\le2q(f\mathbf1_Q)$ 给
$$
               \sum_{Q\ni x} k_Q(v_Q^2+w_Q^2)\le C_3
                                \qquad(a\text{ 几乎处处}).
                                                                    \tag{4}
$$
因所有项非负，且 $\alpha_Q>0$ 的盒必含一个好点，任意一条嵌套链上 $\sum \alpha_Q\le C_3$。确实有限段取最小的正质量盒内的好点即可。先把 (3) 的总和限在任意有限盒表 $\mathcal F$。

按三次容量定理，为每盒选择
$$
               0\le\mu_Q\le b\mathbf1_Q,\quad
              |\mu_Q|\asymp w_Q,\qquad \mathcal E(\mu_Q)\le |\mu_Q|.
$$
$\mathcal E$ 为三点直径能量。取
$$
                       \mu=\sum_{Q\in\mathcal F}\alpha_Q\mu_Q .
$$
有 $\mu\le C_3 b$，且 $|\mu|\asymp\sum_{Q\in\mathcal F}\alpha_Q w_Q$。将证明
$$
                               \mathcal E(\mu)\le C_4 |\mu|.         \tag{5}
$$
于是将 $\mu$ 乘一个固定小常数即成为 $b$ 的可行容量测度，给出 (3)。

## 向上和向下分开求和

用同一网格有 $\mathcal E(\nu)\asymp\sum_U k_U\nu(U)^3$，见[实源稿 (4)](envelope.md#剪出响应较强的部分)中的相邻盒证明。对任何三点，若取与直径同阶的层，至多只涉及固定个相邻盒。用三次方的凸性将这些盒的总质量立方分给各盒即可得所需上盖。反向对固定三点在所有共同祖先上的 $k_U$ 求和，用滑动幂。

在每盒 $U$ 将 $\mu(U)$ 分为严格祖先 $Q\supsetneq U$ 和 $Q\subseteq U$ 两部分，分别记为 $m_U^\uparrow,m_U^\downarrow$。第一部分由链上 $\alpha$ 总和及 Jensen，
$$
 \sum_U k_U(m_U^\uparrow)^3
      \le C_3^2\sum_{Q\in\mathcal F}\alpha_Q\sum_{U\subset Q}
                                          k_U\mu_Q(U)^3
      \le C\sum_{Q\in\mathcal F}\alpha_Q|\mu_Q| .
$$

对第二部分，在每个 $U$ 上用 (4)，
$$
 \begin{aligned}
     m_U^\downarrow
          &\le C\sum_{Q\subseteq U}k_Q v_Q^2 w_Q\\
          &= C\int_U a(x)\sum_{x\in Q\subseteq U} k_Q v_Q w_Q\,dx
              \le C' v_U .
 \end{aligned}
$$
故
$$
 \begin{aligned}
        \sum_U k_U(m_U^\downarrow)^3
          &\le C \sum_U \alpha_U m_U^\downarrow\\
          &= C \sum_{Q\in\mathcal F}\alpha_Q|\mu_Q|
                                        \sum_{U\supseteq Q}\alpha_U
               \le C'|\mu| .
 \end{aligned}
$$
两部分相加即得 (5)。最后扩大有限盒表得 (3) 和 (1)。这里的 $\mu_Q$ 各自只需总能量有上盖，不要求所有子集上的共同上盖。
