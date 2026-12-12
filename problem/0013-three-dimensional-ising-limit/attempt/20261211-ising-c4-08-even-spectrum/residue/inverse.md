# 用一个标量右逆分离无穷剪切波

采用[逐切线积分式](virial.md)的记号，$D=\lambda\partial_\lambda$，$\lambda=\sqrt\kappa>0$。这里实际只用 02 [逐纤维换轴 (1)、(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[混合上盖 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/mixed.md)、[单纤维尾 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)、[迹的截锥](../../20261211-ising-c4-02-entropy/balance/cone.md)及真长度换元，保留它们的候选前提。右逆和范数估计是独立的 Hilbert 空间计算。无需角联络的算子域条件。

与 02 同期的[指数波扣除 (1)–(8)](../../20261211-ising-c4-02-entropy/infinite/free.md)采用相同的标量因式分解。该稿通过中心窗还得到余波的角图与质量图控制。本页给显式右逆、中心的一次及无穷次范数、全阶径向导数与指数尾。两者的正交条件相差显式 $v_c$ 的指数波投影，确切换算见该稿 (8)。

## 结论

取非固定集 $S$ 上不变测度 $m$，$\int b\,dm=1$，$\int\sqrt b\,dm<\infty$。记 $\mathscr X_p=L^p(S,dm;\mathcal K_{+,X})$，特别
$$
      \mathscr X_2=L^2((0,\infty),d\lambda;\mathcal N).
$$
中心 $X$ 与 $\lambda$ 不是预设独立的两个坐标。以下 $L^p$ 都按中心直积分读，不能先在每个 $\lambda$ 上取 $p$ 次平均。记
$$
 \begin{gathered}
 c=\sqrt{\pi/2}\,d,\qquad Z=c/\lambda,\quad v=v_1,\quad z=Z_1=Z-v,\\
 r=2\mathscr R(1)N,\qquad N=\nu(1)Z,\qquad
 v_c(\lambda)=\frac{1-(1+\lambda)e^{-\lambda}}{\lambda}\,c,\qquad
 z_c(\lambda)=\frac{1+\lambda}{\lambda}e^{-\lambda}c .
 \end{gathered}
$$
$d=-u_\ell(1)/2$ 由[中心配对 (2)](center.md)确定。$Z$ 只在正长度紧带使用。存在唯一分解
$$
 \boxed{\begin{aligned}
         v &=e^{-\lambda}b_*+v_c+h,\\
         z &=-e^{-\lambda}b_*+z_c-h,\qquad
                 \int_0^\infty e^{-\lambda}h(\lambda)\,d\lambda=0,\\
         (D(D-1)-\lambda^2)h&=r-2v_c .
 \end{aligned}}                                                     \tag{1}
$$
其中 $h\in\mathscr X_1\cap\mathscr X_2\cap\mathscr X_\infty$，$e^{-\lambda}b_*\in\mathscr X_\infty$。$b_*$ 是对角空间的中心局部化后才取值的向量，严格含义见下文。若 $m(S)=\infty$ 且采用 02 [剪切谱下界的应用](../../20261211-ising-c4-02-entropy/balance/mixed.md#纯剪切项的限制)，则 $b_*\notin\mathcal N$。**全部不能平方积分的部分都在同一条标量径向波上。**

在 $\mathscr X_2$ 范数中有
$$
 \boxed{\begin{gathered}
 \|h\|\le\tfrac43\|r-2v_c\|
            \le\tfrac43(2\sqrt B+\sqrt2\,\|c\|),\\
 \|\lambda^kD^j h\|<\infty\quad(j,k\in\mathbb Z_{\ge0}),\\
 \big\|\mathbf1_{\{\Lambda>R\}}D^j h\big\|
                  \le C_j e^{-\epsilon R}\qquad(R\ge1).
 \end{gathered}}                                                     \tag{2}
$$
可取某个共同 $\epsilon>0$。$B=\int B_Xdm$，这里没有把 $B$ 与 $\|c\|^2$ 认同。若有全局有限剪切谱，在 (1) 中 $b_*\in\mathcal N$，$h$ 是对 $v-v_c$ 扣除普通的径向正交投影。

## 方程

换元酉 $U_a$ 在正长度表示中即 $U_a f(\lambda)=a^{-1/2}f(\lambda/a)$，在中心表示中为逐纤维酉后复合伸缩流。故它在每个 $\mathscr X_p$ 上等距，长度有界乘子也在每个 $\mathscr X_p$ 上有同一上盖。特别
$$
       f(a\lambda)=a^{-1/2}U_{1/a}f(\lambda)
$$
作为算子等式理解。对局部中心的 $v$ 用几何伸缩有 $v_p(\lambda)=p v_1(p\lambda)$，$p>0$。它在逐纤维质量表示中对应两行 $p/(p\pm iM)$。由此
$$
      D(D-1)v=v''_1-2v'_1+2v
                   =\frac2{1+\mathsf M^2}(v-2v'_1).
$$
这里 $v$ 的所有几何导数在 $\mathscr X_\infty$ 一致有界，直接在质量公式上用单纤维的 $D_X([0,L])\le C L$ 即可。逐纤维换轴给
$$
       D(D-1)v+\lambda^2 z=r\in\mathscr X_1\cap\mathscr X_\infty.
                                                                    \tag{3}
$$
先在有限中心与紧正长度段上理解导数，或对 $p$ 在 $1$ 附近作差商。完整输出上 $\mathscr R(1)$ 不改变中心纤维范数，$N$ 的两个上盖来自混合稿。$D(D-1)v_c+\lambda^2 z_c=2v_c$ 由显式微分。$v_c$ 为 $Z$ 乘以 $O(\min(1,\lambda^2))$，按混合稿对长度二幂段求和，亦在 $\mathscr X_1\cap\mathscr X_\infty$。故
$$
   L(v-v_c)=F,\qquad L=D(D-1)-\lambda^2,\qquad F=r-2v_c
                                      \in\mathscr X_1\cap\mathscr X_\infty .
$$
另有 $\|v_c\|^2=\|c\|^2/2$，把分子的平方对 $\lambda^{-2}$ 分部积分即可。由[逐条切线积分 (5)–(6)](virial.md)，$\|r\|\le2\sqrt B$。

## 右逆

在正长度开轴上
$$
                  L=(D-1-\lambda)(D+\lambda).
$$
对 $F$ 定义
$$
 \begin{aligned}
   G(\lambda)&=-\int_1^\infty a^{-2}e^{-(a-1)\lambda}F(a\lambda)\,da,\\
   h_0(\lambda)&=e^{-\lambda}\int_1^\lambda e^s G(s)\frac{ds}{s},\\
   h&=(I-P)h_0,\qquad
      (P u)(\lambda)=2e^{-\lambda}\int_0^\infty e^{-s}u(s)\,ds .
 \end{aligned}                                                       \tag{4}
$$
三者先在 $\mathscr X_2$ 上取值，$P$ 是投影到 $e^{-\lambda}\mathcal N$。有
$$
        (D-1-\lambda)G=F,\qquad (D+\lambda)h=G .
$$
可先在光滑紧支 $\mathcal N$ 值输入上验证，再取分布极限。

这些算子对每个 $\mathscr X_p$，$1\le p\le\infty$ 有界。在同属 $\mathscr X_2$ 时用下列直接估计即可。对 $G$ 使用换元等距性，算子范数不超过 $\int_1^\infty a^{-5/2}da=2/3$。对 $h_0$ 写 $s=a\lambda$。当 $\lambda<1$ 时 $1\le a\le1/\lambda$，指数至多 $e$，总费用至多 $e\int_1^\infty a^{-3/2}da$。当 $\lambda>1$ 时 $1/\lambda\le a\le1$，指数至多 $\exp(-(1-a)/a)$，总费用至多 $\int_0^1 a^{-3/2}\exp(-(1-a)/a)da$。对 $P$ 同样换元，费用至多
$$
  \int_0^\infty a^{-1/2}\sup_{\lambda>0}(2\lambda e^{-(1+a)\lambda})\,da
                              =2\pi/e .
$$
对 $p=\infty$ 可先对有限中心支撑的二次测试作对偶估计，以 $\mathscr X_1$ 测试范数控制。因而不要求 $\mathscr X_\infty$ 上的酉群在范数中强连续。上述应用只需 $\mathscr X_2$ 上的公式与额外两个范数的上盖。对任意 $\mathscr X_p$ 输入也可用有限中心截断及测试对偶定义。

给出 $\mathscr X_2$ 上较好的常数。令 $L_+=D+\lambda$ 取分布极大域，$L_+^*=-D-1+\lambda$。两个一阶算子均可用 $x=\log\lambda$ 上的紧支截断后磨光作图核，截断误差只用一阶对数导数界。直接展开得
$$
       \|L_+^* u\|^2=\|Du\|^2+\|\lambda u\|^2
                                 \ge\tfrac14\|u\|^2.
$$
末步可由 $D+1/2$ 斜自伴得到。故 $L_+^*$ 有闭像，像为 $(\ker L_+)^\perp$，而 $\ker L_+=e^{-\lambda}\mathcal N$。对 $h$ 取 $L_+^*u=h$，$\|u\|\le2\|h\|$。于是 $\|h\|^2=\langle u,G\rangle$ 给出 $\|h\|\le2\|G\|\le4\|F\|/3$。此外
$$
  \|F\|^2=\|DG\|^2+2\|G\|^2+4\|\sqrt\lambda G\|^2+\|\lambda G\|^2 .
$$
同样先在光滑核上分部，再按上一段的图核逼近扩展。

## 无穷系数的含义

取 07 [中心表示](../../20261211-ising-c4-07-radial-comparison/orbit/center.md#中心在角空间上的作用)的 $\beta$，物理中心 $f(X)$ 在长度 $\lambda$ 处的乘子为 $\beta(f\circ\sigma_{-\log\lambda})$。本段只取 $f\in C_c(S)$。因此在任意长度紧段上，不随长度变化的 $\beta(f)$ 也支在中心的某一紧集内。特别，对 $u\in\mathscr X_\infty$ 和任意 $a>0$ 有
$$
 \big\|\mathbf1_{[a,2a]}(\Lambda)\,\beta(f)u\big\|_{\mathscr X_2}^2
    \le \|f\|_\infty^2\,
         m\!\left(\bigcup_{0\le t\le\log2}\sigma_{-t}\operatorname{supp} f\right)
                 \|u\|_{\mathscr X_\infty}^2 .                     \tag{5}
$$
这是因为此乘子在物理中心与长度的联合表示中为 $f(\sigma_{\log\lambda}X)$。可在紧长度段对连续函数作有限张量一致逼近验证。支撑的平移不改变 $m$ 测度。

令 $w=v-v_c-h$，在每个正长度紧带上 $\beta(f)w$ 为真实二次向量，满足 $L(\beta(f)w)=0$。该式的分布导数可直接在固定角空间使用，因为 $\beta(f)$ 不依赖 $\lambda$，稍大长度带所需的物理中心支撑仍紧。由 $L=\lambda^2(\partial_\lambda^2-1)$，
$$
        \beta(f)w(\lambda)=e^{-\lambda}b_-(f)+e^\lambda b_+(f)
$$
对所有正长度以分布成立，$b_\pm(f)\in\mathcal N$。例如与两枚固定紧支光滑长度测试配对即可恢复这两个向量。由 (5) 令 $a\to\infty$，得 $b_+(f)=0$。记 $\beta(f)b_*=b_-(f)$。对 $g\in C_c(S)$，有 $\beta(g)\beta(f)b_*=\beta(gf)b_*$，这就是 (1) 所谓局部向量。若两组分解都满足该页的可积性，$h$ 之差在 $\mathscr X_2$ 且解 $Lh=0$，由正交条件为零，其余系数遂唯一。若 $m(S)=\infty$，上游真实剪切下界给 $\|v\|_{\mathscr X_2}=\infty$，(1) 使 $b_*$ 不可能是普通向量。

## 尾与微分

记 $w=e^{-\lambda}b_*$。由 (1) 及前述有界性，$w$ 在 $\mathscr X_\infty$。由 $w(2\lambda)=e^{-\lambda}w(\lambda)$ 和长度换元，
$$
          \|\mathbf1_{\Lambda>R}w\|_{\mathscr X_\infty}
                         \le\sqrt2\,e^{-R/2}\|w\|_{\mathscr X_\infty}.
$$
同一结论乘任何固定多项式后仍有略小指数。$D^j w$ 是多项式乘 $w$，各阶在 $\mathscr X_\infty$ 中有界。$v_c$ 的各阶对数导数亦在该空间。由 (3) 前的质量系数，$D^j h$ 对任意固定 $j$ 都在 $\mathscr X_\infty$。在长端用 $h=z_c-z-w$，其中 $z,z_c$ 的各阶 $D$ 导数均有逐中心指数尾，$z$ 用[单纤维尾 (3)](../../20261211-ising-c4-02-entropy/balance/zero.md)对动量求导，故
$$
             \|\mathbf1_{\Lambda>R}D^j h\|_{\mathscr X_\infty}
                                \le C_j e^{-R/4}.
$$
要获得 $\mathscr X_2$ 中的全部导数，不能直接以此对无限中心积分。令 $U_{e^t}$ 为酉换元群，取任一整数 $n\ge1$。有
$$
 \begin{aligned}
 \|(U_{e^t}-I)^n h\|_{\mathscr X_1}&\le2^n\|h\|_{\mathscr X_1},\\
 \|(U_{e^t}-I)^n h\|_{\mathscr X_\infty}&\le C_n |t|^n,\qquad |t|\le1 .
 \end{aligned}
$$
第二行可对 $v,v_c,w$ 分别取差，使用显式的参数导数统一上盖。插值得二次范数平方至多 $C_n'|t|^n$。在几何伸缩生成元的谱带 $L\le|\xi|\le2L$ 上取 $t=1/L$，$|e^{it\xi}-1|$ 有正下界，故 $h$ 在该带的二次范数平方为 $O_n(L^{-n})$。二幂求和得到任意阶 $D^j h$ 的全局二次可积性。

最后 $\|\mathbf1_{\Lambda>R} h\|_{\mathscr X_2}\le C e^{-R/8}$，由 $\mathscr X_1$ 与刚才的 $\mathscr X_\infty$ 尾插值。取 $\chi_R$ 为在 $\lambda\le R/2$ 恒零、$\lambda\ge R$ 恒一的光滑截断，所有对数导数一致有界。对 $\chi_R h$ 用伸缩生成元的 $j,2j$ 阶插值，$2j$ 阶用已经证明的全局范数及截断导数界，得 $\|\mathbf1_{\Lambda>R}D^j h\|_2\le C_j e^{-R/32}$。这也给 (2) 的任意固定多项式权。

## 使用限制

(1) 的分解只在标量径向变量上投影。未证明 $e^{-\lambda}b_*$ 约化质量、位置或自旋。特别不能把 $b_*$ 当成无迹偏振嵌入的一个额外可积向量。若把 (2) 的 $\|h\|$ 取为零，(1) 的两行就退为只有一份指数波和显式 $d$ 波的特殊模型。一般情形仍有 $h$，其角联络与高自旋的控制待证。
