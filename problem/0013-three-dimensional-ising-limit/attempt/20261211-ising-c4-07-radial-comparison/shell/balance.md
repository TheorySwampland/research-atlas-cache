# 远处正响应作 Doob 变换后仍有时间反向缺口

用本目录[原格差异 (1)–(3)](reverse.md)和 t15j [处处连续的正核 (1)–(2)](../../20261211-ising-c4-05/evolution/reveal.md)、[比值 (1)–(4)](../../20261211-ising-c4-05/evolution/ratio.md)、[正梯度 Doob 变换 (1)–(4)](../../20261211-ising-c4-05/evolution/doob.md)。这里的 $M_{ij}$ 特指该端构造的原格核，不是连续面随机测度。记 $P_{ij}(\sigma,d\tau)=Q_{ij}(\sigma,\tau)M_{ij}(\sigma,d\tau)$，它是正响应从远处送回后的标记概率转移。

**结论。** 对任意随位置平移的概率族 $\Lambda_i$，有固定的 $L<\infty,c>0$ 使
$$
 \boxed{\quad
   \sum_{|j|\le L}
     \|\Lambda_0(d\sigma)P_{0j}(\sigma,d\tau)
              -\Lambda_j(d\tau)P_{j0}(\tau,d\sigma)\|_{\rm TV}
                 \ \ge c .
       \quad}                                                      \tag{1}
$$
因此，特别取从标记位置看环境的任一平稳律，保留位移的单步正反联合律不同。这里反向时把终点搬回原点，位移换负号。相对熵有严格正下界。结论没有使用平稳环境的唯一性或可逆性。

## 证明

置 $h_i^N(\sigma)=D_i T^N v_i(\sigma)>0$，$D_i=\nabla_i/2$，$v_i(\tau)=\tau_i$。固定 $N$ 时 $h_i^N$ 有确定的上下正界，记为 $a_N,b_N$。下界可用半空间贴壁比较或保持通往目标的固定长度竖直路径、利用有限能逐段给出，亦可用连续性和紧性。令
$$
  Z_N=\int (h_i^N)^{-2}d\Lambda_i,\qquad
         \lambda_i^N=Z_N^{-1}(h_i^N)^{-2}\Lambda_i .
$$
$Z_N$ 不依赖 $i$，$\lambda_i^N$ 是[原格差异 (3)](reverse.md)允许的概率族。故对某个固定 $L$，不论 $N,\Lambda$ 如何选，原格 $M$ 关于 $\lambda^N$ 在该位移范围的正反差的总变差和至少为 $c_0>0$。

对 $|j-i|\le L$，有
$$
 \epsilon_N=\sup_{i,j,\sigma:\,|j-i|\le L}
        \int\left|1-Q_{ij}(\sigma,\tau)
                         \frac{h_i^N(\sigma)}{h_j^N(\tau)}\right|
                               M_{ij}(\sigma,d\tau)
                  \ \longrightarrow0 .                           \tag{2}
$$
确实 $M_{ij}\le C T$，而给定每张输入后，比值 $h_j^N(\tau)/h_i^N(\sigma)$ 与倒数均在 $T$ 下二次收敛至 $Q_{ij}$ 与倒数，误差对输入一致。这里位移只有有限种。把乘积差写成比值差乘有限 $N$ 的倒数，用 Cauchy 即得 (2)。

在有限位移上，
$$
 \lambda_i^N(d\sigma) M_{ij}(\sigma,d\tau)
       =
       \frac{\Lambda_i(d\sigma)P_{ij}(\sigma,d\tau)}
                       {Z_N h_i^N(\sigma)h_j^N(\tau)}
          + \mathcal E_{ij}^N(d\sigma,d\tau),\qquad
               \|\mathcal E_{ij}^N\|_{\rm TV}\le\epsilon_N .
$$
正反两向的分母完全相同，其倒数至多 $(b_N/a_N)^2$。固定一枚足够大的 $N$ 使两向误差在半径 $L$ 内求和至多 $c_0/2$，得 (1)，可取 $c=(c_0/2)(a_N/b_N)^2$。这一步没有用 $N$ 随某个远尺度增大，也不要求 $Q$ 在全体无限记录上是某一单函数的商。

两份保留位移的联合律总质量均为一，后一份按位置平移即是交换起终点再把起点送回零。将样本空间按两份测度差的正负分为两块，相对熵不增。二元相对熵作为第一概率 $p$ 的函数二阶导数为 $1/[p(1-p)]\ge4$，故原相对熵至少 $c^2/2$，无绝对连续时取正无穷。

## 含标记的路径

取一个平稳环境，转移每一步同时输出位移与从新标记位置看的新图样。对长度 $m$ 的路径，正向律相对逐步反向路径律的相对熵至少 $m c^2/2$。确实在平稳性下逆向也是一条从同一环境边际起步的 Markov 链，核由单步反向律的条件分布给出，条件中包含位移输出。逐时刻应用密度的乘法公式及平稳性得单步熵的 $m$ 倍，若有奇异部分，一步边际已经给出无穷。

[中点公式](gaussian.md)与本页都说明，精确原格传递和可逆比较过程不能直接等同。上述路径相对熵读到了每一步的全部图样和位移。若只记住放大后的少量窗口，信息可能消失，本页不对这样的投影给出正下界。
