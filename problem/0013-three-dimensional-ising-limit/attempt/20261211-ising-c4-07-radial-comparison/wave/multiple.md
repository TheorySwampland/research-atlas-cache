# 大位置上任意多次条件独立读数

采用 [02 的接触 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)、[调和近似 (1)–(4)](../../20261211-ising-c4-02-entropy/harmonic.md)与 [06 的等距 (1)](../../20261211-c4-06-exterior-response/light/isometry.md)、[双读数 (1)](../../20261211-c4-06-exterior-response/light/diagonal.md)。假设伸缩不变概率、增广网以及速度饱和的上游候选稿。以下增添多次读数的上盖与一个正的极限表示。尚未消去迹。

## 同时取样

$E=\mathbb R^\times$。在 $\mu$ 的交换谱表示中记标量概率为 $\rho$，$G(g)=\int g(x)\rho(dx)$ 是乘子。对 $v>0$ 记
$$
     T_v(g)=v^2G(g),\qquad D_v=(1+M^2/v^2)^{1/2},
        \qquad \mathbb E_v F=\langle Z_v,F Z_v\rangle .
$$
$\mathbb E_v$ 是 $\Lambda>0$ 上的正积分，不是概率。$Z_v$ 在正长度带上的定义见接触稿。以下每个 $g$ 都在 $E$ 内光滑紧支。通过按 $\rho$ 条件独立取样，得 $E^n$ 上的正对称 Radon 测度
$$
      \beta_{n,v}(g_1\otimes\cdots\otimes g_n)
        =\mathbb E_v \prod_{j=1}^n T_v(g_j)
        =v^{2n+1}\left\langle Z_1,
               \prod_{j=1}^n G(g_j(\cdot/v)) Z_1\right\rangle .       \tag{1}
$$
后一式用伸缩酉。对每个固定紧集 $I\subset E$，存在 $C_I<\infty$ 使
$$
           \boxed{\quad \sup_{v\ge1}\beta_{n,v}(I^n)
                           \le C_I^n(n!)^2\qquad(n\ge1).\quad}       \tag{2}
$$
已知 $\beta_{1,v}$ 和 $\beta_{2,v}$ 的模糊极限分别为
$$
 \beta_1(dx)=\frac{3D}4\,\frac{dx}{x^4},\qquad
 \beta_2(\bar g\otimes h)=
       \int\langle B_g(x),\mu^{[2]}(dx)B_h(x)\rangle .
$$
使用 [06 的记号](../../20261211-c4-06-exterior-response/light/diagonal.md)，$\mu^{[2]}$ 在 $\rho$ 上是 $\rho(\{x\})\rho(dx)$，$D$ 为无迹应力质量常数。对 $n\ge3$ 下面只取子列。

## 型等式

对实多项式 $P$，设 $P(0)=0$，各输入为 $T_v(g_j)$，$g_j$ 实。写 $P_j=\partial_jP$ 代入这些输入后的乘子。则
$$
 \begin{aligned}
   \|D_vP Z_v\|^2
      &=\sum_{j,k}\mathbb E_v P_jP_k
          \left(T_v(g_j'g_k')-v^{-2}T_v(g_j')T_v(g_k')\right)\\
      &\le \sum_{j,k}\mathbb E_v P_jP_k\,T_v(g_j'g_k') .
 \end{aligned}                                                       \tag{3}
$$
饱和等式给生成乘子的质量二次型，对乘积用两次乘法法则，见 [06 质量稿 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md)。这一步只固定 $v$。所得 $P$ 有界且在短长度上为 $O_{v,P}(\Lambda^2)$，二次项为 $O_{v,P}(\Lambda^2)$，因剖面和它的导数支在离零紧集。于是 [02 调和近似 (4)](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似) 中的论证逐项适用，去除源的误差在同一截断尺度 $\epsilon$ 下为 $O_{v,P}(\epsilon)$，差商的图收敛用该页处理异尺度的一段即可。除以 $v^2$ 即为 (3)。

取非负 $g=\chi^2$，其中 $\chi$ 光滑紧支于 $E$，在 $I$ 上为一。则 $g'^2\le Cg$。记 $m_j=\mathbb E_v T_v(g)^j$。以 $P=T_v(g)^k$ 应用 (3)，得
$$
               m_{2k}\le C k^2 m_{2k-1},\qquad k=1,2,\ldots .
