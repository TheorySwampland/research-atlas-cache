# 一份局部后验磁化样本可分辨二点的非迹类差

ising-04，Lacia。采用 [局部线性响应 (1)](cusp.md) 与 [磁谱比较 (5)](../20261211-tangent-uniqueness/rigidity/inverse.md#切线上的三个量) 的候选输入，固定题设三维临界自由态的两条磁切线，允许乘固定正常数。取同一正剂量。记 $\kappa_i$ 为各自先验二点乘该剂量，$k_i$ 为其三维 Fourier 谱密度。$m_i$ 是各自的后验信号均值，输入分别可为纯白噪、真报告或 [双层自重权](relative/spectrum.md)。输入不必耦合。只使用某个共同开集 $U$ 内的读数，$U$ 有正距离缓冲位于各自的测量区内部。

## 判别

若 $m_1|_U,m_2|_U$ 的分布不互奇异，则有某个 $\gamma>0$ 使
$$
        \boxed{\quad |k_1(q)-k_2(q)|=O(q^{-3-\gamma}),
                                                  \qquad q\to\infty .\quad}  \tag{1}
$$
这里 $q$ 表频率模长。特别，$\kappa_1-\kappa_2$ 在原点有 Hölder 连续延拓，其在任意固定盒上的核是迹类。故如果两核之差靠原点无界，只观察每个模型的一份局部后验磁化，已有**同一条可测规则**以概率一确定是哪一个模型。此处观察的是后验磁化函数，输入报告本身的局部律可都与白噪声等价。

## 局部谱估计量

取非零实光滑紧支 $u$，支于 $U$。单模型略掉下标。对每个足够大的整数 $Q$，设 $b=Q^{1-\lambda}$，$0<\lambda<1$ 稍后选定。取支于 $(-1,1)$ 的实光滑窗 $w$，积分为一，前 $j-1$ 个正阶矩消失。写
$$
 \begin{aligned}
       d\omega_*&=(2\pi)^{-3}d^3\omega,\\
       W_Q(\omega)&=\frac{(2\pi)^3}{4\pi |\omega|^2 b}
                               w\big((|\omega|-Q)/b\big),\\
       F_Q(m)&=\|u\|_2^{-2}\int W_Q(\omega)
                                  |\widehat{u m}(\omega)|^2d\omega_*.
 \end{aligned}
$$
$w$ 允许有符号，$\int W_Q\,d\omega_*=1$。对足够小的固定 $\lambda$ 和足够大的固定 $j$，存在 $\gamma>0$ 使
$$
               \sqrt{[F_Q(m)]_+}=k(Q)+O_{\rm a.s.}(Q^{-3-\gamma}).
                                                                    \tag{2}
$$
两模型可选同一窗族。不对每个频率点分别添加噪声。

## 高斯部分

令 $\chi$ 为 [局部线性响应](cusp.md) 的截断，取其支撑足够小，$d=\widehat{\chi\kappa}$。先在白噪声下取 $m_0=(\chi\kappa)*Y$。由 [先验谱的正测度表示](../20261211-tangent-uniqueness/rigidity/inverse.md#切线上的三个量)，对 $q\gg1$ 有
$$
 \begin{gathered}
     c q^{-3+2\alpha}\le k(q)\le C q^{-3+2\beta},
      \qquad |\partial_q^l k(q)|\le C_l q^{-l}k(q),\\
     \partial_q^l(d-k)=O_{l,N}(q^{-N}) .
 \end{gathered}                                                      \tag{3}
$$
末项见 [预测谱稿](linear.md#局部误差给逐频率余项)。$d$ 自身在零处有界。

对 $\omega$ 在所用环带中，
$$
      E|\widehat{u m_0}(\omega)|^2
         =\int |\widehat u(\omega-z)|^2 |d(z)|^2\,dz_*
         = \|u\|_2^2 k(|\omega|)^2+O(Q^{-2} k(Q)^2).
$$
在 $|\omega-z|<Q/4$ 用 (3) 作二阶 Taylor，奇次项由 $u$ 实消去，其余用快速尾。再按 $w$ 的消失矩，
$$
          E F_Q(m_0)=k(Q)^2+O\big((Q^{-2}+Q^{-j\lambda}) k(Q)^2\big).
$$
以下取 $j\lambda\ge2$。用 $|W_Q|$ 代替 $W_Q$ 时期望至多 $C k(Q)^2$。

对同一环带内两频率 $\omega,\eta$，两 Fourier 读数一边取共轭时的协方差绝对值至多
$$
                C_N k(Q)^2(1+|\omega-\eta|)^{-N}.
$$
这由上式中两个平移的 $\widehat u$ 相乘后卷积得到。若 $|z|<Q/2$，先取足够高次的快速尾支付 $k(Q)^2$ 和频差，其余用 (3) 及滑动幂比较。不取共轭改为频率和。Wick 配对和 $\|W_Q\|_\infty\le C Q^{-3+\lambda}$，$\|W_Q\|_1\le C$，因此
$$
       \|\ F_Q(m_0)-E F_Q(m_0)\ \|_2
                      \le C k(Q)^2 Q^{-(3-\lambda)/2}.
$$
同一方差界适用于 $|W_Q|$。中心化量是二次高斯混沌，固定有限次矩只改常数。任取 $\sigma>0$，以足够高矩及 Borel–Cantelli，将上盖再乘 $Q^\sigma$ 即得沿全部充分大整数的几乎处处上盖。这两条关于 $m_0$ 的几乎处处结论传到其余输入，因为它们在所用的固定邻域上对白噪声绝对连续。

## 余项

写 $m=m_0+Z$。由 [局部正则性 (1)](cusp.md)，有 $\delta>0$ 使 $uZ$ 几乎必然属于 $H^{3/2+\delta}$。因此
$$
   \|u\|_2^{-2}\int |W_Q|\,|\widehat{u Z}|^2 d\omega_*
                         \le C(Y) Q^{-6-2\delta+\lambda}.
$$
记 $e_Q=Q^{-3-\delta+\lambda/2}$。混合项用 Cauchy 和上段带绝对值的估计，总误差为
$$
   |F_Q(m)-k(Q)^2|
       \le C(Y)\big[
              k(Q)^2(Q^{-2}+Q^{-(3-\lambda)/2+\sigma})
                           + k(Q)e_Q+e_Q^2\big].
$$
取 $\lambda,\sigma$ 足够小，使 $\delta-\lambda/2>0$ 且 $3/2-2\beta-\lambda/2-\sigma>0$，对两模型同时如此。用 (3) 的上下盖，$e_Q=o(k(Q))$，右端除以 $k(Q)$ 是 $O_{\rm a.s.}(Q^{-3-\gamma})$，其中 $\gamma>0$。得到 (2)。

## 两模型共用同一观察

(2) 是 $m|_U$ 的一个 Borel 事件。若两律不互奇异，两份各自满测的事件必有共同样本。用同一 $F_Q$ 即得 $|k_1(Q)-k_2(Q)|=O(Q^{-3-\gamma})$。在相邻整数间作一次线性插值，(3) 给余项 $O(Q^{-5+2\beta})$，缩小 $\gamma$ 即证 (1)。零点附近两谱都局部可积，故差在全空间可积，且有任意小于 $\min(\gamma,1)$ 的正阶绝对矩。Fourier 反演给原点的 Hölder 结论。在有界盒内写成平面波秩一算子的有号积分，每个秩一项的迹范数等于盒体积，得迹类。

**边界。** 这个判据只给不互奇异的必要条件。没有由 (1) 反推分布等价，也没有证明两条实际切线的后验磁化律一定有共同部分。
