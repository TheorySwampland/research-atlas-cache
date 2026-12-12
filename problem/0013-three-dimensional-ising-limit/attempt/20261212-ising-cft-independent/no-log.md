# 高温球面迹没有对数项

仍假设指定实际磁切线满足 E，采用[局部曲率参数 (1)–(4)](curvature.md)、[静态二阶矩 (1)](static.md)及全部上游候选。$Z(t)=\operatorname{Tr}e^{-tD}$ 为普通球面、零转角、没有内对称扭转的径向谱配分，真空能量取零。$A=4\pi f_X>0$。有一实常数 $C_X$ 及实系数 $b_j$，对任意固定 $N\ge0$，
$$
 \boxed{\qquad
      \log Z(t)= A t^{-2}+C_X+
                      \sum_{j=1}^{N} b_j t^{2j}+O_N(t^{2N+2}).
                    \qquad}
 \tag{1}
$$
可作任意固定阶实 $t$ 导数，余项相应失去导数阶数的幂。特别有 $0<\lim_{t\downarrow0} e^{-A/t^2}Z(t)<\infty$。这给出的是全阶渐近，未主张级数收敛或计算出 $C_X$。其它局部热算符的展开未计入 (1)。

热有效理论中有隙与无隙的高温幂次可比较 [Universal Asymptotics for High Energy CFT Data 第 4 节](https://arxiv.org/pdf/2306.08031#page=27)。这里没有预置局部热作用量。仅有[薄膜与球面面积主项](rotation.md)或光滑性本身，仍容许 $\log t$。

## 在一周的中央截取曲率变化

沿用 $g_\lambda=\exp(P-\lambda K/4),\ \lambda=t^2$，$y=s e+x$，$x\perp e$。在左作用的增量约定 $g_{\lambda+d\lambda} g_\lambda^{-1}$ 下，零处速度为
$$
 \begin{aligned}
   V_* &= -\tfrac14\int_0^1
                       \operatorname{Ad}_{\exp(uP)} K\,du,\\
   V_*(s,x)&=-\tfrac14\left[
           (s^2-s+\tfrac13-|x|^2)e+(2s-1)x\right].
 \end{aligned}
 \tag{2}
$$
第一式由指数微分的 Duhamel 公式，或对一周的流在各时间加一个短向量再推至末端。平移的推前在 $y-u e$ 取 $K$，故有第二式。直接把生成元的导数 $-K/4$ 放在末端会丢掉 $\tfrac13$ 和一次项。

在 $x$ 的平面方向保持上述记号，球心标架中的坐标另记为 $z$，即 $y=\Psi_t(z)$，$\tau=t^{-1}\log(t|z+e/t|)$。给定一个光滑实截断 $\psi(\tau)$，在 $\tau<1/3$ 为一，在 $\tau>2/3$ 为零。用[一带导数 (3)](sewing.md)于 $U(\lambda)=\langle T_{ee}(0)\rangle_{g_\lambda}$，取速度 $-\psi(\tau)$ 乘 $\partial_\lambda g_\lambda\,g_\lambda^{-1}$ 在 $z$ 坐标中的推前。只有 $\psi'$ 给无迹应变。这条带的物理单位小片上，速度代价至多 $C(1+d_t)^2$，连通项有[统一指数上盖](thermal-cluster.md)。故可先将积分截到距原点固定大常数，再在紧片按[局部多点](curvature.md#局部多点的版本)取极限，最后撤截断。$\Psi_t$ 和微分在紧片趋于恒等，$\tau\to s$ 且 $\nabla\tau\to e$，基面法向是 $e$。实际导数因而为
$$
             U'(0)=\int_{1/3}^{2/3}(-\psi'(s))
                           \int_{\mathbb R^2}
                            V_*^\mu(s,x) C_{0\mu,00}(s,x)
                                                     \,d^2x\,ds .
 \tag{3}
$$
无迹与对称性使收缩只余这一份通量。此式也可直接取 $\psi'$ 集中在 $1/2$ 附近，每次先固定光滑截断，右边的内积分连续。没有把随 $t$ 缩窄的带代入统一常数。

在 $s=1/2$ 时 (2) 的空间向量部分恰为零。由[静态式 (1)](static.md)，
$$
                  U'(0)=-\tfrac14\big(B/12-F(1/2)\big)=0 .
 \tag{4}
$$
同样把群曲线换成 $\exp(b V_\lambda)$，在 $b=1$ 求导，极限速度为 $e$，给出 $B$。由[能量方差 (1)](gaussian.md)，在该曲线上同一固定半径的一点为 $t^3(\log Z)'(bt)/(4\pi)$，故
$$
                              B=6 f_X .
 \tag{5}
$$
这也核定了时间应力的正负号和归一。

## 积分及计数的改进

[曲率 (1)](curvature.md)给
$$
         (\log Z)'(t)=4\pi t^{-3}U(t^2),\qquad
                        U(0)=-2f_X,\quad U'(0)=0 .
$$
除 $-2A/t^3$ 外只剩 $O(t)$，故减去 $A/t^2$ 后确有有限极限。Taylor 展开至任意固定阶再积分即得 (1)，其中
$$
                 b_j=\frac{2\pi}{j(j+1)!}U^{(j+1)}(0),\qquad j\ge1 .
$$
对更高阶导数先多展开足够阶再微分，用 $U$ 的有界高阶导数控制余项。由此 $E_tD=2A t^{-3}+O(t)$，所以[能量中心极限 (1)](gaussian.md)及[逐自旋中心化 (2)](local-spin.md)中的中心可以换成 $2A t^{-3}$。该页的初级自旋 $j$、空间中心反演号 $\chi$、磁翻号 $\varepsilon$ 下的多重态热和，在 $j\le C/t^2$ 上有一致的等价式
$$
       H^{\rm pr}_{j,\chi,\varepsilon}(t)\sim
          \frac{(2j+1)t^9}{32\sqrt\pi\,A^{3/2}}
                       \exp\!\left(\frac{A}{t^2}+C_X
                                 -\frac{(j+1/2)^2 t^4}{4A}\right).
$$
两常数均来自这条切线。式 (1) 没有说明不同实际磁切线满足 E，也没有说明这些数跨切线相同。
