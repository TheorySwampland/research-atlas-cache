# 水平转角分离一枚磁窗的全部空间矩

**ising-05，Lacia，候选条件证明。** 使用[水平推进 (1)–(2)](horizontal.md)、[高度磁窗界 (1)、(4)](linear.md)和[内部缩点](depth.md)。这里的水平指平行正壁的 $x,\tau$ 两方向，$\tau$ 是欧氏时间。下文只用平移、旋转，无须伸缩。

取有限份实际正壁片 Hilbert 空间的直和，$\mathcal W$ 是其闭子空间，同时约化水平空间平移、时间转移 $T_t=e^{-tH}$ 及水平推进 $e^{isK}$。$M(F)$ 逐份为零时的中心化线性磁窗，$F=(F_i)$，$F_i\in C_c^1(\mathbb R\times(0,\infty))$ 为实权。若 $M(F)\Omega\in\mathcal W$，写
$$
             f_{i,n}(z)=\int x^n F_i(x,z)\,dx,\qquad n\ge0 .
$$
则对任意实光滑紧支 $\alpha$ 都有
$$
                    M((\alpha f_{i,n})_i)\Omega\in\mathcal W .
                                                                     \tag{1}
$$
若原权有一份非零，至少一枚 $f_{i,n}$ 非零，由紧区多项式稠密性。一份可取单独位移空间，亦可取下节的酉图空间。

## 在联合谱上读转角

记 $P$ 为水平空间平移生成元，$H\ge |P|$，平移 $x$ 为 $e^{ixP}$。取 $t$ 大于所有水平支撑半径加二。令 $v_t(f)$ 是水平点 $(0,t)$ 处按高度 $f$ 积分的中心磁预测向量。它由零时线性窗沿水平缩点再热转移给出，强极限和 $\|v_t(f)\|\le C_t\|f\|_{L^2}$ 用[高度稿](linear.md)中 (3) 前后的分离核界。对每个小实转角 $\theta$，
$$
            \int e^{ix\cos\theta P-x\sin\theta H}
                           v_t(F(x,\cdot))\,dx \ \in\ \mathcal W . \tag{2}
$$
确实 $T_t M(F)\Omega\in\mathcal W$。以 $(0,t)$ 为转心需说明虚参数推进的平移。先绕原点转，按[水平稿 (1)](horizontal.md)得到旋转后的预测仍在 $\mathcal W$，由闭算子函数演算与约化。此处先把零宽时间片稍加磨光，两侧预测都用分离反射二点作强极限，故原点转角公式对这枚窗成立。再水平平移 $t\sin\theta$，作正热转移 $t(1-\cos\theta)$，得到 (2)。$\sin\theta$ 可取任一符号，上式内的热间隙至少为二。

写 $E(dh\,dp)$ 为 $(H,P)$ 联合谱测度，取 $\xi\in\mathcal W^\perp$。在任一固定能量带 $0\le h\le L$，将 (2) 对 $\xi$ 和任意谱子集配对。约化及有界谱上的指数展开给测度恒等式
$$
           0=\sum_{n=0}^\infty
             \frac{(ip\cos\theta-h\sin\theta)^n}{n!}\,\mu_n,
           \qquad \mu_n=\langle\xi,E(dh\,dp)v_t(f_n)\rangle .     \tag{3}
$$
每个 $\|\mu_n\|_{\mathrm{TV}}\le C R^n$，$R\ge1$ 为共同水平支撑半径上盖，由向量二次范数和 Cauchy。取支配测度 $\nu=\sum_n(2R)^{-n}|\mu_n|$，则
$$
                  w\longmapsto
                \sum_n \frac{w^n}{n!}\frac{d\mu_n}{d\nu}(h,p)
$$
在几乎每个谱点均为整函数。只看可数稠密转角即可使 (3) 同时成立。若 $(h,p)\ne(0,0)$，小转角给无限多个不同的 $w=ip\cos\theta-h\sin\theta$ 且有有限聚点，故该谱点上每个系数都为零。原点亦无遗漏，因同高和异高的正壁截断二点由无壁核上盖，对固定紧支 $f$ 有 $\|T_s v_t(f)\|\to0$ 于 $s\to\infty$。穷尽能量带即得 $v_t(f_n)\in\mathcal W$。按 $\alpha$ 水平平移积分并用 $T_t$ 的单射和约化，得到 (1)。

## 两条切线上的适用条件

对两条实际磁切线，设两份分离**普通**位移矩相同，以 $U:\mathcal V_1\to\mathcal V_2$ 表按相同正时间位移表对应的酉。$\mathcal V_i$ 分别为真空和正时间位移表的闭空间。则
$$
                \mathcal W=\{(\xi,U\xi):\xi\in\mathcal V_1\}
                                                                     \tag{4}
$$
满足上述约化条件，见[最少反支稿](minimum.md)中交织推进的论证。于是只要有一对内部紧支磁窗在 (4) 中，便可得到至少一组 (1)，其中两份高度权均非零。因为若一份为零，酉图给对方的全部水平窗都为零，再用[高度稿 (4)](linear.md)得到对方高度权为零。

对同一水平开区间内紧支的两份零时磁乘法 $M_i$，若其真空向量按 (4) 对应，则对于 $G_i\in\mathcal V_i\cap L^4$ 且 $G_2=UG_1$，
$$
                    (M_1 G_1,M_2 G_2)\in\mathcal W .              \tag{5}
$$
这是[副本比例稿 (3) 后](ratio.md)的单份情形。先用各自的单侧期望使乘积属于 $\mathcal V_i$。对支撑另一侧的位移楔中对应的有界测试 $C_i$，有 $\langle C_i\Omega_i,M_iG_i\rangle=\langle C_i M_i\Omega_i,G_i\rangle$，由对易和定义域成立。右边按交织相同，测试在各自位移空间稠密。故保留酉的对应。对一份取恒等酉也证单份的乘法闭性。配合 $T_s$，可逐步形成正时间有序乘积的预测，保留 (4) 及两份的全部相应普通矩。这里只用测试各自有限阶矩，热转移用条件 Jensen。
