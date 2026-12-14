# 去热后的商范数上界只需再配一项定比热检验

## 1　原格结论

采用[热混合 (1)–(5)、(7)](drift.md)及其候选上游，沿用同一原格、$m_{N,L}$、$j_{N,L}$。$m$ 是两个球壳在立方不变、磁翻号偶的中心化空间内正交去掉真实热预测后的传递范数。记
$$
 E(x)=\tfrac16\sigma_x\sum_{|e|=1}\sigma_{x+e}
                 -\left\langle\tfrac16\sigma_x\sum_{|e|=1}\sigma_{x+e}\right\rangle,
 \qquad V(N)=\langle E(0) E(Ne_3)\rangle .
$$
下文均为纸面候选。得到
$$
 \boxed{\qquad
 \limsup_{N\to\infty}\max_{L=2,3}\frac{m_{N,L}}{j_{N,L}}\le1,\qquad
 \liminf_{N\to\infty}\frac{V(\lfloor21N/20\rfloor)}{V(N)}
                   \ge \frac{41}{50}
                  \quad\Longrightarrow\quad {\rm C} .
 \qquad}                                                            \tag{1}
$$
第一项的 $j_{N,L}$ 可换成 $L^{-3}$。第二项不要求热二点在无穷对数窗上受固定上下幂包络，也不要求比值收敛。只看一个比值的下限，门槛严格低于 $(21/20)^{-4}$。这两项原格上界和下界尚未证明。

若只知第一项且 C 失败，[热混合稿第 2 节](drift.md)有一个避开固定集的全伸缩不变紧集 $M$。本稿还证明在此集合上，归一化迹二点与局部热衰减率必须正相关，并给出数值下界。在固定物理单位中，令
$$
       B(t)=r^6 b(r),\quad \lambda(t)=-\partial_t\log(r K(r)),\qquad r=e^t .
$$
$K,b,f$ 为热、迹及其混合二点，$f$ 反号不影响结论。取 $M$ 上任意连续伸缩不变概率，以 $\langle\cdot\rangle$ 记其积分，归一量取在 $t=0$。定义正权
$$
  W(t)=\int_0^\infty e^{-s}(1+s)^{-5} B(t+\log(1+s))\,ds,\qquad
  C_0=\int_0^\infty e^{-s}(1+s)^{-5}\,ds .
$$
则
$$
     \boxed{\quad
          \frac{\langle \lambda W\rangle}{\langle W\rangle}
                                   > 2/C_0-7>3,\qquad
                            \langle\lambda\rangle<3 .
          \quad}                                                    \tag{2}
$$
这里 $2/C_0-7$ 约为 $3.443$。因而不允许 $B$ 沿轨道恒定，即便热二点的振幅可以任意变化。更一般地，不允许 $B$ 在任何一条轨道上的全轴上下比小于等于 $(2/C_0-7)/3$，证明见第 4 节。相反，单纯允许两者任意协调变化会遇到[严格正谱构造](logmass.md)。

## 2　先在真实热尺度完成平方

反设第一项成立而 C 失败。在 $M$ 上工作。记
$$
    d(t)=-\tfrac12\partial_t\log K(e^t)=\tfrac{1+\lambda(t)}2,\quad
    H(t)=\frac{r^3 f(r)}{\sqrt{K(r)}},\quad
    P(t)=\int_0^\infty\sqrt{\frac{K(e^{t+s})}{K(e^t)}} H(t+s)\,ds .
$$
$\lambda\ge0$ 由[质量谱 (7)](drift.md)，所以 $d\ge1/2$。在 $M$ 上 $B$ 有一致正下盖，$H$ 有界，$P$ 的核由 $e^{-s/2}$ 上盖。$\lambda$ 有界可由质量谱在 $r/2$ 与 $r$ 的比较和热滑动幂得到，分离导数的连续性也给出这一点。采用热二点的同一正向物理定标，若热单位反号，则 $H,P$ 同时反号，其余归一量不变。这些量在换单位时仅平移 $t$。

[热混合稿 (5)](drift.md)精确写成
$$
    B(t)+3\int_0^\infty e^{-3s} B(t+s)\,ds
                     = H(t)^2+3H(t)P(t),\qquad P'=dP-H .
