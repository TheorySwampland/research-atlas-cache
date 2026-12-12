# 在最小磁指数取得磁权

固定题定实际磁切线的非空紧伸缩不变集 $K$，沿用 02 [磁权 (1)–(3)](../../20261211-ising-c4-02-entropy/weight.md)及其上游的归一和连续性。$g_X(r)^2=K_X(r)$，$g_X(1)=1$，$\sigma_tX=X(e^t\cdot)/g_X(e^t)$。写
$$
             a_t(X)=\log g_X(e^{-t}),\qquad
             a_{s+t}(X)=a_s(X)+a_t(\sigma_{-s}X).
$$
滑动幂用 $1/2<\alpha\le\beta<3/4$。以下选择是为了逐切线应用磁秩余项时不损失 $\beta-\alpha$。

## 选择

存在
$$
          d_*=\lim_{T\to\infty}\frac1T\min_{X\in K} a_T(X)
                       \ \in[\alpha,\beta]
$$
与 $K$ 上的概率 $\pi$，同时有
$$
 \boxed{\begin{aligned}
  \int K_X(e^s) f(\sigma_s X)\,d\pi(X)
                 &=e^{-2d_*s}\int f\,d\pi
                          &&(s\in\mathbb R,\ f\in C(K)),\\
   g_X(r)&\ge C_\epsilon^{-1} r^{-d_*+\epsilon}
                          &&(X\in K,\ 0<r\le1,\ \epsilon>0).
 \end{aligned}}                                                     \tag{1}
$$
同样在最大指数 $d^*$ 可取相反方向的上盖。用 $f=1$ 可知任何磁权指数都落在这两者之间。

确实 $\min a_T$ 超可加，且 $\sup_{X,|t|\le1}|a_t(X)|<\infty$。先取整数再加有界端段，得到极限与 (1) 第二行。对整数 $n$ 选取使 $a_n$ 最小的 $X_n$，在 $\sigma_{-1}$ 下取它的前 $n$ 步经验概率。任一弱簇点都是不变概率，其上 $\int a_1=d_*$。按双向 Birkhoff 定理，该概率几乎处处的正反轨道平均都有极限。每个方向的平均都有下界 $d_*-o(1)$，反向时对以反向端点为起点的同长正向段用 $\min a_n$。积分等于 $d_*$，所以两个极限同为 $d_*$。固定一枚这样的 $Y$，即有
$$
                 \log\big(e^{2d_* t} K_Y(e^t)\big)
                              =o(|t|)\qquad(|t|\to\infty).
$$
对任意 $\epsilon>0$ 将
$$
           e^{2d_* t}K_Y(e^t)\exp(-\epsilon |t|)\,dt
$$
按 $t\mapsto\sigma_tY$ 推前并除以总量。总量严格正且有限。对固定 $s$ 及任意非负连续 $f$，(1) 第一行的左右两边对此概率只差介于 $e^{-\epsilon|s|},e^{\epsilon|s|}$ 的乘子，直接以 $t+s$ 换元即可。取 $\epsilon\downarrow0$ 的任一弱簇点，得到 (1)。不要求沿轨道的未截权是否可积。

## 中心方向

令 $\mathcal P_{d_*}$ 为 (1) 第一行的全部解，非空紧凸。可取极端解，例如按一列分离概率的连续函数依次在上一次的最大化面上取最大，递减交集为单点。此时 $\pi$ 关于 $\sigma_s$ 的不变可测集平凡。事实上 (1) 给每个 $s$ 的拟不变性，如有非平凡集在每个 $s$ 下模零不变，限制并归一即把该解拆成两个。

特别地，给定 $\lambda\in\mathbb C$，满足
$$
        c\in L^2(\pi),\qquad c(\sigma_s X)=e^{\lambda s}c(X)
                    \quad \pi\text{ 几乎处处，对每个固定 }s           \tag{2}
$$
的中心函数至多一维。非零解不消失在正测集，两解相除是模零不变的可测函数。且 $\Re\lambda\ge0$。确实由 (1) 得
$$
   \int K_X(e^s)|c(X)|^2d\pi(X)
             =e^{-2(d_*+\Re\lambda)s}\int |c|^2d\pi .
$$
若 $c\ne0$，$|c|^2\pi$ 归一后就是指数 $d_*+\Re\lambda$ 的磁权。最小性给所述符号。$\lambda=0$ 时只有常数。这里允许可测的纯虚频率，不将它们当作连续特征函数，也不假定该概率是通常的伸缩不变概率。
