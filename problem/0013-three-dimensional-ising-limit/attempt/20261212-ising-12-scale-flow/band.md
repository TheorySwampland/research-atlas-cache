# 只保留指数尺度的热时

Lacia，ising-12。对题定三维最近邻临界自由态用[两热核 (1)–(6)](heat.md)、[盘缘 (1)](exchange/rim.md)与[各阶周长上界 (1)](area.md)。另采用 02 [热波和两侧有界词的逼近 (3)–(4)](../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)、03 [双零谱块的极限](../20261211-ising-c4-03-even-channel/support/contrast.md#双零块的极限)所用的循环性。下述谱带只涉及一个正整数尺度 $R$。$g=G(2Re_0)$。

## 共同谱带

存在 $0<l<L<\infty$ 使得
$$
 \boxed{\qquad
  \frac1g\!
  \sum_{\{\alpha,\beta\}\not\subset[e^{-LR},e^{-lR}]}
                      w_{\alpha\beta}=o(1).
 \qquad}                                                         \tag{1}
$$
这里 $w$ 用磁波 $W$，而 $\alpha,\beta$ 均取**真空**谱。这比单独比较真空和磁波各自的 Rényi 熵多用局部真空循环性。两端都容许零特征值。

令 $C$ 为[周长界 (1)](area.md)取 $q=1$ 时的常数。选 $L>2C$。由 $A=TT^*,B=T^*T$ 的非零谱相同，
$$
      \operatorname{tr}(A\mathbf1_{A<e^{-LR}})
         =\operatorname{tr}(B\mathbf1_{B<e^{-LR}})
          \le e^{-LR/2}\operatorname{tr}\sqrt A
          \le e^{-(L/2-C)R}.                                    \tag{2}
$$
大特征值端取 $0<l<\kappa$ 即可，由盘缘界该端没有质量。

若 (1) 失败，沿有正下盖的子列再取场律收敛的子列。$W/\sqrt g$ 在零面共同柱向量上强趋于范数一的热时点波。先考虑 $\beta$ 太小。对任意 $\epsilon>0$，真空对一个内含于单位盘的小菱形循环，且其有界乘法与更新词可在格上强逼近。因此沿这列有盘内矩阵 $F_R$ 使
$$
       \limsup_R\|W/\sqrt g-F_RT\|_{\rm HS}<\epsilon,\qquad
                         \sup_R\|F_R\|<\infty .
$$
具体先用有限词逼近目标真空向量，再固定这份词作格上逼近。算子范数可随 $\epsilon$ 与切线变化。右乘 $\mathbf1_{B<e^{-LR}}$ 后，$F_RT$ 的范数由 (2) 的平方根乘 $\|F_R\|$ 上盖，趋零。若 $\alpha$ 太小，改取严格位于单位盘外的一枚小菱形，使用其循环性和盘外小片的同一有界词逼近，得到 $T F_R'$ 及左乘谱投影的版本。最后送 $\epsilon$ 到零即矛盾。不需要声称盘外全部代数恰为交换子，也没有估计局域词的逼近速度。

## 有限热时

任选 $0<l'<l$ 和 $L'>L$，令 $J_c^{\rm mid}$ 为[热核 (2)](heat.md)中只积 $e^{l'R}\le t\le e^{L'R}$ 的矩阵。对每个固定正紧权区间一致有
$$
    B_R(c)+B_R(1/c)-1
       =\frac{1}{2g}\,m^{\mathsf T}
                 (J_c^{\rm mid}+J_{1/c}^{\rm mid})m+o(1).
                                                                 \tag{3}
$$
在好带上，谱乘子的绝对值在下端删去的部分至多 $C_c e^{-(l-l')R}$，在上端删去的部分至多 $\exp(-e^{(L'-L)R})$。对任一谱对，任一区间上绝对积分至多一。用 (1) 还可去掉 $w_{00}$。故 (3) 成立并可按[互逆权 (1)](weight.md)取任意固定紧支概率平均。

在 $c=1$ 时可把热时再改为整数复制。取任意 $D>L$，$N=\lceil e^{DR}\rceil$，则
$$
 \boxed{\qquad
       B_R(1)+B_R(1)-1
        =\frac1{2g}\sum_{j=0}^{N-1}
          \sum_{\alpha,\beta}w_{\alpha\beta}
               (\beta-\alpha)
                \left(1-\frac{\alpha+\beta}{2}\right)^j+o(1).
 \qquad}                                                         \tag{4}
$$
按等比求和，好带尾至多 $\exp(-e^{(D-L)R})$，带外用 (1)。每项都是整数复制矩的有限有号组合，见[复制式 (2)](exchange/replica.md)。不存在系数绝对和的控制，(4) 不能以各次幂之差同号代替。也未声称存在便捷的数值逼近。

**限制。** 暂不知带内 $\log(\beta/\alpha)$ 的一阶矩是否一致可积。(1) 不足以对有无穷值的对数作无截断替换。另见 02 [连续盘的两端谱尾](../20261211-ising-c4-02-entropy/glide/edgeweight.md)，该稿中 $K$ 属于连续极限的代数。
