# 同一原格中稀疏单站与三次倒根幂和的分离

固定题定三维最近邻临界零场自由态。$f$ 为光滑紧支概率窗，$R>0$，$p_i=\mu_R^f(i)$ 为格胞质量，$U=u_R$ 为固定探针方差一时的格胞磁密度乘子。写
$$
      X=U\sum_i p_i\sigma_i,\qquad G_{ij}=\mathbb E\sigma_i\sigma_j .
$$
本稿前四节只使用零场铁磁不等式及
$$
     U\to\infty,\qquad U^4\sum_{ij}p_i p_j G_{ij}^2\le C_f.         \tag{1}
$$
(1) 来自 [t13s 全尺度泡界](../../20261211-tangent-uniqueness/higher/bootstrap.md) 与格胞单位 $U\asymp G(0,\lfloor R\rfloor e_1)^{-1/2}$。它也给 $V=\mathbb E X^2\le C_f$。原格的每个固定有限站表可先在自由有限图上计算再耗尽。$\mathbb E$ 对自旋取期望，$\mathbf E$ 对下列随机站表取期望，二者独立。

按 $p$ 独立有放回选 $N$ 枚站 $\xi_1,\ldots,\xi_N$。令
$$
           a=U/N,\quad Y=a\sum_{j=1}^N \sigma_{\xi_j},
                \qquad 0<c\le\lambda=N a^3=U^3/N^2\le C .
$$
也就是说 $N\asymp U^{3/2}$，$a\asymp N^{-1/3}$。条件于站表，令 $S_q(Y)$ 为 $\mathbb E e^{\mathrm i t Y}$ 全部正根的负 $q$ 次幂和，计重数。$S_q(X)$ 类同。记单个公平自旋的读数
$$
             c_q=\sum_{l=0}^\infty [\pi(l+1/2)]^{-q}.
$$

## 定量近似

对任意固定 $A>0$，一致于 $q=3+s/\log N,\ |s|\le A$，
$$
 \boxed{\quad
       \mathbf E|S_q(Y)-N a^q c_q-S_q(X)|
                             \le C_A N^{-1/4}.
       \quad}                                                      \tag{2}
$$
对 $q$ 在三处求一次导数，左边相应改为差的导数绝对值的期望，右边可乘 $1+\log N$。所有常数还可依赖 (1) 的上盖和 $\lambda$ 的固定上下界。不要求方差有界的稀疏场，事实上稀疏场仅单站自项的方差就有 $Na^2\asymp N^{1/3}$。

## 稀疏实场的逐站替换

令 $P(t)=\log\mathbb E e^{t X}$，$b=\tanh(a t)$，$B=b/a$。取 $t\ge0$。归一化的稀疏压力为
$$
   L(t)=\log\mathbb E e^{tY}-N\log\cosh(a t)
          =\log\mathbb E\prod_{j=1}^N(1+b\sigma_{\xi_j}).
$$
有
$$
         \mathbf E\,|L(t)-P(B)|
             \le C\left(\frac{t^2}{\sqrt N}+\frac{t^4}{N}\right).
                                                                    \tag{3}
$$
为证令 $\rho=\sum_i p_i\sigma_i$，比较
$$
       L_n=\log\mathbb E\left[
         e^{(N-n)b\rho}\prod_{j\le n}(1+b\sigma_{\xi_j})\right]
                               \qquad (0\le n\le N).
$$
两端为 $P(B)$ 与 $L(t)$。给定前 $n-1$ 枚站，在实场
$$
       h=(N-n)b p+\sum_{j<n}\operatorname{arctanh}(b)e_{\xi_j}
$$
下写 $m_i=\mathbb E_h \sigma_i$，$\bar m=\sum_i p_i m_i$。则
$$
 L_n-L_{n-1}
      = b (m_{\xi_n}-\bar m)+\epsilon_n,\qquad
 |\epsilon_n|\le \tfrac12 b^2 \left(m_{\xi_n}^2+V/U^2\right).
