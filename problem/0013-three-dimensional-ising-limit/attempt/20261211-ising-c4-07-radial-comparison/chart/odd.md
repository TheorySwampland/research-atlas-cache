# 原子光向动量奇次幂的局域对易子

固定一枚实际切线。采用 [08 增广楔和向内性](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[本端稀疏窗 (1)](../global/sparse.md)、[02 单纤维内部型](../../20261211-ising-c4-02-entropy/review/internal.md) 及[分位数质量预解 (1)–(3)](../../20261211-ising-c4-02-entropy/review/rank.md)的同题候选输入。以下推导不需要伸缩不变测度或已知的尺度律。需要使用分位数引理所要求的质量二重对易子等号。

取 $2du\,dv-dy^2$，$\mathcal N=\mathcal M(\{u<0<v\})$，真空 $\Omega$。令 $a,b,-k$ 依次为 $u,v,y$ 平移的生成元。对 $b>0$ 写
$$
     \mathcal H_>=L^2(db/b\,dY;\mathcal K),\qquad
                  2ba=k^2+M^2,\quad k=-i\partial_Y .
$$
内部质量 $M$ 作用于 $\mathcal K$，内部交换测度在共同谱给出概率 $\rho$，质心零。光线位置概率 $p$ 是 $\rho$ 在 $x\mapsto Y+x$ 下的推前。写
$$
              w_y=p(\{y\}),\qquad l_y=bw_y .
$$
这些是逐谱点的单点质量。特别 $l_y$ 是该原子承担的光向动量，未把它除以总动量。以下对 $\ker b$ 补零。

## 结论

对任一有界 Borel 实窗 $f$ 和任一正奇数 $n$，令
$$
               Q_n(f)=\sum_{y:w_y>0} f(y) l_y^n .
$$
它是自伴乘子，模至多 $\|f\|_\infty b^n$。取 $A\in\mathcal N$ 对 $a$ 有有界的一次平移对易子，对 $b$ 平移光滑，取 $C\in\mathcal N'$ 对 $b$ 平移光滑。光滑指各阶平移导数为有界算子，足够用严格内含菱形中的小支撑平移卷积。则
$$
        \boxed{\qquad
              [[Q_n(f),A],C]=0\qquad
                          \text{在 }\operatorname{Dom} b^n .
                \qquad}                                            \tag{1}
$$
特别对 $n=3$，若有非零的原子测度，就有非零的正算子 $Q_3(1)$，其推进权为三，有上述局域无穷小作用。它与沿 $v,y$ 的平移对易。这里**没有**断言它与法向平移 $a$ 对易，也没有断言其有限时间酉群向内。

以下按所用公共空间证明。若只对翻号偶扇区有内部型输入，则在该扇区取 $A,C$ 为保持扇区的算子。取得两扇区的同一输入时可直接在全物理空间使用。

## 高频选择单点质量

先令 $f=\mathbf1_I$ 为任一 Borel 集的指标，写
$$
              H_j(q)=\sum_{y\in I:w_y>0}e^{iqy}l_y^j ,
                    \qquad j=1,2,\ldots .
$$
$H_j(q)^*=H_j(-q)$。令 $R>0$ 固定，$j\ge2$，取实函数 $\Phi_{j,R}\in C_0([0,\infty))$，满足
$$
            \Phi_{j,R}(t)=(2t)^{1-j}\quad(t\ge 1/(2R)).
$$
可将左侧补为常数 $R^{j-1}$。取 $\Phi_{1,R}=1$。对 $b\le R$ 带中的任意固定向量 $\xi$，
$$
    \boxed{\quad
        \|H_j(q)\xi-\Phi_{j,R}(a/q^2)H_1(q)\xi\|
                             \longrightarrow0\qquad(|q|\to\infty).
          \quad}                                                    \tag{2}
$$
特别地，式中读出的是 $l_y$，并非 $w_y$。这是加回横向质心动能的结果。

用 [02 分位数](../../20261211-ising-c4-02-entropy/review/rank.md#结论)的可数标记法，对每个内部概率的原子按第一次成功的分位数测试编号。具体可取所有紧含于 $(0,1)$ 的有理开区间并各取支于该区间的积分一光滑概率密度 $\eta$，要求整个区间闭包落入原子的开分位段。区间至多标记一个原子，每个非空原子段含这种区间。选中以后，对应分位数乘子 $K$ 的值是该原子位置 $x$，质量型的二次速度是 $\gamma=1/w-1$，$w=\rho(\{x\})$。测试本身在整个空间定义，不要求原子标签的指标保持质量型域。

对固定标记与任一支在其成功集的内部向量 $v$，分位数引理给
$$
      e^{-iqK}(1+M^2/q^2)^{-1}e^{iqK}v\ \longrightarrow\ w v
$$
按范数成立。左侧其实在全空间强收敛到 $(1+\gamma)^{-1}$。在外部坐标另乘 $e^{iqY}$，使 $k$ 变为 $k+q$。所以
$$
    e^{-iq(Y+K)}\Phi_{j,R}(a/q^2)e^{iq(Y+K)}\xi_0
                         \longrightarrow (b w)^{j-1}\xi_0           \tag{3}
$$
对 $0<b\le R$ 且内部支在该标记成功集的任意 $\xi_0$ 成立。严谨地说，先在 $b,k$ 表示，固定 $b>0,k$，连续函数演算的自变量是
$$
       \frac{(1+k/q)^2+e^{-iqK}(M^2/q^2)e^{iqK}}{2b}.
$$
在 $[0,\infty)$ 的预解紧化上作连续函数演算即可，$k/q$ 的误差由一致连续性控制。极限在该标记上恰为 $(1+\gamma)/(2b)=1/(2bw)$。再以 $\|\Phi_{j,R}\|_\infty$ 支配积分。这里 $\xi_0$ 可以已含 $Y$ 依赖的指标 $\mathbf1_I(Y+x)$，因为在 $Y$ 上变换 Fourier 不改变内部标记条件。

将 (3) 用于该标记的一项 $\xi_0=\mathbf1_I(Y+x) b w\,\xi$，另乘选用这一标记的指标。对有限多个标记相加，再去掉标记截断。余项范数由 $C_{j,R}$ 乘余下原子总概率作用在 $\xi$ 上的范数控制，故对 $q$ 一致趋零。得到 (2)。

## 两端相同的单点质量

若 $[a,A]$ 有界，则
$$
                   \|[\Phi_{j,R}(a/q^2),A]\|\to0.
$$
对 $(1+a/q^2)^{-1}$ 先用预解恒等式，得 $O(q^{-2})$，再用多项式一致逼近，常数同样允许。对任何正整数 $j,k$ 和固定的有界 $b$ 带向量 $\xi,\zeta$，由此及 (2) 得
$$
 \boxed{\quad
    \left\langle\xi,
       \big(H_j(-q) A H_k(q)-H_k(-q) A H_j(q)\big)\zeta
    \right\rangle\longrightarrow0 .
 \quad}                                                            \tag{4}
$$
确实第一项等于 $\langle H_j(q)\xi,A H_k(q)\zeta\rangle$。用 (2) 后，两枚实的质量函数都可移到 $A$ 同一侧，此时关于 $j,k$ 对称。选一枚共同的 $R$ 即可。若 $\xi,\zeta$ 属于 $\operatorname{Dom} b^{\max(j,k)}$，用 $H_j$ 的幂上盖截去大 $b$，同样得 (4)。本步没有把 $A$ 与 $b$ 视为可交换。

## 多个频率的平均

固定奇数 $n\ge3$。令 $q_i=R(g_i-\bar g)$，其中 $g_i$ 为独立标准实 Gaussian，$\bar g=n^{-1}\sum g_i$，$R\to\infty$。这里 $R$ 只用作频率尺度。对指标子集 $D$ 记 $T_D=\prod_{i\in D} H_1(q_i)$，空积为一。写 $D^c$ 为对全部 $n$ 个指标的补。则在 $\operatorname{Dom} b^n$ 上
$$
                  \mathbf E\,T_{\{1,\ldots,n\}}
                       \longrightarrow Q_n(\mathbf1_I)
                              \qquad\text{强收敛}.                 \tag{5}
$$
逐谱点求平均后，对 $y_1,\ldots,y_n$ 位置的因子为
$\exp(-R^2\sum_i(y_i-\bar y)^2/2)$。它趋向同一点的指标，且模不超过一，按 $\sum l_y\le b$ 作两次支配收敛即得。

对于非空真子集 $D$，置 $j=|D|,\ k=n-j$，$q=\sum_{i\in D^c}q_i$。给定 $q$ 后，两组剩余 Gaussian 变量彼此独立，且每组都等于对组内平均值作正交扣除后再加指定的常数。因此条件平均 $\mathbf E(T_D\mid q)$ 等于
$$
       \sum_{y_1,\ldots,y_j\in I}
            l_{y_1}\cdots l_{y_j}\,e^{-iq\bar y_D}
               \exp\left(-\tfrac12 R^2
                              \sum_{i=1}^j(y_i-\bar y_D)^2\right)
$$
在原子上的和，$\bar y_D$ 为这些位置的普通均值。与 $H_j(-q)$ 之差在每个固定 $\operatorname{Dom} b^j$ 向量上趋零，且一致于 $q$，因为对角上相等，非对角项取绝对值后可支配收敛。另一组的对应值是 $H_k(q)$ 加同样可忽略的误差。

故在 $\operatorname{Dom} b^n$ 的两枚固定测试向量间，
$$
            \mathbf E\big(T_D A T_{D^c}-T_{D^c} A T_D\big)
                           \ \rightharpoonup\ 0 .                  \tag{6}
$$
确实先对条件平均使用前述逼近，第二项的剩余 $q$ 另取反号。$q$ 是方差 $R^2 j k/n$ 的中心 Gaussian，对 (4) 作有界收敛即可。这里条件平均之所以能移到 $A$ 两侧，是两组的剩余量条件独立。

## 嵌套对易子

写 $\operatorname{ad}_H A=HA-AH$。对固定的 $q_i$，有
$$
              [\operatorname{ad}_{H_1(q_1)}\cdots
                 \operatorname{ad}_{H_1(q_n)} A,C]=0.              \tag{7}
$$
先把各复剖面分成非负有界剖面的复线性组合。对每份非负剖面 $h$，$b p^a(h)$ 向内，由[稀疏窗](../global/sparse.md)。对它们的非负时间作乘积共轭时 $A$ 留在 $\mathcal N$，始终与 $C$ 交换。在零点作各参数一次的右导数给 (7)。严格地，将实施酉分别移至测试两端，取 $\operatorname{Dom} b^n$ 中的向量；每份生成元受常数乘 $b$ 控制且彼此强交换，故强导数存在。$A,C$ 均保持 $\operatorname{Dom} b^n$，由 $b$ 平移光滑性逐次求导可知，因而所得配对亦可化为该域的向量等式。

展开 (7) 中的嵌套导数，得到
$$
                   \sum_D (-1)^{n-|D|} T_D A T_{D^c}.
$$
因为 $n$ 为奇数，两个互补子集的系数相反。满集与空集的平均由 (5) 给 $[Q_n(\mathbf1_I),A]$。其它互补对子全部由 (6) 消失。将 $C$ 或 $C^*$ 移到任一测试端仍在所需图域，故得到 (1)。特别在 $n=3$ 时，余项正是三对 $T_{\{i,j\}}A T_{\{k\}}-T_{\{k\}}A T_{\{i,j\}}$。$n=1$ 直接用一次向内性即可。

最后由简单函数线性组合及有界 Borel 实窗的一致逼近，$Q_n(f)$ 对每个 $\operatorname{Dom} b^n$ 向量强连续于窗的上确界范数，(1) 得证。整个证明未将 $Q_n$ 的高次幂控制误认为有限速度的时间传播。尤其不能只在有界 $b$ 带一致逼近任一非奇多项式后传递 (1)，因为 $A,C$ 不会保持该带。
