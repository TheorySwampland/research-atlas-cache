# 负谱的起点、总质量和首个负偶矩

ising-04，Lacia。接[稀疏角度 (1)–(5)](rare.md)。采用该稿的三维模型、单模板键镜试验、[01 的有限能量首根单纯性](../../20261211-c4-01-dilation-order/terminal/measure.md#陈述)及各自上游候选前提。以下让密度、角度、偶矩阶数与两份格距**同时变化**。不需要切线收敛的定量速度。

## 三个读数

取 $S^8\le n$，$N=n^2$，$R\le S\to\infty$ 且 $R\to\infty$，$H=\lceil e^S\rceil$。当前只看
$$
                 \mu=N c_H^2\longrightarrow0,\qquad
              L=N c_H\longrightarrow\xi\in[0,\infty].
$$
$\mu,L$ 在本稿都可依赖原格。取[有星位置的有号表](rare.md#缩到一项)，将所有无星位置各补一个独立公平号，读全部标号之和 $m=-N,-N+2,\ldots,N$。写 $p_N(m)$ 为此实有号质量，$b_N(m)$ 为 $N$ 个独立公平号之和的概率。定义
$$
    D_N(m)=p_N(m)/b_N(m),\quad
    B_N=\sum_m(-p_N(m))_+,\quad
    H_{k,N}=\frac{\sum_m m^{2k}p_N(m)}
                       {\sum_m m^{2k} b_N(m)}\qquad(k\ge0),
$$
其中零阶按一计。令 $m_-$ 是首个非负且 $D_N(m)<0$ 的格点，$k_-$ 是首个 $H_{k,N}<0$ 的整数，无则为 $+\infty$。

沿[稀疏稿](rare.md)的任一联合子列，记
$$
        G(u)=\phi_X(c_\beta a_0 d_f\,u),\qquad
        r=\inf\{u>0:G(u)=0\},
         \qquad
        J(x)=\tfrac{1+x}{2}\log(1+x)+\tfrac{1-x}{2}\log(1-x).
$$
$d_f=L_{Z_1}(f)-L_{Z_2}(f)$，$r=+\infty$ 当 $d_f=0$。若 $d_f\ne0$，首根单纯，故 $G$ 在 $r$ 右邻域严格负。则

* 对任何固定 $0<C<\infty$，
  $$
       \sup_{|m| c_H\le C}|D_N(m)-G(m c_H)|\longrightarrow0 .         \tag{1}
  $$
* 若 $\xi<r$，所有格点最终严格正，故 $B_N=0$，$m_-=k_-=+\infty$。若 $r<\xi<\infty$，则
  $$
      \boxed{\quad m_- c_H\to r,\qquad
             N^{-1}\log B_N\to-J(r/\xi),\qquad
      \frac{2k_-}{N}\to(r/\xi)\operatorname{arctanh}(r/\xi) .\quad}   \tag{2}
  $$
* 若 $\xi=\infty$ 且 $r$ 有穷，则
  $$
      \boxed{\quad m_- c_H\to r,\qquad
            \mu\log B_N\to-r^2/2,\qquad
            2\mu k_-\to r^2 .\quad}                                 \tag{3}
  $$
  若同时 $\xi=r=+\infty$，则 $m_- c_H\to+\infty$，$\mu\log B_N\to-\infty$，$\mu k_-\to+\infty$，约定 $\log0=-\infty$。

在临界边界 $\xi=r<\infty$，式 (1) 仍成立，不能单由此决定端点符号，且 $k_-/N\to+\infty$。例如可预置 $n=\lfloor S^{-1/2}/c_H\rfloor$，于是 $\mu\sim1/S$ 且 $L\to\infty$。若 C 失败，选定反测模板和实现列后，$B_N$ 以 $\exp[-(r^2/2+o(1)) S]$ 衰减，任何预定幂次的上盖都不足以识别它。首个负偶矩的阶数却只增长为 $(r^2+o(1))S$。

## 对固定标号取条件平均

记 $\tau_1,\ldots,\tau_N$ 为独立公平号，$M=\sum\tau_i$。定义
$$
                   P_l(m)=E(\tau_1\cdots\tau_l\mid M=m),\qquad P_0=1 .
$$
这是无放回抽样的积平均。取[无重复位置的系数](rare.md#没有同站重复的整函数)
$$
                F_N(z)=\sum_{j\ge0} f_{N,2j} z^{2j}.
$$
由对所有给定和的旋向表作均匀平均，
$$
         D_N(m)=\sum_{2j\le N}(-1)^j c_\beta^{2j} f_{N,2j}
                                           L^{2j} P_{2j}(m).         \tag{4}
$$
未出现的系数为零。乘 $M$ 后区分已用、未用坐标得
$$
       P_1=m/N,\qquad
              (N-l)P_{l+1}=mP_l-lP_{l-1}.
$$
对固定 $l$ 和有界 $m c_H$，$L^lP_l(m)-(m c_H)^l\to0$ 一致，因为递推中后一项的系数为 $l L^2/(N-l)=O_l(\mu)$。还具有绝对上盖
$$
             |P_l(m)|\le [4(|m|/N+\sqrt{l/N})]^l .
$$
当 $l\le N/2$ 时直接归纳，用 $1/(N-l)\le2/N$ 和单调的括号。$l>N/2$ 时用一即可。因此 (4) 中各项绝对值由
$$
             \frac{C^j}{j!}[(m c_H)^2+j\mu]^j
$$
上盖。以 $2^j$ 分开两个幂，后一项的和因 $j!\ge (j/e)^j$ 在 $\mu$ 小时为几何级数。由[稀疏稿 (4)](rare.md#没有同站重复的整函数)的系数极限，得到 (1) 和一条全表估计
$$
                        |D_N(m)|\le C e^{C(m c_H)^2}.                \tag{5}
$$
当 $\xi$ 有限时，(1) 覆盖整张表。特别若固定 $0<\xi<\infty$ 且 $d_f=0$，所有整数位置相对于公平号质量之比一致趋一，包括最外端 $m=\pm N$。

## 负区间质量

当 $r<\xi$ 时，由 (1) 及首根简单性可见 $m_- c_H\to r$。对 $\xi<\infty$，在 $m/N$ 落入 $(-1,1)$ 内任意固定非空开区间时，公平号概率的对数除以 $N$ 趋于该区间上的 $-\inf J$，由二项系数的 Stirling 界即可。把 $r/\xi$ 的一个小右区间留下作下盖，用 $|m|/N\ge r/\xi-\epsilon$ 作上盖，结合 (1) 与 (5) 后送 $\epsilon\downarrow0$，给出 (2) 中间项。

若 $L\to\infty$，$M c_H$ 在速度 $1/\mu$ 下的正尾有
$$
        \lim \mu\log\Pr\{M c_H\ge u\}=-u^2/2
                              \qquad(u>0\text{ 固定}).
$$
上盖直接用 $\cosh x\le e^{x^2/2}$。对下盖，把单个号的均值改为 $u/L$ 或任一稍大的固定分子除以 $L$，则 $M c_H$ 的新方差至多 $\mu$。在目标开区间内读似然比，$N J(u/L)\sim u^2/(2\mu)$，对数似然比偏离均值 $o(1/\mu)$ 的新概率趋一。这也给任意固定正开区间的相应下盖，无须假设 $\mu\log N\to0$。由相同高斯尾积分，
$$
     E[e^{C(M c_H)^2}\mathbf1_{\{|M c_H|\ge u\}}]
          \le C'\exp[-u^2/(2\mu)+ C u^2]
$$
于充分小的 $\mu$。再用 (1)、(5) 及 $r$ 后的小负区间得 (3) 的中间项。若 $r=\infty$，可将 $u$ 取为任意大常数。

## 偶矩的两个密度区间

若 $L\to\xi<\infty$，对 $k/N\to h\in[0,\infty]$ 有
$$
             H_{k,N}\longrightarrow G(\xi x(h)),\qquad
             x(h)\operatorname{arctanh} x(h)=2h ,
                                                                    \tag{6}
$$
其中 $x(0)=0,x(\infty)=1$。由 (1) 只须在公平号按 $|M|^{2k}$ 倾斜后读 $|M|/N$。当 $0<h<\infty$，$2h\log x-J(x)$ 在 $(0,1]$ 有唯一最大点 $x(h)$。按二项系数对数上盖和任一小开区间的下盖，得概率集中。$h=0$ 时任一固定正下界的概率仍指数小，分母可用任一固定小开区间估计。$h=\infty$ 时用 $|M|=N$ 给分母下盖。因 (6) 对任意变动的 $k$ 成立，首个负偶矩的位置如 (2)，包括临界边界处的下盖。

若 $L\to\infty$，对 $2k\mu\to u^2<\infty$ 有
$$
                        H_{k,N}\longrightarrow G(u).                \tag{7}
$$
下面保留系数的误差量。将 (4) 按 $|M|^{2k}$ 倾斜后平均，$P_{2j}$ 的平均为
$$
   R_{j,k,N}=
        \frac{[x^{2k}]\,(\sinh x)^{2j}(\cosh x)^{N-2j}}
             {[x^{2k}]\,(\cosh x)^N}.
$$
当 $j>k$ 时为零。令 $a_k=[x^{2k}]\,(\cosh x)^N$，$k\le N/2$ 时，
$$
 \begin{aligned}
     \frac{N-k+1}{2k}\le\frac{a_k}{a_{k-1}}
                                &\le\frac{N}{2k}\qquad(k\ge1),\\
      (1-2j(k-j)/N)\frac{a_{k-j}}{a_k}
                    \le R_{j,k,N}&\le \frac{a_{k-j}}{a_k}.
 \end{aligned}                                                      \tag{8}
$$
确实 $\sinh x/x$ 逐系数在一与 $\cosh x$ 之间。把 $a_m$ 展开为 $N$ 个槽的非负贡献，至多 $m$ 槽非空，所以删去任何指定 $l$ 个槽至多损失 $lm/N$ 的比例。第一行先微分 $(\cosh x)^N$，再用这两点。第二行去掉 $x^{2j}$ 后同理。

此处 $k/N\to0$。若 $u>0$ 则 $k\to\infty$，故对每个固定 $j$，$L^{2j}R_{j,k,N}\to u^{2j}$。$u=0$ 时对 $j>0$ 直接用上盖。所有 $j\le k$ 有 $L^{2j}R_{j,k,N}\le(4k\mu)^j$，故由 (5) 所用的全阶阶乘上盖传到 (7)。更明确地，对 $k\ge1,\ k/N\le1/2,\ 2k\mu\le C_*$，
$$
  \left|H_{k,N}-F_N(\mathrm i c_\beta\sqrt{2k\mu})\right|
                     \le C_{C_*}\left(\frac1k+\frac kN\right).
                                                                    \tag{9}
$$
因为在 (8) 中将 $L^{2j}R_{j,k,N}$ 换为 $(2k\mu)^j$，绝对误差至多 $(4k\mu)^j C(j^2/k+j k/N)$，由逐因子相减或乘积的下盖可得。$j>k$ 也由同一上盖覆盖。逐阶求和即可。无需 $k^2/N$ 趋零。

最后沿任何可疑的更早负矩列对 $2k\mu$ 取聚点，用 (7) 排除落在 $[0,r^2)$ 内的情形。再在 $r$ 后固定小负区间逼近，得到 (3) 末项。若 $r=\infty$，每个有限区间皆排除。上述估计只给首次变号的尖锐位置，没有证明指定两类同模板时的渐近非负性。

## 先取固定密度极限时的首项

若先按[固定小密度局部极限 (2)](spectrum.md#一枚模板和整数表)取格极限，再令 $\mu\downarrow0$，还可给精确前因子。以下只取 $d_f\ne0$，按上述首根单纯性输入，$G'(r)<0$。置 $A_0=c_\beta a_0 d_f T$，
$$
                G_\mu(x)=E_X[e^{\mu A_0^2/2}\cos(x A_0)] .
$$
极限有号密度为 $p_\mu(y)=(2\pi)^{-1/2}e^{-y^2/2}G_\mu(\sqrt\mu y)$。记 $r_\mu$ 为 $G_\mu$ 的首个正根。则
$$
 \boxed{\begin{aligned}
   r_\mu &= r+\mu\,G''(r)/(2G'(r))+O(\mu^2),\\
    \int(-p_\mu)_+ &\sim
        \sqrt{2/\pi}\,\frac{-G'(r)}{r^2}\,
                    \mu^{3/2} e^{-r_\mu^2/(2\mu)} .
 \end{aligned}}                                                     \tag{10}
$$
由[面窗实轴增长上盖](spectrum.md#面正窗的实零点)，$A_0^2$ 的任意固定正指数矩有限。故 $G_\mu=G-\mu G''/2+O(\mu^2)$ 及其固定阶导数在紧集成立。由隐函数定理和首根前的严格正性得首行。对正半轴在 $y=r_\mu/\sqrt\mu+\sqrt\mu\,u$ 换元，根后固定 $x$ 邻域中 $\mu^{-1}(-G_\mu(r_\mu+\mu u))_+\to-G'(r)u$，上盖为 $C u$。高斯因子除去首项后由 $e^{-ru/2}$ 上盖，积分得到 $1/r^2$。根后固定 $x$ 邻域以外直接用 $|G_\mu|\le C$ 得指数更小的尾，负半轴贡献相同。

将极限第 $2k$ 矩除以 $(2k-1)!!$，记为 $H_k(\mu)$。在 $x=\sqrt{2k\mu}$ 有界时
$$
       H_k(\mu)=G(x)-\frac{x^2G''(x)-xG'(x)}{8k}+O(k^{-2}).
                                                                    \tag{11}
$$
确实由极限变换在原点的 Taylor 展开，$G(x)$ 的第 $2j$ 项应乘 $k(k-1)\cdots(k-j+1)/k^j$，$j>k$ 时乘零。该系数为 $1-j(j-1)/(2k)+O(j^4/k^2)$，对 $j\le k$ 用非负因子乘积的前两阶容斥上、下盖，$j>k$ 直接成立。绝对收敛给余项，按 $j(j-1)$ 求和即得 (11)。较粗地，乘积与一的差至多 $j(j-1)/(2k)$，故在 $x$ 有界时误差还可按 $C x^4/k$ 上盖。

特别若 $k_*(\mu)$ 为首个 $H_k(\mu)<0$ 的阶数下标，令
$$
                  b_\mu=\frac{r^2}{2\mu}
                              +\frac{rG''(r)/G'(r)-1}{4}.
$$
则 $b_\mu-C\mu\le k_*(\mu)\le b_\mu+1+C\mu$。因为在首根邻域 $G$ 有严格负斜率，(11) 先将首个负矩定位到 $r^2/(2\mu)+O(1)$。在这个范围再展开一次，
$$
                H_k(\mu)=\frac{\mu G'(r)}r(k-b_\mu)+O(\mu^2).
$$
这给出所述取整范围，未决定极近整数时的符号。这里没有把固定切线的 $O(1)$ 修正传到 (3) 中同时改变的两条原格列。
