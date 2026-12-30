# 低参数实预解的必要代价

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[实预解尾 (1)–(7)](bessel.md)、[复高斯斜率 (1)](slope.md)、[统一二次下盖 (1)](uniform.md)及其候选上游。没有使用混合真面极限。$\gamma=2\delta$，$\delta\in[\delta_-,\delta_+]$。写 $T_\gamma(X)$ 为[磁导数探针](probe.md)的读数。$q>0$ 时，$E_{\delta,q}^{\rm r}$ 只涉及磁二点和 05 一枚实预解的真面梯度极限。

## 结论

对每个固定 $a>0$ 有 $c_a,c'_a>0$，与实际切线 $X$ 及 $\delta$ 无关，使

$$
 \boxed{\quad
      \liminf_{q\downarrow0} q^{2-\delta}E_{\delta,q}^{\rm r}(X)
                   \ \ge\ c_a B_{2\delta}(a)
                   \ \ge\ c'_a T_{2\delta}(X)^2 .
 \quad}                                                             \tag{1}
$$

左侧也可取 $q_n\downarrow0$、$\delta_n\to\delta$，把左端两个 $\delta$ 同时改成 $\delta_n$。若标准外磁质量非零，左端恒为正无穷。若 $X$ 不是整场固定点，则所有 $\delta$ 都付严格正的共同代价。

因此只须对每枚实际切线 $X$，各自找一列 $q_n\downarrow0$ 和 $\delta_n\in[\delta_-,\delta_+]$，使

$$
       q_n^{2-\delta_n}\big(C_{\delta_n,q_n}^{\rm r}(X)
                                       -Q_{q_n}(X)\big)
                              \longrightarrow0,                     \tag{2}
$$

就得完整 Comparator C。确实取 $\delta_n$ 收敛子列，由 (1) 和探针的等号结论使 $X$ 整场固定，再用 07 [固定点集排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选前提。这里没有从原格得到 (2)。

## 振荡平均

取 $N\ge\max(1,2a)$，$q=N^{-2}$，$z=a+it$，$N\le t\le2N$。下文证明

$$
           \int_N^{2N}E_{\delta,a+it}\,dt
                       \le C_a N^{-2+2\delta}E_{\delta,N^{-2}}^{\rm r}.
                                                                    \tag{3}
$$

将实预解尾稿 (6) 中的 $T$ 写成 $N^2y$，设

$$
 \begin{gathered}
      u(y)=N r_q^{\rm r}(N^2y),\qquad
                \int_0^\infty\|u(y)\|^2dy=E_{\delta,q}^{\rm r},\\
      W(x)=1/A_1(x),\qquad
      \lambda_t=\frac{N^2}{4z}=\alpha_t-i\beta_t,\qquad
      c_t=N^{-2+2\delta}z^{-\delta}.
 \end{gathered}
$$

由 $A_q(s)=q^{\delta-1}A_1(qs)$ 得
$\kappa_z(N^2x)=c_t e^{-\lambda_t x}W(x)$。因而

$$
 \begin{aligned}
  N r_z(N^2y)
    &= c_t e^{-\lambda_t y}W(y)u(y)\\
    &\quad+c_tP_{N^2y}\int_y^\infty e^{-\lambda_t x}
                        (W'(x)-\lambda_t W(x))u(x)\,dx .
 \end{aligned}                                                       \tag{4}
$$

这里 $P_s=\mathbf1_{\Lambda^2\le s}$。有 $|c_t|\le N^{-2+\delta}$，$|\lambda_t|\le N/4$，$a/20\le\alpha_t\le a/4$。又

$$
         \beta'_t=\frac{N^2(a^2-t^2)}{4(a^2+t^2)^2},
                     \qquad c\le|\beta'_t|\le C .
$$

由于 $W$ 大端至多为固定多项式乘 $e^{\sqrt x}$，近零有界，(4) 第一项在 $dy\,dt$ 中的平方范数至多 $C_a N^{-3+2\delta}\|u\|_2^2$。

## 积分项

对 $V=W,W'$ 分别有

$$
     \int_N^{2N}\!\!\int_0^\infty
         \left\|\int_y^\infty e^{-\lambda_t x}V(x)u(x)\,dx\right\|^2
                                      dy\,dt\ \le C_a\|u\|_2^2 .   \tag{5}
$$

为证此式，令 $A=a/4$、$b=A-a/20$，取 $b<B<A$。用

$$
          e^{-\alpha_t x}=e^{-Ax}
                      \sum_{k\ge0}(A-\alpha_t)^k x^k/k! .
$$

第 $k$ 项在 (5) 所用二次空间内的范数，按 $|A-\alpha_t|\le b$、$t\mapsto\beta_t$ 换元和 Plancherel，至多为

$$
  C b^k\left(\int_0^\infty x e^{-2Ax}
                      \left(\frac{x^k}{k!}\right)^2
                         |V(x)|^2\|u(x)\|^2dx\right)^{1/2}
     \le C_a (b/B)^k \|u\|_2 .
$$

因子 $x$ 来自积分 $0<y<x$。末步用了 $x^k/k!\le B^{-k}e^{Bx}$ 以及 $\sup_{x>0}\sqrt x\,e^{-(A-B)x}|V(x)|\le C_a$。后者由实预解尾稿 (5) 及其导数估计，近零端用 $|W'|\le Cx^{-\delta}$。所有常数关于 $\delta$ 一致。级数在二次空间绝对收敛，固定 $y>0$ 的积分也可由 Cauchy 及 $e^{-(A-b)x}|V(x)|$ 的平方可积性识别。证毕 (5)。

(4) 中投影为压缩，故第二项平方范数由 (5) 至多付 $C_a N^{-4+2\delta}(1+N^2)\|u\|_2^2$。两项合并给 (3)。这里沿一段振荡参数平均节省了一个 $N$，单点应用实预解尾稿 (6) 会失去这个因子。

## 取极限

复高斯斜率 (1) 给

$$
            N^{-2}\int_N^{2N}E_{\delta,a+it}\,dt
                             \longrightarrow 3 B_{2\delta}(a).
$$

若 $\delta$ 同时变化并收敛，修正项的连续性和该稿的一致极限仍给右边。无穷情形可先用任意有限下盖。按 (3) 右侧除以 $N^2$ 即为 $C_a q^{2-\delta}E_{\delta,q}^{\rm r}$。再用统一二次下盖，得 (1)。

令 $\lambda=q^{-1/2}$，按 [05 实预解 (3)–(5)](../../20261211-ising-c4-05/energy/resolvent.md) 的长度换元和 $G^{\rm r}_{q,T}(m)=q^{-1}G^{\rm r}_{1,qT}(m/\sqrt q)$，左端量也等于

$$
          q^{2-\delta}E_{\delta,q}^{\rm r}(X)
              =\lambda^{3+2\delta}K_X(\lambda)
                              E_{\delta,1}^{\rm r}(X_{[\lambda]}).
$$

例如若 $K_X(\lambda)\asymp\lambda^{-1-2\delta}$ 于大端，所需的单窗缺口是某列上的 $o(\lambda^{-2})$。仅知沿此列的单位窗缺口趋于零，没有给出所需速度。
