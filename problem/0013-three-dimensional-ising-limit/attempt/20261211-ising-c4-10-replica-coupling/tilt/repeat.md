# 独立坐标噪声至少需要平方根量级

ising-c4-10 内部 tilt。这里仅讨论[有限表定理 (2)](gaussian.md)的抽象前提。取独立公平符号 $\sigma,\tau$，令
$$
        S_i=2\sigma+\tau\quad(1\le i\le n),\qquad B=3\tau-\sigma .
$$
即全部坐标重复同一读数。正关联与翻号性直接成立，倾斜下的单坐标方差至多五。实场配分积上盖由独立和
$\cosh(u+v)\cosh(u-v)=\cosh^2u+\sinh^2v\le \cosh^2u\cosh^2v$
得到。任意 $h\ge0$，令 $r=\sum h_i$，则
$$
         \psi(h)=3\tanh r-\tanh(2r)\ge\tanh r
                   \ge \tanh(1)\min(r,1).
$$
故定理的参数均与 $n$ 无关。若每坐标加独立标准高斯乘 $\lambda$，取递增读数 $W(z)=\operatorname{sign}(\sum_i z_i)$，便有
$$
 E[BW(S+\lambda G)]
     = E\!\left[(3\tau-\sigma)
          \operatorname{sign}(2\sigma+\tau+\lambda N/\sqrt n)\right],
$$
其中 $N$ 为独立标准高斯。$\lambda/\sqrt n\downarrow0$ 时右端趋于 $E[(3\tau-\sigma)\sigma]=-1$。因此任何满足定理第一式的一致噪声上盖都至少要付 $c\sqrt n$。目前[上盖](gaussian.md)另有 $\sqrt{\log(2+n)}$。

本例的坐标完全重复。若噪声取同一场的协方差，重复坐标上的噪声也应相同，平均不能降低强度。故该例不构成[同协方差噪声判据](../plane/noise.md)的反例。这里也未声称独立公平符号就是实际磁切线。