$$
第一项代替 $\log(1+b m_{\xi_n})$ 中的线性项，另一个对数为 $\log\mathbb E_h e^{b\rho}$，其余项由实场协方差比较上盖。$m_i\ge0$，且逐站加场给
$$
       m_i\le b\left[(N-n)\sum_j p_j G_{ij}
                               +\sum_{j<n}G_{i\xi_j}\right] .
$$
其中一次单站更新的磁化增量为 $b\,\Gamma_{i\xi_j}/(1+b m_{\xi_j})$，用加入该站之前的磁化和截断二点。故由 (1) 和 Cauchy–Schwarz，
$$
              \mathbf E m_{\xi_n}^2\le C b^2 N^2 U^{-4}.
$$
主项为鞅差，总和的二阶矩至多 $C b^4 N^3 U^{-4}$。余项绝对期望之和至多 $C(b^4N^3 U^{-4}+b^2N U^{-2})$。用 $b\le a t$ 即得 (3)。另有
$$
          0\le \mathbf E L(t)\le P(B)\le C t^2,                    \tag{4}
$$
因为 GKS 给乘积期望至少一，Jensen 给 $\mathbf E L\le\log\mathbb E(1+b\rho)^N$，括号幂由 $e^{N b\rho}$ 上盖，最后用零场高斯上盖。

## 小强度

记 $V_*=\mathbb E Y^2-N a^2$。则
$$
         \mathbf E|V_*-V|\le C N^{-1/2},\qquad
         \mathbf E[-\kappa_4(Y)]\le C.                            \tag{5}
$$
首项 $V_*=a^2\sum_{i\ne j}G_{\xi_i\xi_j}$，均值为 $(1-1/N)V$。方差中不交标签表给零，共用标签的至多 $C N^3$ 项以 Cauchy–Schwarz 和 (1) 上盖。

第二项按四个带编号的站表标签分组。零场四阶负累积量由任一配对二点积的二倍上盖。四个标签互异，或三个不同，或两对重合时，选不让同标签自配的配对，期望至多 $C U^{-4}$，所有这些项合计至多 $C a^4N^4 U^{-4}$。三枚同标签时有 $C a^4 N^2 U^{-2}$ 上盖，四枚同标签给 $2a^4 N$。由 $N\asymp U^{3/2}$ 全部有界。此处只按抽样标签相等分类，不同标签实际抽到相同位置也已计入 (1)。同法有 $-\kappa_4(X)\le C$。

对任何零场正窗读数 $W$，Lee–Yang 乘积逐项给
$$
 0\le \tfrac12 t^2\mathbb E W^2-\log\mathbb E e^{tW}
                         \le -\kappa_4(W)t^4/24 .
$$
故 $D(t)=\tfrac12 t^2(V_*-V)-L(t)+P(t)$ 满足
$$
 \mathbf E |D(t)|\le C t^4,\qquad \mathbf E |D(t)|\le C t^2,       \tag{6}
$$
后者由 (4) 和 (5)。又 $0\le t-B\le C t\min\{(a t)^2,1\}$，$P'(t)\le C t$。用 (3)、(5) 得
$$
 \mathbf E |D(t)|\le C\left[
       t^2 N^{-1/2}+t^4/N+t^2\min\{(a t)^2,1\}\right].             \tag{7}
$$

## Mellin 积分

