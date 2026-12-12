# 近邻能量的联合极限和接触白噪声

采用[体温度](volume.md)的前提。为固定方向，只取
$$
        Y_i=\lambda_R(\sigma_i\sigma_{i+e_1}-q_1),\qquad
        T_R(f)=R^{-3}\sum_i f(i/R)Y_i .
$$
令
$$
    \nu_R=R^{-3}\sum_i E_0[Y_0Y_i]\delta_{i/R},
    \qquad H_R=\nu_R([-1,1]^3).
$$
$E_0$ 指原格临界期望。取到磁场 $X$ 的序列上，只为下面的联合极限再选 $H_R\to H\in[0,\infty]$。定义 $Q_R(b,f)=E_0[T_R(b)T_R(f)]$。此处取 $b\in C_c^\infty$ 实值，只改第一方向，权为 $b(i/R)$。磁场极限仍是 $\mathbb P_X^b$。$W$ 表示独立于磁场的实单位高斯白噪声。

## 有限的极限

若 $H<\infty$，则 $K_X$ 局部可积，存在 $\kappa=H-\int_{[-1,1]^3}K_X\ge0$，在实际改动态下联合有
$$
    (X_R,T_R)
        \ \Longrightarrow\
       \left(X_b,\ \mathcal E_X[X_b]+\kappa b+\sqrt\kappa\,W\right),
            \qquad X_b\sim\mathbb P_X^b .
 \tag{1}
$$
这里 $\mathcal E_X[X_b]$ 是[临界磁平方定义的同一函数](density.md)，在改动后的样本上取值；$b$ 直接表示有密度 $b$ 的分布。特别地，当 $b=0$，沿该子列没有其它非高斯接触项，也没有可由磁场读取的额外随机接触项。

理由如下。$\nu_R\ge0$ 用 GKS。离开原点，[分离插入](input.md)给出 $\nu_R\to K_X\,dx$，在紧集上为格胞密度的一致收敛。由 $H_R$ 有界及边界零质量，
$$
     \nu_R\rightharpoonup K_X(x)\,dx+\kappa\delta_0
                       \quad\text{局部},\qquad
     Q_R(f,g)\to Q_X(f,g)+\kappa\int fg ,
$$
其中 $Q_X$ 是[能量场协方差](density.md)。末式先取紧支光滑测试，由离散卷积对紧位移的一致 Riemann 逼近得到。改动态下取指数磁窗或磁单项式 $F$，有恒等式
$$
   E_{R,b}\!\left[F(X_R)e^{T_R(f)}\right]
     = e^{Q_R(b,f)+Q_R(f,f)/2}
            \frac{D_R(b+f;F)}{D_R(b;1)} .
 \tag{2}
$$
由[体温度 (4)](volume.md)，比值局部一致收敛。代入[密度稿末式](density.md#接触项的识别)，部分 $Q_X$ 恰好合成 $\mathcal E_X[X_b]$ 的生成函数。余下 $\exp(\kappa\int b f+\kappa\int f^2/2)$ 给出 (1) 中两个接触项。取纯虚测试可读联合律，取导数可读混合矩。

## 发散的极限

若 $H=\infty$，则在同一改动态下
$$
     \left(X_R,\ \frac{T_R-Q_R(b,\cdot)}{\sqrt{H_R}}\right)
                  \ \Longrightarrow\ (X_b,W).
 \tag{3}
$$
此式用的是确定的临界线性响应作中心；用改动态自身的均值替换也可。因为 $\nu_R/H_R$ 在紧集上趋于 $\delta_0$，在 (2) 把 $f$ 换成 $f/\sqrt{H_R}$ 并去掉线性指数。分子整函数界保证比值趋于 $\mathbb E_X^b F$，对有限参数局部一致，故得 (3)，也同时给出了两种中心差的消失。$b=0$ 的情形与[原格白噪声稿](../20261211-tangent-uniqueness/scale/energy.md)一致。

两式都包括 $\mathcal S'\times\mathcal S'$ 上的弱收敛和混合 Schwartz 矩。为核实尾部，对任一平移单位盒，先在原临界态使用上述整函数界和该盒内二次型上界 $C\|f\|_\infty^2 H_R$，对 (1) 或 (3) 所用单位给各固定矩。近改动区用 (2)，远离改动区则给出改动区图样，用图样密度比把热窗绝对矩上盖至原临界。远端确定中心的绝对值除以 $\sqrt{H_R}$ 一致有界，因分离协方差上界在距离至少一时一致，$H_R$ 有正下界。按[体温度稿 (7)](volume.md)用平移盒和 Hermite 紧性即可。

## 量词

临界真空 $H_R$ 是累积到微观的量。若 $\int_{0<|x|_\infty<1}K_X=\infty$，由固定壳下界必有 $H_R\to\infty$。此时[磁场局部辨识](singular.md)与 (3) 并不矛盾，(3) 只涉及**除以自身标准差后的微观**涨落。若 $\int K_X$ 在原点附近有限，(1) 的 $\kappa$ 尚未在一般序列上证明为零，也未仅凭该积分排除 (3)。若补充 $p_s/p_R\le C(R/s)^{3/2-\epsilon}$ 在所有 $1\le s\le R$ 成立，则 $\nu_R$ 在半径 $h$ 球中的质量上极限至多 $C h^{2\epsilon}$，故 (1) 的 $\kappa=0$ 沿整个原磁列成立。