$$
$m_1$ 一致有界来自等距稿的单次极限和有界 $v$ 区间内的接触上盖。对每个固定 $v$，各正阶矩有限，Cauchy 给 $m_j^2\le m_{j-1}m_{j+1}$，$j\ge2$。故非零时 $m_j/m_{j-1}$ 随 $j\ge2$ 单调，至多 $C\lceil j/2\rceil^2$。若某矩为零则全部为零。相乘即得 (2)。特别对这些多项式的固定有限实线性组合，式 (3) 中减去的一项为 $O_P(v^{-2})$。

## 一个共同的正测度

任取 $v\to\infty$ 的序列，同时提取所有 $\beta_{n,v}$ 的模糊极限 $\beta_n$。可在 $E$ 上的非零正 Radon 测度 $\eta$ 所构成的空间上取一份 $\sigma$ 有限的正测度 $\Pi$，使
$$
 \boxed{\quad
  \int \eta\,d\Pi\le\beta_1,\qquad
  \beta_n=\int\eta^{\otimes n}d\Pi\qquad(n\ge2).
 \quad}                                                             \tag{4}
$$
这里的 $\eta$ 对应 $v^2\rho$ 沿子列看到的同一份放大读数。没有把它归一为概率。特别地，若 $\beta_2=0$，则所有 $\beta_n,\ n\ge2$ 都为零。式 (4) 允许 $\beta_1$ 留有余量，因在每份 $\eta$ 趋零时，未加权控制测度的总量可能趋于无穷。

给出构造。将 $\mathbb E_v$ 的控制测度推前到 $v^2\rho|_E$，记为 $\Pi_v$。取可数非负紧窗 $\chi_j$，使每个紧集上至少有一枚恒大于等于一。有限测度 $\eta(\chi_j)^2\Pi_v$ 对每个 $j$ 紧。事实上其总量由 (2) 有界；对任一穷尽紧集 $I_k$，用 (2) 的三阶矩将 $\eta(I_k)>L_k$ 的质量上盖为 $C_{j,k}/L_k$。取 $L_k$ 足够大再用局部质量有界族的相对模糊紧性。可允许零测度，正 Radon 测度空间采用模糊拓扑。对角取子列令这些有限测度弱收敛到 $\sigma_j$。任意固定次数的紧窗乘积在它们之下均一致可积，由 (2) 取更高阶矩即可。因此
$$
       \eta(\chi_i)^2\sigma_j=\eta(\chi_j)^2\sigma_i.
$$
在 $\eta(\chi_j)>0$ 上以 $\sigma_j/\eta(\chi_j)^2$ 拼接得 $\Pi$。$\sigma_j$ 在 $\eta(\chi_j)=0$ 无质量，因为 $\eta(\chi_j)\le\epsilon$ 的加权质量至多 $\epsilon\int\eta(\chi_j)d\Pi_v$，可用连续截断。用下半连续逼近得 $\int\eta(g)d\Pi\le\beta_1(g)$，$g\ge0$ 紧支连续，具体取 $\chi_j$ 覆盖其支撑，先读 $g$ 对应的 $\eta(g)/\eta(\chi_j)^2$ 在 $\eta(\chi_j)>0$ 上、再逐步解除 $\eta(\chi_j)$ 下截断。对任意次数 $n\ge2$ 的乘积，同一读取只需注意当 $\eta(\chi_j)\le\epsilon$ 时，未加权乘积积分模至多 $C\epsilon^{n-1}\int\eta(\chi_j)d\Pi_v$。高端用 (2)。这给 (4)。

## 极限中的不等式

在上述共同子列，写 $d=\beta_1-\int\eta\,d\Pi\ge0$，以 $T_v(g_j)$ 为输入的多项式换成输入 $\eta(g_j)$。则
$$
 \boxed{\quad
       \int |P|^2d\Pi
       \le \int \!\int\left|\sum_j P_j g_j'(x)\right|^2
                         \eta(dx)d\Pi
            +\int\left|\sum_j(\partial_j P)(0)g_j'(x)\right|^2d(dx).
 \quad}                                                             \tag{5}
$$
这是 (3) 左端去掉质量后按 (4) 取极限。一次余量只在导数的常数项出现。实测试先极化，复测试用实部、虚部两次不等式。若把 $\beta_n$ 一起取对数尺度平均，即对 $\log v\in[0,L]$ 取均匀平均再令 $L\to\infty$，则 (2)–(5) 的构造仍适用。式 (1) 的换元和固定长度的端点误差给
$$
                      \beta_n(aF)=a^{-2n-1}\beta_n(F)
                         \qquad(a>0)
$$
于 Borel 集 $F\subset E^n$。这里先在紧窗上论证。并未得到同一 $\eta$ 在所有尺度的逐点齐次性。

## 有限质量比例的代价

