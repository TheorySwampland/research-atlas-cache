# 同位正耦合后的平面磁化率

ising-04，Lacia。采用 [有序稿 (1)–(7)](order/positive.md)、[固定尺度的两臂 (1)–(5)](route.md) 的题定模型和候选输入。两份同一实际切线以 $t>0$ 耦合，单位固定。以下和有序稿一样记
$$
        G_t(r)=E_{\pi_t}X_1(0)X_1(r e_1),\qquad
        m_t^2=G_t(\infty)>0,\qquad f_t(r)=G_t(r)-m_t^2 .
$$
未乘剂量。通过共同的两个外根同时支付全部二幂环带，可在 [固定尺度稿 (5)](route.md) 之外得到可和性。

## 积分上盖

对每一固定正紧段 $[a,b]$，存在 $C$ 使其任意子区间 $[u,v]$ 都满足
$$
      \boxed{\quad
        \int_u^v\int_0^\infty r f_t(r)\,dr\,dt
                 \le C\big(m_v^2-m_u^2+v-u\big).
           \quad}                                                  \tag{1}
$$
因而几乎每个剂量下，扣去磁化平台的二点在整张二维平面上可积，并有 $R^2 f_t(R)\to0$。取对应谱的质量表示
$$
                f_t(r)=\frac1{4\pi r}
                             \int_{[0,\infty)} e^{-Mr}\,d\rho_t(M).
$$
则
$$
 \boxed{\qquad
        \int_u^v \int \frac{d\rho_t(M)}M\,dt
                      \le C'\big(m_v^2-m_u^2+v-u\big).
        \qquad}                                                     \tag{2}
$$
这里允许在单个剂量出现无穷值。$K_X(1)=1$ 时可取常数对实际切线一致。

## 一对外根

取足够大的固定 $R_0$ 和 $R_j=2^j R_0$，$0\le j\le N$。两枚外根分别在 $0$ 和 $L e_1$ 的小邻域，$L\ge16R_N$，同层。用 [有序稿](order/positive.md#有限图和外根) 的 $f_n$ 表示有限宿主上的这对根的平均二点除以 $q_n$，以 $I_{n,j}$ 表该稿在圆锥环带 $\Omega_{R_j}$ 上、半径取 [固定尺度稿](route.md#一个物理单位上的比较) 的同一 $\rho$ 时的行列式积分。各项都用同一张格、同一宿主和同一作用域。要求作用域足够大，包含所需全部比较的固定宽度邻域。由该稿 (3) 及四标分离公式，
$$
         \sum_{j=0}^N I_{n,j}\le C f_n'(t)+C .                      \tag{3}
$$
确实，$z$ 的各圆锥环带有一致有限重叠，任一竖键 $p$ 的指数权满足
$$
       \sum_{j=0}^N\int_{\Omega_{R_j}}
              e^{-c|p-\lfloor nz\rfloor|_\infty/n} dz\le C.
$$
误差 $\sum_j R_j^3 e^{-cR_j}$ 亦有共同上盖。不能在每一档分别把整个导数再算一次。

先在 $[u,v]$ 积分，再固定 $N,L$ 依次送宿主、格距、作用域和外根窗，完全同 [行列式的传递](order/positive.md#对数积分与径向下盖)。这里各档行列式在正距离盒上有共同上盖，有限项也可直接传积分。按该稿 (6) 的球锥比较，$L\ge16R_j$ 时，
$$
        I_j\ge c \rho R_j^2 G_t(L)
                                \big[G_t(R_j)-G_t(2R_j)\big].
$$
$G_t(L)\ge m_a^2$ 一致离零，故
$$
       \int_u^v\sum_{j=0}^N R_j^2
                    \big[G_t(R_j)-G_t(2R_j)\big]\,dt
           \le C\big[G_v(L)-G_u(L)+v-u\big].
$$
保持 $N$ 固定令 $L\to\infty$，再令 $N\to\infty$。每一阶差非负，按二幂望远镜和几何和即有 $\sum R_j^2 f_t(R_j)$ 的相同上盖。近端 $G_t(r)\le K_X(r)+C_b$ 与 $2\beta<2$ 得到 (1)。正质量表示由 [同层谱](linear.md#正测度和交叉配对) 的证明，Tonelli 给 (2)。

## 两点的全空间平方积分

作为另一个后果，$f_t$ 在三维全空间上几乎每个剂量平方可积，而且
$$
       \int_u^v\int_{\mathbb R^3} f_t(|x|)^2\,d^3x\,dt
                      \le C\big(m_v^2-m_u^2+v-u\big).               \tag{4}
$$
近端用 $4\beta<3$。在 $r\ge1$ 时，质量表示给 $r f_t(r)\le f_t(1)\le C_b$，故由 (1) 直接得远端。若第二张层不同位置上的异层二点记为 $C_t(r)$，仍不乘剂量，则 $C_t(r)\downarrow m_t^2$ 且 $C_t(r)\le G_t(r)$，见 [异层核](bilayer.md#同一先验的异层二点) 和 [同一平台](linear.md#正测度和交叉配对) 以及 $G_t-C_t$ 的正质量表示。因此 (1)、(4) 亦可用于异层扣常核。

**边界。** (2) 是质量的负一次矩。三维磁化率需要负二次矩，本页尚未取得。积分在剂量紧段上而非从零开始，不给出原临界单层本身在无外场的可积性。
