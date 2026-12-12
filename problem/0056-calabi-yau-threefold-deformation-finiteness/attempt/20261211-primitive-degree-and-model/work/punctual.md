# 定点 Hilbert 概形上行列式的 nef 估计

本次推导，atlas-56。$X$ 为[题定](../../../problem.md)光滑三维簇，$\rho(X)=1$，$H$ 为模挠的 ample 正生成元，$d=H^3$，$k=d^{1/3}$。固定正整数 $r$。记
$$
             p:Y_r\longrightarrow X,\qquad
             Y_r=\{(x,Z): Z\subset X,\ \operatorname{length} Z=r,\
                                   \operatorname{Supp}Z=\{x\}\}_{\rm red}.
$$
这是 $X\times\operatorname{Hilb}^r X$ 的闭子簇，因条件等价于 $I_Z\supset\mathfrak m_x^r$。记通用族投影为 $a:\mathscr Z\to Y_r$，置
$$
                \lambda=c_1(\det a_*\mathcal O_{\mathscr Z}) .
$$
不要求 $Z$ 可光滑化、可由曲线芽给出或为局部完全交。

## 结论

固定 $0<\delta<1$，在[有界长度中心](center.md#定理)取 $E=6r$，记所得好开集为 $U_A$。当 $k$ 充分大时，对每条整曲线 $\Gamma\subset Y_r$，只要 $p(\Gamma)$ 是点或遇到 $U_A$，就有
$$
                  (\lambda+\tau p^*H)\Gamma\ge0,\qquad
        \tau=\frac{3r}{b},\quad
        b=\left\lfloor\frac{(1-\delta)k}{(6r)^{1/3}}\right\rfloor .
                                                               \tag{1}
$$
特别地，在 $X$ 的一般很 ample 截面 $S$ 上方，
$$
            \boxed{\quad
               (\lambda+\tau p^*H)|_{p^{-1}(S)}
                      \text{ 为 nef},\qquad
               \tau=O_\delta(r^{4/3}/k).
                     \quad}                                    \tag{2}
$$
这里 $k$ 的下限允许依赖 $r,\delta$。对趋于无穷的 $k$ 和固定 $r$，可使 $k\tau/r^{4/3}$ 的极限上界任意接近 $3\sqrt[3]6$。结论在 $p^{-1}(S)$ 的任何闭子簇和射影覆盖上仍成立。因而对 $Y_r$ 中任意维数为 $m+1$ 的有效循环 $V$，
$$
                  (\lambda+\tau p^*H)^m\cdot p^*H\cdot V\ \ge\ 0 .
                                                               \tag{3}
$$
确实，可取 $S$ 为充分大倍 $H$ 的一般成员，不含[固定面积计数](energy.md)给出的任何例外曲线，并真切 $V$ 的各非垂直项。垂直于点者与 $p^*H$ 相交为零。

在由光滑曲线芽给出的开集，切向给到 $\mathbf P_{\rm lines}(T_X)$ 的映射，记其 $\mathcal O(1)$ 的拉回类为 $\zeta$。对于 $r\ge2$ 有
$$
                           \lambda=\binom r2\zeta ,
$$
因为有限代数的极大理想各次商是该余切方向线丛的相应幂。不能把此等式自动延拓至边界。下证的 (1) 使用整个 $Y_r$ 上的行列式。

## 一次有限阶的截面生成

若 $p(\Gamma)$ 是点 $x$，通用有限代数沿 $\Gamma$ 是固定向量空间 $\mathcal O_{X,x}/\mathfrak m_x^r$ 给出的商丛，故 $\lambda\Gamma\ge0$。以下令 $C$ 为 $\Gamma$ 的正规化，$f:C\to X$ 为非恒定的支撑映射。记拉回的族为 $Z\subset X\times C$，理想为 $J$，$\pi:X\times C\to C$ 为投影，置
$$
             \mathcal A=\pi_*\mathcal O_Z,\qquad
             l=\deg\mathcal A=\lambda\Gamma,\qquad
             q=\deg f^*H .
$$
$Z\to C$ 有限平坦秩 $r$，支撑为图 $\Gamma_f$。

任一闭纤维的理想 $\mathfrak a$ 的 Hilbert–Samuel 重数至多 $6r$。事实上在三维正则局部环中
$$
              \operatorname{length}(\mathcal O/\mathfrak a^n)
                         \le n^3\operatorname{length}(\mathcal O/\mathfrak a).
$$
这是[短概形计数中的单项式论证](tree.md#乘子理想产生小次数的支撑)。在完备环取初始理想，幂的初始理想包含初始理想的幂。对单项式理想把每个指数除以 $n$ 取下整，幂之外的单项式至多 $n^3$ 对一地映到原理想之外。比较首项即得。

因此 (1) 的 $b$ 对全部支撑在 $U_A$ 的纤维都可使用[中心的联合限制](center.md#定理)。取 $k$ 充分大使 $b\ge1$。设 $\mathfrak a$ 为 $C$ 泛纤维中的理想，$K=\mathbf C(C)$。在该纤维上有满射
$$
       H^0(X,H)\otimes K
             \longrightarrow H^0(X_K,\mathcal O_{X_K}(H)/\mathfrak a^{b+1}(H)).
                                                               \tag{4}
$$
只需将 $\pi_*(\mathcal O/J^{b+1})$ 及其扭转限制到一个非空平坦开集，其上各闭点的满射给出泛点满射。这里商的支撑有限于底，幂理想的商与取纤维相容。

在三维光滑泛纤维的支撑点局部环中选 $\mathfrak a$ 的三生成参数约化 $Q$，使对某个 $\nu\ge0$ 有
$$
                      \mathfrak a^{\nu+1}=Q\mathfrak a^\nu .
                                                               \tag{5}
$$
可在特殊纤维环选三个一次齐次参数再提升，因 $K$ 无限。只需一个固定的 $\nu$，无须对参数曲线一致选择。

## 展布与 Frobenius 厚化

对固定的 $X,H,C,f,Z$ 及 (4)、(5) 展布到有限型整数底。缩底后保持 $X,C$ 光滑几何整、$K_X$ 平凡、$Z\to C$ 有限平坦秩 $r$，且支撑为图。例如用图理想的 $r$ 次幂包含在 $J$ 内以及 $J$ 包含于图理想。图理想的包含关系可先在特征零泛纤维验证，再由平坦性延到整条曲线。$l,q$ 由平坦族中的 Euler 特征保持不变。对 (4)、(5) 只需在 $C$ 的稠密开集保持有限份数据，分别展布一组足以满射的截面和局部约化的三个生成元、理想等式，再缩底，使每个所取特征中的参数泛点都满足所述条件。以下取特征为任意充分大素数 $p_0$ 的这类几何闭纤维，记号不变。下标 $p_0$ 用来区别于支撑投影 $p$。

在 $X\times C$ 上作绝对 Frobenius $F$，令
$$
               Z'=V(J^{[p_0]}),\qquad
               \mathcal O_{Z'}=F^*\mathcal O_Z .
$$
$F$ 平坦，$Z'$ 是纯曲线且仍有限于 $C$。纯性例如由 $Z$ 为 Cohen–Macaulay、在光滑四维簇中有局部长三自由分解，平坦拉回保持该分解而支撑维数不变得到。因而 $\pi_*\mathcal O_{Z'}$ 在光滑曲线上无挠，是向量丛。

现在仅在参数泛点工作。普通幂与 Frobenius 幂在这里满足
$$
          \mathfrak a^{3p_0+\nu}
             =Q^{3p_0}\mathfrak a^\nu
             \ \subset\ Q^{[p_0]}
             \ \subset\ \mathfrak a^{[p_0]} .                  \tag{6}
$$
中间包含只用三个生成元。绝对 Frobenius 也作用于参数曲线，但限制到泛纤维后所得理想正是泛纤维理想元素的 $p_0$ 次幂生成的理想，因为此操作与局部化交换。

置
$$
                        m=\left\lceil\frac{3p_0+\nu}{b}\right\rceil .
$$
(4) 保证 $H$ 的这些截面的 $m$ 重乘积满射至模 $\mathfrak a^{mb+1}$ 的 $mH$ 截面。具体地，局部平凡化 $H$，按 $\mathfrak a$ 的幂过滤，每个次数 $0\le j\le mb$ 的分次元是 $m$ 个次数至多 $b$ 的分次元乘积的线性组合，因为分次代数在其零次环上由一次元生成。每个因子可由 (4) 提升且保持相应消失阶，乘积给出所需首项，逐层校正到 $mb$ 即可。因此由 (6)，
$$
       \mathcal A'_{m}=
            \pi_*\big(\mathcal O_{Z'}\otimes\operatorname{pr}_X^*\mathcal O_X(mH)\big)
$$
在 $C$ 的泛点由全局截面生成。故 $\deg\mathcal A'_m\ge0$。此处没有在随特征增长的幂上调用一致 Serre 消没，也不需要大正特征中的 Seshadri 界。

## 行列式次数的计算

在四维乘积上，$\operatorname{ch}_3(\mathcal O_Z)=r[\Gamma_f]$。因为 $K_X$ 平凡，Todd 类的一阶项为 $\pi^*c_1(T_C)/2$，故
$$
 \int_{X\times C}\operatorname{ch}_4(\mathcal O_Z)
         =\chi(\mathcal O_Z)-r(1-g(C))=l .
$$
绝对 Frobenius 平坦拉回使这两个分量分别乘 $p_0^3,p_0^4$。这是对向量丛用分裂原理得到的公式，按有限自由分解亦适用于此处的凝聚层。因此 $\mathcal A'_m$ 秩为 $p_0^3 r$，再用同一 Riemann–Roch 计算，
$$
             0\le\deg\mathcal A'_m
                =p_0^4\,l + p_0^3\,r m q .
$$
除以 $p_0^4$ 并令 $p_0\to\infty$，此时 $b,\nu$ 固定，得到
$$
                         l+\frac{3r}{b}\, q\ \ge\ 0 .
$$
这证明 (1)，也就证明 (2)、(3)。该论证只给行列式与 $p^*H$ 的组合的 nef 性。若要从 (3) 提取第二 Chern 数，仍需计算相应相对循环上的推前。
