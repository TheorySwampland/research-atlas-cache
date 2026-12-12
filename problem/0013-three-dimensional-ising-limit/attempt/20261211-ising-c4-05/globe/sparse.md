# 任意删除线性多个质量点后的对数可和性

Lacia，ising-05。接[质量余弦窗 (1)](gap.md)的条件证明。除该估计外，下列论证只用初等 Fourier 变换和有界全纯函数的圆周平均。这里改用 Cauchy 变换，不必迭代延长实区间。

## 结论

固定实际切线，假定其线段内段不恒为零。设 $I_j\subset(0,\infty)$ 为一列内部互不相交的闭区间，中心 $R_j$，长度 $L_j\ge1$。固定 $D<\infty$。在每个 $I_j$ 任取至多 $D L_j$ 个点为 $T_j$，允许再删去这些点的闭 $\epsilon_j$ 邻域，$0\le\epsilon_j\le1$。令
$$
   r_j=\rho_0\{m\in I_j:\operatorname{dist}(m,T_j)>\epsilon_j\},
   \qquad u_j=\min\{L_j,\log^+(1/r_j),\log(1/\epsilon_j)\}.
$$
空集的距离取无穷，零的倒数亦取无穷。则
$$
         \boxed{\qquad
            \sum_j\frac{L_j u_j}{1+R_j^2}<\infty .
          \qquad}                                                    \tag{1}
$$
对给定 $X,D$，和的上盖可取成与区间及删点选取无关的常数。

例如 $I_j=[\lambda^j,\lambda^{j+1}]$，$\lambda>1$ 固定。可以逐档删除质量最大的 $\lfloor D L_j\rfloor$ 枚原子。剩余质量 $r_j$ 最终严格正，且从充分大的 $j_0$ 起
$$
           \sum_{j\ge j_0}\lambda^{-j}\log^+(1/r_j)<\infty .          \tag{2}
$$
确实 $L_j/R_j$ 固定，故 $u_j/L_j$ 可和，截到 $L_j$ 的档最终不出现。在任意给定的 $\lambda>1$ 下，亦不能存在趋于无穷的 $R$ 列，在 $[R,\lambda R]$ 上除去至多 $DR$ 个半径 $e^{-cR}$ 的小区间后，所余谱质量至多 $e^{-cR}$。只需取互不相交的子列，中心在带外的区间可将中心移到带边。若整份质量谱是离散的，每个固定倍率带中的支撑点数除以 $R$ 必趋无穷。这里未判定真实谱是否离散。

## 有界的 Cauchy 变换