对 $2<q<4$，用 [幂和积分 (3)](fraction.md#正窗上四阶以内的凸性) 得
$$
  S_q(Y)-N a^q c_q-S_q(X)
          =\frac{q|\sin(\pi q/2)|}{\pi}
                           \int_0^\infty D(t)\,\frac{dt}{t^{1+q}}.
$$
在 $0<t<N^{-1/4}$ 用 (6) 的四次项，给 $O_A(N^{-1/4})$。在 $N^{-1/4}\le t\le\sqrt N$ 用 (7)，$t^{-s/\log N}$ 在此段有共同上盖，三项分别给 $O_A(N^{-1/4}),O_A(N^{-1/2}),O_A(a)$。在 $t>\sqrt N$ 用 (6) 的二次项给 $O_A(N^{-1/2})$。这证明 (2)。求导只多 $\log t$ 权和光滑常数的导数，以上各项至多多付 $C_A(1+\log N)$。这是对同一有限站表在 $q=3$ 附近的光滑恒等式，不在格距极限中交换求导。

## 根的两种尺度

现再用 [幂和恢复](power.md) 的候选输入。对任一固定格列，设 $X_R\Rightarrow X_\infty$，$\lambda\to\lambda_0\in(0,\infty)$。对条件于站表的 $Y$，以逆立方概率
$$
               \pi_j=r_j(Y)^{-3}/S_3(Y)
$$
抽一枚正根。则随机概率测度按站表概率弱收敛，
$$
 \boxed{\quad
       \sum_j\pi_j\delta_{\log r_j(Y)/\log N}
                \ \longrightarrow\
         (1-w)\delta_0+w\delta_{1/3},\qquad
       w=\frac{\lambda_0 c_3}{\lambda_0 c_3+S_{3,X_\infty}(f)} .
 \quad}                                                            \tag{8}
$$
确实双边 Laplace 变换在参数 $-s$ 正好为 $S_{3+s/\log N}(Y)/S_3(Y)$。$S_{3+s/\log N}(X)\to S_{3,X_\infty}(f)$ 由共同的二、四阶幂和上盖及固定阶收敛，$Na^{3+s/\log N}\to\lambda_0 e^{-s/3}$。故 (2) 给所述变换的概率收敛。任取子列，按可数有理参数再取几乎处处收敛子列，$\pm s$ 处的指数矩保证紧性及内部参数的一致可积性，变换唯一性给 (8)。

按 [零点概率熵](root.md) 定义 $H_3(Y)$，还有
$$
 \boxed{\quad
   \mathbf E\left|
     \frac{H_3(Y)}{\log N}
           -\frac{\lambda c_3}{\lambda c_3+S_3(X)}
             \right|
          \le C\left((\log N)^{-1}+N^{-1/4}\right).                 \tag{9}
$$
先说明分母。因正实场下 $G-\Gamma_h$ 逐项非负，$t^2\mathbb E W^2/2-\log\mathbb E e^{tW}$ 作为非负站权函数有非负混合二阶导，故对各站权相加超可加。积分给 $S_3(Y)\ge N a^3 c_3>0$，允许重复站。由 (2) 上界及 $\lambda$ 的上下界，有 $\mathbf E|\log S_3(Y)|\le C$。而 $|S'_3(X)|$ 由二、四阶幂和上盖控制。由 (2) 的导数版，
$$
  S'_3(Y)=\lambda c_3\log a+\lambda c'_3+S'_3(X)
                             +O_{L^1}(N^{-1/4}\log N).
$$
把它代入 $H_3(Y)=\log S_3(Y)-3S'_3(Y)/S_3(Y)$，再用 $3\log a=\log\lambda-\log N$ 和 (2) 的分母逼近，得到 (9)。

## 全律判据

取 $N$ 为最接近 $U^{3/2}$ 的整数。由 (9) 以及 [单阶幂和 (1)–(2)](power.md#结论)，C 等价于对每一光滑紧支概率窗 $f$，单站表的平均熵率 $\mathbf E H_3(Y)/\log N$ 在所有正实 $R\to\infty$ 时有极限。也可把熵率换成 (8) 在 $[1/6,\infty)$ 上的概率质量再对站表取期望。这里另用固定探针单位的紧性及混合矩收敛，保证任何聚点都有实际切线表示。上式给出一个常数级的微观与宏观质量比较，尚未排除这一比例随选定格列变化。