$$
由不变性，$\langle H P\rangle=\langle d P^2\rangle$，故
$$
       2\langle B\rangle+3\left\langle\frac{(P')^2}{d}\right\rangle
                  =\left\langle\left(1+\frac3d\right)H^2\right\rangle .
                                                                    \tag{3}
$$
这是从变量热幂中获得严格余项的步骤。没有先取全局最坏的热幂常数。

## 3　以定比代替对数导数

在每条轨道上写
$$
 r\begin{pmatrix} b&f\\f&K\end{pmatrix}(r)
             =\int_0^\infty e^{-rm}
                      \begin{pmatrix}d\beta&d\varphi\\d\varphi&d\alpha\end{pmatrix}(m)
$$
为半正矩阵测度的变换。对任意正权 $\omega(x)$，$x=rm>0$，令
$$
    A_\omega(t)=\frac{\int \omega(x)e^{-x}\,d\alpha(m)}{rK(r)},\quad
    W_\omega(t)=r^5\int \frac{e^{-x}}{\omega(x)}\,d\beta(m).
$$
由测度 Cauchy，
$$
                       H^2\le A_\omega W_\omega .                 \tag{4}
$$
本节选择 $\omega(x)=(1-e^{-\delta x})/\delta,\ \delta>0$。由于 $\omega(x)\le x$，
$$
  0\le A_\omega=\frac{1-(1+\delta)K((1+\delta)r)/K(r)}{\delta}
             \le\lambda,\qquad
     W_\omega(t)=\delta\sum_{j\ge0}
          \frac{ B(t+\log(1+j\delta))}{(1+j\delta)^5}.
$$
两项均由真实换尺度下不变的量给出。令 $C_\delta=\delta\sum_{j\ge0}(1+j\delta)^{-5}$，则 $\langle W_\omega\rangle=C_\delta\langle B\rangle$。由 (3)–(4)，
$$
   2\langle B\rangle
      \le \langle F(A_\omega) W_\omega\rangle,\qquad
    F(x)=x\left(1+\frac6{1+x}\right).                              \tag{5}
$$
$F$ 递增且凹，特别是 $\langle A_\omega W_\omega\rangle/\langle W_\omega\rangle
\ge F^{-1}(2/C_\delta)$。

为给定比作精确常数估计，按 Gamma 积分
$$
     C_\delta=\frac1{24}\int_0^\infty
                    x^4 e^{-x}\frac{\delta}{1-e^{-\delta x}}\,dx
         \le \frac14+\frac{\delta}2+\frac{5\delta^2}{12}.
$$
所用 $y/(1-e^{-y})\le1+y/2+y^2/12$ 可将两侧乘 $e^y-1$ 逐项验证，四阶起右减左的 $y^n/n!$ 系数为 $(n-3)(n-4)/12$。

取 $\delta=1/20$。若 (1) 第二项成立，[分离模板第 5 节](area-loss.md)给每一枚实际场的 $K(21/20)/K(1)\ge41/50$，故 $A_\omega\le139/50$。但是
$$
          C_\delta F(139/50)
           \le \left(\tfrac14+\tfrac1{40}+\tfrac5{4800}\right)
                        F(139/50)=\frac{1200821}{604800}<2 ,
$$
与 (5) 矛盾。这证明 (1)。

**违例必须反复出现。** 若第一项成立而 C 失败，则 $M$ 的每条轨道上，每段足够长的对数窗都同时有
$$
                      \frac{K(21r/20)}{K(r)} < \frac{41}{50}
                 \quad\text{及}\quad
                      \frac{K(21r/20)}{K(r)} > (21/20)^{-4}
$$
的两种时刻。第一种若在越来越长的窗上缺席，就取这些窗的经验极限，由连续性和 (5) 矛盾。第二种若在整段缺席，迭代 $21/20$ 倍时与共同的热滑动上指数 $d_+<2$ 矛盾。以上窗口只沿 $M$ 内轨道，不断言原格全轴上这些窗口有正密度。

## 4　迹与热的加权方向

在 (4) 中改用 $\omega=1+x$，则 $A_\omega=1+\lambda$，$W_\omega=W$，后者由 $1/(1+x)=\int_0^\infty e^{-s(1+x)}ds$ 得出。保留两份余量有
$$
 \begin{split}
   &\langle\lambda W\rangle-(2/C_0-7)\langle W\rangle\\
   &=3\left\langle\frac{(P')^2}{d}\right\rangle
     +\left\langle
       \left(1+\frac6{1+\lambda}\right)
          \left((1+\lambda)W-H^2\right)\right\rangle\ \ge 0 .
 \end{split}                                                       \tag{6}
$$
这里 $C_0$ 指开头的指数积分，不指上节 $C_\delta$ 的零端极限。由分部积分 $C_0=(4+\int_0^\infty e^{-s}/(1+s)\,ds)/24$，其中最后一份积分小于 $4/5$，例如在 $[0,1]$ 用 $1-s/2$，在 $[1,\infty)$ 用 $1/2$，得 $1/2+1/(2e)$。

若 (6) 右边为零，几乎处处的场在所有半径均有 (4) 等号，先在可数稠密时间取之，再用连续性。对每个这样的半径，矩阵谱 Cauchy 的等号强制 $d\varphi=a_r(1+rm)d\alpha$ 且 $d\beta=a_r^2(1+rm)^2 d\alpha$，$a_r\ne0$，因 $f$ 处处非零。由两个不同半径可知 $d\alpha$ 至多支于一点，与热二点的双侧滑动幂矛盾。故第一式严格。另一式由不变性沿 $[0,T]$ 积分 $\lambda$ 和热幂上界 $d_+<2$，令 $T\to\infty$ 得 $\langle\lambda\rangle\le2d_+-1<3$。

若在某条轨道的全轴上 $a\le B\le b_*$，对该轨道取经验极限，有 $C_0a\le W\le C_0 b_*$。由 $\lambda\ge0$ 及 (2)，有 $b_*/a>(2/C_0-7)/3$。所以即使不限制热二点的振幅，反例也需要明显的归一迹振荡。同样的估计可改用 $W$ 的上下比。最后，(6) 针对真空二点及其分离谱，未由此证明真模型的两项壳间或定比热控制。