记 $\beta_*=\int\eta\,d\Pi$。可以在 (5) 中**删除**右端最后一项。此外有
$$
  \boxed{\quad
   \int_{\rho(\{x\})>0}\langle B_g(x),\mu(dx)B_g(x)\rangle
                          \le \int |g'|^2\,d\beta_*
           \qquad(g\text{ 实}).\quad}                               \tag{6}
$$
左端在测度膨胀中限制到标量概率的原子，**不再**单独乘原子权。它正是 [06 的联合极限 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md) 有限质量比例部分。右端与之联系的是所有多次读数保留下来的单次测度。对于取过对数平均的构造，$\beta_*$ 还可取为齐次次数 $-3$ 的测度。

**证明。** 选非负紧窗 $h$，在所有 $g_j$ 及其导数的支撑上一致为一。取实光滑函数 $\chi$ 在 $(-\infty,1]$ 等于零，在 $[2,\infty)$ 等于一，值在 $[0,1]$。令
$$
       P_\epsilon=P\chi(T_v(h)/\epsilon).
$$
固定 $v,\epsilon$，(3) 仍适用，由紧区间上一致逼近函数及一阶导数，用该式闭图即可。其两个量按共同子列有如下极限，
$$
 \begin{split}
   \|P_\epsilon Z_v\|^2 &\longrightarrow
           \int |P_\epsilon(\eta)|^2d\Pi,\\
   \|D_vP_\epsilon Z_v\|^2 &\longrightarrow
          \int\!\int\left|
           \chi(\eta(h)/\epsilon)\sum_j P_j g_j'(x)
             +\epsilon^{-1}P\chi'(\eta(h)/\epsilon)h'(x)
                        \right|^2\eta(dx)d\Pi .
 \end{split}                                                        \tag{7}
$$
用 (4) 的加权弱收敛读取，因为乘子在 $\eta(h)\le\epsilon$ 为零，所有固定阶矩有共同上盖。第二行中含 $v^{-2}$ 的原误差已趋零。

在 $P$ 的各个输入绝对值均不超过 $C\eta(h)$ 的条件下，$\eta(h)\le 2\epsilon\le1$ 时 $|P|\le C_P\eta(h)$。于是第二行中 $\chi'$ 项的平方积分由常数乘
$$
                \int_{\epsilon\le\eta(h)\le2\epsilon}
                               \eta(|h'|^2)d\Pi
$$
控制，随 $\epsilon\downarrow0$ 趋零。其余一阶项用多项式上盖及 (4) 支配，$\eta(h)=0$ 时 $\eta$ 在所有 $g'_j$ 的支撑上无质量。因此 (7) 与 $\|D_v P_\epsilon Z_v\|\ge\|P_\epsilon Z_v\|$ 给 (5) 去掉末项后的版本。

对 $P=T_v(g)$，一致于 $v\ge1$ 有
$$
         \|(P-P_\epsilon)Z_v\|^2
                 \le C_g\epsilon\,\mathbb E_v T_v(h).
$$
故每一固定紧支质量比例窗 $0\le\varphi\le1$ 中，
$\|\varphi(M/v)D_vP Z_v\|$ 与 $\|\varphi(M/v)D_vP_\epsilon Z_v\|$ 的差为 $O_{g,\varphi}(\sqrt\epsilon)$。前者的平方由 06 联合极限趋于用 $\varphi(\sqrt{1/\rho(\{x\})-1})^2$ 加权的左侧；后者的平方由 (7) 的第二行上盖。先去 $\epsilon$，再让质量比例窗递增穷尽有限段，即为 (6)。对数平均时将范数平方在 $v$ 下取均值，等同于全篇用相应的直积分范数。

取对数平均时的齐次性可直接在 $\Pi$ 上核对。设 $S_a\eta(g)=a^2\eta(g(\cdot/a))$。由 (1) 的伸缩实际有 $\Pi_{av}=a(S_a)_*\Pi_v$。积分的测试先取乘上 $\eta(\chi_j)^2$ 的有界连续函数，二阶矩上盖支付固定长度端段的费用。传至极限后，$\Pi=a(S_a)_*\Pi$，故 $\beta_*(aF)=a^{-3}\beta_*(F)$。反射对称同样保留。因此可写
$$
              \beta_*(dx)=c_*\,dx/x^4,\qquad 0\le c_*\le3D/4.
$$
若在 $\mu$ 所用的这些向量上概率几乎处处纯原子，(6) 和等距式给出 $c_*=3D/4$。若全无原子，(4) 由 $\beta_2=0$ 给 $c_*=0$。尚未得到混合情形下 (6) 的反向，也不能从 (2) 判定 $c_*$ 必正。
