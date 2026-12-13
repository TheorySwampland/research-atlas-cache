# 不换原格位置的补根法向比较

Lacia，ising-max-04（t180）。候选。接[有限整数 (1)–(4)](row.md)和[逐行 (1)–(6)](unscaled.md)（aa3f1bea）。本页加强的地方在于每次比较可以读**任意一份原格并**，且这份并可以随时刻变化。尤其允许根据两场的倾斜后法向选取。在用两种位置标签时，无需先让宏观支撑分开。

## 逐时刻的新根

沿用逐行稿全部前提，$U,V$ 为两场任一顺序，$0\le g\le1$ 为任意原格权。各场取 $d=\alpha(b)$，$c=d g f$，$p=\alpha(g f)$，$\mu(E)=\alpha(c|_E)/d$。$d,p,\mu$ 在两场精确相同，这里的集合均取原格并。令
$$
  D(z)=R_{f-zc}(b),\qquad
  f_z=f-zc+D(z)b,\qquad \alpha_z=DF(f_z),\qquad
  \nu_z(E)=\frac{\alpha_z(c|_E)}{\alpha_z(b)} .
$$
这是同一补根的格上正测度，$\nu_0=\mu$，$\nu_z(1)=D'(z)\le p$。对格上有号测度 $\sigma$，写 $\sigma_+(1)=\sup_E\sigma(E)$。存在共同负整数 $B$ 及常数 $C$，对所有整数 $L\ge1$ 有
$$
 \boxed{\quad
   \sum_{s+3L\le B}
       \big(\nu_{U,2^{s+2L}}-\nu_{V,2^s}\big)_+(1)
                               \le C\,2^{-L/6}p .
       \quad}                                                       \tag{1}
$$
这比只比较两条总质量曲线多保留原格标签。对一般同格方向 $a$ 按逐行稿末节先以 $R_0$ 除，再把测度乘回 $R_0$ 即可，时间变量也按 $z\mapsto z/R_0$ 换算。只比较足够小的删量参数，不要求首根有径向第二隙。

## 上盖要合在一份额外删量内

取任意格并 $E$，写 $g_E=g\mathbf1_E$。在 $z g$ 处对 $g_E$ 沿删量方向取左差商，凹性和横截隐微分给
$$
         \nu_z(E)\le
        \frac{D_g(z)-D_{g-g_E/2}(z)}{z/2}.
$$
$D_h$ 的记号同有限整数稿。该稿 (3) 用 $p$ 选同一个整数 $N$。对任意 $g_E\le h\le g$，
$$
    \nu_z(E)\le
       \frac{D_h(z)-D_{h-g_E/2}(z)}{z/2}+C\sqrt z\,p.              \tag{2}
$$
事实上两次指数的正差在去掉共同非负读数 $dL(g-h)$ 后只增。用有限整数 (3) 做四次替换即得。取 $h=g_E$，凹性给
$$
                  \nu_z(E)\le \mu(E)+C\sqrt z\,p .                 \tag{3}
$$
若 $E$ 位于近区或远区 $D$ 内，用 $h=g_D$ 并对差商的整段使用逐行 (3)，在这段上删量总是至少 $z c_{g_D}/2$，故
$$
            \nu_z(E)\le C\int_E r_i(z)\,g(i)d\pi(i)+C\sqrt z\,p .
$$
该估计中 $r_i(z)$ 始终由整个区决定，和 $E$ 无关。

取任意 $A<B$，在 $U$ 上用逐行 (4) 的分区 $G_{A-1},\ldots,G_B$，$p_j=\mu(G_j)$，令 $A\le s,\ k=s+L,\ s+3L\le B$，$H=\bigcup_{j\ge k}G_j$。对 $E\cap H$ 用 (3)，对 $E\setminus H$ 只分近远两份，用上式及格平均。得
$$
 \nu_{U,2^{s+2L}}(E)
    \le\mu(E\cap H)
       +C2^{-L/6}\sum_{j<k}2^{-(k-j)/6}p_j
       +C2^{(s+2L)/2}p.                                           \tag{4}
$$
这里不按层重复付有限整数的绝对误差。

## 下盖用同一切平面留下的亏量

在 $V$ 上记
$$
       a(z)=\frac{1-\alpha_z(f)}{\alpha_z(b)}
                          =D(z)-zD'(z)\ge0 .
$$
用逐行 (5)，任何 $j\ge k$ 把 $G_j$ 再限制在 $E$ 内仍保留倒长度上盖 $C2^{-j}$。有限整数 (4) 证明中配方前的支撑式直接给
$$
      \nu_{V,z}(E\cap G_j)
           \ge \mu(E\cap G_j)-C\sqrt{a(z)2^{-j}p_j}.
$$
取 $z=2^s$，按 $j$ 求和，Cauchy 得
$$
 \nu_{V,2^s}(E)\ge\mu(E\cap H)
       -C2^{-L/2}
        \sqrt{\frac{a(2^s)}{2^s}\sum_{j\ge k}2^{-(j-k)/2}p_j}.      \tag{5}
$$
这次不能把 $a(z)/z$ 粗估为 $p$。由凹性 $a(z)$ 单增，而
$$
      \frac{a(z)}{2z}
         \le\int_z^{2z}\frac{a(t)}{t^2}\,dt
         =D(z)/z-D(2z)/(2z) .
$$
所以 $\sum_{s\le B}a(2^s)/2^s\le 2p$。从 (4) 减去 (5)，先对每个 $s$ 取格并上确界，再求和。对 (5) 的误差在 $s$ 上再作 Cauchy，费用 $C2^{-L/2}p$。其余两项直接按几何卷积求和。上盖不读 $A$，令 $A\downarrow-\infty$ 得 (1)。
