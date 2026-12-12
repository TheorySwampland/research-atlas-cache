# 任意秩的低次曲线与极化

本次推导，atlas-56。沿用[极小算术属一曲线的面积下界](singular-elliptic.md)的 $d=H^3$、$N=d^{1/3}$ 等记号。下文 (1) 指该文的归一化小面积概形 Euler 特征正性。
在光滑 $X$ 上取任意 ample 整 $H$，固定 $0<\theta\le1$，假设
$$
 l=\min_{P\ {\rm 素除子}}H^2P\ge\theta d ,
$$
且 $X$ 没有一般纤维为光滑椭圆曲线的到曲面的纤维化。则 (1) 仍成立，常数只依赖 $\theta$。这时没有假定 $H$ 素。原文关于低次概形的证明中，[支撑属界](support.md#定理-1)仍给 $q_D/N$ 充分小时 $\chi_D\ge0$。极小曲线的结构也只用这一属界。故只需说明如何取得同一对无公共分量的 jet 行列式。

先由[很一般点的 Seshadri 下界](seshadri.md#一般点与原始截面)及[结式估计](resultant.md#秩一及更一般的应用)得
$$
                \varepsilon(H;x)\gtrsim_\theta N
                    \quad(x\text{ 很一般}),\qquad
                c_2(X)H=O_\theta(N).
$$
由[一维支撑的总数](mass.md#计数)，$H$ 次数小于 $\delta N$ 的有理曲线只有有界多条，其中 $\delta>0$ 只依赖 $\theta$。确实，若可取任意预先固定的大整数 $m$ 条，令 $\delta\le1/m$，则其总次数不超过 $N$，该文 (1) 右边有只依赖 $\theta$ 的上界，与此矛盾。缩小 $\delta$，由属界及[法丛计算](singular-elliptic.md#极小曲线的法丛)，其余次数小于 $\delta N$ 的整曲线全是法丛半稳定的光滑椭圆曲线。

当 $N$ 充分大时，可取 $j\asymp_\theta N$ 使 $H$ 在很一般点分离 $j$ 阶 jet。记 $r=\binom{j+3}3$，先取任一非零 $j$ 阶行列式。对每条上述椭圆曲线 $E_0$，再缩小 $\delta$ 后，由[单曲线上的行列式估阶](normalized.md#同一行列式在不同曲线上的估阶)，该行列式属于
$$
                     I_{E_0}^{\,\lceil (r/16)\sqrt{r/q_{E_0}}\rceil}(rH).
$$
这里用的是零次法丛的过滤以及单个行列式的换基，尚不需要无公共分量。指数大于 $r/\theta$，所以这些曲线不可能扫出任何素除子。否则对同一截面，总消失阶大于 $r/\theta$ 的闭集含有一张素除子 $P$，而 $H^2P\ge\theta d$。因此次数小于 $\delta N$ 的所有整曲线的并包含在一个维数至多一的闭集中。

固定任一素除子 $P$。在其很一般点 $x$，对所有 $D\subset P$，用[Ein–Küchle–Lazarsfeld，定理 3.1](https://arxiv.org/pdf/alg-geom/9408003#page=14) 于整曲面 $P$ 得
$$
                  HD\gtrsim_\theta N\operatorname{mult}_xD .
                                                               \tag{2}
$$
其条件由 $H^2P\ge\theta d$ 以及低次曲线并的维数满足。对不在 $P$ 内的过 $x$ 整曲线 $D$，若 $HD\le d$，则 (2) 由[点重数](curve.md#点的重数)和支撑属界得到。具体地，设 $a=\operatorname{mult}_xD$。当 $p_a(D)\le1$ 时 $a\le2$，同时 $HD\ge\delta N$。当 $p_a(D)\ge2$、$a\ge2$ 时，
$$
     a^{3/2}/4\le p_a(D)
        \le2K(HD)\max\{\sqrt{HD/l},HD/l\}
        \lesssim_\theta (HD/N)^{3/2}.
$$

为处理 $D\not\subset P$ 且 $HD>d$，令 $n=\lceil N/4\rceil$，$m=\lfloor1/\theta\rfloor$。在参数点 $x$ 取
$$
                        V_x=H^0(X,\mathfrak m_x^n(H)).
$$
由 $h^0(H)\ge d/6$ 和 jet 空间维数计数，$V_x$ 的维数至少二。在 $P$ 的稠密光滑开集上它们组成向量丛。选局部基，对参数 $x$ 在 $P$ 上求导至多 $m$ 次，把所有结果连同原基一起张成 $V'_x\subset H^0(H)$。由对角理想的 Leibniz 法则，$V'_x$ 中每个截面在 $x$ 的消失阶至少 $n-m$。

说明 $V'_x$ 的固定素除子只可能来自 $V_x$ 中与 $x$ 无关的固定素除子。取参数泛点处的固定除子分解，可作有限的泛 étale 基变换使分量全有定义，再缩小开集使它们给出整除子族和各自一般的重数。确实，对原局部基的公共零集去掉这些除子及重数后，剩余基概形的泛纤维维数至多一，可缩底保持。每个重数 $e\le d/l\le m$。若其中一族 $Q_x$ 真变动，其到除子 Hilbert 概形的映射在一般点的微分非零。在 $Q_x$ 泛点取局部方程 $f$，即有参数方向导数 $\partial f$ 不被 $f$ 整除，因为嵌入变形的切向量由模 $f$ 的导数给出。取某个原基截面在这里写成 $f^e g$，$g$ 不被 $f$ 整除。沿此参数方向求导 $e$ 次模 $f$ 得 $e!(\partial f)^e g\ne0$，故 $Q_x$ 不再固定。参数的 étale 换底不影响这些阶数的导数张成空间。

除去 $V'_x$ 的固定部分 $B_x$，记剩余除子类为 $M_x=H-B_x$。对一般 $x\in P$，过 $x$ 的常固定素除子至多是 $P$，且 $x$ 是其光滑点。故剩余系统在 $x$ 至少消失 $n-2m$ 阶。它没有固定除子，故两个一般成员的交曲线满足
$$
                        HM_x^2\le H^2 M_x\le d ,
$$
因为 $H M_x B_x\ge0$。于是至少一个成员不含 $D$。又 $D$ 不在 $B_x$ 内，得
$$
                  HD\ge M_xD\ge(n-2m)\operatorname{mult}_xD .
$$
这证明 (2) 对任一 $P$ 的很一般点及所有过该点的整曲线成立，下界常数与 $P$ 无关。

最后重取较小的 $J\asymp_\theta N$。由 (2) 和光滑点吹起的 Kodaira 消没，$H$ 在每个素除子的很一般点都分离 $J$ 阶 jet。于是全体该阶行列式无固定除子，可取所需的一对。由此得到本节的推广。
