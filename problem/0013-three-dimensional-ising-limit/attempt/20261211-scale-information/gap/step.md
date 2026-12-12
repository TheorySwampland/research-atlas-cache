# 每次只加一站的磁荷预算

ising-04，Lacia。接 01 [虚协方差下盖 (1)][inter] 和 [磁荷混合导数 (1)](relay.md)。以下采用所引稿件的候选前提。第一节在任意有限铁磁图上是代数恒等式，原格和实际切线沿用[远处中转](relay.md)的记号和单位。

## 两个标记的比例

$J$ 是首根以前的远磁荷，有限图上可换成非零非负磁标的虚磁化 $q_w$。$u$ 是当前虚窗，$a,b$ 为非零非负方向，$u$ 沿 $a$ 变化。记 $J_a=D_aJ$，$\Gamma_{ab}=-D_aD_b\log M$，$M$ 为单位特征函数。取 $J,J_a,J_b>0$，设
$$
           Y=\frac{J J_{ab}}{J_a J_b},\qquad
           A=\frac{J^2}{J_aJ_b}D_aD_b\log J_a .
$$
则沿所定方向有
$$
         \boxed{\qquad
            \frac{dY}{d\log J}=Y(1-Y)+A .
          \qquad}                                                 \tag{1}
$$
确实将 $Y$ 写成 $(J/J_b)D_b\log J_a$，求导即得。

若 $a$ 只在一站 $i$ 上非零，$D_i\log J_i=2q_i$，因为 $D_i^2 q_w=2q_i D_i q_w$，对远端极限亦成立。故
$$
                   A=\frac{2J^2\Gamma_{ib}}{J_i J_b}.              \tag{2}
$$
在原格上，三表均在 $Q_R$，令 $p=1/g_R$。据[虚协方差下盖][inter]，若 $J\ge p$，(2) 至少为某一致的 $c_0>0$。因此一枚站使 $J$ 从至少 $p$ 的起点增大足够的固定倍数后，$Y\ge1+\eta$，其中 $\eta>0$ 只依赖 $c_0$。事实上 $Y\ge0$，在 $[0,1+\eta]$ 上可取 $\eta$ 使 (1) 的右侧至少为 $c_0/2$，从下跨过后也不能退回。

## 任意背景下的一站增量

在原格上取 $u,k\ge0$ 及 $i\in Q_R$，支撑全在同一盒内。设 $u+\theta e_i+k$ 在首根以前，$\theta>0$。令
$$
        x=J(u),\qquad x_+=J(u+\theta e_i),\qquad y=J(u+k).
$$
则
$$
      \boxed{\qquad
              (x_+-x)(y-x)\le C(p+x)(p+y).
                  \qquad}                                        \tag{3}
$$
确实单站增量的特征函数商为 $\cos\theta-q_i\sin\theta$。沿子表都在首根以前，故 $\theta<\pi/2$ 且 $\cot\theta>q_i(u+k)$。向无穷远点微分该商的对数得
$$
         x_+-x=\frac{J_i(u)}{\cot\theta-q_i(u)} .
$$
由 [01 虚协方差式][inter] 和 $J_i(u+sk)\ge J_i(u)$，
$$
 \begin{aligned}
    q_i(u+k)-q_i(u)
        &=\int_0^1\Gamma_{ik}(u+sk)\,ds\\
        &\ge c J_i(u)
           \left(\frac1{p+x}-\frac1{p+y}\right).
 \end{aligned}
$$
合并即得 (3)。更一般地，若只把 $M(u)$ 和远标分子各按 $1+\mathrm i\lambda\sigma(a)$ 加一次线性因子，$a\ge0$，在终表满足 $1-\lambda q_a(u+k)>0$，则 (3) 对
$x_+=x+J_a(u)/(\lambda^{-1}-q_a(u))$ 仍成立。这里 $\lambda>0$。此句可以在实际切线上对体窗直接使用，**只**比较线性因子。

## 有限枚站

设 $h,k$ 均在 $Q_R$ 内，非负，合窗首根前。若 $h$ 有 $N$ 个非零站，则一致有
$$
        \boxed{\qquad \min(J(h),J(k))\le C_1^N p .\qquad}          \tag{4}
$$
当 $N=0$ 平凡。依次把 $h$ 的各站加满，记已有部分为 $u$。由磁荷非负系数，$y-x\ge J(k)$。若某步以前 $p+x>J(k)$，则已得到 $J(k)$ 的前缀上盖。否则每一步有 $(p+y)/(y-x)\le2$，故 $p+x_+\le(1+2C)(p+x)$。从 $x=0$ 开始，取 $C_1=1+2C$ 即得。也可只对某一段用 (3)，只要另一表最终磁荷大于该段起点的 $p+x$，这一步便不能在其上无界地放大。

(4) 的常数随站数增长，不能把格胞数随格距发散的体窗当成一枚站。对分散方向，(1) 的 $A$ 仍可用，但未由 (2) 得到下盖。详见[沿剂量的必要亏量](loss.md)。

[inter]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
