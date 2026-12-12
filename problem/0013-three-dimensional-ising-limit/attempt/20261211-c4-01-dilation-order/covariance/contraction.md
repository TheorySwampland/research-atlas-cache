# 单窗膨胀投影的统一严格收缩

Lacia，`ising-c4-01`。实际切线候选。沿用[投影稿 (1)–(3)](score.md)和[速度稿 (4)](../motion/velocity.md)，另用 t13s 的[联合密度 (1)](../../20261211-tangent-uniqueness/field/density.md)。后者的上游假设保留候选状态。下文固定非负非零光滑紧支窗 $p$，在每条实际切线上把 $U=X(p)$ 的方差定成一。固定探针之间的单位换算在切线紧族中有双向界，故密度上下盖仍可对切线一致使用。

## 结论

仍记 $g=p a$，允许 $g=\operatorname{div}(pV)$，以及
$$
    \rho(ds)=E[U\mathbf1_{U>s}]\,ds,\quad
    \nu_g(ds)=E[X(g)\mathbf1_{U>s}]\,ds,\quad
    c=G(p,g),\quad b_n=d_n(g)-c\lambda_n .
$$
$\rho$ 是概率，$d_n(g)$ 按全部正负根计。存在只依赖 $p$ 与统一密度输入的 $\delta>0$，使
$$
   \boxed{\quad
     \left\|\frac{d\nu_g}{d\rho}-c\right\|_{L^2(\rho)}^2
                         \le(1-\delta)\sum_n|b_n|^2 .
   \quad}                                                         \tag{1}
$$
两侧仍同时为零。对膨胀 $V(x)=x$，$b_n$ 是按 $p$ 的方差重新定标后第 $n$ 枚根倒数的负速度，左侧是[速度稿](../motion/velocity.md)两投影之比减其均值的方差。

## 两份单层读数的联合密度

沿用[路径谱稿](../walk/ray.md)，用 $W_{pp}$ 抽取资料 $\gamma$，给定资料后独立同律抽取两次单层标量 $S,T$，各自取值为路径表在 $p$ 上的读数。记 $f$ 为 $U$ 的偶密度，$r(s)=\int_s^\infty u f(u)\,du$ 为 $\rho$ 的偶密度。则 $(S,T)$ 的联合密度为
$$
 \boxed{\quad k(s,t)=\int_{u>s,\ u+t-s>-s}
              (2u+t-s) f(u) f(u+t-s)\,du .\quad}                  \tag{2}
$$
该密度与路径实现的选择无关，处处为正。

证明用[两源路径 (3)](../phase/path.md)的联合版本。令 $U'$ 与 $U$ 独立同律。有
$$
 E[(U+U')F(U,U')]=E[(\partial_1+\partial_2)F(S,T)].
$$
对紧支光滑函数的传递可由谱稿的两层标量极限得到，也可对指数函数先用[谱稿 (1)](../walk/ray.md)再作傅里叶反演。固定 $d=t-s$，以 $s$ 为变量，右侧的导数沿 $d$ 不动。因而先取
$$
             k(s,t)=\int_{u>s}(2u+d) f(u) f(u+d)\,du .
$$
在 $u>s,\ u+d<-s$ 内，变换 $u\mapsto-u-d$ 使积分相消，剩下即 (2)。此处被积函数严格正。原式中先对 $t$ 积分给 $r(s)$。用 $f$ 的统一密度尾界，上述积分可交换，所得密度连续。由分部积分满足同一恒等式。任意两份有限测度若都满足它，傅里叶变换在频率和非零处相同，再用连续性得测度相同。特别地 $k$ 交换对称，且同时翻号不变。

## 统一下盖

取 $m=\inf_{X,|u|\le7}f_X(u)>0$。有
$$
              \frac{k(s,t)}{r(s)}\ge \delta\,\mathbf1_{|t|\le1},
               \qquad \delta=\min(5m^2,m/4)>0 .                   \tag{3}
$$
由翻号只需看 $s\ge0$。在 $0\le s\le2,|t|\le1$ 时，取 $4\le u\le5$，则 $1\le u+t-s\le6$，$2u+t-s\ge5$，而 $r(s)\le E|U|\le1$。