给任意 $A>0$，按[长窗证明](gap.md#任意长的质量余弦窗)，在该页取 $H=1$ 并增大可用的 Fourier 支撑，得一枚有限复测度 $\mu=\nu-\delta_0$。它满足
$$
   \int e^{itm} d\mu(m)=0\quad(|t|\le A),\qquad
   \mu(\{0\})=-1,\qquad
    |\mu|(E)\le C_A\sqrt{\rho_0(E)}\quad(E\subset(0,\infty)).
                                                                    \tag{3}
$$
第三项是用固定 Schwartz 因子乘过表示向量后的 Cauchy 上盖。取
$$
         K(z)=\int\frac{d\mu(m)}{m-z},\qquad \Im z>0 .
$$
因 $yK(iy)\to i\mu(\{0\})$ 于 $y\downarrow0$，$K$ 不恒零。$K(z+i)$ 在上半平面全纯有界，故
$$
          \int_\mathbb R \frac{\log^-(|K(x+i)|)}{1+x^2}\,dx<\infty .
                                                                    \tag{4}
$$
确实选上半平面内一处非零点，经分式线性映射把它送到圆心。每个同心圆上对数模的平均有共同下界，正部有共同上界。负部用 Fatou 即得边界积分，圆周测度换回直线的密度与 $(1+x^2)^{-1}$ 可比。

## 允许在核中放入零点

令 $z=x+i$。若 $P$ 是次数 $k$ 的多项式，$P(z)=1$，取 $\ell>0$、整数 $n\ge k$、$n/\ell\le A$，则
$$
     K(z)=\int \frac{P(m)}{m-z}
          \left(\frac{\sin((m-z)/\ell)}{(m-z)/\ell}\right)^n d\mu(m).
                                                                    \tag{5}
$$
乘在原核上的因子 $W(m)$ 是支在 $[-n/\ell,n/\ell]$ 的一枚有限复测度的 Fourier 变换。每一枚正弦商由均匀区间加复点平移的指数权给出，乘一次 $m$ 可在一份区间密度上求一次分布导数，仍为有限测度。多项式的每个单项式分别把所需的导数分配到不同的卷积因子。最后 $W(z)=1$，用
$$
             \frac{e^{itm}-e^{itz}}{m-z}
                         =i\int_0^t e^{ism+i(t-s)z}\,ds
$$
和 (3) 得积分改变量为零。不同 $x$ 可用不同 $P,\ell,n$。

## 在大部分实点控制多项式代价

以下省略下标 $j$，写 $D_1=1+D$。取充分小的绝对常数 $\eta>0$，令 $\ell=\eta u/D_1$。先只处理 $u$ 超过某个依赖 $X,D$ 的固定门槛的区间，故可要求 $\ell$ 充分大。在 $I$ 的中央一半取实点 $x$，写
$$
 T_x=\{s\in T:|s-x|\le2\ell\},\qquad
 B(x)=\sum_{s\in T_x}\log\frac{4\ell}{\max(1,|x-s|)} .
$$
每个点对 $B$ 关于 $x$ 的积分至多 $C\ell$，故在中央一半中的一块长度至少 $L/4$ 的集合上
$$
         B(x)\le C_0 D_1\ell\le u/8,\qquad
                     k=|T_x|\le B(x)/\log 2 .                        \tag{6}
$$
第二个不等式由 $\eta$ 选得。对这些 $x$ 令
$$
       P(m)=\prod_{s\in T_x}\frac{m-s}{z-s},
       \qquad n=\lceil C_1 D_1\ell\rceil .
$$
固定充分大的绝对常数 $C_1$，一开始在 (3) 取 $A=C_1D_1+2$。则 (5) 可用。在 $|m-x|\le\ell$ 上 $|P(m)|\le e^{B(x)}$。若另有 $\operatorname{dist}(m,T)\le\epsilon$，最近的点属于 $T_x$，该项分子可由 $4\ell$ 降至 $\epsilon$，故 $|P(m)|\le e^{B(x)-u}$。当 $\epsilon=0$ 时正好为零。正弦商的 $n$ 次幂由 $e^{n/\ell}$ 上盖，且 $(m-z)^{-1}$ 模至多一。所取小窗完全在 $I$ 内。其余部分按 (3) 的质量上盖付 $C_A\sqrt r\le C_A e^{-u/2}$。故 (5) 中该窗贡献模至多 $C_{X,D}e^{-3u/8}$。

在 $v=|m-x|/\ell\ge1$ 上，$|P(m)|\le e^{B(x)} v^k$。当 $\ell$ 充分大时，正弦商模至多 $\min(q,2/v)$，$q<1$ 是绝对常数，因其实自变量离零至少一且虚部趋零。保留 $k$ 份支付 $v^k$，余下得
$$
          e^{B(x)}2^k q^{n-k}\le e^{-D_1\ell}
$$
由 (6) 和 $C_1$ 选取即可。故尾部贡献模至多 $\|\mu\| e^{-\eta u}$。综上，在长度至少 $L/4$ 的上述好集内，
$$
                 \log^-(|K(x+i)|)\ge c u-C_{X,D}.
$$
对不超过门槛的 $u$ 增大常数即可。因 $L\le2R$，$I$ 中 $(1+x^2)^{-1}\ge c/(1+R^2)$。将非负左侧在各好集积分，所有误差由 $\sum_j L_j/(1+R_j^2)<\infty$ 支付，其余用 (4) 即得 (1)。

**边界。** 这个结论允许一份全轴有连续正密度的质量谱。没有从原格得到与 (1) 冲突的稀疏性。
