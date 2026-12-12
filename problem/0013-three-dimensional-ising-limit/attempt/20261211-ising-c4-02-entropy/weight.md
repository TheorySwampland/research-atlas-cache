# 用磁二点选取加权概率

本页独立于截锥角平均，使用与 ising-c4-08 [不变平均](../20261211-ising-c4-08-even-spectrum/average.md) 相同的实际切线紧集 $K$，归一为单位轴距二点一。该端选取的是通常不变概率。这里选取对磁二点加权的变换不变的概率，二者要分开。紧性、连续换元、二点严格滑动幂均作上游输入。

对 $X\in K$ 写 $G_X(r)=g_X(r)^2$，$\sigma_s X=X(e^s\,\cdot)/g_X(e^s)$。令
$$
       (T_s f)(X)=G_X(e^s) f(\sigma_s X)
              \qquad(f\in C(K)).
$$
单位换算给 $T_{s+t}=T_s T_t$。设 $K_0\subset K$ 是非空紧集且对所有 $\sigma_s$ 不变。

## 加权选择

存在 $K_0$ 上的概率 $\mu$ 与 $\alpha\le d\le\beta$ 使
$$
              T_s^*\mu=e^{-2ds}\mu\qquad(s\in\mathbb R).
 \tag{1}
$$
因此
$$
           \int G_X(r)\,d\mu(X)=r^{-2d}\qquad(0<r<\infty).            \tag{2}
$$
这里 $1/2<\alpha\le\beta<3/4$ 是滑动幂中的界。

**证明。** 概率单纯形上 $\lambda\mapsto T_1^*\lambda/(T_1^*\lambda)(1)$ 弱星连续，用 Schauder 不动点定理得到 $\mu_1$。写 $T_1^*\mu_1=e^{-2d}\mu_1$，对正整数迭代，用滑动幂即得所述范围。$e^{2ds} T_s^*\mu_1$ 周期为一，按 $[0,1]$ 积分归一便得 (1)。取 $f=1$ 得 (2)。

若 $K_0$ 为极小紧不变集，则 $\operatorname{supp}\mu=K_0$，因为每个 $T_s$ 的权处处严格正。即使没有极小性，(1) 也使支撑双向不变。

## 给定的一条轨道

对某个 $X$ 若
$$
             0<\int_{\mathbb R} e^{2ds}G_X(e^s)\,ds<\infty,          \tag{3}
$$
则将 $e^{2ds}G_X(e^s)\,ds$ 按 $s\mapsto\sigma_s X$ 推前再归一化，得到满足 (1) 的概率，支撑是该轨道的闭包。特别若负端的对数二点指数
$-\log G_X(e^s)/(2s)$ 在 $s\to-\infty$ 的上极限小于正端下极限，可取两者间的 $d$。此处正负端不可互换。

没有证明任意一条轨道都在某份 (1) 的支撑内。即使 (2) 确切成立，积分中的各项也未由此得到幂律。本文没有从任意混合律继承 Ising 聚类或真空唯一性。