若 $s\ge2$，用正实场倾斜 $dP_\theta=e^{\theta U}dP/Ee^{\theta U}$。有 $\operatorname{Var}_\theta U\le1$，由正实场协方差上盖及沿格距极限的指数矩收敛。又 $U$ 的正支撑无界，故可取 $E_\theta U=s+2$，并有 $\theta\ge s+2$。Chebyshev 给 $P_\theta(s\le U\le s+4)\ge3/4$，而 $E_\theta|U|\le s+3$。消去倾斜归一化后
$$
 \frac{r(s+6)}{r(s)}
     \le \frac{4(s+3)}{3s}e^{-2\theta}\le\tfrac12.
$$
在 $s\le u\le s+6,|t|\le1$，有 $-1\le u+t-s\le7$ 和 $2u+t-s\ge u/2$。代入 (2) 便得 (3)。

## 从核到平方差

设 $B$ 将资料上的平方可积函数映到给定 $S$ 时的条件均值，$B^*$ 为给定资料时对单层函数取条件均值。则 $L=B B^*$ 在 $L^2(\rho)$ 上的 Markov 转移密度正是 $k(s,t)/r(s)$。若 $b$ 以 $\rho$ 居中，由 (3) 有
$$
 \begin{aligned}
   \langle b,(I-L)b\rangle
     &=\tfrac12\iint k(s,t)|b(s)-b(t)|^2\,dsdt\\
     &\ge\tfrac\delta2\int_{-1}^1\int |b(s)-b(t)|^2\,d\rho(s)\,dt
      \ge \delta\|b\|^2.
 \end{aligned}
$$
故 $B^*$ 在居中空间的范数至多 $\sqrt{1-\delta}$，$B$ 同理。取[投影稿](score.md)中的 $V=(a(x)+a(y))/2$ 与正交投影 $P$。常数一在 $P$ 的像中，$B P(V-c)=B(V-c)=d\nu_g/d\rho-c$，$\|P(V-c)\|^2=\sum|b_n|^2$。这证得 (1)。

## 迹和高排名尾

$L$ 还有有限迹
$$
 \boxed{\quad
       \operatorname{Tr} L
          = 4\int_0^\infty
                 \frac{\int_s^\infty u f(u)^2\,du}
                      {\int_s^\infty u f(u)\,du}\,ds .
 \quad}                                                           \tag{4}
$$
右侧由 $4\int_0^\infty \sup_{u\ge s} f(u)\,ds$ 上盖，故一致有界。证明将 $L$ 酉等价地写到 $L^2(ds)$，核为 $k(s,t)/\sqrt{r(s)r(t)}$。连续核正半定，点值正半定可用小区间平均逼近。压缩到紧区间的细二分步函数空间，迹是各对角小方块积分除以对应区间长度的和，随网格加细趋到对角积分。取嵌套空间稠密极限，再扩大区间，用正算子迹的单调逼近即得全迹。由 (2) 对角式和偶性得 (4)。

对每个固定排名，定义
$$
     v_n(s)=\frac{\int e^{i t_n t} k(s,t)\,dt}{H_p(t_n) r(s)} .
$$
则 $v_n=B u_n$，$u_n$ 为谱稿的正交规范向量。由[投影稿](score.md)，$B$ 在这些向量的正交补上为零，故
$$
 \frac{d\nu_g}{d\rho}-c=\sum_n b_n v_n,\qquad
                       \sum_n\|v_n\|_\rho^2=\operatorname{Tr} L.   \tag{5}
$$
若两端的根向量约定采用共轭，只需同时交换正负编号。定义 $I_N$ 为头 $N$ 个正根及其相反数，则
$$
  \sup_X\sum_{n\notin I_N}\|v_n\|_\rho^2=:\epsilon_N\longrightarrow0.
                                                                    \tag{6}
$$
确实沿任意切线收敛列，统一傅里叶尾界给密度一致收敛，(4) 由密度尾界及支配收敛连续。固定根和 $H_p(t_n)$ 按单根和整函数局部一致收敛而连续，后者在紧族内远离零。故 $v_n(s)$ 对固定 $s$ 沿该列收敛，其模由 $1/|H_p(t_n)|$ 上盖，结合 $r$ 的统一尾界给范数平方连续。非负级数趋于连续的总迹，在紧族上一致收敛。故 (5) 去掉 $I_N$ 后的余项二范数至多 $\sqrt{\epsilon_N\sum_{n\notin I_N}|b_n|^2}$。

(1) 和 (6) 都只用于单窗、单条切线内的微分。这些估计没有证明全部实际切线的膨胀速度为零，或沿原格可积。
